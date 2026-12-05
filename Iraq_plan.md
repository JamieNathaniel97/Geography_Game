# Iraq – Plan

The brief for Iraq's country map in Gaia Quest ([jobs/overnight_v14.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 19 governorates, Halabja included (the 19th since parliament approved it on 14 April 2025, cut from Sulaymaniyah): 19 parts. Names in English with the other transliterations (Ninawa, Salah al-Din, Dohuk); Arabic, and Sorani Kurdish for the Kurdistan Region, on the cards. `unit`: **"Governorates"**.
- **A region filter:** the Kurdistan Region (Erbil, Duhok, Sulaymaniyah, Halabja) and Federal Iraq (the other 15), on the card fact `krd`.
- The territories disputed between Baghdad and the Kurdistan Region (Kirkuk and others): a line on Kirkuk's card, not drawn.

## Wiring

`COUNTRY_MAPS.IRQ` (Asia); projection: Lambert conformal conic, parallels 30°N and 36°N, centre 44°E.

## Data

- Shapes: geoBoundaries IRQ ADM1 (CC0): the 18; Halabja from OpenStreetMap's Halabja District (ODbL, credited on the map), cut out of Sulaymaniyah (a new builder option, `ADD`). The parts are fitted to Natural Earth's outline of Iraq (another new option, `FILL_A3`), since geoBoundaries' borders left white slivers against the grey neighbours.
- Population: the 2024 census (Central Statistical Organization), from the governorates' articles; they add up to the national total, 46,118,793. Areas: the governorates' articles (Sulaymaniyah's less Halabja's).
- **No games 5 and 6** (the governorates have no flags).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Iraq's three: ancient site (Babylon, Ur, Nineveh...); river (the Tigris or Euphrates) or the marshes; Kurdistan Region or not. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py iq` (config, parts and facts in
`tools/iq_facts.py`; data in `data/iq-states.json`, `data/iq-parts.json`, `data/iq-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps iq`: 19 parts, 19 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); the Kurdistan Region's filter shows its 4 governorates and Federal Iraq's its 15.
