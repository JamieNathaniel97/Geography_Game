# Vietnam – Plan

The brief for Vietnam's country map in Gaia Quest ([jobs/overnight_v7.md](jobs/overnight_v7.md)), in the pattern of the other
country plans. Written 2026-11-29 from the batch file's decisions. **No open questions** (the judgement calls
made while building are marked as such).

## What's on the map

- 34 provinces and centrally-run cities (28 provinces, 6 cities) since the reform of 1 July 2025. Names with and without diacritics accepted (Đắk Lắk / Dak Lak). `unit`: **"Provinces"**.

## Wiring

`COUNTRY_MAPS.VNM` (Asia); projection: transverse Mercator on 106°E.

## Data

- Shapes: Natural Earth's 63 old provinces dissolved into the 34 with `MERGE`, by the merger list of Resolution 202/2025/QH15 (as in '2025 Vietnamese administrative reform'): 11 unchanged, 23 merged, each keeping the name and ISO code of one member. The Paracel and Spratly Islands follow the disputes layer.
- Population: the 2024 estimates given for the 34 new units (via Wikidata: the General Statistics Office's figures for the old provinces summed; Ho Chi Minh City's at the end of 2024); they add up to 99,759,498.
- **Games 5 and 6: none (no provincial flags).**

## Learning card

Name, kind, capital, population, area and rank, and the flag where there is one. **More facts (approved by the user):**
the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest point; natural
wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the capital) and
Vietnam's three: North, Centre or South; famous dish; war or dynasty history site. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-11-29 with the shared builder: `python tools/build_country.py vn` (config, parts and facts in
`tools/vn_facts.py`; data in `data/vn-states.json`, `data/vn-parts.json`, `data/vn-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps vn`: 34 parts, 34 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
