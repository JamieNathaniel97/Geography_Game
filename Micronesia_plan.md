# Micronesia – Plan

The brief for Micronesia's country map in Gaia Quest ([jobs/overnight_v33.md](jobs/overnight_v33.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **4 states** (Yap, Chuuk, Pohnpei, Kosrae) across 2,700 km; ovals for the main islands and some outer atolls (Ulithi, the Hall Islands, Kapingamarangi, Nukuoro). English names. `unit`: **"States"**.
- **Games 5 and 6 use the 4 state flags** (all on Commons).

## Wiring

`COUNTRY_MAPS.FSM`; projection: transverse Mercator on 150.6°E; listed in Oceania.

## Data

- Shapes: Natural Earth's 4 (public domain; geoBoundaries' FSM ADM1 agrees); the parts are the detail level's land.
- Population: the FSM Division of Statistics, **the 2023 census** (via citypopulation.de); they add up to 75,818 (the national 75,817 differs by rounding). Areas: the same source.
- Flags: Wikimedia Commons.

## Learning card

Name, kind, capital, population, area, rank and flag. **More facts (approved by the user):** the 17 shared ones and atoll, lagoon or reef (Truk Lagoon's wrecks, Yap's mantas); war, nuclear or ancient history (Nan Madol, Lelu, Operation Hailstone); island life or the threat from the sea (rai stones, navigators). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py fm` (config, parts and facts in
`tools/fm_facts.py`; data in `data/fm-states.json`, `data/fm-parts.json`, `data/fm-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps fm`: 4 parts, 4 opening their card, names accepted for another part: none, capitals without a dot: none, 4 flags loading, the Yap, Chuuk, Pohnpei, Kosrae and Kapingamarangi ovals, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
