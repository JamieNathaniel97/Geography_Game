# Ethiopia – Plan

The brief for Ethiopia's country map in Gaia Quest ([jobs/overnight_v8.md](jobs/overnight_v8.md)), in the pattern of the other
country plans. Written 2026-11-29 from the batch file's decisions. **No open questions** (the judgement calls
made while building are marked as such).

## What's on the map

- 12 regions and 2 chartered cities (Addis Ababa, Dire Dawa): 14 parts, with the 2020–2023 regions (Sidama, South West Ethiopia Peoples', Central Ethiopia, South Ethiopia). Local names in Amharic (a new 7 KB Noto Sans Ethiopic subset). `unit`: **"Regions"**.

## Wiring

`COUNTRY_MAPS.ETH` (Africa); projection: transverse Mercator on 39°E.

## Data

- Shapes: tools/make_et_regions.py: Natural Earth's 9 old regions and 2 cities, with the old Southern Nations region split into the 4 new ones by geoBoundaries' woredas (OpenStreetMap-derived, ODbL), each by its 2016 zone (or, where the 2016 zone file has gaps, by position). '© OpenStreetMap contributors' is shown on the map, as you decided for Ethiopia. Addis Ababa, Dire Dawa and Harari get the map's automatic small-part circles.
- Population: the Ethiopian Statistics Service's 2025 projections (no census since 2007), as listed in 'Regions of Ethiopia'; they add up to 133,635,000.
- **Games 5 and 6: the regional flags (14; Central and South Ethiopia's fetched from Commons tonight).**

## Learning card

Name, kind, capital, population, area and rank, and the flag where there is one. **More facts (approved by the user):**
the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest point; natural
wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the capital) and
Ethiopia's three: main ethnic group and language; ancient kingdom or church; coffee. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-11-29 with the shared builder: `python tools/build_country.py et` (config, parts and facts in
`tools/et_facts.py`; data in `data/et-states.json`, `data/et-parts.json`, `data/et-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps et`: 14 parts, 14 opening their card, names accepted for another part: none, capitals without a dot: none, 14 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
