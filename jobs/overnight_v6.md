# Job: overnight v6, five Southern and Eastern European country maps

Greece, Turkey, Ukraine, Romania and Hungary: first the downloads, then the builds. Decided with the user on 2026-11-27. **The downloads are done (2026-11-27, see the log at the end); the builds aren't started.**

**Don't start this job until the user says so**, and don't change the other job files to make room for it. Don't commit or push until the user says so.

It works like [overnight_v4.md](overnight_v4.md) and [overnight_v5.md](overnight_v5.md): the shared builder (`tools/build_country.py`, `tools/<code>_facts.py`), one `NEW_MAPS` row and a projection style each (add the style first), the same tests. Where this file and the earlier ones differ, this file wins.

## The countries (decided 2026-11-27)

| Country | Code | Parts | Games 5 and 6 | Small parts |
| --- | --- | --- | --- | --- |
| Greece | `gr` | 13 regions (periféries); Mount Athos (autonomous monastic state) as a circle | none (regions have no official flags): check | a circle for Mount Athos; island ovals if needed |
| Turkey | `tr` | **81 provinces** (iller); the 7 geographic regions as a filter | none expected (provinces have logos): check | circles for any too small to tap (Yalova, Kilis?) |
| Ukraine | `ua` | 24 oblasts, Kyiv city, the Autonomous Republic of Crimea and Sevastopol: 27 | flags (all official) | circles for Kyiv and Sevastopol |
| Romania | `ro` | 41 counties (județe) and Bucharest: 42 | none (most counties have only arms): use coats of arms if all 41 are on Commons | a circle for Bucharest (inside Ilfov) |
| Hungary | `hu` | 19 counties (megyék) and Budapest: 20 | coats of arms (official) | a circle for Budapest if needed |

- **Greece:** Mount Athos is self-governing under Greek sovereignty: a circle, tappable, its own short card (like Italy's Vatican City but part of the country; it sits in the games or not: judgement call, record it). The many islands: use island ovals where a region is mostly islands and too small (the Ionian Islands, the North and South Aegean).
- **Turkey: build all 81 provinces**, with the 7 geographic regions (Marmara, Aegean, Mediterranean, Black Sea, Central Anatolia, Eastern Anatolia, Southeastern Anatolia) as a region filter like Japan's. **Also download the 12 statistical regions (NUTS 1 / İBBS-1)** (membership table, names, populations) into `tools/downloads/tr/regions/`, for a possible second set later. Don't build them now. Turkey spans Europe and Asia: list it under both, like Russia.
- **Ukraine:** the internationally recognised borders, with Crimea and Sevastopol as parts. **The occupied areas use the disputes layer** (data/disputes.json: Crimea, and the occupied parts of Donetsk and Luhansk): a dotted outline, and the parts' own cards get the dispute added (the rule since 2026-11-27: a dispute over a part with its own card adds to that card). Check whether the disputes layer needs updating for the occupied parts of Zaporizhzhia and Kherson (Natural Earth's list may only have Crimea, Donetsk and Luhansk): if so, add them to `tools/disputes_facts.py` with a source, and record it. Names: Ukrainian and English forms (Kyiv / Kiev, Kharkiv / Kharkov, Odesa / Odessa), the Ukrainian spellings shown.
- **Romania:** Bucharest is a separate municipality inside Ilfov County: a circle.
- **Hungary:** Budapest is separate from Pest County: a circle if needed.

Every country: Find and Name for the parts and capitals (games 5 and 6 where the table says), the Learning card, Focus on, a stats tab, the high-resolution coast. No timelines or layers.

## Part 1: downloads

1. Add the five to `tools/fetch_country_data.py` (local Wikipedia languages: el, tr, uk, ro, hu) and `COUNTRY_QID`.
2. `--extras` and `--census`, with searches for the facts below (for example "Greek mythology", "Greek islands", "Geographical regions of Turkey", "Hittites", "Turkish cuisine", "Historical regions of Ukraine", "Ukrainian cuisine", "Historical regions of Romania", "Painted churches of northern Moldavia", "Wine regions of Hungary", "Thermal baths in Hungary").
3. **Fonts:** Greek and Cyrillic are already covered by the Noto Sans subset (`tools/build_fonts.py`: extend its Greek range if needed; Cyrillic exists).
4. **Shapes:** Natural Earth admin-1; check every count (13, 81, 27, 42, 20). Greece's regions came in 2011: check Natural Earth has them, not the old prefectures.
5. **Populations: the latest official figure by default:** ELSTAT, TurkStat (ADNKS, latest year), the State Statistics Service of Ukraine (**its last reliable figures are from 1 January 2022**: use those and say so on the cards), INS Romania, KSH Hungary; each checked against the national total.
6. **Turkey's 12 statistical regions:** data for later (see above).
7. Download log at the end of this file.

