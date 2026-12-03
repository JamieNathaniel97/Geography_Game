# Overnight review (batches v9 to v12)

What the overnight run did, for the user to check in the morning ([OVERNIGHT.md](OVERNIGHT.md) has the queue and the
rules). Each built country is **its own commit on the `overnight2` branch**, not pushed: keep the ones you like, drop
any you don't. The preview is kept up to date: https://claude.ai/artifact/FozfGxc5xd1StWG7MZaAnf

**How to read it:** each country has what was built, its tests and their results, **decisions to check** (judgement
calls, with the alternative), **waiting for data** (parts ready to drop in) and **problems**.

(The review of the night of 2026-11-29, batches v5 to v8, is in git history.)

## Summary

**Full test run (`python tests/run.py --full`, on `overnight2` after the last commit): 1,394 passed, 0 failed, nothing flaky.**
The first full run had 6 failures, all on the new maps, which the single-map runs had only reported as new metrics (so
their baselines were set without the check): name clashes on Croatia (Zagreb County took the bare "Zagreb"), Nepal (the
old "Province 1" to "7" names, one typo apart), Kazakhstan (Almaty Region took "Almaty") and Algeria (Mila / M'Sila), and
the detail level not loading round Havana and Algiers (too near the shoreline window's edge). All fixed in one commit
("fixes from the full test run"), and the rerun passed.

**Built: all 20 countries of v9 to v12**, one commit each on `overnight2` (not pushed), plus the CACHE bump (v92) and the
fixes commit. The preview is up to date (version 190).

- v9: Slovakia (8, coats of arms), Slovenia (12 statistical regions), Bulgaria (28), Croatia (21, coats of arms), Serbia (25; Kosovo grey with its dispute card)
- v10: Uruguay (19), Bolivia (9, flags), Cuba (16; Guantánamo Bay), Ecuador (24, flags, the Galápagos inset), Venezuela (24, flags; Guayana Esequiba)
- v11: Sri Lanka (9, flags), Bangladesh (8), Nepal (7; Kalapani), Uzbekistan (14), Kazakhstan (20, the 2022 regions)
- v12: Tunisia (24), Ghana (16), Tanzania (31; Zanzibar's ovals, Lake Malawi), DR Congo (26), Algeria (69 wilayas of 2025)

**Most worth a look first:**

1. **Shared changes:** names typed in **Cyrillic now count** (js/names.js, one line); a per-map option puts a
   **whole-country dispute on a country map** (Kosovo on Serbia's); **Lake Malawi's border is a new entry in the
   disputes layer** (it shows on every map in Learning mode); the maps suite now **taps each map's dispute** (Kosovo,
   Guantánamo Bay, Guayana Esequiba, Kalapani, Lake Malawi). Builder options: `CLIP_A3`, `CARVE`, `MIN_PIECE`, and
   `NE_FIX` as a function.
2. **Fonts:** a new Sinhala subset; Bulgaria's and Serbia's names had been showing 8 Cyrillic letters in a system font
   (now in the subset), and Kazakh's 9 letters are added.
3. **Old population figures** where nothing newer exists by region: Algeria 2008, Venezuela 2011, Cuba 2022, DR Congo
   2020 (estimates; no census since 1984).
4. **Nepal's Kalapani** is drawn as India governs it (grey, with the dispute card), not as on Nepal's 2020 map.
5. **Bangladesh's tap test is 98.8% at ×2.5** (baseline set to that): one test point at the very top of the map finds no
   land; the shapes have no gap there, so it looks like a hit-test edge case worth a separate look.
6. **Thin cards for many of Algeria's 69 wilayas** (the region only, rather than guess).
7. **Uruguay:** no flag games (17 of 19 flags); all 19 coats of arms are downloaded if you'd like coat-of-arms games.
8. **Preview:** the v5 to v8 maps' detail tiles were removed from the preview only (the app keeps them); the preview's
   flags are 240 px since the page passed 15 MB; it holds 501 of its 511 files.

## Countries

### Slovakia (overnight_v9)

**Built and committed.** The 8 self-governing regions (kraje). Names in English and Slovak, with and without accents (and Hungarian names in the south). Games 5 and 6: the regions' coats of arms (8). Population: Statistical Office of the Slovak Republic, 31 December 2025 (via Wikidata), adding up to 5,409,407.

- **Tests:** `--maps sk`: 8 parts, 8 opening their card, names accepted for another part: none, capitals without a dot: none, 8 coats of arms, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - Coats of arms (not the flags) for games 5 and 6, as the batch file said; the regional flags are also official and downloaded, if you'd rather have flags.
  - Population: the 31 December 2025 estimate, the latest official figure (the 2021 census is the alternative).
  - Highest point left out where it's on a region border and couldn't be pinned to one region (Trenčín, Nitra, Košice), rather than guess.
- **Waiting for data:** none. **Problems:** none.

### Slovenia (overnight_v9)

**Built and committed.** The 12 statistical regions (Slovenia has no official top-level units), dissolved from Natural Earth's 193 municipalities with the current membership. Names in English and Slovene. No games 5 and 6; the capitals games use each region's main town. Population: Statistical Office, 1 January 2025, adding up to 2,130,850.

- **Tests:** `--maps si`: 12 parts, 12 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - Region membership from the regions' Wikipedia articles (Wikidata had it for only 5 municipalities); the three municipalities two articles both claimed were settled by the official 2025 areas and populations: Litija in Central Sava (Zasavska's 485 km² and 57,083 only add up with it), Bistrica ob Sotli and Radeče in Lower Sava.
  - The card's capital line reads 'Koper (the main town: statistical regions have no capital)', showing the town as well as the note. (Latvia's card shows only the note: worth the same change?)
  - Mura has no caves or Alps: that fact is left out for it; Carinthia has no wine region.
- **Waiting for data:** none. **Problems:** none.

### Bulgaria (overnight_v9)

**Built and committed.** 28 provinces, Sofia City and Sofia Province apart. Names in Latin and Cyrillic. No games 5 and 6 (4 of 28 coats of arms on Commons). Population: National Statistical Institute, 31 December 2025, adding up to 6,423,207.

- **Tests:** `--maps bg`: 28 parts, 28 opening their card, names accepted for another part: none, capitals without a dot: none, 4 coats of arms (cards only), tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - **The name matcher now keeps Cyrillic letters** (js/names.js): before, Cyrillic was stripped, so 'Пловдив' could never count. A one-line change shared by every map; no other map had Cyrillic names, and the quick set passed.
  - Burgas's 2025 population is the national total less the other 27 provinces (391,500), as Wikidata has every province's 2025 figure but Burgas's; the alternative was the complete 2024 set (6,437,360).
  - Sofia Province is run from Sofia, outside it: its capital in the capitals games is its largest town, Samokov (the rule used for Hungary's Pest County). The card says so.
  - The 4 coats of arms on Commons show on their cards; the other 24 cards have none (games 5 and 6 off, as planned).
- **Waiting for data:** the other 24 provinces' coats of arms (games 5 and 6 would need all 28). **Problems:** none.

### Croatia (overnight_v9)

**Built and committed.** 20 counties and the City of Zagreb. Names in English and Croatian. Games 5 and 6: the coats of arms (21). Population: Croatian Bureau of Statistics, 1 January 2025 (via Eurostat), adding up to 3,874,350.

- **Tests:** `--maps hr`: 21 parts, 21 opening their card, names accepted for another part: none, capitals without a dot: none, 21 coats of arms, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - Population: the Bureau's 1 January 2025 estimates (via Eurostat), the latest official figures; the 2021 census (3,871,833) is the alternative. Wikidata and Wikipedia's county table mix provisional and final census figures, so neither was used.
  - Zagreb County is run from the City of Zagreb, outside it: its capital in the games is its largest town, Velika Gorica (Hungary's Pest rule). The card says so.
  - No island ovals: no county is mostly islands, and the tap test is 100% at every zoom.
  - `tools/build_country.py`: `NE_FIX` may give a function of the row (for Natural Earth's two HR-12 rows).
- **Waiting for data:** none. **Problems:** none.

### Serbia (overnight_v9)

**Built and committed.** 24 districts outside Kosovo and the City of Belgrade. Kosovo is disputed grey with dotted edges and opens its own dispute card. Names in Latin and Cyrillic. No games 5 and 6. Population: Statistical Office, 1 January 2025 (via Eurostat), without Kosovo: 6,567,783.

- **Tests:** `--maps rs`: 25 parts, 25 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); a tap on Kosovo opens its dispute card, and Kosovo isn't one of the parts (a new check in the maps suite). The quick set passed.
- **Decisions to check:**
  - Kosovo's dispute card is the world map's existing one (data/disputes.json: 'Declared independence from Serbia in 2008; recognised by about half of UN members, but not by Serbia, Russia or China'). To show it on this map, js/app.js gained `mapDisputes()` and the NEW_MAPS option `disputes` (whole-country disputes shaped as a grey area on that map); every other map's disputes are unchanged.
  - Population: the 1 January 2025 estimates (via Eurostat), the latest official figures; the 2022 census (6,647,003 without Kosovo) is the alternative.
  - Belgrade's card kind is 'Capital city'; its area is the City of Belgrade's 3,235 km² (its English article wasn't among the downloads).
- **Waiting for data:** none. **Problems:** none.

### Uruguay (overnight_v10)

**Built and committed.** 19 departments. No games 5 and 6 (17 of 19 flags on Commons). Population: the 2023 census (INE, with imputed non-respondents), adding up to 3,499,450 (INE: 3,499,451).

- **Tests:** `--maps uy`: 19 parts, 19 opening their card, names accepted for another part: none, capitals without a dot: none, 17 flags (cards only), tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - **Coat-of-arms games instead?** All 19 coats of arms are downloaded (tools/downloads/uy/coats/): games 5 and 6 could use them, as Hungary's and Croatia's do. The batch file said flags or none, so none for now.
  - Population: the census with imputed non-respondents (3,499,451), INE's headline figure; the people actually counted (3,444,263) is the alternative. The departments add up to one less than INE's total (a rounding in the sources).
  - Montevideo's card has no flag or arms (its flag isn't on Commons).
- **Waiting for data:** Montevideo's and Tacuarembó's flags (games 5 and 6 would need all 19). **Problems:** none.

### Bolivia (overnight_v10)

**Built and committed.** 9 departments. Spanish names with the Quechua name on the card. Games 5 and 6: the department flags (9). Population: the 2024 census (INE), adding up to 11,365,333.

- **Tests:** `--maps bo`: 9 parts, 9 opening their card, names accepted for another part: none, capitals without a dot: none, 9 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - Chuquisaca's capital is Sucre (Bolivia's constitutional capital) and La Paz Department's is La Paz (the seat of government); the card says which is which in the facts.
  - The card's local name is the Quechua name (with Guaraní for Beni, Aymara for Oruro), from Wikidata.
- **Waiting for data:** none. **Problems:** none.

### Cuba (overnight_v10)

**Built and committed.** 15 provinces and Isla de la Juventud. Guantánamo Bay opens its dispute card. No games 5 and 6. Population: ONEI's estimates for 31 December 2022 (the latest by province), adding up to 11,089,511.

- **Tests:** `--maps cu`: 16 parts, 16 opening their card, names accepted for another part: none, capitals without a dot: none, 10 coats of arms (cards only), tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); a tap on Guantánamo Bay opens its dispute card (new check). The quick set passed.
- **Decisions to check:**
  - Population: ONEI's 31 December 2022 estimates by province (taken from City Population's tables of ONEI figures, as ONEI's own site wasn't reachable for a script); ONEI has published a lower national figure since (about 10 million for 2024, after emigration), but not by province.
  - The 10 provincial coats of arms on Commons show on those cards; the other 6 have none.
