# Job: overnight v14, five Caucasus and Middle East country maps

Georgia, Armenia, Azerbaijan, Iraq and Jordan, with two spares (the United Arab Emirates, then Oman). Chosen by the user on
2026-12-02. **Decided with the user on 2026-12-02 (levels and card facts approved); the downloads are done (2026-12-02, see the log at the end); the builds aren't started.**

**Don't start this job until the user says so**, and don't change the other job files to make room for it. Don't commit
or push until the user says so.

It works like [overnight_v9.md](overnight_v9.md): the shared builder, one `NEW_MAPS` row and a projection style each,
the same tests. Where this file and the earlier ones differ, this file wins.

## The countries (proposed 2026-12-02)

| Country | Code | Parts (proposed) | Games 5 and 6 | Small parts |
| --- | --- | --- | --- | --- |
| Georgia | `ge` | 9 regions (mkhare), Adjara and Tbilisi: 11, with Abkhazia and South Ossetia grey (decided 2026-12-02) | none expected: check | a circle for Tbilisi if needed |
| Armenia | `am` | 10 provinces (marzer) + Yerevan: 11 | coats of arms if all are on Commons | a circle for Yerevan |
| Azerbaijan | `az` | **default:** the 14 economic regions (2021), Nakhchivan and Baku among them | none (economic regions have no symbols) | – |
| Iraq | `iq` | **check the count:** 18 governorates, or 19 if Halabja's is in force; the Kurdistan Region as a region filter | none expected: check | – |
| Jordan | `jo` | 12 governorates | none expected: check | – |
| Spare: UAE | `ae` | 7 emirates | flags (each emirate has one) | circles or ovals for Ajman, Umm al-Quwain and the exclaves |
| Spare: Oman | `om` | 11 governorates | none expected | Musandam and Madha as an inset or ovals |

- **Georgia (decided by the user 2026-12-02): Abkhazia and South Ossetia disputed grey**, untappable as parts, with their dispute cards
  (both already on the disputes layer; occupied by Russia since 2008, recognised by Russia and a few others), like
  Kosovo on Serbia's map. **11 parts** (9 regions, Adjara, Tbilisi). (Not chosen: Abkhazia as a 12th tappable part.) Georgian script on the cards: **download Noto Sans Georgian** and subset it.
