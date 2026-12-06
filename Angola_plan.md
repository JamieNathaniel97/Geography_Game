# Angola – Plan

The brief for Angola's country map in Gaia Quest ([jobs/overnight_v17.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **The 21 provinces of 2025** (the count built: the 2024 law split Moxico, Cuando Cubango and Luanda, in force from September 2024): 21 parts. Portuguese names, with and without accents and 'Província de/do'. `unit`: **"Provinces"**.
- Cabinda is an exclave, drawn where it is (no inset); its separatist claim is a plain line on its card.

## Wiring

`COUNTRY_MAPS.AGO`; projection: transverse Mercator on 17.5°E; listed in Africa.

## Data

- Shapes: OpenStreetMap's provinces (ODbL, credited on the map) have 20 of the 21. **Judgement call:** Icolo e Bengo isn't mapped with a code yet, but it is the one hole left among the 20 inside Angola (17,004 km² measured, 17,150 in its article), so it is Natural Earth's outline of Angola less the 20. The parts are fitted to that outline (`FILL_A3`). (Angola's municipalities were fetched from OpenStreetMap at build time to check, and `fetch_osm_admin.py` gained the set `ao6`.)
- Population and areas: INE, the 2024 census's final results; they add up to 36,604,681.
- **No games 5 and 6** (the provinces' flags aren't on Commons).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Angola's three: oil, diamonds or coffee; main ethnic group (Ovimbundu, Mbundu, Bakongo...); music or dance (semba, kizomba, kuduro). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py ao` (config, parts and facts in
`tools/ao_facts.py`; data in `data/ao-states.json`, `data/ao-parts.json`, `data/ao-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps ao`: 21 parts, 21 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); taps on Cabinda and Icolo e Bengo open their cards.
