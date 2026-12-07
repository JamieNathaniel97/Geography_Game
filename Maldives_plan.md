# Maldives – Plan

The brief for Maldives' country map in Gaia Quest ([jobs/overnight_v29.md](jobs/overnight_v29.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **The 20 administrative atolls and Malé** (21), each atoll with an oval. The other cities are islands inside their atolls and aren't drawn apart (Addu City is all of Seenu, Fuvahmulah all of Gnaviyani; Kulhudhuffushi and Thinadhoo are the seats of Haa Dhaalu and Gaafu Dhaalu): built as drawn, recorded. Names: the official letter-names with the geographic ones; **Dhivehi (Thaana script)** on the cards (Noto Sans Thaana, new: fonts/gq-thaana.woff). `unit`: **"Atolls"**.

## Wiring

`COUNTRY_MAPS.MDV`; projection: transverse Mercator on 73.2°E; listed in Asia.

## Data

- Shapes: Natural Earth's 21 (public domain; it gives Malé Meemu's code: fixed). **geoBoundaries' MDV ADM1 is mixed up** (Baa and North Ari are single islets, Raa spreads over Baa): not used.
- Population: the National Bureau of Statistics, **the 2022 census**, the inhabited islands of each atoll (via citypopulation.de); they add up to 448,819 (the census total, 515,132, also counts 66,313 people on resort and industrial islands, in no atoll's figure). Areas: measured from the shapes, which are coarse here: approximate.
- Seats: Wikidata's island coordinates (Gaafu Alif's Vilingili approximate).
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and the Maldives' three: reef, dive site or resort (Hanifaru Bay, whale sharks, tiger sharks); island life (boduberu, pole-and-line fishing); what's built there (the airport, Hulhumalé, Gan). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py mv` (config, parts and facts in
`tools/mv_facts.py`; data in `data/mv-states.json`, `data/mv-parts.json`, `data/mv-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps mv`: 21 parts, 21 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, the Kaafu, Malé, Addu, Baa and Gnaviyani ovals, Malé's Thaana name in the font and readable in light and dark, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
