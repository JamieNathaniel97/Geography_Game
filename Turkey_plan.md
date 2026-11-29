# Turkey – Plan

The brief for Turkey's country map in Gaia Quest ([jobs/overnight_v6.md](jobs/overnight_v6.md)), in the pattern of the other
country plans. Written 2026-11-29 from the batch file's decisions. **No open questions** (the judgement calls
made while building are marked as such).

## What's on the map

- 81 provinces (iller), with the 7 geographic regions (Marmara, Aegean, Mediterranean, Central Anatolia, Black Sea, Eastern Anatolia, Southeastern Anatolia) as a region filter on the country page. Names with and without Turkish letters accepted (Şanlıurfa / Sanliurfa, Urfa). Listed under Europe and Asia. `unit`: **"Provinces"**.

## Wiring

`COUNTRY_MAPS.TUR` (Europe and Asia); projection: Lambert conformal conic on 35°E (parallels 37° and 41°N).

## Data

- Shapes: Natural Earth's 81 provinces, current.
- Population: TurkStat, the address-based register on 31 December 2024, via Eurostat (NUTS 3, dated 1 January 2025); they add up to the national total, 85,664,944.
- **Games 5 and 6: none (the provinces have logos, not flags or arms).**

## Learning card

Name, kind, capital, population, area and rank, and the flag where there is one. **More facts (approved by the user):**
the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest point; natural
wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the capital) and
Turkey's three: geographic region; ancient civilisation; kebab or sweet. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-11-29 with the shared builder: `python tools/build_country.py tr` (config, parts and facts in
`tools/tr_facts.py`; data in `data/tr-states.json`, `data/tr-parts.json`, `data/tr-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps tr`: 81 parts, 81 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
