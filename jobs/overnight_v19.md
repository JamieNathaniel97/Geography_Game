# Job: overnight v19, five American and Oceanian country maps

Paraguay, Nicaragua, El Salvador, Haiti and Papua New Guinea. Chosen by the user on 2026-12-04. **Decided with the user on 2026-12-04
(levels and card facts approved); the downloads are done (2026-12-04, see the log at the end); the builds aren't started.**

**Don't start this job until the user says so**, and don't change the other job files to make room for it. Don't commit
or push until the user says so.

It works like [overnight_v9.md](overnight_v9.md): the shared builder, one `NEW_MAPS` row and a projection style each,
the same tests. Where this file and the earlier ones differ, this file wins.

## The countries (decided 2026-12-04)

| Country | Code | Parts (proposed) | Games 5 and 6 | Small parts |
| --- | --- | --- | --- | --- |
| Paraguay | `py` | 17 departments + Asunción (the capital district): 18 | flags if all 18 are on Commons; otherwise none | a circle for Asunción |
| Nicaragua | `ni` | 15 departments + 2 autonomous regions: 17 | none expected: check | the Corn Islands as an island oval |
| El Salvador | `sv` | 14 departments | flags if all 14 are on Commons; otherwise none | – |
| Haiti | `ht` | 10 departments | none expected | – (Gonâve and Tortuga are big enough) |
| Papua New Guinea | `pg` | **check the count:** 20 provinces, Bougainville and the National Capital District: 22 | flags if all 22 are on Commons; otherwise none | a circle for the National Capital District; ovals for small island provinces if needed |

- **Paraguay:** 18 parts; Spanish names, Guaraní on the card where found (Latin: check ẽ ỹ g̃ are in the subset).
- **Nicaragua:** 15 departments and the North and South Caribbean Coast Autonomous Regions. The San Andrés dispute with
  Colombia (the ICJ's 2012 ruling): a line on the South Caribbean card, not drawn (Colombia's map has the islands).
  The Miskito, Creole and Garifuna peoples on the autonomous regions' cards.
- **El Salvador:** 14 departments (the 2024 reform merged the municipalities into 44, the departments are unchanged).
  The Gulf of Fonseca islands: a line on La Unión's card.
- **Haiti:** 10 departments; French and Haitian Creole names. Navassa Island (claimed from the US, on the disputes
  layer): grey with its dispute card if it falls in the window, otherwise a line on Grand'Anse's card. The crisis and
  gang control since 2021: a plain line on the country card.
- **Papua New Guinea (check the count):** Hela and Jiwaka have been provinces since 2012, so Natural Earth's 20 may be
  old: geoBoundaries or OSM if so; record the count built. **Bougainville** (its 2019 referendum voted 97.7% for
  independence; talks are going on): a part, with a plain line on its card. English and Tok Pisin names. The window
  takes in the island provinces (Manus, New Ireland, East and West New Britain, Milne Bay).

Every country: Find and Name for the parts and capitals (games 5 and 6 where the table says), the Learning card, Focus
on, a stats tab, the high-resolution coast (Paraguay is landlocked: rivers and lakes only). No timelines or layers.

## Part 1: downloads

1. Add the five to `tools/fetch_country_data.py` (local Wikipedia languages: es (and gn), es, es, fr (and ht), en (and
   tpi)) and `COUNTRY_QID`.
2. `--extras` and `--census`, with searches for the facts below (for example "Jesuit Missions of La Santísima Trinidad
   de Paraná", "Itaipu Dam", "Gran Chaco", "Lake Nicaragua", "Ometepe", "Masaya Volcano", "Granada, Nicaragua",
   "Joya de Cerén", "Ruta de las Flores", "Citadelle Laferrière", "Haitian Revolution", "Kompa", "Kokoda Track",
   "Goroka Show", "Birds-of-paradise", "Sepik River").
