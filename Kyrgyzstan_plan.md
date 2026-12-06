# Kyrgyzstan – Plan

The brief for Kyrgyzstan's country map in Gaia Quest ([jobs/overnight_v18.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 7 regions and the cities of Bishkek and Osh: 9 parts. Names in English, the other transliterations and Kyrgyz Cyrillic. `unit`: **"Regions"**.
- Chüy and Osh regions sit out the capitals games (their offices are in Bishkek and Osh, separate parts; their cards say so), as Belarus's Minsk Region.
- **The enclaves aren't parts:** Uzbekistan's Sokh and Shakhimardan and Tajikistan's Vorukh are their own countries' grey land (taps on them open no region: a test). Uzbekistan's map does the same (Sokh and Shakhimardan in its Fergana Region, Vorukh grey).

## Wiring

`COUNTRY_MAPS.KGZ`; projection: transverse Mercator on 74.5°E; listed in Asia.

## Data

- Shapes: OpenStreetMap's 9 (ODbL, credited on the map), fetched at build time (`python tools/fetch_osm_admin.py kg`), the only source with both cities; the cities are cut out of their regions (`CARVE`: OpenStreetMap's regions have no holes for them) and the parts fitted to Natural Earth's outline (`FILL_A3`), which leaves the enclaves to their countries.
- Population: the National Statistical Committee, 1 January 2025 (via Wikidata); they add up to 7,281,800.
- **Games 5 and 6: the flags (9, all on Commons; the plan said flags or coats if all 9 are there).**

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Kyrgyzstan's three: lake or mountain (Issyk-Kul, Lenin Peak...); nomadic tradition (the yurt, kok-boru, eagle hunting); Silk Road heritage. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py kg` (config, parts and facts in
`tools/kg_facts.py`; data in `data/kg-states.json`, `data/kg-parts.json`, `data/kg-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps kg`: 9 parts, 9 opening their card, names accepted for another part: none, capitals without a dot: none, 9 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); taps on Sokh, Shakhimardan and Vorukh open no region.
