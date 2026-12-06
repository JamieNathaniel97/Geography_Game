# North Macedonia – Plan

The brief for North Macedonia's country map in Gaia Quest ([jobs/overnight_v13.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 8 statistical regions: 8 parts (there's no level above the 80 municipalities and the City of Skopje). Names in English, Macedonian (Скопски регион) and Albanian (Rajoni i Shkupit), with and without 'Statistical Region'. `unit`: **"Regions"**.
- The regions have no capitals: the capitals games use each region's main town (Skopje, Tetovo, Kumanovo, Ohrid, Bitola, Strumica, Štip, Veles), as Slovenia's.

## Wiring

`COUNTRY_MAPS.MKD` (Europe); projection: transverse Mercator on 21.7°E.

## Data

- Shapes: Natural Earth's 84 municipalities (before Kičevo absorbed four in 2013), merged into the 8 regions (`MERGE`) by the municipalities' ISO codes of 2020, whose first digit is the region. **Judgement call:** geoBoundaries' MKD ADM1 was the planned source, but it has only 2 of the 8 regions (East and Northeast), so it isn't used. Landlocked: Lakes Ohrid, Prespa and Dojran from the high-resolution shoreline.
- Population and areas: the 2021 census (State Statistical Office), the regions' table; they add up to the national total, 1,836,713.
- **No games 5 and 6** (the regions have no symbols).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and North Macedonia's three: lake or mountain; Ottoman or Byzantine heritage; main ethnic groups. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py mk` (config, parts and facts in
`tools/mk_facts.py`; data in `data/mk-states.json`, `data/mk-parts.json`, `data/mk-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps mk`: 8 parts, 8 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
