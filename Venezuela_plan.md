# Venezuela – Plan

The brief for Venezuela's country map in Gaia Quest ([jobs/overnight_v10.md](jobs/overnight_v10.md)), in the pattern of the other country plans.
Written 2026-12-02 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- 23 states and the Capital District: 24 parts. Names with and without 'State' / 'Estado' and accents; La Guaira also as Vargas, its name until 2019. `unit`: **"States"**.
- **Guayana Esequiba** is a dotted dispute only, not a part: it's the disputes layer's (governed by Guyana, claimed by Venezuela since the 1899 award, the 2023 referendum, the ICJ case), and a tap on it opens its dispute card. Natural Earth doesn't list it as a Venezuelan state.
- **The Federal Dependencies are left off** (judgement call): some 300 islands spread over 800 km of the Caribbean, too scattered for one tappable oval, with 2,155 people. Natural Earth's unnamed 26th row (a sliver) is left off too.
- The Capital District and Nueva Esparta tap correctly at every zoom: no circle or oval needed.

## Wiring

`COUNTRY_MAPS.VEN` (South America); projection: transverse Mercator on 66°W.

## Data

- Shapes: Natural Earth's 23 states and the Capital District; the coast and islands from the high-resolution shoreline.
- Population: the 2011 census (INE), the last count by state (Wikipedia's state table, with Barinas corrected from 916,264 to INE's 816,264 so the states add up to the census); they add up to the census total less the Federal Dependencies, 27,225,775.
- **Games 5 and 6: the state flags (all 24).** The Capital District's is Caracas's 2022 flag (from Commons, public domain), the flag its article shows.

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Venezuela's three: region; oil or mining; waterfall, tepui or lake. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-02 with the shared builder: `python tools/build_country.py ve` (config, parts and facts in
`tools/ve_facts.py`; data in `data/ve-states.json`, `data/ve-parts.json`, `data/ve-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps ve`: 24 parts, 24 opening their card, names accepted for another part: none, capitals without a dot: none, 24 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); a tap on Guayana Esequiba opens its dispute card (new check).
