# Chad – Plan

The brief for Chad's country map in Gaia Quest ([jobs/overnight_v21.md](jobs/overnight_v21.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **23 provinces, the count built** (checked: the provinces of 2018, N'Djamena among them; Wikidata's 24th, the old single Ennedi, was dissolved in 2012). Names in French and English spellings, with and without accents; Arabic on the cards. `unit`: **"Provinces"**.
- N'Djamena needed no circle (a tap test). The Aouzou Strip (Libya's claim; the International Court of Justice ruled for Chad in 1994): a line on Tibesti's card.

## Wiring

`COUNTRY_MAPS.TCD`; projection: transverse Mercator on 19°E; listed in Africa.

## Data

- Shapes: geoBoundaries TCD ADM1 (UNHCR, 2024; CC BY 4.0, credited on the map), the 23, fitted to Natural Earth's outline (`FILL_A3`). Landlocked: Lake Chad from the high-resolution shoreline.
- Population and areas: INSEED's projections for 1 July 2023 (the table in "Provinces of Chad"; the census is 2009), the latest set for all 23 (Wikidata's 2019 projections lack the Ennedis and N'Djamena); they add up to 16,822,485.
- **No games 5 and 6** (the provinces have no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Chad's
three: lake, desert or plateau (Lake Chad, Ennedi, Tibesti...); main ethnic group (Sara, Arab, Kanembu...); wildlife park
(Zakouma...). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py td` (config, parts and facts in
`tools/td_facts.py`; data in `data/td-states.json`, `data/td-parts.json`, `data/td-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps td`: 23 parts, 23 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); a tap on N'Djamena opens its card.
