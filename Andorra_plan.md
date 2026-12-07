# Andorra – Plan

The brief for Andorra's country map in Gaia Quest ([jobs/overnight_v29.md](jobs/overnight_v29.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **7 parishes.** Catalan names, with and without accents, and the Spanish and French forms. `unit`: **"Parishes"**.
- **No games 5 and 6**: 6 of the 7 parish coats of arms are on Commons (shown on their cards); the only drawing of Andorra la Vella's ("Emblem of Andorra la Vella", Wikidata's choice) is **CC BY-SA 4.0**, which needs the user's approval.

## Wiring

`COUNTRY_MAPS.AND`; projection: transverse Mercator on 1.57°E; listed in Europe.

## Data

- Shapes: Natural Earth's 7 (public domain; geoBoundaries' AND ADM1 agrees). Landlocked.
- Population: the Department of Statistics, **31 December 2025** (via citypopulation.de); they add up to 89,058, the national total. Areas: the same source.

## Learning card

Name, kind, capital, population, area, rank and coat of arms (6 of 7). **More facts (approved by the user):** the 17 shared ones and Andorra's three: ski area or mountain (Grandvalira, Vallnord, Ordino-Arcalís); church or historic house (Casa de la Vall, Meritxell, Casa d'Areny-Plandolit); shopping or tourism. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py ad` (config, parts and facts in
`tools/ad_facts.py`; data in `data/ad-states.json`, `data/ad-parts.json`, `data/ad-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps ad`: 7 parts, 7 opening their card, names accepted for another part: none, capitals without a dot: none, 6 coats of arms on cards, Andorra la Vella, Escaldes-Engordany and Canillo taps, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
