# Barbados – Plan

The brief for Barbados' country map in Gaia Quest ([jobs/overnight_v31.md](jobs/overnight_v31.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **11 parishes.** English names, "Saint" and "St." both accepted. `unit`: **"Parishes"**.
- A republic since 2021: a line on St Michael's card.
- The parishes have no official seats: the main town where there's one clear choice (Bridgetown, Oistins, Holetown, Speightstown, Bathsheba, Belleplaine); the other five sit out the capitals games.

## Wiring

`COUNTRY_MAPS.BRB`; projection: transverse Mercator on 59.55°W; listed in North America.

## Data

- Shapes: Natural Earth's 11 (public domain; geoBoundaries' BRB ADM1 agrees).
- Population: the Barbados Statistical Service's **estimates for 2021**, from the 2010 census (via citypopulation.de; **the 2021 census count missed about half the people**, so the estimates are used); they add up to 269,090. Areas: the same source.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Barbados' three: beach or coast; rum, sugar or cricket; historic site (the Garrison, St Nicholas Abbey, Gun Hill). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py bb` (config, parts and facts in
`tools/bb_facts.py`; data in `data/bb-states.json`, `data/bb-parts.json`, `data/bb-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps bb`: 11 parts, 11 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, every parish tapping right at the start zoom, tap accuracy 100% whole map, 98.3% at ×2.5 (one coastal sample), 100% zoomed in (detail level: yes).
