# North Korea – Plan

The brief for North Korea's country map in Gaia Quest ([jobs/overnight_v27.md](jobs/overnight_v27.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **9 provinces and 4 special cities**: Pyongyang (directly governed), Rason, Nampo and Kaesong, as OpenStreetMap draws them (13). Kaesong's status has changed more than once since 2003: built as drawn, recorded. Names in English (McCune-Reischauer and plain spellings); Korean (Hangul) on the cards. `unit`: **"Provinces"**.
- Facts only, from reliable sources.

## Wiring

`COUNTRY_MAPS.PRK`; projection: transverse Mercator on 127.3°E; listed in Asia.

## Data

- Shapes: OpenStreetMap's admin level 4 (ODbL, credited), the 13; fitted to Natural Earth's outline (geoBoundaries has 11).
- Population: **the 2008 census** with the UN Population Fund (the latest; as listed in "Provinces of North Korea" and on Wikidata). It counted Rason, Nampo and Kaesong inside North Hamgyong, South Pyongan and North Hwanghae: **taken out of them here** (a judgement call; the provinces' own totals add up to the census's civilian total only that way). They add up to 23,349,859 (the census total also counts 702,372 people in military camps). Boundaries have changed since 2008, so the figures follow the 2008 units. Areas: measured from the shapes.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and North Korea's three: mountain or scenery (Paektu, Kumgang, Myohyang, Chilbo); historic site (the Koguryo tombs, Kaesong); industry or port. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py kp` (config, parts and facts in
`tools/kp_facts.py`; data in `data/kp-states.json`, `data/kp-parts.json`, `data/kp-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps kp`: 13 parts, 13 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, Pyongyang, Nampo, Kaesong and Rason taps, Ryanggang's Korean name in the font and readable in light and dark, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
