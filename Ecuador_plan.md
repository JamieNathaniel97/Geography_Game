# Ecuador – Plan

The brief for Ecuador's country map in Gaia Quest ([jobs/overnight_v10.md](jobs/overnight_v10.md)), in the pattern of the other country plans.
Written 2026-12-02 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- 24 provinces: 24 parts. Names with and without 'Province' and accents. `unit`: **"Provinces"**.
- **The Galápagos** are a framed inset at three-quarter size, west of the mainland, with a square tap area and their own scale bar (100 km / 50 mi), as Portugal's Azores.

## Wiring

`COUNTRY_MAPS.ECU` (South America); projection: transverse Mercator on 80°W. The mainland and the inset fit a tall phone screen together.

## Data

- Shapes: Natural Earth's 24 provinces (current); the mainland coast and the Galápagos from the high-resolution shoreline (two windows).
- Population: the 2022 census (INEC, via Wikidata); they add up to the national total, 16,938,986.
- **Games 5 and 6: the provincial flags (all 24).** Pichincha's wasn't in the downloads: fetched from Commons ('Bandera Provincia Pichincha.svg', public domain).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Ecuador's three: region (Coast, Sierra, Amazon, Galápagos); volcano; Indigenous people. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-02 with the shared builder: `python tools/build_country.py ec` (config, parts and facts in
`tools/ec_facts.py`; data in `data/ec-states.json`, `data/ec-parts.json`, `data/ec-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps ec`: 24 parts, 24 opening their card (the Galápagos from its inset), names accepted for another part: none, capitals without a dot: none, 24 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); the inset's scale bar is in the map file.