## Part 2: builds

Order: **Hungary, Romania, Greece, Ukraine, Turkey** (Turkey last: 81 provinces).

1. Plans first: `Greece_plan.md`, `Turkey_plan.md`, `Ukraine_plan.md`, `Romania_plan.md`, `Hungary_plan.md`, with no open questions.
2. Build, wire, test (all must pass), preview, PLAN.md, results and decisions to check at the end of this file.
3. **Tests also check:** the occupied areas of Ukraine show the dotted outline and add the dispute to the oblast cards; Mount Athos opens its own card; Turkey's region filter works.

## Learning card facts (approved by the user 2026-11-27)

Every card also has the name, kind, capital, population (latest figure), area and rank, and the flag or coat of arms where there is one. Leave out any fact that isn't found rather than guess.

**All five (17):** name in the local language; demonym; dialect or regional language; famous dish; famous drink; biggest festival or tradition; football: the biggest club; main river; highest point; natural wonder or national park; historic region or old kingdom; famous castle or landmark; UNESCO World Heritage; famous person from there; known for; famous company; largest city if it isn't the capital.

**Plus three for each country:**

- **Greece:** ancient site or myth; island group; olive oil, feta or wine.
- **Turkey:** geographic region; ancient civilisation (Hittite, Greek, Byzantine, Ottoman); famous kebab or sweet.
- **Ukraine:** historic region (Galicia, Volhynia, Sloboda Ukraine...); occupied area or not (from the disputes layer); famous dish (borscht, varenyky).
- **Romania:** historic province (Transylvania, Wallachia, Moldavia...); castle or painted monastery; Carpathians or Danube Delta.
- **Hungary:** historic region; wine region (Tokaj, Eger); thermal bath or spa.

## Download log (2026-11-27)

Downloaded ahead of the run (the user asked for the data first). `python tools/fetch_country_data.py --extras <codes>` (images afterwards at a gentle pace: Commons now rate-limits bursts, so `image()` waits as its Retry-After says), `--census`, and `python tools/fetch_boundaries.py` (geoBoundaries, into `tools/downloads/<code>/geoboundaries/`, with each file's licence in its .json).

| Country | Wikidata divisions (current) | Natural Earth admin-1 | English articles | Local articles | List articles | Flags | Coats of arms | Coast | Census items | geoBoundaries |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Greece | 62 | 14 (want 13) | 61 | 59 (el) | 7 | 2 | 3 | 3.8 MB | 48 | – |
| Turkey | 81 | 81 (want 81) | 81 | 81 (tr) | 7 | 0 | 0 | 2.1 MB | 82 | TUR_ADM1 |
| Ukraine | 27 | 25 (want 27) | 27 | 27 (uk) | 7 | 27 | 27 | 1.5 MB | 28 | UKR_ADM1 |
| Romania | 42 | 42 (want 42) | 42 | 42 (ro) | 6 | 9 | 42 | 0.2 MB | 43 | – |
| Hungary | 43 | 43 (want 20) | 43 | 43 (hu) | 6 | 43 | 43 | 0.0 MB | 44 | HUN_ADM1 |

**Shapes to use** (checked 2026-11-27):

- **Greece:** Natural Earth: 13 regions + Mount Athos (the circle), current.
- **Turkey:** Natural Earth: 81, current (geoBoundaries TUR ADM1 is CC BY-SA: not needed).
- **Ukraine:** Natural Earth has 25: use geoBoundaries UKR ADM1 (27: the 24 oblasts, Kyiv, Crimea, Sevastopol; OpenStreetMap, **ODbL**) or add Kyiv/Sevastopol to Natural Earth's.
- **Romania:** Natural Earth: 41 counties + Bucharest, current.
- **Hungary:** Natural Earth has 19 counties + 23 cities with county rights + Budapest: `MERGE` each city into its county (20 parts).

- **Turkey's 12 statistical regions:** `tools/downloads/tr/regions/` ("NUTS statistical regions of Turkey", with each region's provinces).
- Greek and Cyrillic fonts: already in the Noto Sans subset (`tools/build_fonts.py`).

