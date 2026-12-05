# Bulgaria – Plan

The brief for Bulgaria's country map in Gaia Quest ([jobs/overnight_v9.md](jobs/overnight_v9.md)), in the pattern of the other country plans.
Written 2026-12-02 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- 28 provinces (oblasti), Sofia City and Sofia Province apart: 28 parts. Names in Latin and Cyrillic (Plovdiv, Пловдив), with 'Province' or 'oblast'. `unit`: **"Provinces"**.
- Sofia City (1,344 km²) taps correctly at every zoom, so it has no circle; Sofia City and Sofia Province never count for each other (`notTypo`).

## Wiring

`COUNTRY_MAPS.BGR` (Europe); projection: Lambert conformal conic, parallels 42°N and 43°20′N (as the national grid, BGS2005).

## Data

- Shapes: Natural Earth's 28 provinces (current); the Black Sea coast from the high-resolution shoreline.
- Population: National Statistical Institute, 31 December 2025 (via Wikidata); Burgas's 2025 figure isn't on Wikidata, so it's the national total less the other 27 (391,500; 388,919 in 2024). They add up to 6,423,207.
- **No games 5 and 6:** only 4 of the 28 coats of arms are on Commons; those 4 (Blagoevgrad, Veliko Tarnovo, Dobrich, Pleven) show on their cards.
- Cyrillic names count in the naming games: the name matcher (js/names.js, `GG.normName`) now keeps Cyrillic letters instead of dropping them (no other map had Cyrillic names, so nothing else changes).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Bulgaria's three: historic region; Orthodox monastery; rose oil, yoghurt or wine. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-02 with the shared builder: `python tools/build_country.py bg` (config, parts and facts in
`tools/bg_facts.py`; data in `data/bg-states.json`, `data/bg-parts.json`, `data/bg-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps bg`: 28 parts, 28 opening their card, names accepted for another part: none, capitals without a dot: none, 4 coats of arms (cards only), tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
