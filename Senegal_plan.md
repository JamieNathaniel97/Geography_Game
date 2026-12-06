# Senegal – Plan

The brief for Senegal's country map in Gaia Quest ([jobs/overnight_v17.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 14 regions (Kaffrine, Kédougou and Sédhiou since 2008): 14 parts. Names in French and English, with and without accents; Wolof on the cards where found. `unit`: **"Regions"**.
- **The Gambia** sits inside: its own country, grey, not a part (a tap on it opens no region: a test).
- Casamance's separatist conflict: a plain line on the Ziguinchor and Sédhiou cards.

## Wiring

`COUNTRY_MAPS.SEN`; projection: transverse Mercator on 14.5°W; listed in Africa.

## Data

- Shapes: Natural Earth's 14 (current). The high-resolution coast.
- Population: ANSD, the 2023 census (via Wikidata; the list article's Diourbel figure is older); they add up to 18,032,474, one more than the published total (allowed with `TOTAL_TOL`). Areas: the regions' table.
- **No games 5 and 6** (the regions have no flags).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Senegal's three: main ethnic group (Wolof, Pulaar, Serer...); music or wrestling (mbalax, laamb); fishing, groundnuts or other trade. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py sn` (config, parts and facts in
`tools/sn_facts.py`; data in `data/sn-states.json`, `data/sn-parts.json`, `data/sn-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps sn`: 14 parts, 14 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); a tap on the Gambia opens none of the parts (a new check in the maps suite).
