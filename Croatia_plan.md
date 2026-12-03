# Croatia – Plan

The brief for Croatia's country map in Gaia Quest ([jobs/overnight_v9.md](jobs/overnight_v9.md)), in the pattern of the other country plans.
Written 2026-12-02 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- 20 counties (županije) and the City of Zagreb: 21 parts. Names in English and Croatian (Splitsko-dalmatinska), with and without accents. `unit`: **"Counties"**.
- No circles or island ovals needed: Zagreb City (641 km²) and every island county tap correctly at every zoom (100%). The Bay of Piran shows as the disputes layer's dotted ring.

## Wiring

`COUNTRY_MAPS.HRV` (Europe); projection: transverse Mercator on 16.5°E (as HTRS96/TM, the national grid). Croatia's curve fits a tall phone screen, Slavonia's east end running off the right edge at first, as Hungary's and Slovakia's do.

## Data

- Shapes: Natural Earth's 21 (current). Natural Earth files Požega-Slavonia as a second 'Brodsko-Posavska' (HR-12): the builder's `NE_FIX` can now pick a code per row, and the northern row is Požega-Slavonia (checked: it holds Požega, the other holds Slavonski Brod). The coast and islands from the high-resolution shoreline.
- Population: Croatian Bureau of Statistics, 1 January 2025, via Eurostat (NUTS 3; tools/downloads/hr/eurostat/); they add up to the national total, 3,874,350.
- **Games 5 and 6: the county coats of arms and the City of Zagreb's (21).**

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Croatia's three: historic region; island or beach; Roman or Venetian heritage. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-02 with the shared builder: `python tools/build_country.py hr` (config, parts and facts in
`tools/hr_facts.py`; data in `data/hr-states.json`, `data/hr-parts.json`, `data/hr-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps hr`: 21 parts, 21 opening their card, names accepted for another part: none, capitals without a dot: none, 21 coats of arms, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
