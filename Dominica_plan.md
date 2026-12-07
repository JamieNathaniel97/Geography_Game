# Dominica – Plan

The brief for Dominica's country map in Gaia Quest ([jobs/overnight_v31.md](jobs/overnight_v31.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **10 parishes.** English names with the French; "Saint" and "St." both accepted; Kwéyòl/French on the cards. `unit`: **"Parishes"**.
- St Andrew, St David and St Paul have no single main town in the sources: they sit out the capitals games.

## Wiring

`COUNTRY_MAPS.DMA`; projection: transverse Mercator on 61.35°W; listed in North America.

## Data

- Shapes: Natural Earth's 10 (public domain; geoBoundaries' DMA ADM1 agrees).
- Population: the Central Statistics Office, **the 2011 census** (preliminary; via citypopulation.de, the latest by parish there); they add up to 71,293, the census total. Areas: the same source.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Dominica's three: lake, falls or rainforest (the Boiling Lake, Trafalgar Falls, Champagne Reef); Kalinago or Creole culture (the Kalinago Territory); historic site (Fort Shirley, Fort Young). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py dm` (config, parts and facts in
`tools/dm_facts.py`; data in `data/dm-states.json`, `data/dm-parts.json`, `data/dm-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps dm`: 10 parts, 10 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, every parish tapping right at the start zoom, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
