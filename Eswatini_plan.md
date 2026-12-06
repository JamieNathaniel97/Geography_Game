# Eswatini – Plan

The brief for Eswatini's country map in Gaia Quest ([jobs/overnight_v25.md](jobs/overnight_v25.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **4 regions** (few parts, as Togo's and Uganda's, accepted by the user). Names in English and siSwati. `unit`: **"Regions"**.
- Eswatini stays an enclave-style country on South Africa's map (its own test still passes).

## Wiring

`COUNTRY_MAPS.SWZ`; projection: transverse Mercator on 31.5°E; listed in Africa.

## Data

- Shapes: Natural Earth's 4 (public domain; geoBoundaries' are ODbL, the same lines).
- Population: the Central Statistical Office's **2017 census** (the last; via Wikidata); they add up to 1,093,238. **Judgement call:** the regions table's "2023" figures cite the 2017 census but don't match it: not used. Areas: the regions table.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Eswatini's three: ceremony (Umhlanga, Incwala); nature reserve (Malolotja, Hlane, Mlawula); sugar or forestry. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py sz` (config, parts and facts in
`tools/sz_facts.py`; data in `data/sz-states.json`, `data/sz-parts.json`, `data/sz-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps sz`: 4 parts, 4 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); South Africa's map (with Eswatini as an enclave) still passes.
