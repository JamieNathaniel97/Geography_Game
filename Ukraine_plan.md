# Ukraine – Plan

The brief for Ukraine's country map in Gaia Quest ([jobs/overnight_v6.md](jobs/overnight_v6.md)), in the pattern of the other
country plans. Written 2026-11-29 from the batch file's decisions. **No open questions** (the judgement calls
made while building are marked as such).

## What's on the map

- 24 oblasts, Kyiv, the Autonomous Republic of Crimea and Sevastopol: 27 parts, in the internationally recognised borders. Ukrainian spellings shown (Kyiv, Kharkiv, Odesa); the Russian-derived English forms accepted (Kiev, Kharkov, Odessa). `unit`: **"Regions"**.

## Wiring

`COUNTRY_MAPS.UKR` (Europe); projection: Lambert conformal conic on 31°E (parallels 46° and 51°N).

## Data

- Shapes: Natural Earth's 24 oblasts and Kyiv, plus Crimea and Sevastopol, which Natural Earth files under Russia: taken by their ISO codes with a new `EXTRA_ISO` builder option, so no OpenStreetMap (ODbL) data or credit was needed. The occupied areas are dotted from the world disputes layer (Crimea, and the 2014 lines in Donetsk and Luhansk), and tapping in them adds the dispute to the part's card.
- Population: State Statistics Service of Ukraine, 1 January 2022 (its last estimate before the full-scale invasion) for the 24 oblasts and Kyiv (41,167,335); Crimea (2,033,700) and Sevastopol (379,500) from the 2001 Ukrainian census, shown with that year. Total 43,580,535.
- **Games 5 and 6: the official flags (27).**

## Learning card

Name, kind, capital, population, area and rank, and the flag where there is one. **More facts (approved by the user):**
the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest point; natural
wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the capital) and
Ukraine's three: historic region; occupied or not; famous dish. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-11-29 with the shared builder: `python tools/build_country.py ua` (config, parts and facts in
`tools/ua_facts.py`; data in `data/ua-states.json`, `data/ua-parts.json`, `data/ua-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps ua`: 27 parts, 27 opening their card, names accepted for another part: none, capitals without a dot: none, 27 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
