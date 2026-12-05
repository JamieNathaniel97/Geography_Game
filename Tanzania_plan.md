# Tanzania – Plan

The brief for Tanzania's country map in Gaia Quest ([jobs/overnight_v12.md](jobs/overnight_v12.md)), in the pattern of the other country plans.
Written 2026-12-02 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- 31 regions (26 on the mainland, 5 on Zanzibar), Songwe (2016) included: 31 parts. English and Swahili names (Pemba Kaskazini, Mkoa wa ...) count; the North and South Pemba and Unguja regions never count for each other. `unit`: **"Regions"**.
- **Zanzibar's 5 regions** (3 on Unguja, 2 on Pemba) have island ovals, and tap right at every zoom.
- **Lake Malawi's northern part** (Malawi claims the whole lake, Tanzania to its middle) is dotted and opens its dispute card. It wasn't in the disputes layer, so it's added (tools/disputes_facts.py `EXTRA`, built from Natural Earth's lake outline: the strip between the eastern shore and the lake's middle line, from the Songwe to the Mozambique border); the layer's other 93 disputes are unchanged.

## Wiring

`COUNTRY_MAPS.TZA` (Africa); projection: transverse Mercator on 35°E. A map credit line for geoBoundaries (National Bureau of Statistics, CC BY 4.0).

## Data

- Shapes: geoBoundaries TZA ADM1 (the 31 regions, NBS 2019; Natural Earth has 30, without Songwe), cut to Natural Earth's outline (`CLIP_A3`).
- Population: the 2022 census (NBS, via Wikidata, with North and South Pemba from the census: 272,091 and 271,350; Wikidata had projections); they add up to 61,741,120.
- **No games 5 and 6** (no regional flags).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Tanzania's three: safari park or mountain; main ethnic group; Swahili coast or spice island. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-02 with the shared builder: `python tools/build_country.py tz` (config, parts and facts in
`tools/tz_facts.py`; data in `data/tz-states.json`, `data/tz-parts.json`, `data/tz-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps tz`: 31 parts, 31 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes), Zanzibar's ovals included; a tap on Lake Malawi's northern part opens its dispute card (new check).
