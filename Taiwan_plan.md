# Taiwan – Plan

The brief for Taiwan's country map in Gaia Quest ([jobs/overnight_v18.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 6 special municipalities, 13 counties and 3 provincial cities: 22 parts, as Taiwan governs them (the app already draws Taiwan as a country with its neutral "China and Taiwan" dispute card, and grey on China's map). Names in English with Wade-Giles and Pinyin spellings; Traditional Chinese on the cards. `unit`: **"Counties and cities"**.
- **Kinmen and Lienchiang (Matsu)** have ovals at their real places, inside a window that shows the Fujian coast (decided 2026-12-04); Penghu has an island oval. Hsinchu City and Chiayi City needed no circles.
- The Pratas and Spratly islands Taiwan holds: left off, a line on Kaohsiung's card.

## Wiring

`COUNTRY_MAPS.TWN`; projection: transverse Mercator on 120.5°E; listed in Asia.

## Data

- Shapes: geoBoundaries TWN ADM1 (OpenStreetMap-derived, ODbL, credited on the map). (TWN ADM2, the townships, is CC BY-SA: not used.)
- **Font:** Traditional Chinese in its own family, "GQ TC" (fonts/gq-chinese-tc.woff, from Noto Sans TC; css/app.css `.native-tc`, `.sub-tc`), set by the NEW_MAPS row's new `nativeFont: "tc"`, since the shared Chinese subset draws mainland (Simplified) forms in the same character range.
- Population: the household registers, April 2026 (Changhua's May); they add up to 23,261,591, 953 short of the national register's April total (allowed with `TOTAL_TOL`). Areas: the divisions' table.
- **No games 5 and 6** (20 of 22 flags: Hsinchu City's and Lienchiang's missing; shown on the cards).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Taiwan's three: night market or snack; indigenous people (Amis, Atayal, Paiwan...); mountain, gorge or island. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py tw` (config, parts and facts in
`tools/tw_facts.py`; data in `data/tw-states.json`, `data/tw-parts.json`, `data/tw-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps tw`: 22 parts, 22 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags in the games, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); taps on Kinmen, Matsu (both ends), Penghu and Hsinchu City open their cards; Taipei's card shows 臺北市 with the Traditional Chinese font.
