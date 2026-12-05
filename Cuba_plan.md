# Cuba – Plan

The brief for Cuba's country map in Gaia Quest ([jobs/overnight_v10.md](jobs/overnight_v10.md)), in the pattern of the other country plans.
Written 2026-12-02 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- 15 provinces (the 2011 map, with Artemisa and Mayabeque) and the special municipality of Isla de la Juventud: 16 parts. `unit`: **"Provinces"**.
- **Guantánamo Bay** is the disputes layer's (Natural Earth keeps the naval base apart, so it's grey): a tap on it in Learning mode opens its dispute card (US naval base since 1903; Cuba has refused the rent since 1959).

## Wiring

`COUNTRY_MAPS.CUB` (North America); projection: Lambert conformal conic, parallels 20°45′N and 22°45′N (as Cuba's national grids). Cuba is long and thin, so the whole-map view is wide and the island small on a phone, as for Chile turned on its side; zooming works as usual.

## Data

- Shapes: Natural Earth's 16 (current, the 2011 map); the coast and cays from the high-resolution shoreline.
- Population: ONEI's estimates for 31 December 2022, the latest by province (via City Population, saved in tools/downloads/cu/onei/); they add up to 11,089,511. Wikidata had only a few provinces' figures.
- **No games 5 and 6:** the provincial flags aren't official; the 10 provincial coats of arms on Commons show on their cards.

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Cuba's three: music or dance; cigars, sugar or rum; revolution site. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-02 with the shared builder: `python tools/build_country.py cu` (config, parts and facts in
`tools/cu_facts.py`; data in `data/cu-states.json`, `data/cu-parts.json`, `data/cu-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps cu`: 16 parts, 16 opening their card, names accepted for another part: none, capitals without a dot: none, 10 coats of arms (cards only), tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); a tap on Guantánamo Bay opens its dispute card (new check).
