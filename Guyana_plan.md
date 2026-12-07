# Guyana – Plan

The brief for Guyana's country map in Gaia Quest ([jobs/overnight_v30.md](jobs/overnight_v30.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **10 regions** (numbered 1–10; the numbers accepted too). English names. `unit`: **"Regions"**.
- **Venezuela's claim to Guayana Esequiba**: the six regions west of the Essequibo are Guyana's; in Learning mode the disputes layer adds the claim to their cards (and the claim line is on each card). The Tigri area is part of East Berbice-Corentyne, likewise.

## Wiring

`COUNTRY_MAPS.GUY`; projection: transverse Mercator on 59°W; listed in South America.

## Data

- Shapes: geoBoundaries GUY ADM1 (from OpenStreetMap: ODbL, credited), the 10; fitted to Natural Earth's outline. **Natural Earth's 10 have the wrong names on the wrong shapes** (its "Mahaica-Berbice" is East Berbice-Corentyne's size): not used.
- Population: the Bureau of Statistics, **the 2022 census** (preliminary, by region; via citypopulation.de); they add up to 878,674, the census total. Areas: the same source.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Guyana's three: waterfall, river or savannah (Kaieteur, the Rupununi, Shell Beach); main people (Indo-Guyanese, Afro-Guyanese, Amerindian); oil, gold, sugar or bauxite. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py gy` (config, parts and facts in
`tools/gy_facts.py`; data in `data/gy-states.json`, `data/gy-parts.json`, `data/gy-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps gy`: 10 parts, 10 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, Cuyuni-Mazaruni, Potaro-Siparuni, Demerara-Mahaica and Upper Takutu taps (the Essequibo regions tap as Guyana's), a tap in Guayana Esequiba opening Cuyuni-Mazaruni's card with the dispute, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
