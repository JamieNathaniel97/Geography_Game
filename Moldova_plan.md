# Moldova – Plan

The brief for Moldova's country map in Gaia Quest ([jobs/overnight_v13.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- 32 districts (raioane), the municipalities of Chișinău, Bălți and Bender, and Gagauzia: 36 parts. Names in Romanian with and without the diacritics, 'Raionul ...', and Russian for the cities (Kishinev, Beltsy, Bendery). `unit`: **"Districts"**.
- **Transnistria is disputed grey, not a part** (the default decided 2026-12-02): grey and untappable as a part, its edges dotted and labelled, and a tap on it in Learning mode opens its dispute card from the disputes layer.
- **Bender (Tighina) stays a part**, though Transnistria governs it; its kind says "governed by Transnistria". Dubăsari District is its right-bank villages, run from Cocieri (the town itself is on the left bank).

## Wiring

`COUNTRY_MAPS.MDA` (Europe); projection: transverse Mercator on 28.5°E.

## Data

- Shapes: geoBoundaries MDA ADM1 (CC BY 3.0 IGO, UNHCR/OCHA): the 36 parts and the left bank, which is the grey area (a new builder option: DISPUTED `shape`, a grey area from the boundaries file, since Natural Earth doesn't list Transnistria).
- Population: the 2024 census (National Bureau of Statistics), which doesn't cover Transnistria or Bender: 2,409,207; Bender's figure is the Transnistrian authorities' 2023 estimate (83,919, from its article), so the parts add up to 2,493,126.
- **No games 5 and 6.** **Judgement call:** 34 of the 36 flags were downloaded (Briceni's and Bender's missing), so the games stay off and the flags show on their cards (as Uruguay's).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Moldova's three: wine or cellar; monastery; ethnic or language mix (Romanian, Russian, Gagauz, Ukrainian, Bulgarian). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py md` (config, parts and facts in
`tools/md_facts.py`; data in `data/md-states.json`, `data/md-parts.json`, `data/md-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps md`: 36 parts, 36 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags in the games (34 on the cards), tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); a tap on Transnistria opens its dispute card, and Transnistria isn't one of the parts (the maps suite's dispute check).
