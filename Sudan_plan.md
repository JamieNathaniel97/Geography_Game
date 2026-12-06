# Sudan – Plan

The brief for Sudan's country map in Gaia Quest ([jobs/overnight_v20.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 18 states (West Kordofan since 2013, Central and East Darfur since 2012): 18 parts. Names in English with the other spellings; Arabic on the cards. `unit`: **"States"**.
- **The Hala'ib Triangle and Abyei are disputed grey, not parts**, drawn as governed: Hala'ib is Egypt's land (Natural Earth; outside OpenStreetMap's states), Abyei is cut out of West Kordofan with the disputes layer's shape (`DISPUTED` `dispute`, `cut`). A tap on either opens its dispute card (tests). Bir Tawil isn't Sudan's.
- The war since 2023: a plain line on Khartoum's, Gezira's and the Darfur states' cards; no areas of control drawn.

## Wiring

`COUNTRY_MAPS.SDN`; projection: transverse Mercator on 30°E; listed in Africa.

## Data

- Shapes: OpenStreetMap's 18 (ODbL, credited on the map); fitted to Natural Earth's outline (`FILL_A3`).
- Population and areas: the Central Bureau of Statistics' projections as listed by state (mostly 2018, from the 2008 census, the last); they add up to 48,016,211.
- **No games 5 and 6.** **Judgement call:** all 18 state emblems are on Commons, but whether they are official isn't confirmed, so the games stay off (the emblems show on the cards).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Sudan's three: ancient Nubian site (Meroë, Jebel Barkal...); the Nile (the Blue, the White or the joined river); gum arabic, cotton or other crop. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py sd` (config, parts and facts in
`tools/sd_facts.py`; data in `data/sd-states.json`, `data/sd-parts.json`, `data/sd-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps sd`: 18 parts, 18 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags in the games, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); taps on the Hala'ib Triangle and Abyei open their dispute cards, and neither is a part.
