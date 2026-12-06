# Papua New Guinea – Plan

The brief for Papua New Guinea's country map in Gaia Quest ([jobs/overnight_v19.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **22 parts, the count built:** 20 provinces (Hela and Jiwaka since 2012), Bougainville and the National Capital District. English names, with Tok Pisin where found. `unit`: **"Provinces"**.
- **Bougainville** (its 2019 referendum voted 97.7% for independence; talks go on) is a part, with a plain line on its card. Central Province sits out the capitals games (its capital, Port Moresby, is in the National Capital District, a separate part).
- The window takes in the island provinces; each taps right at the start zoom (a test), and the National Capital District needed no circle.

## Wiring

`COUNTRY_MAPS.PNG`; projection: transverse Mercator on 148°E; listed in Oceania.

## Data

- Shapes: geoBoundaries PNG ADM1 (CC BY 3.0 IGO, the NSO and OCHA, credited on the map), the 22 (Natural Earth's 20 are old); fitted to Natural Earth's outline (`FILL_A3`). The high-resolution coast (the detail level is 538 KB: many islands).
- Population and areas: the 2011 census, the last with every province published; they add up to 7,265,067 (the published total is 7,275,324). **Judgement call:** the 2024 census was downloaded for Bougainville only, so the 2011 one keeps the parts comparable.
- **Games 5 and 6: the flags (22, all on Commons).**

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Papua New Guinea's three: languages (over 800; the main ones there); World War II site (the Kokoda Track, Rabaul...); wildlife or reef (birds-of-paradise, Kimbe Bay...). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py pg` (config, parts and facts in
`tools/pg_facts.py`; data in `data/pg-states.json`, `data/pg-parts.json`, `data/pg-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps pg`: 22 parts, 22 opening their card, names accepted for another part: none, capitals without a dot: none, 22 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); taps on the National Capital District, Manus, New Ireland, East and West New Britain, Bougainville and Milne Bay open their cards.
