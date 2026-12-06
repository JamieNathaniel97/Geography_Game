# El Salvador – Plan

The brief for El Salvador's country map in Gaia Quest ([jobs/overnight_v19.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 14 departments (unchanged by the 2024 municipal reform): 14 parts. Names in Spanish, with and without accents and 'Departamento de'. `unit`: **"Departments"**.
- The Gulf of Fonseca islands: a line on La Unión's card.

## Wiring

`COUNTRY_MAPS.SLV`; projection: transverse Mercator on 88.9°W; listed in North America (Central America).

## Data

- Shapes: Natural Earth's 14 (current; geoBoundaries' file is CC BY-SA: not used). The high-resolution coast and lakes.
- Population and areas: the 2024 census, the departments' table; they add up to 5,922,921, 107,055 below the census's national total (6,029,976): the departments' sum is used.
- **No games 5 and 6** (11 of 14 flags; shown on the cards).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and El Salvador's three: volcano or lake; Maya or colonial site; surf beach or coffee. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py sv` (config, parts and facts in
`tools/sv_facts.py`; data in `data/sv-states.json`, `data/sv-parts.json`, `data/sv-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps sv`: 14 parts, 14 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags in the games, tap accuracy 100% whole map, 97% at ×2.5 (two taps on the Cerrón Grande reservoir find no part, one on the San Salvador–La Paz edge near Lake Ilopango), 100% zoomed in (detail level: yes).
