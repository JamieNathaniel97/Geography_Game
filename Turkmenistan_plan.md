# Turkmenistan – Plan

The brief for Turkmenistan's country map in Gaia Quest ([jobs/overnight_v27.md](jobs/overnight_v27.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **5 regions and Ashgabat** (a circle). Names in English with the Turkmen (Latin) spellings, with and without ä ç ň ö ş ü ý ž; Turkmen on the cards. `unit`: **"Regions"**.
- **Arkadag isn't drawn** (a city with regional status since 2023, Ahal's seat): OpenStreetMap has no outline for it yet and the 2022 census counts it inside Ahal (567 people); it's Ahal's capital and a line on its card. (The batch file allowed building 6 and recording it.)

## Wiring

`COUNTRY_MAPS.TKM`; projection: transverse Mercator on 59.4°E; listed in Asia.

## Data

- Shapes: OpenStreetMap's admin level 4 (ODbL, credited), the 6; fitted to Natural Earth's outline, Ashgabat carved out of Ahal.
- Population: the State Committee for Statistics, **the 2022 census** (via citypopulation.de; **its figures are doubted** by outside observers: said on the card source line); they add up to 7,057,841. Areas: measured from the shapes.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Turkmenistan's three: desert or crater (the Karakum, Darvaza); ancient Silk Road city (Merv, Nisa, Kunya-Urgench); horse, carpet or gas (the Akhal-Teke, Galkynysh). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py tm` (config, parts and facts in
`tools/tm_facts.py`; data in `data/tm-states.json`, `data/tm-parts.json`, `data/tm-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps tm`: 6 parts, 6 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, Ashgabat's circle, Ahal, Balkan and Daşoguz taps, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
