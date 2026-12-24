# Palau – Plan

The brief for Palau's country map in Gaia Quest ([jobs/overnight_v33.md](jobs/overnight_v33.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **16 states**; ovals for Angaur and Kayangel; the far southwest islands (**Sonsorol and Hatohobei**) in a scaled-down inset beside the main islands (so Babeldaob's ten states stay tappable). English names (Palauan spellings). `unit`: **"States"**.
- **No capital games** (`noCaps`): the state seats are small villages not reliably named in the sources (a judgement call).

## Wiring

`COUNTRY_MAPS.PLW`; projection: transverse Mercator on 134.4°E; listed in Oceania.

## Data

- Shapes: Natural Earth's 16 (public domain; geoBoundaries' PLW ADM1 agrees); finer lines than the default for the narrow Babeldaob states.
- Population: the Bureau of Budget and Planning, **the 2020 census** (via citypopulation.de); they add up to 17,413 (the census total, 17,614, also counts 173 people abroad and 28 of unknown residence). Areas: the same source.
- **Games 5 and 6** (added 2026-12-20): all 16 state flags are on Commons. Ngiwal's, added there in 2025, is CC BY-SA 4.0 and credited on the map.

## Learning card

Name, kind, population, area, rank and flag (15). **More facts (approved by the user):** the 17 shared ones and atoll, lagoon or reef (the Rock Islands, Jellyfish Lake, Helen Reef); war, nuclear or ancient history (Peleliu, Angaur, Badrulchau); island life or the threat from the sea. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py pw` (config, parts and facts in
`tools/pw_facts.py`; data in `data/pw-states.json`, `data/pw-parts.json`, `data/pw-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps pw`: 16 parts, 16 opening their card, names accepted for another part: none, 15 flags on cards, every state tapping right at the start zoom (the inset and ovals included), tap accuracy 100% whole map, 95.3% at ×2.5 (Ngaraard's narrow strip next to Ngiwal's tap circle), 100% zoomed in (detail level: yes).
