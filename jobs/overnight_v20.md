# Job: overnight v20, five African country maps (Africa II)

Zimbabwe, Sudan, Mali, Rwanda and Namibia. Chosen by the user on 2026-12-04. **Decided with the user on 2026-12-04 (levels and card
facts approved); the downloads are done (2026-12-04, see the log at the end); the builds aren't started.**

**Don't start this job until the user says so**, and don't change the other job files to make room for it. Don't commit
or push until the user says so.

It works like [overnight_v9.md](overnight_v9.md): the shared builder, one `NEW_MAPS` row and a projection style each,
the same tests. Where this file and the earlier ones differ, this file wins.

## The countries (decided 2026-12-04)

| Country | Code | Parts (proposed) | Games 5 and 6 | Small parts |
| --- | --- | --- | --- | --- |
| Zimbabwe | `zw` | 8 provinces + Harare and Bulawayo (cities with provincial status): 10 | none expected | circles for Harare and Bulawayo |
| Sudan | `sd` | 18 states, with the Hala'ib Triangle and Abyei grey | none expected | – |
| Mali | `ml` | **check the count:** the regions in force and drawn (OSM has the 19 + Bamako: see the log) | none expected | a circle for Bamako |
| Rwanda | `rw` | 4 provinces + Kigali City: 5 (decided 2026-12-04) | none expected | a circle for Kigali (5 parts) |
| Namibia | `na` | 14 regions | none expected: check | – |

- **Zimbabwe:** 10 parts; English names, Shona and Ndebele on the card where found. Victoria Falls and Lake Kariba
  shared with Zambia (v17).
- **Sudan:** 18 states (West Kordofan since 2013, Central Darfur and East Darfur since 2012). **The Hala'ib Triangle**
  (governed by Egypt, claimed by Sudan) and **Abyei** (claimed by both Sudans, under a UN force): grey, untappable as
  parts, with their dispute cards (both already on the disputes layer), drawn as governed, as Nepal's Kalapani was.
  Bir Tawil isn't Sudan's (it's grey on Egypt's map already). The war since 2023: a plain line on the country card and
  the Darfur states' and Khartoum's cards, no areas of control drawn. Arabic names.
- **Mali (check the count):** the 2012 law made 19 regions and Bamako, brought in step by step (Taoudénit and Ménaka from
  2016, more since 2023). Build whatever is in force **and** has drawn lines (geoBoundaries, OSM), most likely the 8 old
  regions, Taoudénit, Ménaka and Bamako; record the choice. Northern Mali's conflict and the 2024 exit from ECOWAS: a
  plain line on the country card. French names, Bambara on the card where found.
- **Rwanda (decided by the user 2026-12-04): 5 parts** (4 provinces and Kigali City), like Uganda's 4 regions, with the
  30 districts downloaded for later. (Not chosen: the 30 districts as the parts.) Kinyarwanda,
  English and French names. The 1994 genocide: its memorials on the cards where they are (the user's call is in the
  facts below).
- **Namibia:** 14 regions (Kavango split into Kavango East and West in 2013; Caprivi renamed Zambezi the same year).
  Walvis Bay is part of Erongo. English names, Afrikaans and local names on the card where found.

Every country: Find and Name for the parts and capitals (games 5 and 6 where the table says), the Learning card, Focus
on, a stats tab, the high-resolution coast (Zimbabwe, Mali and Rwanda are landlocked: lakes only). No timelines or
layers.

## Part 1: downloads

1. Add the five to `tools/fetch_country_data.py` (local Wikipedia languages: en (and sn), ar, fr (and bm), rw (and fr),
   en (and af)) and `COUNTRY_QID`.
2. `--extras` and `--census`, with searches for the facts below (for example "Great Zimbabwe", "Victoria Falls",
   "Matobo National Park", "Pyramids of Meroë", "Jebel Barkal", "Suakin", "Timbuktu", "Great Mosque of Djenné",
   "Bandiagara Escarpment", "Mali Empire", "Lake Kivu", "Volcanoes National Park", "Kigali Genocide Memorial",
   "Sossusvlei", "Etosha National Park", "Fish River Canyon", "Skeleton Coast").
