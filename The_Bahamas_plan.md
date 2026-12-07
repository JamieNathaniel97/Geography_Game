# The Bahamas – Plan

The brief for The Bahamas' country map in Gaia Quest ([jobs/overnight_v30.md](jobs/overnight_v30.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **19 islands and island groups**, as the census counts them (New Providence and 18 others), not the 31 local government districts (a judgement call: the census has no district figures). Small islands get ovals. English names. `unit`: **"Islands"**.
- Acklins' and the Berry Islands' seats aren't settled in the sources: they sit out the capitals games.

## Wiring

`COUNTRY_MAPS.BHS`; projection: transverse Mercator on 76°W; listed in North America.

## Data

- Shapes: geoBoundaries BHS ADM1 (CC BY, credited), the 32 dissolved into 19 by tools/bs_islands.py. **Two of its labels are wrong**: its "Harbour Island" is St George's Cay (Spanish Wells), and the real Harbour Island is filed in North Eleuthera: corrected.
- Population: the Department of Statistics, **the 2022 census** (via citypopulation.de); they add up to 398,165, the census total. Areas: measured from the shapes. Seats: Wikidata's coordinates.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and the Bahamas' three: beach, blue hole or reef (Dean's Blue Hole, the Exumas' swimming pigs, Andros' barrier reef); island history (Columbus' landfall, the pirate republic, the Loyalists); tourism or fishing. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py bs` (config, parts and facts in
`tools/bs_facts.py`; data in `data/bs-states.json`, `data/bs-parts.json`, `data/bs-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps bs`: 19 parts, 19 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, 11 island taps (New Providence, Harbour Island, Spanish Wells, Bimini, Rum Cay, San Salvador, Ragged Island, Mayaguana, Berry Islands, Acklins, Crooked Island), tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
