# Guinea – Plan

The brief for Guinea's country map in Gaia Quest ([jobs/overnight_v22.md](jobs/overnight_v22.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **8 parts:** the 7 regions and Conakry. Names in French, with and without accents, and English. `unit`: **"Regions"**.
- Conakry needed no circle (a tap test). The 2021 coup: nothing drawn (the country card's government line).

## Wiring

`COUNTRY_MAPS.GIN`; projection: transverse Mercator on 11°W; listed in Africa.

## Data

- Shapes: geoBoundaries GIN ADM1 (WFP, OCHA; CC BY 3.0 IGO, credited on the map), the 8.
- Population and areas: **INS, the 2025 census** (the regions table in "Regions of Guinea", via citypopulation.de), newer than the plan's 2014 census and projections; they add up to 17,521,167.
- **No games 5 and 6** (the regions have no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Guinea's three: river source or highland (the Fouta Djallon, the Niger's and the Senegal's sources); main ethnic group (Fula, Maninka, Susu...); bauxite or other mining. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py gn` (config, parts and facts in
`tools/gn_facts.py`; data in `data/gn-states.json`, `data/gn-parts.json`, `data/gn-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps gn`: 8 parts, 8 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); a tap on Conakry opens its card.
