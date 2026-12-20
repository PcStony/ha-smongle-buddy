async def async_get_config_entry_diagnostics(hass, entry):
    reader = hass.data.get("smongle_buddy")
    if reader is None:
        return {"active": False}
    return {"active": True, "state": reader.state, "accepted": reader.accepted,
            "rejected": reader.rejected, "duplicates": reader.duplicates,
            "discarded": reader.frames.discarded}
