# Georgia – Plan

The brief for Georgia's country map in Gaia Quest ([jobs/overnight_v14.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 9 regions (mkhare), Adjara and Tbilisi: 11 parts. Names in English and the transliterations (Ajaria, Mingrelia...); the Georgian script on the cards (a new font subset, fonts/gq-georgian.woff), not in the name games. `unit`: **"Regions"**.
- **Abkhazia and South Ossetia are disputed grey, not parts** (decided 2026-12-02): grey and untappable as parts, their edges dotted and labelled, and a tap on either in Learning mode opens its dispute card from the disputes layer.

## Wiring

`COUNTRY_MAPS.GEO`; projection: transverse Mercator on 43.5°E; listed in Europe and Asia (as Turkey).

## Data

- Shapes: Natural Earth's regions (Abkhazia's row left off); the two grey areas are the disputes layer's own shapes (a new builder option: DISPUTED `dispute`, with `cut`: the regions are cut round them, since Natural Earth doesn't list South Ossetia). The high-resolution coast for the Black Sea.
- Population: Geostat, the 2024 census (via Wikidata), without Abkhazia and South Ossetia: 3,929,581. **Judgement call:** Kvemo Kartli's census figure wasn't in the downloads, so it is the national total less the other ten (441,630).
- **No games 5 and 6** (the regions have no flags; Adjara's and Tbilisi's show on their cards).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Georgia's three: wine region or grape; monastery or church; mountains (the Caucasus, Svaneti, Kazbegi). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py ge` (config, parts and facts in
`tools/ge_facts.py`; data in `data/ge-states.json`, `data/ge-parts.json`, `data/ge-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps ge`: 11 parts, 11 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags in the games, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); taps on Abkhazia and South Ossetia open their dispute cards and neither is a part; Tbilisi's card shows its Georgian name with the font.
