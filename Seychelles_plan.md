# Seychelles – Plan

The brief for Seychelles' country map in Gaia Quest ([jobs/overnight_v25.md](jobs/overnight_v25.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **4 island groups** (the plan's default: island groups, not the 27 districts, almost all tiny on Mahé; downloaded for later): Mahé, Praslin, La Digue and the Inner Islands, and the Outer Islands, the groups the 2022 census reports. **Judgement call:** the plan listed the outer groups (the Amirantes, Alphonse, Farquhar, Aldabra) separately, but the census counts them only together, so they're one part, its far groups in 4 framed insets (the Amirantes and Alphonse, the southern coral islands, Farquhar, the Aldabra group); Bird and Denis in place. The Outer Islands sit out the capitals games. Names in English and French. `unit`: **"Island groups"**.

## Wiring

`COUNTRY_MAPS.SYC`; projection: transverse Mercator on 55.5°E; listed in Africa.

## Data

- Shapes: `tools/sc_groups.py` groups geoBoundaries SYC ADM2 (CC BY 4.0, credited on the map) into the 4 (the inner islands, south of 4.2°S, with La Digue) and simplifies them to 0.0002° (the source's 85,000-point rings made the builder's clean-up drop Mahé and Aldabra); not fitted to Natural Earth's outline (no land neighbours).
- Population: the National Statistics Bureau, **the 2022 census** by island group (via citypopulation.de); they add up to 119,878. Areas: measured from the shapes.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and the Seychelles' three: beach or reef (Anse Source d'Argent, Anse Lazio...); wildlife (giant tortoises, the coco de mer, Aldabra); the island group's history. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py sc` (config, parts and facts in
`tools/sc_facts.py`; data in `data/sc-states.json`, `data/sc-parts.json`, `data/sc-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps sc`: 4 parts, 4 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); taps on Mahé, Praslin, La Digue, Silhouette, the Aldabra inset and Denis open their groups' cards.
