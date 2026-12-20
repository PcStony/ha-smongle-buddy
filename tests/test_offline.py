"""Offline contract tests. No HA installation, serial descriptors or network."""
import asyncio
import json
from pathlib import Path
import sys
import types
import unittest
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "custom_components"))
D = ROOT / "custom_components/smongle_buddy"


def module(name, **attrs):
    obj = types.ModuleType(name)
    vars(obj).update(attrs)
    sys.modules[name] = obj
    return obj


class Flow:
    def __init_subclass__(cls, **kwargs):
        pass

    async def async_set_unique_id(self, uid):
        self.uid = uid

    def _abort_if_unique_id_configured(self):
        if getattr(self, "duplicate", False):
            raise ValueError("duplicate")

    def async_create_entry(self, **kw):
        return kw

    async_show_form = async_create_entry
    async_abort = async_create_entry


entries = module("homeassistant.config_entries", ConfigFlow=Flow, OptionsFlow=Flow, SOURCE_IMPORT="import")
module("homeassistant", config_entries=entries)
module("homeassistant.core", callback=lambda f: f)
module("homeassistant.const", EVENT_HOMEASSISTANT_STOP="stop")
module("homeassistant.components")
module("homeassistant.components.sensor", SensorEntity=type("Entity", (), {"hass": None}))
module("homeassistant.helpers")
module("homeassistant.helpers.entity", EntityCategory=types.SimpleNamespace(DIAGNOSTIC="diagnostic"))
module("voluptuous", Schema=lambda v: v, Required=lambda k, **kw: k, Optional=str, In=tuple)
for name in ("termios", "tty", "fcntl"):
    module(name, TCSANOW=0, TIOCEXCL=1, TIOCNXCL=2, LOCK_EX=4, LOCK_NB=8,
           flock=Mock(), ioctl=Mock(), setraw=Mock())

from smongle_buddy import serial_settings
from smongle_buddy import protocol as p, sensor, reader, diagnostics, config_flow, ports

PORT = "/dev/ttyUSB987"
NS = types.SimpleNamespace


def packet(ts="202610250259", **changes):
    return dict({k: 1000 for k in p.HOME}, status="ok", last_update=ts) | changes


