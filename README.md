# WattWachters NL Home Assistant Integratie (REST-variant)

Een Home Assistant custom integration die de WattWachters REST-API pollt (elke 30 seconden). Geen MQTT, geen broker-conflicten, geen extra dependencies buiten wat Home Assistant al standaard meelevert.

*(Heet bewust "WattWachters NL" — er bestaat ook een niet-gerelateerd Duits product "WattWächter" met een eigen Home Assistant-koppeling; deze naam voorkomt verwarring in de HACS/integratie-zoeklijst.)*

## Installatie via HACS (aanbevolen)

1. HACS → **Integraties** → rechtsboven de drie puntjes → **Aangepaste repositories**
2. URL: `https://github.com/WattWachters/wattwachters-home-assistant`, categorie: **Integratie**
3. Zoek daarna in HACS naar **WattWachters NL** → **Download**
4. Herstart Home Assistant
5. Ga verder bij "Koppelen" hieronder

## Installatie handmatig (zonder HACS)

1. Kopieer de map `custom_components/wattwachters/` naar de `custom_components`-map van je Home Assistant-installatie.
2. Herstart Home Assistant.
3. Ga verder bij "Koppelen" hieronder.

## Koppelen

1. **Instellingen** → **Apparaten & diensten** → **Integratie toevoegen** → zoek **WattWachters NL**.
2. Kies je **stad/dorp uit de keuzelijst** (op dit moment alleen Ellecom beschikbaar — meer dorpen volgen).
3. Klaar. Binnen enkele seconden verschijnt het apparaat "Wijkcentrale \<naam\>" met alle sensoren.

## Hoe het werkt

- Bevraagt `https://api.wattwachters.nl/v1/advies` elke 30 seconden (HTTP Basic Auth, credentials komen uit een vaste, in de code opgenomen lijst per dorp — geen vrije tekstinvoer, dus geen typefouten mogelijk).
- Gebruikt Home Assistant's eigen `aiohttp`-sessie — geen extra Python-dependencies nodig.
- Entiteiten worden dynamisch aangemaakt zodra een wijkcentrale in de API-respons verschijnt.
- Beschikbaarheid volgt de laatste succesvolle API-aanroep (`coordinator.last_update_success`).

## Nieuw dorp toevoegen (voor beheerders van deze repo)

Voeg een regel toe aan `DORPEN` in `custom_components/wattwachters/const.py`:
```python
"Dieren": {
    "username": "WattWachter_Dieren",
    "password": "DierenMQTT",
    "area": "dieren",
},
```
Geen andere code hoeft aangepast — de dropdown in de config flow leest deze lijst automatisch uit.

## Waarom REST in plaats van MQTT

Deze integratie maakt hoe dan ook een eigen verbinding, los van Home Assistant's ingebouwde MQTT-integratie — dus het "broker-conflict"-probleem (bijvoorbeeld met Zigbee2MQTT) is bij beide varianten al opgelost. REST is gekozen omdat het:
- geen extra dependency (`paho-mqtt`) vergt — `aiohttp` zit al in elke Home Assistant-installatie
- geen threading-laag nodig heeft om een los MQTT-netwerkthread aan de Home Assistant event loop te koppelen (foutgevoeliger, moeilijker te testen)
- hergebruikt de REST-API die al volledig getest is (auth, rate limiting, caching)

Het compromis: bij een acuut spoedbericht duurt het tot 30 seconden voordat dat zichtbaar is (i.p.v. seconden bij MQTT) — in de praktijk een klein verschil.

## Vereisten

- Home Assistant (recente versie, Python 3.11+)
- Werkende internetverbinding naar `api.wattwachters.nl` (poort 443, HTTPS)
- Geen los account nodig — je kiest je dorp uit een keuzelijst, credentials zitten er al bij in.

## Bekende beperkingen (v1.1)

- Eén integratie-instance per dorp. Meerdere dorpen? Voeg de integratie meerdere keren toe.
- Momenteel is alleen **Ellecom** beschikbaar in de keuzelijst. Nieuwe dorpen moeten worden toegevoegd aan `const.py` (zie hierboven) en vergen een nieuwe release.
- **Nog niet getest tegen een echte Home Assistant-installatie** — de code is syntactisch gecontroleerd en de onderliggende logica (auth, response-parsing) is gevalideerd tegen het bekende API-formaat, maar een eerste live-installatie kan nog kinderziektes aan het licht brengen.
