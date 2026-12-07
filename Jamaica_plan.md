# Jamaica – Plan

The brief for Jamaica's country map in Gaia Quest ([jobs/overnight_v30.md](jobs/overnight_v30.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **14 parishes**, with the 3 historic counties (Cornwall 5, Middlesex 5, Surrey 4) as region filters; a circle for Kingston. English names, "Saint" and "St." both accepted. `unit`: **"Parishes"**.

## Wiring

`COUNTRY_MAPS.JAM`; projection: transverse Mercator on 77.3°W; listed in North America.

## Data

- Shapes: Natural Earth's 14 (public domain; geoBoundaries' are CC BY-SA: not used).
- Population: the Statistical Institute of Jamaica, **the 2022 census** (via citypopulation.de); they add up to 2,774,538, the census total. Areas: the same source.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Jamaica's three: beach, falls or mountain (Dunn's River, the Blue Mountains, Negril); music (Trench Town, Nine Mile, Reggae Sumfest); historic town or plantation (Port Royal, Spanish Town, Falmouth). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py jm` (config, parts and facts in
`tools/jm_facts.py`; data in `data/jm-states.json`, `data/jm-parts.json`, `data/jm-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps jm`: 14 parts, 14 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, Kingston's circle, St Andrew and St James taps, the county filters (5, 5, 4), tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
