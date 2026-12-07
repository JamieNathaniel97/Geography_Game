# Antigua and Barbuda – Plan

The brief for Antigua and Barbuda's country map in Gaia Quest ([jobs/overnight_v31.md](jobs/overnight_v31.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **6 parishes, Barbuda and Redonda** (8); the two dependencies as ovals. English names. `unit`: **"Parishes"**.
- St John's, Parham and Codrington are the clear seats; the other parishes (and uninhabited Redonda) sit out the capitals games.

## Wiring

`COUNTRY_MAPS.ATG`; projection: transverse Mercator on 61.9°W; listed in North America.

## Data

- Shapes: Natural Earth's 8 (public domain; geoBoundaries' ATG ADM1 agrees).
- Population: the Statistics Division, **the 2011 census** (as listed in the parishes article, citing the census profile; no 2021 parish figures found; citypopulation.de's page wouldn't load); they add up to 85,567, the census total. Redonda: no residents (population 0). Areas: measured from the shapes.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and the country's three: beach, bay or reef; historic site (Nelson's Dockyard, Betty's Hope); island life (Barbuda's frigatebirds, Redonda). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py ag` (config, parts and facts in
`tools/ag_facts.py`; data in `data/ag-states.json`, `data/ag-parts.json`, `data/ag-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps ag`: 8 parts, 8 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, every parish and the Barbuda and Redonda ovals tapping right at the start zoom, tap accuracy 100% whole map, 96.7% at ×2.5 (two border samples), 100% zoomed in (detail level: yes).
