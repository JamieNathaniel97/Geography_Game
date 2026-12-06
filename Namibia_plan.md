# Namibia – Plan

The brief for Namibia's country map in Gaia Quest ([jobs/overnight_v20.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 14 regions (Kavango East and West since 2013, when Caprivi became Zambezi): 14 parts. English names, with Afrikaans and local names on the cards. `unit`: **"Regions"**.
- Walvis Bay is part of Erongo.

## Wiring

`COUNTRY_MAPS.NAM`; projection: transverse Mercator on 18°E; listed in Africa.

## Data

- Shapes: **judgement call:** OpenStreetMap's 14 (ODbL, credited on the map), fetched at build time (a new set, `na`, in fetch_osm_admin.py): geoBoundaries' NAM ADM1, the planned source, turned out to have the old single Kavango (and Angola's Cunene), and Natural Earth's has 13. Fitted to Natural Earth's outline (`FILL_A3`).
- Population and areas: the Namibia Statistics Agency, the 2023 census; they add up to the national total, 3,022,401.
- **No games 5 and 6** (the regions have no flags).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Namibia's three: desert or canyon (the Namib, the Kalahari, Fish River Canyon...); main ethnic group (Ovambo, Herero, Himba, Nama...); diamonds, uranium or other mining. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py na` (config, parts and facts in
`tools/na_facts.py`; data in `data/na-states.json`, `data/na-parts.json`, `data/na-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps na`: 14 parts, 14 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
