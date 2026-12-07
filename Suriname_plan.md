# Suriname – Plan

The brief for Suriname's country map in Gaia Quest ([jobs/overnight_v30.md](jobs/overnight_v30.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **10 districts**; a circle for Paramaribo. Dutch names with the English forms. `unit`: **"Districts"**.
- **The Tigri area** (held by Guyana, claimed by Suriname) is Guyana's grey land, with its dispute card (the disputes layer), drawn as held; the Lawa headwaters claim is a line on Sipaliwini's card.
- Sipaliwini has no seat (run from Paramaribo): it sits out the capitals games.

## Wiring

`COUNTRY_MAPS.SUR`; projection: transverse Mercator on 55.8°W; listed in South America.

## Data

- Shapes: Natural Earth's 10 (public domain; geoBoundaries' SUR ADM1 agrees).
- Population: the General Bureau of Statistics, **the 2012 census** (via citypopulation.de, the latest by district there); they add up to 541,638, the census total. Areas: measured from the shapes.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Suriname's three: rainforest or river (the Central Suriname Nature Reserve, Brokopondo, Galibi); main people (Hindustani, Maroon, Creole, Javanese, Indigenous); gold, bauxite or rice. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py sr` (config, parts and facts in
`tools/sr_facts.py`; data in `data/sr-states.json`, `data/sr-parts.json`, `data/sr-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps sr`: 10 parts, 10 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, Paramaribo's circle, Sipaliwini and Wanica taps, the Tigri area opening its dispute card, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
