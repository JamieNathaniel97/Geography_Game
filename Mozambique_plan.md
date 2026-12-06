# Mozambique – Plan

The brief for Mozambique's country map in Gaia Quest ([jobs/overnight_v16.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 10 provinces and Maputo City: 11 parts. Names in Portuguese and English. `unit`: **"Provinces"**.
- Maputo City and Maputo Province are told apart (the city's capital is Maputo, the province's Matola); a tap test on each. No circle was needed.
- The insurgency in Cabo Delgado: a plain line on its card.

## Wiring

`COUNTRY_MAPS.MOZ`; projection: transverse Mercator on 35°E; listed in Africa.

## Data

- Shapes: Natural Earth's 11 (current); it gives Maputo City and Maputo Province the same code, so the small one is the city (`NE_FIX`). The high-resolution coast.
- Population and areas: INE, the 2017 census (the provinces' table); they add up to 28,861,863. **Judgement call:** Wikidata's Tete figure differs from the census table, so the table is used for all.
- **No games 5 and 6** (4 flags of 11).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Mozambique's three: beach, island or coral reef; Portuguese heritage; main language besides Portuguese. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py mz` (config, parts and facts in
`tools/mz_facts.py`; data in `data/mz-states.json`, `data/mz-parts.json`, `data/mz-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps mz`: 11 parts, 11 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags in the games, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); taps on Maputo City and Maputo Province open their own cards.
