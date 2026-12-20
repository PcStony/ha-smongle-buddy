"""Local USB integration; no broker, cloud calls or restored live values."""
from homeassistant import config_entries

async def async_setup(hass, config):
    if "smongle_buddy" not in config:
        return True
    settings = config.get("smongle_buddy", {})
    if not isinstance(settings, dict) or not isinstance(settings.get("serial_port"), str):
        return False
    hass.async_create_task(hass.config_entries.flow.async_init("smongle_buddy", context={"source": config_entries.SOURCE_IMPORT}, data=settings))
    return True

async def async_setup_entry(hass, entry):
    entry.async_on_unload(entry.add_update_listener(_reload))
    await hass.config_entries.async_forward_entry_setups(entry, ["sensor"])
    return True

async def async_unload_entry(hass, entry):
    unloaded = await hass.config_entries.async_unload_platforms(entry, ["sensor"])
    if unloaded:
        reader = hass.data.pop("smongle_buddy", None)
        if reader:
            reader.stop(None)
        hass.services.async_remove("smongle_buddy", "restart_reader")
    return unloaded


async def _reload(hass, entry):
    await hass.config_entries.async_reload(entry.entry_id)
