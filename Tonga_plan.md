# Tonga – Plan

The brief for Tonga's country map in Gaia Quest ([jobs/overnight_v32.md](jobs/overnight_v32.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **5 island divisions** (Tongatapu, Vava'u, Ha'apai, 'Eua, the Niuas); the outer groups as ovals. Tongan names, with and without the fakauʻa. `unit`: **"Divisions"**.
- The Minerva Reefs (claimed by Fiji too): a line on Tongatapu's card.

## Wiring

`COUNTRY_MAPS.TON`; projection: transverse Mercator on 174.8°W; listed in Oceania.

## Data

- Shapes: Natural Earth's 5 (public domain; geoBoundaries' TON ADM1 agrees).
- Population: the Tonga Statistics Department, **the 2021 census** (via citypopulation.de); they add up to 100,179, the census total. Areas: measured from the shapes.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Tonga's three: ancient site or royal tombs (the Ha'amonga, the langi); whales, reef or island (Vava'u's humpbacks); volcano (Hunga Tonga–Hunga Ha'apai 2022, Tofua, Niuafo'ou). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py to` (config, parts and facts in
`tools/to_facts.py`; data in `data/to-states.json`, `data/to-parts.json`, `data/to-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps to`: 5 parts, 5 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, Tongatapu and the Vava'u, Ha'apai, 'Eua and Niuas ovals (both Niuas islands), tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
