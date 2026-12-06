# Mauritius – Plan

The brief for Mauritius' country map in Gaia Quest ([jobs/overnight_v25.md](jobs/overnight_v25.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **12 parts:** the 9 districts of the main island, Rodrigues (autonomous), Agaléga and Cargados Carajos (St Brandon), the three outer islands in framed insets beside the main island. Cargados Carajos (no permanent population) sits out the capitals games. Names in English and French. `unit`: **"Districts and islands"**.
- **The Chagos Archipelago (checked 2026-12-06): the 2025 handover treaty was signed but isn't in force** (the UK's implementing bill fell; ratification pending, with a December 2026 deadline), so it isn't drawn as part of Mauritius. **Judgement call:** the plan said to draw it, and Tromelin (French, claimed by Mauritius), grey with their cards; their shapes are 550 to 2,000 km away, beyond what the builder's insets do for grey areas, so both claims are a line on Port Louis's card (the world map's disputes layer has both).

## Wiring

`COUNTRY_MAPS.MUS`; projection: transverse Mercator on 57.6°E; listed in Africa.

## Data

- Shapes: geoBoundaries MUS ADM1 (from OpenStreetMap: ODbL, credited on the map), the 12; not fitted to Natural Earth's outline (no land neighbours; the fitting lost the two smallest outer islands).
- Population: Statistics Mauritius, **the 2022 census** (via citypopulation.de; St Brandon has only a transient population: 0); they add up to 1,233,427. Areas: the same source.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Mauritius's three: mountain, lagoon or reef (Le Morne, Black River Gorges, the lagoons); heritage of the people (the Aapravasi Ghat, Chinatown, Grand Bassin...); sugar, tourism or the dodo. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py mu` (config, parts and facts in
`tools/mu_facts.py`; data in `data/mu-states.json`, `data/mu-parts.json`, `data/mu-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps mu`: 12 parts, 12 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); taps on Port Louis and on the Rodrigues, Agaléga and Cargados Carajos insets open their cards.