3. **Fonts:** Arabic for Sudan; Latin for the rest.
4. **Shapes:** Natural Earth admin-1 where current; geoBoundaries ADM1 or OSM where not (Sudan's 18, Mali's regions).
   Check every count (10, 18, Mali's, 5 or 30, 14).
5. **Populations: the latest official figure by default:** ZimStat (the 2022 census), Sudan's CBS (the latest estimate;
   the census is 2008: say so), INSTAT Mali (the 2022 census), NISR Rwanda (the 2022 census), NSA Namibia (the 2023
   census); each checked against the national total.
6. The second levels for later: Rwanda's 30 districts (if not built now), Zimbabwe's districts.
7. Download log at the end of this file.

## Part 2: builds

Order: **Namibia, Zimbabwe, Rwanda, Sudan, Mali** (Mali last: its count).

1. Plans first: `<Country>_plan.md` for each, with no open questions.
2. Build, wire, test (all must pass), preview, PLAN.md, results and decisions to check at the end of this file.
3. **Tests also check:** the Hala'ib Triangle and Abyei are grey, untappable as parts and open their dispute cards;
   Harare, Bulawayo, Bamako and Kigali tap right.

## Learning card facts (approved by the user 2026-12-04)

The same base card and the 17 shared facts as [overnight_v13.md](overnight_v13.md).

**Plus three for each country (approved 2026-12-04):**

- **Zimbabwe:** ancient site (Great Zimbabwe, Khami...); main language (Shona, Ndebele...); mining or farming (gold,
  platinum, tobacco...).
- **Sudan:** ancient Nubian site (Meroë, Jebel Barkal...); the Nile (the Blue, the White or the joined river); gum
  arabic, cotton or other crop.
- **Mali:** old empire or trading city (Ghana, Mali, Songhai; Timbuktu, Djenné...); main ethnic group (Bambara, Fulani,
  Tuareg, Dogon...); music tradition (griots, desert blues...).
- **Rwanda:** lake or volcano; genocide memorial; coffee or tea. **The memorial only where there's a main one** (decided by
  the user 2026-12-04): Kigali (Gisozi), Southern (Murambi), Eastern (Nyamata and Ntarama), Western (Bisesero);
  Northern's card leaves it out. **No repeats:** these four are also the UNESCO World Heritage site (2023), so on those
  cards the UNESCO fact is left out (or names another site if the part has one) rather than repeating the memorial.
- **Namibia:** desert or canyon (the Namib, the Kalahari, Fish River Canyon...); main ethnic group (Ovambo, Herero,
  Himba, Nama...); diamonds, uranium or other mining.

## Download log (2026-12-04)

Downloaded on 2026-12-04 (the user asked for the data straight after deciding the batches).
`python tools/fetch_country_data.py --extras --no-images <codes>`, then `--census`, `python tools/fetch_boundaries.py`
(geoBoundaries, with each file's licence in its .json), `python tools/fetch_osm_admin.py` where named, then the flags
and coats of arms (the same command without `--no-images`).

| Country | Wikidata divisions (current) | Natural Earth admin-1 | English articles | Local articles | List articles | Flags | Coats of arms | Coast | Census items | geoBoundaries (and OSM) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Zimbabwe | 10 | 10 | 9 | – | 7 | 0 | 0 | 0.1 MB | 3 | ZWE_ADM1, ZWE_ADM2 |
| Sudan | 18 | 17 | 18 | 18 (ar) | 8 | 9 | 18 | 0.4 MB | 17 | SDN_ADM1; OSM admin4 |
| Mali | 20 | 9 | 19 | 20 (fr) | 8 | 0 | 1 | 0.2 MB | 9 | MLI_ADM1; OSM admin4 |
| Rwanda | 5 | 5 | 5 | 5 (rw), 5 (fr) | 7 | 0 | 0 | 0.0 MB | 6 | RWA_ADM1, RWA_ADM2 |
| Namibia | 14 | 13 | 14 | – | 8 | 0 | 1 | 0.3 MB | 15 | NAM_ADM1 |

**Shapes to use** (checked 2026-12-04):

- **Zimbabwe:** geoBoundaries **ZWE ADM1** (CC BY 3.0 IGO, ZimStat): the 10; ADM2 the 91 districts (for later). Census:
  ZimStat at build time (Wikidata has 3).
- **Sudan:** **OSM admin level 4** (ODbL: credit it): exactly the 18 states; geoBoundaries SDN ADM1 has 19 (the 18 and
  Abyei, CC BY 3.0 IGO: use it for Abyei's line, or the disputes layer's); Natural Earth has 17. **All 18 coats of
  arms on Commons** (9 flags): games 5 and 6 possible with coats of arms, unlike the plan's "none expected" (a
  judgement call in the build: check they are official).
