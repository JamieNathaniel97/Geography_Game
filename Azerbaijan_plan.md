# Azerbaijan – Plan

The brief for Azerbaijan's country map in Gaia Quest ([jobs/overnight_v14.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 14 economic regions of the 2021 reform: 14 parts (the default decided 2026-12-02), Baku and Nakhchivan among them. Names in English and Azerbaijani (Qarabağ, Şəki-Zaqatala), with and without the Azerbaijani letters. `unit`: **"Economic regions"**.
- The regions have no capitals: the capitals games use each region's largest town (as Slovenia's); East Zangezur, whose towns are being rebuilt after the 1990s war, sits them out (its card says so).
- Nagorno-Karabakh: held by Azerbaijan since 2023; the disputes layer's card already reads as history, so nothing changed there.

## Wiring

`COUNTRY_MAPS.AZE`; projection: transverse Mercator on 47.5°E; listed in Europe and Asia.

## Data

- Shapes: Natural Earth's 78 districts and cities (public domain), dissolved into the 14 regions (`SHAPES`) with the 2021 decree's membership; Natural Earth repeats a few codes and files Lachin as "AZ-LAN", so its rows are written to tools/downloads/az/ne_districts.geojson with a unique key each. The high-resolution coast for the Caspian.
- Population and areas: the State Statistical Committee, 2026 estimates (the regions' table); they add up to 10,262,400.
- **No games 5 and 6** (the regions have no symbols).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Azerbaijan's three: oil or gas; mud volcanoes or nature; carpet or music tradition (mugham). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py az` (config, parts and facts in
`tools/az_facts.py`; data in `data/az-states.json`, `data/az-parts.json`, `data/az-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps az`: 14 parts, 14 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
