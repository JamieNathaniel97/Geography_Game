# Botswana – Plan

The brief for Botswana's country map in Gaia Quest ([jobs/overnight_v25.md](jobs/overnight_v25.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **10 districts**, the town and city councils left in their districts (Gaborone and Lobatse in South-East, Francistown in North-East, Selebi-Phikwe, Orapa and Sowa in Central, Jwaneng in Southern), as the plan says. Names in English. `unit`: **"Districts"**.

## Wiring

`COUNTRY_MAPS.BWA`; projection: transverse Mercator on 24.5°E; listed in Africa.

## Data

- Shapes: geoBoundaries BWA ADM2 (RCMRD, public domain), the 25 sub-districts grouped into the 10 (Natural Earth's 15 lack Chobe; geoBoundaries' ADM1 is CC BY-SA, not used). The towns the sub-districts leave out (about 2,800 km²) go to the district they touch most when fitted to Natural Earth's outline (`FILL_A3`).
- Population: Statistics Botswana, the 2022 census (the districts and towns tables in "Districts of Botswana"), each town added to its district; they add up to the national total, 2,359,609. Areas: the districts table.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Botswana's three: delta, pan or desert (the Okavango, Makgadikgadi, the Kalahari); main group (Tswana, Kalanga, San...); diamonds or cattle. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py bw` (config, parts and facts in
`tools/bw_facts.py`; data in `data/bw-states.json`, `data/bw-parts.json`, `data/bw-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps bw`: 10 parts, 10 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
