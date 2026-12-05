# Serbia – Plan

The brief for Serbia's country map in Gaia Quest ([jobs/overnight_v9.md](jobs/overnight_v9.md)), in the pattern of the other country plans.
Written 2026-12-02 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- 24 districts (okruzi) outside Kosovo and the City of Belgrade: 25 parts. Names in Latin and Cyrillic (Nišavski okrug, Нишавски округ), with and without 'District'. `unit`: **"Districts"**.
- **Kosovo is disputed grey, not a part:** grey and untappable as a part, its edges dotted, and a tap on it in Learning mode opens its dispute card (who governs it, who claims it, since 2008, how many recognise it). Serbia's 5 districts in Kosovo are left out.

## Wiring

`COUNTRY_MAPS.SRB` (Europe); projection: transverse Mercator on 21°E. NEW_MAPS row option `disputes: { XKX: "T-KOS" }` (new): a whole-country dispute from data/disputes.json, normally only on Kosovo's own card, is drawn and tappable on this map, shaped as its grey area.

## Data

- Shapes: Natural Earth's 24 districts and Belgrade (it keeps Kosovo as its own country, so Kosovo is grey context; nothing to cut).
- Population: Statistical Office of the Republic of Serbia, 1 January 2025, via Eurostat (NUTS 3); they add up to Serbia's total **without Kosovo**, 6,567,783 (the card says so).
- **No games 5 and 6** (the districts have no official flags or arms).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Serbia's three: historic region; monastery; Danube or river site. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-02 with the shared builder: `python tools/build_country.py rs` (config, parts and facts in
`tools/rs_facts.py`; data in `data/rs-states.json`, `data/rs-parts.json`, `data/rs-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps rs`: 25 parts, 25 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); a tap on Kosovo opens its dispute card, and Kosovo isn't one of the parts (a new check in the maps suite).
