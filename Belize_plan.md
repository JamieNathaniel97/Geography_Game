# Belize – Plan

The brief for Belize's country map in Gaia Quest ([jobs/overnight_v30.md](jobs/overnight_v30.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **6 districts**; the cayes inside their districts (Ambergris Caye taps as Belize District without an oval). English names with the Spanish. `unit`: **"Districts"**.
- **Guatemala's claim** (about half of Belize; at the ICJ since 2019): a line on Belize District's card. **The Sapodilla Cayes** (also claimed by Honduras and Guatemala) are drawn by the disputes layer and open their dispute card.

## Wiring

`COUNTRY_MAPS.BLZ`; projection: transverse Mercator on 88.5°W; listed in North America.

## Data

- Shapes: Natural Earth's 6 (public domain; geoBoundaries' BLZ ADM1 agrees).
- Population: the Statistical Institute of Belize's **estimates for 1 July 2025** (via citypopulation.de; newer than the 2022 census); they add up to 417,633 (the national 417,634 differs by rounding). Areas: measured from the shapes.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Belize's three: reef, caye or blue hole (the Great Blue Hole, Glover's Reef); Maya site (Caracol, Xunantunich, Lamanai, Altun Ha); main people (Mestizo, Kriol, Maya, Garifuna, Mennonite). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py bz` (config, parts and facts in
`tools/bz_facts.py`; data in `data/bz-states.json`, `data/bz-parts.json`, `data/bz-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps bz`: 6 parts, 6 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, Belize City, Toledo, Ambergris Caye and Corozal taps, the Sapodilla Cayes opening their dispute card, tap accuracy 100% whole map, 98% at ×2.5 (one sample on the coast), 100% zoomed in (detail level: yes).
