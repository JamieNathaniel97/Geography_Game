# Fiji – Plan

The brief for Fiji's country map in Gaia Quest ([jobs/overnight_v32.md](jobs/overnight_v32.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **14 provinces and Rotuma** (15; the batch file's default), with the **4 divisions** as region filters (Central 5, Eastern 4, Northern 3, Western 3). **Rotuma** in an inset; ovals for the Lau and Lomaiviti groups. English names. `unit`: **"Provinces"**.
- **Across the 180th meridian**: the map runs on to 181.8°E, centred on 179.2°E. App fix: a tap east of 180° (read as -179°) now finds parts stored past 180° (the bounds check also tries ±360°); New Zealand's map still passes.

## Wiring

`COUNTRY_MAPS.FJI`; projection: transverse Mercator on 179.2°E; listed in Oceania.

## Data

- Shapes: geoBoundaries FJI ADM2 (CC BY, credited), the 15, joined across the 180th meridian by tools/fj_provinces.py (each vertex west of 0° moved 360° east). Natural Earth has 5. The detail level uses the parts as its land (the shoreline file stops at 180°).
- Population: the Fiji Bureau of Statistics, **the 2017 census** (via citypopulation.de); they add up to 884,887, the census total. Areas: measured from the shapes (with a projection centred on 180°).
- Naitasiri, Namosi, Rewa and Tailevu have no clear provincial seat in the sources: they sit out the capitals games.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Fiji's three: island, beach or reef (Taveuni's Rainbow Reef, Beqa, the Great Astrolabe Reef); Fijian or Indo-Fijian heritage (Levuka, Bau, the Sigatoka dunes); sugar, tourism or rugby. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py fj` (config, parts and facts in
`tools/fj_facts.py`; data in `data/fj-states.json`, `data/fj-parts.json`, `data/fj-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps fj`: 15 parts, 15 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, taps on both sides of 180° (Vanua Levu's Cakaudrove and Taveuni), Rewa, Macuata, Ba, two Lau ovals, the Lomaiviti oval and the Rotuma inset, the division filters, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
