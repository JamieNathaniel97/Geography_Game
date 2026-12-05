# Job: overnight v24, five East African and Horn of Africa country maps

South Sudan, Somalia, Eritrea, Djibouti and Malawi. Chosen by the user on 2026-12-04 (the user: "the rest, in sensible groups, not necessarily 5 per group if the
countries are tiny"). **Proposed 2026-12-04: the levels and card facts below wait for the user's approval; the downloads
aren't done; the builds aren't started.**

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

## Learning card facts (proposed 2026-12-04)

Every card also has the name, kind, capital, population (latest figure), area and rank, and the flag or coat of arms
where there is one. Leave out any fact that isn't found rather than guess, and never repeat a fact under two headings
on one card (the user, 2026-12-04: Rwanda's memorials).

**All of them: the same 17 as every batch since v5** (see [overnight_v13.md](overnight_v13.md)).

**Plus three for each country (proposed):**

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

## Download log

Not started.
