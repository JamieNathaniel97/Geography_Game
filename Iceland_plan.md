# Iceland – Plan

The brief for Iceland's country map in Gaia Quest ([jobs/overnight_v5.md](jobs/overnight_v5.md)), in the pattern of the other
country plans. Written 2026-11-29 from the batch file's decisions. **No open questions** (the judgement calls
made while building are marked as such).

## What's on the map

- **8 regions** (*landshlutar*): the Capital Region, Southern Peninsula, Western Region, Westfjords, Northwestern, Northeastern, Eastern and Southern Regions (the Icelandic names count too). The capitals games use each region's main town (the regions have no official capital; the card says so). `unit`: **"Regions"**.

## Wiring

`COUNTRY_MAPS.ISL` (Europe); projection: Lambert conformal conic, standard parallels 64.25°N and 65.75°N, centred on 19°W (ISN93).

## Data

- Shapes: Natural Earth's regions, with Reykjavík (a separate feature there) merged into the Capital Region (`MERGE`).
- Population: Statistics Iceland, 1 January 2026 (table MAN02005, its open API), the municipalities added up by region: 394,324, the national total exactly.
- **Games 5 and 6: none (the regions have no flags or arms).**

## Learning card

Name, kind, capital, population, area and rank, and the flag where there is one. **More facts (approved by the user):**
the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest point; natural
wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the capital) and
Iceland's three: **volcano or glacier**, **geothermal or hot spring**, **saga or Viking-age story**. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-11-29 with the shared builder: `python tools/build_country.py is` (config, parts and facts in
`tools/is_facts.py`; data in `data/is-states.json`, `data/is-parts.json`, `data/is-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps is`: 8 parts, 8 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