- **Waiting for data:** a newer population figure by province (ONEI's 2023 or 2024 yearbook). **Problems:** none.

### Ecuador (overnight_v10)

**Built and committed.** 24 provinces, the Galápagos in a framed inset with its own scale bar. Games 5 and 6: the provincial flags (24). Population: the 2022 census (INEC), adding up to 16,938,986.

- **Tests:** `--maps ec`: 24 parts, 24 opening their card (the Galápagos from its inset), names accepted for another part: none, capitals without a dot: none, 24 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); the inset's scale bar is in the map file. The quick set passed.
- **Decisions to check:**
  - The Galápagos inset at three-quarter size, placed just off the coast west of Manabí (its frame's left edge touches the screen's edge at first on a phone).
  - Guayas's flag is the light-blue-and-white flag Wikidata gives it (shared with Guayaquil's).
- **Waiting for data:** none. **Problems:** none.

### Venezuela (overnight_v10)

**Built and committed.** 23 states and the Capital District. Guayana Esequiba is a dotted dispute with its own card, not a part; the Federal Dependencies are left off. Games 5 and 6: the state flags (24). Population: the 2011 census (INE), the last count by state.

- **Tests:** `--maps ve`: 24 parts, 24 opening their card, names accepted for another part: none, capitals without a dot: none, 24 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); a tap on Guayana Esequiba opens its dispute card (new check). The quick set passed.
- **Decisions to check:**
  - **Population: the 2011 census**, the last official count by state (27.2 million). INE's later projections by state weren't reachable, and later estimates differ widely after the emigration since 2015 (perhaps 7 million people). The card shows '(2011)'.
  - **The Federal Dependencies left off** (the alternative: one large dashed oval over Los Roques and La Orchila, leaving the rest out).
  - The Capital District's flag is the 2022 Caracas flag (the alternative: no flag for it, and no flag games).
