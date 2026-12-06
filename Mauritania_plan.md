# Mauritania – Plan

The brief for Mauritania's country map in Gaia Quest ([jobs/overnight_v21.md](jobs/overnight_v21.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **15 regions** (wilayas): the 12 old regions and Nouakchott's three (Nouakchott-Ouest, -Nord and -Sud, split in 2014). Names in English and French spellings; Arabic on the cards. `unit`: **"Regions"**.
- Nouakchott's three regions needed no circle or magnifier (tap tests at each pass at every zoom). Western Sahara is outside the country (on the disputes layer, grey on Morocco's map).

## Wiring

`COUNTRY_MAPS.MRT`; projection: transverse Mercator on 10.5°W; listed in Africa.

## Data

- Shapes: OpenStreetMap's 15 (ODbL, credited on the map), fitted to Natural Earth's outline (`FILL_A3`). geoBoundaries' regions are CC BY-SA: not used.
- Population and areas: ANSADE, the 2023 census, by region (the table in "Regions of Mauritania"; Tagant's figure, 114,760, from it: Wikidata lacks it); they add up to the national total, 4,927,532.
- **No games 5 and 6** (the regions have no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and
Mauritania's three: desert town or caravan heritage (Chinguetti, Ouadane, Tichitt, Oualata); main group (Moors,
Haalpulaar, Soninke, Wolof); fishing, iron ore or the coast. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py mr` (config, parts and facts in
`tools/mr_facts.py`; data in `data/mr-states.json`, `data/mr-parts.json`, `data/mr-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps mr`: 15 parts, 15 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); taps on Nouakchott-Ouest, -Nord and -Sud open their cards.
