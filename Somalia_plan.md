# Somalia – Plan

The brief for Somalia's country map in Gaia Quest ([jobs/overnight_v24.md](jobs/overnight_v24.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **18 regions** (decided by the user on 2026-12-04: the pre-1991 regions, still official and used for statistics), with **Somaliland as a region filter** (Awdal, Woqooyi Galbeed, Togdheer, Sanaag, Sool) and a line on its regions' cards (declared independence in 1991, recognised by almost no one: Israel in 2025). The federal member states as a second set later. Names in English and Somali spellings; Arabic on the cards. `unit`: **"Regions"**.
- Banaadir (Mogadishu) needed no circle (a tap test).

## Wiring

`COUNTRY_MAPS.SOM`; projection: transverse Mercator on 46°E; listed in Africa.

## Data

- Shapes: geoBoundaries SOM ADM1 (from OpenStreetMap: ODbL, credited on the map), the 18; fitted to Natural Earth's outline (`FILL_A3`). Natural Earth keeps Somaliland as a country of its own (SOL): a new builder option, `ALSO_A3`, counts it in Somalia's outline and keeps it from being drawn as a grey neighbour (Finland, Sudan and South Africa rebuild the same).
- Population: OCHA's estimates for 2025 (subnational population statistics, with the national statistics office; no census since 1975; the table in "Regions of Somalia"); they add up to 19,280,850. Areas: measured from the shapes (no table gives them).
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Somalia's three: coast, port or old city (Mogadishu, Berbera, Zeila, Merca, Hobyo...); clan family (a plain line) or ancient site (Laas Geel's cave paintings); livestock, frankincense or fishing. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py so` (config, parts and facts in
`tools/so_facts.py`; data in `data/so-states.json`, `data/so-parts.json`, `data/so-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps so`: 18 parts, 18 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); a tap on Banaadir opens its card; the filters show 5 (Somaliland) and 13 (Federal Somalia) regions.
