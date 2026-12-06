# Niger – Plan

The brief for Niger's country map in Gaia Quest ([jobs/overnight_v21.md](jobs/overnight_v21.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **8 parts:** the 7 regions and the Niamey capital district. Names in French and English, with and without accents; Hausa on the cards (Yankin Agadez...). `unit`: **"Regions"**.
- Niamey needed no circle (a tap test). The 2023 coup: the country card's government line ("Military junta"), nothing drawn.

## Wiring

`COUNTRY_MAPS.NER`; projection: transverse Mercator on 8.5°E; listed in Africa.

## Data

- Shapes: OpenStreetMap's 8 (ODbL, credited on the map; geoBoundaries has only 6); Niamey cut out of Tillabéri (`CARVE`: OpenStreetMap's region has no hole for it) and fitted to Natural Earth's outline (`FILL_A3`). Landlocked: the Niger and Lake Chad from the high-resolution shoreline.
- Population and areas: INS Niger's 2020 estimates by region (the table in "Regions of Niger"), the latest set for all eight (the census is 2012; Wikidata has a 2024 figure for Niamey only); they add up to 24,166,090.
- **No games 5 and 6** (the regions have no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Niger's
three: desert or mountains (the Ténéré, the Aïr); main ethnic group (Hausa, Zarma, Tuareg, Kanuri...); trade or festival
town (Agadez, the Cure Salée, Maradi...). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py ne` (config, parts and facts in
`tools/ne_facts.py`; data in `data/ne-states.json`, `data/ne-parts.json`, `data/ne-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps ne`: 8 parts, 8 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); a tap on Niamey opens its card.
