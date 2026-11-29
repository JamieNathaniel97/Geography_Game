# Norway – Plan

The brief for Norway's country map in Gaia Quest ([jobs/overnight_v5.md](jobs/overnight_v5.md)), in the pattern of the other
country plans. Written 2026-11-29 from the batch file's decisions. **No open questions** (the judgement calls
made while building are marked as such).

## What's on the map

- 15 counties (fylker) from the 2024 reform; Svalbard, Jan Mayen and Bouvet Island left off. Sámi and Kven names accepted (Romsa, Finnmárku, Nordlánnda, Trööndelage). `unit`: **"Counties"**.

## Wiring

`COUNTRY_MAPS.NOR` (Europe); projection: transverse Mercator on 15°E (as UTM zone 33).

## Data

- Shapes: Natural Earth's 19 pre-2020 counties dissolved into the 2024 15 with `MERGE` (Innlandet, Agder, Vestland, Trøndelag merged; the rest renumbered). Detail tiles at 0.0035° (4.3 MB).
- Population: Statistics Norway, 1 January 2026 (table 07459, open API); the counties add up to the national total, 5,627,400.
- **Games 5 and 6: the county coats of arms (15; Oslo's, the city's arms, downloaded tonight from Commons as it wasn't in the download set).**

## Learning card

Name, kind, capital, population, area and rank, and the flag where there is one. **More facts (approved by the user):**
the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest point; natural
wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the capital) and
Norway's three: fjord or glacier; Sámi area; oil, fish and power. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-11-29 with the shared builder: `python tools/build_country.py no` (config, parts and facts in
`tools/no_facts.py`; data in `data/no-states.json`, `data/no-parts.json`, `data/no-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps no`: 15 parts, 15 opening their card, names accepted for another part: none, capitals without a dot: none, 15 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
