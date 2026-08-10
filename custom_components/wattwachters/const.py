"""Constants voor de WattWachters-integratie (REST-variant)."""
from datetime import timedelta

DOMAIN = "wattwachters"

CONF_DORP = "dorp"

API_BASE = "https://api.wattwachters.nl/v1/advies"
UPDATE_INTERVAL = timedelta(seconds=30)  # ruim binnen de 60/minuut-limiet van de API

# Vaste, expliciete lijst van bekende dorpen — GEEN vrije tekstinvoer meer.
# Reden: een vrij tekstveld liet typefouten toe (bv. "Elecom" i.p.v. "Ellecom"),
# wat via het username_for/password_for-patroon een niet-bestaand account opleverde
# en een verwarrende "ongeldige inloggegevens"-foutmelding gaf voor iets wat de
# gebruiker zelf nooit heeft ingetypt. Met een keuzelijst is dat onmogelijk.
#
# De credentials zijn bewust niet geheim (open, laagdrempelig ontwerp — zie
# de deelnemer-handleidingen) en staan daarom gewoon direct in deze lijst,
# in plaats van via een patroon te worden afgeleid uit vrije tekst.
DORPEN = {
    "Ellecom": {
        "username": "WattWachter_Ellecom",
        "password": "EllecomMQTT",
        "area": "ellecom",
    },
}


def dorp_namen() -> list[str]:
    return list(DORPEN.keys())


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
