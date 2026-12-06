# Guatemala – Plan

The brief for Guatemala's country map in Gaia Quest ([jobs/overnight_v15.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 22 departments: 22 parts. Names in Spanish, with and without accents and 'Departamento de'. `unit`: **"Departments"**.
- Belize: Guatemala's claim is a whole-country dispute on the disputes layer, on the country card; nothing drawn here.

## Wiring

`COUNTRY_MAPS.GTM`; projection: transverse Mercator on 90.3°W; listed in North America (Central America).

## Data

- Shapes: Natural Earth's 22 (current; keyed by its letter codes, the flags by the numeric ISO codes). The high-resolution coast and lakes.
- Population and areas: INE, the 2018 census; they add up to the national total, 14,901,286.
- **No games 5 and 6** (17 flags and 20 coats of arms of 22; the flags show on their cards; the plan's judgement call: incomplete, so off).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Guatemala's three: Maya site; volcano or lake; Indigenous language spoken there. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py gt` (config, parts and facts in
`tools/gt_facts.py`; data in `data/gt-states.json`, `data/gt-parts.json`, `data/gt-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps gt`: 22 parts, 22 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags in the games, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
