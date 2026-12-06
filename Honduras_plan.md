# Honduras – Plan

The brief for Honduras' country map in Gaia Quest ([jobs/overnight_v15.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 18 departments: 18 parts. Names in Spanish, with and without accents and 'Departamento de'. `unit`: **"Departments"**.
- The Bay Islands (Roatán, Utila, Guanaja) have one tappable oval; the far Swan Islands are left in with no oval.

## Wiring

`COUNTRY_MAPS.HND`; projection: transverse Mercator on 86.5°W; listed in North America (Central America).

## Data

- Shapes: Natural Earth's 18 (current). The high-resolution coast.
- Population: INE, the 2013 census, the last; the departments add up to 8,303,340, 431 short of the published 8,303,771 (the sources' own gap, in El Paraíso: allowed with `TOTAL_TOL`). INE's later projections weren't in the downloads.
- **No games 5 and 6** (7 flags and 4 coats of arms of 18; the flags show on their cards).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Honduras' three: Maya site or Garifuna heritage; reef, island or beach; coffee or banana history. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py hn` (config, parts and facts in
`tools/hn_facts.py`; data in `data/hn-states.json`, `data/hn-parts.json`, `data/hn-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps hn`: 18 parts, 18 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags in the games, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); a tap in the Bay Islands' oval opens the Bay Islands.
