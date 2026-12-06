# Haiti – Plan

The brief for Haiti's country map in Gaia Quest ([jobs/overnight_v19.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 10 departments: 10 parts. Names in French, Haitian Creole and English, with and without accents. `unit`: **"Departments"**.
- **Navassa Island** (held by the US, claimed by Haiti) falls in the window: the disputes layer draws it and a tap on it opens its dispute card (a test). The crisis since 2021: a plain line on the country card.

## Wiring

`COUNTRY_MAPS.HTI`; projection: transverse Mercator on 72.7°W; listed in North America (the Caribbean).

## Data

- Shapes: Natural Earth's 10 (current). The high-resolution coast.
- Population and areas: IHSI's estimates for 2015; they add up to 10,911,819. **Judgement call:** the last census was in 2003, and later estimates by department weren't in the downloads.
- **No games 5 and 6** (the departments have no flags).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Haiti's three: the Revolution (1791–1804) and its sites; art or music (Haitian painting, kompa, rara); beach or island. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py ht` (config, parts and facts in
`tools/ht_facts.py`; data in `data/ht-states.json`, `data/ht-parts.json`, `data/ht-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps ht`: 10 parts, 10 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); a tap on Navassa Island opens its dispute card.
