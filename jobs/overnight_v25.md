# Job: overnight v25, eight maps of southern Africa and Africa's island nations

Botswana, Lesotho, Eswatini, Cabo Verde, São Tomé and Príncipe, Comoros, Mauritius and Seychelles. Chosen by the user on 2026-12-04 (the user: "the rest, in sensible groups, not necessarily 5 per group if the
countries are tiny"). **Proposed 2026-12-04: the levels and card facts below wait for the user's approval; the downloads
aren't done; the builds aren't started.**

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

## Learning card facts (proposed 2026-12-04)

Every card also has the name, kind, capital, population (latest figure), area and rank, and the flag or coat of arms
where there is one. Leave out any fact that isn't found rather than guess, and never repeat a fact under two headings
on one card (the user, 2026-12-04: Rwanda's memorials).

**All of them: the same 17 as every batch since v5** (see [overnight_v13.md](overnight_v13.md)).

**Plus three for each country (proposed):**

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

## Download log

Not started.
