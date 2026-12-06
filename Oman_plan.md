# Oman – Plan

The brief for Oman's country map in Gaia Quest ([jobs/overnight_v14.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 11 governorates (muhafazat): 11 parts. Names in English with the other transliterations (Batinah, Dakhiliyah, Dhahirah, Sharqiyah); Arabic on the cards. `unit`: **"Governorates"**.
- Musandam and its Madha exclave are drawn where they are (the map reaches them), with no inset.

## Wiring

`COUNTRY_MAPS.OMN` (Asia); projection: transverse Mercator on 56.5°E.

## Data

- Shapes: Natural Earth's 11 (current; two of its codes are the pre-2011 ones, fixed with `NE_FIX`). The high-resolution coast.
- Population: the 2020 census (NCSI, via Wikidata); they add up to the national total, 4,471,148. **Judgement call:** the areas are measured from the map's shapes, since the published table's don't add up.
- **No games 5 and 6** (the governorates have no flags).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Oman's three: fort; frankincense or dhow heritage; wadi or mountain. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py om` (config, parts and facts in
`tools/om_facts.py`; data in `data/om-states.json`, `data/om-parts.json`, `data/om-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps om`: 11 parts, 11 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