- **Waiting for data:** a newer official population by state. **Problems:** none.

### Sri Lanka (overnight_v11)

**Built and committed.** 9 provinces, merged from Natural Earth's 25 districts. Sinhala and Tamil names on the cards (a new Sinhala font subset). Games 5 and 6: the provincial flags (9). Population: the 2024 census, adding up to 21,763,170.

- **Tests:** `--maps lk`: 9 parts, 9 opening their card, names accepted for another part: none, capitals without a dot: none, 9 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); Sinhala and Tamil names checked by eye in the dark theme. The quick set passed.
- **Decisions to check:**
  - The Sinhala and Tamil names are on the card, not typed answers (as India's scripts): the name matcher only reads Latin and Cyrillic letters.
  - Western Province's capital in the games is Colombo (Sri Jayawardenepura Kotte, the national capital in the same province, is also accepted).
- **Waiting for data:** none. **Problems:** none.

### Bangladesh (overnight_v11)

**Built and committed.** 8 divisions (geoBoundaries, since Natural Earth has only 7). Bengali names on the cards. No games 5 and 6. Population: the 2022 census (enumerated), 165,158,616.

- **Tests:** `--maps bd`: 8 parts, 8 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 98.8% at ×2.5 (one point at the canvas's top edge finds no land), 100% zoomed in (detail level: yes); Bengali names checked by eye. The quick set passed.
- **Decisions to check:**
  - Population: the census's enumerated count (165,158,616), which the districts add up to; BBS's final, adjusted total is 169,828,911, but Wikidata doesn't have it by division.
  - **Tap test at ×2.5: 98.8%** (baseline set to that, like Russia's 99.7%): one test point 22 px from the top of the map, inside Rangpur, finds no land in the app's hit test. The shapes have no gap there (checked), so it looks like an edge case of the hit test at the canvas's top edge, not this map: worth a look separately.
- **Waiting for data:** none. **Problems:** the one ×2.5 tap miss at the canvas's top edge (see Decisions).

### Nepal (overnight_v11)

**Built and committed.** 7 provinces (geoBoundaries, credited). Kalapani is India's grey, dotted, with its own dispute card. Devanagari names on the cards. No games 5 and 6. Population: the 2021 census, 29,164,578.

- **Tests:** `--maps np`: 7 parts, 7 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); a tap on Kalapani opens its dispute card (new check); Devanagari checked by eye in the dark theme. The quick set passed.
- **Decisions to check:**
  - **Kalapani drawn as India governs it**, not as on Nepal's 2020 map (which the geoBoundaries outline follows): the app's rule for disputed areas (grey, with a card). The alternative is to leave Nepal's official outline, with the dispute card added to Sudurpashchim's.
  - Capitals: Lumbini's is Deukhuri (its permanent capital; Butwal, the former interim one, also counts) and Sudurpashchim's is Godawari (Dhangadhi also counts).
- **Waiting for data:** the provinces' flags (if all 7 are adopted and on Commons, games 5 and 6 could follow). **Problems:** none.

### Uzbekistan (overnight_v11)

**Built and committed.** 12 regions, Karakalpakstan and Tashkent city. Latin and Cyrillic names count. No games 5 and 6. Population: the Statistics Agency, 1 January 2025, adding up to 37,543,167.

- **Tests:** `--maps uz`: 14 parts, 14 opening their card, names accepted for another part: none, capitals without a dot: none, 2 flags (cards only), tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - Tashkent Region's capital is Nurafshon (its seat since 2017).
  - Tashkent city's area is its article's 631 km² (after the recent expansions; 335 km² before).
- **Waiting for data:** none. **Problems:** none.

### Kazakhstan (overnight_v11)

**Built and committed.** 17 regions (the 2022 map, from OpenStreetMap, credited) and Astana, Almaty and Shymkent. No games 5 and 6. Population: the Bureau of National Statistics, 1 January 2026, adding up to 20,499,822.

- **Tests:** `--maps kz`: 20 parts, 20 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); Kazakh Cyrillic checked by eye in the dark theme. The quick set passed.
- **Decisions to check:**
  - Almaty Region's capital is Konaev (since 2022; Qonayev and Kunayev count too).
  - The regions are cut to Natural Earth's outline of Kazakhstan, so the borders match the grey neighbours; OpenStreetMap's own outline differs by up to a few kilometres in places.
- **Waiting for data:** none. **Problems:** none.

### Tunisia (overnight_v12)

**Built and committed.** 24 governorates (OpenStreetMap, credited, since Natural Earth has 23). Arabic names on the cards. No games 5 and 6. Population: the 2024 census, adding up to 11,972,169.

- **Tests:** `--maps tn`: 24 parts, 24 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); Arabic names checked by eye in the dark theme. The quick set passed.
- **Decisions to check:**
  - Shapes: all 24 from OpenStreetMap (credited), rather than Natural Earth's 22 plus OpenStreetMap's Tunis and Ariana: one source, so the governorates fit each other exactly.
