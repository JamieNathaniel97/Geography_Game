# DR Congo – Plan

The brief for DR Congo's country map in Gaia Quest ([jobs/overnight_v12.md](jobs/overnight_v12.md)), in the pattern of the other country plans.
Written 2026-12-02 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- 26 provinces (since the 2015 split of the old 11), Kinshasa included: 26 parts. French names and English forms (North Kivu, Nord-Kivu) count; the look-alikes (the Kasaïs, the Kivus, the Ubangis, the Uélés, Kwango and Kwilu, Tshopo and Tshuapa, the Lomamis) never count for each other. `unit`: **"Provinces"**.
- Kinshasa taps correctly at every zoom (100%): no circle needed.

## Wiring

`COUNTRY_MAPS.COD` (Africa); projection: transverse Mercator on 23.5°E. A map credit line: 'geoBoundaries, © OpenStreetMap contributors (ODbL)'.

## Data

- Shapes: geoBoundaries COD ADM1 (OpenStreetMap-derived, ODbL), the only source with the 26 (Natural Earth has the 11 before 2015); cut to Natural Earth's outline (`CLIP_A3`).
- Population: the National Institute of Statistics' estimates for mid-2020 (via Wikidata), the only complete set by province; there has been no census since 1984 (the card says '(2020)'). They add up to 105,586,600.
- **No games 5 and 6** (1 provincial flag on Commons).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and DR Congo's three: main language; mineral; river or rainforest. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-02 with the shared builder: `python tools/build_country.py cd` (config, parts and facts in
`tools/cd_facts.py`; data in `data/cd-states.json`, `data/cd-parts.json`, `data/cd-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps cd`: 26 parts, 26 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
