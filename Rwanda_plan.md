# Rwanda – Plan

The brief for Rwanda's country map in Gaia Quest ([jobs/overnight_v20.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 4 provinces and Kigali City: 5 parts (decided by the user 2026-12-04; the 30 districts are downloaded for later). Names in English, Kinyarwanda and French. `unit`: **"Provinces"**.
- **The genocide memorial only where there's a main one** (the user, 2026-12-04): Kigali (Gisozi), Southern (Murambi), Eastern (Nyamata and Ntarama), Western (Bisesero); Northern's card leaves it out. **No repeats:** the UNESCO line names another site where there is one (Nyungwe, Western) and is left out otherwise. Kigali needed no circle (a tap test).

## Wiring

`COUNTRY_MAPS.RWA`; projection: transverse Mercator on 29.9°E; listed in Africa.

## Data

- Shapes: geoBoundaries RWA ADM1 (CC BY 4.0, credited on the map), fitted to Natural Earth's outline (`FILL_A3`) and cut to the high-resolution land (`FIT_LIGHT`: the provinces covered Lake Kivu's edge and the Akagera lakes).
- Population: NISR, the 2022 census; they add up to the national total, 13,246,394.
- **No games 5 and 6** (the provinces have no flags).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Rwanda's three: lake or volcano; genocide memorial (where there's a main one); coffee or tea. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py rw` (config, parts and facts in
`tools/rw_facts.py`; data in `data/rw-states.json`, `data/rw-parts.json`, `data/rw-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps rw`: 5 parts, 5 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); a tap on Kigali opens its card.
