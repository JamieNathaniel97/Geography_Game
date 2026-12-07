# Job: overnight v28, five European country maps

Montenegro, Kosovo, Cyprus, Luxembourg and Malta. Chosen by the user on 2026-12-04 (the user: "the rest, in sensible groups, not necessarily 5 per group if the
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
| Montenegro | `me` | **check the count:** 25 municipalities (Tuzi, Zeta and Petnjica among the newest) | coats of arms if all are on Commons | – |
| Kosovo | `xk` | 7 districts | none expected | – |
| Cyprus | `cy` | 6 districts, with the north and the UK bases grey (decided 2026-12-04) | none expected | – |
| Luxembourg | `lu` | 12 cantons | coats of arms if all 12 are on Commons | – |
| Malta | `mt` | **default:** 6 regions (5 of 2021 + Gozo), with the 68 local councils for later | none expected | an oval for Comino |

- **Montenegro (check the count):** 25 municipalities (Petnjica 2013, Gusinje 2014, Tuzi 2018, Zeta 2022): build
  what's drawn, recorded. Cyrillic and Latin both accepted (Montenegrin letters ś ź in Latin: check).
- **Kosovo:** 7 districts (the UN-era level, still used); Serbia doesn't recognise Kosovo, and on Serbia's map (v9) it's
  grey with its dispute card. Here it's the country itself; the country card has the same neutral dispute wording.
  Albanian and Serbian names, Cyrillic too. North Kosovo's Serb-majority municipalities: a line on Mitrovica's card.
- **Cyprus (decided by the user 2026-12-04: the north grey, as proposed):** 6 districts. Since 1974 the north is run by the Turkish Cypriot administration (recognised
  only by Türkiye; Northern Cyprus and the UN buffer zone are on the disputes layer), with the buffer zone and the two UK Sovereign Base Areas (Akrotiri,
  Dhekelia). The 6 districts as the Republic defines them, with the north grey and untappable with its
  dispute card (as Transnistria on Moldova's map), so Kyrenia is all grey and Nicosia and Famagusta are cut; the bases
  grey and labelled as UK territory (they aren't on the disputes layer: not a live dispute). (Not chosen: the 6 whole districts tappable, with the north hatched.) Greek and Turkish
  names (Greek: check the subset).
- **Luxembourg:** 12 cantons (the districts were abolished in 2015); the 100 communes for later. Luxembourgish, French
  and German names.
- **Malta (default: the proposal stands unless the user says otherwise):** the 2021 law has 5 regions plus Gozo (6);
  the 68 local councils are the real local level but tiny. **Proposed: the 6 regions**, the councils downloaded for a
  close-up set later.

Every country: Find and Name for the parts and capitals (games 5 and 6 where the table says), the Learning card, Focus
on, a stats tab, the high-resolution coast (Kosovo and Luxembourg are landlocked: rivers and lakes only). No timelines or layers.

## Part 1: downloads

1. Add the five to `tools/fetch_country_data.py` (local Wikipedia languages: sr (and sh), sq (and sr), el (and tr), lb (and fr, de), mt) and `COUNTRY_QID`.
2. `--extras` and `--census`, with searches for the facts below (for example "Bay of Kotor", "Durmitor", "Sveti Stefan", "Ostrog Monastery", "Lake Skadar", "Prizren", "Gračanica Monastery", "Visoki Dečani", "Rugova Canyon", "Kourion", "Troodos Mountains", "Paphos", "Kyrenia Castle", "Green Line (Cyprus)", "Vianden Castle", "Müllerthal", "Schengen, Luxembourg", "Megalithic Temples of Malta", "Mdina", "Blue Lagoon (Malta)").
3. **Fonts:** Cyrillic and Greek (check Greek is in the subset; add it to the Noto subset if not); Latin for the rest.
4. **Shapes:** Natural Earth admin-1 where current; geoBoundaries ADM1 (or ADM2 dissolved) or OSM where not. Check every
   count (25, 7, 6, 12, 6). Licences: public domain, CC0 or CC BY; ODbL (OSM) with its credit; anything share-alike needs the
   user's approval.
5. **Populations: the latest official figure by default:** MONSTAT (the 2023 census), the KAS Kosovo (the 2024 census), CYSTAT (the 2021 census, government-controlled area only: say so), STATEC (the latest year), the NSO Malta (the 2021 census or the latest estimate); each checked against the national total.
6. The second levels for later: Luxembourg's 100 communes, Malta's 68 local councils, Kosovo's 38 municipalities.
7. Download log at the end of this file.

## Part 2: builds

Order: **Luxembourg, Malta, Montenegro, Kosovo, Cyprus (Cyprus last: its decision)**.

1. Plans first: `<Country>_plan.md` for each, with no open questions.
2. Build, wire, test (all must pass), preview, PLAN.md, results and decisions to check at the end of this file.
3. **Tests also check:** Cyprus' north and the bases are grey, untappable and open their cards; Comino's oval taps right.

## Learning card facts (approved by the user 2026-12-05)

Every card also has the name, kind, capital, population (latest figure), area and rank, and the flag or coat of arms
where there is one. Leave out any fact that isn't found rather than guess, and never repeat a fact under two headings
on one card (the user, 2026-12-04: Rwanda's memorials).

**All of them: the same 17 as every batch since v5** (see [overnight_v13.md](overnight_v13.md)).

**Plus three for each country (approved 2026-12-05):**

- **Montenegro:** bay, mountain or lake (Kotor, Durmitor, Skadar); monastery or old town (Ostrog, Cetinje, Budva...);
  beach or coast.
- **Kosovo:** monastery or mosque (the Serbian Orthodox monasteries, Prizren's Sinan Pasha...); main community
  (Albanian, Serb, Bosniak, Turkish...); canyon, mountain or river.
- **Cyprus:** ancient site or castle (Kourion, Paphos, Kyrenia...); mountain or beach (Troodos, Aphrodite's Rock);
  village, wine or food (halloumi, Commandaria...).
- **Luxembourg:** castle (Vianden, Clervaux...); valley or forest (the Moselle, Müllerthal, the Ardennes); wine or
  banking.
- **Malta:** prehistoric temple or fortress (Ġgantija, Ħaġar Qim, Valletta's walls...); bay, lagoon or cliff;
  Knights' or wartime heritage (the 1565 siege, the George Cross).

## Download log (2026-12-05)

Downloaded overnight on 2026-12-05 (jobs/OVERNIGHT_DOWNLOADS.md). `python tools/fetch_country_data.py --extras --no-images <codes>`,
then `--census`, `python tools/fetch_boundaries.py` (ADM1 and ADM2 for every country, with each file's licence in its .json),
`python tools/fetch_osm_admin.py` where named (and tools/fetch_osm_landmarks.py for the Vatican), then the flags and coats of
arms. Licences in the table: PD public domain, CC0, CC BY, ODbL (credit OpenStreetMap), CC BY-SA (not to be used without the
user's approval).

| Country | Wikidata divisions (current of all) | Natural Earth admin-1 | English articles | Local articles | List articles | Flags | Coats of arms | Coast | Census items | geoBoundaries and OSM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Montenegro | 25 of 25 | 21 | 25 | 25 (sr), 24 (sh) | 6 | 19 | 25 | 0.1 MB | 26 | ADM1 23 (ODbL); OSM admin6 25 |
| Kosovo | – | 30 | – | – | – | – | – | 0.0 MB | – | ADM1 7 (CC BY-SA); ADM2 38 (CC BY-SA) |
| Cyprus | 6 of 6 | 5 | 6 | 6 (el), 6 (tr) | 6 | 0 | 0 | 0.1 MB | 7 | ADM1 6 (ODbL); ADM2 610 (CC BY-SA) |
| Luxembourg | 12 of 15 | 3 | 12 | 12 (lb), 12 (fr), 12 (de) | 4 | 0 | 1 | 0.0 MB | 13 | ADM1 12 (ODbL); ADM2 102 (PD) |
| Malta | 68 of 68 | 68 | 68 | 68 (mt) | 4 | 68 | 59 | 0.0 MB | 69 | ADM1 68 (PD); OSM admin4 0; OSM admin5 0; OSM admin6 0 |

**Shapes to use** (checked 2026-12-05):

- **Montenegro:** **OSM admin level 6** (ODbL): the 25 municipalities (Natural Earth 21, geoBoundaries 23). **All 25 coats of arms on Commons** (19 flags): games 5 and 6 on with coats of arms, as planned.
- **Kosovo:** **To check:** geoBoundaries' Kosovo files are CC BY-SA (not used); Natural Earth has the 30 municipalities (KOS): dissolve them into the 7 districts by the municipalities' lists. No ISO codes, so no Wikidata parts, census or flags fetched: the list articles were.
- **Cyprus:** geoBoundaries **CYP ADM1** (ODbL): the 6 districts; the north and the buffer zone from the disputes layer.
- **Luxembourg:** geoBoundaries **LUX ADM1** (ODbL): the 12 cantons (Natural Earth has 3 old districts); ADM2 the 102 communes (public domain, for later).
- **Malta:** geoBoundaries **MLT ADM1** (public domain): the 68 local councils, to dissolve into the 6 regions by the regions' lists (OSM's query found nothing). The councils' 68 flags and 59 coats are there for a close-up set later.

## Results (builds, 2026-12-06)

Built on the `overnight5` branch (the user: "go then do the overnight runs"), one commit per country, not pushed.

- **Luxembourg** ([Luxembourg_plan.md](../Luxembourg_plan.md)): 12 cantons, geoBoundaries (ODbL); STATEC, 1 January 2026
  (690,959); no flag games (one coat of arms on Commons). `--maps lu`: all pass, tap accuracy 100% / 100% / 100%.
- **Malta** ([Malta_plan.md](../Malta_plan.md)): the 6 regions, geoBoundaries councils (public domain) dissolved; the 2021 census
  (519,562); Comino an oval; no flag games. `--maps mt`: all pass, tap accuracy 100% / 98.3% / 100% (one ×2.5 sample on a border).
  - Decisions to check: geoBoundaries swaps Xgħajra and Xagħra (corrected).
- **Montenegro** ([Montenegro_plan.md](../Montenegro_plan.md)): 25 municipalities, OpenStreetMap (ODbL); the 2023 census
  (623,633); games 5 and 6 with the 25 coats of arms. `--maps me`: all pass, tap accuracy 100% / 99.3% / 100%.
- **Kosovo** ([Kosovo_plan.md](../Kosovo_plan.md)): 7 districts, Natural Earth's municipalities (public domain) dissolved; the 2024
  census (1,602,515; the north estimated); no flag games. `--maps xk`: all pass, tap accuracy 100% / 100% / 100%.
- **Cyprus** ([Cyprus_plan.md](../Cyprus_plan.md)): the Republic's districts, geoBoundaries (ODbL), Kyrenia all grey (5 tappable);
  the 2021 census (923,381, government-controlled area); the north and the buffer zone grey with their dispute cards, the UK
  bases grey, labelled, with a card each (new `greyCards`); no flag games. `--maps cy`: all pass, tap accuracy 100% / 100% / 100%.
  - Decisions to check: Kyrenia has no part (it's wholly in the north), so 5 districts are tappable, not 6.

**All five built** (2026-12-06 to 07), one commit each on `overnight5`, not pushed.
