# Vanuatu – Plan

The brief for Vanuatu's country map in Gaia Quest ([jobs/overnight_v32.md](jobs/overnight_v32.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **6 provinces** (named from their islands' initials). English names with the French. `unit`: **"Provinces"**.
- **Games 5 and 6 use the 6 province flags** (all on Commons).
- **Matthew and Hunter islands** (held by New Caledonia, claimed by Vanuatu): the window reaches them, and the disputes layer draws them with their card.

## Wiring

`COUNTRY_MAPS.VUT`; projection: transverse Mercator on 168.5°E; listed in Oceania.

## Data

- Shapes: Natural Earth's 6 (public domain; geoBoundaries' VUT ADM1 agrees).
- Population: the Vanuatu National Statistics Office, **the 2020 census** (via citypopulation.de); they add up to 300,021 (the census total, 300,019, differs by 2 on the source page). Areas: measured from the shapes.
- Flags: Wikimedia Commons.

## Learning card

Name, kind, capital, population, area, rank and flag. **More facts (approved by the user):** the 17 shared ones and Vanuatu's three: volcano (Yasur, Ambrym, Manaro Voui); custom or ceremony (the Pentecost land dive, kastom villages, water music); beach, reef or dive site (the Coolidge wreck, Million Dollar Point). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py vu` (config, parts and facts in
`tools/vu_facts.py`; data in `data/vu-states.json`, `data/vu-parts.json`, `data/vu-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps vu`: 6 parts, 6 opening their card, names accepted for another part: none, capitals without a dot: none, 6 flags loading, Shefa, Tafea, Sanma and Torba taps, Matthew and Hunter opening their dispute card, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
