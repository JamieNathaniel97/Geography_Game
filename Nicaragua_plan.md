# Nicaragua – Plan

The brief for Nicaragua's country map in Gaia Quest ([jobs/overnight_v19.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 15 departments and the North and South Caribbean Coast Autonomous Regions: 17 parts (Zelaya Central, a proposed department, isn't in force). Names in Spanish with and without accents; the regions' Spanish names and initials (RACCN, RACCS). `unit`: **"Departments"**.
- The Corn Islands (South Caribbean Coast) have an island oval (a tap test). The San Andrés dispute with Colombia: a line on the South Caribbean card, not drawn.

## Wiring

`COUNTRY_MAPS.NIC`; projection: transverse Mercator on 85°W; listed in North America (Central America).

## Data

- Shapes: Natural Earth's 17 (current), cut to the high-resolution land (`FIT_LIGHT`: its departments cover Lakes Nicaragua and Managua, which made a tenth of the mid-zoom test taps land on water). The high-resolution coasts.
- Population and areas: INIDE's estimates for 2023 (Wikidata has the 2005 census); they add up to 6,803,888.
- **No games 5 and 6** (15 of 17 flags; shown on the cards).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Nicaragua's three: volcano or lake; colonial city (Granada, León...); people of the Caribbean coast (Miskito, Creole, Garifuna...). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py ni` (config, parts and facts in
`tools/ni_facts.py`; data in `data/ni-states.json`, `data/ni-parts.json`, `data/ni-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps ni`: 17 parts, 17 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags in the games, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); a tap in the Corn Islands' oval opens the South Caribbean Coast.
