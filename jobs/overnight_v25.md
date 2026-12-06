# Job: overnight v25, eight maps of southern Africa and Africa's island nations

Botswana, Lesotho, Eswatini, Cabo Verde, São Tomé and Príncipe, Comoros, Mauritius and Seychelles. Chosen by the user on 2026-12-04 (the user: "the rest, in sensible groups, not necessarily 5 per group if the
countries are tiny"). **Decided with the user (levels 2026-12-04, card facts approved 2026-12-05); the downloads
are done (2026-12-05, see the log at the end); **all eight built 2026-12-06** (see the results at the end).**

**Don't start this job until the user says so**, and don't change the other job files to make room for it. Don't commit
or push until the user says so.

It works like [overnight_v17.md](overnight_v17.md): the shared builder (`tools/build_country.py`, `tools/<code>_facts.py`),
one `NEW_MAPS` row and a projection style each (add the style first), the same tests. Where this file and the earlier
ones differ, this file wins.

Eight countries: the three in southern Africa are mid-sized, the five island nations small.

## The countries (proposed 2026-12-04)

| Country | Code | Parts (proposed) | Games 5 and 6 | Small parts |
| --- | --- | --- | --- | --- |
| Botswana | `bw` | 10 districts | none expected | – |
| Lesotho | `ls` | 10 districts | none expected | – |
| Eswatini | `sz` | 4 regions | none expected | – |
| Cabo Verde | `cv` | **default:** the 10 islands (9 inhabited + Santa Luzia), with the 22 municipalities for later | none expected | island ovals |
| São Tomé and Príncipe | `st` | 6 districts of São Tomé + Príncipe: 7 | none expected | an oval for Príncipe |
| Comoros | `km` | 3 islands (Grande Comore, Anjouan, Mohéli), with Mayotte grey | none expected | island ovals |
| Mauritius | `mu` | 9 districts + Rodrigues, Agaléga and Cargados Carajos: 12 | none expected | insets for Rodrigues, Agaléga and Cargados Carajos |
| Seychelles | `sc` | **default:** the island groups (Mahé, Praslin, La Digue, the Outer Islands...), not the 27 districts | none expected | island ovals; an inset for the Outer Islands |

- **Botswana:** 10 districts (the rural districts; the town councils inside them are left in their districts).
- **Lesotho:** 10 districts; South Africa surrounds it (South Africa's map has it as an enclave).
- **Eswatini:** 4 regions (few parts, accepted for Togo and Uganda).
- **Cabo Verde (default: the proposal stands unless the user says otherwise):** the 22 municipalities are the only
  official level, but most are tiny parts of Santiago; **proposed: the 10 islands** as the parts (each an oval), the
  municipalities downloaded for later. The alternative: the 22 municipalities.
- **São Tomé and Príncipe:** 6 districts on São Tomé and the autonomous region of Príncipe.
- **Comoros:** the 3 islands of the Union. **Mayotte** (French, claimed by the Comoros, on the disputes layer): grey with
  its dispute card. French and Comorian names, Arabic too.
- **Mauritius:** the 9 districts on the main island, Rodrigues (autonomous), Agaléga and Cargados Carajos (the outer
  islands). **The Chagos Archipelago** (handed back by the UK under the 2025 treaty, Diego Garcia leased back; on the
  disputes layer): **check the treaty's state at build time** and draw it as an outer island part if it's in force,
  otherwise grey with its card; Tromelin (France, claimed by Mauritius; on the layer): grey with its card.
- **Seychelles (default: the proposal stands unless the user says otherwise):** the 27 districts are almost all on Mahé
  and tiny; **proposed: the island groups** (Mahé, Praslin, La Digue and the inner islands, the Amirantes, Alphonse,
  Farquhar, Aldabra), each an oval or inset, with the 27 districts downloaded for later (or a Mahé close-up set).

Every country: Find and Name for the parts and capitals (games 5 and 6 where the table says), the Learning card, Focus
on, a stats tab, the high-resolution coast (Botswana, Lesotho and Eswatini are landlocked: rivers and lakes only). No timelines or layers.

## Part 1: downloads

1. Add the eight to `tools/fetch_country_data.py` (local Wikipedia languages: en (and tn), en (and st), en (and ss), pt, pt, fr (and ar), en (and fr), en (and fr)) and `COUNTRY_QID`.
2. `--extras` and `--census`, with searches for the facts below (for example "Okavango Delta", "Makgadikgadi Pan", "Tsodilo", "Central Kalahari Game Reserve", "Maletsunyane Falls", "Thaba Bosiu", "Sani Pass", "Umhlanga (ceremony)", "Mlilwane Wildlife Sanctuary", "Fogo (Cape Verde)", "Morna (music)", "Pico Cão Grande", "Obô Natural Park", "Mount Karthala", "Le Morne Brabant", "Aapravasi Ghat", "Dodo", "Aldabra", "Vallée de Mai", "Coco de mer").
3. **Fonts:** Latin covers everything; Arabic for the Comoros' names.
4. **Shapes:** Natural Earth admin-1 where current; geoBoundaries ADM1 (or ADM2 dissolved) or OSM where not. Check every
   count (10, 10, 4, 10, 7, 3, 12, the Seychelles' groups). Licences: public domain, CC0 or CC BY; ODbL (OSM) with its credit; anything share-alike needs the
   user's approval.
5. **Populations: the latest official figure by default:** Statistics Botswana (the 2022 census), BOS Lesotho (the 2016 census or later), Eswatini's CSO (the 2017 census or later), INE Cabo Verde (the 2021 census), INE São Tomé (the 2012 census or later), INSEED Comoros (the 2017 census), Statistics Mauritius (the 2022 census), NBS Seychelles (the 2022 census); each checked against the national total.
6. The second levels for later: Cabo Verde's 22 municipalities, the Seychelles' 27 districts, Mauritius' 9 districts in detail.
7. Download log at the end of this file.

## Part 2: builds

Order: **Eswatini, Lesotho, Botswana, São Tomé and Príncipe, Comoros, Cabo Verde, Mauritius, Seychelles (the islands' insets last)**.

1. Plans first: `<Country>_plan.md` for each, with no open questions.
2. Build, wire, test (all must pass), preview, PLAN.md, results and decisions to check at the end of this file.
3. **Tests also check:** every island oval and inset taps right; Mayotte is grey and opens its dispute card; Lesotho's map isn't affected by South Africa's enclave setting.

## Learning card facts (approved by the user 2026-12-05)

Every card also has the name, kind, capital, population (latest figure), area and rank, and the flag or coat of arms
where there is one. Leave out any fact that isn't found rather than guess, and never repeat a fact under two headings
on one card (the user, 2026-12-04: Rwanda's memorials).

**All of them: the same 17 as every batch since v5** (see [overnight_v13.md](overnight_v13.md)).

**Plus three for each country (approved 2026-12-05):**

- **Botswana:** delta, pan or desert (the Okavango, Makgadikgadi, the Kalahari); main group (Tswana, Kalanga, San...);
  diamonds or cattle.
- **Lesotho:** mountain, pass or waterfall (Thabana Ntlenyana, Sani Pass, Maletsunyane); Basotho heritage (the blanket,
  the hat, Thaba Bosiu); water or wool.
- **Eswatini:** ceremony (Umhlanga, Incwala); nature reserve; sugar or forestry.
- **Cabo Verde:** volcano, beach or island landscape (Fogo, Sal...); music (morna, coladeira; Cesária Évora); fishing,
  salt or tourism.
- **São Tomé and Príncipe:** volcanic peak or forest (Pico Cão Grande, Obô); cocoa plantation (roça); beach or island.
- **Comoros:** volcano (Karthala); spice or perfume crop (ylang-ylang, vanilla, cloves); old town or sultanate.
- **Mauritius:** mountain, lagoon or reef (Le Morne...); heritage of the people (Indian, African, French, Chinese; the
  Aapravasi Ghat); sugar, tourism or the dodo.
- **Seychelles:** beach or reef; wildlife (giant tortoises, coco de mer, Aldabra); island group's history (pirates,
  plantations).

## Download log (2026-12-05)

Downloaded overnight on 2026-12-05 (jobs/OVERNIGHT_DOWNLOADS.md). `python tools/fetch_country_data.py --extras --no-images <codes>`,
then `--census`, `python tools/fetch_boundaries.py` (ADM1 and ADM2 for every country, with each file's licence in its .json),
`python tools/fetch_osm_admin.py` where named (and tools/fetch_osm_landmarks.py for the Vatican), then the flags and coats of
arms. Licences in the table: PD public domain, CC0, CC BY, ODbL (credit OpenStreetMap), CC BY-SA (not to be used without the
user's approval).

| Country | Wikidata divisions (current of all) | Natural Earth admin-1 | English articles | Local articles | List articles | Flags | Coats of arms | Coast | Census items | geoBoundaries and OSM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Botswana | 16 of 17 | 15 | 16 | 16 (en), 16 (tn) | 5 | 2 | 0 | 0.0 MB | 14 | ADM1 10 (CC BY-SA); ADM2 25 (PD) |
| Lesotho | 10 of 10 | 10 | 10 | 10 (en), 10 (st) | 5 | 0 | 0 | 0.0 MB | 11 | ADM1 10 (ODbL); ADM2 80 (Other - Direct Permi) |
| Eswatini | 4 of 4 | 4 | 4 | 4 (en), 4 (ss) | 4 | 0 | 0 | 0.0 MB | 5 | ADM1 4 (ODbL); ADM2 53 (ODbL) |
| Cabo Verde | 24 of 24 | 22 | 23 | 24 (pt) | 4 | 13 | 7 | 0.2 MB | 12 | ADM1 22 (ODbL); ADM2 32 (CC BY) |
| São Tomé and Príncipe | 7 of 7 | 2 | 7 | 6 (pt) | 3 | 5 | 1 | 0.0 MB | 8 | ADM1 2 (ODbL); ADM2 7 (ODbL); OSM admin4 1 |
| Comoros | 3 of 3 | 3 | 3 | 3 (fr), 3 (ar) | 3 | 3 | 0 | 0.1 MB | 4 | ADM1 3 (ODbL); ADM2 17 (CC BY) |
| Mauritius | 12 of 12 | 16 | 12 | 12 (en), 12 (fr) | 4 | 1 | 1 | 0.1 MB | 9 | ADM1 12 (ODbL) |
| Seychelles | 27 of 27 | 26 | 25 | 25 (en), 25 (fr) | 4 | 0 | 0 | 0.2 MB | 3 | ADM1 27 (CC BY); ADM2 8 (CC BY) |

**Shapes to use** (checked 2026-12-05):

- **Botswana:** Natural Earth's 15 or geoBoundaries ADM2's 25 (public domain): **to check** which make the 10 districts (geoBoundaries ADM1's 10 are CC BY-SA: not used).
- **Lesotho:** Natural Earth's 10 and geoBoundaries LSO ADM1 (ODbL) agree (its ADM2 has a direct-permission licence: not used).
- **Eswatini:** Natural Earth's 4 and geoBoundaries SWZ ADM1 (ODbL) agree.
- **Cabo Verde:** geoBoundaries **CPV ADM1** (ODbL): the 22 municipalities, to group into the 10 islands (each municipality is on one island). 13 flags, 7 coats.
- **São Tomé and Príncipe:** geoBoundaries **STP ADM2** (ODbL): the 6 districts and Príncipe (7).
- **Comoros:** Natural Earth's 3 and geoBoundaries COM ADM1 (ODbL) agree. Mayotte grey from the disputes layer. **All 3 island flags on Commons.**
- **Mauritius:** geoBoundaries **MUS ADM1** (ODbL): the 9 districts, Rodrigues, Agaléga and Cargados Carajos (12); Natural Earth 16 (old). The Chagos: check the treaty at build time.
- **Seychelles:** geoBoundaries **SYC ADM2** (CC BY): 8 units (check they're the island groups); ADM1 the 27 districts (CC BY, for later).

## Results (builds, 2026-12-06)

Built on the `overnight4` branch (the user: "merge then do next"), one commit per country, not pushed.

- **Eswatini** ([Eswatini_plan.md](../Eswatini_plan.md)): 4 regions, Natural Earth (public domain); the 2017 census
  (1,093,238); no flag games. `--maps sz`: 4 parts, all open their card, no names cross-accepted, every capital has a dot,
  tap accuracy 100% / 100% / 100%; South Africa's map still passes.
  - Decisions to check: the 2017 census rather than the list article's unexplained "2023" figures.
- **Lesotho** ([Lesotho_plan.md](../Lesotho_plan.md)): 10 districts, Natural Earth (public domain); the 2016 census
  (2,007,201); no flag games. `--maps ls`: 10 parts, all open their card, no names cross-accepted, every capital has a dot,
  tap accuracy 100% / 100% / 100%; South Africa's map (Lesotho as an enclave) still passes.
  - Decisions to check: Quthing's capital is Moyeni (Quthing town, accepted too).
- **Botswana** ([Botswana_plan.md](../Botswana_plan.md)): 10 districts, geoBoundaries' sub-districts grouped (public
  domain); the 2022 census, the towns added to their districts (2,359,609); no flag games. `--maps bw`: 10 parts, all open
  their card, no names cross-accepted, every capital has a dot, tap accuracy 100% / 100% / 100%.
  - Decisions to check: Gaborone sits in South-East (whose seat is Ramotswa), as the plan's towns-in-districts rule gives.
- **São Tomé and Príncipe** ([São_Tomé_and_Príncipe_plan.md](../São_Tomé_and_Príncipe_plan.md)): 6 districts and Príncipe,
  geoBoundaries (from OpenStreetMap, credited); **the 2024 census** (209,607); no flag games. `--maps st`: 7 parts, all open
  their card, no names cross-accepted, every capital has a dot, tap accuracy 100% / 100% / 100%; Príncipe taps right with no
  oval needed.
- **Comoros** ([Comoros_plan.md](../Comoros_plan.md)): the 3 islands, Natural Earth (public domain); Mayotte grey with its
  dispute card; the 2017 census (758,316); **flag games** (all 3 island flags). `--maps km`: 3 parts, all open their card, no
  names cross-accepted, every capital has a dot, 3 flags load, tap accuracy 100% / 100% / 100%; every island and the Mayotte
  tests pass.
  - Decisions to check: the populations of Anjouan and Mohéli worked from the 2017 densities (they add up to the census total).
- **Cabo Verde** ([Cabo_Verde_plan.md](../Cabo_Verde_plan.md)): **the 10 islands** (the plan's default), grouped from
  geoBoundaries' municipalities (from OpenStreetMap, credited), Santa Luzia split off; the 2021 census by island (491,233);
  no flag games. `--maps cv`: 10 parts, all open their card, no names cross-accepted, every capital has a dot, tap accuracy
  100% / 100% / 100%; all 10 islands tap right with no ovals needed.
  - Decisions to check: each island's main town stands in for a capital (Porto Novo for Santo Antão, Espargos for Sal...).
- **Mauritius** ([Mauritius_plan.md](../Mauritius_plan.md)): 9 districts, and Rodrigues, Agaléga and Cargados Carajos in
  framed insets, geoBoundaries (from OpenStreetMap, credited); **the 2022 census** (1,233,427); no flag games. `--maps mu`: 12
  parts, all open their card, no names cross-accepted, every capital has a dot, tap accuracy 100% / 100% / 100%; every inset
  taps right.
  - Decisions to check: **the Chagos treaty isn't in force** (checked 2026-12-06), so the Chagos isn't drawn as Mauritius;
    the plan's grey Chagos and Tromelin are a line on Port Louis's card instead (too far for the builder's insets).
- **Seychelles** ([Seychelles_plan.md](../Seychelles_plan.md)): **4 island groups** (Mahé, Praslin, La Digue and the Inner
  Islands, the Outer Islands, its far groups in 4 insets), geoBoundaries (credited); **the 2022 census** by group (119,878);
  no flag games. `--maps sc`: 4 parts, all open their card, no names cross-accepted, every capital has a dot, tap accuracy
  100% / 100% / 100%; the insets and islands tap right.
  - Decisions to check: the outer groups as one part (the census counts them together), not four.

**All eight built** (2026-12-06), one commit each on `overnight4`, not pushed.
