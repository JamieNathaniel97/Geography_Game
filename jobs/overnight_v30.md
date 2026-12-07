# Job: overnight v30, six Caribbean and Guianan country maps

Jamaica, The Bahamas, Trinidad and Tobago, Belize, Guyana and Suriname. Chosen by the user on 2026-12-04 (the user: "the rest, in sensible groups, not necessarily 5 per group if the
countries are tiny"). **Decided with the user (levels 2026-12-04, card facts approved 2026-12-05); the downloads
are done (2026-12-05, see the log at the end); the builds aren't started.**

**Don't start this job until the user says so**, and don't change the other job files to make room for it. Don't commit
or push until the user says so.

It works like [overnight_v17.md](overnight_v17.md): the shared builder (`tools/build_country.py`, `tools/<code>_facts.py`),
one `NEW_MAPS` row and a projection style each (add the style first), the same tests. Where this file and the earlier
ones differ, this file wins.

## The countries (proposed 2026-12-04)

| Country | Code | Parts (proposed) | Games 5 and 6 | Small parts |
| --- | --- | --- | --- | --- |
| Jamaica | `jm` | 14 parishes, with the 3 counties as a region filter | none expected | circles for Kingston |
| The Bahamas | `bs` | **check the count:** 31 districts + New Providence: 32 | none expected | island ovals |
| Trinidad and Tobago | `tt` | 14 regional corporations + Tobago: 15 | none expected | circles for Port of Spain and the boroughs |
| Belize | `bz` | 6 districts | none expected | the cayes inside their districts (Ambergris an oval if needed) |
| Guyana | `gy` | 10 regions | none expected | – |
| Suriname | `sr` | 10 districts | none expected | a circle for Paramaribo |

- **Jamaica:** 14 parishes in the 3 historic counties (Cornwall, Middlesex, Surrey) as a region filter; Kingston and
  St Andrew are separate parishes (tiny Kingston gets a circle).
- **The Bahamas (check the count):** 31 local government districts and New Providence (governed directly): build what's
  drawn, each island group an oval where it's too small.
- **Trinidad and Tobago:** the 14 regional corporations and municipalities (cities and boroughs among them) and the
  Tobago House of Assembly.
- **Belize:** 6 districts. **Guatemala's claim** (whole-country, on the disputes layer; the ICJ case): a line on the
  country card. The Sapodilla Cayes (claimed by Honduras too, on the layer): grey with their card if they fall in the
  window.
- **Guyana:** 10 regions. **Venezuela's claim to Guayana Esequiba** (on the layer; grey on Venezuela's map since v10):
  on Guyana's map the six regions west of the Essequibo are Guyana's, with a line on their cards. The Tigri area (New
  River Triangle, held by Guyana, claimed by Suriname; on the layer): part of East Berbice, with a line on its card.
- **Suriname:** 10 districts. The Tigri area (on the layer, held by Guyana): grey with its card, drawn as held; the Marowijne-Lawa area
  (claimed from French Guiana): a line on Sipaliwini's card. Dutch names, Sranan Tongo where found.

Every country: Find and Name for the parts and capitals (games 5 and 6 where the table says), the Learning card, Focus
on, a stats tab, the high-resolution coast. No timelines or layers.

## Part 1: downloads

1. Add the six to `tools/fetch_country_data.py` (local Wikipedia languages: en, en, en, en (and es), en, nl (and srn)) and `COUNTRY_QID`.
2. `--extras` and `--census`, with searches for the facts below (for example "Blue Mountains (Jamaica)", "Dunn's River Falls", "Port Royal", "Reggae", "Exuma", "Andros, Bahamas", "Dean's Blue Hole", "Pitch Lake", "Trinidad and Tobago Carnival", "Steelpan", "Belize Barrier Reef", "Great Blue Hole", "Caracol (archaeological site)", "Kaieteur Falls", "Iwokrama Forest", "Rupununi", "Central Suriname Nature Reserve", "Inner City of Paramaribo").
3. **Fonts:** Latin covers everything.
4. **Shapes:** Natural Earth admin-1 where current; geoBoundaries ADM1 (or ADM2 dissolved) or OSM where not. Check every
   count (14, 32, 15, 6, 10, 10). Licences: public domain, CC0 or CC BY; ODbL (OSM) with its credit; anything share-alike needs the
   user's approval.
