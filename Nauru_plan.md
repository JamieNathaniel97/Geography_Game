# Nauru – Plan

The brief for Nauru's country map in Gaia Quest ([jobs/overnight_v33.md](jobs/overnight_v33.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **14 districts** on one 21 km² island: a close-up map (the city-state builder options: fine lines, the parts as the detail level's land). English names. `unit`: **"Districts"**.
- **No capital games** (`noCaps`): the districts have no seats; Yaren, where the government sits, is a line on its card.

## Wiring

`COUNTRY_MAPS.NRU`; projection: transverse Mercator on 166.93°E; listed in Oceania.

## Data

- Shapes: geoBoundaries NRU ADM1 (public domain), the 14 (Natural Earth's are drawn with 92 points in all: too coarse here).
- Population: the Nauru Bureau of Statistics, **the 2021 census** (via citypopulation.de); they add up to 11,680, the census total. Areas: the same source.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, population, area and rank. **More facts (approved by the user; the batch's three for every small Pacific state):** the 17 shared ones and atoll, lagoon or reef; war, nuclear or ancient history (the phosphate mining, the Japanese guns); island life or the threat from the sea. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py nr` (config, parts and facts in
`tools/nr_facts.py`; data in `data/nr-states.json`, `data/nr-parts.json`, `data/nr-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps nr`: 14 parts, 14 opening their card, names accepted for another part: none, 0 flags, every district tapping right at the start zoom, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
