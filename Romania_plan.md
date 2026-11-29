# Romania – Plan

The brief for Romania's country map in Gaia Quest ([jobs/overnight_v6.md](jobs/overnight_v6.md)), in the pattern of the other
country plans. Written 2026-11-29 from the batch file's decisions. **No open questions** (the judgement calls
made while building are marked as such).

## What's on the map

- 41 counties (județe) and Bucharest: 42 parts. Names with and without diacritics accepted (Iași / Iasi), and the Hungarian names of the Székely Land seats. `unit`: **"Counties"**.

## Wiring

`COUNTRY_MAPS.ROU` (Europe); projection: stereographic centred on 25°E 46°N (as Stereo 70).

## Data

- Shapes: Natural Earth's 41 counties and Bucharest, current. Bucharest, inside Ilfov, gets the map's automatic circle for small parts.
- Population: National Institute of Statistics, usually resident population on 1 January 2025, via Eurostat (NUTS 3); they add up to the national total, 19,043,151.
- **Games 5 and 6: the county coats of arms and Bucharest's (42; only 9 counties have flags).**

## Learning card

Name, kind, capital, population, area and rank, and the flag where there is one. **More facts (approved by the user):**
the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest point; natural
wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the capital) and
Romania's three: historic province; castle or painted monastery; the Carpathians or the Danube Delta. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-11-29 with the shared builder: `python tools/build_country.py ro` (config, parts and facts in
`tools/ro_facts.py`; data in `data/ro-states.json`, `data/ro-parts.json`, `data/ro-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps ro`: 42 parts, 42 opening their card, names accepted for another part: none, capitals without a dot: none, 42 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
