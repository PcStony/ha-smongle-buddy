"""Linux-only Core tests. Invoke separately from the mocked offline process."""
import asyncio
import json
import os
from types import SimpleNamespace

import pytest
import voluptuous as vol
from homeassistant import config_entries
from homeassistant.data_entry_flow import FlowResultType
from homeassistant.helpers import device_registry as dr, entity_registry as er
from pytest_homeassistant.common import MockConfigEntry

from custom_components.smongle_buddy import CONFIG_SCHEMA, config_flow, reader

DOMAIN = "smongle_buddy"
PORT = "/dev/ttyUSB987"
PREFIX = "smongle_buddy_usb_"
# Frozen 1.0.1 contract. Do not derive expected names from Beta 2.
HOME = {"home_live_w", "home_counter_import_wh", "home_counter_export_wh",
        "home_today_energy_import_wh", "home_today_energy_export_wh"} | {
    f"home_l{n}_{kind}" for n in (1, 2, 3) for kind in ("voltage_v", "current_a")}
EG = {"eg_name", "eg_live_w", "eg_today_export_percent", "eg_today_import_percent",
      "eg_today_energy_export_wh", "eg_today_energy_import_wh",
      "eg_today_export_15min_wh", "eg_today_import_15min_wh"}
DIAG = {"status", "last_update", "buddy_rssi_dbm", "smongle_rssi_dbm", "received", "connection"}
ALL = HOME | EG | DIAG
DISABLED = {"last_update", "eg_name", "eg_today_import_15min_wh", "eg_today_export_15min_wh"}


def test_yaml_schema():
    unrelated = {"homeassistant": {"name": "Synthetic"}}
    assert CONFIG_SCHEMA({}) == {}
    assert CONFIG_SCHEMA(unrelated) == unrelated
    for settings in ({"serial_port": PORT}, {"serial_port": PORT, "push_interval": 15}):
        config = {**unrelated, DOMAIN: settings}
        assert CONFIG_SCHEMA(config) == config
    for bad in [None, {}, {"serial_port": "/tmp/file"}, {"serial_port": 42},
                *({"serial_port": PORT, "push_interval": n} for n in (False, 0, 16, 1.5, "1"))]:
        with pytest.raises(vol.Invalid):
            CONFIG_SCHEMA({DOMAIN: bad})


class Buddy:
    def __init__(self):
        self.master, self.slave = os.openpty()

    def open(self, path, flags):
        assert path == PORT
        # The reader can open only the slave allocated for this test.
        return os.open(os.ttyname(self.slave), flags)

    def push(self, minute, community=True):
        data = dict.fromkeys(HOME, 1000)
        data.update(status="ok", last_update=f"2026010100{minute:02}",
                    home_live_w=100 + minute, buddy_rssi_dbm=-50, smongle_rssi_dbm=-55)
        if community:
            data.update(dict.fromkeys(EG, 15))
            data.update(eg_name="Synthetic", eg_today_import_15min_wh=[1, 2],
                        eg_today_export_15min_wh=[2, 3])
        payload = (json.dumps(data) + "\n").encode()
        assert os.write(self.master, payload) == len(payload)

    def reconnect(self):
        self.close()
        self.master, self.slave = os.openpty()

    def close(self):
        os.close(self.master)
        os.close(self.slave)


@pytest.fixture
async def buddy(hass, monkeypatch):
    virtual = Buddy()
    # Do not replace os.open globally or enumerate host USB devices.
    fake_os = SimpleNamespace(open=virtual.open, close=os.close, isatty=os.isatty,
                              read=os.read, O_RDONLY=os.O_RDONLY, O_NOCTTY=os.O_NOCTTY,
                              O_NONBLOCK=os.O_NONBLOCK)
    monkeypatch.setattr(reader, "os", fake_os)
    monkeypatch.setattr(config_flow, "ports", lambda: [PORT])
    try:
        yield virtual
    finally:
        for entry in hass.config_entries.async_entries(DOMAIN):
            if entry.state is config_entries.ConfigEntryState.LOADED:
                assert await hass.config_entries.async_unload(entry.entry_id)
        virtual.close()


async def until(check, timeout=12):
    async with asyncio.timeout(timeout):
        while not check():
            await asyncio.sleep(0.05)


def registry(hass, entry):
    rows = er.async_entries_for_config_entry(er.async_get(hass), entry.entry_id)
    return {row.unique_id: row for row in rows}


def state(hass, rows, key):
    return hass.states.get(rows[PREFIX + key].entity_id)