**Decided by the user (2026-11-27): use the OpenStreetMap-derived boundaries (ODbL) where they're the only up-to-date source (Finland, Ukraine, Morocco, Ethiopia), with "© OpenStreetMap contributors" shown on that map (as the UK map does for Ireland, via the map credit), and the derived boundary data offered under the ODbL.**

**Background:** some geoBoundaries files come from OpenStreetMap under the **ODbL** (share-alike: the app would have to credit OpenStreetMap and offer the derived boundary data under the same licence). Where a country has another source, prefer it; where it doesn't, credit "© OpenStreetMap contributors" on the map (as the UK map does for Ireland) and record it under "Decisions to check".

## Results (overnight run from 2026-11-29)

Each country is its own commit on the `overnight` branch (jobs/OVERNIGHT.md).

### Hungary (built 2026-11-29)

- 19 counties (megyék, now officially vármegyék) and Budapest: 20 parts. Names with and without accents, and with 'megye', are accepted.
- Shapes: Natural Earth's 19 counties and Budapest, with its 23 cities with county rights merged back into their counties (`MERGE`). Landlocked: Lake Balaton from the high-resolution shoreline.
- Population: Hungarian Central Statistical Office, 1 January 2025, via Eurostat (NUTS 3; the office's own site refused automated requests); they add up to the national total, 9,539,502.
- Games 5 and 6: the county coats of arms and Budapest's (20).
- Tests: `--maps hu`: 20 parts, 20 opening their card, names accepted for another part: none, capitals without a dot: none, 20 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); the quick set passed.
- **Decisions to check:**
  - Population from Eurostat (the statistics office's figures, 1 January 2025): the office's site (ksh.hu) refused automated requests, and 2026 figures weren't on Eurostat yet.
  - Pest County's capital is Érd, its largest town: the county is run from Budapest, outside it (the same rule as Norway's Akershus). The card says so.
  - No circle for Budapest: at 525 km² it taps correctly at every zoom (100%).
  - Budapest's card kind is 'Capital city'.

### Romania (built 2026-11-29)

