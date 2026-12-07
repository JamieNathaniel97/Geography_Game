# Solomon Islands – Plan

The brief for Solomon Islands' country map in Gaia Quest ([jobs/overnight_v32.md](jobs/overnight_v32.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **9 provinces and Honiara** (the Capital Territory, with a circle). English names. `unit`: **"Provinces"**.
- **Temotu** (Santa Cruz, Tikopia, Anuta, far to the east) in a scaled inset.
- **Games 5 and 6 use the 10 flags** (all on Commons).

## Wiring

`COUNTRY_MAPS.SLB`; projection: transverse Mercator on 159.8°E; listed in Oceania.

## Data

- Shapes: Natural Earth's 10 (public domain; geoBoundaries' SLB ADM1 agrees); Natural Earth gives Western Province Choiseul's code (fixed).
- Population: the National Statistics Office, **the 2019 census** (as listed in the provinces article, citing it; citypopulation.de's page wouldn't load); they add up to 720,956, the census total. Areas: the same table.
- Flags: Wikimedia Commons.

## Learning card

Name, kind, capital, population, area, rank and flag. **More facts (approved by the user):** the 17 shared ones and the country's three: World War II site (Guadalcanal, Iron Bottom Sound, PT-109); lagoon, reef or island (Marovo, East Rennell, Lau Lagoon); custom or craft (shell money, feather money, tomoko canoes). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py sb` (config, parts and facts in
`tools/sb_facts.py`; data in `data/sb-states.json`, `data/sb-parts.json`, `data/sb-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps sb`: 10 parts, 10 opening their card, names accepted for another part: none, capitals without a dot: none, 10 flags loading, the Honiara circle, Guadalcanal, the Temotu inset, Malaita and Rennell taps, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
