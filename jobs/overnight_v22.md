# Job: overnight v22, seven West African country maps

Guinea, Sierra Leone, Liberia, Benin, Togo, The Gambia and Guinea-Bissau. Chosen by the user on 2026-12-04 (the user: "the rest, in sensible groups, not necessarily 5 per group if the
countries are tiny"). **Decided with the user (levels 2026-12-04, card facts approved 2026-12-05); the downloads
are done (2026-12-05, see the log at the end); **all seven built 2026-12-06** (see the results at the end).**

**Don't start this job until the user says so**, and don't change the other job files to make room for it. Don't commit
or push until the user says so.

It works like [overnight_v17.md](overnight_v17.md): the shared builder (`tools/build_country.py`, `tools/<code>_facts.py`),
one `NEW_MAPS` row and a projection style each (add the style first), the same tests. Where this file and the earlier
ones differ, this file wins.

Seven countries, as the Gambia and Guinea-Bissau are small (about 10,000 and 36,000 km²).

## The countries (proposed 2026-12-04)

| Country | Code | Parts (proposed) | Games 5 and 6 | Small parts |
| --- | --- | --- | --- | --- |
| Guinea | `gn` | 7 regions + Conakry: 8 | none expected | a circle for Conakry |
| Sierra Leone | `sl` | **default:** 16 districts (14 + the Western Area's 2), with the 5 provinces as a region filter | none expected | circles for Western Area Urban |
| Liberia | `lr` | 15 counties | flags if all 15 are on Commons | – |
| Benin | `bj` | 12 departments | none expected | – |
| Togo | `tg` | 5 regions | none expected | – |
| The Gambia | `gm` | 5 regions + Banjul and Kanifing: 7 (local government areas) | none expected | circles for Banjul and Kanifing |
| Guinea-Bissau | `gw` | 8 regions + Bissau: 9 | none expected | a circle for Bissau; the Bijagós as an island oval |

- **Guinea:** 7 regions and Conakry. The 2021 coup: a plain line on the country card. French names; Fula, Mandinka and
  Susu on the cards where found.
- **Sierra Leone (default: the proposal stands unless the user says otherwise):** since 2017 there are 16 districts in
  5 provinces (North West made in 2018). **Proposed: the 16 districts** with the provinces as a region filter; the
  alternative is the 5 provinces (few parts). The civil war (1991–2002) and the diamonds: plain lines where they belong.
- **Liberia:** 15 counties. The two civil wars: a plain line on the country card.
- **Benin:** 12 departments. Porto-Novo is the capital, Cotonou the seat of government: both on the country card.
- **Togo:** 5 regions (few parts, like Uganda's 4: the user accepted that there). Lomé is in Maritime.
- **The Gambia:** the 7 local government areas (5 regions, Banjul, Kanifing); the river runs through all of them.
  Senegal surrounds it (Senegal's map, v17, has it as a hole).
- **Guinea-Bissau:** 8 regions and the autonomous sector of Bissau. The Bijagós islands (Bolama region) as one island
  oval if the islands are too small to tap.

Every country: Find and Name for the parts and capitals (games 5 and 6 where the table says), the Learning card, Focus
on, a stats tab, the high-resolution coast. No timelines or layers.

## Part 1: downloads

1. Add the seven to `tools/fetch_country_data.py` (local Wikipedia languages: fr, en, en, fr, fr, en, pt) and `COUNTRY_QID`.
2. `--extras` and `--census`, with searches for the facts below (for example "Mount Nimba", "Fouta Djallon", "Îles de Los", "Bunce Island", "Tiwai Island", "Freetown", "Sapo National Park", "Providence Island (Liberia)", "Royal Palaces of Abomey", "Ganvie", "Pendjari National Park", "Vodun", "Koutammakou", "Lake Togo", "Kunta Kinteh Island", "Bijagós Archipelago").
3. **Fonts:** Latin covers everything.
4. **Shapes:** Natural Earth admin-1 where current; geoBoundaries ADM1 (or ADM2 dissolved) or OSM where not. Check every
   count (8, 16, 15, 12, 5, 7, 9). Licences: public domain, CC0 or CC BY; ODbL (OSM) with its credit; anything share-alike needs the
   user's approval.
5. **Populations: the latest official figure by default:** INS Guinea (the latest projection; the census is 2014), Stats SL (the 2021 mid-term census), LISGIS (the 2022 census), INStaD Benin (the latest projection; the census is 2013), INSEED Togo (the 2022 census), GBoS (the 2024 census), INE Guinea-Bissau (the latest projection); each checked against the national total.
6. The second levels for later: Guinea's 33 prefectures, Benin's 77 communes.
7. Download log at the end of this file.

## Part 2: builds

Order: **Togo, Benin, Liberia, The Gambia, Guinea-Bissau, Guinea, Sierra Leone (Sierra Leone last: its level)**.

1. Plans first: `<Country>_plan.md` for each, with no open questions.
2. Build, wire, test (all must pass), preview, PLAN.md, results and decisions to check at the end of this file.
3. **Tests also check:** Conakry, Banjul, Kanifing, Bissau and Western Area Urban tap right; the Bijagós oval taps as Bolama.

## Learning card facts (approved by the user 2026-12-05)

Every card also has the name, kind, capital, population (latest figure), area and rank, and the flag or coat of arms
where there is one. Leave out any fact that isn't found rather than guess, and never repeat a fact under two headings
on one card (the user, 2026-12-04: Rwanda's memorials).

**All of them: the same 17 as every batch since v5** (see [overnight_v13.md](overnight_v13.md)).

**Plus three for each country (approved 2026-12-05):**

- **Guinea:** river source or highland (the Fouta Djallon, the Niger's and Gambia's sources); main ethnic group (Fula,
  Malinke, Susu...); bauxite or other mining.
- **Sierra Leone:** beach, island or peninsula; main ethnic group (Temne, Mende, Limba...); diamonds or other mining.
- **Liberia:** main ethnic group (Kpelle, Bassa, Grebo...); rubber, iron ore or timber; founding history (the
  Americo-Liberian settlements, 1822 on).
- **Benin:** old kingdom (Dahomey, Porto-Novo...); Vodun site or festival; main ethnic group (Fon, Yoruba, Bariba...).
- **Togo:** main ethnic group (Ewe, Kabye...); market, craft or tradition (Lomé's fetish market, Koutammakou's houses);
  cocoa, coffee or phosphate.
- **The Gambia:** river island or stretch (Kunta Kinteh, Janjanbureh...); main ethnic group (Mandinka, Fula, Wolof...);
  birds, beaches or tourism.
- **Guinea-Bissau:** island or archipelago (the Bijagós...); main ethnic group (Balanta, Fula, Mandinka...); cashews or
  other crop.

## Download log (2026-12-05)

Downloaded overnight on 2026-12-05 (jobs/OVERNIGHT_DOWNLOADS.md). `python tools/fetch_country_data.py --extras --no-images <codes>`,
then `--census`, `python tools/fetch_boundaries.py` (ADM1 and ADM2 for every country, with each file's licence in its .json),
`python tools/fetch_osm_admin.py` where named (and tools/fetch_osm_landmarks.py for the Vatican), then the flags and coats of
arms. Licences in the table: PD public domain, CC0, CC BY, ODbL (credit OpenStreetMap), CC BY-SA (not to be used without the
user's approval).

| Country | Wikidata divisions (current of all) | Natural Earth admin-1 | English articles | Local articles | List articles | Flags | Coats of arms | Coast | Census items | geoBoundaries and OSM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Guinea | 41 of 41 | 34 | 41 | 41 (fr) | 4 | 0 | 0 | 0.5 MB | 9 | ADM1 8 (CC BY); ADM2 34 (CC BY) |
| Sierra Leone | 5 of 5 | 4 | 5 | 5 (en) | 5 | 0 | 0 | 0.3 MB | 6 | ADM1 4 (CC BY); ADM2 14 (CC BY) |
| Liberia | 15 of 15 | 15 | 15 | 15 (en) | 4 | 15 | 0 | 0.1 MB | 16 | ADM1 15 (CC BY); ADM2 136 (CC BY) |
| Benin | 12 of 12 | 12 | 12 | 12 (fr) | 5 | 0 | 0 | 0.1 MB | 5 | ADM1 12 (PD); ADM2 77 (PD) |
| Togo | 5 of 5 | 5 | 5 | 5 (fr) | 4 | 0 | 0 | 0.1 MB | 6 | ADM1 5 (ODbL); ADM2 37 (CC BY-SA) |
| The Gambia | 6 of 6 | 6 | 6 | 6 (en) | 4 | 1 | 1 | 0.1 MB | 3 | ADM1 8 (CC BY); ADM2 48 (CC BY) |
| Guinea-Bissau | 12 of 12 | 9 | 12 | 12 (pt) | 3 | 1 | 1 | 0.6 MB | 10 | ADM1 9 (ODbL); ADM2 39 (ODbL) |

**Shapes to use** (checked 2026-12-05):

- **Guinea:** geoBoundaries **GIN ADM1** (CC BY 3.0 IGO): the 7 regions and Conakry (8); ADM2 the 34 prefectures (for later).
- **Sierra Leone:** **To check: the 16 districts:** geoBoundaries ADM2 has 14 (2017, before Karene and Falaba) and ADM1 4 provinces (before North West): the two new districts to cut by hand or from OSM at build time; or the plan's alternative, the 5 provinces.
- **Liberia:** Natural Earth's 15 and geoBoundaries LBR ADM1 (CC BY 3.0 IGO) agree. **All 15 county flags on Commons**: games 5 and 6 possible with flags (as the plan hoped).
- **Benin:** Natural Earth's 12 and geoBoundaries BEN ADM1 (public domain) agree; ADM2 the 77 communes (for later).
- **Togo:** Natural Earth's 5 and geoBoundaries TGO ADM1 (ODbL) agree.
- **The Gambia:** geoBoundaries **GMB ADM1** (CC BY): 8 units: check they're the 7 local government areas (5 regions, Banjul, Kanifing) plus one split; Natural Earth has 6.
- **Guinea-Bissau:** geoBoundaries **GNB ADM1** (ODbL): the 8 regions and Bissau (9); Natural Earth 9.

## Results (builds, 2026-12-06)

Built on the `overnight4` branch (the user: "merge then do next"), one commit per country, not pushed.

- **Togo** ([Togo_plan.md](../Togo_plan.md)): 5 regions, Natural Earth (public domain); the 2022 census (8,095,498); no
  flag games. `--maps tg`: 5 parts, all open their card, no names cross-accepted, every capital has a dot, tap accuracy
  100% / 100% / 100%.
  - Decisions to check: Maritime's capital is Tsévié (the official table), with Lomé as its largest city.
- **Benin** ([Benin_plan.md](../Benin_plan.md)): 12 departments, Natural Earth (public domain); the 2013 census
  (9,983,884); no flag games. `--maps bj`: 12 parts, all open their card, no names cross-accepted, every capital has a dot,
  tap accuracy 100% / 100% / 100%; Littoral (Cotonou) taps right.
  - Decisions to check: the 2013 census, as no department-level projection was found (INStaD's are national only).
- **Liberia** ([Liberia_plan.md](../Liberia_plan.md)): 15 counties, Natural Earth (public domain); the 2022 census
  (5,250,187); **flag games** (all 15 county flags). `--maps lr`: 15 parts, all open their card, no names cross-accepted,
  every capital has a dot, 15 flags load, tap accuracy 100% / 100% / 100%; Montserrado taps right.
  - Decisions to check: Montserrado's capital is Bensonville (the county seat), with Monrovia as its largest city.
- **The Gambia** ([The_Gambia_plan.md](../The_Gambia_plan.md)): **8 local government areas built** (the plan said 7, but
  Central River is two LGAs, Kuntaur and Janjanbureh), geoBoundaries (World Bank, credited); the 2024 census by LGA from
  GBoS's preliminary report (2,422,712); no flag games. `--maps gm`: 8 parts, all open their card, no names cross-accepted,
  every capital has a dot, tap accuracy 100% / 100% / 100%; Banjul and Kanifing tap right.
  - Decisions to check: 8 parts rather than 7; Kuntaur's and Janjanbureh's areas worked out from the census densities.
- **Guinea-Bissau** ([Guinea-Bissau_plan.md](../Guinea-Bissau_plan.md)): 8 regions and Bissau, Natural Earth (public domain);
  INE's projections for 2026 (1,890,252; table 14 of its 2022 projections report); no flag games. `--maps gw`: 9 parts,
  all open their card, no names cross-accepted, every capital has a dot, tap accuracy 100% / 100% / 100%; Bissau and two
  Bijagós islands (as Bolama) tap right with no circle or oval needed.
  - Decisions to check: the 2026 projection (this year's) as the latest figure.
- **Guinea** ([Guinea_plan.md](../Guinea_plan.md)): 7 regions and Conakry, geoBoundaries (credited); **the 2025 census**
  (17,521,167); no flag games. `--maps gn`: 8 parts, all open their card, no names cross-accepted, every capital has a dot,
  tap accuracy 100% / 100% / 100%; Conakry taps right with no circle needed.
  - Decisions to check: the 2025 census figures come via citypopulation.de (probably provisional).
- **Sierra Leone** ([Sierra_Leone_plan.md](../Sierra_Leone_plan.md)): **16 districts** with the 5 provinces as a region filter;
  OpenStreetMap's 15 with Falaba cut out of Koinadugu from geoBoundaries' chiefdoms (both credited); the 2021 mid-term
  census (7,548,702); no flag games. `--maps sl`: 16 parts, all open their card, no names cross-accepted, every capital has
  a dot, tap accuracy 100% / 100% / 100%; Western Area Urban and Rural and Falaba tap right; the filters show 3, 4, 3, 4, 2.
  - Decisions to check: Falaba drawn from its five whole chiefdoms (about 1,900 km² short: two newer chiefdoms from Nieni
    and Sengbe aren't drawn anywhere); the disputed 2021 mid-term census as the latest official figures; Bendugu's dot
    placed in Mongo chiefdom.

**All seven built** (2026-12-06), one commit each on `overnight4`, not pushed.
