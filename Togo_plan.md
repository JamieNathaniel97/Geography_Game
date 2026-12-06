# Togo – Plan

The brief for Togo's country map in Gaia Quest ([jobs/overnight_v22.md](jobs/overnight_v22.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **5 regions** (Maritime, Plateaux, Centrale, Kara, Savanes): few parts, as Uganda's 4 (the user accepted that there). Names in English and French. `unit`: **"Regions"**.
- Lomé, the capital, is in Maritime, whose seat is Tsévié (as the official table has it; Wikidata gives Lomé).

## Wiring

`COUNTRY_MAPS.TGO`; projection: transverse Mercator on 1°E; listed in Africa.

## Data

- Shapes: Natural Earth's 5 (public domain; geoBoundaries' are ODbL, the same lines).
- Population and areas: INSEED, the 2022 census (the table in "Regions of Togo"); they add up to the national total, 8,095,498.
- **No games 5 and 6** (the regions have no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Togo's three: main ethnic group (Ewe, Kabye...); market, craft or tradition (Lomé's fetish market, Koutammakou's houses); cocoa, coffee or phosphate. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py tg` (config, parts and facts in
`tools/tg_facts.py`; data in `data/tg-states.json`, `data/tg-parts.json`, `data/tg-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps tg`: 5 parts, 5 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
