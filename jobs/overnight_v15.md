# Job: overnight v15, five Central American and Caribbean country maps

Guatemala, Honduras, Costa Rica, Panama and the Dominican Republic. Chosen by the user on 2026-12-02. **Decided with the
user on 2026-12-02 (levels and card facts approved); the downloads are done (2026-12-02, see the log at the end); the builds aren't started.**

**Don't start this job until the user says so**, and don't change the other job files to make room for it. Don't commit
or push until the user says so.

It works like [overnight_v9.md](overnight_v9.md): the shared builder, one `NEW_MAPS` row and a projection style each,
the same tests. Where this file and the earlier ones differ, this file wins.

## The countries (proposed 2026-12-02)

| Country | Code | Parts (proposed) | Games 5 and 6 | Small parts |
| --- | --- | --- | --- | --- |
| Guatemala | `gt` | 22 departments | flags or coats of arms if all 22 are on Commons; otherwise none | a circle for Sacatepéquez if needed |
| Honduras | `hn` | 18 departments | flags if all 18 are on Commons; otherwise none | the Bay Islands as an island oval |
| Costa Rica | `cr` | 7 provinces | flags and coats of arms (official, all 7) | – (Cocos Island: **default: an inset**) |
| Panama | `pa` | **check the count:** 10 provinces and the comarcas at province level (Guna Yala, Emberá-Wounaan, Ngäbe-Buglé, Naso Tjër Di): 14 | flags if all are on Commons; otherwise none | – |
| Dominican Republic | `do` | 31 provinces + the National District: 32 | none expected: check | circles for the National District and its neighbours if needed |

- **Guatemala:** 22 departments. **Belize:** Guatemala's claim is already a whole-country dispute on the disputes layer
  (the ICJ case): a line on the country card, nothing drawn on this map.
- **Honduras:** 18 departments; the Bay Islands (Roatán, Utila, Guanaja) as one island oval; the Swan Islands too small:
  left in with no oval unless they need one to tap.
