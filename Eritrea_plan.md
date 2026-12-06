# Eritrea – Plan

The brief for Eritrea's country map in Gaia Quest ([jobs/overnight_v24.md](jobs/overnight_v24.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **6 regions.** Names in English and Tigrinya transliterations; Tigrinya (Ge'ez script) and Arabic on the cards. `unit`: **"Regions"**.
- Badme (the 2002 boundary ruling, handed over in 2018): a line on Gash-Barka's card. The Dahlak islands needed no oval (tap accuracy 100% at every zoom).

## Wiring

`COUNTRY_MAPS.ERI`; projection: transverse Mercator on 39.5°E; listed in Africa.

## Data

- Shapes: Natural Earth's 6 (public domain; geoBoundaries' agree).
- Population: the National Statistics and Evaluation Office's estimates (the regions table in "Regions of Eritrea", undated), the only official figures by region; 5,822,875 in all. **Eritrea has never held a census**, and estimates of the total range from 3.6 to 6.7 million: the cards say "estimate". Areas: the same table.
- Font: the Ethiopic subset (`fonts/gq-ethiopic.woff`) rebuilt with the 10 letters Tigrinya's region names add (`python tools/build_fonts.py`).
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Eritrea's three: Italian colonial or ancient heritage (Asmara's modernist buildings, Massawa, Qohaito); main ethnic group (Tigrinya, Tigre, Afar...); coast, islands or highland. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py er` (config, parts and facts in
`tools/er_facts.py`; data in `data/er-states.json`, `data/er-parts.json`, `data/er-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps er`: 6 parts, 6 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); Northern Red Sea's card shows its Tigrinya name in the font.
