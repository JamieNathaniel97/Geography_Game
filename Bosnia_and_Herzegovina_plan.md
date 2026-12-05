# Bosnia and Herzegovina – Plan

The brief for Bosnia and Herzegovina's country map in Gaia Quest ([jobs/overnight_v13.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The Federation's 10 cantons, Republika Srpska whole and Brčko District: 12 parts (decided by the user 2026-12-02). Names in Bosnian, Croatian and Serbian, Latin and Cyrillic, the cantons' Croatian 'županija' names and numbers (Canton 10 is also Herzeg-Bosnia or Livno Canton). `unit`: **"Cantons and entities"**.
- **A region filter for the two entities** (`groups` on the card fact `entity`): the Federation of Bosnia and Herzegovina (10 cantons) and Republika Srpska. Brčko District, held by both, is in neither filter (its card says so).
- Republika Srpska's capital in the games is Banja Luka (its government's seat; its constitution names Sarajevo, which the card notes).

## Wiring

`COUNTRY_MAPS.BIH` (Europe); projection: transverse Mercator on 17.8°E.

## Data

- Shapes: geoBoundaries BIH ADM2 (public domain): exactly the 12 parts. The high-resolution coast for Neum's strip.
- Population: the 2013 census, the last (BHAS): the cantons' final figures, Republika Srpska's BHAS figure (1,228,423; its own institute counts 1,170,342) and Brčko's; they add up to the national total, 3,531,159. **Judgement call:** later estimates exist for Republika Srpska (2025) and Brčko but not for the cantons, so one census keeps the parts comparable.
- **No games 5 and 6** (as planned: several cantons' symbols were struck down in court, and Canton 10 has no flag); 11 flags show on the cards.

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Bosnia and Herzegovina's three: entity; Ottoman or Austro-Hungarian heritage; river, waterfall or bridge. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py ba` (config, parts and facts in
`tools/ba_facts.py`; data in `data/ba-states.json`, `data/ba-parts.json`, `data/ba-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps ba`: 12 parts, 12 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags in the games (11 on the cards), tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); the Federation's filter shows its 10 cantons and Republika Srpska's its 1 part (a new check in the maps suite).
