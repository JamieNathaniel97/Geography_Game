# South Sudan – Plan

The brief for South Sudan's country map in Gaia Quest ([jobs/overnight_v24.md](jobs/overnight_v24.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **12 parts:** the 10 states and the 2 administrative areas restored in 2020 (Greater Pibor, Ruweng). **Abyei** (claimed by both Sudans) grey, untappable and opening its dispute card, as on Sudan's map; the Ilemi Triangle (Kenya-administered) is outside the parts. Names in English. `unit`: **"States and areas"**.
- Independence (2011) and the civil war: the country card stands.

## Wiring

`COUNTRY_MAPS.SSD`; projection: transverse Mercator on 30°E; listed in Africa.

## Data

- Shapes: geoBoundaries SSD ADM2 (OCHA, 2020; CC BY 3.0 IGO, credited on the map), the 78 counties dissolved into the 10 states and the 2 areas (Greater Pibor: Pibor and Pochalla, from Jonglei; Ruweng: Pariang and Abiemnhom, from Unity); fitted to Natural Earth's outline (`FILL_A3`, with Natural Earth's own code for South Sudan, SDS). Abyei from the disputes layer (`DISPUTED`).
- Population and areas: the 2010 projections of the Southern Sudan Centre for Census, Statistics and Evaluation (Statistical Yearbook 2010, from the 2008 census, the last; the table in "States of South Sudan"); the 12 add up to 8,923,553 (Abyei's 124,390 left out). Ruweng's area (blank in the table) measured from its counties, 11,377 km², and taken off Unity's.
- Builder: grey disputed areas cut out of the parts can leave lines behind; only polygons now go on to the clean-up (Sudan, Moldova, Bosnia, Costa Rica, Equatorial Guinea and Nepal rebuild byte for byte the same).
- **Games 5 and 6 off** (the 10 state flags show on their cards; the two areas have none).

## Learning card

Name, kind, capital, population, area and rank, and the state flag. **More facts (approved by the user):** the 17 shared ones and South Sudan's three: wetland or wildlife (the Sudd, the antelope migration...); main ethnic group (Dinka, Nuer, Shilluk, Murle...); river or oil. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py ss` (config, parts and facts in
`tools/ss_facts.py`; data in `data/ss-states.json`, `data/ss-parts.json`, `data/ss-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps ss`: 12 parts, 12 opening their card, names accepted for another part: none, capitals without a dot: none, 10 flags (all load), tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); a tap on Abyei opens its dispute card and it isn't a part; taps on Central Equatoria, Greater Pibor and Ruweng open their cards.
