# Libya – Plan

The brief for Libya's country map in Gaia Quest ([jobs/overnight_v21.md](jobs/overnight_v21.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **22 districts** (shabiyat, 2007), the top level in use. The 3 historical regions (Tripolitania, Cyrenaica, Fezzan) as a **region filter**, from each card's "Historic region" (as the official districts table groups them). Names: English transliterations with the other spellings; Arabic on the cards, and Tamazight (Tifinagh) for the Amazigh districts of the west (Jabal al Gharbi, Nalut, Nuqat al Khams). `unit`: **"Districts"**.
- Two rival governments since 2014: the country card's government line ("Provisional government (country divided)"), nothing drawn.

## Wiring

`COUNTRY_MAPS.LBY`; projection: transverse Mercator on 17.5°E; listed in Africa.

## Data

- Shapes: **Natural Earth's 22** (public domain; geoBoundaries' Libya file is the same data), five filed under their 2001 codes and names (Ghadamis, Ajdabiya, Tajura', Al Qubbah, Mizdah) renamed to the 2007 districts (`NE_FIX`). **Judgement call:** the 2007 boundaries are poorly documented: Natural Earth's and OpenStreetMap's disagree with each other and with the official areas (Al Wahat about 200,000 km² in both against 103,143 in the table); OpenStreetMap's set (fetched to compare) is a muddle of 23 with a municipality among them, so Natural Earth's is used. Areas on the cards: the official table's.
- Population: the Bureau of Statistics and Census's 2020 figures by district (the table in "Districts of Libya"; the last census is 2006); they add up to 6,931,061.
- **No games 5 and 6** (the districts have no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Libya's
three: ancient site (Greek, Roman, Garamantian); desert or oasis (Ghadames, the Ubari lakes, Kufra); oil field or port.
Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py ly` (config, parts and facts in
`tools/ly_facts.py`; data in `data/ly-states.json`, `data/ly-parts.json`, `data/ly-detail/`). App: one row in `NEW_MAPS`
(js/app.js, with `groupField: "historic"` and the three groups), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps ly`: 22 parts, 22 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); taps on Tripoli, Jafara and Zawiya open their cards; the region filters show 9 (Tripolitania), 7 (Cyrenaica) and 6 (Fezzan) districts.