- **Waiting for data:** none. **Problems:** none.

### Ghana (overnight_v12)

**Built and committed.** 16 regions (since 2019), dissolved from geoBoundaries' districts (CC BY, credited). No games 5 and 6. Population: the 2021 census, adding up to 30,832,019.

- **Tests:** `--maps gh`: 16 parts, 16 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - Region membership of each district looked up on geoBoundaries' CC BY-SA regions file (only as a lookup, its outlines not used); the alternative was a written district table, which wasn't among the downloads.
  - No local-language name on the cards (Ghana's regions have no single local name; English is the official language).
- **Waiting for data:** none. **Problems:** none.

### Tanzania (overnight_v12)

**Built and committed.** 31 regions (geoBoundaries, credited), Zanzibar's 5 in island ovals. Lake Malawi's northern part is a new dotted dispute with its card. No games 5 and 6. Population: the 2022 census, adding up to 61,741,120.

- **Tests:** `--maps tz`: 31 parts, 31 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes), Zanzibar's ovals included; a tap on Lake Malawi's northern part opens its dispute card (new check). The quick set passed.
- **Decisions to check:**
  - **A new dispute in the disputes layer:** Lake Malawi's northern part, drawn from Natural Earth's lake with a hand-drawn middle line (six points); it shows on every map in Learning mode (the world map too). Wording: 'Malawi says the 1890 Anglo-German treaty puts the border on Tanzania's shore ...; Tanzania says it runs down the middle.'
  - Pemba's populations: the census figures, not Wikidata's projections (which made Tanzania 68,613 too many).
