# Tunisia – Plan

The brief for Tunisia's country map in Gaia Quest ([jobs/overnight_v12.md](jobs/overnight_v12.md)), in the pattern of the other country plans.
Written 2026-12-02 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- 24 governorates: 24 parts. Arabic-derived and French spellings both count (Le Kef, El Kef, Kef); Arabic names on the card, right to left. `unit`: **"Governorates"**.
- Tunis and its three neighbours (Ariana, Ben Arous, Manouba) tap correctly at every zoom (100%): no circles needed.

## Wiring

`COUNTRY_MAPS.TUN` (Africa); projection: transverse Mercator on 9.5°E. A map credit line: '© OpenStreetMap contributors (ODbL)'.

## Data

- Shapes: OpenStreetMap's 24 governorates (fetched with `python tools/fetch_osm_admin.py tn`, a new set in that tool): Natural Earth has 23, with Ariana inside Tunis. Cut to Natural Earth's outline (`CLIP_A3`) and carved (`CARVE`), as Kazakhstan's.
- Population: the 2024 census (INS, via City Population, saved in tools/downloads/tn/stat/); they add up to 11,972,169.
- **No games 5 and 6** (no governorate flags).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Tunisia's three: coast, interior or Sahara; Carthage, Roman or Islamic site; olive oil or dates. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-02 with the shared builder: `python tools/build_country.py tn` (config, parts and facts in
`tools/tn_facts.py`; data in `data/tn-states.json`, `data/tn-parts.json`, `data/tn-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps tn`: 24 parts, 24 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); Arabic names checked by eye in the dark theme.
