# Kiribati – Plan

The brief for Kiribati's country map in Gaia Quest ([jobs/overnight_v33.md](jobs/overnight_v33.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **3 island groups** (the Gilberts with Banaba, the Phoenix Islands, the Line Islands), each with ovals, on one map across 4,000 km. English names with the Gilbertese. `unit`: **"Island groups"**.
- **Across the 180th meridian**: the map runs from 169°E to about 203°E, centred on 186°E (174°W); taps work on both sides (the date-line fix made for Fiji).

## Wiring

`COUNTRY_MAPS.KIR`; projection: transverse Mercator on 186°E (174°W); listed in Oceania.

## Data

- Shapes: geoBoundaries KIR ADM1 (from OpenStreetMap: ODbL, credited), joined across 180° by tools/ki_groups.py; Banaba and another islet filed with the Phoenix group there are moved to the Gilberts, as the census counts them. **geoBoundaries draws only Kanton of the Phoenix group and only the northern Line Islands**; the uninhabited others aren't drawn (the ovals cover the groups' areas).
- Population: the National Statistics Office, **the 2020 census** by island (via citypopulation.de), summed by group; they add up to 119,438, the census total. Areas: the same source.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and atoll, lagoon or reef (Kiritimati, the Phoenix Islands Protected Area); war, nuclear or ancient history (Tarawa 1943, the Kiritimati tests, Nikumaroro); island life or the threat from the sea. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py ki` (config, parts and facts in
`tools/ki_facts.py`; data in `data/ki-states.json`, `data/ki-parts.json`, `data/ki-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps ki`: 3 parts, 3 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, taps on both sides of 180° (Tarawa, Banaba, the Phoenix oval, Kiritimati, Tabuaeran), tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
