# Tuvalu – Plan

The brief for Tuvalu's country map in Gaia Quest ([jobs/overnight_v33.md](jobs/overnight_v33.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **9 islands** (atolls and reef islands), each an oval. Tuvaluan names. `unit`: **"Islands"**.
- **No capital games** (`noCaps`): the islands have no official seats; Funafuti is the capital. Sea-level rise: a line on Funafuti's card.

## Wiring

`COUNTRY_MAPS.TUV`; projection: transverse Mercator on 178°E; listed in Oceania.

## Data

- Shapes: geoBoundaries TUV ADM1 (ODbL, credited), 8 islands, and **Niulakita** from the high-resolution shoreline (missing in geoBoundaries and Natural Earth), by tools/tv_islands.py.
- Population: the Central Statistics Division, **the 2022 census** (via citypopulation.de); they add up to 10,632, the census total. Areas: the same source.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, population, area and rank. **More facts (approved by the user):** the 17 shared ones and atoll, lagoon or reef; war, nuclear or ancient history (the US airfields); island life or the threat from the sea. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py tv` (config, parts and facts in
`tools/tv_facts.py`; data in `data/tv-states.json`, `data/tv-parts.json`, `data/tv-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps tv`: 9 parts, 9 opening their card, names accepted for another part: none, 0 flags, every island's oval tapping right at the start zoom, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
