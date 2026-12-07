# Tajikistan – Plan

The brief for Tajikistan's country map in Gaia Quest ([jobs/overnight_v27.md](jobs/overnight_v27.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **5 units**: Sughd and Khatlon regions, the Gorno-Badakhshan Autonomous Region, **Dushanbe** (a circle) and **the Districts of Republican Subordination** (governed from Dushanbe; Natural Earth's "Tadzhikistan Territories"). Names in English with the other spellings; **Tajik (Cyrillic)** on the cards (ғ ӣ қ ӯ ҳ ҷ added to the Cyrillic subset). `unit`: **"Regions"**.
- **The Vorukh enclave** inside Kyrgyzstan: part of Sughd, drawn (Kyrgyzstan's map shows it as Tajikistan's, checked).
- Dushanbe and the Districts share a seat: one question in the capitals games.

## Wiring

`COUNTRY_MAPS.TJK`; projection: transverse Mercator on 71°E; listed in Asia.

## Data

- Shapes: Natural Earth's 5 (public domain; geoBoundaries' TJK ADM1 agrees). Natural Earth's Dushanbe is the city before its 2020 enlargement (a judgement call: kept). Landlocked: lakes only.
- Population: the State Statistical Committee's **estimates for 1 January 2024** (via citypopulation.de; newer than the 2020 census); they add up to 10,288,300. Areas: measured from the shapes.
- **No games 5 and 6** (no flags; one coat of arms on Commons).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Tajikistan's three: mountain, lake or road (the Pamirs, Iskanderkul, the Pamir Highway); main group (Tajik, Pamiri, Uzbek); river or dam (the Vakhsh, Rogun, Nurek). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py tj` (config, parts and facts in
`tools/tj_facts.py`; data in `data/tj-states.json`, `data/tj-parts.json`, `data/tj-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps tj`: 5 parts, 5 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, Dushanbe's circle, Vorukh (Sughd), Gorno-Badakhshan and the Districts taps, Gorno-Badakhshan's Tajik name in the font and readable in light and dark, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
