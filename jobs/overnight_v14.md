# Job: overnight v14, five Caucasus and Middle East country maps

Georgia, Armenia, Azerbaijan, Iraq and Jordan, with two spares (the United Arab Emirates, then Oman). Chosen by the user on
2026-12-02. **Decided with the user on 2026-12-02 (levels and card facts approved); next the
downloads, then the builds.**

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

## Download log

(Filled in when the downloads are done.)
