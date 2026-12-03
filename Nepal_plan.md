# Nepal – Plan

The brief for Nepal's country map in Gaia Quest ([jobs/overnight_v11.md](jobs/overnight_v11.md)), in the pattern of the other country plans.
Written 2026-12-02 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- 7 provinces with their current names (Koshi, Madhesh, Bagmati, Gandaki, Lumbini, Karnali, Sudurpashchim); the old 'Province No. 1' to '7' also count. Nepali names in Devanagari on the card. `unit`: **"Provinces"**.
- **Kalapani** (with Lipulekh and Limpiyadhura: India governs them, Nepal claims them) is India's grey with the disputes layer's dotted outline, and a tap on it opens its dispute card.

## Wiring

`COUNTRY_MAPS.NPL` (Asia); projection: transverse Mercator on 84°E (as MUTM). A map credit line for geoBoundaries (Survey Department of Nepal, CC BY 3.0 IGO).

## Data

- Shapes: geoBoundaries NPL ADM1 (Survey Department of Nepal, 2020; Natural Earth has the 14 old zones). Its outline is Nepal's official 2020 map, which includes Kalapani: the parts are cut to Natural Earth's outline of Nepal (`CLIP_A3`, a new builder option), so the claimed area isn't drawn as Sudurpashchim.
- Population: the 2021 census (National Statistics Office, via Wikidata); they add up to 29,164,578.
- **No games 5 and 6** (some provinces have adopted flags, none on Wikidata or Commons as a set).
- Fonts: the Devanagari subset gained 2 letters.

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Nepal's three: Himalayan peak; main ethnic group; temple or stupa. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-02 with the shared builder: `python tools/build_country.py np` (config, parts and facts in
`tools/np_facts.py`; data in `data/np-states.json`, `data/np-parts.json`, `data/np-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps np`: 7 parts, 7 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); a tap on Kalapani opens its dispute card (new check); Devanagari checked by eye in the dark theme.
