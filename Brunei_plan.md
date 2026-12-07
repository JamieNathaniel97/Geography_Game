# Brunei – Plan

The brief for Brunei's country map in Gaia Quest ([jobs/overnight_v29.md](jobs/overnight_v29.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **4 districts**; **Temburong** is an exclave (drawn). Malay names; Malay in **Jawi** (Arabic script) on the cards (its letters added to the Arabic subset). `unit`: **"Districts"**.

## Wiring

`COUNTRY_MAPS.BRN`; projection: transverse Mercator on 114.7°E; listed in Asia.

## Data

- Shapes: Natural Earth's 4 (public domain; geoBoundaries' BRN ADM1 agrees).
- Population: the Department of Economic Planning and Statistics, **the 2021 census** (via citypopulation.de); they add up to 440,715, the census total. Areas: measured from the shapes.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Brunei's three: mosque or palace (Omar Ali Saifuddien, Istana Nurul Iman); rainforest (Ulu Temburong, Tasek Merimbun); oil or water village (Seria, Kampong Ayer). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py bn` (config, parts and facts in
`tools/bn_facts.py`; data in `data/bn-states.json`, `data/bn-parts.json`, `data/bn-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps bn`: 4 parts, 4 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, Temburong, Brunei-Muara and Belait taps, Tutong's Jawi name in the font and readable in light and dark, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
