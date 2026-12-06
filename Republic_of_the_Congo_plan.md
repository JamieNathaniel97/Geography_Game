# Republic of the Congo – Plan

The brief for Republic of the Congo's country map in Gaia Quest ([jobs/overnight_v23.md](jobs/overnight_v23.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **12 departments, the count built:** the departments before 2024, Brazzaville and Pointe-Noire among them. The three added in 2024 (Congo-Oubangui from Cuvette and Likouala, Nkéni-Alima from Plateaux, Djoué-Léfini from Pool) aren't drawn by any source yet (the plan's fallback, as the download log foresaw). Names in French, with and without accents, and English. `unit`: **"Departments"**.
- Brazzaville and Pointe-Noire needed no circles (tap tests at both).

## Wiring

`COUNTRY_MAPS.COG`; projection: transverse Mercator on 15°E; listed in Africa.

## Data

- Shapes: OpenStreetMap's 12 (ODbL, credited on the map), fitted to Natural Earth's outline (`FILL_A3`).
- Population: INS, **the 2023 census** (RGPH-5), on the 12 departments' boundaries: the new departments added back together (Plateaux = Plateaux + Nkéni-Alima, and so on), as Wikidata gives them, with Brazzaville's, Pointe-Noire's and Kouilou's from the departments table; they add up to the national 6,142,180. Areas: the table's, added back the same way.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and the Congo's three: river or forest (the Congo, the Sangha, Odzala...); main ethnic group (Kongo, Teke, Mbochi, Vili...); oil, timber or other trade. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py cg` (config, parts and facts in
`tools/cg_facts.py`; data in `data/cg-states.json`, `data/cg-parts.json`, `data/cg-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps cg`: 12 parts, 12 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); taps on Brazzaville and Pointe-Noire open their cards.
