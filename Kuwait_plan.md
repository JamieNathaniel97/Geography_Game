# Kuwait – Plan

The brief for Kuwait's country map in Gaia Quest ([jobs/overnight_v26.md](jobs/overnight_v26.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **6 governorates.** Names in English with the other spellings; Arabic on the cards. `unit`: **"Governorates"**.

## Wiring

`COUNTRY_MAPS.KWT`; projection: transverse Mercator on 47.7°E; listed in Asia.

## Data

- Shapes: Natural Earth's 6 (public domain; geoBoundaries' are ODbL, the same lines).
- Population: the Central Statistical Bureau, **the 2021 census** (register-based; via citypopulation.de; the list article's figures are uncited and PACI's later counts are by area, not governorate); they add up to 4,381,139 (the census total, 4,385,717, also counts 4,578 people with no stated governorate). Areas: the same source.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Kuwait's three: island, tower or landmark (Failaka, the Kuwait Towers, Bubiyan); oil field (Burgan, Raudhatain); pearling or sea heritage. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py kw` (config, parts and facts in
`tools/kw_facts.py`; data in `data/kw-states.json`, `data/kw-parts.json`, `data/kw-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps kw`: 6 parts, 6 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
