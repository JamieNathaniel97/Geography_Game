# Bolivia – Plan

The brief for Bolivia's country map in Gaia Quest ([jobs/overnight_v10.md](jobs/overnight_v10.md)), in the pattern of the other country plans.
Written 2026-12-02 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- 9 departments: 9 parts. Spanish names, with the Quechua (and Aymara or Guaraní) name on the card. `unit`: **"Departments"**.

## Wiring

`COUNTRY_MAPS.BOL` (South America); projection: transverse Mercator on 64°W.

## Data

- Shapes: Natural Earth's 9 departments (current). Landlocked: Lake Titicaca from the high-resolution shoreline. Sea access (lost to Chile in 1884) is history, not a dispute area.
- Population: the 2024 census (INE, via Wikidata); they add up to the national total, 11,365,333.
- **Games 5 and 6: the department flags (official, all 9).**

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Bolivia's three: Altiplano, valleys or lowlands; Indigenous language; salt flat, lake or mine. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-02 with the shared builder: `python tools/build_country.py bo` (config, parts and facts in
`tools/bo_facts.py`; data in `data/bo-states.json`, `data/bo-parts.json`, `data/bo-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps bo`: 9 parts, 9 opening their card, names accepted for another part: none, capitals without a dot: none, 9 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
