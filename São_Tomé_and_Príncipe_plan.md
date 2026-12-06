# São Tomé and Príncipe – Plan

The brief for São Tomé and Príncipe's country map in Gaia Quest ([jobs/overnight_v25.md](jobs/overnight_v25.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **7 parts:** the 6 districts of São Tomé and the Autonomous Region of Príncipe. Names in Portuguese, with and without accents, and English. `unit`: **"Districts"**.
- Príncipe needed no oval (a tap test). Ilhéu das Rolas (Caué) is too small for Natural Earth's outline: it shows in the detail level's shoreline, and on Caué's card.

## Wiring

`COUNTRY_MAPS.STP`; projection: transverse Mercator on 7°E; listed in Africa.

## Data

- Shapes: geoBoundaries STP ADM2 (from OpenStreetMap: ODbL, credited on the map), the 7; fitted to Natural Earth's outline (`FILL_A3`).
- Population: INE, **the 2024 census** (the districts table in "Districts of São Tomé and Príncipe"); they add up to 209,607. Areas: the same table.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and the country's three: volcanic peak or forest (Pico Cão Grande, Obô); cocoa plantation (roça: Monte Café, Água Izé, Sundy...); beach or island (Rolas, the Lagoa Azul, Banana Beach). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py st` (config, parts and facts in
`tools/st_facts.py`; data in `data/st-states.json`, `data/st-parts.json`, `data/st-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps st`: 7 parts, 7 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); taps on Água Grande, Príncipe and Caué open their cards.
