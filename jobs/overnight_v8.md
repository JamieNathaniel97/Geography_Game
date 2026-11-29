# Job: overnight v8, five African and Middle Eastern country maps

Morocco, Kenya, Ethiopia, Saudi Arabia and Iran: first the downloads, then the builds. Decided with the user on 2026-11-27. **The downloads are done (2026-11-27, see the log at the end); the builds aren't started.**

**Don't start this job until the user says so**, and don't change the other job files to make room for it. Don't commit or push until the user says so.

It works like [overnight_v4.md](overnight_v4.md): the shared builder (`tools/build_country.py`, `tools/<code>_facts.py`), one `NEW_MAPS` row and a projection style each (add the style first), the same tests. Where this file and the earlier ones differ, this file wins.

## The countries (decided 2026-11-27)

| Country | Code | Parts | Games 5 and 6 | Small parts |
| --- | --- | --- | --- | --- |
| Morocco | `ma` | 12 regions (Western Sahara as disputed grey: see below) | none (regions have no official flags): check | – |
| Kenya | `ke` | 47 counties (since 2013) | none expected (county seals: check licences) | circles for the smallest (Mombasa, Nairobi?) |
| Ethiopia | `et` | 12 regions and 2 chartered cities (Addis Ababa, Dire Dawa): 14 | flags (regional flags are official) | circles for Addis Ababa and Dire Dawa, Harari if needed |
| Saudi Arabia | `sa` | 13 regions (manatiq) | none (no regional flags) | – |
| Iran | `ir` | 31 provinces (ostanha) | none (no provincial flags) | – |

