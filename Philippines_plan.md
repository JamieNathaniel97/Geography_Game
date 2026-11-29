# Philippines – Plan

The brief for Philippines's country map in Gaia Quest ([jobs/overnight_v7.md](jobs/overnight_v7.md)), in the pattern of the other
country plans. Written 2026-11-29 from the batch file's decisions. **No open questions** (the judgement calls
made while building are marked as such).

## What's on the map

- 18 regions, including the Negros Island Region (2024) and Bangsamoro. Listed as 'Philippines' ('Focus on the Philippines'). `unit`: **"Regions"**.

## Wiring

`COUNTRY_MAPS.PHL` (Asia); projection: transverse Mercator on 122°E.

## Data

- Shapes: dissolved from geoBoundaries' 87 provinces (NAMRIA, PSA, OCHA; CC BY 3.0 IGO, credited on the map) with the current membership: Negros Island Region (Negros Occidental, Negros Oriental, Siquijor); Sulu in Zamboanga Peninsula (out of Bangsamoro since the 2024 Supreme Court ruling); Cotabato City in Bangsamoro. The builder now repairs invalid source shapes (this file had some).
- Population: the 2024 census (PSA, via Wikidata): regions as published; Zamboanga Peninsula with Sulu added (1,146,097); Bangsamoro as the national total less the other 17. They add up to 112,729,484.
- **Games 5 and 6: none (the regions have no official flags).**

## Learning card

Name, kind, capital, population, area and rank, and the flag where there is one. **More facts (approved by the user):**
the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest point; natural
wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the capital) and
Philippines's three: island group; main language; volcano or beach. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-11-29 with the shared builder: `python tools/build_country.py ph` (config, parts and facts in
`tools/ph_facts.py`; data in `data/ph-states.json`, `data/ph-parts.json`, `data/ph-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps ph`: 18 parts, 18 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
