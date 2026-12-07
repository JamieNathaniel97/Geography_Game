# Saint Lucia – Plan

The brief for Saint Lucia's country map in Gaia Quest ([jobs/overnight_v31.md](jobs/overnight_v31.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **10 districts** (formerly quarters; Dauphin and Praslin long merged into Gros Islet and Micoud; Canaries separate), as geoBoundaries draws them. Natural Earth's 11 are the old set. English names. `unit`: **"Districts"**.

## Wiring

`COUNTRY_MAPS.LCA`; projection: transverse Mercator on 60.97°W; listed in North America.

## Data

- Shapes: geoBoundaries LCA ADM1 (CC0), the 10; fitted to Natural Earth's outline.
- Population: the Central Statistics Office, **the 2010 census** (final; as listed in "Quarters of Saint Lucia"; no 2022 figures by district found; citypopulation.de's page wouldn't load); they add up to 159,585 (the table's own total, 165,596, is larger, unexplained there). Areas: the same table.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Saint Lucia's three: peak, volcano or rainforest (the Pitons, Sulphur Springs); beach or bay (Reduit, Sugar Beach, Anse de Sables); historic site or culture (Pigeon Island, Morne Fortune, Choiseul's crafts). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py lc` (config, parts and facts in
`tools/lc_facts.py`; data in `data/lc-states.json`, `data/lc-parts.json`, `data/lc-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps lc`: 10 parts, 10 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, every district tapping right at the start zoom, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
