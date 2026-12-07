# Qatar – Plan

The brief for Qatar's country map in Gaia Quest ([jobs/overnight_v29.md](jobs/overnight_v29.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **8 municipalities** (Al-Shahaniya since 2014). Names in English with the other spellings; Arabic on the cards. `unit`: **"Municipalities"**.
- Al Daayen's seat isn't in the sources: it sits out the capitals games.

## Wiring

`COUNTRY_MAPS.QAT`; projection: transverse Mercator on 51.2°E; listed in Asia.

## Data

- Shapes: geoBoundaries QAT ADM1 (CC BY, credited), the 8; fitted to Natural Earth's outline (Natural Earth has 7, before Al-Shahaniya).
- Population: the Planning and Statistics Authority, **the 2020 census** (via citypopulation.de); they add up to 2,846,118, the census total. Areas: measured from the shapes.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Qatar's three: landmark or museum (the Museum of Islamic Art, the National Museum, Al Zubarah); desert, inland sea or coast (Khor Al Adaid); gas, pearling or the 2022 World Cup's stadiums. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py qa` (config, parts and facts in
`tools/qa_facts.py`; data in `data/qa-states.json`, `data/qa-parts.json`, `data/qa-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps qa`: 8 parts, 8 opening their card, names accepted for another part: none, 0 flags, Doha, Al Shamal and Al-Shahaniya taps, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
