# Albania – Plan

The brief for Albania's country map in Gaia Quest ([jobs/overnight_v13.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 12 counties (qarqe): 12 parts. Names in English and Albanian, both forms (Shkodër / Shkodra, Tiranë / Tirana), 'Qarku i ...', without the accents, and the old Italian names (Scutari, Valona, Durazzo). `unit`: **"Counties"**.

## Wiring

`COUNTRY_MAPS.ALB` (Europe); projection: transverse Mercator on 20°E.

## Data

- Shapes: Natural Earth's 12 counties (current since 2000; Wikidata's 36 old districts ignored); geoBoundaries ALB ADM1 a cross-check. The high-resolution coast for the Adriatic and Ionian shores.
- Population and areas: INSTAT, the 2023 census (the counties' table); they add up to the national total, 2,402,113.
- **Games 5 and 6: the counties' coats of arms (12).** **Judgement call:** the plan expected some missing (games off unless complete); all 12 were downloaded, so the games are on.

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Albania's three: beach or coast; Ottoman or ancient heritage (Illyrian, Greek, Roman); castle. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py al` (config, parts and facts in
`tools/al_facts.py`; data in `data/al-states.json`, `data/al-parts.json`, `data/al-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps al`: 12 parts, 12 opening their card, names accepted for another part: none, capitals without a dot: none, 12 coats of arms, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