3. **Fonts:** Latin covers everything.
4. **Shapes:** Natural Earth admin-1 where current; geoBoundaries ADM1 or OSM where not (Papua New Guinea's 22). Check
   every count (18, 17, 14, 10, 22).
5. **Populations: the latest official figure by default:** INE Paraguay (the 2022 census), INIDE Nicaragua (the latest
   estimate), ONEC El Salvador (the 2024 census), IHSI Haiti (the latest projection; the census is 2003), the NSO of
   Papua New Guinea (the 2024 census if out, otherwise 2011: say so); each checked against the national total.
6. The second levels for later: El Salvador's 44 municipalities, Haiti's 42 arrondissements.
7. Download log at the end of this file.

## Part 2: builds

Order: **El Salvador, Haiti, Paraguay, Nicaragua, Papua New Guinea** (Papua New Guinea last: its count and islands).

1. Plans first: `<Country>_plan.md` for each, with no open questions.
2. Build, wire, test (all must pass), preview, PLAN.md, results and decisions to check at the end of this file.
3. **Tests also check:** Asunción, the Corn Islands and the National Capital District tap right; the island provinces
   of Papua New Guinea tap right at the start zoom.

## Learning card facts (approved by the user 2026-12-04)

The same base card and the 17 shared facts as [overnight_v13.md](overnight_v13.md).

**Plus three for each country (approved 2026-12-04):**

- **Paraguay:** the Guaraní name and what it means; Jesuit mission or colonial heritage; the Chaco, a river or a
  wetland.
- **Nicaragua:** volcano or lake; colonial city (Granada, León...); people of the Caribbean coast (Miskito, Creole,
  Garifuna...).
- **El Salvador:** volcano or lake; Maya or colonial site; surf beach or coffee.
- **Haiti:** the Revolution (1791–1804) and its sites; art or music (Haitian painting, kompa, rara); beach or island.
- **Papua New Guinea:** languages (over 800; the main ones there); World War II site (the Kokoda Track, Rabaul...);
  wildlife or reef (birds-of-paradise, Kimbe Bay...).

## Download log (2026-12-04)

Downloaded on 2026-12-04 (the user asked for the data straight after deciding the batches).
`python tools/fetch_country_data.py --extras --no-images <codes>`, then `--census`, `python tools/fetch_boundaries.py`
(geoBoundaries, with each file's licence in its .json), `python tools/fetch_osm_admin.py` where named, then the flags
and coats of arms (the same command without `--no-images`).

| Country | Wikidata divisions (current) | Natural Earth admin-1 | English articles | Local articles | List articles | Flags | Coats of arms | Coast | Census items | geoBoundaries (and OSM) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Paraguay | 18 | 18 | 18 | 18 (es), 18 (gn) | 7 | 18 | 12 | 0.0 MB | 19 | PRY_ADM1 |
| Nicaragua | 18 | 17 | 17 | 18 (es) | 8 | 15 | 13 | 0.5 MB | 19 | NIC_ADM1 |
| El Salvador | 14 | 14 | 14 | 14 (es) | 7 | 11 | 5 | 0.2 MB | 15 | SLV_ADM1, SLV_ADM2 |
| Haiti | 10 | 10 | 10 | 10 (fr), 10 (ht) | 7 | 0 | 0 | 0.4 MB | 1 | HTI_ADM1, HTI_ADM2 |
| Papua New Guinea | 22 | 20 | 22 | – | 8 | 22 | 1 | 3.3 MB | 9 | PNG_ADM1; OSM admin4 |

**Shapes to use** (checked 2026-12-04):

- **Paraguay:** Natural Earth's 18 (current); geoBoundaries PRY ADM1 (CC BY 4.0) a check. **All 18 flags on Commons**:
  games 5 and 6 can be on with flags.
- **Nicaragua:** Natural Earth's 17 (current); geoBoundaries NIC ADM1 has only 12 (old): not used. 15 of 17 flags.
- **El Salvador:** Natural Earth's 14. **geoBoundaries SLV ADM1 is CC BY-SA: not used** (Natural Earth is enough);
  SLV ADM2 is the 262 old municipalities (public domain), not the 44 of 2024. 11 of 14 flags: games 5 and 6 off unless
  the rest turn up.
- **Haiti:** Natural Earth's 10; geoBoundaries HTI ADM2 (ODbL) the 42 arrondissements (for later). Census: IHSI at build
  time (Wikidata has 1).
- **Papua New Guinea:** **22 in both geoBoundaries PNG ADM1** (CC BY 3.0 IGO, the NSO and OCHA: use it) and OSM; Natural
  Earth's 20 are old. **All 22 flags on Commons**: games 5 and 6 can be on with flags, unlike the plan's "if all 22".

## Results (builds, 2026-12-05)

Built on the `overnight3` branch (the user: "do v19"), one commit per country, not pushed.

- **El Salvador** ([El_Salvador_plan.md](../El_Salvador_plan.md)): 14 departments, Natural Earth; the 2024 census
  (5,922,921, the departments' sum); no flag games. `--maps sv`: 14 parts, all open their card, no names cross-accepted,
  every capital has a dot, tap accuracy 100% / 97% / 100%.
  - Decisions to check: the departments' census figures are 107,055 below the national total (their sum used); the 97%
    at ×2.5 is taps on the lakes (Cerrón Grande, Ilopango's edge).
- **Haiti** ([Haiti_plan.md](../Haiti_plan.md)): 10 departments, Natural Earth; IHSI's 2015 estimates (10,911,819); no flag
  games; Navassa Island in the window with its dispute card. `--maps ht`: 10 parts, all open their card, no names
  cross-accepted, every capital has a dot, tap accuracy 100% / 100% / 100%; Navassa's tap opens its dispute card.
  - Decisions to check: the 2015 estimates (the latest by department in the downloads; the last census was 2003).
- **Paraguay** ([Paraguay_plan.md](../Paraguay_plan.md)): 17 departments and Asunción, Natural Earth; the 2022 census's
  final results (6,109,903); flags for games 5 and 6. `--maps py`: 18 parts, all open their card, no names
  cross-accepted, every capital has a dot, 18 flags, tap accuracy 100% / 100% / 100%; Asunción taps right.
  - Decisions to check: the census's final figures from the list article (Wikidata's are the preliminary ones). The
    Guaraní meanings are given only where well known.
- **Nicaragua** ([Nicaragua_plan.md](../Nicaragua_plan.md)): 15 departments and 2 autonomous regions, Natural Earth cut
  to the land (its departments cover the lakes); INIDE's 2023 estimates (6,803,888); no flag games; the Corn Islands in
  an oval. `--maps ni`: 17 parts, all open their card, no names cross-accepted, every capital has a dot, tap accuracy
  100% / 100% / 100%; the Corn Islands tap right.
  - Decisions to check: the parts are cut to the land (FIT_LIGHT); without it, 11% of the mid-zoom taps landed on Lake
    Nicaragua or Lake Managua. The same option could lift El Salvador's (97%) and Armenia's and Jordan's (99%) lake taps.
- **Papua New Guinea** ([Papua_New_Guinea_plan.md](../Papua_New_Guinea_plan.md)): **22 parts built** (20 provinces,
  Bougainville, the National Capital District), geoBoundaries (credited); the 2011 census (7,265,067); flags for games 5
  and 6. `--maps pg`: 22 parts, all open their card, no names cross-accepted, every capital has a dot, 22 flags, tap
  accuracy 100% / 100% / 100%; the capital district and the island provinces tap right.
  - Decisions to check: the 2011 census (the 2024 one only for Bougainville in the downloads); Central Province sits out
    the capitals games; games 5 and 6 on with the 22 flags.

**All five built** (2026-12-06), one commit each on `overnight3`, not pushed.
