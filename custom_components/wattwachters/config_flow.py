"""Config flow voor WattWachters."""
from __future__ import annotations

import logging
from typing import Any

import voluptuous as vol
from homeassistant import config_entries
from homeassistant.data_entry_flow import FlowResult

from .const import CONF_DORP, DOMAIN

_LOGGER = logging.getLogger(__name__)

STEP_USER_DATA_SCHEMA = vol.Schema({vol.Required(CONF_DORP): str})


class WattwachtersConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Config flow voor WattWachters — vraagt alleen om Stad/dorp."""

    VERSION = 1

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        errors: dict[str, str] = {}

        if user_input is not None:
            dorp = user_input[CONF_DORP].strip()
            if not dorp:
                errors["base"] = "leeg"
            else:
                await self.async_set_unique_id(dorp.lower())
                self._abort_if_unique_id_configured()
                return self.async_create_entry(
                    title=f"WattWachters ({dorp})",
                    data={CONF_DORP: dorp},
                )

        return self.async_show_form(
            step_id="user",
            data_schema=STEP_USER_DATA_SCHEMA,
            errors=errors,
        )
