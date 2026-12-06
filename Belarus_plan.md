# Belarus – Plan

The brief for Belarus' country map in Gaia Quest ([jobs/overnight_v13.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 6 regions (voblasts) and Minsk City: 7 parts. Names in English, Belarusian and Russian (Брэсцкая вобласць, Брестская область), with the Latin spellings of both (Hrodna / Grodno, Homiel / Gomel, Mahilyow / Mogilev). `unit`: **"Regions"**.
- Minsk City is a part of its own inside Minsk Region; Minsk Region's offices are in the city, so the region sits out the capitals games (its card says so), as Czechia's Central Bohemia.

## Wiring

`COUNTRY_MAPS.BLR` (Europe); projection: transverse Mercator on 28°E.

## Data

- Shapes: Natural Earth's 7 (current). Landlocked: the lakes from the high-resolution shoreline.
- Population: Belstat, 1 January 2026 (via Wikidata); they add up to the national total, 9,056,080.
- **Games 5 and 6: the regions' coats of arms (7, official).** All 7 flags are on Commons too; the plan named coats of arms, so they stay the games' symbols.
- The card leaves politics out except the plain facts (the batch file).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Belarus' three: forest or nature reserve; castle; World War II memorial. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py by` (config, parts and facts in
`tools/by_facts.py`; data in `data/by-states.json`, `data/by-parts.json`, `data/by-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps by`: 7 parts, 7 opening their card, names accepted for another part: none, capitals without a dot: none, 7 coats of arms, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
