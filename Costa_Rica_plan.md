# Costa Rica – Plan

The brief for Costa Rica's country map in Gaia Quest ([jobs/overnight_v15.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 7 provinces: 7 parts. Names in Spanish, with and without accents and 'Provincia de'. `unit`: **"Provinces"**.
- **Cocos Island** (Puntarenas, 550 km out in the Pacific; the default decided 2026-12-02) in a framed inset off the Pacific coast, enlarged three times; the frame is a tap area for Puntarenas.

## Wiring

`COUNTRY_MAPS.CRI`; projection: transverse Mercator on 84.5°W; listed in North America (Central America).

## Data

- Shapes: Natural Earth's 7 (current); the inset moves only Cocos Island (`part_box`). The high-resolution coast, Cocos Island's too.
- Population: INEC, the 2022 census (via Wikidata); they add up to the national total, 5,044,197.
- **Games 5 and 6: the provinces' flags (7).** The coats of arms are complete too and show on the cards.

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Costa Rica's three: national park or volcano; wildlife (sloths, turtles, quetzals...); coffee or ecotourism. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py cr` (config, parts and facts in
`tools/cr_facts.py`; data in `data/cr-states.json`, `data/cr-parts.json`, `data/cr-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps cr`: 7 parts, 7 opening their card, names accepted for another part: none, capitals without a dot: none, 7 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); a tap on Cocos Island's inset opens Puntarenas (a new spot check in the maps suite).
