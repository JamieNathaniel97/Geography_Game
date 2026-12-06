# Paraguay – Plan

The brief for Paraguay's country map in Gaia Quest ([jobs/overnight_v19.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 17 departments and Asunción (the capital district): 18 parts. Names in Spanish, with and without accents; Guaraní (Wikidata's) on the cards. `unit`: **"Departments"**.
- Asunción and Central (round it) are told apart; Asunción needed no circle (a tap test).

## Wiring

`COUNTRY_MAPS.PRY`; projection: transverse Mercator on 58°W; listed in South America.

## Data

- Shapes: Natural Earth's 18 (current). Landlocked: the rivers and Itaipú's lake from the high-resolution shoreline.
- Population and areas: INE, the 2022 census's final results (the departments' table; Wikidata's figures are the preliminary ones); they add up to the national total, 6,109,903.
- **Games 5 and 6: the flags (18, all on Commons).**

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Paraguay's three: the Guaraní name and what it means; Jesuit mission or colonial heritage; the Chaco, a river or a wetland. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py py` (config, parts and facts in
`tools/py_facts.py`; data in `data/py-states.json`, `data/py-parts.json`, `data/py-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps py`: 18 parts, 18 opening their card, names accepted for another part: none, capitals without a dot: none, 18 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); a tap on Asunción opens its card.
