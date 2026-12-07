# Israel – Plan

The brief for Israel's country map in Gaia Quest ([jobs/overnight_v26.md](jobs/overnight_v26.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **6 districts** within the 1949 armistice lines (the Green Line). Names in English with the Hebrew transliterations; **Hebrew and Arabic** on the cards (Noto Sans Hebrew, new: fonts/gq-hebrew.woff). `unit`: **"Districts"**.
- **Grey, with their dispute cards:** the West Bank and the Gaza Strip (Natural Earth's disputed areas, which replace Palestine's grey), the Golan Heights and the Shebaa Farms (both cut out of the Northern District, where Natural Earth files them).
- **East Jerusalem** stays in the Jerusalem District, its edge dotted, with a line on the card.
- App: a map's `disputes` can now name a dispute by its id (the West Bank and Gaza are both Palestine's).

## Wiring

`COUNTRY_MAPS.ISR`; projection: transverse Mercator on 35°E; listed in Asia.

## Data

- Shapes: Natural Earth's 6 (public domain; geoBoundaries' ISR ADM1 agrees).
- Population: the Central Bureau of Statistics, **the end of 2024** (Regional Statistics, as listed in "Districts of Israel"); the Northern District **less the Golan subdistrict** (57,611; a judgement call: it's drawn grey), Jerusalem's with East Jerusalem. They add up to 9,408,097 (the settlements in the West Bank, 514,496, are in no district). Areas: the CBS's (the Northern District less the Golan's 1,154 km²).
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Israel's three: holy or historic site (the Old City, Masada, the Bahá'í gardens, Nazareth); sea, lake or desert (the Dead Sea, the Sea of Galilee, the Negev); tech or industry hub. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py il` (config, parts and facts in
`tools/il_facts.py`; data in `data/il-states.json`, `data/il-parts.json`, `data/il-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps il`: 6 parts, 6 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, Tel Aviv, Jerusalem and Southern taps, the West Bank, Gaza and Golan taps opening their dispute cards, Jerusalem's Hebrew name in the font and readable in the light and dark themes, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
