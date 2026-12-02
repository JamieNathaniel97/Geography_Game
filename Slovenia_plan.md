# Slovenia – Plan

The brief for Slovenia's country map in Gaia Quest ([jobs/overnight_v9.md](jobs/overnight_v9.md)), in the pattern of the other country plans.
Written 2026-12-02 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 12 statistical regions (NUTS 3; Slovenia has no official top-level units): 12 parts. Names in English and Slovene (Gorenjska, Obalno-kraška...), with and without accents, and with 'regija'. `unit`: **"Regions"**.
- The regions have no capitals: the capitals games use each region's main town (as Latvia's), and the card says so.

## Wiring

`COUNTRY_MAPS.SVN` (Europe); projection: transverse Mercator on 15°E (as D96/TM, the national grid).

## Data

- Shapes: Natural Earth's 193 municipalities dissolved into the 12 regions (`SHAPES`), with the membership from the 12 regions' Wikipedia articles (downloaded to tools/downloads/si/wiki/regions/), as since 2015: Litija in Central Sava, Bistrica ob Sotli and Radeče in Lower Sava (the 19 newer municipalities were split inside one region, so the old 193 dissolve cleanly). The coast: Coastal–Karst, from the high-resolution shoreline.
- Population and area: Statistical Office of the Republic of Slovenia, 1 January 2025 (the regions' table on Wikipedia); they add up to the national total, 2,130,850.
- **No games 5 and 6** (the statistical regions have no symbols).
- The 212 municipalities stay downloaded for a possible second set (tools/downloads/si/: Wikidata, articles, census; geoBoundaries SVN ADM2).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Slovenia's three: historic region; caves or Alps; wine region. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-02 with the shared builder: `python tools/build_country.py si` (config, parts and facts in
`tools/si_facts.py`; data in `data/si-states.json`, `data/si-parts.json`, `data/si-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps si`: 12 parts, 12 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
