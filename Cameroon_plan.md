# Cameroon – Plan

The brief for Cameroon's country map in Gaia Quest ([jobs/overnight_v17.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 10 regions: 10 parts. Names in English and French, with and without accents. `unit`: **"Regions"**.
- The Anglophone crisis (North-West and South-West, since 2016): a plain line on those two cards. Bakassi (Cameroon's since the 2008 ICJ ruling): a line on South-West's card, nothing drawn.

## Wiring

`COUNTRY_MAPS.CMR`; projection: transverse Mercator on 12.5°E; listed in Africa.

## Data

- Shapes: Natural Earth's 10 (current). The high-resolution coast.
- Population: **judgement call:** the downloads' figures were from 2007 (Wikidata) or didn't add up (the list article's 2022 estimates come to 21.2 million), so the National Institute of Statistics' official projections for 1 January 2025 (from the 2005 census) were looked up at build time on citypopulation.de; they add up to 29,442,300. Areas: the same table.
- **No games 5 and 6** (the regions have no flags).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Cameroon's three: Anglophone or Francophone; main ethnic group; traditional kingdom or chiefdom (the Bamoun sultanate, the Lamidat of Ngaoundéré...). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py cm` (config, parts and facts in
`tools/cm_facts.py`; data in `data/cm-states.json`, `data/cm-parts.json`, `data/cm-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps cm`: 10 parts, 10 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
