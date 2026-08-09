"""Constants voor de WattWachters-integratie (REST-variant)."""
from datetime import timedelta

DOMAIN = "wattwachters"

CONF_DORP = "dorp"

API_BASE = "https://api.wattwachters.nl/v1/advies"
UPDATE_INTERVAL = timedelta(seconds=30)  # ruim binnen de 60/minuut-limiet van de API

# Naamgevingspatroon (vastgelegd besluit, zelfde credentials als MQTT):
# account WattWachter_<Dorp>, wachtwoord <Dorp>MQTT.
def username_for(dorp: str) -> str:
    return f"WattWachter_{dorp}"


def password_for(dorp: str) -> str:
    return f"{dorp}MQTT"


def area_for(dorp: str) -> str:
    return dorp.lower()


SENSOR_VELDEN = {
    "niveau": {"naam": "Netstatus niveau", "pad": ("netstatus", "niveau"), "unit": None},
    "label": {"naam": "Netstatus", "pad": ("netstatus", "label"), "unit": None},
    "congestie_niveau": {"naam": "Congestieniveau", "pad": ("netstatus", "congestie_niveau"), "unit": None},
    "tarief_niveau": {"naam": "Tariefniveau", "pad": ("netstatus", "tarief_niveau"), "unit": None},
    "belasting_percentage": {"naam": "Belasting", "pad": ("netstatus", "belasting_percentage"), "unit": "%"},
    "vrije_marge_kw": {"naam": "Vrije marge", "pad": ("netstatus", "vrije_marge_kw"), "unit": "kW"},
    "aantal_actieve_maatregelen": {"naam": "Actieve bijstuurders", "pad": ("netstatus", "aantal_actieve_maatregelen"), "unit": None},
    "advies_batterij": {"naam": "Advies batterij", "pad": ("advies", "batterij"), "unit": None},
    "advies_laadpaal": {"naam": "Advies laadpaal", "pad": ("advies", "laadpaal"), "unit": None},
    "advies_warmtepomp": {"naam": "Advies warmtepomp", "pad": ("advies", "warmtepomp_delta_c"), "unit": "°C"},
    "geldig_tot": {"naam": "Advies geldig tot", "pad": ("geldig_tot",), "unit": None},
}
