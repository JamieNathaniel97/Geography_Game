# Montenegro – Plan

The brief for Montenegro's country map in Gaia Quest ([jobs/overnight_v28.md](jobs/overnight_v28.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **25 municipalities**: Podgorica (the capital city), Cetinje (the Old Royal Capital) and 23 more, the newest Petnjica (2013), Gusinje (2014), Tuzi (2018) and Zeta (2022): as OpenStreetMap draws them. Names in Latin script with and without č ć đ š ž, and in Cyrillic (both accepted); Cyrillic on the cards. `unit`: **"Municipalities"**.
- **Games 5 and 6 use the 25 municipal coats of arms** (all on Commons).

## Wiring

`COUNTRY_MAPS.MNE`; projection: transverse Mercator on 19.3°E; listed in Europe.

## Data

- Shapes: OpenStreetMap's admin level 6 (ODbL, credited), the 25; fitted to Natural Earth's outline (Natural Earth 21, geoBoundaries 23).
- Population: Monstat, **the 2023 census** (31 October; via citypopulation.de); they add up to 623,633, the census total. Areas: measured from the shapes.
- Coats of arms: Wikimedia Commons (tools/downloads/me/coats/).

## Learning card

Name, kind, capital, population, area, rank and coat of arms. **More facts (approved by the user):** the 17 shared ones and Montenegro's three: bay, mountain or lake (Kotor, Durmitor, Skadar); monastery or old town (Ostrog, Cetinje, Budva); beach or coast. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py me` (config, parts and facts in
`tools/me_facts.py`; data in `data/me-states.json`, `data/me-parts.json`, `data/me-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps me`: 25 parts, 25 opening their card, names accepted for another part: none, capitals without a dot: none, 25 coats of arms loading, Podgorica, Tivat, Kotor and Zeta taps, tap accuracy 100% whole map, 99.3% at ×2.5 (one sample on the Podgorica–Cetinje border), 100% zoomed in (detail level: yes).
