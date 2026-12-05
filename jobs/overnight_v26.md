# Job: overnight v26, six Middle Eastern country maps

Syria, Lebanon, Israel, Palestine, Yemen and Kuwait. Chosen by the user on 2026-12-04 (the user: "the rest, in sensible groups, not necessarily 5 per group if the
countries are tiny"). **Proposed 2026-12-04: the levels and card facts below wait for the user's approval; the downloads
aren't done; the builds aren't started.**

**Don't start this job until the user says so**, and don't change the other job files to make room for it. Don't commit
or push until the user says so.

It works like [overnight_v17.md](overnight_v17.md): the shared builder (`tools/build_country.py`, `tools/<code>_facts.py`),
one `NEW_MAPS` row and a projection style each (add the style first), the same tests. Where this file and the earlier
ones differ, this file wins.

## The countries (proposed 2026-12-04)

| Country | Code | Parts (proposed) | Games 5 and 6 | Small parts |
| --- | --- | --- | --- | --- |
| Syria | `sy` | 14 governorates | none expected | – |
| Lebanon | `lb` | 9 governorates | none expected | a circle for Beirut |
| Israel | `il` | 6 districts, with the West Bank, Gaza and the Golan grey (decided 2026-12-04) | none expected | – |
| Palestine | `ps` | 16 governorates (11 West Bank, 5 Gaza), its own map (decided 2026-12-04) | none expected | – |
| Yemen | `ye` | 22 governorates (Sanaa city and Socotra among them) | none expected | an inset for Socotra |
| Kuwait | `kw` | 6 governorates | none expected | – |

- **Syria:** 14 governorates. The Assad government fell in December 2024: a plain line on the country card, no areas
  of control drawn. **The Golan Heights** (Israeli-held since 1967, on the disputes layer): grey with its dispute card,
  drawn as held (as Kalapani was). Hatay (Türkiye; Syria's old claim): a line on the card at most. Arabic names.
- **Lebanon:** 9 governorates (Akkar and Baalbek-Hermel since 2014, Keserwan-Jbeil since 2017 in law). The Shebaa Farms
  (Israeli-held, claimed by Lebanon; on the disputes layer): grey with its card. Arabic and French names.
- **Israel and Palestine (decided by the user 2026-12-04: two maps, as proposed):** the app shows both as countries on the world map, with the West Bank, Gaza
  and the Golan on the disputes layer. Two maps: **Israel's 6 districts** within the 1949 armistice lines (the Green
  Line), and **Palestine's 16 governorates** (the West Bank's 11, Jerusalem governorate among them, and Gaza's 5).
  On Israel's map, the West Bank, Gaza and the Golan grey with their dispute cards, and East Jerusalem
  in Jerusalem district with a line on its card; on Palestine's map, the governorates as Palestine defines them, with a
  line on the West Bank cards about Areas A, B and C and Israeli settlements, and on Gaza's cards about the war since
  2023, facts only. (Not chosen: one shared map; leaving both out.) Hebrew and Arabic names on both
  (download **Noto Sans Hebrew** and subset it).
- **Yemen:** 22 governorates. The civil war since 2014 (the Houthis hold the north-west): a plain line on the country
  card, no areas drawn. **Socotra** (its own governorate since 2013, 350 km out): an inset.
- **Kuwait:** 6 governorates. Arabic names.

Every country: Find and Name for the parts and capitals (games 5 and 6 where the table says), the Learning card, Focus
on, a stats tab, the high-resolution coast. No timelines or layers.

## Part 1: downloads

1. Add the six to `tools/fetch_country_data.py` (local Wikipedia languages: ar, ar (and fr), he (and ar), ar, ar, ar) and `COUNTRY_QID`.
2. `--extras` and `--census`, with searches for the facts below (for example "Palmyra", "Krak des Chevaliers", "Ancient City of Aleppo", "Umayyad Mosque", "Baalbek", "Byblos", "Jeita Grotto", "Cedars of God", "Dead Sea", "Masada", "Old City of Jerusalem", "Bahá'í World Centre", "Church of the Nativity", "Jericho", "Hebron", "Old City of Sanaa", "Shibam", "Socotra", "Failaka Island", "Kuwait Towers").
3. **Fonts:** Arabic (in the subset); **Noto Sans Hebrew** (new: its line in fonts/OFL-Noto.txt).
4. **Shapes:** Natural Earth admin-1 where current; geoBoundaries ADM1 (or ADM2 dissolved) or OSM where not. Check every
   count (14, 9, 6, 16, 22, 6). Licences: public domain, CC0 or CC BY; ODbL (OSM) with its credit; anything share-alike needs the
   user's approval.
5. **Populations: the latest official figure by default:** the CBS Syria (the latest estimate; no census since 2004: say so), Lebanon (no census since 1932: the CAS estimates, say so), the CBS Israel (the latest year), the PCBS (the 2017 census or the latest estimate; Gaza's figures since 2023 uncertain: say so), the CSO Yemen (the latest projection; the census is 2004), the PACI Kuwait (the latest year); each checked against the national total.
6. The second levels for later: Israel's 15 subdistricts, Syria's districts.
7. Download log at the end of this file.

## Part 2: builds

Order: **Kuwait, Lebanon, Syria, Yemen, Israel, Palestine (the two with the most decisions last)**.

1. Plans first: `<Country>_plan.md` for each, with no open questions.
2. Build, wire, test (all must pass), preview, PLAN.md, results and decisions to check at the end of this file.
3. **Tests also check:** the Golan, the West Bank and Gaza are grey and open their dispute cards on Israel's map; Socotra's inset taps right; Hebrew names show in light and dark themes.

## Learning card facts (proposed 2026-12-04)

Every card also has the name, kind, capital, population (latest figure), area and rank, and the flag or coat of arms
where there is one. Leave out any fact that isn't found rather than guess, and never repeat a fact under two headings
on one card (the user, 2026-12-04: Rwanda's memorials).

**All of them: the same 17 as every batch since v5** (see [overnight_v13.md](overnight_v13.md)).

**Plus three for each country (proposed):**

- **Syria:** ancient or Crusader site (Palmyra, Krak des Chevaliers, the old cities); river or mountain (the
  Euphrates, Mount Hermon...); souk, craft or food (Aleppo soap, Damascus steel...).
- **Lebanon:** ancient site (Baalbek, Byblos, Tyre...); mountain, cedar or grotto; religious communities (as a plain list
  where well sourced).
- **Israel:** holy or historic site; sea, lake or desert (the Dead Sea, the Sea of Galilee, the Negev); tech or industry
  hub.
- **Palestine:** holy or historic site (Bethlehem, Hebron, Jericho...); olive, craft or food (olive oil, Hebron glass,
  knafeh...); refugee camp or modern history (facts only).
- **Yemen:** old city or architecture (Sanaa, Shibam's mud towers...); island, mountain or wadi (Socotra, Jabal An-Nabi
  Shu'ayb...); coffee (Mocha), honey or qat.
- **Kuwait:** island, tower or landmark (Failaka, the Kuwait Towers); oil field; pearling or sea heritage.

## Download log

Not started.