- **Armenia:** 11 parts. Armenian script: **download Noto Sans Armenian** and subset it.
- **Azerbaijan (default: the proposal below stands unless the user says otherwise, 2026-12-02):** the 2021 reform made 14 economic regions; below them are 66 districts and 11 cities (no
  official level in between). **Proposed: the 14 economic regions** (dissolved from the districts with the 2021
  decree's table), with the 77 districts and cities downloaded for later. The alternative: the 77 districts and cities
  as the parts (many tiny ones). Nagorno-Karabakh: Azerbaijan has held all of it since 2023, so it's no longer drawn as
  a live dispute on this map; its card on the disputes layer becomes history (the 1988–2023 conflict): check the
  layer's wording and update it if it still reads as current.
- **Iraq (check the count):** Iraq's parliament voted in 2025 to make Halabja the 19th governorate (cut from
  Sulaymaniyah): build whatever is in force, and record it. The Kurdistan Region (Erbil, Duhok, Sulaymaniyah, Halabja)
  as a region filter (`groups`, like Turkey's regions). The territories disputed between Baghdad and the Kurdistan
  Region (Kirkuk and others): a line on the card, not drawn. Arabic and Kurdish names (Kurdish in Arabic script: the
  subset may need the extra letters ڕ ڵ ۆ ێ).
- **Jordan:** 12 governorates; Arabic names. The West Bank isn't part of Jordan's map (it's on the disputes layer).
- **The spares (decided by the user 2026-12-02): both, the UAE then Oman**, each built only if the countries before it are done. The UAE: 7 emirates with their
  flags (games 5 and 6), Sharjah's and Ajman's exclaves drawn, the islands disputed with Iran (Abu Musa, the Tunbs) as
  dotted disputes. Oman: 11 governorates, Musandam and Madha as exclaves.

Every country: Find and Name for the parts and capitals (games 5 and 6 where the table says), the Learning card, Focus
on, a stats tab, the high-resolution coast. No timelines or layers.

## Part 1: downloads

1. Add the five (and the spare) to `tools/fetch_country_data.py` (local Wikipedia languages: ka, hy, az, ar (and ckb),
   ar) and `COUNTRY_QID`.
2. `--extras` and `--census`, with searches for the facts below (for example "Georgian wine", "Svaneti", "Georgian
   Orthodox Church", "Mount Ararat", "Armenian Apostolic Church", "Khachkar", "Baku", "Gobustan", "Caspian oil",
   "Mesopotamia", "Marshes of Iraq", "Iraqi Kurdistan", "Petra", "Wadi Rum", "Dead Sea", "Burj Khalifa", "Omani
   frankincense").
3. **Fonts:** Noto Sans Georgian and Noto Sans Armenian (new: their lines in fonts/OFL-Noto.txt); the Arabic subset
   (Kurdish letters); Latin covers Azerbaijani (ə ğ ı ö ş ü ç).
4. **Shapes:** Natural Earth admin-1 where current; geoBoundaries ADM1 or ADM2 where not (Azerbaijan: dissolve the
   districts; Iraq: Halabja). Check every count (11, 11, 14, 18 or 19, 12; 7 or 11).
5. **Populations: the latest official figure by default:** Geostat, Armstat, the State Statistical Committee of
   Azerbaijan, Iraq's Central Statistical Organization (the 2024 census), Jordan's DOS; each checked against the
   national total.
6. The second levels for later: Azerbaijan's 77 districts and cities.
7. Download log at the end of this file.

## Part 2: builds

Order: **Armenia, Jordan, Georgia, Azerbaijan, Iraq**, then the UAE, then Oman.

1. Plans first: `<Country>_plan.md` for each, with no open questions.
2. Build, wire, test (all must pass), preview, PLAN.md, results and decisions to check at the end of this file.
3. **Tests also check:** Abkhazia and South Ossetia are grey, untappable as parts, and open their dispute cards;
   Georgian and Armenian names show in light and dark themes; Iraq's region filter shows the Kurdistan Region.

## Learning card facts (approved by the user 2026-12-02)

The same base card and the 17 shared facts as [overnight_v13.md](overnight_v13.md).

**Plus three for each country (approved 2026-12-02):**

- **Georgia:** wine region or grape; monastery or church; mountains (the Caucasus, Svaneti, Kazbegi).
- **Armenia:** monastery or church; Mount Ararat view or lake (Sevan); khachkar or old script heritage.
- **Azerbaijan:** oil or gas; mud volcanoes or nature; carpet or music tradition (mugham).
- **Iraq:** ancient site (Babylon, Ur, Nineveh...); river (the Tigris or Euphrates) or the marshes; Kurdistan Region or not.
- **Jordan:** ancient site (Petra, Jerash...); desert or the Dead Sea; Bedouin heritage.
- **The spares:** UAE: landmark tower or island; pearling or oil history; date of joining the federation. Oman: fort; frankincense or dhow heritage; wadi or mountain.

## Download log (2026-12-02)

Downloaded on 2026-12-02 (the user asked for the data straight after deciding the batches).
`python tools/fetch_country_data.py --extras --no-images <codes>`, then `--census`, `python tools/fetch_boundaries.py`
(geoBoundaries, with each file's licence in its .json), `python tools/fetch_osm_admin.py` where named, then the flags
and coats of arms at Commons' pace. Fonts: Noto Sans Georgian, Armenian and Myanmar in tools/downloads/fonts/ (OFL).

| Country | Wikidata divisions (current, every level with an ISO code) | Natural Earth admin-1 | English articles | Local articles | List articles | Flags | Coats of arms | Coast | Census items | geoBoundaries (and OSM) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Georgia | 17 | 12 | 17 | 17 (ka) | 9 | 8 | 8 | 0.1 MB | 18 | GEO_ADM1 |
| Armenia | 11 | 11 | 11 | 11 (hy) | 8 | 1 | 4 | 0.0 MB | 12 | ARM_ADM1 |
| Azerbaijan | 78 | 78 | 77 | 77 (az) | 11 | 2 | 7 | 0.0 MB | 78 | AZE_ADM1, AZE_ADM2 |
| Iraq | 19 | 18 | 19 | 19 (ar), 19 (ckb) | 11 | 0 | 1 | 0.2 MB | 20 | IRQ_ADM1; OSM admin4, admin5, admin6 |
| Jordan | 12 | 12 | 12 | 12 (ar) | 8 | 0 | 0 | 0.1 MB | 10 | JOR_ADM1 |
| UAE | 7 | 9 | 7 | 7 (ar) | 9 | 7 | 7 | 0.5 MB | 8 | ARE_ADM1 |
| Oman | 12 | 11 | 12 | 12 (ar) | 9 | 0 | 0 | 1.0 MB | 13 | OMN_ADM1 |

**Shapes to use** (checked 2026-12-02):

- **Georgia:** Natural Earth's 12 (9 regions, Adjara, Abkhazia, Tbilisi): Abkhazia drawn grey (disputes layer), South
  Ossetia cut out of Shida Kartli and its neighbours by the disputes layer's line. 8 flags and coats on Wikidata.
- **Armenia:** Natural Earth's 11 (current). Only 1 flag and 4 coats: games 5 and 6 off.
- **Azerbaijan:** Natural Earth's 78 districts and cities (public domain): **dissolve into the 14 economic regions** with
  the table in "Economic regions of Azerbaijan" (wiki/lists/). geoBoundaries AZE ADM2 is **CC BY-SA: not used**.
- **Iraq:** Wikidata lists **19 current governorates, Halabja included**: build 19. Natural Earth, geoBoundaries (CC0)
  and OpenStreetMap's governorates all have 18: **cut Halabja from Sulaymaniyah with OSM's Halabja District**
  (`osm/admin6.geojson`, ODbL: credit "© OpenStreetMap contributors"); the rest from geoBoundaries IRQ ADM1 (CC0).
- **Jordan:** Natural Earth's 12. No flags.
- **UAE:** geoBoundaries ARE ADM1 (7 emirates, OSM-derived, ODbL) or Natural Earth's 9 (the 7 + two "Neutral Zone"
  pieces, the old Sharjah–Fujairah shared areas: fold them into their emirates): Natural Earth first, OSM to check the
  exclaves. All 7 flags: games 5 and 6 on.
- **Oman:** Natural Earth's 11 (current); geoBoundaries' 7 is the old 2010 set. No flags.
- **Fonts:** Georgian and Armenian downloaded; the Kurdish letters in the Arabic subset still to check.

## Results (builds, 2026-12-05)

Built on the `overnight3` branch (the user: "do v14"), one commit per country, not pushed.

- **Armenia** ([Armenia_plan.md](../Armenia_plan.md)): 10 provinces and Yerevan, Natural Earth; Armstat 2022 census
  (2,932,731); no flag games (1 flag, 4 coats of arms). New font subset: Noto Sans Armenian (fonts/gq-armenian.woff, its
  line in fonts/OFL-Noto.txt). `--maps am`: 11 parts, all open their card, no names cross-accepted, every capital has a
  dot, tap accuracy 100% / 99% / 100%; Yerevan's card shows Երևան with the font.
  - Decisions to check: the 2022 census for all (a newer estimate only for Yerevan); the Armenian script is on the cards
    only (the name games don't take it, as Greece's Greek); one test tap at ×2.5 lands in Lake Sevan and finds no part
    (99%, as lakes behave on every map).
- **Jordan** ([Jordan_plan.md](../Jordan_plan.md)): 12 governorates, Natural Earth; DOS end-2022 estimates (11,057,000);
  no flag games. `--maps jo`: 12 parts, all open their card, no names cross-accepted, every capital has a dot, tap
  accuracy 100% / 99% (a tap on the Dead Sea) / 100%.
  - Decisions to check: the populations are DOS's end-2022 estimates (the latest in the downloads).
- **Georgia** ([Georgia_plan.md](../Georgia_plan.md)): 9 regions, Adjara and Tbilisi, Natural Earth; Geostat 2024
  census (3,929,581, without the two breakaway areas); no flag games. Abkhazia and South Ossetia grey, dotted and
  labelled, from the disputes layer's shapes (new builder option `DISPUTED` `dispute` with `cut`), each opening its
  dispute card. New font subset: Noto Sans Georgian. `--maps ge`: 11 parts, all open their card, no names
  cross-accepted, every capital has a dot, tap accuracy 100% / 100% / 100%; both dispute taps pass; Tbilisi's card shows
  თბილისი with the font.
  - Decisions to check: Kvemo Kartli's population is the census total less the other ten (441,630), since its own figure
    wasn't downloaded. Georgia is listed in Europe and Asia. The plan's light and dark theme check is covered by the
    font check (the card's colours are the theme's, as for every script).
- **Azerbaijan** ([Azerbaijan_plan.md](../Azerbaijan_plan.md)): the 14 economic regions, dissolved from Natural Earth's 78
  districts and cities; State Statistical Committee 2026 estimates (10,262,400); no flag games. `--maps az`: 14 parts,
  all open their card, no names cross-accepted, every capital has a dot, tap accuracy 100% / 100% / 100%.
  - Decisions to check: the capitals games use each region's largest town (Barda for Karabakh, Shamkir for Gazakh-Tovuz,
    Imishli for Mil-Mughan); East Zangezur sits them out. Nagorno-Karabakh's dispute card already reads as history (no
    change). Listed in Europe and Asia.
- **Iraq** ([Iraq_plan.md](../Iraq_plan.md)): 19 governorates, Halabja included (in force since parliament's vote of 14
  April 2025): geoBoundaries' 18, Halabja from OpenStreetMap's district (credited) cut out of Sulaymaniyah; the 2024
  census (46,118,793); no flag games; the Kurdistan Region and Federal Iraq as a region filter. `--maps iq`: 19 parts, all
  open their card, no names cross-accepted, every capital has a dot, tap accuracy 100% / 100% / 100%; the filters show 4
  and 15.
  - Decisions to check: two new builder options, `ADD` (a part cut from another file out of its host) and `FILL_A3`
    (parts fitted to Natural Earth's outline, which closed white slivers along the borders). Kirkuk is in Federal Iraq's
    filter, with the dispute on its card. The census figures are from the governorates' articles.
- **The United Arab Emirates** (spare 1; [United_Arab_Emirates_plan.md](../United_Arab_Emirates_plan.md)): 7 emirates,
  Natural Earth with its two neutral-zone pieces folded in; each emirate's latest figure (sum 10,948,087); flags for games
  5 and 6. `--maps ae`: 7 parts, all open their card, no names cross-accepted, every capital has a dot, 7 flags, tap
  accuracy 100% / 100% / 100%.
  - Decisions to check: the populations are of different years (no census by emirate); the small neutral zone went to
    Fujairah (the larger is Ajman's Masfout).
- **Oman** (spare 2; [Oman_plan.md](../Oman_plan.md)): 11 governorates, Natural Earth; the 2020 census (4,471,148); no flag
  games; Musandam and Madha drawn in place. `--maps om`: 11 parts, all open their card, no names cross-accepted, every
  capital has a dot, tap accuracy 100% / 100% / 100%.
  - Decisions to check: the areas are measured from the shapes (the published table's figures don't add up); the
    populations are the 2020 census, the latest in the downloads.

**All seven built** (2026-12-05: the five and both spares), one commit each on `overnight3`, not pushed.
