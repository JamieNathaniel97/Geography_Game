# Samoa – Plan

The brief for Samoa's country map in Gaia Quest ([jobs/overnight_v32.md](jobs/overnight_v32.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **11 districts** (5 on Upolu with Manono and Apolima, 6 on Savai'i). Samoan names, with and without the ʻokina. `unit`: **"Districts"**.

## Wiring

`COUNTRY_MAPS.WSM`; projection: transverse Mercator on 172.1°W; listed in Oceania.

## Data

- Shapes: Natural Earth's 11 (public domain; geoBoundaries' are CC BY-SA: not used).
- Population: the Samoa Bureau of Statistics, **the 2016 census** by district (as listed in "Districts of Samoa", cited); they add up to 195,979. **The 2021 census is published by electoral constituency**, whose boundaries don't match the districts, so it isn't used (a judgement call). Areas: the same table.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Samoa's three: beach, trench or waterfall (To Sua, Fagaloa Bay, the Alofaaga blowholes); fa'a Samoa (the matai, the fale, the tatau); historic house or village (Vailima, Pulemelei, the Saleaula lava field). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py ws` (config, parts and facts in
`tools/ws_facts.py`; data in `data/ws-states.json`, `data/ws-parts.json`, `data/ws-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps ws`: 11 parts, 11 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, every district tapping right at the start zoom, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