5. **Populations: the latest official figure by default:** STATIN (the 2011 census or the latest estimate; the 2022 census if out), the BNSO Bahamas (the 2022 census), the CSO Trinidad and Tobago (the 2011 census or later), the SIB Belize (the 2022 census), the Guyana Bureau of Statistics (the 2012 census or later), the ABS Suriname (the 2024 census if out, otherwise 2012); each checked against the national total.
6. The second levels for later: Guyana's neighbourhood councils (if a source has them).
7. Download log at the end of this file.

## Part 2: builds

Order: **Suriname, Guyana, Belize, Jamaica, Trinidad and Tobago, The Bahamas (the Bahamas last: its islands)**.

1. Plans first: `<Country>_plan.md` for each, with no open questions.
2. Build, wire, test (all must pass), preview, PLAN.md, results and decisions to check at the end of this file.
3. **Tests also check:** every Bahamian district taps at the start zoom (ovals); Kingston, Port of Spain and Paramaribo tap right; Guyana's Essequibo regions tap as Guyana's.

## Learning card facts (approved by the user 2026-12-05)

Every card also has the name, kind, capital, population (latest figure), area and rank, and the flag or coat of arms
where there is one. Leave out any fact that isn't found rather than guess, and never repeat a fact under two headings
on one card (the user, 2026-12-04: Rwanda's memorials).

**All of them: the same 17 as every batch since v5** (see [overnight_v13.md](overnight_v13.md)).

**Plus three for each country (approved 2026-12-05):**

- **Jamaica:** beach, falls or mountain (Dunn's River, the Blue Mountains...); music (reggae, ska, dancehall; Bob
  Marley's Nine Mile); historic town or plantation (Port Royal, Spanish Town...).
- **The Bahamas:** beach, blue hole or reef (Dean's Blue Hole, the Exumas' swimming pigs...); island history (Columbus'
  landfall, pirates, Loyalists); tourism or fishing.
- **Trinidad and Tobago:** carnival, steelpan or calypso; nature (the Pitch Lake, the Caroni swamp's scarlet ibis,
  Tobago's reefs); oil, gas or industry.
- **Belize:** reef, caye or blue hole; Maya site (Caracol, Xunantunich, Lamanai...); main people (Mestizo, Kriol, Maya,
  Garifuna, Mennonite...).
- **Guyana:** waterfall, river or savannah (Kaieteur, the Rupununi...); main people (Indo-Guyanese, Afro-Guyanese,
  Amerindian...); oil, gold, sugar or bauxite.
- **Suriname:** rainforest or river (the Central Suriname Nature Reserve, the Maroni...); main people (Hindustani, Maroon,
  Creole, Javanese...); gold, bauxite or rice.

## Download log (2026-12-05)

Downloaded overnight on 2026-12-05 (jobs/OVERNIGHT_DOWNLOADS.md). `python tools/fetch_country_data.py --extras --no-images <codes>`,
then `--census`, `python tools/fetch_boundaries.py` (ADM1 and ADM2 for every country, with each file's licence in its .json),
`python tools/fetch_osm_admin.py` where named (and tools/fetch_osm_landmarks.py for the Vatican), then the flags and coats of
arms. Licences in the table: PD public domain, CC0, CC BY, ODbL (credit OpenStreetMap), CC BY-SA (not to be used without the
user's approval).

| Country | Wikidata divisions (current of all) | Natural Earth admin-1 | English articles | Local articles | List articles | Flags | Coats of arms | Coast | Census items | geoBoundaries and OSM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Jamaica | 14 of 14 | 14 | 14 | 14 (en) | 5 | 0 | 0 | 0.1 MB | 15 | ADM1 14 (CC BY-SA); ADM2 827 (ODbL) |
| The Bahamas | 43 of 43 | 30 | 38 | 38 (en) | 4 | 1 | 0 | 3.2 MB | 16 | ADM1 32 (CC BY); ADM2 33 (ODbL) |
| Trinidad and Tobago | 17 of 17 | 16 | 15 | 15 (en) | 4 | 1 | 0 | 0.1 MB | 7 | ADM1 14 (ODbL) |
| Belize | 6 of 6 | 6 | 6 | 6 (en), 6 (es) | 4 | 0 | 0 | 0.6 MB | 7 | ADM1 6 (CC BY); ADM2 31 (PD) |
| Guyana | 10 of 10 | 10 | 10 | 10 (en) | 4 | 0 | 0 | 0.2 MB | 11 | ADM1 10 (ODbL); ADM2 27 (CC BY) |
| Suriname | 10 of 10 | 10 | 10 | 10 (nl) | 3 | 1 | 0 | 0.1 MB | 5 | ADM1 10 (ODbL); ADM2 62 (PD) |

**Shapes to use** (checked 2026-12-05):

- **Jamaica:** Natural Earth's 14 (public domain; geoBoundaries' are CC BY-SA: not used).
- **The Bahamas:** geoBoundaries **BHS ADM1** (CC BY): the 31 districts and New Providence (32); Natural Earth 30.
- **Trinidad and Tobago:** geoBoundaries **TTO ADM1** (ODbL): 14 units: **check** it has Tobago and all the corporations (the plan's 15); Natural Earth 16.
- **Belize:** Natural Earth's 6 and geoBoundaries BLZ ADM1 (CC BY) agree.
- **Guyana:** Natural Earth's 10 and geoBoundaries GUY ADM1 (ODbL) agree.
- **Suriname:** Natural Earth's 10 and geoBoundaries SUR ADM1 (ODbL) agree.

## Results (builds, 2026-12-06)

Built on the `overnight5` branch (the user: "go then do the overnight runs"), one commit per country, not pushed.

- **Suriname** ([Suriname_plan.md](../Suriname_plan.md)): 10 districts, Natural Earth (public domain); the 2012 census (541,638);
  Paramaribo a circle; Tigri grey with its card. `--maps sr`: all pass, tap accuracy 100% / 100% / 100%.
  - Decisions to check: the 2012 census is the latest by district found (a newer census, if published, would replace it).
- **Guyana** ([Guyana_plan.md](../Guyana_plan.md)): 10 regions, geoBoundaries (ODbL; Natural Earth's are mislabelled); the 2022
  census (878,674); the Essequibo regions Guyana's, with Venezuela's claim on their cards. `--maps gy`: all pass, tap accuracy
  100% / 100% / 100%. **Also:** Suriname's Albina and Nieuw Amsterdam dots moved inside their districts.
- **Belize** ([Belize_plan.md](../Belize_plan.md)): 6 districts, Natural Earth (public domain); the 2025 estimates (417,633);
  the Sapodilla Cayes' dispute card; no flag games. `--maps bz`: all pass, tap accuracy 100% / 98% / 100%.
- **Jamaica** ([Jamaica_plan.md](../Jamaica_plan.md)): 14 parishes, Natural Earth (public domain); the 2022 census (2,774,538);
  the 3 counties as filters; Kingston a circle; no flag games. `--maps jm`: all pass, tap accuracy 100% / 100% / 100%.
- **Trinidad and Tobago** ([Trinidad_and_Tobago_plan.md](../Trinidad_and_Tobago_plan.md)): 14 municipalities and Tobago, Natural
  Earth (public domain); the 2011 census (1,328,019); circles for Port of Spain, Arima and San Fernando; no flag games.
  `--maps tt`: all pass, tap accuracy 100% / 100% / 100%.
- **The Bahamas** ([The_Bahamas_plan.md](../The_Bahamas_plan.md)): the 19 census islands, geoBoundaries (CC BY) dissolved (two
  of its labels corrected); the 2022 census (398,165); island ovals; no flag games. `--maps bs`: all pass, tap accuracy 100% /
  100% / 100%.
  - Decisions to check: 19 islands, not the 31 districts (the census counts islands).
  - (This commit also carries Barbados' and Grenada's app wiring, built next in v31.)

**All six built** (2026-12-07), one commit each on `overnight5`, not pushed.
