# Kosovo – Plan

The brief for Kosovo's country map in Gaia Quest ([jobs/overnight_v28.md](jobs/overnight_v28.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **7 districts** (the UN-era level, still used for courts and statistics). Names in English (the Albanian forms Kosovo uses) with the Serbian ones, Cyrillic too; Albanian and Serbian on the cards. `unit`: **"Districts"**.
- The country card's wording is neutral, as on Serbia's map; the north's Serb-majority municipalities are a line on Mitrovica's card. In Learning mode the disputes layer adds Kosovo's dispute to a district's card.

## Wiring

`COUNTRY_MAPS.XKX`; projection: transverse Mercator on 20.9°E; listed in Europe.

## Data

- Shapes: Natural Earth's 30 municipalities (public domain; geoBoundaries' Kosovo files are CC BY-SA: not used) dissolved into the 7 districts by Natural Earth's own district field; the 8 municipalities made since 2008 lie inside the old ones. Natural Earth's code is KOS; the app's row is XKX, as on the world map. Landlocked.
- Population: the Kosovo Agency of Statistics, **the 2024 census** (via citypopulation.de); the four northern municipalities, which largely boycotted it, are the agency's estimates. They add up to 1,602,515, the census total. Areas: measured from the shapes.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Kosovo's three: monastery or mosque (Gračanica, Dečani, the Patriarchate of Peć, Sinan Pasha); main community; canyon, mountain or river (Rugova, the Šar mountains). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py xk` (config, parts and facts in
`tools/xk_facts.py`; data in `data/xk-states.json`, `data/xk-parts.json`, `data/xk-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps xk`: 7 parts, 7 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, Pristina, Prizren and Mitrovica taps, Peja's Serbian Cyrillic name in the font and readable in light and dark, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
