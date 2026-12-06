# Afghanistan – Plan

The brief for Afghanistan's country map in Gaia Quest ([jobs/overnight_v18.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 34 provinces (unchanged since 2004): 34 parts. Names in English with the other spellings (Hilmand, Hirat, Jawzjan); Pashto (Arabic script) on the cards. `unit`: **"Provinces"**.
- The Taliban have governed since 2021: a plain line on the country card. The Durand Line with Pakistan: on the card, not drawn.

## Wiring

`COUNTRY_MAPS.AFG`; projection: Lambert conformal conic, parallels 31°N and 37°N, centre 66.5°E; listed in Asia.

## Data

- Shapes: Natural Earth's 34 (current). **Judgement call:** it files Panjshir under Parwan's code and Daykundi under Uruzgan's (told apart by place: `NE_FIX`), and its codes for Paktia and Paktika are the wrong way round against the names (the shapes are right), so the parts are named by place; taps on Panjshir, Daykundi and Paktia check it.
- Population and areas: the NSIA's estimates for 2024; they add up to 34,195,527.
- **No games 5 and 6** (the provinces have no flags).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Afghanistan's three: main ethnic group (Pashtun, Tajik, Hazara, Uzbek...); ancient or Silk Road site; mountain range or pass (the Hindu Kush, the Salang, the Khyber...). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py af` (config, parts and facts in
`tools/af_facts.py`; data in `data/af-states.json`, `data/af-parts.json`, `data/af-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps af`: 34 parts, 34 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); taps on Panjshir, Daykundi and Paktia open their own cards.
