# Laos – Plan

The brief for Laos' country map in Gaia Quest ([jobs/overnight_v18.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 17 provinces and Vientiane Prefecture: 18 parts (Xaisomboun re-made in 2013). Names in English with the other romanisations; Lao script on the cards (a new font subset, fonts/gq-lao.woff), not in the name games. `unit`: **"Provinces"**.
- Vientiane Prefecture (the capital) and Vientiane Province are told apart (a tap test). Unexploded bombs: a plain line on Xiangkhouang's card.

## Wiring

`COUNTRY_MAPS.LAO`; projection: transverse Mercator on 104°E; listed in Asia.

## Data

- Shapes: geoBoundaries LAO ADM1 (OpenStreetMap-derived, ODbL, credited on the map), the only source with Xaisomboun; fitted to Natural Earth's outline (`FILL_A3`). Landlocked: the Mekong and the reservoirs from the high-resolution shoreline.
- Population and areas: the Lao Statistics Bureau's mid-2023 estimates; they add up to 7,543,900.
- **No games 5 and 6** (the provinces have no flags).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Laos' three: temple or stupa; river or waterfall (the Mekong, Khone Phapheng); main ethnic group (Lao, Khmu, Hmong...). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py la` (config, parts and facts in
`tools/la_facts.py`; data in `data/la-states.json`, `data/la-parts.json`, `data/la-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps la`: 18 parts, 18 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); a tap on Vientiane Prefecture opens it; Luang Prabang's card shows its Lao name with the font.
