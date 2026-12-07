# Singapore – Plan

The brief for Singapore's country map in Gaia Quest ([jobs/overnight_v29.md](jobs/overnight_v29.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **The 5 planning regions** (Central, East, North, North-East, West: the batch file's default), the 55 planning areas for a second set later. Names in English with the Malay; Chinese, Malay and Tamil on the cards. `unit`: **"Regions"**.
- Each region's capital is its **regional centre** in the Master Plan (Downtown Core, Tampines, Woodlands, Seletar, Jurong East), said so on the card (a judgement call: the regions have no seats).

## Wiring

`COUNTRY_MAPS.SGP`; projection: transverse Mercator on 103.82°E; listed in Asia.

## Data

- Shapes: geoBoundaries SGP ADM1 (from OpenStreetMap: ODbL, credited), the 5; fitted to Natural Earth's outline.
- Population: the Department of Statistics, **the resident population at June 2025** by planning area (via citypopulation.de), summed by region with the URA's lists; they add up to 4,204,530 (the national 4,204,520 differs by rounding). **The 1.9 million non-residents aren't counted by area** (said in the source line). Areas: measured from the shapes.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Singapore's three: landmark (Marina Bay Sands, the Jewel, the zoo); hawker centre or food; neighbourhood or heritage area (Chinatown, Little India, Kampong Glam, Katong, Pulau Ubin). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py sg` (config, parts and facts in
`tools/sg_facts.py`; data in `data/sg-states.json`, `data/sg-parts.json`, `data/sg-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps sg`: 5 parts, 5 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, Central, East, North and West taps, Central's Tamil name in the font and readable in light and dark, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
