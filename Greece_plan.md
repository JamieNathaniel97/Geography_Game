# Greece – Plan

The brief for Greece's country map in Gaia Quest ([jobs/overnight_v6.md](jobs/overnight_v6.md)), in the pattern of the other
country plans. Written 2026-11-29 from the batch file's decisions. **No open questions** (the judgement calls
made while building are marked as such).

## What's on the map

- 13 regions (periféries) and Mount Athos: 14 parts. Latin transliterations accepted (Attiki, Kriti, Peloponnisos). `unit`: **"Regions"**.

## Wiring

`COUNTRY_MAPS.GRC` (Europe); projection: transverse Mercator on 24°E (as the Greek Grid).

## Data

- Shapes: Natural Earth's 13 regions (the 2011 map) and Mount Athos, current. Mount Athos gets the map's automatic small-part circle; the island regions tap correctly without ovals.
- Population: ELSTAT, 1 January 2025, via Eurostat (NUTS 2); Mount Athos is its 2021 census figure (1,746), taken out of Central Macedonia. They add up to the national total, 10,372,335.
- **Games 5 and 6: none (the regions have no official flags; only 2 flags and 3 arms were found).**

## Learning card

Name, kind, capital, population, area and rank, and the flag where there is one. **More facts (approved by the user):**
the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest point; natural
wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the capital) and
Greece's three: ancient site or myth; island group; olive oil, feta or wine. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-11-29 with the shared builder: `python tools/build_country.py gr` (config, parts and facts in
`tools/gr_facts.py`; data in `data/gr-states.json`, `data/gr-parts.json`, `data/gr-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps gr`: 14 parts, 14 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
