# Dominican Republic – Plan

The brief for the Dominican Republic's country map in Gaia Quest ([jobs/overnight_v15.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 31 provinces and the National District: 32 parts. Names in Spanish, with and without accents and 'Provincia de'. `unit`: **"Provinces"**.
- **The National District and Santo Domingo Province are told apart:** the District's capital is Santo Domingo, the province's Santo Domingo Este (its card says the capital is a separate part); a tap test on each. No circle was needed.

## Wiring

`COUNTRY_MAPS.DOM`; projection: transverse Mercator on 70.3°W; listed in North America (the Caribbean).

## Data

- Shapes: Natural Earth's 32 (current). The high-resolution coast.
- Population: ONE, the 2022 census (via Wikidata); they add up to the national total, 10,760,028. **Judgement call:** Barahona's census figure wasn't in the downloads, so it is the total less the other 31 (150,884).
- **No games 5 and 6** (1 flag and 5 coats of arms of 32).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Dominican Republic's three: beach or resort; colonial heritage; baseball player from there. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py do` (config, parts and facts in
`tools/do_facts.py`; data in `data/do-states.json`, `data/do-parts.json`, `data/do-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps do`: 32 parts, 32 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags in the games, tap accuracy 100% whole map, 99.5% at ×2.5 (one tap on the Monte Plata–San Pedro border), 100% zoomed in (detail level: yes); taps on the National District and Santo Domingo Province open their own cards.
