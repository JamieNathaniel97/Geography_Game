# Central African Republic – Plan

The brief for Central African Republic's country map in Gaia Quest ([jobs/overnight_v23.md](jobs/overnight_v23.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **17 parts, the count built:** the 16 prefectures before the 2020 law and Bangui. The law's three new prefectures (Mambéré, Lim-Pendé, Ouham-Fafa, each split from one old prefecture) aren't drawn by any source yet (the plan's fallback, as the download log foresaw); their towns are named on the old prefectures' cards. Names in French, with and without accents, and English. `unit`: **"Prefectures"**.
- Bangui needed no circle (a tap test). The civil war since 2012: the country card's line stands.

## Wiring

`COUNTRY_MAPS.CAF`; projection: transverse Mercator on 21°E; listed in Africa.

## Data

- Shapes: Natural Earth's 17 (public domain).
- Population: ICASEES's estimates for 2024 by the 20 prefectures (the table in "Prefectures of the Central African Republic"), the three new ones added back to Ouham, Ouham-Pendé and Mambéré-Kadéï; they add up to 6,470,307. Areas: the same table, added back the same way (Bangui: its commune's 67 km²).
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and the CAR's three: forest or wildlife park (Dzanga-Sangha, Manovo-Gounda St Floris, Chinko...); main ethnic group (Gbaya, Banda, Mandja, Yakoma...); river or waterfall (the Ubangi, Boali). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py cf` (config, parts and facts in
`tools/cf_facts.py`; data in `data/cf-states.json`, `data/cf-parts.json`, `data/cf-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps cf`: 17 parts, 17 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); a tap on Bangui opens its card.
