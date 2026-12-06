# Sierra Leone – Plan

The brief for Sierra Leone's country map in Gaia Quest ([jobs/overnight_v22.md](jobs/overnight_v22.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **16 districts** (the plan's default): the districts since 2017, Karene and Falaba among them, with the Western Area's two (Rural and Urban), and **the 5 provinces as a region filter** (Eastern, Northern, North West, Southern, Western Area). Names in English. `unit`: **"Districts"**.
- Western Area Urban (Freetown) needed no circle (a tap test). The civil war and the diamonds: on the cards where they belong (Kailahun, Kono, Kenema).

## Wiring

`COUNTRY_MAPS.SLE`; projection: transverse Mercator on 11.8°W; listed in Africa.

## Data

- Shapes: `tools/sl_districts.py` makes one file of the 16: OpenStreetMap's 15 districts (ODbL, credited), with **Falaba cut out of Koinadugu** from geoBoundaries' chiefdoms of 2016 (CC BY 4.0, credited): its five whole chiefdoms (Dembelia-Sinkunia, Folosaba-Dembelia, Mongo, Neya, Sulima). **Judgement call:** Falaba also took two newer chiefdoms carved out of Nieni and Sengbe, which no source draws, so it's drawn at about 5,550 km² of its 7,423 (the cards give the official areas). Fitted to Natural Earth's outline (`FILL_A3`).
- Population: Statistics Sierra Leone, **the 2021 mid-term census** by district (via citypopulation.de, on the 2017 boundaries); they add up to 7,548,702. The results were disputed and differ markedly from 2015's in places (Western Area Urban: 1,055,964 in 2015, 609,174 in 2021). Areas: the districts table in "Districts of Sierra Leone".
- Falaba's capital, Bendugu, placed in Mongo chiefdom (its Wikipedia coordinates, unsourced, fall outside the district).
- **No games 5 and 6** (the districts have no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Sierra Leone's three: beach, island or peninsula (Lumley, the peninsula's beaches, Sherbro); main ethnic group (Temne, Mende, Limba...); diamonds or other mining. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py sl` (config, parts and facts in
`tools/sl_facts.py`; data in `data/sl-states.json`, `data/sl-parts.json`, `data/sl-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps sl`: 16 parts, 16 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); taps on Western Area Urban, Western Area Rural and Falaba open their cards; the province filters show 3, 4, 3, 4 and 2 districts.
