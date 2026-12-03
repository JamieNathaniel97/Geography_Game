# Ghana – Plan

The brief for Ghana's country map in Gaia Quest ([jobs/overnight_v12.md](jobs/overnight_v12.md)), in the pattern of the other country plans.
Written 2026-12-02 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- 16 regions (since the 2018 referendum split 4 of the old 10): 16 parts. Bono and Bono East, Northern and North East, Upper East and Upper West, Western and Western North never count for each other. `unit`: **"Regions"**.

## Wiring

`COUNTRY_MAPS.GHA` (Africa); projection: transverse Mercator on 1°W (as the Ghana National Grid). A map credit line for geoBoundaries' districts (USAID, Ghana Statistical Service, CC BY 4.0).

## Data

- Shapes: geoBoundaries GHA ADM2's 260 districts (2019, CC BY 4.0) dissolved into the 16 regions, as the batch file asked (its ADM1 is CC BY-SA). Each district's region was looked up from its inside point on the ADM1 file (used only for the lookup, not drawn); the counts per region match the official ones (Ashanti 43 ... Ahafo 6). Natural Earth has the old 10.
- Population: the 2021 census (Ghana Statistical Service, from 'Regions of Ghana', whose Greater Accra figure is corrected from 5,445,692 to the census's 5,455,692); they add up to 30,832,019.
- **No games 5 and 6** (5 of 16 regional flags on Commons, some for the old regions).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Ghana's three: main ethnic group; traditional kingdom; cocoa or gold. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-02 with the shared builder: `python tools/build_country.py gh` (config, parts and facts in
`tools/gh_facts.py`; data in `data/gh-states.json`, `data/gh-parts.json`, `data/gh-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps gh`: 16 parts, 16 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
