# Palestine – Plan

The brief for Palestine's country map in Gaia Quest ([jobs/overnight_v26.md](jobs/overnight_v26.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **16 governorates**: the West Bank's 11 (Jerusalem governorate, with East Jerusalem, as Palestine defines it) and the Gaza Strip's 5. Names in English with the other spellings; **Arabic and Hebrew** on the cards. `unit`: **"Governorates"**.
- **Region filters:** the West Bank (11) and the Gaza Strip (5).
- A line on the West Bank cards about Areas A, B and C and the settlements; on Gaza's about the war since October 2023: facts only.
- East Jerusalem keeps its own dispute card from the disputes layer in Learning mode (a tap inside it opens that card).

## Wiring

`COUNTRY_MAPS.PSE`; projection: transverse Mercator on 35°E; listed in Asia.

## Data

- Shapes: geoBoundaries PSE ADM2 (Open Data Watch, CC BY 4.0, credited), the 16; fitted to Natural Earth's outline (Natural Earth's code is PSX; the app's row is PSE).
- Population: the PCBS's **projections for mid-2023**, from the 2017 census (via citypopulation.de; the latest by governorate). They count East Jerusalem's Arabs, not the Israeli settlers, and **were made before the war: Gaza's figures since October 2023 are uncertain**. They add up to 5,483,450. Areas: measured from the shapes.
- Jerusalem governorate's seat: Jerusalem, with a note that its offices are at al-Ram.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Palestine's three: holy or historic site (Bethlehem, Hebron, Jericho, Al-Aqsa); olive, craft or food (Nabulsi soap and knafeh, Hebron glass, olive-wood); refugee camp or modern history (facts only). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py ps` (config, parts and facts in
`tools/ps_facts.py`; data in `data/ps-states.json`, `data/ps-parts.json`, `data/ps-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps ps`: 16 parts, 16 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, Gaza, Khan Yunis, Jerusalem and Hebron taps, the region filters (11 and 5), Nablus's Arabic and Hebrew names in the font and readable in light and dark, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
