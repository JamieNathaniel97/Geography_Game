# Liechtenstein – Plan

The brief for Liechtenstein's country map in Gaia Quest ([jobs/overnight_v29.md](jobs/overnight_v29.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **11 municipalities**, with the **Oberland** (6) and **Unterland** (5) as region filters. German names. `unit`: **"Municipalities"**.
- **Games 5 and 6 use the 11 municipal coats of arms** (all on Commons).

## Wiring

`COUNTRY_MAPS.LIE`; projection: transverse Mercator on 9.55°E; listed in Europe.

## Data

- Shapes: Natural Earth's 11 (public domain; geoBoundaries' LIE ADM1 agrees). Landlocked.
- Population: the Office of Statistics, **31 December 2025** (preliminary; via citypopulation.de); they add up to 41,237, the national total. Areas: measured from the shapes.
- Coats of arms: Wikimedia Commons.

## Learning card

Name, kind, capital, population, area, rank and coat of arms. **More facts (approved by the user):** the 17 shared ones and Liechtenstein's three: castle (Vaduz, Gutenberg, Schellenberg); Oberland or Unterland; industry or finance (Hilti, LGT, Ivoclar). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py li` (config, parts and facts in
`tools/li_facts.py`; data in `data/li-states.json`, `data/li-parts.json`, `data/li-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps li`: 11 parts, 11 opening their card, names accepted for another part: none, capitals without a dot: none, 11 coats of arms loading, Vaduz, Schellenberg and Planken taps, the region filters (6 and 5), tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
