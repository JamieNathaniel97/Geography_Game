# Bangladesh – Plan

The brief for Bangladesh's country map in Gaia Quest ([jobs/overnight_v11.md](jobs/overnight_v11.md)), in the pattern of the other country plans.
Written 2026-12-02 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- 8 divisions (bibhag), Mymensingh included (split from Dhaka in 2015): 8 parts. Current spellings (Chattogram, Barishal) and the old ones (Chittagong, Barisal) both count; Bengali names on the card. `unit`: **"Divisions"**.

## Wiring

`COUNTRY_MAPS.BGD` (Asia); projection: transverse Mercator on 90°E (as BTM, the national grid).

## Data

- Shapes: geoBoundaries BGD ADM1 (the 8 divisions, CC0; Natural Earth has only 7). A 100 m² speck in its Rangpur (a slip on the Brahmaputra) is left off (`MIN_PIECE`, a new builder option). The 64 districts stay downloaded for a possible second set.
- Population: the 2022 census (BBS, the preliminary report's enumerated count, which the 64 districts on Wikidata also add up to); 165,158,616.
- **No games 5 and 6** (no divisional flags).
- Fonts: the Bengali subset gained the 14 letters the division names use.

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Bangladesh's three: big river; textiles, jute or tea; mangroves, hills or beach. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-02 with the shared builder: `python tools/build_country.py bd` (config, parts and facts in
`tools/bd_facts.py`; data in `data/bd-states.json`, `data/bd-parts.json`, `data/bd-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps bd`: 8 parts, 8 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 98.8% at ×2.5 (one point at the canvas's top edge finds no land), 100% zoomed in (detail level: yes); Bengali names checked by eye.
