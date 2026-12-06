# Liberia – Plan

The brief for Liberia's country map in Gaia Quest ([jobs/overnight_v22.md](jobs/overnight_v22.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **15 counties.** Names in English. `unit`: **"Counties"**.
- **Games 5 and 6 with flags:** all 15 county flags are on Commons.
- Montserrado (Monrovia) needed no circle (a tap test). The two civil wars: nothing drawn.

## Wiring

`COUNTRY_MAPS.LBR`; projection: transverse Mercator on 9.4°W; listed in Africa.

## Data

- Shapes: Natural Earth's 15 (public domain; geoBoundaries' agree), Gbarpolu and River Gee under Natural Earth's placeholder codes (`NE_FIX`).
- Population and areas: LISGIS, the 2022 census (the table in "Counties of Liberia"; Bong's and Lofa's figures from it, missing in Wikidata); they add up to the national total, 5,250,187.
- Flags: the 15 county flags from Commons.

## Learning card

Name, kind, capital, population, area and rank, and the county flag. **More facts (approved by the user):** the 17 shared ones and Liberia's three: main ethnic group (Kpelle, Bassa, Grebo...); rubber, iron ore or timber; founding history (the settlements from 1822: Monrovia, Bassa Cove, Mississippi in Africa, Maryland in Africa). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py lr` (config, parts and facts in
`tools/lr_facts.py`; data in `data/lr-states.json`, `data/lr-parts.json`, `data/lr-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps lr`: 15 parts, 15 opening their card, names accepted for another part: none, capitals without a dot: none, 15 flags (all load), tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); a tap on Montserrado opens its card.
