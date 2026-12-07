# Saint Kitts and Nevis – Plan

The brief for Saint Kitts and Nevis' country map in Gaia Quest ([jobs/overnight_v31.md](jobs/overnight_v31.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **14 parishes** (9 on St Kitts, 5 on Nevis), with the two islands as region filters. English names, "Saint" and "St." both accepted, with and without the town. `unit`: **"Parishes"**.
- **No capital games** (`noCaps`): the parishes' names already carry their towns (Saint George Basseterre, Saint Paul Charlestown...), so a capitals game would only repeat them (a judgement call).

## Wiring

`COUNTRY_MAPS.KNA`; projection: transverse Mercator on 62.7°W; listed in North America.

## Data

- Shapes: Natural Earth's 14 (public domain; geoBoundaries' are CC BY-SA: not used).
- Population: the Department of Statistics, **the 2011 census** (its own parish table, stats.gov.kn; the 2022 census's parish figures weren't found from an official source); they add up to 47,195, the census total. Areas: measured from the shapes.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, population, area and rank. **More facts (approved by the user):** the 17 shared ones and the country's three: volcano, beach or rainforest (Mount Liamuiga, Nevis Peak, Pinney's Beach); sugar, the railway or plantations (the Scenic Railway); historic site (Brimstone Hill, the Hamilton museum, Bloody Point). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py kn` (config, parts and facts in
`tools/kn_facts.py`; data in `data/kn-states.json`, `data/kn-parts.json`, `data/kn-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps kn`: 14 parts, 14 opening their card, names accepted for another part: none, 0 flags, every parish tapping right at the start zoom, the island filters (9 and 5), tap accuracy 100% whole map, 95% at ×2.5 (two coastal samples), 100% zoomed in (detail level: yes).
