# Malawi – Plan

The brief for Malawi's country map in Gaia Quest ([jobs/overnight_v24.md](jobs/overnight_v24.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **28 districts** (the plan's default), with **the 3 regions as a region filter** (Northern, Central, Southern). Names in English. `unit`: **"Districts"**.
- **Likoma** (Likoma and Chizumulu, islands in Mozambique's waters of the lake) in an island oval; taps on both islands open its card. Lake Malawi's northern dispute (with Tanzania) is on the disputes layer.

## Wiring

`COUNTRY_MAPS.MWI`; projection: transverse Mercator on 34.3°E; listed in Africa.

## Data

- Shapes: Natural Earth's 28 (public domain); Karonga is filed under Chitipa's code there (`NE_FIX` picks it by its centre).
- Population and areas: NSO, the 2018 census (the districts table in "Districts of Malawi"); they add up to the national total, 17,563,749.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Malawi's three: lake, mountain or plateau (Lake Malawi, Mulanje, Zomba, Nyika...); main ethnic group (Chewa, Lomwe, Yao, Tumbuka...); tea, tobacco or other crop. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py mw` (config, parts and facts in
`tools/mw_facts.py`; data in `data/mw-states.json`, `data/mw-parts.json`, `data/mw-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps mw`: 28 parts, 28 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); taps on Likoma and Chizumulu open Likoma's card; the region filters show 6, 9 and 13 districts.
