# Denmark – Plan

The brief for Denmark's country map in Gaia Quest ([jobs/overnight_v5.md](jobs/overnight_v5.md)), in the pattern of the other
country plans. Written 2026-11-29 from the batch file's decisions. **No open questions** (the judgement calls
made while building are marked as such).

## What's on the map

- **5 regions** (*regioner*): North Denmark, Central Denmark, Southern Denmark, the Capital Region and Zealand (the Danish names count too). Bornholm, part of the Capital Region, sits in a framed inset in the Kattegat. The Faroe Islands and Greenland are left off (not regions). `unit`: **"Regions"**.

## Wiring

`COUNTRY_MAPS.DNK` (Europe); projection: transverse Mercator on 11°E.

## Data

- Shapes: Natural Earth admin-1 (5, current); Bornholm moved into an inset (`INSETS` with `part_box`, so only its piece of the Capital Region moves).
- Population: Statistics Denmark, 1 January 2026 (table FOLK1A, its open API); the regions add up to the national total, 6,025,603.
- **Games 5 and 6: none (the regions have logos, not flags or arms; the downloaded logos aren't shown).**

## Learning card

Name, kind, capital, population, area and rank, and the flag where there is one. **More facts (approved by the user):**
the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest point; natural
wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the capital) and
Denmark's three: **islands**, **Viking heritage site**, **Danish design or brand**. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-11-29 with the shared builder: `python tools/build_country.py dk` (config, parts and facts in
`tools/dk_facts.py`; data in `data/dk-states.json`, `data/dk-parts.json`, `data/dk-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps dk`: 5 parts, 5 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
