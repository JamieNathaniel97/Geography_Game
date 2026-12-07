# Trinidad and Tobago – Plan

The brief for Trinidad and Tobago's country map in Gaia Quest ([jobs/overnight_v30.md](jobs/overnight_v30.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **15 parts**: Trinidad's 14 municipalities (2 cities, 5 boroughs and the regional corporations, as the census lists them) and **Tobago** (the House of Assembly). Circles for Port of Spain, Arima and San Fernando. English names. `unit`: **"Municipalities"**.

## Wiring

`COUNTRY_MAPS.TTO`; projection: transverse Mercator on 61.25°W; listed in North America.

## Data

- Shapes: Natural Earth's 16 with East and West Tobago merged (public domain; geoBoundaries' 14 leave out Arima).
- Population: the Central Statistical Office, **the 2011 census** (the latest; as listed in the municipalities article, Tobago from Wikidata); they add up to 1,328,019, the census total. Areas: the same source. (citypopulation.de's page wouldn't load.)
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Trinidad and Tobago's three: carnival, steelpan or calypso; nature (the Pitch Lake, Buccoo Reef, the Main Ridge, Matura's turtles); oil, gas or industry (Point Lisas, Atlantic LNG). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py tt` (config, parts and facts in
`tools/tt_facts.py`; data in `data/tt-states.json`, `data/tt-parts.json`, `data/tt-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps tt`: 15 parts, 15 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, the Port of Spain, Arima and San Fernando circles and a Tobago tap, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
