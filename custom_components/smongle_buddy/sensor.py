import asyncio
from homeassistant.components.sensor import SensorEntity
from homeassistant.const import EVENT_HOMEASSISTANT_STOP
from homeassistant.helpers.entity import EntityCategory

from .fields import FIELDS
from .protocol import number
from .reader import Reader

DOMAIN = "smongle_buddy"


def selected(entry):
    # Old entries never stored community preferences.
    eg = entry.options.get("community", entry.data.get("community", True))
    return [f for f in FIELDS if eg or not f[0].startswith("eg_")]


async def async_setup_entry(hass, entry, add_entities):
    discovery_info = entry.data
    if not discovery_info:
        return
    if DOMAIN in hass.data:
        return
    reader = Reader(
        hass, entry.options.get("serial_port", discovery_info["serial_port"]),
        entry.options.get("push_interval", discovery_info.get("push_interval", 1)),
    )
    hass.data[DOMAIN] = reader
    reader.entities = [BuddySensor(reader, field) for field in selected(entry)]
    add_entities(reader.entities)
    entry.async_on_unload(hass.bus.async_listen_once(EVENT_HOMEASSISTANT_STOP, reader.stop))
    reader.task = hass.async_create_background_task(reader.run(), "Smongle Buddy USB reader")
    async def restart_reader(call):
        async with reader.restart_lock:
            reader.task.cancel()
            try:
                await reader.task
            except asyncio.CancelledError:
                pass
            if reader.stopped:
                return
            reader.last_fresh = None
            reader.data = {}
            reader.set_state("waiting")
            reader.notify()
            reader.task = hass.async_create_background_task(reader.run(), "Smongle Buddy USB reader")
    hass.services.async_register(DOMAIN, "restart_reader", restart_reader)

class BuddySensor(SensorEntity):
    _attr_should_poll = False

    def __init__(self, reader, field):
        self.reader = reader
        self.key, name, unit, device, state, self.divisor, diagnostic = field
        self._attr_has_entity_name = True
        self._attr_translation_key = self.key
        self._attr_entity_registry_enabled_default = self.key not in (
            "eg_name", "eg_today_import_15min_wh", "eg_today_export_15min_wh", "last_update"
        )
        self._attr_unique_id = "smongle_buddy_usb_" + self.key
        self._attr_native_unit_of_measurement = unit
        self._attr_device_class = device
        self._attr_state_class = state
        if diagnostic:
            self._attr_entity_category = EntityCategory.DIAGNOSTIC
        self._attr_device_info = {"identifiers": {(DOMAIN, "buddy_usb")}, "name": "Smongle Buddy USB", "manufacturer": "Smongle"}

    @property
    def available(self):
        if self.key == "connection":
            return True
        if self.key == "received":
            return self.reader.received is not None
        if not self.reader.fresh():
            return False
        value = self.reader.data.get(self.key)
        if self.key.endswith("15min_wh"):
            return isinstance(value, list) and len(value) <= 200 and all(number(v) for v in value)
        if self._attr_native_unit_of_measurement is not None:
            return number(value)
        return isinstance(value, str) and len(value) <= 255

    @property
    def native_value(self):
        if self.key == "connection":
            return self.reader.state
        if self.key == "received":
            return self.reader.received
        value = self.reader.data.get(self.key)
        if self.key.endswith("15min_wh"):
            return "uninterpreted" if self.available else None
        if number(value):
            return value / self.divisor
        return value if isinstance(value, str) else None

    @property
    def extra_state_attributes(self):
        if self.key == "connection":
            return {"accepted_packets": self.reader.accepted, "rejected_packets": self.reader.rejected, "discarded_frames": self.reader.frames.discarded, "duplicate_source_timestamps": self.reader.duplicates, **self.reader.timing()}
        if self.key.endswith("15min_wh"):
            return {"interpretation": "community aggregate; interval alignment unconfirmed", "raw_wh": self.reader.data.get(self.key) if self.available else None}
        if self.key.startswith("eg_") or self.key in ("home_live_w", "last_update"):
            return {"interpretation": "community data, not personal allocation" if self.key.startswith("eg_") else "power sign and meaning unconfirmed" if self.key == "home_live_w" else "YYYYMMDDHHMM observed; source timezone unconfirmed"}
        return None