class Cases(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        term = serial_settings.termios
        for key, value in dict(CSIZE=48, CS8=48, PARENB=256, PARODD=512, CSTOPB=64,
                               CREAD=128, CLOCAL=2048, CRTSCTS=4096, IXON=1, IXOFF=2,
                               IXANY=4, B115200=4098, error=OSError).items():
            setattr(term, key, value)
        self.attrs = [7, 0, 0xffff, 0, 13, 13, []]
        term.tcgetattr = Mock(side_effect=lambda fd: self.attrs.copy())
        term.tcsetattr = Mock(side_effect=lambda fd, when, attrs: self.attrs.__setitem__(slice(None), attrs))

        self.now = 0
        self.hass = NS(loop=NS(time=lambda: self.now, remove_reader=Mock(), add_reader=Mock()), data={})
        self.r = reader.Reader(self.hass, PORT)
        self.r.fd = 99999
        self.r.entities = [sensor.BuddySensor(self.r, f) for f in sensor.FIELDS]
        self.e = {e.key: e for e in self.r.entities}
        self.os = Mock(O_RDONLY=0, O_NOCTTY=1, O_NONBLOCK=2)
        self.os.open.return_value = 99999
        self.os.isatty.return_value = True
        patcher = patch.object(reader, "os", self.os)
        patcher.start()
        self.addCleanup(patcher.stop)

    def send(self, **kw):
        self.os.read.return_value = json.dumps(packet(**kw)).encode()
        self.r.read_ready()

    def test_formats(self):
        obj = packet(extra={"x": ['\\"{}', "ß"]})
        raw = b"junk" + b"".join(json.dumps(obj, indent=i, ensure_ascii=False).encode() for i in [None, 0, 4])
        frames = p.Frames()
        self.assertEqual([p.decode_packet(f) for b in raw for f in frames.feed(bytes([b]), 0)], [obj]*3)

    def test_corruption(self):
        for raw in [b'\xff', b'{"a":1,"a":2}', b'{"a":NaN}', b'[]', b'{"a":Infinity}',
                    json.dumps(packet(status="fail")).encode(), json.dumps(packet(home_live_w=True)).encode(),
                    json.dumps(packet("202602300000")).encode(), b'{"status":"ok","last_update":"202601010000"}']:
            with self.assertRaises(ValueError):
                p.decode_packet(raw)

    def test_limits(self):
        f = p.Frames()
        f.feed(b'{"x":', 0)
        f.expire(21)
        f.feed(b'{"'+b'a'*65536, 22)
        self.assertEqual(f.feed(b'{"x":1\n{}', 23), [b"{}"])
        self.assertEqual(f.discarded, 3)

    def test_missing_and_units(self):
        self.send(home_l1_voltage_v=None, eg_today_import_15min_wh=[1, 2])
        self.assertFalse(self.e["home_l1_voltage_v"].available)
        self.assertEqual(self.e["home_counter_import_wh"].native_value, 1)
        self.assertEqual(self.e["eg_today_import_15min_wh"].extra_state_attributes["raw_wh"], [1, 2])
        self.assertFalse(self.e["eg_name"].available)

    def test_stale(self):
        self.send()
        self.now = 181
        self.send()
        self.assertEqual(self.r.state, "stale")
        self.assertFalse(self.e["home_live_w"].available)
        self.assertEqual(self.r.duplicates, 1)

    def test_clock_fallback(self):
        self.send()
        self.now = 60
        self.send(ts="202610250200")
        self.assertEqual(self.r.state, "source_time_reversed")
        self.now = 190
        self.send(ts="202610250203")
        self.assertTrue(self.r.fresh())

    def test_midnight_and_spring(self):
        for i, stamp in enumerate(["202603282359","202603290000","202603290159","202603290300"]):
            self.now += 60
            self.send(ts=stamp, home_today_energy_import_wh=100 if not i else 0)
            self.assertEqual(self.r.source_stamp, stamp)
        self.assertEqual(self.e["home_today_energy_import_wh"].native_value, 0)

    async def test_disconnect_reopen(self):
        self.send()
        self.os.read.side_effect = OSError()
        self.r.read_ready()
        self.assertEqual(self.r.state, "disconnected")
        self.assertFalse(self.r.data)
        self.os.read.side_effect = None
        self.os.open.side_effect = [OSError(), 99999]
        async def tick(_):
            if self.r.fd is not None:
                self.send(ts="202610250300")
                self.assertTrue(self.r.fresh())
                raise asyncio.CancelledError
        with patch.object(reader.asyncio, "sleep", tick):
            with self.assertRaises(asyncio.CancelledError):
                await self.r.run()
        self.assertEqual(self.os.open.call_count, 2)
        self.assertIsNone(self.r.fd)
        self.os.write.assert_not_called()

    async def test_privacy(self):
        self.send(eg_name="SYNTHETIC")
        self.hass.data["smongle_buddy"] = self.r
        out = await diagnostics.async_get_config_entry_diagnostics(self.hass, None)
        self.assertEqual(set(out), {"active","state","accepted","rejected","duplicates","discarded"})
        with self.assertLogs(reader.LOG) as logs:
            self.send(status="SYNTHETIC")
        self.assertNotIn("SYNTHETIC", str(logs.output)+str(out))
        self.assertEqual(self.r.accepted, 1)

    async def test_flows(self):
        f = config_flow.ConfigFlow()
        async def job(fn):
            return [PORT]
        f.hass = NS(async_add_executor_job=job)
        self.assertIn("serial_port", (await f.async_step_user())["data_schema"])
        self.assertTrue((await f.async_step_user({"manual":"/etc/test"}))["errors"])
        for flag in [False, True]:
            res = await f.async_step_user({"manual":PORT, "community":flag})
            self.assertEqual(len(sensor.selected(NS(data=res["data"], options={}))), 25 if flag else 17)
        self.assertEqual(f.uid, "buddy_usb")
        f.duplicate = True
        with self.assertRaises(ValueError):
            await f.async_step_import({"serial_port":PORT})

    async def test_legacy(self):
        res = await config_flow.ConfigFlow().async_step_import({"serial_port":PORT})
        entry = NS(data=res["data"], options={})
        self.assertEqual(len(sensor.selected(entry)), 25)
        self.assertEqual(len(self.e), 25)
        for k, entity in self.e.items():
            self.assertEqual(entity._attr_unique_id, "smongle_buddy_usb_"+k)
            self.assertEqual(entity._attr_device_info["identifiers"], {("smongle_buddy","buddy_usb")})
        flow = config_flow.Options()
        flow.config_entry = entry
        entry.options = (await flow.async_step_init({"serial_port":PORT,"community":False}))["data"]
        self.assertEqual(len(sensor.selected(entry)),17)

    def test_languages(self):
        for lang in ["de","en"]:
            data = json.loads((D/f"translations/{lang}.json").read_text(encoding="utf8"))
            self.assertEqual(set(data["entity"]["sensor"]), set(self.e))


    def test_port_filter(self):
        for bad in ["", "/dev/serial/by-id/..", "/dev/ttyUSB0/../x", "/tmp/file", None]:
            self.assertFalse(ports.valid(bad))
        alias = "/dev/serial/by-id/demo"
        with patch.object(ports.glob, "glob", side_effect=[[alias], [], [], [PORT]]), patch.object(
            ports.os.path, "realpath", return_value=PORT
        ):
            self.assertEqual(ports.ports(), [alias])

    def test_no_community_retention(self):
        self.r.entities = [e for k,e in self.e.items() if not k.startswith("eg_")]
        self.send(eg_name="SYNTHETIC", eg_live_w=100)
        self.assertFalse(any(k.startswith("eg_") for k in self.r.data))
        self.assertTrue(self.e["home_live_w"].available)

    def test_empty_and_recovery(self):
        self.send()
        self.os.read.return_value = b""
        self.r.read_ready()
        self.assertIsNone(self.r.fd)
        self.assertEqual(self.r.source_stamp, "202610250259")
        self.assertFalse(self.e["home_counter_import_wh"].available)

    def test_all_intervals_and_silence(self):
        for minutes in range(1, 16):
            with self.subTest(minutes=minutes):
                self.now = 0
                self.r = reader.Reader(self.hass, PORT, minutes)
                self.r.entities = [sensor.BuddySensor(self.r, f) for f in sensor.FIELDS]
                self.r.fd = 99999
                self.r.opened = 0
                self.now = minutes * 120 + 61
                self.r.monitor()
                self.assertEqual(self.r.state, "stale")
                self.send(ts="202601010000")
                self.now += minutes * 60
                self.r.monitor()
                self.assertTrue(self.r.entities[0].available)
                self.send(ts=f"2026010100{minutes:02}")
                self.now += 2 * minutes * 60 + 60
                self.r.monitor()
                self.assertTrue(self.r.fresh())
                self.send(ts=f"2026010100{minutes:02}")
                self.now += 1
                self.r.monitor()
                self.assertFalse(self.r.entities[0].available)
                self.assertEqual(self.r.state, "stale")
                meta = self.r.entities[-1].extra_state_attributes
                self.assertTrue(meta["usb_connected"])
                self.assertEqual(meta["measurement_age_seconds"], 120 * minutes + 61)
                self.send(ts="202601010100")
                self.assertTrue(self.r.fresh())
                self.r.close()
                self.assertFalse(self.r.timing()["usb_connected"])
                self.assertFalse(self.r.fresh())
                self.now += 5
                self.r.fd = 99999
                self.r.opened = self.now
                self.r.set_state("waiting")
                self.send(ts="202601010100")
                self.assertFalse(self.r.fresh())
                self.assertEqual(self.r.age(), 5)
                self.send(ts="202601010101")
                self.assertEqual(self.r.age(), 0)
                self.assertTrue(self.r.fresh())

    async def test_interval_forms(self):
        flow = config_flow.ConfigFlow()
        opt = config_flow.Options()
        opt.config_entry = NS(data={"serial_port": PORT}, options={})
        async def job(fn):
            return []
        flow.hass = NS(async_add_executor_job=job)
        for minutes in range(1, 16):
            fields = {"serial_port": PORT, "push_interval": minutes}
            for step in (flow.async_step_user, flow.async_step_import, opt.async_step_init):
                self.assertEqual((await step(fields))["data"]["push_interval"], minutes)
        for bad in [0, -1, 16, True, 2.5, "1"]:
            fields = {"serial_port": PORT, "push_interval": bad}
            self.assertEqual((await flow.async_step_user(fields))["errors"]["base"], "invalid_interval")
            self.assertEqual((await opt.async_step_init(fields))["errors"]["base"], "invalid_interval")
            self.assertEqual((await flow.async_step_import(fields))["reason"], "invalid_interval")
        self.assertEqual(self.r.timeout, 180)

    def test_serial_readback(self):
        serial_settings.configure(99999)
        self.assertEqual(self.attrs[4:6], [4098, 4098])
        self.assertEqual(self.attrs[2] & (48 | 256 | 512 | 64 | 4096), 48)
        self.assertEqual(self.attrs[0] & 7, 0)
        serial_settings.termios.tcsetattr.side_effect = None
        for index, value in [(4, 13), (5, 13), (2, 0), (2, 48 | 64), (2, 48 | 256)]:
            previous = self.attrs[index]
            self.attrs[index] = value
            with self.assertRaises(OSError):
                serial_settings.configure(99999)
            self.attrs[index] = previous

    async def test_usb_configuration_retry(self):
        self.r.close()
        attempts = 0
        async def tick(_):
            nonlocal attempts
            attempts += 1
            if attempts == 1:
                self.assertIsNone(self.r.fd)
                self.assertEqual(self.r.state, "disconnected")
                self.os.close.assert_called_with(99999)
            else:
                self.assertEqual(self.r.state, "waiting")
                raise asyncio.CancelledError
        with patch.object(reader, "configure", side_effect=[OSError(), None]) as cfg, patch.object(
            reader.asyncio, "sleep", tick
        ):
            with self.assertRaises(asyncio.CancelledError):
                await self.r.run()
            self.assertEqual(cfg.call_count, 2)

    def test_age_updates_only_connection(self):
        self.send()
        for e in self.r.entities:
            e.hass = self.hass
            e.entity_id = e.key
            e.async_write_ha_state = Mock()
        self.now = 59
        self.r.monitor()
        self.e["connection"].async_write_ha_state.assert_not_called()
        self.now = 60
        self.r.monitor()
        self.e["connection"].async_write_ha_state.assert_called_once()
        self.e["home_live_w"].async_write_ha_state.assert_not_called()
        self.os.read.side_effect = OSError()
        self.r.read_ready()
        self.now = 120
        self.r.monitor()
        meta = self.e["connection"].extra_state_attributes
        self.assertEqual(meta["measurement_age_seconds"], 120)
        self.assertFalse(meta["usb_connected"])
        self.assertEqual(self.r.state, "disconnected")

    def test_stream(self):
        f = p.Frames()
        for i in range(20000):
            raw = json.dumps(packet(home_live_w=i)).encode()
            self.assertEqual(p.decode_packet(f.feed(raw, i)[0])["home_live_w"], i)
            self.assertFalse(f.buf)
        self.assertEqual(f.discarded, 0)


if __name__ == "__main__":
    unittest.main()
