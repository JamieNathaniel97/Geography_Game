# Zimbabwe – Plan

The brief for Zimbabwe's country map in Gaia Quest ([jobs/overnight_v20.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 8 provinces and the cities of Harare and Bulawayo (provincial status): 10 parts. English names, with Shona and Ndebele on the cards. `unit`: **"Provinces"**.
- Harare and Bulawayo needed no circles (tap tests). Victoria Falls and Lake Kariba are shared with Zambia.

## Wiring

`COUNTRY_MAPS.ZWE`; projection: transverse Mercator on 29.8°E; listed in Africa.

## Data

- Shapes: geoBoundaries ZWE ADM1 (CC BY 3.0 IGO, ZimStat, credited on the map), the 10; fitted to Natural Earth's outline (`FILL_A3`). Landlocked: Lake Kariba from the high-resolution shoreline.
- Population and areas: ZimStat, the 2022 census; they add up to 15,178,957, 22 short of the national total (allowed with `TOTAL_TOL`).
- **No games 5 and 6** (the provinces have no flags).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Zimbabwe's three: ancient site (Great Zimbabwe, Khami...); main language (Shona, Ndebele...); mining or farming (gold, platinum, tobacco...). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py zw` (config, parts and facts in
`tools/zw_facts.py`; data in `data/zw-states.json`, `data/zw-parts.json`, `data/zw-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps zw`: 10 parts, 10 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); taps on Harare and Bulawayo open their cards.
