# Morocco – Plan

The brief for Morocco's country map in Gaia Quest ([jobs/overnight_v8.md](jobs/overnight_v8.md)), in the pattern of the other
country plans. Written 2026-11-29 from the batch file's decisions. **No open questions** (the judgement calls
made while building are marked as such).

## What's on the map

- 11 parts: Morocco's 12 regions cut at the internationally recognised border with Western Sahara (27°40'N). Dakhla-Oued Ed-Dahab (wholly in Western Sahara) is left out; Laâyoune-Sakia El Hamra keeps only its part north of the border (round Tarfaya, 7,774 km²); Guelmim-Oued Noun loses a small part south of it. Local names in Arabic and Tamazight (Tifinagh, from Wikidata; a new 14 KB Noto Sans Tifinagh subset). `unit`: **"Regions"**.

## Wiring

`COUNTRY_MAPS.MAR` (Africa); projection: Lambert conformal conic on 7°W (parallels 26° and 34°N).

## Data

- Shapes: geoBoundaries' ADM1 (the 12 regions of 2015; OpenStreetMap-derived, ODbL, '© OpenStreetMap contributors' on the map) with new builder options SHAPES skip and CUT. **Western Sahara**: disputed grey and untappable as a part, in Natural Earth's two areas (both named 'W. Sahara'): the Moroccan-controlled area west of the berm (light grey) and the Sahrawi-controlled zone east of it (darker grey, a new `shade` option and a darker grey in js/mapview.js); the berm and the territory's edges dotted; each opens its own dispute card.
- Population: the 2024 census (HCP, via Wikidata): the 10 whole regions plus Tarfaya province (16,228) for the Laâyoune part; 36,173,565 of Morocco's 36,828,330 (the rest is in Western Sahara).
- **Games 5 and 6: none (the regions have no official flags).**

## Learning card

Name, kind, capital, population, area and rank, and the flag where there is one. **More facts (approved by the user):**
the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest point; natural
wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the capital) and
Morocco's three: Amazigh area; medina or kasbah; famous dish. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-11-29 with the shared builder: `python tools/build_country.py ma` (config, parts and facts in
`tools/ma_facts.py`; data in `data/ma-states.json`, `data/ma-parts.json`, `data/ma-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps ma`: 11 parts, 11 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
