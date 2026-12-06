# Job: overnight v18, five Asian country maps

Afghanistan, Cambodia, Laos, Taiwan and Kyrgyzstan. Chosen by the user on 2026-12-04. **Decided with the user on 2026-12-04 (levels and
card facts approved); the downloads are done (2026-12-04, see the log at the end); the builds aren't started.**

**Don't start this job until the user says so**, and don't change the other job files to make room for it. Don't commit
or push until the user says so.

It works like [overnight_v9.md](overnight_v9.md): the shared builder, one `NEW_MAPS` row and a projection style each,
the same tests. Where this file and the earlier ones differ, this file wins.

## The countries (decided 2026-12-04)

| Country | Code | Parts (proposed) | Games 5 and 6 | Small parts |
| --- | --- | --- | --- | --- |
| Afghanistan | `af` | 34 provinces | none expected | – |
| Cambodia | `kh` | 24 provinces + Phnom Penh: 25 | none expected: check | a circle for Phnom Penh if needed |
| Laos | `la` | 17 provinces + Vientiane Prefecture: 18 | none expected | a circle for Vientiane Prefecture if needed |
| Taiwan | `tw` | 6 special municipalities, 13 counties and 3 provincial cities: 22 | none expected: check (the cities' and counties' flags) | ovals in place for Kinmen, Lienchiang (Matsu) and Penghu (decided 2026-12-04); circles for Hsinchu City and Chiayi City |
| Kyrgyzstan | `kg` | 7 regions + Bishkek and Osh cities: 9 | flags or coats of arms if all 9 are on Commons | circles for Bishkek and Osh |

- **Afghanistan:** 34 provinces (unchanged since 2004). The Taliban have governed since 2021: a plain line on the
  country card, no more. Pashto and Dari names (Arabic script: check the subset has Pashto's ټ ډ ړ ږ ښ ګ ڼ ې ۍ and
  Dari's پ چ ژ گ). The Durand Line with Pakistan: a line on the card, not drawn (Pakistan's map draws it as the border).
- **Cambodia:** 25 parts (Tbong Khmum since 2013). Khmer script on the cards: **download Noto Sans Khmer** and subset
  it. The Preah Vihear temple's border area: a line on its card (the ICJ ruled for Cambodia, 1962 and 2013).
