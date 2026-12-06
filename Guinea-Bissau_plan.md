# Guinea-Bissau – Plan

The brief for Guinea-Bissau's country map in Gaia Quest ([jobs/overnight_v22.md](jobs/overnight_v22.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **9 parts:** the 8 regions and the autonomous sector of Bissau. Names in Portuguese, with and without accents, and English. `unit`: **"Regions"**.
- Bissau needed no circle and the Bijagós islands no oval: taps on Bissau, Orango and Bubaque (Bolama region) pass at every zoom.

## Wiring

`COUNTRY_MAPS.GNB`; projection: transverse Mercator on 15°W; listed in Africa.

## Data

- Shapes: Natural Earth's 9 (public domain; geoBoundaries' are ODbL).
- Population: INE Guiné-Bissau's projections for 2026 (the projections report of November 2022, table 14, from the 2009 census); they add up to the national projection, 1,890,252. Areas: the regions table in "Regions of Guinea-Bissau".
- **No games 5 and 6** (the regions have no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Guinea-Bissau's three: island or archipelago (the Bijagós...); main ethnic group (Balanta, Fula, Mandinka, Papel...); cashews or other crop. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py gw` (config, parts and facts in
`tools/gw_facts.py`; data in `data/gw-states.json`, `data/gw-parts.json`, `data/gw-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps gw`: 9 parts, 9 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); taps on Bissau and on two Bijagós islands (Orango, Bubaque) open Bissau's and Bolama's cards.
