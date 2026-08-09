"""Sensor-platform voor WattWachters (REST-variant)."""
from __future__ import annotations

import logging

from homeassistant.components.sensor import SensorEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers.entity import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import CONF_DORP, DOMAIN, SENSOR_VELDEN
from .coordinator import WattwachtersCoordinator

_LOGGER = logging.getLogger(__name__)


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    coordinator: WattwachtersCoordinator = hass.data[DOMAIN][entry.entry_id]

    aangemaakt: set[str] = set()

    @callback
    def _sync_entiteiten() -> None:
        nieuwe = [
            wc_id for wc_id in coordinator.data.keys() if wc_id not in aangemaakt
        ]
        if not nieuwe:
            return
        entities = [
            WattwachtersSensor(coordinator, wc_id, veld, info)
            for wc_id in nieuwe
            for veld, info in SENSOR_VELDEN.items()
        ]
        aangemaakt.update(nieuwe)
        async_add_entities(entities)

    _sync_entiteiten()  # data van de eerste refresh (al gebeurd in __init__) meteen verwerken
    entry.async_on_unload(coordinator.async_add_listener(_sync_entiteiten))


class WattwachtersSensor(CoordinatorEntity[WattwachtersCoordinator], SensorEntity):
    """Eén sensorveld van één wijkcentrale."""

    def __init__(
        self,
        coordinator: WattwachtersCoordinator,
        wc_id: str,
        veld: str,
        info: dict,
    ) -> None:
        super().__init__(coordinator)
        self._wc_id = wc_id
        self._pad = info["pad"]

        self._attr_name = info["naam"]
        self._attr_native_unit_of_measurement = info["unit"]
        self._attr_unique_id = f"wattwachters_{wc_id}_{veld}"

        naam_wc = coordinator.data.get(wc_id, {}).get("naam", wc_id)
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, wc_id)},
            name=f"Wijkcentrale {naam_wc}",
            manufacturer="WattWachters",
            model="Virtuele LIP",
        )

    @property
    def available(self) -> bool:
        return self.coordinator.last_update_success and self._wc_id in self.coordinator.data

    @property
    def native_value(self):
        bericht = self.coordinator.data.get(self._wc_id)
        if bericht is None:
            return None
        waarde = bericht
        for stap in self._pad:
            if not isinstance(waarde, dict):
                return None
            waarde = waarde.get(stap)
        return waarde
