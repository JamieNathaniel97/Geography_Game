# Cyprus – Plan

The brief for Cyprus' country map in Gaia Quest ([jobs/overnight_v28.md](jobs/overnight_v28.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **The Republic's districts** (decided by the user 2026-12-04: the north grey). Natural Earth's outline of the Republic's side cuts them, so **Kyrenia is all grey** (5 tappable districts: Nicosia, Limassol, Larnaca, Paphos, Famagusta) and Nicosia and Famagusta are cut. Names in English with the Turkish (accepted) and Greek; Greek and Turkish on the cards. `unit`: **"Districts"**.
- **Grey, untappable, with cards:** the north and the UN buffer zone open their dispute cards (the disputes layer); **the UK Sovereign Base Areas** (Akrotiri, Dhekelia) are labelled "(UK)" and open a small card of whose they are (new: a map's `greyCards`, and the builder's `LABELS`).

## Wiring

`COUNTRY_MAPS.CYP`; projection: transverse Mercator on 33.3°E; listed in Europe.

## Data

- Shapes: geoBoundaries CYP ADM1 (from OpenStreetMap: ODbL, credited), cut to Natural Earth's outline of the Republic's side; the north, the buffer zone and the bases are Natural Earth's.
- Population: the Statistical Service, **the 2021 census** (government-controlled area only; via citypopulation.de); they add up to 923,381. Areas: the same source (the government-controlled part of each district). Famagusta's seat: Paralimni (the district's offices; Famagusta town is in the north).
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Cyprus's three: ancient site or castle (Kourion, Paphos, Kolossi); mountain or beach (Troodos, Aphrodite's Rock, Cape Greco); village, wine or food (halloumi, Commandaria, Lefkara). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py cy` (config, parts and facts in
`tools/cy_facts.py`; data in `data/cy-states.json`, `data/cy-parts.json`, `data/cy-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps cy`: 5 parts, 5 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, Nicosia, Limassol and Famagusta taps, the north and the buffer zone opening their dispute cards, Akrotiri and Dhekelia opening their cards (and not parts), Paphos's Greek name in the font and readable in light and dark, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
