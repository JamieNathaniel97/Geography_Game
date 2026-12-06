# Côte d'Ivoire – Plan

The brief for Côte d'Ivoire's country map in Gaia Quest ([jobs/overnight_v16.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 14 districts (the top level since 2011: 12, and the autonomous districts of Abidjan and Yamoussoukro): 14 parts (the default decided 2026-12-02). Names in French and English, with and without accents. `unit`: **"Districts"**.
- Yamoussoukro is the capital and Abidjan the largest city: both cards say so.

## Wiring

`COUNTRY_MAPS.CIV`; projection: transverse Mercator on 5.5°W; listed in Africa.

## Data

- Shapes: geoBoundaries CIV ADM1 (CC BY 4.0, World Bank/OCHA, credited on the map), fitted to Natural Earth's outline (`FILL_A3`: the two sources' borders differ). The 31 regions are downloaded for a second set later.
- Population and areas: INS, the 2014 census (the districts' table); they add up to the national total, 22,671,331. **Judgement call:** the 2021 census was downloaded for only a few regions, so the 2014 one keeps the districts comparable.
- **No games 5 and 6** (the districts have no symbols).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Côte d'Ivoire's three: cocoa or coffee; main ethnic group; music or mask tradition. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py ci` (config, parts and facts in
`tools/ci_facts.py`; data in `data/ci-states.json`, `data/ci-parts.json`, `data/ci-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps ci`: 14 parts, 14 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
