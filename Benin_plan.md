# Benin – Plan

The brief for Benin's country map in Gaia Quest ([jobs/overnight_v22.md](jobs/overnight_v22.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **12 departments.** Names in French, with and without accents, and English. `unit`: **"Departments"**.
- Littoral (Cotonou, 79 km²) needed no circle (a tap test). Porto-Novo, the capital, and Cotonou, the seat of government, are both on the country card already.

## Wiring

`COUNTRY_MAPS.BEN`; projection: transverse Mercator on 2.3°E; listed in Africa.

## Data

- Shapes: Natural Earth's 12 (public domain; geoBoundaries' are the same).
- Population and areas: INStaD, the 2013 census (RGPH-4; the table in "Departments of Benin"), **the latest official figures by department** (INStaD's revised projections of 2022 are national only: searched 2026-12-06); they add up to 9,983,884 (the census's national total is 10,008,749).
- **No games 5 and 6** (the departments have no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Benin's three: old kingdom (Dahomey, Porto-Novo, Allada, Kétou, Nikki...); Vodun site or festival; main ethnic group (Fon, Yoruba, Bariba...). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py bj` (config, parts and facts in
`tools/bj_facts.py`; data in `data/bj-states.json`, `data/bj-parts.json`, `data/bj-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps bj`: 12 parts, 12 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); a tap on Littoral (Cotonou) opens its card.
