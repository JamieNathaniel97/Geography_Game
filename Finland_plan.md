# Finland – Plan

The brief for Finland's country map in Gaia Quest ([jobs/overnight_v5.md](jobs/overnight_v5.md)), in the pattern of the other
country plans. Written 2026-11-29 from the batch file's decisions. **No open questions** (the judgement calls
made while building are marked as such).

## What's on the map

- 19 regions (maakunnat / landskap), Åland included; Finnish and Swedish names both accepted (Uusimaa / Nyland). `unit`: **"Regions"**.

## Wiring

`COUNTRY_MAPS.FIN` (Europe); projection: transverse Mercator on 27°E (as ETRS-TM35FIN).

## Data

- Shapes: Natural Earth's 18 mainland regions, plus Åland (Natural Earth keeps it as its own country, ALD), dissolved into FI-01 with a new `EXTRA_A3` builder option. No OpenStreetMap (ODbL) data was needed, so no OSM credit.
- Population: Statistics Finland, 31 December 2025 (table 11ra, open API); the regions add up to the national total, 5,652,881.
- **Games 5 and 6: the regions' coats of arms (19).**

## Learning card

Name, kind, capital, population, area and rank, and the flag where there is one. **More facts (approved by the user):**
the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest point; natural
wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the capital) and
Finland's three: lakes and forest; language (Finnish/Swedish bilingual or not); sauna and sisu. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-11-29 with the shared builder: `python tools/build_country.py fi` (config, parts and facts in
`tools/fi_facts.py`; data in `data/fi-states.json`, `data/fi-parts.json`, `data/fi-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps fi`: 19 parts, 19 opening their card, names accepted for another part: none, capitals without a dot: none, 19 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
