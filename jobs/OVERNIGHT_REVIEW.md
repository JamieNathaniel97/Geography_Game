# Overnight review (from the night of 2026-11-29)

What the overnight run did, for the user to check in the morning ([OVERNIGHT.md](OVERNIGHT.md) has the queue and the
rules). Each built country is **its own commit on the `overnight` branch**, not pushed: keep the ones you like, drop
any you don't. The preview is kept up to date: https://claude.ai/artifact/FozfGxc5xd1StWG7MZaAnf

**How to read it:** each country has what was built, its tests and their results, **decisions to check** (judgement
calls, with the alternative), **waiting for data** (parts ready to drop in) and **problems**.

(The earlier review, the night of 2026-11-18, is in git history.)

## Summary

**Full test run (`python tests/run.py --full`, after the last country): 1026 passed, 0 failed** (every map's 14 checks,
plus the quick set). CACHE bumped once to `gaia-quest-v87` and the manifest regenerated (2,801 files). Nothing pushed.

**Built: 22 countries, batches v5 to v8** (you changed the scope mid-run: finish v7, do v8, then stop; v9 to v12 are
left for another night). One commit each on `overnight`, in this order: Estonia, Lithuania, Latvia, Iceland, Denmark,
Finland, Norway (v5); Hungary, Romania, Greece, Ukraine, Turkey (v6); Pakistan, Thailand, Vietnam, the Philippines,
Indonesia (v7); Saudi Arabia, Iran, Ethiopia, Kenya, Morocco (v8). Each is on the preview.

**Most worth a look first:**

1. **Morocco and Western Sahara**: 11 parts (Dakhla left out, Laâyoune-Sakia El Hamra cut to its Tarfaya part);
   Western Sahara in two greys with the berm dotted and two dispute cards, and the world map now has the two cards too.
2. **Ukraine**: the areas occupied since 2022 aren't on the disputes layer (no open boundary to cite); the cards'
   "Occupied?" facts are from general knowledge up to mid-2026.
3. **Ethiopia**: the four southern regions are split from woredas with gaps in the zone file: borders approximate.
4. **New app features**: a region filter for a country map (`groups`: Turkey's 7 regions, Thailand's 6) on the country
   page; script fonts for every map's local names (Greek, Urdu, Thai, Amharic, Tifinagh added) and "GQ Scripts" in
   the body font stack; a darker grey for a shaded disputed area.
5. **Capitals run from outside the part** use the largest town or the seat in practice: Akershus (Lillestrøm), Pest
   (Érd), Kyiv Oblast (Bila Tserkva), Oromia (Adama), Ilfov (Buftea, its seat in law), Laâyoune-Sakia El Hamra (Tarfaya).
6. **Old or indirect populations**: Iran (2016 census), Ukraine (2022, Crimea and Sevastopol 2001), Ethiopia (2025
   projection, no census since 2007); several taken via Eurostat, Wikidata or Wikipedia lists where the statistics
   office's own site didn't answer (each noted below).
7. **Games 5 and 6 left off for licence checks**: Thailand (seals), Indonesia (emblems), Kenya (flags and seals).
8. **Preview**: the detail tiles of the 19 maps live before tonight were removed from the preview only (you agreed).

