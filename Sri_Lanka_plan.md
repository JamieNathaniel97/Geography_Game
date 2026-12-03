# Sri Lanka – Plan

The brief for Sri Lanka's country map in Gaia Quest ([jobs/overnight_v11.md](jobs/overnight_v11.md)), in the pattern of the other country plans.
Written 2026-12-02 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- 9 provinces: 9 parts. English names, with the Sinhala and Tamil names on the card (in their scripts). North Western, North Central and Northern never count for each other. `unit`: **"Provinces"**.

## Wiring

`COUNTRY_MAPS.LKA` (Asia); projection: transverse Mercator on 80.77°E (as SLD99, the national grid).

## Data

- Shapes: Natural Earth's 25 districts merged into the 9 provinces (`MERGE`: each district's ISO code starts with its province's number). The 25 districts stay downloaded for a possible second set.
- Population: the 2024 census (Department of Census and Statistics, via Wikidata); they add up to 21,763,170.
- **Games 5 and 6: the provincial flags (all 9).**
- **Fonts:** a new Sinhala subset (fonts/gq-sinhala.woff, Noto Sans Sinhala, OFL: its line in fonts/OFL-Noto.txt, its @font-face in css/app.css, in the offline cache). The rebuild also added Tamil letters and **8 Cyrillic letters Bulgaria's and Serbia's names needed** (they had fallen back to a system font); the other subsets are unchanged and kept as they were.

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Sri Lanka's three: main language; tea; ancient city or temple. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-02 with the shared builder: `python tools/build_country.py lk` (config, parts and facts in
`tools/lk_facts.py`; data in `data/lk-states.json`, `data/lk-parts.json`, `data/lk-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps lk`: 9 parts, 9 opening their card, names accepted for another part: none, capitals without a dot: none, 9 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); Sinhala and Tamil names checked by eye in the dark theme.
