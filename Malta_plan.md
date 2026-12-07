# Malta – Plan

The brief for Malta's country map in Gaia Quest ([jobs/overnight_v28.md](jobs/overnight_v28.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **6 regions**: the 5 of the 2021 law (Northern, Port, Eastern, Southern, Western) and Gozo (the batch file's default); the 68 local councils for a close-up set later. Names in English with the Maltese; Maltese on the cards. `unit`: **"Regions"**.
- **An oval for Comino** (in Għajnsielem, so the Gozo region).
- The Eastern Region's seat, San Ġwann, is just outside it: said on the card.

## Wiring

`COUNTRY_MAPS.MLT`; projection: transverse Mercator on 14.4°E; listed in Europe.

## Data

- Shapes: geoBoundaries MLT ADM1 (public domain), the 68 local councils dissolved into the 6 regions by the councils' regions in "Local councils of Malta". **geoBoundaries swaps the names of Xgħajra (Malta) and Xagħra (Gozo)**: corrected. The councils' own coast kept (Natural Earth's outline is too coarse here).
- Population: the National Statistics Office, **the 2021 census**, by council (the same table), summed by region; they add up to 519,562, the census total (the Eastern and Southern sums match the regions' own cited figures). Areas: the councils' areas, summed.
- **No games 5 and 6** (the regions have no flags on Commons).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Malta's three: prehistoric temple or fortress (Ġgantija, Ħaġar Qim, Għar Dalam, Valletta's bastions); bay, lagoon or cliff (the Blue Lagoon, Dingli); Knights' or wartime heritage (the 1565 siege, the George Cross). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py mt` (config, parts and facts in
`tools/mt_facts.py`; data in `data/mt-states.json`, `data/mt-parts.json`, `data/mt-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps mt`: 6 parts, 6 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, Comino's oval, Port, Eastern and Western taps, tap accuracy 100% whole map, 98.3% at ×2.5 (one sample on the Western–Southern border), 100% zoomed in (detail level: yes).
