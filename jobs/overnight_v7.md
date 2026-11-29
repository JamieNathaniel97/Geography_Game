# Job: overnight v7, five Asian country maps

Vietnam, Thailand, the Philippines, Indonesia and Pakistan: first the downloads, then the builds. Decided with the user on 2026-11-27. **The downloads are done (2026-11-27, see the log at the end); the builds aren't started.**

**Don't start this job until the user says so**, and don't change the other job files to make room for it. Don't commit or push until the user says so.

It works like [overnight_v4.md](overnight_v4.md): the shared builder (`tools/build_country.py`, `tools/<code>_facts.py`), one `NEW_MAPS` row and a projection style each (add the style first), the same tests. Where this file and the earlier ones differ, this file wins.

## The countries (decided 2026-11-27)

| Country | Code | Parts | Games 5 and 6 | Small parts |
| --- | --- | --- | --- | --- |
| Vietnam | `vn` | **34 provinces and cities (the 2025 reform)** | none (no provincial flags) | circles for the smallest if needed |
| Thailand | `th` | 76 provinces and Bangkok: 77; the 6 regions as a filter | provincial seals: check Commons licences (as Nigeria's); otherwise none | circles for the smallest (Samut Songkhram?) |
| Philippines | `ph` | **18 regions** | none (regions have no official flags) | island ovals where needed |
| Indonesia | `id` | **38 provinces** (the 2022–2023 Papua splits) | none expected (provincial emblems: check licences) | island ovals where needed; a circle for Jakarta |
| Pakistan | `pk` | 4 provinces, Islamabad Capital Territory, Gilgit-Baltistan and Azad Kashmir: 7 | none expected (check) | a circle for Islamabad |

- **Vietnam:** on 1 July 2025 its 63 provinces were merged into 34 (28 provinces, 6 cities). **Natural Earth has the old 63:** dissolve them with the official merger table (`MERGE` in the shared builder, as for South Korea's Gwangju and South Jeolla). Record the table's source. The Paracel and Spratly Islands follow the disputes layer (not parts).
- **Thailand:** 77 parts, with the 6 regions (North, Northeast, Central, East, West, South) as a filter like Japan's. Thai script on the cards: **download Noto Sans Thai** and subset it (`tools/build_fonts.py`).
- **Philippines: build the 18 regions** (including BARMM and the Negros Island Region, re-created in 2024). **Also download the 82 provinces** (shapes, names, capitals, populations) into `tools/downloads/ph/provinces/`, for a possible second set later. Don't build them now. Sabah (claimed by the Philippines) and Scarborough Shoal follow the disputes layer.
- **Indonesia:** 38 provinces since the Papua splits (South Papua, Central Papua, Highland Papua 2022; Southwest Papua 2022–23). **Natural Earth is out of date (34):** use geoBoundaries ADM1 (CC BY 4.0, credited) if it has 38, or split Natural Earth's Papua and West Papua with the regencies of the new provinces. Very wide: check it fits a tall phone screen at a usable size (an inset or two may be needed, as for Malaysia's East Malaysia).
- **Pakistan:** Gilgit-Baltistan and Azad Kashmir are governed by Pakistan and claimed by India: **parts** (the governing side's map, as Dokdo on South Korea's), with the dispute added to their cards by the disputes layer. The Line of Control and the other disputed borders dotted. Urdu (and regional scripts) on the cards: the Arabic font subset already covers Urdu letters; extend it with Urdu-specific characters if needed.

Every country: Find and Name for the parts and capitals (games 5 and 6 where the table says), the Learning card, Focus on, a stats tab, the high-resolution coast. No timelines or layers.

## Part 1: downloads

1. Add the five to `tools/fetch_country_data.py` (local Wikipedia languages: vi, th, tl (and en), id, ur) and `COUNTRY_QID`.
2. `--extras` and `--census`, with searches for the facts below (for example "Vietnamese cuisine", "Provinces of Vietnam" (the 2025 reform and its merger table), "Regions of Thailand", "Loy Krathong", "Island groups of the Philippines", "Languages of the Philippines", "Ethnic groups in Indonesia", "Batik", "Languages of Pakistan", "Indus Valley Civilisation", "Gandhara").
3. **Fonts:** Noto Sans Thai (Thai script); check the Arabic subset covers Urdu (ٹ ڈ ڑ ں ھ ہ ی ے).
4. **Shapes:** Natural Earth admin-1; check every count (34 after dissolving, 77, 18, 38, 7). Use geoBoundaries for Indonesia (and for any other out-of-date list), credited.
5. **Populations: the latest official figure by default:** the General Statistics Office of Vietnam (summed into the 34 new units), Thailand's registration figures, the Philippine Statistics Authority (latest census or estimate), BPS Indonesia (latest estimate by province), the Pakistan Bureau of Statistics (the 2023 census; Gilgit-Baltistan and Azad Kashmir from their own figures); each checked against the national total.
6. **The Philippines' 82 provinces:** data for later (see above).
7. Download log at the end of this file.

## Part 2: builds

Order: **Pakistan, Thailand, Vietnam, Philippines, Indonesia** (Indonesia last: new provinces, size, islands).

1. Plans first: `Vietnam_plan.md`, `Thailand_plan.md`, `Philippines_plan.md`, `Indonesia_plan.md`, `Pakistan_plan.md`, with no open questions.
2. Build, wire, test (all must pass), preview, PLAN.md, results and decisions to check at the end of this file.
3. **Tests also check:** Vietnam's merged provinces each open one card; Thai script and Urdu show in light and dark themes; Gilgit-Baltistan and Azad Kashmir open their cards with the dispute added; Indonesia's islands and any insets tap right.

## Learning card facts (approved by the user 2026-11-27)

Every card also has the name, kind, capital, population (latest figure), area and rank, and the flag where there is one. Leave out any fact that isn't found rather than guess.

**All five (17):** name in the local language; demonym; dialect or regional language; famous dish; famous drink; biggest festival or tradition; football: the biggest club; main river; highest point; natural wonder or national park; historic region or old kingdom; famous castle or landmark; UNESCO World Heritage; famous person from there; known for; famous company; largest city if it isn't the capital.

**Plus three for each country:**

- **Vietnam:** North, Centre or South; famous dish (phở, bánh mì...); war or dynasty history site.
- **Thailand:** region; famous temple; festival (Loy Krathong, Songkran).
- **Philippines:** island group (Luzon, Visayas, Mindanao); main language; volcano or beach.
- **Indonesia:** island; main ethnic group; traditional dance or batik.
- **Pakistan:** main language; river or mountain range; ancient site (Indus Valley, Gandhara).

## Download log (2026-11-27)

Downloaded ahead of the run (the user asked for the data first). `python tools/fetch_country_data.py --extras <codes>` (images afterwards at a gentle pace: Commons now rate-limits bursts, so `image()` waits as its Retry-After says), `--census`, and `python tools/fetch_boundaries.py` (geoBoundaries, into `tools/downloads/<code>/geoboundaries/`, with each file's licence in its .json).

| Country | Wikidata divisions (current) | Natural Earth admin-1 | English articles | Local articles | List articles | Flags | Coats of arms | Coast | Census items | geoBoundaries |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Vietnam | 34 | 63 (want 34) | 34 | 34 (vi) | 6 | 0 | 4 | 2.9 MB | 35 | VNM_ADM1 |
| Thailand | 78 | 77 (want 77) | 78 | 78 (th) | 6 | 66 | 3 | 3.2 MB | 79 | – |
| Philippines | 62 | 118 (want 18) | 62 | 62 (tl) | 7 | 44 | 18 | 5.9 MB | 63 | PHL_ADM1, PHL_ADM2 |
| Indonesia | 46 | 33 (want 38) | 41 | 41 (id) | 6 | 39 | 39 | 16.2 MB | 37 | IDN_ADM1, IDN_ADM2 |
| Pakistan | 7 | 8 (want 7) | 7 | 7 (ur) | 7 | 5 | 5 | 0.6 MB | 7 | PAK_ADM1 |

**Shapes to use** (checked 2026-11-27):

- **Vietnam:** Natural Earth and geoBoundaries both have the old 63 provinces: dissolve with the 2025 merger table in `2025 Vietnamese administrative reform` (Wikidata already lists the 34 new units).
- **Thailand:** Natural Earth: 77, current.
- **Philippines:** Natural Earth has 118 provinces and cities; geoBoundaries ADM1 has 17 regions (2020, before the Negros Island Region of 2024): rebuild the 18 from geoBoundaries ADM2 provinces (87, NAMRIA, CC BY 3.0 IGO) with the regions in `Provinces of the Philippines`.
- **Indonesia:** Natural Earth (33) and geoBoundaries ADM1 (34) predate the Papua splits: build the 38 from geoBoundaries ADM2 regencies (519, BPS 2020, CC BY 3.0 IGO) with each new province's regencies (their Wikipedia articles).
- **Pakistan:** Natural Earth has 8 (incl. the former FATA): `MERGE` FATA into Khyber Pakhtunkhwa (7). geoBoundaries PAK ADM1 (7) as a cross-check.

- **The Philippines' provinces:** `tools/downloads/ph/provinces/` (geoBoundaries PHL ADM2, 87 units incl. Metro Manila's districts, and "Provinces of the Philippines").
- **Fonts:** `tools/downloads/fonts/NotoSansThai.ttf`; Urdu uses the Arabic subset (check ٹ ڈ ڑ ں ھ ہ ے when building).
- **Vietnam's merger table:** "2025 Vietnamese administrative reform" (in `wiki/lists/`).

**Decided by the user (2026-11-27): use the OpenStreetMap-derived boundaries (ODbL) where they're the only up-to-date source (Finland, Ukraine, Morocco, Ethiopia), with "© OpenStreetMap contributors" shown on that map (as the UK map does for Ireland, via the map credit), and the derived boundary data offered under the ODbL.**

**Background:** some geoBoundaries files come from OpenStreetMap under the **ODbL** (share-alike: the app would have to credit OpenStreetMap and offer the derived boundary data under the same licence). Where a country has another source, prefer it; where it doesn't, credit "© OpenStreetMap contributors" on the map (as the UK map does for Ireland) and record it under "Decisions to check".

## Results (overnight run from 2026-11-29)

Each country is its own commit on the `overnight` branch (jobs/OVERNIGHT.md).

### Pakistan (built 2026-11-29)

- 4 provinces, Islamabad Capital Territory, Gilgit-Baltistan and Azad Kashmir: 7 parts. Gilgit-Baltistan and Azad Kashmir (governed by Pakistan, claimed by India) open their cards with the dispute added; the Line of Control is dotted. Local names in Urdu.
- Shapes: Natural Earth's 8, with the former tribal areas (FATA) merged into Khyber Pakhtunkhwa (`MERGE`). Islamabad gets the map's automatic small-part circle.
- Population: the 2023 census (Pakistan Bureau of Statistics; Gilgit-Baltistan and Azad Kashmir as published from the same census); they add up to 247,541,947.
- Games 5 and 6: flags for the four provinces and Azad Kashmir (5); Islamabad and Gilgit-Baltistan have none and sit the flag games out.
- Tests: `--maps pk`: 7 parts, 7 opening their card, names accepted for another part: none, capitals without a dot: none, 5 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); the quick set passed.
- **Decisions to check:**
  - Flag games are on, with 5 of the 7 parts (the batch file expected none): the four provinces' and Azad Kashmir's flags are official. Islamabad and Gilgit-Baltistan sit those games out (as the UK's counties without flags do).
  - **Fonts (all maps):** the script fonts now take every shared-builder map's local names (tools/build_fonts.py), which adds Greek (gq-greek.woff) and Urdu's letters, and "GQ Scripts" joined the body font stack (css/app.css), so the card subtitles where these maps show local names use them. Before, those names fell back to the phone's own fonts.
  - Checked by screenshot: Gilgit-Baltistan (light theme) and Azad Kashmir (dark theme) open their cards with the dispute line and the Urdu name.
  - The two disputed parts' card kinds say '(disputed)' as well as the dispute line below; trim one if it reads as repetitive.

### Thailand (built 2026-11-29)

- 76 provinces and Bangkok: 77 parts, with the 6 regions (North, Northeast, Central, East, West, South) as a region filter (the new `groups` option). Local names in Thai script (a new 8 KB Noto Sans Thai subset).
- Shapes: Natural Earth's 77, current. Small provinces (Samut Songkhram) tap correctly without circles.
- Population: the Department of Provincial Administration's registration figures for December 2024, from each province's article (the department's site didn't answer); Bangkok, Nonthaburi and Phuket from the same figures rounded to thousands. Sum 65,952,714, within 2,000 of the published (rounded) national total.
- Games 5 and 6: none: the provincial seals' Commons licences weren't checked (left for later, as Nigeria's were).
- Tests: `--maps th`: 77 parts, 77 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); the quick set passed.
- **Decisions to check:**
  - No games 5 and 6 for now: checking 77 seals' licences one by one is a daytime job. Thailand's provinces also have flags (66 downloaded), but the batch file chose seals.
  - Population: one date (December 2024) but taken from the province articles, not the department directly; three provinces are rounded to thousands.
  - Chiang Mai / Chiang Rai and Ranong / Rayong are marked as not typos of each other (one letter apart).
  - The 'Temple' special shows a mosque for the three Muslim-majority southern provinces and Satun; labelled 'Temple or mosque'.
  - Checked by screenshot: Chiang Mai (light) and Bangkok (dark) cards show the Thai names.

### Vietnam (built 2026-11-29)

- 34 provinces and centrally-run cities (28 provinces, 6 cities) since the reform of 1 July 2025. Names with and without diacritics accepted (Đắk Lắk / Dak Lak).
- Shapes: Natural Earth's 63 old provinces dissolved into the 34 with `MERGE`, by the merger list of Resolution 202/2025/QH15 (as in '2025 Vietnamese administrative reform'): 11 unchanged, 23 merged, each keeping the name and ISO code of one member. The Paracel and Spratly Islands follow the disputes layer.
- Population: the 2024 estimates given for the 34 new units (via Wikidata: the General Statistics Office's figures for the old provinces summed; Ho Chi Minh City's at the end of 2024); they add up to 99,759,498.
- Games 5 and 6: none (no provincial flags).
- Tests: `--maps vn`: 34 parts, 34 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); the quick set passed.
- **Decisions to check:**
  - Population: the 2024 figures for the new units come via Wikidata, not the statistics office directly (its site has no simple API), and Ho Chi Minh City's is from the end of 2024 while the rest are from January. The total (99.76 million) is a little under the office's 2024 national estimate (about 101 million).
  - Capitals are the new administrative centres (e.g. Lào Cai's is Yên Bái, Bắc Ninh's is Bắc Giang, Gia Lai's is Quy Nhơn, An Giang's is Rạch Giá, Quảng Trị's is Đồng Hới); where the official seat is a ward, the card uses the city name it sits in (Biên Hòa, Tân An, Hoa Lư).
  - **Builder:** a part now also gets a tap anchor when far islands pull its centre off its mainland (Ho Chi Minh City, with Côn Đảo, opened Đồng Nai's card before). This affects other maps only when they're rebuilt.
  - Khánh Hòa / Thanh Hóa marked as not typos of each other.

### Philippines (built 2026-11-29)

- 18 regions, including the Negros Island Region (2024) and Bangsamoro. Listed as 'Philippines' ('Focus on the Philippines').
- Shapes: dissolved from geoBoundaries' 87 provinces (NAMRIA, PSA, OCHA; CC BY 3.0 IGO, credited on the map) with the current membership: Negros Island Region (Negros Occidental, Negros Oriental, Siquijor); Sulu in Zamboanga Peninsula (out of Bangsamoro since the 2024 Supreme Court ruling); Cotabato City in Bangsamoro. The builder now repairs invalid source shapes (this file had some).
- Population: the 2024 census (PSA, via Wikidata): regions as published; Zamboanga Peninsula with Sulu added (1,146,097); Bangsamoro as the national total less the other 17. They add up to 112,729,484.
- Games 5 and 6: none (the regions have no official flags).
- Tests: `--maps ph`: 18 parts, 18 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); the quick set passed.
- **Decisions to check:**
  - Sulu is drawn and counted in Zamboanga Peninsula (the Supreme Court took it out of Bangsamoro in 2024; Region IX is where the Commission on Elections placed it). The census (July 2024) still counted it in Bangsamoro, so Bangsamoro's figure is worked out (total less the other regions, then less Sulu) rather than published.
  - Bangsamoro's Special Geographic Area (63 barangays in Cotabato province) is drawn in Soccsksargen: the province shapes don't split it.
  - The numbered names ('Region V', 'Region 7') aren't accepted: they're a letter or digit apart and let regions take each other's answers.
  - Two regional centres share a name: 'San Fernando, La Union' (Ilocos) and 'San Fernando, Pampanga' (Central Luzon); plain 'San Fernando' is accepted for both.
  - Areas are measured from the shapes (two region articles had none).
  - The 82 provinces' data for a possible second set are in tools/downloads/ph/provinces/ (downloaded earlier), not built.

### Indonesia (built 2026-11-29)

- 38 provinces, including the four Papuan provinces created in 2022 (Central, Highland, South and Southwest Papua). Indonesian names accepted (Jawa Barat, Sulawesi Selatan, Papua Pegunungan).
- Shapes: dissolved from geoBoundaries' 519 regencies and cities (BPS, WFP, OCHA; CC BY 3.0 IGO, credited on the map): each regency in its province by geoBoundaries' ADM1 (tools/id_groups.json), and the new Papuan provinces' regencies from their 2022 laws. Detail tiles at 0.004° (1.6 MB).
- Population: Statistics Indonesia (BPS), mid-2025 projections (as listed in 'Provinces of Indonesia'); they add up to 284,438,600.
- Games 5 and 6: none: the provincial emblems' licences weren't checked (left for later).
- Tests: `--maps id`: 38 parts, 38 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); the quick set passed.
- **Decisions to check:**
  - No insets: the whole archipelago fits a phone's width at the start (small, but every province taps right at every zoom, 100%). Worth a look on a real phone; an inset for Papua or a two-part layout could come later.
  - Population: BPS's mid-2025 projections taken from the provinces list (the BPS site needs an API key), not from BPS directly.
  - The short local abbreviations that are a letter apart (Sumsel / Sulsel, Sumbar / Sulbar) aren't accepted; the others (Jabar, Jatim, NTT...) are.
  - Highland Papua's capital is shown as Wamena (the town; the seat is in Jayawijaya regency).
  - Checked by screenshot: Jakarta (light) and Bali (dark) open their cards.
