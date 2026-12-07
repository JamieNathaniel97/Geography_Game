# San Marino – Plan

The brief for San Marino's country map in Gaia Quest ([jobs/overnight_v29.md](jobs/overnight_v29.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **9 castelli.** Italian names. `unit`: **"Castelli"**.
- **Games 5 and 6 use the 9 castelli's coats of arms** (all on Commons).

## Wiring

`COUNTRY_MAPS.SMR`; projection: transverse Mercator on 12.46°E; listed in Europe.

## Data

- Shapes: geoBoundaries SMR ADM1 (from OpenStreetMap: ODbL, credited), the 9; fitted to Natural Earth's outline. **Natural Earth's 9 are misplaced** (Borgo Maggiore's town falls in its Domagnano, the City's in its Borgo Maggiore): not used. Landlocked.
- Population: the Statistics Office, **31 December 2025** (via citypopulation.de); they add up to 34,172, the national total. Areas: the same source.
- Coats of arms: Wikimedia Commons.

## Learning card

Name, kind, capital, population, area, rank and coat of arms. **More facts (approved by the user):** the 17 shared ones and San Marino's three: tower or fortress (the Three Towers); Monte Titano or a view; old town or tradition (the Captains Regent). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py sm` (config, parts and facts in
`tools/sm_facts.py`; data in `data/sm-states.json`, `data/sm-parts.json`, `data/sm-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps sm`: 9 parts, 9 opening their card, names accepted for another part: none, capitals without a dot: none, 9 coats of arms loading, City of San Marino, Serravalle and Montegiardino taps, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