- **Costa Rica (default: the proposal below stands unless the user says otherwise, 2026-12-02): Cocos Island** (part of Puntarenas, 550 km out in the Pacific, a World Heritage site) as an
  inset box (like New Zealand's Chathams), or left off the map with a line on Puntarenas' card. **Proposed: an inset.**
- **Panama (check the count):** the provinces and the comarcas indígenas that rank as provinces; Naso Tjër Di was made in
  2020 (cut from Bocas del Toro): check Natural Earth has it, geoBoundaries ADM1 if not, and record the count built.
  Comarcas' names in their own languages on the card where found.
- **Dominican Republic:** 32 parts; Santo Domingo province and the National District are told apart (a circle for the
  National District if it's too small to tap at a usable zoom).

Every country: Find and Name for the parts and capitals (games 5 and 6 where the table says), the Learning card, Focus
on, a stats tab, the high-resolution coast. No timelines or layers.

## Part 1: downloads

1. Add the five to `tools/fetch_country_data.py` (local Wikipedia language: es for all five) and `COUNTRY_QID`.
2. `--extras` and `--census`, with searches for the facts below (for example "Tikal", "Maya civilization", "Lake
   Atitlán", "Guatemalan coffee", "Copán", "Garifuna", "Bay Islands Department", "Biodiversity of Costa Rica",
   "Arenal Volcano", "Panama Canal", "Darién Gap", "Comarcas of Panama", "Colonial Zone (Santo Domingo)", "Merengue
   music", "Baseball in the Dominican Republic").
3. **Fonts:** Latin covers everything (ñ á é í ó ú ü); Mayan and Ngäbere names are in Latin script.
4. **Shapes:** Natural Earth admin-1 where current; geoBoundaries ADM1 where not (Panama's Naso Tjër Di probably). Check
   every count (22, 18, 7, 14, 32).
5. **Populations: the latest official figure by default:** INE Guatemala (the 2018 census or a later projection), INE
   Honduras, INEC Costa Rica (the 2022 census), INEC Panama (the 2023 census), ONE (the 2022 census); each checked
   against the national total.
6. Download log at the end of this file.

## Part 2: builds

Order: **Costa Rica, Honduras, Guatemala, the Dominican Republic, Panama** (Panama last: the comarca count).

1. Plans first: `<Country>_plan.md` for each, with no open questions.
2. Build, wire, test (all must pass), preview, PLAN.md, results and decisions to check at the end of this file.
3. **Tests also check:** the Bay Islands oval and Cocos Island (if an inset) tap right; the National District and Santo
   Domingo province are told apart.

## Learning card facts (approved by the user 2026-12-02)

The same base card and the 17 shared facts as [overnight_v13.md](overnight_v13.md).

**Plus three for each country (approved 2026-12-02):**

- **Guatemala:** Maya site; volcano or lake; Indigenous language spoken there.
- **Honduras:** Maya site or Garifuna heritage; reef, island or beach; coffee or banana history.
- **Costa Rica:** national park or volcano; wildlife (sloths, turtles, quetzals...); coffee or ecotourism.
- **Panama:** the canal or a port; Indigenous people (Guna, Emberá, Ngäbe...); islands or rainforest.
- **Dominican Republic:** beach or resort; colonial heritage (Santo Domingo's Colonial Zone...); baseball player from there.

## Download log (2026-12-02)

Downloaded on 2026-12-02 (the user asked for the data straight after deciding the batches).
`python tools/fetch_country_data.py --extras --no-images <codes>`, then `--census`, `python tools/fetch_boundaries.py`
(geoBoundaries, with each file's licence in its .json), `python tools/fetch_osm_admin.py` where named, then the flags
and coats of arms at Commons' pace. Fonts: Noto Sans Georgian, Armenian and Myanmar in tools/downloads/fonts/ (OFL).

| Country | Wikidata divisions (current, every level with an ISO code) | Natural Earth admin-1 | English articles | Local articles | List articles | Flags | Coats of arms | Coast | Census items | geoBoundaries (and OSM) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Guatemala | 22 | 22 | 22 | 22 (es) | 8 | 17 | 20 | 0.3 MB | 23 | GTM_ADM1 |
| Honduras | 18 | 18 | 18 | 18 (es) | 8 | 7 | 4 | 1.0 MB | 19 | HND_ADM1 |
| Costa Rica | 7 | 7 | 7 | 7 (es) | 8 | 7 | 7 | 0.4 MB | 8 | CRI_ADM1 |
| Panama | 14 | 12 | 14 | 14 (es) | 9 | 13 | 3 | 1.2 MB | 14 | PAN_ADM1; OSM admin4 |
| Dominican Republic | 34 | 32 | 32 | 34 (es) | 8 | 1 | 5 | 0.3 MB | 33 | DOM_ADM1 |

**Shapes to use** (checked 2026-12-02):

- **Guatemala, Honduras, Costa Rica:** Natural Earth (22, 18, 7: current); geoBoundaries (OSM-derived) to check.
- **Panama:** **OpenStreetMap's 14** (`osm/admin4.geojson`, ODbL: credit it): the only source with both Panamá Oeste
  (2014) and Naso Tjër Di (2020). Natural Earth has 12 (neither), geoBoundaries 13 (no Naso).
- **Dominican Republic:** Natural Earth's 32 (current; geoBoundaries is the same file).
- **Flags and coats:** Guatemala 17 flags and 20 coats of 22, Honduras 7 and 4 of 18 (one coat failed: Ocotepeque),
  Costa Rica all 7 of both, Panama 13 flags and 3 coats of 14, the Dominican Republic 1 and 5 of 32. So games 5 and 6
  on for **Costa Rica**; Guatemala and Panama only if the articles' infoboxes complete them (a judgement call);
  off for Honduras and the Dominican Republic.
- **Cocos Island:** in Costa Rica's coast file (its own window).

## Results (builds, 2026-12-05)

Built on the `overnight3` branch (the user: "do v15"), one commit per country, not pushed.

- **Costa Rica** ([Costa_Rica_plan.md](../Costa_Rica_plan.md)): 7 provinces, Natural Earth; INEC 2022 census
  (5,044,197); flags for games 5 and 6; Cocos Island in a framed inset (×3). `--maps cr`: 7 parts, all open their card,
  no names cross-accepted, every capital has a dot, 7 flags, tap accuracy 100% / 100% / 100%; the Cocos inset opens
  Puntarenas.
  - Decisions to check: flags (not the coats of arms, also complete) for games 5 and 6.
- **Honduras** ([Honduras_plan.md](../Honduras_plan.md)): 18 departments, Natural Earth; the 2013 census (8,303,340);
  no flag games; the Bay Islands in an oval. `--maps hn`: 18 parts, all open their card, no names cross-accepted, every
  capital has a dot, tap accuracy 100% / 100% / 100%; the Bay Islands' oval taps right.
  - Decisions to check: the 2013 census (the last; projections not downloaded), 431 short of the published total
    (the sources' gap).
- **Guatemala** ([Guatemala_plan.md](../Guatemala_plan.md)): 22 departments, Natural Earth; the 2018 census
  (14,901,286); no flag games (17 flags and 20 coats of 22). `--maps gt`: 22 parts, all open their card, no names
  cross-accepted, every capital has a dot, tap accuracy 100% / 100% / 100%.
  - Decisions to check: no flag games (incomplete symbols; the flags show on the cards). Sacatepéquez needed no circle.
- **The Dominican Republic** ([Dominican_Republic_plan.md](../Dominican_Republic_plan.md)): 31 provinces and the National
  District, Natural Earth; the 2022 census (10,760,028); no flag games. `--maps do`: 32 parts, all open their card, no
  names cross-accepted, every capital has a dot, tap accuracy 100% / 99.5% / 100%; the National District and Santo
  Domingo Province tap apart.
  - Decisions to check: Barahona's population is the total less the other 31 (150,884), its census figure not being in
    the downloads. Santo Domingo Province's capital is Santo Domingo Este.
- **Panama** ([Panama_plan.md](../Panama_plan.md)): **14 parts built** (10 provinces and 4 comarcas, Panamá Oeste and Naso
  Tjër Di included), OpenStreetMap (credited); the 2023 census (4,064,780); no flag games (13 flags of 14). `--maps pa`:
  14 parts, all open their card, no names cross-accepted, every capital has a dot, tap accuracy 100% / 100% / 100%.
  - Decisions to check: Naso Tjër Di has no population of its own in the 2023 census (counted with Bocas del Toro): its
    card shows none and says so. The map's unit is "Provinces and comarcas".

**All five built** (2026-12-05), one commit each on `overnight3`, not pushed.
