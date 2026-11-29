# Kenya – Plan

The brief for Kenya's country map in Gaia Quest ([jobs/overnight_v8.md](jobs/overnight_v8.md)), in the pattern of the other
country plans. Written 2026-11-29 from the batch file's decisions. **No open questions** (the judgement calls
made while building are marked as such).

## What's on the map

- 47 counties (since 2013). Mombasa, Nairobi and the small western counties tap correctly at every zoom (the map's automatic small-part circles where needed). `unit`: **"Counties"**.

## Wiring

`COUNTRY_MAPS.KEN` (Africa); projection: transverse Mercator on 38°E.

## Data

- Shapes: geoBoundaries' ADM1 (47 counties; RCMRD, public domain): Natural Earth has only the 8 old provinces. The Ilemi Triangle follows the disputes layer.
- Population: the 2019 census (KNBS), the latest; they add up to the national total, 47,564,296.
- **Games 5 and 6: none: the county flags' and seals' licences weren't checked (left for later).**

## Learning card

Name, kind, capital, population, area and rank, and the flag where there is one. **More facts (approved by the user):**
the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest point; natural
wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the capital) and
Kenya's three: main ethnic group; wildlife park; former province. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-11-29 with the shared builder: `python tools/build_country.py ke` (config, parts and facts in
`tools/ke_facts.py`; data in `data/ke-states.json`, `data/ke-parts.json`, `data/ke-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps ke`: 47 parts, 47 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
