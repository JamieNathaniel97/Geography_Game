# Gabon – Plan

The brief for Gabon's country map in Gaia Quest ([jobs/overnight_v23.md](jobs/overnight_v23.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **9 provinces.** Names in French, with and without accents, and English. `unit`: **"Provinces"**.
- **Games 5 and 6 with coats of arms:** all 9 province coats of arms are on Commons (the plan expected none).
- The 2023 coup: nothing drawn (the country card's government line). Mbanié (the International Court of Justice gave it to Equatorial Guinea in 2025): a line on Estuaire's card; the disputes layer's card already says so.

## Wiring

`COUNTRY_MAPS.GAB`; projection: transverse Mercator on 11.7°E; listed in Africa.

## Data

- Shapes: Natural Earth's 9 (public domain; geoBoundaries' are CC BY-SA, not used).
- Population: **the 2013 census** by province (1,811,079). **Judgement call:** the 2026 census (3,518,621, validated by the Constitutional Court on 27 August 2026) has been published only nationally and for Estuaire (2,184,908) so far (searched 2026-12-06): to update when its provincial table appears. Areas: the standard figures (267,667 km²).
- Coats of arms: the 9 from Commons.

## Learning card

Name, kind, capital, population, area and rank, and the coat of arms. **More facts (approved by the user):** the 17 shared ones and Gabon's three: national park or wildlife (Lopé, Loango, Ivindo...); main ethnic group (Fang, Punu, Nzebi...); oil, manganese or timber. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py ga` (config, parts and facts in
`tools/ga_facts.py`; data in `data/ga-states.json`, `data/ga-parts.json`, `data/ga-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps ga`: 9 parts, 9 opening their card, names accepted for another part: none, capitals without a dot: none, 9 coats of arms (all load), tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
