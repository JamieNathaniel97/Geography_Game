# Bahrain – Plan

The brief for Bahrain's country map in Gaia Quest ([jobs/overnight_v29.md](jobs/overnight_v29.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **4 governorates** (since 2014). Names in English; Arabic on the cards. `unit`: **"Governorates"**.
- **The Hawar islands** (the ICJ ruled for Bahrain, 2001): an oval in the Southern governorate.
- **Games 5 and 6 use the 4 governorate flags** (all on Commons, as in the articles' infoboxes; the batch file expected none: a judgement call).
- The Northern and Southern governorates have no seat in the sources: they sit out the capitals games.

## Wiring

`COUNTRY_MAPS.BHR`; projection: transverse Mercator on 50.55°E; listed in Asia.

## Data

- Shapes: geoBoundaries BHR ADM1 (from OpenStreetMap: ODbL, credited), the 4; fitted to Natural Earth's outline (Natural Earth has the 5 old ones).
- Population: the Information & eGovernment Authority's **estimates for 31 December 2024** (via citypopulation.de; newer than the 2020 census); they add up to 1,594,654, the national total. Areas: the same source.

## Learning card

Name, kind, capital, population, area, rank and flag. **More facts (approved by the user):** the 17 shared ones and Bahrain's three: fort or ancient site (Qal'at al-Bahrain, the Dilmun mounds, Arad Fort); pearling or oil (the Pearling Path, Jebel Dukhan's first well); landmark (the World Trade Center, the Grand Prix circuit, the Tree of Life). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py bh` (config, parts and facts in
`tools/bh_facts.py`; data in `data/bh-states.json`, `data/bh-parts.json`, `data/bh-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps bh`: 4 parts, 4 opening their card, names accepted for another part: none, 4 flags loading, the Hawar oval, Capital, Muharraq and Northern taps, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
