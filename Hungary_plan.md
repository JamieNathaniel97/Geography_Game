# Hungary – Plan

The brief for Hungary's country map in Gaia Quest ([jobs/overnight_v6.md](jobs/overnight_v6.md)), in the pattern of the other
country plans. Written 2026-11-29 from the batch file's decisions. **No open questions** (the judgement calls
made while building are marked as such).

## What's on the map

- 19 counties (megyék, now officially vármegyék) and Budapest: 20 parts. Names with and without accents, and with 'megye', are accepted. `unit`: **"Counties"**.

## Wiring

`COUNTRY_MAPS.HUN` (Europe); projection: transverse Mercator on 19°E.

## Data

- Shapes: Natural Earth's 19 counties and Budapest, with its 23 cities with county rights merged back into their counties (`MERGE`). Landlocked: Lake Balaton from the high-resolution shoreline.
- Population: Hungarian Central Statistical Office, 1 January 2025, via Eurostat (NUTS 3; the office's own site refused automated requests); they add up to the national total, 9,539,502.
- **Games 5 and 6: the county coats of arms and Budapest's (20).**

## Learning card

Name, kind, capital, population, area and rank, and the flag where there is one. **More facts (approved by the user):**
the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest point; natural
wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the capital) and
Hungary's three: historic region; wine region; thermal bath. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-11-29 with the shared builder: `python tools/build_country.py hu` (config, parts and facts in
`tools/hu_facts.py`; data in `data/hu-states.json`, `data/hu-parts.json`, `data/hu-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps hu`: 20 parts, 20 opening their card, names accepted for another part: none, capitals without a dot: none, 20 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
