# Timor-Leste – Plan

The brief for Timor-Leste's country map in Gaia Quest ([jobs/overnight_v27.md](jobs/overnight_v27.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **14 municipalities**: the 12 mainland ones, **Oecusse** (the Special Administrative Region, an exclave in Indonesian West Timor: drawn where it is, no inset) and **Atauro** (a municipality since 1 January 2022: an island oval). Names in English (the Portuguese spellings) with the Tetum ones; Tetum on the cards. `unit`: **"Municipalities"**.

## Wiring

`COUNTRY_MAPS.TLS`; projection: transverse Mercator on 125.7°E; listed in Asia.

## Data

- Shapes: OpenStreetMap's admin level 4 (ODbL, credited), the 14; fitted to Natural Earth's outline (geoBoundaries and Natural Earth have 13, without Atauro).
- Population: the National Institute of Statistics, **the 2022 census** (final; via citypopulation.de; they add up to 1,341,737, the national total). Areas: the same source. (The list article's preliminary figures differ slightly.)
- **No games 5 and 6** (no flags; Oecusse's flag alone is on Commons).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Timor-Leste's three: island, reef or mountain (Atauro, Jaco, Mount Ramelau); Portuguese or resistance history; coffee or oil. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py tl` (config, parts and facts in
`tools/tl_facts.py`; data in `data/tl-states.json`, `data/tl-parts.json`, `data/tl-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps tl`: 14 parts, 14 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, Oecusse, Atauro's oval, Dili and Lautém taps, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
