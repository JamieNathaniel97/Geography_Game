# The Gambia – Plan

The brief for The Gambia's country map in Gaia Quest ([jobs/overnight_v22.md](jobs/overnight_v22.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **8 local government areas, the count built:** the City of Banjul, Kanifing Municipality, and Brikama (West Coast), Mansakonko (Lower River), Kerewan (North Bank), Kuntaur and Janjanbureh (Central River's two halves) and Basse (Upper River): the units the 2024 census reports by. **Judgement call:** the batch file said 7 (it counted Central River once); there are 8. Names: the LGAs', with their regions' accepted. `unit`: **"Local government areas"**.
- Banjul and Kanifing needed no circles (tap tests at both). Senegal surrounds the country (Senegal's map has it as a hole).

## Wiring

`COUNTRY_MAPS.GMB`; projection: transverse Mercator on 15.3°W; listed in Africa.

## Data

- Shapes: geoBoundaries GMB ADM1 (the World Bank's, CC BY 4.0, credited on the map), the 8 LGAs.
- Population: GBoS, the 2024 census (the preliminary report, table 5, total population by LGA); they add up to the national total, 2,422,712. Areas: the regions table in "Subdivisions of the Gambia"; Banjul's, Kanifing's, Kuntaur's and Janjanbureh's worked out from the census report's densities (table 3).
- **No games 5 and 6** (the LGAs have no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and the Gambia's three: river island or stretch (Kunta Kinteh, Janjanbureh, the Baboon Islands...); main ethnic group (Mandinka, Fula, Wolof...); birds, beaches or tourism. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py gm` (config, parts and facts in
`tools/gm_facts.py`; data in `data/gm-states.json`, `data/gm-parts.json`, `data/gm-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps gm`: 8 parts, 8 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); taps on Banjul and Kanifing open their cards.