- **Mali: 20 parts in OSM** (ODbL): the 19 regions of the 2012 law and Bamako, all with ISO codes (ML-1 to ML-19, ML-BKO)
  and all 20 on Wikidata as current. geoBoundaries MLI ADM1 (CC BY 4.0, 2021) and Natural Earth have only 9 (the 8
  old regions and Bamako). **Proposed in the build: the 20** (in force and drawn), the old 8 + Bamako as the
  alternative; record it.
- **Rwanda:** geoBoundaries **RWA ADM1** (CC BY 4.0): the 5; ADM2 the 30 districts (CC BY 4.0, for later).
- **Namibia:** geoBoundaries **NAM ADM1** (public domain, Natural Earth 2022): the 14 with Kavango East and West; the
  ne10 file here has 13 (older).

## Results (builds, 2026-12-05)

Built on the `overnight3` branch (the user: "do v20"), one commit per country, not pushed.

- **Namibia** ([Namibia_plan.md](../Namibia_plan.md)): 14 regions, OpenStreetMap (fetched at build time, credited); the 2023
  census (3,022,401); no flag games. `--maps na`: 14 parts, all open their card, no names cross-accepted, every capital
  has a dot, tap accuracy 100% / 100% / 100%.
  - Decisions to check: OpenStreetMap instead of geoBoundaries (whose file has the old single Kavango).
- **Zimbabwe** ([Zimbabwe_plan.md](../Zimbabwe_plan.md)): 8 provinces, Harare and Bulawayo, geoBoundaries (credited); the
  2022 census (15,178,957); no flag games. `--maps zw`: 10 parts, all open their card, no names cross-accepted, every
  capital has a dot, tap accuracy 100% / 100% / 100%; Harare and Bulawayo tap right.
- **Rwanda** ([Rwanda_plan.md](../Rwanda_plan.md)): 4 provinces and Kigali, geoBoundaries (credited, cut to the land);
  the 2022 census (13,246,394); no flag games. The memorials on Kigali's, Southern's, Eastern's and Western's cards only,
  not repeated as UNESCO (Western's UNESCO line is Nyungwe). `--maps rw`: 5 parts, all open their card, no names
  cross-accepted, every capital has a dot, tap accuracy 100% / 100% / 100%; Kigali taps right.
  - Decisions to check: Northern's capital is Byumba (Gicumbi).
- **Sudan** ([Sudan_plan.md](../Sudan_plan.md)): 18 states, OpenStreetMap (credited); the CBS projections by state
  (48,016,211); no flag games. The Hala'ib Triangle (Egypt's land) and Abyei (cut from West Kordofan) grey, each opening its
  dispute card. `--maps sd`: 18 parts, all open their card, no names cross-accepted, every capital has a dot, tap
  accuracy 100% / 100% / 100%; both dispute taps pass.
  - Decisions to check: no flag games (the 18 emblems' official status unconfirmed); the population projections are of
    mixed years (the 2008 census is the last).
- **Mali** ([Mali_plan.md](../Mali_plan.md)): **20 parts built** (the 19 regions of the 2012 law and Bamako), OpenStreetMap
  (credited); the 2022 census by region (22,671,478); no flag games. `--maps ml`: 20 parts, all open their card, no names
  cross-accepted, every capital has a dot, tap accuracy 100% / 100% / 100%; Bamako taps right.
  - Decisions to check: the 20 parts (in force and drawn) rather than the old 8 and Bamako; the regional census figures
    add up to about 276,000 more than the report's national total.

**All five built** (2026-12-06), one commit each on `overnight3`, not pushed.
