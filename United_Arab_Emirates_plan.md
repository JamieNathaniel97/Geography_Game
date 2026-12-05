# United Arab Emirates – Plan

The brief for the United Arab Emirates' country map in Gaia Quest ([jobs/overnight_v14.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 7 emirates, with their exclaves (Dubai's Hatta, Sharjah's east-coast towns, Ajman's Masfout and Manama...): 7 parts. Names in English with the other transliterations (Dubay, Ras al-Khaimah, Umm al-Qaiwain), with and without 'Emirate of'; Arabic on the cards. `unit`: **"Emirates"**.
- Abu Musa and the Tunbs (held by Iran, claimed by the UAE) are on the disputes layer, dotted.

## Wiring

`COUNTRY_MAPS.ARE` (Asia); projection: transverse Mercator on 54.5°E.

## Data

- Shapes: Natural Earth's 7 emirates, and its two "Neutral Zone" pieces folded in (`MERGE`): the larger is Ajman's Masfout (OpenStreetMap's outline has it there); **judgement call:** the smaller, a former Sharjah–Fujairah shared area, goes to Fujairah. The high-resolution coast.
- Population: **judgement call:** the UAE has no recent census by emirate, so each emirate's latest official figure (Abu Dhabi 2024, Dubai 2025, Sharjah 2022, Fujairah 2019, Ajman 2017, Ras Al Khaimah and Umm Al Quwain 2015), each with its year on the card; the total here is their sum, 10,948,087.
- **Games 5 and 6: the emirates' flags (7).**

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and United Arab Emirates' three: landmark tower or island; pearling or oil history; date of joining the federation. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py ae` (config, parts and facts in
`tools/ae_facts.py`; data in `data/ae-states.json`, `data/ae-parts.json`, `data/ae-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps ae`: 7 parts, 7 opening their card, names accepted for another part: none, capitals without a dot: none, 7 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
