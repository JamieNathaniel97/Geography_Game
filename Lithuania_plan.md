# Lithuania – Plan

The brief for Lithuania's country map in Gaia Quest ([jobs/overnight_v5.md](jobs/overnight_v5.md)), in the pattern of the other
country plans. Written 2026-11-29 from the batch file's decisions. **No open questions** (the judgement calls
made while building are marked as such).

## What's on the map

- **10 counties** (*apskritys*), shown as "Vilnius County" and so on ("Vilnius", "Vilniaus apskritis" and letters without their accents also count). No ovals or insets needed. `unit`: **"Counties"**.

## Wiring

`COUNTRY_MAPS.LTU` (Europe); projection: transverse Mercator on 24°E (LKS-94).

## Data

- Shapes: Natural Earth admin-1 (10, current).
- Population: Statistics Lithuania, resident population on 1 January 2026 (dataflow S3R167_M3010203, its open SDMX API); the counties add up to the national total, 2,887,592.
- **Games 5 and 6: flags (all 10 counties have official flags).**

## Learning card

Name, kind, capital, population, area and rank, and the flag where there is one. **More facts (approved by the user):**
the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest point; natural
wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the capital) and
Lithuania's three: **ethnographic region**, **basketball club**, **hill fort or castle**. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-11-29 with the shared builder: `python tools/build_country.py lt` (config, parts and facts in
`tools/lt_facts.py`; data in `data/lt-states.json`, `data/lt-parts.json`, `data/lt-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps lt`: 10 parts, 10 opening their card, names accepted for another part: none, capitals without a dot: none, 10 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
