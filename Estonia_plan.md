# Estonia – Plan

The brief for Estonia's country map in Gaia Quest ([jobs/overnight_v5.md](jobs/overnight_v5.md)), in the pattern of the
other country plans. Written 2026-11-29 from the decisions of 2026-11-27. **No open questions** (the judgement calls made
while building are marked as such).

## What's on the map

- **15 counties** (*maakonnad*), shown as "Harju County" and so on ("Harju", "Harjumaa" and "Harju maakond" also count;
  letters without their accents too). `unit`: **"Counties"**. No ovals or insets needed.

## Wiring

`COUNTRY_MAPS.EST` (Europe); projection: Lambert conformal conic, standard parallels 58°N and 59.33°N, centred on 24°E
(as the Estonian grid, L-EST97).

## Data

- Shapes: Natural Earth admin-1 (15, current). Natural Earth has the county codes from before the 2022 change (EE-44
  Ida-Viru...): `NE_FIX` gives the current ISO codes, which the flags and the census use.
- Population: Statistics Estonia, 1 January 2026 (table RV0240, its open API; judgement call: the newest figures, a year
  newer than Wikidata's); the counties add up to the national total, 1,360,745.
- Areas: the counties' Wikipedia infoboxes (from Statistics Estonia).
- **Games 5 and 6: flags** (all 15 counties have official flags).

## Learning card

Name, kind, capital, population, area and rank, and the flag. **More facts (approved 2026-11-27):** the 17 shared ones
(local name; demonym; dialect; dish; drink; festival; football club; river; highest point; natural wonder; historic
region; landmark; UNESCO; famous person; known for; company; largest city if not the capital) and Estonia's three:
**islands or manor**, **song festival tradition**, **tech or e-government link**. Facts not found are left out (the
demonyms, for example: Estonian has no settled English ones for the counties).

## Layers and timeline

None for now.

## Build

Built 2026-11-29 with the shared builder: `python tools/build_country.py ee` (config, parts and facts in
`tools/ee_facts.py`; data in `data/ee-states.json`, `data/ee-parts.json`, `data/ee-detail/`). App: one row in `NEW_MAPS`
(js/app.js), projection style `estonia` (js/mapview.js), the stats tab, the offline cache list. Tests: the `maps` suite
(`python tests/run.py --maps ee`): 15 parts, every one opening its card, no name accepted for another part, every capital
with a dot, 15 flags, tap accuracy 100% whole map, zoomed ×2.5 and zoomed in (with the detail level).
