# Indonesia – Plan

The brief for Indonesia's country map in Gaia Quest ([jobs/overnight_v7.md](jobs/overnight_v7.md)), in the pattern of the other
country plans. Written 2026-11-29 from the batch file's decisions. **No open questions** (the judgement calls
made while building are marked as such).

## What's on the map

- 38 provinces, including the four Papuan provinces created in 2022 (Central, Highland, South and Southwest Papua). Indonesian names accepted (Jawa Barat, Sulawesi Selatan, Papua Pegunungan). `unit`: **"Provinces"**.

## Wiring

`COUNTRY_MAPS.IDN` (Asia); projection: Mercator centred on 118°E.

## Data

- Shapes: dissolved from geoBoundaries' 519 regencies and cities (BPS, WFP, OCHA; CC BY 3.0 IGO, credited on the map): each regency in its province by geoBoundaries' ADM1 (tools/id_groups.json), and the new Papuan provinces' regencies from their 2022 laws. Detail tiles at 0.004° (1.6 MB).
- Population: Statistics Indonesia (BPS), mid-2025 projections (as listed in 'Provinces of Indonesia'); they add up to 284,438,600.
- **Games 5 and 6: none: the provincial emblems' licences weren't checked (left for later).**

## Learning card

Name, kind, capital, population, area and rank, and the flag where there is one. **More facts (approved by the user):**
the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest point; natural
wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the capital) and
Indonesia's three: island; main ethnic group; traditional dance or craft. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-11-29 with the shared builder: `python tools/build_country.py id` (config, parts and facts in
`tools/id_facts.py`; data in `data/id-states.json`, `data/id-parts.json`, `data/id-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps id`: 38 parts, 38 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
