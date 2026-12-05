# Kazakhstan – Plan

The brief for Kazakhstan's country map in Gaia Quest ([jobs/overnight_v11.md](jobs/overnight_v11.md)), in the pattern of the other country plans.
Written 2026-12-02 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- 17 regions (the 2022 map, with Abai, Jetisu and Ulytau) and the 3 cities of republican significance (Astana, Almaty, Shymkent): 20 parts. Names in Latin (both spellings: Aktobe and Aqtöbe...) and Kazakh Cyrillic count; Kazakh names on the card. Almaty city and Almaty Region never count for each other. `unit`: **"Regions"**.
- The 3 cities tap correctly at every zoom (100%), with the app's adaptive circles where they're small.
- Baikonur (leased to Russia) is the disputes layer's ring inside Kyzylorda Region, with its card; Kyzylorda's card mentions the cosmodrome.

## Wiring

`COUNTRY_MAPS.KAZ` (Asia); projection: Lambert conformal conic, parallels 45°N and 51°N, centre 67°E. A map credit line: '© OpenStreetMap contributors (ODbL)'. Kazakhstan is wide: at first the map shows it across the phone, small; zooming works as usual.

## Data

- Shapes: OpenStreetMap's regions (tools/downloads/kz/osm/admin4.geojson; ODbL, credited), the only source with the 2022 regions. Two new builder options: `CARVE` (OpenStreetMap's Akmola, Almaty and Turkistan regions overlap their cities, which the cleaning would otherwise swallow) and `CLIP_A3` (cut to Natural Earth's outline: OpenStreetMap's run out into the Caspian).
- Population: the Bureau of National Statistics' estimates for 1 January 2026 (via City Population, saved in tools/downloads/kz/stat/); they add up to 20,499,822.
- **No games 5 and 6** (the regions have emblems, not flags; 6 flags and 18 emblems on Commons).
- Fonts: the Cyrillic subset gained the 9 Kazakh letters (ә ғ қ ң ө ұ ү һ і).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Kazakhstan's three: steppe, desert or mountains; mineral resource; nomadic heritage or space site. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-02 with the shared builder: `python tools/build_country.py kz` (config, parts and facts in
`tools/kz_facts.py`; data in `data/kz-states.json`, `data/kz-parts.json`, `data/kz-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps kz`: 20 parts, 20 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); Kazakh Cyrillic checked by eye in the dark theme.
