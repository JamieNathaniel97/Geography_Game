# Thailand – Plan

The brief for Thailand's country map in Gaia Quest ([jobs/overnight_v7.md](jobs/overnight_v7.md)), in the pattern of the other
country plans. Written 2026-11-29 from the batch file's decisions. **No open questions** (the judgement calls
made while building are marked as such).

## What's on the map

- 76 provinces and Bangkok: 77 parts, with the 6 regions (North, Northeast, Central, East, West, South) as a region filter (the new `groups` option). Local names in Thai script (a new 8 KB Noto Sans Thai subset). `unit`: **"Provinces"**.

## Wiring

`COUNTRY_MAPS.THA` (Asia); projection: transverse Mercator on 101°E.

## Data

- Shapes: Natural Earth's 77, current. Small provinces (Samut Songkhram) tap correctly without circles.
- Population: the Department of Provincial Administration's registration figures for December 2024, from each province's article (the department's site didn't answer); Bangkok, Nonthaburi and Phuket from the same figures rounded to thousands. Sum 65,952,714, within 2,000 of the published (rounded) national total.
- **Games 5 and 6: none: the provincial seals' Commons licences weren't checked (left for later, as Nigeria's were).**

## Learning card

Name, kind, capital, population, area and rank, and the flag where there is one. **More facts (approved by the user):**
the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest point; natural
wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the capital) and
Thailand's three: region; temple (or mosque, in the Muslim south); festival. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-11-29 with the shared builder: `python tools/build_country.py th` (config, parts and facts in
`tools/th_facts.py`; data in `data/th-states.json`, `data/th-parts.json`, `data/th-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps th`: 77 parts, 77 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
