# Grenada – Plan

The brief for Grenada's country map in Gaia Quest ([jobs/overnight_v31.md](jobs/overnight_v31.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **6 parishes and Carriacou and Petite Martinique** (an oval). English names. `unit`: **"Parishes"**.
- St David has no main town in the sources: it sits out the capitals games.

## Wiring

`COUNTRY_MAPS.GRD`; projection: transverse Mercator on 61.6°W; listed in North America.

## Data

- Shapes: Natural Earth's 7 (public domain; geoBoundaries' are CC BY-SA: not used).
- Population: the Central Statistics Office, **the 2022 census** (preliminary; via citypopulation.de); they add up to 108,279 (the census total, 109,021, also counts 742 people in institutions or homeless). Areas: the same source.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Grenada's three: spice (nutmeg, cocoa); beach, reef or falls (Grand Anse, the underwater sculptures); historic site (Fort George, Leapers' Hill). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py gd` (config, parts and facts in
`tools/gd_facts.py`; data in `data/gd-states.json`, `data/gd-parts.json`, `data/gd-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps gd`: 7 parts, 7 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, every parish and the Carriacou oval tapping right at the start zoom, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
