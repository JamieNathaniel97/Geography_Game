# Iran – Plan

The brief for Iran's country map in Gaia Quest ([jobs/overnight_v8.md](jobs/overnight_v8.md)), in the pattern of the other
country plans. Written 2026-11-29 from the batch file's decisions. **No open questions** (the judgement calls
made while building are marked as such).

## What's on the map

- 31 provinces (ostanha). Common spellings accepted (Esfahan / Isfahan, Kordestan / Kurdistan, Ardebil / Ardabil). Local names in Persian. `unit`: **"Provinces"**.

## Wiring

`COUNTRY_MAPS.IRN` (Asia); projection: Lambert conformal conic on 54°E (parallels 30° and 36°N).

## Data

- Shapes: Natural Earth's 31, current (Alborz re-keyed: Natural Earth gives it Tehran's old code). Abu Musa and the Tunbs follow the disputes layer.
- Population: the 2016 census (Statistical Centre of Iran), the latest census with provincial figures; they add up to the national total, 79,926,270.
- **Games 5 and 6: none (no provincial flags).**

## Learning card

Name, kind, capital, population, area and rank, and the flag where there is one. **More facts (approved by the user):**
the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest point; natural
wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the capital) and
Iran's three: main ethnic group; ancient site; carpet or craft. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-11-29 with the shared builder: `python tools/build_country.py ir` (config, parts and facts in
`tools/ir_facts.py`; data in `data/ir-states.json`, `data/ir-parts.json`, `data/ir-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps ir`: 31 parts, 31 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
