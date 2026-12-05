# Uzbekistan – Plan

The brief for Uzbekistan's country map in Gaia Quest ([jobs/overnight_v11.md](jobs/overnight_v11.md)), in the pattern of the other country plans.
Written 2026-12-02 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- 12 regions, the Republic of Karakalpakstan and Tashkent city: 14 parts. Uzbek names in Latin (Fargʻona, Xorazm) and Cyrillic, and the usual English spellings, all count; Tashkent city and Tashkent Region never count for each other. `unit`: **"Regions"**.
- Tashkent city taps correctly at every zoom (100%): no circle needed.

## Wiring

`COUNTRY_MAPS.UZB` (Asia); projection: Lambert conformal conic, parallels 38°N and 44°N, centre 64°E.

## Data

- Shapes: Natural Earth's 14 (current); the Aral Sea's remains and lakes from the high-resolution shoreline.
- Population: the Statistics Agency's estimates for 1 January 2025 (via City Population, saved in tools/downloads/uz/stat/); they add up to 37,543,167. Wikidata's were from mixed years.
- **No games 5 and 6:** only Karakalpakstan's and Tashkent city's flags are on Commons; those two show on their cards.

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Uzbekistan's three: Silk Road city; craft; khanate or empire. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-02 with the shared builder: `python tools/build_country.py uz` (config, parts and facts in
`tools/uz_facts.py`; data in `data/uz-states.json`, `data/uz-parts.json`, `data/uz-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps uz`: 14 parts, 14 opening their card, names accepted for another part: none, capitals without a dot: none, 2 flags (cards only), tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
