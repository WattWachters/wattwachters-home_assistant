"""Config flow voor WattWachters."""
from __future__ import annotations

import logging
from typing import Any

import voluptuous as vol
from homeassistant import config_entries
from homeassistant.data_entry_flow import FlowResult

from .const import CONF_DORP, DOMAIN, dorp_namen

_LOGGER = logging.getLogger(__name__)


class WattwachtersConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Config flow voor WattWachters — keuzelijst met bekende dorpen, geen vrije tekst
    (voorkomt typefouten die tot een niet-bestaand account/verwarrende foutmelding leiden)."""

    VERSION = 1

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        if user_input is not None:
            dorp = user_input[CONF_DORP]
            await self.async_set_unique_id(dorp.lower())
            self._abort_if_unique_id_configured()
            return self.async_create_entry(
                title=f"WattWachters NL ({dorp})",
                data={CONF_DORP: dorp},
            )

        schema = vol.Schema(
            {vol.Required(CONF_DORP): vol.In(dorp_namen())}
        )
        return self.async_show_form(step_id="user", data_schema=schema)
