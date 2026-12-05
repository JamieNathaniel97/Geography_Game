# Panama – Plan

The brief for Panama's country map in Gaia Quest ([jobs/overnight_v15.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 10 provinces and the 4 province-level comarcas indígenas (Emberá-Wounaan, Guna Yala, Ngäbe-Buglé, Naso Tjër Di): **14 parts, the count built** (Panamá Oeste of 2014 and Naso Tjër Di of 2020 included). Names in Spanish, with and without accents, and the comarcas' names in their own languages where found. `unit`: **"Provinces and comarcas"**.

## Wiring

`COUNTRY_MAPS.PAN`; projection: transverse Mercator on 80°W; listed in North America (Central America).

## Data

- Shapes: OpenStreetMap's 14 (ODbL, credited on the map): the only source with both Panamá Oeste and Naso Tjër Di (Natural Earth has 12, geoBoundaries 13); fitted to Natural Earth's outline (`FILL_A3`).
- Population and areas: INEC, the 2023 census; they add up to the national total, 4,064,780. **Judgement call:** the census has no row for Naso Tjër Di (its people are counted with Bocas del Toro), so its card shows no population and says so.
- **No games 5 and 6** (13 flags of 14: Panamá Province's is missing; shown on the cards).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Panama's three: the canal or a port; Indigenous people (Guna, Emberá, Ngäbe...); islands or rainforest. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py pa` (config, parts and facts in
`tools/pa_facts.py`; data in `data/pa-states.json`, `data/pa-parts.json`, `data/pa-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps pa`: 14 parts, 14 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags in the games, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
