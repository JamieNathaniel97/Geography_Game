# Burundi – Plan

The brief for Burundi's country map in Gaia Quest ([jobs/overnight_v23.md](jobs/overnight_v23.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **5 provinces, the count built:** the provinces of the 2025 reform (Buhumuza, Bujumbura, Burunga, Butanyerera, Gitega), which replaced the 18 in July 2025. **Judgement call:** no source draws them yet (the plan's fallback was the 18), but the 2024 census is published only by the 5 and the 18 are abolished, so the 5 are built from the old communes (see Data). Names in Kirundi; the old provinces each covers on its card. `unit`: **"Provinces"**. Few parts (as Togo's 5).
- Gitega is the political capital since 2019, Bujumbura the largest city.

## Wiring

`COUNTRY_MAPS.BDI`; projection: transverse Mercator on 29.9°E; listed in Africa.

## Data

- Shapes: `tools/bi_provinces.py` dissolves geoBoundaries' 119 communes of before 2025 (CC BY 4.0, credited on the map) by the old provinces each new one covers, with Rumonge's communes split as the law says (Bugarama and Muhuta to Bujumbura; Burambi, Buyengero and Rumonge to Burunga). **Approximate** where the law moved pieces smaller than a commune, which no source draws: Muramvya's zone of Ryarusera (to Bujumbura), Bukeye's zone of Busangana (to Butanyerera) and Ryansoro's zone of Mahwa (to Burunga) stay in Gitega (about 300 km²; the drawn areas are within 2% of the official ones, Gitega's 6% over). Cut to the high-resolution land (`FIT_LIGHT`) and fitted to Natural Earth's outline (`FILL_A3`).
- Population and areas: ISTEEBU, **the 2024 census** by the new provinces (the table in "Provinces of Burundi"); they add up to 12,332,788.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Burundi's three: lake or river (Tanganyika, the Nile's southernmost source, the Ruvubu); drum tradition (the royal drummers of Gishora); coffee or tea. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py bi` (config, parts and facts in
`tools/bi_facts.py`; data in `data/bi-states.json`, `data/bi-parts.json`, `data/bi-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps bi`: 5 parts, 5 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
