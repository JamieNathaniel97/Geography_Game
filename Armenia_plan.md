# Armenia – Plan

The brief for Armenia's country map in Gaia Quest ([jobs/overnight_v14.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 10 provinces (marzer) and Yerevan: 11 parts. Names in English and the other transliterations (Kotaik, Siunik, Erevan); the Armenian script on the cards (a new font subset, fonts/gq-armenian.woff), not in the name games (they take Latin letters). `unit`: **"Provinces"**.

## Wiring

`COUNTRY_MAPS.ARM` (Asia); projection: transverse Mercator on 45°E.

## Data

- Shapes: Natural Earth's 11 (current). Landlocked: Lake Sevan from the high-resolution shoreline.
- Population and areas: Armstat, the 2022 census; they add up to the national total, 2,932,731. **Judgement call:** a 2025 estimate was downloaded for Yerevan only, so one census keeps the parts comparable.
- **No games 5 and 6** (1 flag and 4 coats of arms on Commons).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Armenia's three: monastery or church; Mount Ararat view or Lake Sevan; khachkar or old script heritage. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py am` (config, parts and facts in
`tools/am_facts.py`; data in `data/am-states.json`, `data/am-parts.json`, `data/am-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps am`: 11 parts, 11 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags in the games, tap accuracy 100% whole map, 99% at ×2.5 (one tap on Lake Sevan finds no part), 100% zoomed in (detail level: yes); Yerevan's card shows its Armenian name and the font has it (a new check in the maps suite).
