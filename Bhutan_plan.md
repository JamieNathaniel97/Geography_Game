# Bhutan – Plan

The brief for Bhutan's country map in Gaia Quest ([jobs/overnight_v27.md](jobs/overnight_v27.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **20 districts (dzongkhags).** Names in English with the older spellings; **Dzongkha** (Tibetan script) on the cards (Noto Serif Tibetan, new: fonts/gq-tibetan.woff, 48 KB; kept, as it renders). `unit`: **"Districts"**.
- **Doklam** and the north-western valleys: governed by Bhutan and claimed by China on the app's disputes layer and in Natural Earth, so they stay in Haa and Gasa; a tap there adds the dispute to the district's card. (A judgement call: the batch file said Doklam was held by China, but the app's own dispute card says Bhutan governs it; not grey.)

## Wiring

`COUNTRY_MAPS.BTN`; projection: transverse Mercator on 90.4°E; listed in Asia.

## Data

- Shapes: Natural Earth's 20 (public domain; geoBoundaries' BTN ADM1 agrees). Landlocked: lakes only.
- Population: the National Statistics Bureau, **the 2017 census** (the latest by district; via citypopulation.de and Wikidata, which agree); they add up to 727,145. Areas: measured from the shapes.
- **No games 5 and 6** (no flags).

## Learning card

Name, kind, capital, population, area and rank. **More facts (approved by the user):** the 17 shared ones and Bhutan's three: dzong or monastery (Paro Taktsang, Punakha, Trongsa); festival (the tshechus); mountain, valley or wildlife (Phobjikha's cranes, Gangkhar Puensum, golden langurs). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py bt` (config, parts and facts in
`tools/bt_facts.py`; data in `data/bt-states.json`, `data/bt-parts.json`, `data/bt-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps bt`: 20 parts, 20 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, Thimphu, Paro and Gasa taps, a tap on Doklam opening Haa's card with the dispute, Thimphu's Dzongkha name in the font and readable in light and dark, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes).
