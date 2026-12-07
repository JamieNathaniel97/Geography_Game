# Marshall Islands – Plan

The brief for Marshall Islands' country map in Gaia Quest ([jobs/overnight_v33.md](jobs/overnight_v33.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **24 atolls and islands** (the municipalities; decided by the user 2026-12-04), each an oval, with the **Ratak** (10) and **Ralik** (14) chains as region filters. English names (Marshallese spellings). `unit`: **"Atolls"**.
- **No capital games** (`noCaps`): each municipality is its atoll.
- Bikini: the municipality is "Bikini and Kili" (geoBoundaries' shape is Bikini Atoll; its people live on Kili and Ejit); the nuclear tests are a line on its card, as are Enewetak's and Rongelap's.

## Wiring

`COUNTRY_MAPS.MHL`; projection: transverse Mercator on 166.6°E; listed in Oceania.

## Data

- Shapes: geoBoundaries MHL ADM1 (from OpenStreetMap: ODbL, credited), the 24 (Natural Earth has the 2 chains).
- Population: **the 2021 census** (as listed in "Municipalities of the Marshall Islands", citing the census report; citypopulation.de's page wouldn't load); they add up to 42,478. Areas: the same table.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, population, area and rank. **More facts (approved by the user):** the 17 shared ones and atoll, lagoon or reef (Kwajalein's lagoon); war, nuclear or ancient history (Bikini, Enewetak, Rongelap, Kwajalein, Jaluit); island life or the threat from the sea. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py mh` (config, parts and facts in
`tools/mh_facts.py`; data in `data/mh-states.json`, `data/mh-parts.json`, `data/mh-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps mh`: 24 parts, 24 opening their card, names accepted for another part: none, 0 flags, every atoll's oval tapping right at the start zoom, the chain filters (10 and 14), tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
