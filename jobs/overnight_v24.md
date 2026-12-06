# Job: overnight v24, five East African and Horn of Africa country maps

South Sudan, Somalia, Eritrea, Djibouti and Malawi. Chosen by the user on 2026-12-04 (the user: "the rest, in sensible groups, not necessarily 5 per group if the
countries are tiny"). **Decided with the user (levels 2026-12-04, card facts approved 2026-12-05); the downloads
are done (2026-12-05, see the log at the end); **all five built 2026-12-06** (see the results at the end).**

**Don't start this job until the user says so**, and don't change the other job files to make room for it. Don't commit
or push until the user says so.

It works like [overnight_v17.md](overnight_v17.md): the shared builder (`tools/build_country.py`, `tools/<code>_facts.py`),
one `NEW_MAPS` row and a projection style each (add the style first), the same tests. Where this file and the earlier
ones differ, this file wins.

## The countries (proposed 2026-12-04)

| Country | Code | Parts (proposed) | Games 5 and 6 | Small parts |
| --- | --- | --- | --- | --- |
| South Sudan | `ss` | 10 states + 3 administrative areas: 13 (Abyei grey) | none expected | – |
| Somalia | `so` | 18 regions, with Somaliland as a region filter (decided 2026-12-04) | none expected | – |
| Eritrea | `er` | 6 regions | none expected | the Dahlak islands as an island oval if needed |
| Djibouti | `dj` | 5 regions + Djibouti city: 6 | none expected | a circle for Djibouti city |
| Malawi | `mw` | **default:** 28 districts, with the 3 regions as a region filter | none expected | Likoma and Chizumulu (islands in the lake) as an oval |

- **South Sudan:** 10 states and the 3 administrative areas (Abyei, Pibor, Ruweng) as restored in 2020. **Abyei**
  (claimed by both Sudans, on the disputes layer): grey with its dispute card, as on Sudan's map (v20); the Ilemi
  Triangle (Kenya-administered, on the layer): outside the map's parts. So 12 tappable parts. Independence (2011) and
  the civil war: plain lines on the country card.
- **Somalia (decided by the user 2026-12-04: the 18 regions, as proposed):** the 18 regions (pre-1991, still official and used for statistics) or the federal member
  states (Puntland, Jubaland, South West, Hirshabelle, Galmudug, Banadir, and Somaliland, which declared independence
  in 1991 and is recognised by almost no one (Israel recognised it in 2025); Somaliland is on the disputes layer). **The 18
  regions**, with Somaliland as a region filter and a line on its regions' cards; the member states as a second set
  later. Somali and Arabic names.
- **Eritrea:** 6 regions. Badme (the 2002 boundary ruling, handed over in 2018): a line on Gash-Barka's card.
- **Djibouti:** 5 regions and the city of Djibouti.
- **Malawi (default: the proposal stands unless the user says otherwise):** 28 districts in 3 regions. **Proposed: the
  28 districts** (the 3 regions are few, like Togo's 5); Likoma and Chizumulu (a district inside Mozambique's waters)
  as an island oval. Lake Malawi's northern dispute (with Tanzania) is on the disputes layer since v12.

Every country: Find and Name for the parts and capitals (games 5 and 6 where the table says), the Learning card, Focus
on, a stats tab, the high-resolution coast (South Sudan and Malawi are landlocked: lakes only). No timelines or layers.

## Part 1: downloads

1. Add the five to `tools/fetch_country_data.py` (local Wikipedia languages: en, so (and ar), ti (and ar), fr (and ar), en (and ny)) and `COUNTRY_QID`.
2. `--extras` and `--census`, with searches for the facts below (for example "Sudd", "Boma National Park", "Nile", "Laas Geel", "Mogadishu", "Somaliland", "Asmara", "Dahlak Archipelago", "Adulis", "Lake Assal", "Lake Abbe", "Gulf of Tadjoura", "Lake Malawi National Park", "Mount Mulanje", "Zomba Plateau").
3. **Fonts:** Ge'ez (Ethiopic, in the subset since v8) for Tigrinya; Arabic; Latin for the rest.
4. **Shapes:** Natural Earth admin-1 where current; geoBoundaries ADM1 (or ADM2 dissolved) or OSM where not. Check every
   count (13, 18 or the states, 6, 6, 28). Licences: public domain, CC0 or CC BY; ODbL (OSM) with its credit; anything share-alike needs the
   user's approval.
5. **Populations: the latest official figure by default:** the NBS South Sudan (the latest projection; the census is 2008: say so), the SNBS Somalia (the latest estimate: no census since 1975), Eritrea (no census ever: UN estimates, say so), INSD Djibouti (the 2024 census), NSO Malawi (the 2018 census or a later projection); each checked against the national total.
6. The second levels for later: Somalia's federal member states, Malawi's 3 regions as the filter.
7. Download log at the end of this file.

## Part 2: builds

Order: **Djibouti, Eritrea, Malawi, South Sudan, Somalia (Somalia last: its level)**.

1. Plans first: `<Country>_plan.md` for each, with no open questions.
2. Build, wire, test (all must pass), preview, PLAN.md, results and decisions to check at the end of this file.
3. **Tests also check:** Abyei is grey, untappable and opens its dispute card; Djibouti city and the Likoma oval tap right.

## Learning card facts (approved by the user 2026-12-05)

Every card also has the name, kind, capital, population (latest figure), area and rank, and the flag or coat of arms
where there is one. Leave out any fact that isn't found rather than guess, and never repeat a fact under two headings
on one card (the user, 2026-12-04: Rwanda's memorials).

**All of them: the same 17 as every batch since v5** (see [overnight_v13.md](overnight_v13.md)).

**Plus three for each country (approved 2026-12-05):**

- **South Sudan:** wetland or wildlife (the Sudd, the antelope migration...); main ethnic group (Dinka, Nuer,
  Shilluk...); river or oil.
- **Somalia:** coast, port or old city (Mogadishu, Berbera, Zeila...); clan family (as a plain line where it's well
  sourced) or ancient site (Laas Geel's cave paintings); livestock, frankincense or fishing.
- **Eritrea:** Italian colonial or ancient heritage (Asmara's modernist buildings, Adulis...); main ethnic group
  (Tigrinya, Tigre, Afar...); coast, islands or highland.
- **Djibouti:** salt lake or volcanic landscape (Lake Assal, Lake Abbe); main group (Somali Issa, Afar); port or
  shipping.
- **Malawi:** lake, mountain or plateau (Lake Malawi, Mulanje, Zomba); main ethnic group (Chewa, Lomwe, Yao...); tea,
  tobacco or other crop.

## Download log (2026-12-05)

Downloaded overnight on 2026-12-05 (jobs/OVERNIGHT_DOWNLOADS.md). `python tools/fetch_country_data.py --extras --no-images <codes>`,
then `--census`, `python tools/fetch_boundaries.py` (ADM1 and ADM2 for every country, with each file's licence in its .json),
`python tools/fetch_osm_admin.py` where named (and tools/fetch_osm_landmarks.py for the Vatican), then the flags and coats of
arms. Licences in the table: PD public domain, CC0, CC BY, ODbL (credit OpenStreetMap), CC BY-SA (not to be used without the
user's approval).

| Country | Wikidata divisions (current of all) | Natural Earth admin-1 | English articles | Local articles | List articles | Flags | Coats of arms | Coast | Census items | geoBoundaries and OSM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| South Sudan | 10 of 10 | 0 | 10 | 10 (en) | 4 | 10 | 0 | 0.0 MB | 11 | ADM1 10 (CC BY); ADM2 78 (CC BY) |
| Somalia | 18 of 18 | 13 | 17 | 17 (so), 18 (ar) | 5 | 0 | 0 | 0.6 MB | 9 | ADM1 18 (ODbL); ADM2 118 (CC BY) |
| Eritrea | 6 of 6 | 6 | 6 | 6 (ti), 6 (ar) | 4 | 0 | 0 | 1.0 MB | 1 | ADM1 6 (ODbL); ADM2 58 (CC BY) |
| Djibouti | 6 of 6 | 6 | 6 | 6 (fr), 6 (ar) | 4 | 0 | 1 | 0.1 MB | 3 | ADM1 6 (PD); ADM2 11 (CC BY) |
| Malawi | 31 of 31 | 28 | 31 | 31 (en), 6 (ny) | 5 | 0 | 0 | 0.1 MB | 4 | ADM1 3 (ODbL); ADM2 16 (CC BY) |

**Shapes to use** (checked 2026-12-05):

- **South Sudan:** geoBoundaries **SSD ADM1** (CC BY): the 10 states; the 3 administrative areas (Abyei, Pibor, Ruweng) are inside them there: cut Pibor and Ruweng at build time (Abyei grey from the disputes layer). Natural Earth has none (0). **All 10 state flags on Commons.**
- **Somalia:** geoBoundaries **SOM ADM1** (ODbL): the 18 regions (Natural Earth 13). ADM2 the 118 districts (for later); the member states to dissolve from the regions later.
- **Eritrea:** Natural Earth's 6 and geoBoundaries ERI ADM1 (ODbL) agree.
- **Djibouti:** Natural Earth's 6 and geoBoundaries DJI ADM1 (public domain) agree.
- **Malawi:** **Natural Earth's 28 districts** (public domain); geoBoundaries ADM1 is the 3 regions (for the filter), ADM2 only 16 (old).

## Results (builds, 2026-12-06)

Built on the `overnight4` branch (the user: "merge then do next"), one commit per country, not pushed.

- **Djibouti** ([Djibouti_plan.md](../Djibouti_plan.md)): 5 regions and the city of Djibouti, Natural Earth (public
  domain); **the 2024 census** (1,066,809); no flag games. `--maps dj`: 6 parts, all open their card, no names cross-accepted,
  every capital has a dot, tap accuracy 100% / 100% / 100%; Djibouti city taps right with no circle needed.
- **Eritrea** ([Eritrea_plan.md](../Eritrea_plan.md)): 6 regions, Natural Earth (public domain); the statistics office's
  undated estimates (5,822,875; Eritrea has never held a census); no flag games; the Ethiopic font rebuilt for Tigrinya.
  Badme on Gash-Barka's card. `--maps er`: 6 parts, all open their card, no names cross-accepted, every capital has a dot,
  tap accuracy 100% / 100% / 100%; the Tigrinya name shows in its font (Libya's Tifinagh now checked too).
  - Decisions to check: the populations, the only official ones by region, but undated and well above the UN's estimate
    of the total (about 3.6 million).
- **Malawi** ([Malawi_plan.md](../Malawi_plan.md)): 28 districts with the 3 regions as a region filter, Natural Earth
  (public domain; Karonga re-coded); the 2018 census (17,563,749); no flag games. `--maps mw`: 28 parts, all open their card,
  no names cross-accepted, every capital has a dot, tap accuracy 100% / 100% / 100%; Likoma's oval taps right on both
  islands; the filters show 6, 9 and 13.
- **South Sudan** ([South_Sudan_plan.md](../South_Sudan_plan.md)): 10 states and the Greater Pibor and Ruweng areas,
  dissolved from geoBoundaries' counties (credited); Abyei grey with its dispute card; the 2010 projections (8,923,553; the
  2008 census is the last); games 5 and 6 off (the 10 state flags on their cards). `--maps ss`: 12 parts, all open their
  card, no names cross-accepted, every capital has a dot, tap accuracy 100% / 100% / 100%; the Abyei tests pass.
  - Decisions to check: the 2010 projections, old but the latest official figures by state; flag games off as the two
    areas have no flags.
- **Somalia** ([Somalia_plan.md](../Somalia_plan.md)): 18 regions with Somaliland as a region filter, geoBoundaries (from
  OpenStreetMap, credited); OCHA's 2025 estimates (19,280,850); no flag games. A builder option (`ALSO_A3`) for Natural
  Earth's separate Somaliland. `--maps so`: 18 parts, all open their card, no names cross-accepted, every capital has a dot,
  tap accuracy 100% / 100% / 100%; Banaadir taps right; the filters show 5 and 13.
  - Decisions to check: the clan-family lines are broad (the main family or clan per region); areas measured from the
    shapes; Sool's card names the fighting since 2023 at Las Anod.

**All five built** (2026-12-06), one commit each on `overnight4`, not pushed.
