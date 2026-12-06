# Uganda – Plan

The brief for Uganda's country map in Gaia Quest ([jobs/overnight_v16.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 4 regions (Central, Eastern, Northern, Western): 4 parts (decided by the user 2026-12-02). Names in English, with Buganda for Central. `unit`: **"Regions"**.
- Each card names the region's traditional kingdoms (Buganda, Busoga, Bunyoro-Kitara and Tooro, the Acholi chiefdoms...).
- The regions' chief towns are their capitals in the games (Kampala, Mbale, Gulu, Mbarara).

## Wiring

`COUNTRY_MAPS.UGA`; projection: transverse Mercator on 32.3°E; listed in Africa.

## Data

- Shapes: geoBoundaries UGA ADM2 (public domain, the 151 counties of 2006; the regions haven't changed), each placed in the region whose outline in UGA ADM1 (OpenStreetMap-derived, used only for that lookup) holds its centre, then dissolved (`SHAPES`). Landlocked: Lakes Victoria, Albert and the others from the high-resolution shoreline.
- Population and areas: UBOS, the 2014 census (the regions' table); they add up to the national total, 34,634,650. **Judgement call:** the 2024 census's regional figures weren't in the downloads.
- **No games 5 and 6** (the regions have no symbols).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Uganda's three: traditional kingdom; wildlife (gorillas, the Nile, lakes); main ethnic group. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py ug` (config, parts and facts in
`tools/ug_facts.py`; data in `data/ug-states.json`, `data/ug-parts.json`, `data/ug-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps ug`: 4 parts, 4 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
