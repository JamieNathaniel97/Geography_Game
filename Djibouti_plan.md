# Djibouti – Plan

The brief for Djibouti's country map in Gaia Quest ([jobs/overnight_v24.md](jobs/overnight_v24.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **6 parts:** the 5 regions and the city of Djibouti. Names in French and English. `unit`: **"Regions"**.
- Djibouti city needed no circle (a tap test).

## Wiring

`COUNTRY_MAPS.DJI`; projection: transverse Mercator on 42.6°E; listed in Africa.

## Data

- Shapes: Natural Earth's 6 (public domain; geoBoundaries' agree).
- Population: INSTAD, **the 2024 census** (final figures, via citypopulation.de; the list article's figures are uncited); they add up to 1,066,809. Areas: the regions table in "Regions of Djibouti".
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Djibouti's three: salt lake or volcanic landscape (Lake Assal, Lake Abbe); main group (Somali Issa, Afar); port or shipping. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py dj` (config, parts and facts in
`tools/dj_facts.py`; data in `data/dj-states.json`, `data/dj-parts.json`, `data/dj-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps dj`: 6 parts, 6 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); a tap on Djibouti city opens its card.