- **Morocco and Western Sahara (decided 2026-11-27):** Western Sahara is **not** part of Morocco's parts. It's **disputed grey, untappable as a part**, split into its two controlled areas: **the Moroccan-controlled area** (west of the berm, Natural Earth's disputed area "Morocco / W. Sahara", admin MAR) and **the Sahrawi Arab Democratic Republic-controlled area** (east of the berm, the "Free Zone", Natural Earth's "W. Sahara", admin SAH). Each has its own shade of grey (a light and a darker grey, or a pattern), the berm drawn as a dotted line, and each opens its own dispute card (who controls it, who claims it, since when: extend `tools/disputes_facts.py` with the two areas and adjust the world-map entry if needed). Morocco's regions that lie in Western Sahara (Laâyoune-Sakia El Hamra and Dakhla-Oued Ed-Dahab, and any other region that crosses the internationally recognised border: check Guelmim-Oued Noun) are **left out as parts**, or cut at that border: the parts are Morocco's regions north of it. Record the exact count and any region that was cut under "Decisions to check". Tamazight (Tifinagh script) and Arabic names on the cards: download Noto Sans Tifinagh and subset it; the Arabic subset exists.
- **Kenya:** 47 counties since 2013. **Natural Earth has the old 8 provinces:** use geoBoundaries ADM1 (CC BY 4.0, credited). The Ilemi Triangle follows the disputes layer.
- **Ethiopia:** 12 regions since the 2020–2023 splits (Sidama, South West Ethiopia Peoples', Central Ethiopia, South Ethiopia). **Natural Earth may have the old 9 or 10:** use geoBoundaries if it's up to date, or split with zone boundaries; record which. Amharic (Ge'ez script) on the cards: download Noto Sans Ethiopic and subset it.
- **Saudi Arabia:** 13 regions. Arabic names (the Arabic subset exists).
- **Iran:** 31 provinces. Persian names (the Arabic subset covers Persian letters; extend it with پ چ ژ گ ی if needed). Abu Musa and the Tunbs follow the disputes layer.

Every country: Find and Name for the parts and capitals (games 5 and 6 where the table says), the Learning card, Focus on, a stats tab, the high-resolution coast. No timelines or layers.

## Part 1: downloads

1. Add the five to `tools/fetch_country_data.py` (local Wikipedia languages: ar (and fr for Morocco), sw (and en) for Kenya, am, ar, fa) and `COUNTRY_QID`.
2. `--extras` and `--census`, with searches for the facts below (for example "Berbers", "Medina of Fez", "Moroccan cuisine", "Ethnic groups in Kenya", "National parks of Kenya", "Provinces of Kenya", "Ethnic groups in Ethiopia", "Kingdom of Aksum", "Coffee production in Ethiopia", "Holy sites in Islam", "Saudi Arabian cuisine", "Ethnic groups in Iran", "Persepolis", "Persian carpet").
3. **Fonts:** Noto Sans Tifinagh, Noto Sans Ethiopic; check the Arabic subset covers Persian.
4. **Shapes:** Natural Earth admin-1 where current; geoBoundaries ADM1 for Kenya (47) and, if needed, Ethiopia (12 + 2). Check every count.
5. **Populations: the latest official figure by default:** HCP Morocco (the 2024 census), KNBS Kenya (the 2019 census or a later official estimate), the Ethiopian Statistics Service (latest projection; there has been no census since 2007: say so), GASTAT Saudi Arabia (the 2022 census), the Statistical Centre of Iran (latest); each checked against the national total (Morocco's total without the Western Sahara regions: say so).
6. Download log at the end of this file.

## Part 2: builds

Order: **Saudi Arabia, Iran, Ethiopia, Kenya, Morocco** (Morocco last because of Western Sahara).

1. Plans first: `Morocco_plan.md`, `Kenya_plan.md`, `Ethiopia_plan.md`, `Saudi_Arabia_plan.md`, `Iran_plan.md`, with no open questions.
2. Build, wire, test (all must pass), preview, PLAN.md, results and decisions to check at the end of this file.
3. **Tests also check:** Western Sahara's two areas are grey in two shades, untappable as parts, the berm dotted, and each opens its own dispute card; Tifinagh, Ge'ez, Arabic and Persian names show in light and dark themes (right to left where needed); Kenya's 47 counties all tap.

## Learning card facts (approved by the user 2026-11-27)

Every card also has the name, kind, capital, population (latest figure), area and rank, and the flag where there is one. Leave out any fact that isn't found rather than guess.

**All five (17):** name in the local language; demonym; dialect or regional language; famous dish; famous drink; biggest festival or tradition; football: the biggest club; main river; highest point; natural wonder or national park; historic region or old kingdom; famous castle or landmark; UNESCO World Heritage; famous person from there; known for; famous company; largest city if it isn't the capital.

**Plus three for each country:**

- **Morocco:** Amazigh (Berber) area; medina or kasbah; famous dish (tagine, couscous).
- **Kenya:** main ethnic group; wildlife park; former province.
- **Ethiopia:** main ethnic group and language; ancient kingdom or church; coffee origin.
- **Saudi Arabia:** holy site or old town; desert or mountains; famous dish (kabsa).
- **Iran:** main ethnic group; ancient site (Persepolis...); famous carpet or craft.

## Download log (2026-11-27)

Downloaded ahead of the run (the user asked for the data first). `python tools/fetch_country_data.py --extras <codes>` (images afterwards at a gentle pace: Commons now rate-limits bursts, so `image()` waits as its Retry-After says), `--census`, and `python tools/fetch_boundaries.py` (geoBoundaries, into `tools/downloads/<code>/geoboundaries/`, with each file's licence in its .json).

| Country | Wikidata divisions (current) | Natural Earth admin-1 | English articles | Local articles | List articles | Flags | Coats of arms | Coast | Census items | geoBoundaries |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Morocco | 78 | 16 (want 12) | 70 | 76 (ar), 76 (fr) | 7 | 34 | 8 | 0.7 MB | 77 | MAR_ADM1 |
| Kenya | 48 | 8 (want 47) | 48 | 48 (sw) | 5 | 21 | 27 | 0.4 MB | 49 | KEN_ADM1 |
| Ethiopia | 12 | 11 (want 14) | 12 | 12 (am) | 7 | 12 | 7 | 0.7 MB | 12 | ETH_ADM1, ETH_ADM2, ETH_ADM3 |
| Saudi Arabia | 13 | 13 (want 13) | 13 | 13 (ar) | 5 | 0 | 0 | 3.2 MB | 14 | – |
| Iran | 31 | 31 (want 31) | 31 | 31 (fa) | 7 | 0 | 0 | 1.7 MB | 32 | – |

**Shapes to use** (checked 2026-11-27):

- **Morocco:** Natural Earth has the old 16 regions; geoBoundaries MAR ADM1 has the 12 of 2015 (OpenStreetMap, **ODbL**): cut at the internationally recognised border with Western Sahara (the plan's decision).
- **Kenya:** Natural Earth has the old 8 provinces: use geoBoundaries KEN ADM1 (47 counties, RCMRD 2020, public domain).
- **Ethiopia:** Natural Earth (11) and geoBoundaries ADM1 (6) are out of date: build the 12 regions + 2 cities from geoBoundaries ADM2 zones (64, 2016, **ODbL**) and ADM3 woredas (690) with the 2020–2023 split tables (`Regions of Ethiopia`).
- **Saudi Arabia:** Natural Earth: 13, current.
- **Iran:** Natural Earth: 31, current.

- **Fonts:** `tools/downloads/fonts/NotoSansTifinagh.ttf` and `NotoSansEthiopic.ttf`; Arabic and Persian use the Arabic subset.
- **Western Sahara:** "Western Sahara" and "Moroccan Western Sahara Wall" (the berm) in Morocco's `wiki/lists/`; the two controlled areas are Natural Earth's disputed areas (MAR and SAH).

**Decided by the user (2026-11-27): use the OpenStreetMap-derived boundaries (ODbL) where they're the only up-to-date source (Finland, Ukraine, Morocco, Ethiopia), with "© OpenStreetMap contributors" shown on that map (as the UK map does for Ireland, via the map credit), and the derived boundary data offered under the ODbL.**

**Background:** some geoBoundaries files come from OpenStreetMap under the **ODbL** (share-alike: the app would have to credit OpenStreetMap and offer the derived boundary data under the same licence). Where a country has another source, prefer it; where it doesn't, credit "© OpenStreetMap contributors" on the map (as the UK map does for Ireland) and record it under "Decisions to check".

## Results (overnight run from 2026-11-29)

Each country is its own commit on the `overnight` branch (jobs/OVERNIGHT.md).

### Saudi Arabia (built 2026-11-29)

- 13 regions (manatiq). Names with and without 'Al-' and both spellings accepted (Makkah / Mecca, Madinah / Medina, Jazan / Jizan). Local names in Arabic.
- Shapes: Natural Earth's 13, current.
- Population: the 2022 census (GASTAT), as given in the region articles; they add up to the national total, 32,175,224.
- Games 5 and 6: none (no regional flags).
- Tests: `--maps sa`: 13 parts, 13 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); the quick set passed.
- **Decisions to check:**
  - Region names use the short forms (Makkah, Madinah, Eastern, Qassim) with the Province / Region forms and the city spellings accepted; the capitals games use Mecca and Medina.
  - Population from the region articles (which cite GASTAT's 2022 census); the sum matches the census total exactly.

### Iran (built 2026-11-29)

- 31 provinces (ostanha). Common spellings accepted (Esfahan / Isfahan, Kordestan / Kurdistan, Ardebil / Ardabil). Local names in Persian.
- Shapes: Natural Earth's 31, current (Alborz re-keyed: Natural Earth gives it Tehran's old code). Abu Musa and the Tunbs follow the disputes layer.
- Population: the 2016 census (Statistical Centre of Iran), the latest census with provincial figures; they add up to the national total, 79,926,270.
- Games 5 and 6: none (no provincial flags).
- Tests: `--maps ir`: 31 parts, 31 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); the quick set passed.
- **Decisions to check:**
  - Population is the 2016 census (ten years old): Iran's register-based count hasn't published provincial figures; the national estimate for 2025 is about 92.4 million. Each card shows 2016.
  - Main ethnic group is the largest group, with a second where provinces are clearly mixed (West Azerbaijan: Azerbaijani and Kurdish; Khuzestan: Arab and Lur).
  - Typo pairs marked: East / West Azerbaijan, North / South Khorasan, Kerman / Kermanshah, Gilan / Ilam, Lorestan / Golestan.

### Ethiopia (built 2026-11-29)

- 12 regions and 2 chartered cities (Addis Ababa, Dire Dawa): 14 parts, with the 2020–2023 regions (Sidama, South West Ethiopia Peoples', Central Ethiopia, South Ethiopia). Local names in Amharic (a new 7 KB Noto Sans Ethiopic subset).
- Shapes: tools/make_et_regions.py: Natural Earth's 9 old regions and 2 cities, with the old Southern Nations region split into the 4 new ones by geoBoundaries' woredas (OpenStreetMap-derived, ODbL), each by its 2016 zone (or, where the 2016 zone file has gaps, by position). '© OpenStreetMap contributors' is shown on the map, as you decided for Ethiopia. Addis Ababa, Dire Dawa and Harari get the map's automatic small-part circles.
- Population: the Ethiopian Statistics Service's 2025 projections (no census since 2007), as listed in 'Regions of Ethiopia'; they add up to 133,635,000.
- Games 5 and 6: the regional flags (14; Central and South Ethiopia's fetched from Commons tonight).
- Tests: `--maps et`: 14 parts, 14 opening their card, names accepted for another part: none, capitals without a dot: none, 14 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); the quick set passed.
- **Decisions to check:**
  - **The four southern regions' borders are approximate.** geoBoundaries' 2016 zone file is missing several zones (Gurage, Hadiya, Silte, Gamo Gofa), so those woredas were placed by position: north of 7.2°N and east of 37.5°E to Central Ethiopia, west of 36.5°E to South West, the rest to South Ethiopia. Small slips are likely (Konta goes to South Ethiopia instead of South West; a small piece north of South Ethiopia's main body may belong to Central Ethiopia). Good enough for the games; worth redoing with a proper woreda list later.
  - Oromia's capital is Adama, its seat in practice (in law it's Addis Ababa, outside the region), the same rule as Akershus and Pest.
  - Population is a projection, not a census (Ethiopia's last was 2007); the card says 2025.
  - Checked by screenshot: Amhara (light) and South Ethiopia (dark) show their Amharic names and flags.

### Kenya (built 2026-11-29)

- 47 counties (since 2013). Mombasa, Nairobi and the small western counties tap correctly at every zoom (the map's automatic small-part circles where needed).
- Shapes: geoBoundaries' ADM1 (47 counties; RCMRD, public domain): Natural Earth has only the 8 old provinces. The Ilemi Triangle follows the disputes layer.
- Population: the 2019 census (KNBS), the latest; they add up to the national total, 47,564,296.
- Games 5 and 6: none: the county flags' and seals' licences weren't checked (left for later).
- Tests: `--maps ke`: 47 parts, 47 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); the quick set passed.
- **Decisions to check:**
  - No flag games for now: 21 county flags and 27 seals were downloaded, but their licences need checking one by one (a daytime job).
  - Population is the 2019 census (Turkana at its census figure, 926,976; one list shows a higher disputed number). Each card says 2019.
  - County seats: the official county headquarters (Kathwana for Tharaka-Nithi, Wote for Makueni, Mbale for Vihiga, Mwatate for Taita–Taveta, Rumuruti for Laikipia).

### Morocco (built 2026-11-29)

- 11 parts: Morocco's 12 regions cut at the internationally recognised border with Western Sahara (27°40'N). Dakhla-Oued Ed-Dahab (wholly in Western Sahara) is left out; Laâyoune-Sakia El Hamra keeps only its part north of the border (round Tarfaya, 7,774 km²); Guelmim-Oued Noun loses a small part south of it. Local names in Arabic and Tamazight (Tifinagh, from Wikidata; a new 14 KB Noto Sans Tifinagh subset).
- Shapes: geoBoundaries' ADM1 (the 12 regions of 2015; OpenStreetMap-derived, ODbL, '© OpenStreetMap contributors' on the map) with new builder options SHAPES skip and CUT. **Western Sahara**: disputed grey and untappable as a part, in Natural Earth's two areas (both named 'W. Sahara'): the Moroccan-controlled area west of the berm (light grey) and the Sahrawi-controlled zone east of it (darker grey, a new `shade` option and a darker grey in js/mapview.js); the berm and the territory's edges dotted; each opens its own dispute card.
- Population: the 2024 census (HCP, via Wikidata): the 10 whole regions plus Tarfaya province (16,228) for the Laâyoune part; 36,173,565 of Morocco's 36,828,330 (the rest is in Western Sahara).
- Games 5 and 6: none (the regions have no official flags).
- Tests: `--maps ma`: 11 parts, 11 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); the quick set passed.
- **Decisions to check:**
  - **11 parts**, as above: Dakhla left out; Laâyoune-Sakia El Hamra kept as its part north of the border, with Tarfaya as its capital (its seat, Laâyoune, is in Western Sahara; the card says so) and Tarfaya province's population; Guelmim-Oued Noun cut (about 3,900 km² south of the border, few people: its full population kept).
  - **World map too:** the Western Sahara dispute is now two disputes with their own cards (Moroccan-controlled area and Sahrawi-controlled zone), from Natural Earth's two areas (tools/disputes_facts.py keys them 'W. Sahara|Morocco' and 'W. Sahara|W. Sahara'). Before, one card covered both.
  - The two greys: the Sahrawi zone is the map's grey made 45% darker (light and dark themes); each area also carries its name as a map label.
  - Population: 2024 census figures taken from Wikidata (HCP's site wasn't tried); they sum exactly to the census total with the two Western Sahara regions.
  - Checked by screenshot: both areas grey in two shades with the berm dotted (light theme), the Moroccan-controlled area's card (light) and the Sahrawi zone's card (dark), and Casablanca-Settat's Arabic and Tifinagh names.
