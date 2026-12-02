# Job: overnight v15, five Central American and Caribbean country maps

Guatemala, Honduras, Costa Rica, Panama and the Dominican Republic. Chosen by the user on 2026-12-02. **Decided with the
user on 2026-12-02 (levels and card facts approved); next the downloads, then the builds.**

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

## Download log

(Filled in when the downloads are done.)
