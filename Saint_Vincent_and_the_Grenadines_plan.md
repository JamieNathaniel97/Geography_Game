# Saint Vincent and the Grenadines – Plan

The brief for Saint Vincent and the Grenadines' country map in Gaia Quest ([jobs/overnight_v31.md](jobs/overnight_v31.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **6 parishes**; the Grenadines parish (Bequia to Union Island) an oval. English names. `unit`: **"Parishes"**.

## Wiring

`COUNTRY_MAPS.VCT`; projection: transverse Mercator on 61.25°W; listed in North America.

## Data

- Shapes: Natural Earth's 6 (public domain; geoBoundaries' VCT ADM1 agrees).
- Population: the Statistical Office, **the 2023 census**, household population by census division (via citypopulation.de; the office's own report wouldn't load), **summed into parishes**: St George = Kingstown, its suburbs and Calliaqua; Charlotte = Georgetown, Colonarie, Sandy Bay, Bridgetown and Marriaqua (a judgement call: only that grouping matches the parishes' 2000 figures); the others one division each. They add up to 108,764 (the census total also counts 532 people in institutions). Areas: the parishes article.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and the country's three: volcano, falls or reef (La Soufrière, the Falls of Baleine, the Tobago Cays); island (Bequia, Mustique, Canouan, Union); historic site or culture (Fort Charlotte, the Botanic Gardens, the Garifuna). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py vc` (config, parts and facts in
`tools/vc_facts.py`; data in `data/vc-states.json`, `data/vc-parts.json`, `data/vc-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps vc`: 6 parts, 6 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, every parish and the Grenadines oval tapping right at the start zoom, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
