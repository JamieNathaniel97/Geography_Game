# Algeria – Plan

The brief for Algeria's country map in Gaia Quest ([jobs/overnight_v12.md](jobs/overnight_v12.md)), in the pattern of the other country plans.
Written 2026-12-02 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The **69 wilayas** since the 2025 law (48 until 2019, 58 until 2025; the 11 new ones by the decree's numbers, DZ-59 to DZ-69): 69 parts. English, French and other spellings count (Alger, El Djazaïr; Tipaza, Tipasa). Arabic and Tamazight (Tifinagh) names on the card. `unit`: **"Provinces"**.
- The small coastal wilayas (Algiers, Boumerdès, Tipaza...) tap correctly at every zoom (100%), with the app's adaptive circles where they're small.

## Wiring

`COUNTRY_MAPS.DZA` (Africa); projection: Lambert conformal conic, parallels 24°N and 34°N, centre 3°E. A map credit line: '© OpenStreetMap contributors (ODbL)'.

## Data

- Shapes: OpenStreetMap's 68 wilayas (tools/downloads/dz/osm/admin4.geojson; ODbL, credited); **El Aricha (DZ-63)** isn't mapped as a wilaya yet, so it's made from its two daïras, El Aricha and Sidi Djilali (its 4 communes by the law, per its article), and cut from Tlemcen. Cut to Natural Earth's outline (`CLIP_A3`) and carved (`CARVE`).
- Population: the 2008 census (ONS), Algeria's last: the 48 wilayas of then (via City Population), less the 21 made from them in 2019 and 2025 (their communes' 2008 sums, from their articles; checked: Tamanrasset less In Salah and In Guezzam gives exactly its own article's figure). They add up to 34,080,030; the card says '(2008)'.
- Areas: worked out from the shapes (most articles still give the areas from before the splits).
- **No games 5 and 6** (no wilaya flags).
- Fonts: the Tifinagh subset gained 7 letters and the Arabic one 1.

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Algeria's three: region (the Tell, the High Plateaus, the Sahara, Kabylie); Amazigh area; Roman or ancient ruins. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-02 with the shared builder: `python tools/build_country.py dz` (config, parts and facts in
`tools/dz_facts.py`; data in `data/dz-states.json`, `data/dz-parts.json`, `data/dz-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps dz`: 69 parts, 69 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); Arabic and Tifinagh names checked by eye in the dark theme.
