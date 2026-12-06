# Lesotho – Plan

The brief for Lesotho's country map in Gaia Quest ([jobs/overnight_v25.md](jobs/overnight_v25.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **10 districts.** Names in English; Sesotho on the cards. `unit`: **"Districts"**.
- South Africa surrounds it; South Africa's map (which draws it as an enclave) and Lesotho's own both pass their tests.

## Wiring

`COUNTRY_MAPS.LSO`; projection: transverse Mercator on 28.2°E; listed in Africa.

## Data

- Shapes: Natural Earth's 10 (public domain; geoBoundaries' agree).
- Population and areas: the Bureau of Statistics, the 2016 census (the districts table in "Districts of Lesotho"); they add up to 2,007,201.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Lesotho's three: mountain, pass or waterfall (Thabana Ntlenyana, Sani Pass, Maletsunyane); Basotho heritage (Thaba Bosiu, mohair weaving, San rock art); water or wool (the Highlands Water Project, mohair). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py ls` (config, parts and facts in
`tools/ls_facts.py`; data in `data/ls-states.json`, `data/ls-parts.json`, `data/ls-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps ls`: 10 parts, 10 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); South Africa's map still passes.
