# Equatorial Guinea – Plan

The brief for Equatorial Guinea's country map in Gaia Quest ([jobs/overnight_v23.md](jobs/overnight_v23.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **8 provinces**, Djibloho (2017) among them, holding Ciudad de la Paz, the capital being moved there from Malabo. Names in Spanish, with and without accents, and English. `unit`: **"Provinces"**.
- **Annobón in a framed inset** (the plan's proposal), moved from 600 km south-west to the sea off Río Muni, scaled ×3; **Corisco and the Elobeys** (Litoral) get a tappable oval, as Natural Earth's outline (which the light map is fitted to) lacks them; the detail level's shoreline draws them.

## Wiring

`COUNTRY_MAPS.GNQ`; projection: transverse Mercator on 9.5°E; listed in Africa.

## Data

- Shapes: OpenStreetMap's 8 (ODbL, credited on the map; geoBoundaries and Natural Earth have 7, before Djibloho), fitted to Natural Earth's outline (`FILL_A3`).
- Population and areas: INEGE, the 2015 census (the table in "Provinces of Equatorial Guinea"; 1,225,377). **Judgement call:** Djibloho was cut from Wele-Nzas after it and has no official figure: about 2,000 (Le Monde, 2022), with its own year; Wele-Nzas keeps its 2015 figure.
- **No games 5 and 6** (only the Insular Region's coat of arms is on Commons).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Equatorial Guinea's three: island or volcano (Bioko, Pico Basilé, Annobón, Corisco); main ethnic group (Fang, Bubi, Annobonese, Ndowe); oil or other trade. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py gq` (config, parts and facts in
`tools/gq_facts.py`; data in `data/gq-states.json`, `data/gq-parts.json`, `data/gq-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps gq`: 8 parts, 8 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); taps on Bioko (Norte and Sur), Corisco (Litoral), the Annobón inset and Djibloho open their cards.
