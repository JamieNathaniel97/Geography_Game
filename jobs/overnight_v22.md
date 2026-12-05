# Job: overnight v22, seven West African country maps

Guinea, Sierra Leone, Liberia, Benin, Togo, The Gambia and Guinea-Bissau. Chosen by the user on 2026-12-04 (the user: "the rest, in sensible groups, not necessarily 5 per group if the
countries are tiny"). **Proposed 2026-12-04: the levels and card facts below wait for the user's approval; the downloads
aren't done; the builds aren't started.**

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

## Learning card facts (proposed 2026-12-04)

Every card also has the name, kind, capital, population (latest figure), area and rank, and the flag or coat of arms
where there is one. Leave out any fact that isn't found rather than guess, and never repeat a fact under two headings
on one card (the user, 2026-12-04: Rwanda's memorials).

**All of them: the same 17 as every batch since v5** (see [overnight_v13.md](overnight_v13.md)).

**Plus three for each country (proposed):**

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

## Download log

Not started.
