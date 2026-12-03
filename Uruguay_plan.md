# Uruguay – Plan

The brief for Uruguay's country map in Gaia Quest ([jobs/overnight_v10.md](jobs/overnight_v10.md)), in the pattern of the other country plans.
Written 2026-12-02 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- 19 departments: 19 parts. Names with and without 'Department' and accents. `unit`: **"Departments"**.
- Montevideo (530 km²) taps correctly at every zoom: no circle needed.

## Wiring

`COUNTRY_MAPS.URY` (South America); projection: transverse Mercator on 56°W.

## Data

- Shapes: Natural Earth's 19 departments (current); the coast from the high-resolution shoreline.
- Population: INE's 2023 census with the people imputed for homes that didn't answer (as in 'Departments of Uruguay'); they add up to 3,499,450, one short of INE's published 3,499,451.
- **No games 5 and 6:** 17 of the 19 department flags are on Commons (Montevideo's and Tacuarembó's aren't, and a search found neither); the 17 show on their cards.

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Uruguay's three: coast or interior; beach or port; gaucho, mate or asado. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-02 with the shared builder: `python tools/build_country.py uy` (config, parts and facts in
`tools/uy_facts.py`; data in `data/uy-states.json`, `data/uy-parts.json`, `data/uy-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps uy`: 19 parts, 19 opening their card, names accepted for another part: none, capitals without a dot: none, 17 flags (cards only), tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
