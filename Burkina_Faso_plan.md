# Burkina Faso – Plan

The brief for Burkina Faso's country map in Gaia Quest ([jobs/overnight_v21.md](jobs/overnight_v21.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **17 regions, the count built:** the regions of the July 2025 decree, under their new local-language names (Kadiogo, Guiriko, Djôrô...), the old names (Centre, Hauts-Bassins, Sud-Ouest...) accepted too. Four are new (Sourou, Sirba, Tapoa, Soum), split from Boucle du Mouhoun (now Bankui), the Est (now Goulmou) and the Sahel (now Liptako); the other nine are renamed. `unit`: **"Regions"**.
- Kadiogo (Ouagadougou) needed no circle (a tap test). The 2022 coups and the jihadist conflict: the country card's government line ("Military junta"), nothing drawn.

## Wiring

`COUNTRY_MAPS.BFA`; projection: transverse Mercator on 1.5°W; listed in Africa.

## Data

- Shapes: **the 17 dissolved from geoBoundaries' 45 provinces** (ADM2, CC BY 4.0, credited on the map): the decree made the regions of whole provinces, so they're exact, though no source draws the 17 yet (OpenStreetMap and geoBoundaries' regions are the old 13). Fitted to Natural Earth's outline (`FILL_A3`).
- Population: INSD, the 2019 census by province (provisional; the table in "Provinces of Burkina Faso"), added up for each region; 20,487,979 in all (the final national total is 20,505,155). Areas: the decree's table in "Regions of Burkina Faso".
- **No games 5 and 6** (the regions have no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Burkina
Faso's three: main ethnic group (Mossi, Fulani, Gurunsi, Lobi...); traditional kingdom or chief (the Mogho Naba,
Yatenga, Tenkodogo...); craft, film or festival (FESPACO, SIAO, FESTIMA...). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py bf` (config, parts and facts in
`tools/bf_facts.py`; data in `data/bf-states.json`, `data/bf-parts.json`, `data/bf-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps bf`: 17 parts, 17 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); a tap on Kadiogo opens its card.