@pytest.mark.parametrize("minutes,community", [(1, False), (5, True), (15, True)])
async def test_setup(hass, buddy, minutes, community):
    flow = hass.config_entries.flow
    result = await flow.async_init(DOMAIN, context={"source": config_entries.SOURCE_USER})
    assert result["type"] is FlowResultType.FORM
    assert "serial_port" in result["data_schema"].schema
    result = await flow.async_configure(result["flow_id"], user_input={
        "serial_port": PORT, "push_interval": minutes, "community": community})
    assert result["type"] is FlowResultType.CREATE_ENTRY
    entry = result["result"]
    await hass.async_block_till_done()
    assert entry.unique_id == "buddy_usb"
    assert entry.state is config_entries.ConfigEntryState.LOADED
    rows = registry(hass, entry)
    expected = ALL if community else HOME | DIAG
    assert set(rows) == {PREFIX + k for k in expected}
    assert {k for k in expected if rows[PREFIX + k].disabled} == expected & DISABLED
    await until(lambda: hass.data[DOMAIN].fd is not None)
    buddy.push(1, community)
    await until(lambda: state(hass, rows, "home_live_w").state in ("101", "101.0"))
    for key in expected - DISABLED:
        assert state(hass, rows, key).state not in ("unknown", "unavailable")
    conn = state(hass, rows, "connection")
    assert conn.state == "online"
    assert conn.attributes["stale_after_seconds"] == 120 * minutes + 60
    assert conn.attributes["usb_connected"] is True
    assert float(state(hass, rows, "home_counter_import_wh").state) == 1
    if minutes == 15:
        buddy.reconnect()
        await until(lambda: state(hass, rows, "connection").state == "disconnected")
        assert state(hass, rows, "home_live_w").state == "unavailable"
        await until(lambda: state(hass, rows, "connection").state == "waiting")
        buddy.push(2)
        await until(lambda: state(hass, rows, "connection").state == "online")
        assert float(state(hass, rows, "home_live_w").state) == 102
    options = hass.config_entries.options
    form = await options.async_init(entry.entry_id)
    updated = await options.async_configure(form["flow_id"], user_input={
        "serial_port": PORT, "push_interval": 7, "community": community})
    assert updated["type"] is FlowResultType.CREATE_ENTRY
    await hass.async_block_till_done()
    await until(lambda: hass.data[DOMAIN].interval == 7)
    assert registry(hass, entry).keys() == rows.keys()


async def test_yaml_import(hass, buddy):
    from homeassistant.setup import async_setup_component

    config = {DOMAIN: {"serial_port": PORT, "push_interval": 5}}
    assert await async_setup_component(hass, DOMAIN, config)
    await hass.async_block_till_done()
    entries = hass.config_entries.async_entries(DOMAIN)
    assert len(entries) == 1
    entry = entries[0]
    assert entry.source == config_entries.SOURCE_IMPORT
    assert entry.unique_id == "buddy_usb"
    assert entry.data["serial_port"] == PORT
    assert entry.data["push_interval"] == 5
    assert entry.state is config_entries.ConfigEntryState.LOADED
    assert hass.data[DOMAIN].timeout == 660
    assert len(registry(hass, entry)) == 25


async def test_legacy_registry(hass, buddy):
    entry = MockConfigEntry(domain=DOMAIN, title="Smongle Buddy USB", version=1,
                            unique_id="buddy_usb", data={"serial_port": PORT})
    entry.add_to_hass(hass)
    device = dr.async_get(hass).async_get_or_create(
        config_entry_id=entry.entry_id, identifiers={(DOMAIN, "buddy_usb")})
    entities = er.async_get(hass)
    original = {}
    for key in sorted(ALL):
        row = entities.async_get_or_create("sensor", DOMAIN, PREFIX + key,
            config_entry=entry, device_id=device.id, suggested_object_id="legacy_" + key)
        original[row.unique_id] = (row.id, row.entity_id, row.device_id)
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()
    assert hass.data[DOMAIN].timeout == 180
    await until(lambda: hass.data[DOMAIN].fd is not None)
    buddy.push(1)
    await until(lambda: hass.data[DOMAIN].accepted == 1)
    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": config_entries.SOURCE_IMPORT}, data={"serial_port": PORT})
    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "already_configured"
    assert len(hass.config_entries.async_entries(DOMAIN)) == 1
    rows = registry(hass, entry)
    assert len(rows) == 25
    assert {uid: (r.id, r.entity_id, r.device_id) for uid, r in rows.items()} == original
    assert len(dr.async_entries_for_config_entry(dr.async_get(hass), entry.entry_id)) == 1
    for direction in ("import", "export"):
        s = state(hass, rows, f"home_counter_{direction}_wh")
        assert float(s.state) == 1
        assert s.attributes["unit_of_measurement"] == "kWh"
        assert s.attributes["state_class"] == "total_increasing"
