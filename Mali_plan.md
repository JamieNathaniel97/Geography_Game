# Mali – Plan

The brief for Mali's country map in Gaia Quest ([jobs/overnight_v20.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **20 parts, the count built:** the 19 regions of the 2012 law (brought in step by step: Taoudénit and Ménaka from 2016, the rest by 2023) and the Bamako Capital District, all in force and drawn in OpenStreetMap. (The alternative, the 8 old regions and Bamako in Natural Earth and geoBoundaries, isn't current.) Names in French and English, with and without accents; Bambara where found. `unit`: **"Regions"**.
- Bamako needed no circle (a tap test). Northern Mali's conflict and the 2024 exit from ECOWAS: a plain line on the country card.

## Wiring

`COUNTRY_MAPS.MLI`; projection: transverse Mercator on 3.5°W; listed in Africa.

## Data

- Shapes: OpenStreetMap's 20 (ODbL, credited on the map); Bamako cut out of Koulikoro (`CARVE`: OpenStreetMap's region has no hole for it) and fitted to Natural Earth's outline (`FILL_A3`). Landlocked: the Niger and its inner delta from the high-resolution shoreline.
- Population and areas: INSTAT, the 2022 census (RGPH-5), by region; they add up to 22,671,478, about 276,000 more than the census report's national total (22,395,489): the regional figures are used.
- **No games 5 and 6** (the regions have no flags).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Mali's three: old empire or trading city (Ghana, Mali, Songhai; Timbuktu, Djenné...); main ethnic group (Bambara, Fulani, Tuareg, Dogon...); music tradition (griots, desert blues...). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py ml` (config, parts and facts in
`tools/ml_facts.py`; data in `data/ml-states.json`, `data/ml-parts.json`, `data/ml-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps ml`: 20 parts, 20 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); a tap on Bamako opens its card.