- **Laos:** 18 parts (Xaisomboun re-made in 2013). Lao script: **download Noto Sans Lao** and subset it. Unexploded
  bombs (the most bombed country per head): a plain line where it belongs (Xiangkhouang's card).
- **Taiwan (Kinmen and Matsu decided by the user 2026-12-04):** the 22 local divisions as Taiwan governs
  them (the app already draws Taiwan as a country with its "China and Taiwan" dispute card, and grey on China's map).
  The country card keeps the dispute card's neutral wording. **Kinmen and Lienchiang** sit just off China's coast:
  **ovals** at their real places, inside a window that shows the Fujian coast (not chosen: an inset box, like New
  Zealand's Chathams). Penghu: an island oval. Traditional Chinese on the cards: **download Noto Sans TC**
  and subset it (the SC subset draws some characters in mainland forms). The Pratas and Spratly islands Taiwan holds:
  left off the map, a line on Kaohsiung's card.
- **Kyrgyzstan:** 9 parts. Kyrgyz Cyrillic (check ң ө ү are in the subset; Kazakh's set has them). The enclaves inside
  Kyrgyzstan (Uzbekistan's Sokh and Shakhimardan, Tajikistan's Vorukh) aren't parts: drawn as their own countries
  (check Uzbekistan's map does the same).

Every country: Find and Name for the parts and capitals (games 5 and 6 where the table says), the Learning card, Focus
on, a stats tab, the high-resolution coast (Afghanistan, Laos and Kyrgyzstan are landlocked: lakes only). No timelines
or layers.

## Part 1: downloads

1. Add the five to `tools/fetch_country_data.py` (local Wikipedia languages: ps and fa, km, lo, zh, ky (and ru)) and
   `COUNTRY_QID`.
2. `--extras` and `--census`, with searches for the facts below (for example "Band-e Amir", "Buddhas of Bamiyan",
   "Minaret of Jam", "Wakhan Corridor", "Angkor Wat", "Tonlé Sap", "Plain of Jars", "Luang Prabang", "Vat Phou",
   "Taipei 101", "Taroko Gorge", "Yushan", "Taiwanese indigenous peoples", "Night markets in Taiwan", "Issyk-Kul",
   "Kok-boru", "Sulaiman-Too", "Tash Rabat").
3. **Fonts:** Noto Sans Khmer, Lao and TC (new: their lines in fonts/OFL-Noto.txt); Arabic and Cyrillic subsets checked.
4. **Shapes:** Natural Earth admin-1 where current; geoBoundaries ADM1 or OSM where not. Check every count (34, 25, 18,
   22, 9).
5. **Populations: the latest official figure by default:** NSIA Afghanistan (the latest estimate; there has been no
   census since 1979: say so), NIS Cambodia (the 2019 census or later), LSB Laos (the 2015 census or later), Taiwan's
   Ministry of the Interior (monthly household registration: the latest month), NSC Kyrgyzstan (the 2022 census or
   later); each checked against the national total.
6. The second levels for later: Cambodia's districts, Taiwan's 368 townships.
7. Download log at the end of this file.

## Part 2: builds

Order: **Kyrgyzstan, Cambodia, Laos, Afghanistan, Taiwan** (Taiwan last: its islands).

1. Plans first: `<Country>_plan.md` for each, with no open questions.
2. Build, wire, test (all must pass), preview, PLAN.md, results and decisions to check at the end of this file.
3. **Tests also check:** Kinmen, Lienchiang and Penghu tap right; the enclaves aren't parts of Kyrgyzstan; Khmer, Lao
   and Traditional Chinese names show in light and dark themes.

## Learning card facts (approved by the user 2026-12-04)

The same base card and the 17 shared facts as [overnight_v13.md](overnight_v13.md).

**Plus three for each country (approved 2026-12-04):**

- **Afghanistan:** main ethnic group (Pashtun, Tajik, Hazara, Uzbek...); ancient or Silk Road site; mountain range or
  pass (the Hindu Kush, the Salang, the Khyber...).
- **Cambodia:** temple (Angkor and the rest); river or lake (the Mekong, the Tonlé Sap); Khmer Empire or modern
  history site.
- **Laos:** temple or stupa; river or waterfall (the Mekong, Khone Phapheng); main ethnic group (Lao, Khmu, Hmong...).
- **Taiwan:** night market or snack; indigenous people (Amis, Atayal, Paiwan...); mountain, gorge or island.
- **Kyrgyzstan:** lake or mountain (Issyk-Kul, Lenin Peak...); nomadic tradition (the yurt, kok-boru, eagle hunting);
  Silk Road heritage.

## Download log (2026-12-04)

Downloaded on 2026-12-04 (the user asked for the data straight after deciding the batches).
`python tools/fetch_country_data.py --extras --no-images <codes>`, then `--census`, `python tools/fetch_boundaries.py`
(geoBoundaries, with each file's licence in its .json), `python tools/fetch_osm_admin.py` where named, then the flags
and coats of arms (the same command without `--no-images`).

| Country | Wikidata divisions (current) | Natural Earth admin-1 | English articles | Local articles | List articles | Flags | Coats of arms | Coast | Census items | geoBoundaries (and OSM) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Afghanistan | 34 | 34 | 34 | 34 (ps), 34 (fa) | 9 | 0 | 0 | 0.0 MB | 35 | AFG_ADM1 |
| Cambodia | 25 | 24 | 25 | 25 (km) | 7 | 0 | 0 | 0.7 MB | 26 | KHM_ADM1, KHM_ADM2 |
| Laos | 18 | 17 | 18 | 18 (lo) | 9 | 0 | 0 | 1.2 MB | 18 | LAO_ADM1 |
| Taiwan | 22 | 21 | 22 | 22 (zh) | 8 | 20 | 20 | 1.0 MB | 23 | TWN_ADM1, TWN_ADM2 (OSM: see below) |
| Kyrgyzstan | 9 | 8 | 9 | 9 (ky), 9 (ru) | 7 | 9 | 7 | 0.0 MB | 10 | KGZ_ADM1 (OSM: see below) |

**Shapes to use** (checked 2026-12-04):

- **Afghanistan:** Natural Earth's 34 (current); geoBoundaries AFG ADM1 (public domain) a check.
- **Cambodia:** geoBoundaries **KHM ADM1** (ODbL, OSM-derived: credit it): 25 with Tbong Khmum; Natural Earth has 24.
  ADM2 the 197 districts (CC BY 4.0, for later).
- **Laos:** geoBoundaries **LAO ADM1** (ODbL): 18 with Xaisomboun; Natural Earth has 17.
- **Taiwan:** geoBoundaries **TWN ADM1** (ODbL): the 22; Natural Earth has 21. **TWN ADM2 (the 368 townships) is CC
  BY-SA: not to be used without the user's approval** (for later only). 20 of 22 flags and coats of arms on Commons:
  games 5 and 6 possible if the last two are found (a judgement call in the build). OSM admin level 4 wasn't fetched
  (Overpass kept failing, 2026-12-04): not needed, geoBoundaries has the 22.
- **Kyrgyzstan:** Natural Earth has 8 and geoBoundaries 7 (Bishkek and Osh cities missing in one or both): **OSM admin
  level 4** for the 9: **not fetched yet** (Overpass kept failing, 2026-12-04): run `python tools/fetch_osm_admin.py kg`
  at build time (or cut Bishkek and Osh from their regions by the cities' outlines). **All 9 flags on Commons** (7 coats): games 5 and 6 can be on with flags (the plan
  said flags or coats if all 9 are there).
- **Fonts:** Noto Sans Khmer, Lao and TC in tools/downloads/fonts/ (OFL). TC is 11.7 MB: the subset keeps only the
  characters used.

## Results (builds, 2026-12-05)

Built on the `overnight3` branch (the user: "do v18"), one commit per country, not pushed.

- **Kyrgyzstan** ([Kyrgyzstan_plan.md](../Kyrgyzstan_plan.md)): 7 regions, Bishkek and Osh, OpenStreetMap (fetched at
  build time, credited; the cities cut out of their regions); 1 January 2025 estimates (7,281,800); flags for games 5
  and 6. `--maps kg`: 9 parts, all open their card, no names cross-accepted, every capital has a dot, 9 flags, tap
  accuracy 100% / 100% / 100%; the three enclaves open no region.
  - Decisions to check: Chüy and Osh regions sit out the capitals games (their capitals are the separate city parts).
    The builder now skips empty line pieces (the enclaves left a zero-length coast line).
- **Cambodia** ([Cambodia_plan.md](../Cambodia_plan.md)): 24 provinces and Phnom Penh, geoBoundaries (credited); the 2024
  inter-censal survey (17,280,543); no flag games. New font subset: Noto Sans Khmer. `--maps kh`: 25 parts, all open
  their card, no names cross-accepted, every capital has a dot, tap accuracy 100% / 100% / 100%; Siem Reap's card shows
  its Khmer name.
  - Decisions to check: the 2024 inter-censal survey rather than the 2019 census (Wikidata's 2019 figures had an error).
- **Laos** ([Laos_plan.md](../Laos_plan.md)): 17 provinces and Vientiane Prefecture, geoBoundaries (credited); the mid-2023
  estimates (7,543,900); no flag games. New font subset: Noto Sans Lao. `--maps la`: 18 parts, all open their card, no
  names cross-accepted, every capital has a dot, tap accuracy 100% / 100% / 100%; Vientiane Prefecture taps right;
  Luang Prabang's card shows its Lao name. (The maps suite's script check now resets the zoom first.)
- **Afghanistan** ([Afghanistan_plan.md](../Afghanistan_plan.md)): 34 provinces, Natural Earth; NSIA estimates for 2024
  (34,195,527); no flag games; Pashto names on the cards. `--maps af`: 34 parts, all open their card, no names
  cross-accepted, every capital has a dot, tap accuracy 100% / 100% / 100%; Panjshir, Daykundi and Paktia tap right.
  - Decisions to check: Natural Earth's codes fixed by place (Panjshir and Daykundi share their neighbours' codes;
    Paktia's and Paktika's are swapped).
- **Taiwan** ([Taiwan_plan.md](../Taiwan_plan.md)): 6 special municipalities, 13 counties and 3 provincial cities,
  geoBoundaries (credited); the April 2026 registers (23,261,591); no flag games (20 of 22 flags). Kinmen, Matsu and
  Penghu as ovals in place, the Fujian coast in view. A new Traditional Chinese font family ("GQ TC", Noto Sans TC) for its
  cards, set by a new NEW_MAPS option, `nativeFont`. `--maps tw`: 22 parts, all open their card, no names
  cross-accepted, every capital has a dot, tap accuracy 100% / 100% / 100%; the island ovals and Hsinchu City tap right;
  Taipei's card shows 臺北市 in the TC font.
  - Decisions to check: no flag games (Hsinchu City's and Lienchiang's flags missing). The registers are 953 short of
    the national total (Changhua's figure is May's).

**All five built** (2026-12-06), one commit each on `overnight3`, not pushed.