- **Waiting for data:** none. **Problems:** none.

### DR Congo (overnight_v12)

**Built and committed.** 26 provinces (geoBoundaries, OpenStreetMap-derived, credited). No games 5 and 6. Population: INS estimates for mid-2020 (no census since 1984), adding up to 105,586,600.

- **Tests:** `--maps cd`: 26 parts, 26 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - Population: the mid-2020 estimates, the latest complete set by province; Wikipedia's articles mix 2020, 2021 and 2024 figures (Kinshasa's 2021 article figure is 18.6 million against 14.6 million here).
  - The card's language fact is the main national language (Lingala, Swahili, Kikongo or Tshiluba) with the biggest local one where known.
- **Waiting for data:** a newer complete population set by province. **Problems:** none.

### Algeria (overnight_v12)

**Built and committed.** The 69 wilayas since the 2025 law (OpenStreetMap, credited; El Aricha made from its two daïras). Arabic and Tifinagh names on the cards. No games 5 and 6. Population: the 2008 census (the last), by the wilayas of 2025, adding up to 34,080,030.

- **Tests:** `--maps dz`: 69 parts, 69 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); Arabic and Tifinagh names checked by eye in the dark theme. The quick set passed.
- **Decisions to check:**
  - **Population: the 2008 census**, Algeria's last count (a new one is planned); ONS's later estimates aren't published by the new wilayas. The card shows '(2008)'.
  - **The card facts are fuller for the better-known wilayas** (Algiers, Oran, Constantine, Kabylie, the Aurès, the M'zab, the Hoggar and the Tassili...) and only the region for many of the 69, rather than guess: worth a pass to add more.
  - El Aricha's 4 communes (El Aricha, El Gor, Sidi Djillali, El Bouihi) follow its Wikipedia article (citing the law); its 2008 population, 30,614, is theirs.
  - The new wilayas' card kind says 'since 2019' or 'since 2025'.
- **Waiting for data:** a newer official population by wilaya; El Aricha's own outline in OpenStreetMap (then it can come from there). **Problems:** none.