- 41 counties (județe) and Bucharest: 42 parts. Names with and without diacritics accepted (Iași / Iasi), and the Hungarian names of the Székely Land seats.
- Shapes: Natural Earth's 41 counties and Bucharest, current. Bucharest, inside Ilfov, gets the map's automatic circle for small parts.
- Population: National Institute of Statistics, usually resident population on 1 January 2025, via Eurostat (NUTS 3); they add up to the national total, 19,043,151.
- Games 5 and 6: the county coats of arms and Bucharest's (42; only 9 counties have flags).
- Tests: `--maps ro`: 42 parts, 42 opening their card, names accepted for another part: none, capitals without a dot: none, 42 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); the quick set passed.
- **Decisions to check:**
  - Population from Eurostat (the institute's figures, 1 January 2025): the institute's TEMPO database has no simple open API.
  - Ilfov's capital is Buftea, its seat in law (the county council meets in Bucharest, outside it). The card says so.
  - Bucharest's circle is the map's automatic small-part circle (as Bogotá's), not a hand-placed one.
  - Historic provinces as the card's special: border counties name both (Arad: Crișana and Banat; Satu Mare: Crișana and Maramureș; Sălaj: Transylvania and Crișana).

### Greece (built 2026-11-29)

- 13 regions (periféries) and Mount Athos: 14 parts. Latin transliterations accepted (Attiki, Kriti, Peloponnisos).
- Shapes: Natural Earth's 13 regions (the 2011 map) and Mount Athos, current. Mount Athos gets the map's automatic small-part circle; the island regions tap correctly without ovals.
- Population: ELSTAT, 1 January 2025, via Eurostat (NUTS 2); Mount Athos is its 2021 census figure (1,746), taken out of Central Macedonia. They add up to the national total, 10,372,335.
- Games 5 and 6: none (the regions have no official flags; only 2 flags and 3 arms were found).
- Tests: `--maps gr`: 14 parts, 14 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); the quick set passed.
- **Decisions to check:**
  - Mount Athos is a 14th part and sits in all the games (its capital Karyes too), with its own card ('Autonomous monastic state').
  - Population mixes years: the regions are ELSTAT's 1 January 2025 estimates (Eurostat), Mount Athos the 2021 census (no newer figure), subtracted from Central Macedonia whose figure includes it.
  - No island ovals: the Ionian Islands and the North and South Aegean tap correctly at every zoom (100%).
  - Greek-script names (Αττική) aren't accepted as answers (the answer matcher only takes Latin script); they show on the cards as the local name.

### Ukraine (built 2026-11-29)

- 24 oblasts, Kyiv, the Autonomous Republic of Crimea and Sevastopol: 27 parts, in the internationally recognised borders. Ukrainian spellings shown (Kyiv, Kharkiv, Odesa); the Russian-derived English forms accepted (Kiev, Kharkov, Odessa).
- Shapes: Natural Earth's 24 oblasts and Kyiv, plus Crimea and Sevastopol, which Natural Earth files under Russia: taken by their ISO codes with a new `EXTRA_ISO` builder option, so no OpenStreetMap (ODbL) data or credit was needed. The occupied areas are dotted from the world disputes layer (Crimea, and the 2014 lines in Donetsk and Luhansk), and tapping in them adds the dispute to the part's card.
- Population: State Statistics Service of Ukraine, 1 January 2022 (its last estimate before the full-scale invasion) for the 24 oblasts and Kyiv (41,167,335); Crimea (2,033,700) and Sevastopol (379,500) from the 2001 Ukrainian census, shown with that year. Total 43,580,535.
- Games 5 and 6: the official flags (27).
- Tests: `--maps ua`: 27 parts, 27 opening their card, names accepted for another part: none, capitals without a dot: none, 27 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); the quick set passed.
- **Decisions to check:**
  - **The occupied parts of Zaporizhzhia and Kherson (and the occupation beyond the 2014 lines in Donetsk and Luhansk) aren't on the disputes layer:** Natural Earth only has Crimea and the 2014 lines, and there's no open, citable boundary for a front line that keeps moving. Left as it is (waiting for data); the cards' 'Occupied?' fact says so in words.
  - The 'Occupied?' card facts are written from general knowledge up to mid-2026; the front may have moved since. Worth a read.
  - Population: 2022 is the last official figure; Crimea and Sevastopol use the 2001 census (each card shows its year). Sevastopol's figure is the city council area's (379,500), rounded as published.
  - Kyiv Oblast's capital is Bila Tserkva, its largest town (it is run from Kyiv, outside it), the same rule as Akershus and Pest. Donetsk Oblast's is Kramatorsk, where its administration has sat since 2014 (Donetsk accepted).
  - Builder: a per-part `popYear` (for Crimea and Sevastopol) and `EXTRA_ISO` were added to tools/build_country.py.

### Turkey (built 2026-11-29)

- 81 provinces (iller), with the 7 geographic regions (Marmara, Aegean, Mediterranean, Central Anatolia, Black Sea, Eastern Anatolia, Southeastern Anatolia) as a region filter on the country page. Names with and without Turkish letters accepted (Şanlıurfa / Sanliurfa, Urfa). Listed under Europe and Asia.
- Shapes: Natural Earth's 81 provinces, current.
- Population: TurkStat, the address-based register on 31 December 2024, via Eurostat (NUTS 3, dated 1 January 2025); they add up to the national total, 85,664,944.
- Games 5 and 6: none (the provinces have logos, not flags or arms).
- Tests: `--maps tr`: 81 parts, 81 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); the quick set passed.
- **Decisions to check:**
  - **New app feature: a country map's own region filter.** Japan's region filter (the model the batch file named) no longer exists in the app, so I added a general one: a `groups` list on a `NEW_MAPS` row, offered as buttons in the country page's Region picker (wrapping onto two rows), each a game region like England or Scotland on the UK map. The games of one region grey out the rest of the map but don't zoom in on it (the UK's regions have hand-set views; these don't yet).
  - Population: TurkStat's end-2024 register (the end-2025 figures weren't on Eurostat yet); the card shows 2024.
  - Each province is in one geographic region, by the usual assignment (a few provinces straddle two in reality).
  - Kocaeli's capital is İzmit, Sakarya's Adapazarı and Hatay's Antakya (the provincial seats), with the province names accepted for the province only.
  - The 12 statistical regions were downloaded earlier (tools/downloads/tr/regions/) and aren't built, as the batch file says.
