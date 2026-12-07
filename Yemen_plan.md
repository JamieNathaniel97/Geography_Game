# Yemen – Plan

The brief for Yemen's country map in Gaia Quest ([jobs/overnight_v26.md](jobs/overnight_v26.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **22 governorates**, Sanaa city (Amanat al-Asimah) and Socotra among them. Names in English with the other spellings; Arabic on the cards. `unit`: **"Governorates"**.
- **Socotra in an inset** (moved into the Gulf of Aden, same scale, framed); **a circle for Sanaa city**.
- Sanaa city and Sanaa governorate share a seat: one question in the capitals games.
- The civil war since 2014: a plain line on Sanaa city's card, no areas of control drawn.

## Wiring

`COUNTRY_MAPS.YEM`; projection: transverse Mercator on 47.5°E; listed in Asia.

## Data

- Shapes: geoBoundaries YEM ADM1 (from OpenStreetMap: ODbL, credited), the 22; fitted to Natural Earth's outline.
- Population: the Central Statistical Organisation's **projections for 2025**, by district, summed by governorate (the Population Taskforce: CSO, UNFPA, IOM and OCHA, on HDX, CC BY; downloaded to tools/downloads/ye/pop/); they add up to 34,052,616. **No census since 2004**; the projections leave out the war's displacement. (Not used: the list article's "2013" table, which doesn't match the CSO's own figures; citypopulation has no governorate projections.) Areas: measured from the shapes.
- Lahij's seat: Al Hawtah (the town of Lahij).
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Yemen's three: old city or architecture (Sanaa, Shibam, Zabid, Marib); island, mountain or wadi (Socotra, Jabal An-Nabi Shu'ayb, Wadi Hadhramaut); coffee (Mocha), honey or qat. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py ye` (config, parts and facts in
`tools/ye_facts.py`; data in `data/ye-states.json`, `data/ye-parts.json`, `data/ye-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps ye`: 22 parts, 22 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, Socotra's inset, Sanaa city's circle, Sanaa governorate and Aden taps, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
