# Jordan – Plan

The brief for Jordan's country map in Gaia Quest ([jobs/overnight_v14.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 12 governorates (muhafazat): 12 parts. Names in English with the other transliterations (Ajlun, Jarash, Kerak, Tafila); Arabic on the cards. `unit`: **"Governorates"**.
- The West Bank isn't part of Jordan's map (Palestine is grey; the disputes layer has it).

## Wiring

`COUNTRY_MAPS.JOR` (Asia); projection: transverse Mercator on 36.5°E.

## Data

- Shapes: Natural Earth's 12 (current). The high-resolution coast for the Gulf of Aqaba; the Dead Sea from the shoreline.
- Population and areas: Department of Statistics, end-2022 estimates; they add up to the national total, 11,057,000.
- **No games 5 and 6** (the governorates have no flags).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Jordan's three: ancient site (Petra, Jerash...); desert or the Dead Sea; Bedouin heritage. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py jo` (config, parts and facts in
`tools/jo_facts.py`; data in `data/jo-states.json`, `data/jo-parts.json`, `data/jo-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps jo`: 12 parts, 12 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 99% at ×2.5 (a tap on the Dead Sea finds no part), 100% zoomed in (detail level: yes).
