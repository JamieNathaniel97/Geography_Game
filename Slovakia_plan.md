# Slovakia – Plan

The brief for Slovakia's country map in Gaia Quest ([jobs/overnight_v9.md](jobs/overnight_v9.md)), in the pattern of the other country plans.
Written 2026-12-02 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 8 self-governing regions (kraje): 8 parts. Names in English and Slovak (Bratislavský kraj...), with and without accents; Hungarian names for the southern regions accepted too. `unit`: **"Regions"**.

## Wiring

`COUNTRY_MAPS.SVK` (Europe); projection: transverse Mercator on 19.5°E.

## Data

- Shapes: Natural Earth's 8 regions (current). Landlocked: the Danube's lakes and reservoirs from the high-resolution shoreline.
- Population: Statistical Office of the Slovak Republic, 31 December 2025 (via Wikidata); they add up to the national total, 5,409,407.
- **Games 5 and 6: the regions' coats of arms (8, official).**

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Slovakia's three: historic region; castle; the Tatras, mountains or caves. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-02 with the shared builder: `python tools/build_country.py sk` (config, parts and facts in
`tools/sk_facts.py`; data in `data/sk-states.json`, `data/sk-parts.json`, `data/sk-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps sk`: 8 parts, 8 opening their card, names accepted for another part: none, capitals without a dot: none, 8 coats of arms, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
