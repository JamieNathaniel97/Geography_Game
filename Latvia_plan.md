# Latvia – Plan

The brief for Latvia's country map in Gaia Quest ([jobs/overnight_v5.md](jobs/overnight_v5.md)), in the pattern of the other
country plans. Written 2026-11-29 from the batch file's decisions. **No open questions** (the judgement calls
made while building are marked as such).

## What's on the map

- **5 planning regions** (*plānošanas reģioni*): Riga, Kurzeme, Vidzeme, Latgale and Zemgale (also "Courland", "Semigallia", "Riga Planning Region" and so on). The capitals games use each region's main city (planning regions have no capital; the card says so). The 43 municipalities are downloaded for a possible second set. `unit`: **"Regions"**.

## Wiring

`COUNTRY_MAPS.LVA` (Europe); projection: transverse Mercator on 24°E (LKS-92).

## Data

- Shapes: Natural Earth has the 119 municipalities from before 2021, so the regions are dissolved from geoBoundaries' 43 municipalities of 2021 (CC BY 4.0, from the Geoportal of Latvia; credited on the map) with the current membership: Tukums moved to Kurzeme, and Limbaži, Ogre and Saulkrasti to Vidzeme (2025); Varakļāni joined Madona (July 2025). New builder option: `SHAPES` (parts from another boundaries file, dissolved by groups).
- Population: 1 January 2026, the Central Statistical Bureau's figures for each municipality (via Wikidata: the bureau's own site didn't answer), added up by region: 1,845,096, the national total exactly.
- **Games 5 and 6: none (the planning regions have no flags or arms).**

## Learning card

Name, kind, capital, population, area and rank, and the flag where there is one. **More facts (approved by the user):**
the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest point; natural
wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the capital) and
Latvia's three: **historic land**, **amber or coast**, **folk song (dainas)**. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-11-29 with the shared builder: `python tools/build_country.py lv` (config, parts and facts in
`tools/lv_facts.py`; data in `data/lv-states.json`, `data/lv-parts.json`, `data/lv-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps lv`: 5 parts, 5 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
