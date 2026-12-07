# Monaco – Plan

The brief for Monaco's country map in Gaia Quest ([jobs/overnight_v29.md](jobs/overnight_v29.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **8 wards** as a close-up map (decided by the user 2026-12-04: the wards). OpenStreetMap draws 9; the census counts the tiny Ravin de Sainte-Dévote with Les Moneghetti, so they're one part. French names. `unit`: **"Wards"**.
- **No capitals** (the wards have no seats): the capital games are hidden (new: a map's `noCaps`).
- **No grey neighbours**: Natural Earth's France is a coarse triangle lying over the sea at this scale (new builder option `NO_GREY`).

## Wiring

`COUNTRY_MAPS.MCO`; projection: transverse Mercator on 7.42°E; listed in Europe.

## Data

- Shapes: OpenStreetMap's admin level 10 (ODbL, credited), the 9 made 8. They take in Port Hercule's water: kept, since the high-resolution shoreline file is older than Fontvieille's reclaimed land. New builder options for a city-state: `SIMPLIFY`/`DECIMALS` (finer lines), `DETAIL_LAND = "parts"` (the wards are the detail level's land) and a smaller scrap threshold for small windows.
- Population: IMSEE, **the 2016 census** by ward (the latest by ward; via citypopulation.de); they add up to 37,309 (the census total, 37,308, differs by rounding). Areas: the same source.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Monaco's three: landmark (the palace, the casino, the Oceanographic Museum); the Grand Prix (Casino Square, the Fairmont hairpin, Sainte-Dévote, the tunnel); port or beach. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py mc` (config, parts and facts in
`tools/mc_facts.py`; data in `data/mc-states.json`, `data/mc-parts.json`, `data/mc-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps mc`: 8 parts, 8 opening their card, names accepted for another part: none, 0 flags, every ward tapping right at the start zoom, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
