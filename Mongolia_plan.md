# Mongolia – Plan

The brief for Mongolia's country map in Gaia Quest ([jobs/overnight_v16.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 21 provinces (aimags) and Ulaanbaatar: 22 parts. Names in English, the other transliterations (Hövsgöl, Övörhangay) and Mongolian Cyrillic (the traditional script is left out: it runs top to bottom). `unit`: **"Provinces"**.

## Wiring

`COUNTRY_MAPS.MNG`; projection: Lambert conformal conic, parallels 42°N and 50°N, centre 103°E; listed in Asia.

## Data

- Shapes: Natural Earth's 22 (current). Landlocked: the lakes from the high-resolution shoreline.
- Population and areas: the National Statistics Office, the 2020 census; they add up to the national total, 3,296,866.
- **Games 5 and 6: the provinces' coats of arms (22, as planned; the flags are complete too).**

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Mongolia's three: nomadic life or the ger; desert or steppe (the Gobi...); Naadam sport (wrestling, horse racing, archery). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py mn` (config, parts and facts in
`tools/mn_facts.py`; data in `data/mn-states.json`, `data/mn-parts.json`, `data/mn-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps mn`: 22 parts, 22 opening their card, names accepted for another part: none, capitals without a dot: none, 22 coats of arms, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); a tap on Ulaanbaatar opens its card, and the card shows Улаанбаатар with the font.