**Builder changes** (tools/build_country.py): EXTRA_A3 (Åland), EXTRA_ISO (Crimea, Sevastopol), per-part popYear,
anchors for parts whose islands pull the centre off the mainland, repair of invalid SHAPES geometry, SHAPES skip, CUT,
DISPUTED brk and shade. New tools: tools/make_et_regions.py; tools/id_groups.json (Indonesia's regencies).

## Countries

(Filled in as each country is built.)

### Estonia (overnight_v5)

**Built and committed.** 15 counties, flag games, Learning cards (Estonia's extra facts: islands or manor, song festival,
tech), the detail level (3 tiles). Population: Statistics Estonia, 1 January 2026, adding up exactly to 1,360,745.

- **Tests:** `--maps ee`: 15 parts, all open their card, no cross-matched names, all capitals dotted, 15 flags, tap accuracy
  100% (whole map, ×2.5, zoomed in). The quick set: 208 passed.
- **Decisions to check:** the 2026 population figures (newer than Wikidata's 2023–2024 mix, fetched from Statistics
  Estonia's API); Natural Earth's old county codes mapped to the current ones (`NE_FIX`); no demonyms on the cards.
- **Waiting for data:** none. **Problems:** none.

### Lithuania (overnight_v5)

**Built and committed.** **10 counties** (*apskritys*), shown as "Vilnius County" and so on ("Vilnius", "Vilniaus apskritis" and letters without their accents also count). No ovals or insets needed. Games 5 and 6: flags (all 10 counties have official flags). Population: Statistics Lithuania, resident population on 1 January 2026 (dataflow S3R167_M3010203, its open SDMX API); the counties add up to the national total, 2,887,592.

- **Tests:** `--maps lt`: 10 parts, 10 opening their card, names accepted for another part: none, capitals without a dot: none, 10 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - The 2026 population, from Statistics Lithuania's API directly (Wikidata stopped at 2023).
  - No demonyms on the cards (no settled English ones for the counties).
- **Waiting for data:** none. **Problems:** none.

### Latvia (overnight_v5)

**Built and committed.** **5 planning regions** (*plānošanas reģioni*): Riga, Kurzeme, Vidzeme, Latgale and Zemgale (also "Courland", "Semigallia", "Riga Planning Region" and so on). The capitals games use each region's main city (planning regions have no capital; the card says so). The 43 municipalities are downloaded for a possible second set. Games 5 and 6: none (the planning regions have no flags or arms). Population: 1 January 2026, the Central Statistical Bureau's figures for each municipality (via Wikidata: the bureau's own site didn't answer), added up by region: 1,845,096, the national total exactly.

- **Tests:** `--maps lv`: 5 parts, 5 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - The regions' current membership (the 2025 region articles) rather than the 2021 one: Riga Planning Region is now just Riga, Jūrmala and seven suburban municipalities (3,158 km²).
  - The capitals games use each region's main city (Riga, Liepāja, Valmiera, Daugavpils, Jelgava), with a note on the card; the alternative was to leave Latvia out of the capitals games.
  - Populations via Wikidata (the bureau's figures, 1 January 2026), as data.stat.gov.lv didn't answer from here.
  - A new map credit line for geoBoundaries (CC BY 4.0), shown on Latvia's map (NEW_MAPS `credit`, a new option).
- **Waiting for data:** none. **Problems:** none.

### Iceland (overnight_v5)

**Built and committed.** **8 regions** (*landshlutar*): the Capital Region, Southern Peninsula, Western Region, Westfjords, Northwestern, Northeastern, Eastern and Southern Regions (the Icelandic names count too). The capitals games use each region's main town (the regions have no official capital; the card says so). Games 5 and 6: none (the regions have no flags or arms). Population: Statistics Iceland, 1 January 2026 (table MAN02005, its open API), the municipalities added up by region: 394,324, the national total exactly.

- **Tests:** `--maps is`: 8 parts, 8 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - The capitals games use each region's main town (Reykjavík, Keflavík, Borgarnes, Ísafjörður, Sauðárkrókur, Akureyri, Egilsstaðir, Selfoss), with a note on the card; the alternative was to leave Iceland out of the capitals games.
  - Populations added up from the municipalities (a municipality's code starts with its region's digit), as Statistics Iceland has no regions table for 2026.
- **Waiting for data:** none. **Problems:** none.

### Denmark (overnight_v5)

**Built and committed.** **5 regions** (*regioner*): North Denmark, Central Denmark, Southern Denmark, the Capital Region and Zealand (the Danish names count too). Bornholm, part of the Capital Region, sits in a framed inset in the Kattegat. The Faroe Islands and Greenland are left off (not regions). Games 5 and 6: none (the regions have logos, not flags or arms; the downloaded logos aren't shown). Population: Statistics Denmark, 1 January 2026 (table FOLK1A, its open API); the regions add up to the national total, 6,025,603.

- **Tests:** `--maps dk`: 5 parts, 5 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - Bornholm in a framed inset in the Kattegat (as the plan suggested); the alternative, leaving it in place, made the map wide and small on a phone.
  - The capitals are the regional seats (Aalborg, Viborg, Vejle, Hillerød, Sorø), as on official lists; Copenhagen, Aarhus, Odense and Roskilde are on the cards as the largest cities.
  - The regions' logos (downloaded as their 'flags') aren't shown: no flag games.
- **Waiting for data:** none. **Problems:** none.

### Finland (overnight_v5)

**Built and committed.** 19 regions (maakunnat / landskap), Åland included; Finnish and Swedish names both accepted (Uusimaa / Nyland). Games 5 and 6: the regions' coats of arms (19). Population: Statistics Finland, 31 December 2025 (table 11ra, open API); the regions add up to the national total, 5,652,881.

- **Tests:** `--maps fi`: 19 parts, 19 opening their card, names accepted for another part: none, capitals without a dot: none, 19 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - Åland from Natural Earth's ALD (public domain) rather than geoBoundaries' OSM-based FIN ADM1 (ODbL): same 19 regions, no ODbL credit needed.
  - Natural Earth's Kymenlaakso / Päijät-Häme line is from before 2021 (Iitti moved to Päijät-Häme then); the populations and areas are current. A small area near Iitti is drawn in the old region.
  - No Åland oval: Åland's islands tap correctly at every zoom (100% tap accuracy), so it wasn't needed.
  - Åland's area is its land area (1,580 km²), not the sea round it. Its card kind is 'Autonomous region'.
  - Coats of arms for games 5 and 6 (the batch's choice); the downloaded regional flags (16 of 19) aren't used.
  - Detail tiles simplified at 0.0035° as for Sweden (2.1 MB).
- **Waiting for data:** none. **Problems:** none.

### Norway (overnight_v5)

**Built and committed.** 15 counties (fylker) from the 2024 reform; Svalbard, Jan Mayen and Bouvet Island left off. Sámi and Kven names accepted (Romsa, Finnmárku, Nordlánnda, Trööndelage). Games 5 and 6: the county coats of arms (15; Oslo's, the city's arms, downloaded tonight from Commons as it wasn't in the download set). Population: Statistics Norway, 1 January 2026 (table 07459, open API); the counties add up to the national total, 5,627,400.

- **Tests:** `--maps no`: 15 parts, 15 opening their card, names accepted for another part: none, capitals without a dot: none, 15 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - Natural Earth's old county lines are used: municipalities that changed county since 2018 (Røyken and Hurum to Akershus via Asker, Jevnaker and Lunner to Akershus, Svelvik to Buskerud, Halsa and Rindal to Trøndelag, Skånland to Troms) are drawn in their old county. Populations and areas are current. geoBoundaries only has the 2020 map (11), so it wasn't used.
  - Akershus's capital is Lillestrøm, its largest town: the county is run from Oslo, outside its own borders, and two 'Oslo' capitals would clash in the capitals games. The card says so.
  - Two-seat counties: Agder uses Kristiansand (Arendal accepted); Trøndelag uses Steinkjer (Trondheim accepted).
  - Oslo's coat of arms (St Hallvard) wasn't in the downloads: fetched from Commons (Oslo komm.svg, 500 px).
  - Oslo's card kind is 'County and city'.
- **Waiting for data:** none. **Problems:** none.

### Hungary (overnight_v6)

**Built and committed.** 19 counties (megyék, now officially vármegyék) and Budapest: 20 parts. Names with and without accents, and with 'megye', are accepted. Games 5 and 6: the county coats of arms and Budapest's (20). Population: Hungarian Central Statistical Office, 1 January 2025, via Eurostat (NUTS 3; the office's own site refused automated requests); they add up to the national total, 9,539,502.

- **Tests:** `--maps hu`: 20 parts, 20 opening their card, names accepted for another part: none, capitals without a dot: none, 20 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - Population from Eurostat (the statistics office's figures, 1 January 2025): the office's site (ksh.hu) refused automated requests, and 2026 figures weren't on Eurostat yet.
  - Pest County's capital is Érd, its largest town: the county is run from Budapest, outside it (the same rule as Norway's Akershus). The card says so.
  - No circle for Budapest: at 525 km² it taps correctly at every zoom (100%).
  - Budapest's card kind is 'Capital city'.
- **Waiting for data:** none. **Problems:** none.

### Romania (overnight_v6)

**Built and committed.** 41 counties (județe) and Bucharest: 42 parts. Names with and without diacritics accepted (Iași / Iasi), and the Hungarian names of the Székely Land seats. Games 5 and 6: the county coats of arms and Bucharest's (42; only 9 counties have flags). Population: National Institute of Statistics, usually resident population on 1 January 2025, via Eurostat (NUTS 3); they add up to the national total, 19,043,151.

- **Tests:** `--maps ro`: 42 parts, 42 opening their card, names accepted for another part: none, capitals without a dot: none, 42 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - Population from Eurostat (the institute's figures, 1 January 2025): the institute's TEMPO database has no simple open API.
  - Ilfov's capital is Buftea, its seat in law (the county council meets in Bucharest, outside it). The card says so.
  - Bucharest's circle is the map's automatic small-part circle (as Bogotá's), not a hand-placed one.
  - Historic provinces as the card's special: border counties name both (Arad: Crișana and Banat; Satu Mare: Crișana and Maramureș; Sălaj: Transylvania and Crișana).
- **Waiting for data:** none. **Problems:** none.

### Greece (overnight_v6)

**Built and committed.** 13 regions (periféries) and Mount Athos: 14 parts. Latin transliterations accepted (Attiki, Kriti, Peloponnisos). Games 5 and 6: none (the regions have no official flags; only 2 flags and 3 arms were found). Population: ELSTAT, 1 January 2025, via Eurostat (NUTS 2); Mount Athos is its 2021 census figure (1,746), taken out of Central Macedonia. They add up to the national total, 10,372,335.

- **Tests:** `--maps gr`: 14 parts, 14 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - Mount Athos is a 14th part and sits in all the games (its capital Karyes too), with its own card ('Autonomous monastic state').
  - Population mixes years: the regions are ELSTAT's 1 January 2025 estimates (Eurostat), Mount Athos the 2021 census (no newer figure), subtracted from Central Macedonia whose figure includes it.
  - No island ovals: the Ionian Islands and the North and South Aegean tap correctly at every zoom (100%).
  - Greek-script names (Αττική) aren't accepted as answers (the answer matcher only takes Latin script); they show on the cards as the local name.
- **Waiting for data:** none. **Problems:** none.

### Ukraine (overnight_v6)

**Built and committed.** 24 oblasts, Kyiv, the Autonomous Republic of Crimea and Sevastopol: 27 parts, in the internationally recognised borders. Ukrainian spellings shown (Kyiv, Kharkiv, Odesa); the Russian-derived English forms accepted (Kiev, Kharkov, Odessa). Games 5 and 6: the official flags (27). Population: State Statistics Service of Ukraine, 1 January 2022 (its last estimate before the full-scale invasion) for the 24 oblasts and Kyiv (41,167,335); Crimea (2,033,700) and Sevastopol (379,500) from the 2001 Ukrainian census, shown with that year. Total 43,580,535.

- **Tests:** `--maps ua`: 27 parts, 27 opening their card, names accepted for another part: none, capitals without a dot: none, 27 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - **The occupied parts of Zaporizhzhia and Kherson (and the occupation beyond the 2014 lines in Donetsk and Luhansk) aren't on the disputes layer:** Natural Earth only has Crimea and the 2014 lines, and there's no open, citable boundary for a front line that keeps moving. Left as it is (waiting for data); the cards' 'Occupied?' fact says so in words.
  - The 'Occupied?' card facts are written from general knowledge up to mid-2026; the front may have moved since. Worth a read.
  - Population: 2022 is the last official figure; Crimea and Sevastopol use the 2001 census (each card shows its year). Sevastopol's figure is the city council area's (379,500), rounded as published.
  - Kyiv Oblast's capital is Bila Tserkva, its largest town (it is run from Kyiv, outside it), the same rule as Akershus and Pest. Donetsk Oblast's is Kramatorsk, where its administration has sat since 2014 (Donetsk accepted).
  - Builder: a per-part `popYear` (for Crimea and Sevastopol) and `EXTRA_ISO` were added to tools/build_country.py.
- **Waiting for data:** an open boundary for the areas occupied since 2022 (Zaporizhzhia, Kherson, and beyond the 2014 lines in Donetsk and Luhansk). **Problems:** none.

### Turkey (overnight_v6)

**Built and committed.** 81 provinces (iller), with the 7 geographic regions (Marmara, Aegean, Mediterranean, Central Anatolia, Black Sea, Eastern Anatolia, Southeastern Anatolia) as a region filter on the country page. Names with and without Turkish letters accepted (Şanlıurfa / Sanliurfa, Urfa). Listed under Europe and Asia. Games 5 and 6: none (the provinces have logos, not flags or arms). Population: TurkStat, the address-based register on 31 December 2024, via Eurostat (NUTS 3, dated 1 January 2025); they add up to the national total, 85,664,944.

- **Tests:** `--maps tr`: 81 parts, 81 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - **New app feature: a country map's own region filter.** Japan's region filter (the model the batch file named) no longer exists in the app, so I added a general one: a `groups` list on a `NEW_MAPS` row, offered as buttons in the country page's Region picker (wrapping onto two rows), each a game region like England or Scotland on the UK map. The games of one region grey out the rest of the map but don't zoom in on it (the UK's regions have hand-set views; these don't yet).
  - Population: TurkStat's end-2024 register (the end-2025 figures weren't on Eurostat yet); the card shows 2024.
  - Each province is in one geographic region, by the usual assignment (a few provinces straddle two in reality).
  - Kocaeli's capital is İzmit, Sakarya's Adapazarı and Hatay's Antakya (the provincial seats), with the province names accepted for the province only.
  - The 12 statistical regions were downloaded earlier (tools/downloads/tr/regions/) and aren't built, as the batch file says.
- **Waiting for data:** none. **Problems:** none.

### Pakistan (overnight_v7)

**Built and committed.** 4 provinces, Islamabad Capital Territory, Gilgit-Baltistan and Azad Kashmir: 7 parts. Gilgit-Baltistan and Azad Kashmir (governed by Pakistan, claimed by India) open their cards with the dispute added; the Line of Control is dotted. Local names in Urdu. Games 5 and 6: flags for the four provinces and Azad Kashmir (5); Islamabad and Gilgit-Baltistan have none and sit the flag games out. Population: the 2023 census (Pakistan Bureau of Statistics; Gilgit-Baltistan and Azad Kashmir as published from the same census); they add up to 247,541,947.

- **Tests:** `--maps pk`: 7 parts, 7 opening their card, names accepted for another part: none, capitals without a dot: none, 5 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - Flag games are on, with 5 of the 7 parts (the batch file expected none): the four provinces' and Azad Kashmir's flags are official. Islamabad and Gilgit-Baltistan sit those games out (as the UK's counties without flags do).
  - **Fonts (all maps):** the script fonts now take every shared-builder map's local names (tools/build_fonts.py), which adds Greek (gq-greek.woff) and Urdu's letters, and "GQ Scripts" joined the body font stack (css/app.css), so the card subtitles where these maps show local names use them. Before, those names fell back to the phone's own fonts.
  - Checked by screenshot: Gilgit-Baltistan (light theme) and Azad Kashmir (dark theme) open their cards with the dispute line and the Urdu name.
  - The two disputed parts' card kinds say '(disputed)' as well as the dispute line below; trim one if it reads as repetitive.
- **Waiting for data:** none. **Problems:** none.

### Thailand (overnight_v7)

**Built and committed.** 76 provinces and Bangkok: 77 parts, with the 6 regions (North, Northeast, Central, East, West, South) as a region filter (the new `groups` option). Local names in Thai script (a new 8 KB Noto Sans Thai subset). Games 5 and 6: none: the provincial seals' Commons licences weren't checked (left for later, as Nigeria's were). Population: the Department of Provincial Administration's registration figures for December 2024, from each province's article (the department's site didn't answer); Bangkok, Nonthaburi and Phuket from the same figures rounded to thousands. Sum 65,952,714, within 2,000 of the published (rounded) national total.

- **Tests:** `--maps th`: 77 parts, 77 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - No games 5 and 6 for now: checking 77 seals' licences one by one is a daytime job. Thailand's provinces also have flags (66 downloaded), but the batch file chose seals.
  - Population: one date (December 2024) but taken from the province articles, not the department directly; three provinces are rounded to thousands.
  - Chiang Mai / Chiang Rai and Ranong / Rayong are marked as not typos of each other (one letter apart).
  - The 'Temple' special shows a mosque for the three Muslim-majority southern provinces and Satun; labelled 'Temple or mosque'.
  - Checked by screenshot: Chiang Mai (light) and Bangkok (dark) cards show the Thai names.
- **Waiting for data:** none. **Problems:** none.

### Vietnam (overnight_v7)

**Built and committed.** 34 provinces and centrally-run cities (28 provinces, 6 cities) since the reform of 1 July 2025. Names with and without diacritics accepted (Đắk Lắk / Dak Lak). Games 5 and 6: none (no provincial flags). Population: the 2024 estimates given for the 34 new units (via Wikidata: the General Statistics Office's figures for the old provinces summed; Ho Chi Minh City's at the end of 2024); they add up to 99,759,498.

- **Tests:** `--maps vn`: 34 parts, 34 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - Population: the 2024 figures for the new units come via Wikidata, not the statistics office directly (its site has no simple API), and Ho Chi Minh City's is from the end of 2024 while the rest are from January. The total (99.76 million) is a little under the office's 2024 national estimate (about 101 million).
  - Capitals are the new administrative centres (e.g. Lào Cai's is Yên Bái, Bắc Ninh's is Bắc Giang, Gia Lai's is Quy Nhơn, An Giang's is Rạch Giá, Quảng Trị's is Đồng Hới); where the official seat is a ward, the card uses the city name it sits in (Biên Hòa, Tân An, Hoa Lư).
  - **Builder:** a part now also gets a tap anchor when far islands pull its centre off its mainland (Ho Chi Minh City, with Côn Đảo, opened Đồng Nai's card before). This affects other maps only when they're rebuilt.
  - Khánh Hòa / Thanh Hóa marked as not typos of each other.
- **Waiting for data:** none. **Problems:** none.

### Preview artifact full (from Vietnam on)

The preview artifact holds at most 512 files and was at 507 after Thailand. **Resolved (you said yes, 2026-11-29):** the detail tiles of the 19 maps live before tonight (Argentina, Brazil, Chile, Mexico, Japan, Colombia, Peru, New Zealand, South Africa, Italy, France, Spain (both sets), Germany, Egypt, Malaysia, Nigeria, South Korea, Poland: 151 files) were removed from the preview only (preview version 142); the real app and the repo keep them. Those maps just don't sharpen when zoomed right in on the preview. Vietnam's detail tiles went back up.

**Scope changed (you, 2026-11-29): finish v7, do v8, then stop** (v9–v12 left for another night).

### Philippines (overnight_v7)

**Built and committed.** 18 regions, including the Negros Island Region (2024) and Bangsamoro. Listed as 'Philippines' ('Focus on the Philippines'). Games 5 and 6: none (the regions have no official flags). Population: the 2024 census (PSA, via Wikidata): regions as published; Zamboanga Peninsula with Sulu added (1,146,097); Bangsamoro as the national total less the other 17. They add up to 112,729,484.

- **Tests:** `--maps ph`: 18 parts, 18 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - Sulu is drawn and counted in Zamboanga Peninsula (the Supreme Court took it out of Bangsamoro in 2024; Region IX is where the Commission on Elections placed it). The census (July 2024) still counted it in Bangsamoro, so Bangsamoro's figure is worked out (total less the other regions, then less Sulu) rather than published.
  - Bangsamoro's Special Geographic Area (63 barangays in Cotabato province) is drawn in Soccsksargen: the province shapes don't split it.
  - The numbered names ('Region V', 'Region 7') aren't accepted: they're a letter or digit apart and let regions take each other's answers.
  - Two regional centres share a name: 'San Fernando, La Union' (Ilocos) and 'San Fernando, Pampanga' (Central Luzon); plain 'San Fernando' is accepted for both.
  - Areas are measured from the shapes (two region articles had none).
  - The 82 provinces' data for a possible second set are in tools/downloads/ph/provinces/ (downloaded earlier), not built.
- **Waiting for data:** none. **Problems:** none.

### Indonesia (overnight_v7)

**Built and committed.** 38 provinces, including the four Papuan provinces created in 2022 (Central, Highland, South and Southwest Papua). Indonesian names accepted (Jawa Barat, Sulawesi Selatan, Papua Pegunungan). Games 5 and 6: none: the provincial emblems' licences weren't checked (left for later). Population: Statistics Indonesia (BPS), mid-2025 projections (as listed in 'Provinces of Indonesia'); they add up to 284,438,600.

- **Tests:** `--maps id`: 38 parts, 38 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - No insets: the whole archipelago fits a phone's width at the start (small, but every province taps right at every zoom, 100%). Worth a look on a real phone; an inset for Papua or a two-part layout could come later.
  - Population: BPS's mid-2025 projections taken from the provinces list (the BPS site needs an API key), not from BPS directly.
  - The short local abbreviations that are a letter apart (Sumsel / Sulsel, Sumbar / Sulbar) aren't accepted; the others (Jabar, Jatim, NTT...) are.
  - Highland Papua's capital is shown as Wamena (the town; the seat is in Jayawijaya regency).
  - Checked by screenshot: Jakarta (light) and Bali (dark) open their cards.
- **Waiting for data:** none. **Problems:** none.

### Saudi Arabia (overnight_v8)

**Built and committed.** 13 regions (manatiq). Names with and without 'Al-' and both spellings accepted (Makkah / Mecca, Madinah / Medina, Jazan / Jizan). Local names in Arabic. Games 5 and 6: none (no regional flags). Population: the 2022 census (GASTAT), as given in the region articles; they add up to the national total, 32,175,224.

- **Tests:** `--maps sa`: 13 parts, 13 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - Region names use the short forms (Makkah, Madinah, Eastern, Qassim) with the Province / Region forms and the city spellings accepted; the capitals games use Mecca and Medina.
  - Population from the region articles (which cite GASTAT's 2022 census); the sum matches the census total exactly.
- **Waiting for data:** none. **Problems:** none.

### Iran (overnight_v8)

**Built and committed.** 31 provinces (ostanha). Common spellings accepted (Esfahan / Isfahan, Kordestan / Kurdistan, Ardebil / Ardabil). Local names in Persian. Games 5 and 6: none (no provincial flags). Population: the 2016 census (Statistical Centre of Iran), the latest census with provincial figures; they add up to the national total, 79,926,270.

- **Tests:** `--maps ir`: 31 parts, 31 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - Population is the 2016 census (ten years old): Iran's register-based count hasn't published provincial figures; the national estimate for 2025 is about 92.4 million. Each card shows 2016.
  - Main ethnic group is the largest group, with a second where provinces are clearly mixed (West Azerbaijan: Azerbaijani and Kurdish; Khuzestan: Arab and Lur).
  - Typo pairs marked: East / West Azerbaijan, North / South Khorasan, Kerman / Kermanshah, Gilan / Ilam, Lorestan / Golestan.
- **Waiting for data:** none. **Problems:** none.

### Ethiopia (overnight_v8)

**Built and committed.** 12 regions and 2 chartered cities (Addis Ababa, Dire Dawa): 14 parts, with the 2020–2023 regions (Sidama, South West Ethiopia Peoples', Central Ethiopia, South Ethiopia). Local names in Amharic (a new 7 KB Noto Sans Ethiopic subset). Games 5 and 6: the regional flags (14; Central and South Ethiopia's fetched from Commons tonight). Population: the Ethiopian Statistics Service's 2025 projections (no census since 2007), as listed in 'Regions of Ethiopia'; they add up to 133,635,000.

- **Tests:** `--maps et`: 14 parts, 14 opening their card, names accepted for another part: none, capitals without a dot: none, 14 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - **The four southern regions' borders are approximate.** geoBoundaries' 2016 zone file is missing several zones (Gurage, Hadiya, Silte, Gamo Gofa), so those woredas were placed by position: north of 7.2°N and east of 37.5°E to Central Ethiopia, west of 36.5°E to South West, the rest to South Ethiopia. Small slips are likely (Konta goes to South Ethiopia instead of South West; a small piece north of South Ethiopia's main body may belong to Central Ethiopia). Good enough for the games; worth redoing with a proper woreda list later.
  - Oromia's capital is Adama, its seat in practice (in law it's Addis Ababa, outside the region), the same rule as Akershus and Pest.
  - Population is a projection, not a census (Ethiopia's last was 2007); the card says 2025.
  - Checked by screenshot: Amhara (light) and South Ethiopia (dark) show their Amharic names and flags.
- **Waiting for data:** none. **Problems:** none.

### Kenya (overnight_v8)

**Built and committed.** 47 counties (since 2013). Mombasa, Nairobi and the small western counties tap correctly at every zoom (the map's automatic small-part circles where needed). Games 5 and 6: none: the county flags' and seals' licences weren't checked (left for later). Population: the 2019 census (KNBS), the latest; they add up to the national total, 47,564,296.

- **Tests:** `--maps ke`: 47 parts, 47 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - No flag games for now: 21 county flags and 27 seals were downloaded, but their licences need checking one by one (a daytime job).
  - Population is the 2019 census (Turkana at its census figure, 926,976; one list shows a higher disputed number). Each card says 2019.
  - County seats: the official county headquarters (Kathwana for Tharaka-Nithi, Wote for Makueni, Mbale for Vihiga, Mwatate for Taita–Taveta, Rumuruti for Laikipia).
- **Waiting for data:** none. **Problems:** none.

### Morocco (overnight_v8)

**Built and committed.** 11 parts: Morocco's 12 regions cut at the internationally recognised border with Western Sahara (27°40'N). Dakhla-Oued Ed-Dahab (wholly in Western Sahara) is left out; Laâyoune-Sakia El Hamra keeps only its part north of the border (round Tarfaya, 7,774 km²); Guelmim-Oued Noun loses a small part south of it. Local names in Arabic and Tamazight (Tifinagh, from Wikidata; a new 14 KB Noto Sans Tifinagh subset). Games 5 and 6: none (the regions have no official flags). Population: the 2024 census (HCP, via Wikidata): the 10 whole regions plus Tarfaya province (16,228) for the Laâyoune part; 36,173,565 of Morocco's 36,828,330 (the rest is in Western Sahara).

- **Tests:** `--maps ma`: 11 parts, 11 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - **11 parts**, as above: Dakhla left out; Laâyoune-Sakia El Hamra kept as its part north of the border, with Tarfaya as its capital (its seat, Laâyoune, is in Western Sahara; the card says so) and Tarfaya province's population; Guelmim-Oued Noun cut (about 3,900 km² south of the border, few people: its full population kept).
  - **World map too:** the Western Sahara dispute is now two disputes with their own cards (Moroccan-controlled area and Sahrawi-controlled zone), from Natural Earth's two areas (tools/disputes_facts.py keys them 'W. Sahara|Morocco' and 'W. Sahara|W. Sahara'). Before, one card covered both.
  - The two greys: the Sahrawi zone is the map's grey made 45% darker (light and dark themes); each area also carries its name as a map label.
  - Population: 2024 census figures taken from Wikidata (HCP's site wasn't tried); they sum exactly to the census total with the two Western Sahara regions.
  - Checked by screenshot: both areas grey in two shades with the berm dotted (light theme), the Moroccan-controlled area's card (light) and the Sahrawi zone's card (dark), and Casablanca-Settat's Arabic and Tifinagh names.
- **Waiting for data:** none. **Problems:** none.
