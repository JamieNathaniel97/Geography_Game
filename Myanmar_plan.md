# Myanmar – Plan

The brief for Myanmar's country map in Gaia Quest ([jobs/overnight_v16.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 7 regions, 7 states and the Naypyidaw Union Territory: 15 parts, the official ones, with no areas of control drawn (the civil war since the 2021 coup is a plain line on the country card). Bago Region's two halves and the self-administered zones stay inside their parts. Names in English with the other spellings (Irrawaddy, Karen, Arakan, Rangoon); Burmese script on the cards (a new font subset, fonts/gq-myanmar.woff), not in the name games. `unit`: **"States and regions"**.

## Wiring

`COUNTRY_MAPS.MMR`; projection: transverse Mercator on 96°E; listed in Asia.

## Data

- Shapes: OpenStreetMap's 15 (ODbL, credited on the map): the only source with the Naypyidaw Union Territory; fitted to Natural Earth's outline (`FILL_A3`). The high-resolution coast (the detail level is 702 KB, the coast being long and intricate).
- Population: the 2024 census (via Wikidata), held under military rule and partly estimated; they add up to its total, 51,316,756. Areas: the parts' table.
- **Games 5 and 6: the flags (15).** **Judgement call:** the plan expected none, but all 15 states' and regions' flags are on Commons.

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Myanmar's three: pagoda or temple; main ethnic group (Shan, Karen, Rakhine...); lake or river (Inle, the Irrawaddy). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py mm` (config, parts and facts in
`tools/mm_facts.py`; data in `data/mm-states.json`, `data/mm-parts.json`, `data/mm-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps mm`: 15 parts, 15 opening their card, names accepted for another part: none, capitals without a dot: none, 15 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); Yangon Region's card shows its Burmese name with the font.
