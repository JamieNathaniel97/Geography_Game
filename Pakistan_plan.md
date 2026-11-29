# Pakistan – Plan

The brief for Pakistan's country map in Gaia Quest ([jobs/overnight_v7.md](jobs/overnight_v7.md)), in the pattern of the other
country plans. Written 2026-11-29 from the batch file's decisions. **No open questions** (the judgement calls
made while building are marked as such).

## What's on the map

- 4 provinces, Islamabad Capital Territory, Gilgit-Baltistan and Azad Kashmir: 7 parts. Gilgit-Baltistan and Azad Kashmir (governed by Pakistan, claimed by India) open their cards with the dispute added; the Line of Control is dotted. Local names in Urdu. `unit`: **"Regions"**.

## Wiring

`COUNTRY_MAPS.PAK` (Asia); projection: Lambert conformal conic on 69°E (parallels 27° and 35°N).

## Data

- Shapes: Natural Earth's 8, with the former tribal areas (FATA) merged into Khyber Pakhtunkhwa (`MERGE`). Islamabad gets the map's automatic small-part circle.
- Population: the 2023 census (Pakistan Bureau of Statistics; Gilgit-Baltistan and Azad Kashmir as published from the same census); they add up to 247,541,947.
- **Games 5 and 6: flags for the four provinces and Azad Kashmir (5); Islamabad and Gilgit-Baltistan have none and sit the flag games out.**

## Learning card

Name, kind, capital, population, area and rank, and the flag where there is one. **More facts (approved by the user):**
the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest point; natural
wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the capital) and
Pakistan's three: main language; river or mountain range; ancient site. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-11-29 with the shared builder: `python tools/build_country.py pk` (config, parts and facts in
`tools/pk_facts.py`; data in `data/pk-states.json`, `data/pk-parts.json`, `data/pk-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps pk`: 7 parts, 7 opening their card, names accepted for another part: none, capitals without a dot: none, 5 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
