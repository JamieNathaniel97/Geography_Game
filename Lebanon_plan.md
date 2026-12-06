# Lebanon – Plan

The brief for Lebanon's country map in Gaia Quest ([jobs/overnight_v26.md](jobs/overnight_v26.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **9 governorates** (Akkar and Baalbek-Hermel, governors since 2014; Keserwan-Jbeil, law of 2017). Names in English with the French and other spellings; Arabic on the cards. `unit`: **"Governorates"**.
- **A circle for Beirut** (22 km²).
- **The Shebaa Farms** (held by Israel, claimed by Lebanon; the UN treats them as Syrian): grey, untappable, drawn as held, opening their dispute card (Natural Earth's disputed area).

## Wiring

`COUNTRY_MAPS.LBN`; projection: transverse Mercator on 35.9°E; listed in Asia.

## Data

- Shapes: geoBoundaries LBN ADM1 (public domain), the 9; fitted to Natural Earth's outline.
- Population: **no census since 1932**. The Ministry of Public Health's estimates for the end of 2017 (via citypopulation.de; the latest by governorate; they count the registered Syrian refugees, not the Palestinian camps); Keserwan-Jbeil is its two districts taken out of Mount Lebanon. They add up to 5,416,225. Areas: measured from the shapes (a judgement call: the published areas predate the new governorates).
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Lebanon's three: ancient site (Baalbek, Byblos, Tyre, Anjar); mountain, cedar or grotto; religious communities (Beirut's and Mount Lebanon's only, where well sourced). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py lb` (config, parts and facts in
`tools/lb_facts.py`; data in `data/lb-states.json`, `data/lb-parts.json`, `data/lb-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps lb`: 9 parts, 9 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, Beirut's circle, Mount Lebanon and Keserwan-Jbeil taps, the Shebaa Farms tap opening their dispute card, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
