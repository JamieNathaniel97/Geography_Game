# Cambodia – Plan

The brief for Cambodia's country map in Gaia Quest ([jobs/overnight_v18.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 24 provinces and Phnom Penh: 25 parts (Tbong Khmum since 2013). Names in English and the UNGEGN romanisations; Khmer script on the cards (a new font subset, fonts/gq-khmer.woff), not in the name games. `unit`: **"Provinces"**.
- The Preah Vihear temple's border area: a line on its card (the ICJ ruled for Cambodia, 1962 and 2013). Phnom Penh needed no circle.

## Wiring

`COUNTRY_MAPS.KHM`; projection: transverse Mercator on 105°E; listed in Asia.

## Data

- Shapes: geoBoundaries KHM ADM1 (OpenStreetMap-derived, ODbL, credited on the map), the only source with Tbong Khmum; fitted to Natural Earth's outline (`FILL_A3`).
- Population and areas: the National Institute of Statistics, the Inter-censal Population Survey 2024; they add up to 17,280,543. **Judgement call:** newer than the 2019 census, whose Wikidata figures repeat Kampong Cham's for Kampong Chhnang.
- **No games 5 and 6** (the provinces have no flags).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Cambodia's three: temple (Angkor and the rest); river or lake (the Mekong, the Tonlé Sap); Khmer Empire or modern history site. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py kh` (config, parts and facts in
`tools/kh_facts.py`; data in `data/kh-states.json`, `data/kh-parts.json`, `data/kh-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps kh`: 25 parts, 25 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); Siem Reap's card shows its Khmer name with the font.
