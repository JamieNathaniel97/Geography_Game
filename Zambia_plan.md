# Zambia – Plan

The brief for Zambia's country map in Gaia Quest ([jobs/overnight_v17.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 10 provinces (Muchinga since 2011): 10 parts. English names, with and without 'Province'. `unit`: **"Provinces"**.
- Lake Kariba and Victoria Falls are shared with Zimbabwe (its map comes in v20).

## Wiring

`COUNTRY_MAPS.ZMB`; projection: transverse Mercator on 28°E; listed in Africa.

## Data

- Shapes: Natural Earth's 10 (current). Landlocked: the lakes from the high-resolution shoreline.
- Population and areas: ZamStats, the 2022 census; they add up to the national total, 19,610,769.
- **No games 5 and 6** (the provinces have no flags).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Zambia's three: copper or other mining; main language (Bemba, Nyanja, Tonga, Lozi...); traditional ceremony (Kuomboka, Ncwala...). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py zm` (config, parts and facts in
`tools/zm_facts.py`; data in `data/zm-states.json`, `data/zm-parts.json`, `data/zm-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps zm`: 10 parts, 10 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
