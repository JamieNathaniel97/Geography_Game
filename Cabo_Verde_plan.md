# Cabo Verde – Plan

The brief for Cabo Verde's country map in Gaia Quest ([jobs/overnight_v25.md](jobs/overnight_v25.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **The 10 islands** (the plan's default: 9 inhabited and Santa Luzia), not the 22 municipalities (the only official level, mostly tiny parts of Santiago; downloaded for later). Each island's "capital" is its main town (said on the card); Santa Luzia, uninhabited, sits out the capitals games. Names in Portuguese, with and without accents; Creole names where they differ. `unit`: **"Islands"**.
- No island needed an oval: taps on all 10 pass at every zoom.

## Wiring

`COUNTRY_MAPS.CPV`; projection: transverse Mercator on 24°W; listed in Africa.

## Data

- Shapes: `tools/cv_islands.py` groups geoBoundaries' 22 municipalities (from OpenStreetMap: ODbL, credited on the map) by island, and splits Santa Luzia (with Branco and Raso) off Tarrafal de São Nicolau, whose shape holds them; fitted to Natural Earth's outline (`FILL_A3`).
- Population: INE, **the 2021 census** by island (via citypopulation.de; São Vicente's includes the empty Santa Luzia); they add up to 491,233 (the national 491,337 also counts 104 homeless people). (The islands list article's figures add up to 525,000, no census: not used.) Areas: the islands' standard areas.
- **No games 5 and 6** (the municipal flags don't make island flags).

## Learning card

Name, kind, main town, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Cabo Verde's three: volcano, beach or island landscape (Fogo, Sal's salt crater, Boa Vista's dunes...); music (morna, batuque, funaná; Cesária Évora); fishing, salt or tourism. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py cv` (config, parts and facts in
`tools/cv_facts.py`; data in `data/cv-states.json`, `data/cv-parts.json`, `data/cv-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps cv`: 10 parts, 10 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); a tap on each of the 10 islands opens its card.
