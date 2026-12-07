# Luxembourg – Plan

The brief for Luxembourg's country map in Gaia Quest ([jobs/overnight_v28.md](jobs/overnight_v28.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **12 cantons** (the 3 districts were abolished in 2015; the 100 communes for later). Names in English (the French forms) with the German and Luxembourgish ones; Luxembourgish on the cards. `unit`: **"Cantons"**.

## Wiring

`COUNTRY_MAPS.LUX`; projection: transverse Mercator on 6.1°E; listed in Europe.

## Data

- Shapes: geoBoundaries LUX ADM1 (from OpenStreetMap: ODbL, credited), the 12; fitted to Natural Earth's outline (Natural Earth has the 3 old districts). Landlocked.
- Population: STATEC, **1 January 2026** (as on Wikidata); they add up to 690,959, the national total. Areas: measured from the shapes.
- **No games 5 and 6** (only one canton's coat of arms on Commons).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Luxembourg's three: castle (Vianden, Clervaux, the Bock casemates); valley or forest (the Moselle, the Müllerthal, the Ardennes); wine or banking. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py lu` (config, parts and facts in
`tools/lu_facts.py`; data in `data/lu-states.json`, `data/lu-parts.json`, `data/lu-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps lu`: 12 parts, 12 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, Luxembourg, Vianden and Esch taps, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
