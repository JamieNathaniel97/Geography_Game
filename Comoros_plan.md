# Comoros – Plan

The brief for Comoros' country map in Gaia Quest ([jobs/overnight_v25.md](jobs/overnight_v25.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **The 3 autonomous islands** of the Union (Grande Comore, Anjouan, Mohéli). Names in French and English with the Comorian names; Comorian and Arabic on the cards. `unit`: **"Islands"**.
- **Mayotte** (French, claimed by the Comoros): grey, untappable and opening its dispute card.
- **Games 5 and 6 with flags:** all 3 island flags are on Commons.

## Wiring

`COUNTRY_MAPS.COM`; projection: transverse Mercator on 43.9°E; listed in Africa.

## Data

- Shapes: Natural Earth's 3 (public domain; geoBoundaries' agree); Mayotte from the disputes layer (`DISPUTED`).
- Population: INSEED, the 2017 census (Grande Comore's via Wikidata; Anjouan's and Mohéli's from the 2017 densities in "Demographics of Comoros"); they add up to the census total, 758,316. Areas: the islands' official areas (the densities' basis).
- Flags: the 3 island flags from Commons.

## Learning card

Name, kind, capital, population, area and rank, and the island's flag. **More facts (approved by the user):** the 17 shared ones and the Comoros' three: volcano (Karthala, Ntringui); spice or perfume crop (ylang-ylang, vanilla, cloves); old town or sultanate (Moroni, Mutsamudu, Mwali). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py km` (config, parts and facts in
`tools/km_facts.py`; data in `data/km-states.json`, `data/km-parts.json`, `data/km-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps km`: 3 parts, 3 opening their card, names accepted for another part: none, capitals without a dot: none, 3 flags (all load), tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); taps on each island open its card; a tap on Mayotte opens its dispute card and it isn't a part.
