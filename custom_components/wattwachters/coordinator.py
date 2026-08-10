"""Coordinator die periodiek de WattWachters REST-API bevraagt."""
from __future__ import annotations

import asyncio
import logging

import aiohttp
from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .const import API_BASE, DORPEN, UPDATE_INTERVAL

_LOGGER = logging.getLogger(__name__)


class WattwachtersCoordinator(DataUpdateCoordinator[dict]):
    """Haalt periodiek /v1/advies op en houdt de laatste stand per wijkcentrale_id bij."""

    def __init__(self, hass: HomeAssistant, dorp: str) -> None:
        super().__init__(
            hass,
            _LOGGER,
            name=f"wattwachters_{dorp.lower()}",
            update_interval=UPDATE_INTERVAL,
        )
        self.dorp = dorp
        gegevens = DORPEN[dorp]
        self._auth = aiohttp.BasicAuth(gegevens["username"], gegevens["password"])

    async def _async_update_data(self) -> dict:
        session = async_get_clientsession(self.hass)
        try:
            async with asyncio.timeout(10):
                async with session.get(API_BASE, auth=self._auth) as resp:
                    if resp.status == 401:
                        raise UpdateFailed("Ongeldige inloggegevens voor de WattWachters-API")
                    if resp.status == 429:
                        raise UpdateFailed("Te veel aanvragen (rate limit) — probeert het later opnieuw")
                    if resp.status != 200:
                        raise UpdateFailed(f"Onverwachte API-status: {resp.status}")
                    berichten = await resp.json()
        except aiohttp.ClientError as err:
            raise UpdateFailed(f"Kan de WattWachters-API niet bereiken: {err}") from err
        except TimeoutError as err:
            raise UpdateFailed("Time-out bij het bevragen van de WattWachters-API") from err

        if isinstance(berichten, dict):
            berichten = [berichten]

        return {b["wijkcentrale_id"]: b for b in berichten if "wijkcentrale_id" in b}
