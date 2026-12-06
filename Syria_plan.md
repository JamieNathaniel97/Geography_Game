# Syria – Plan

The brief for Syria's country map in Gaia Quest ([jobs/overnight_v26.md](jobs/overnight_v26.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **14 governorates.** Names in English with the other spellings; Arabic on the cards. `unit`: **"Governorates"**.
- **A circle for Damascus** (105 km²).
- **The Golan Heights** (held by Israel since 1967, annexed 1981): grey, untappable, drawn as held, opening their dispute card (Natural Earth's disputed area, cut out of Quneitra).
- The fall of the Assad government (December 2024): a plain line on Damascus's card, no areas of control drawn. Hatay: not mentioned (a judgement call: the batch file says "at most").

## Wiring

`COUNTRY_MAPS.SYR`; projection: transverse Mercator on 38.5°E; listed in Asia.

## Data

- Shapes: geoBoundaries SYR ADM1 (CC BY, credited), the 14; fitted to Natural Earth's outline.
- Population: the Central Bureau of Statistics' **estimates for mid-2021** (via citypopulation.de; **no census since 2004**, and the figures since 2011 are uncertain); they add up to 22,922,000 (the national total, 22,923,000, differs by rounding). Areas: the same source (Quneitra without the Golan).
- Quneitra's seat: Quneitra, with a note that it's in ruins and the offices are at Madinat al-Baath.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Syria's three: ancient or Crusader site (Palmyra, the Krak des Chevaliers, Bosra, the Dead Cities); river or mountain; souk, craft or food (Aleppo soap, Damascus brocade). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py sy` (config, parts and facts in
`tools/sy_facts.py`; data in `data/sy-states.json`, `data/sy-parts.json`, `data/sy-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps sy`: 14 parts, 14 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, Damascus's circle, Rif Dimashq, Quneitra and Aleppo taps, the Golan tap opening its dispute card, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
