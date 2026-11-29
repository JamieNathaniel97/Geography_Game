# Saudi Arabia – Plan

The brief for Saudi Arabia's country map in Gaia Quest ([jobs/overnight_v8.md](jobs/overnight_v8.md)), in the pattern of the other
country plans. Written 2026-11-29 from the batch file's decisions. **No open questions** (the judgement calls
made while building are marked as such).

## What's on the map

- 13 regions (manatiq). Names with and without 'Al-' and both spellings accepted (Makkah / Mecca, Madinah / Medina, Jazan / Jizan). Local names in Arabic. `unit`: **"Regions"**.

## Wiring

`COUNTRY_MAPS.SAU` (Asia); projection: Lambert conformal conic on 45°E (parallels 18° and 29°N).

## Data

- Shapes: Natural Earth's 13, current.
- Population: the 2022 census (GASTAT), as given in the region articles; they add up to the national total, 32,175,224.
- **Games 5 and 6: none (no regional flags).**

## Learning card

Name, kind, capital, population, area and rank, and the flag where there is one. **More facts (approved by the user):**
the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest point; natural
wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the capital) and
Saudi Arabia's three: holy site or old town; desert or mountains; famous dish. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-11-29 with the shared builder: `python tools/build_country.py sa` (config, parts and facts in
`tools/sa_facts.py`; data in `data/sa-states.json`, `data/sa-parts.json`, `data/sa-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps sa`: 13 parts, 13 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
