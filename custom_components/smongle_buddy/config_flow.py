from homeassistant import config_entries
from homeassistant.core import callback
import voluptuous as vol

from .ports import ports, valid


INTERVALS = tuple(range(1, 16))


def valid_interval(data):
    value = data.get("push_interval", 1)
    return type(value) is int and value in INTERVALS


class ConfigFlow(config_entries.ConfigFlow, domain="smongle_buddy"):
    VERSION = 1

    @staticmethod
    @callback
    def async_get_options_flow(config_entry):
        return Options()

    async def async_step_import(self, user_input):
        await self.async_set_unique_id("buddy_usb")
        self._abort_if_unique_id_configured()
        path = user_input.get("serial_port")
        if not valid(path):
            return self.async_abort(reason="invalid_port")
        if not valid_interval(user_input):
            return self.async_abort(reason="invalid_interval")
        return self.async_create_entry(title="Smongle Buddy USB", data={
            "serial_port": path, "push_interval": user_input.get("push_interval", 1)})

    async def async_step_user(self, user_input=None):
        await self.async_set_unique_id("buddy_usb")
        self._abort_if_unique_id_configured()
        errors = {}
        if user_input is not None:
            manual = user_input.get("manual", "").strip()
            path = manual or user_input.get("serial_port")
            if valid(path) and valid_interval(user_input):
                return self.async_create_entry(title="Smongle Buddy USB", data={
                    "push_interval": user_input.get("push_interval", 1),
                    "serial_port": path, "community": user_input.get("community", False)})
            errors["base"] = "invalid_interval" if valid(path) else "invalid_port"
        choices = await self.hass.async_add_executor_job(ports)
        schema = {}
        if choices:
            schema[vol.Optional("serial_port")] = vol.In(choices)
        schema[vol.Optional("manual")] = str
        schema[vol.Required("push_interval", default=1)] = vol.In(INTERVALS)
        schema[vol.Required("community", default=False)] = bool
        return self.async_show_form(step_id="user", data_schema=vol.Schema(schema), errors=errors)


class Options(config_entries.OptionsFlow):
    async def async_step_init(self, user_input=None):
        entry = self.config_entry
        if user_input is not None and valid(user_input.get("serial_port")) and valid_interval(user_input):
            return self.async_create_entry(title="", data=user_input)
        return self.async_show_form(step_id="init", data_schema=vol.Schema({
            vol.Required("serial_port", default=entry.options.get("serial_port", entry.data["serial_port"])): str,
            vol.Required("push_interval", default=entry.options.get(
                "push_interval", entry.data.get("push_interval", 1))): vol.In(INTERVALS),
            vol.Required("community", default=entry.options.get("community", entry.data.get("community", True))): bool,
        }), errors={} if user_input is None else {
            "base": "invalid_interval" if valid(user_input.get("serial_port")) else "invalid_port"})
