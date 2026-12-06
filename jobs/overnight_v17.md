# Job: overnight v17, five African country maps (Africa I)

Angola, Madagascar, Zambia, Cameroon and Senegal. Chosen by the user on 2026-12-04. **Decided with the user on 2026-12-04 (levels and
card facts approved); the downloads are done (2026-12-04, see the log at the end); the builds aren't started.**

**Don't start this job until the user says so**, and don't change the other job files to make room for it. Don't commit
or push until the user says so.

It works like [overnight_v9.md](overnight_v9.md): the shared builder (`tools/build_country.py`, `tools/<code>_facts.py`),
one `NEW_MAPS` row and a projection style each (add the style first), the same tests. Where this file and the earlier
ones differ, this file wins. The builder options added in the v9 to v12 run (`CLIP_A3`, `CARVE`, `MIN_PIECE`, the
`disputes` option on a `NEW_MAPS` row) are there to use.

## The countries (decided 2026-12-04)

| Country | Code | Parts (proposed) | Games 5 and 6 | Small parts |
| --- | --- | --- | --- | --- |
| Angola | `ao` | **check the count:** 21 provinces (the 2024 law, in force from 2025), or the 18 before it | none expected: check | – (Cabinda is an exclave: drawn, no inset) |
| Madagascar | `mg` | 23 regions (decided 2026-12-04; **24** since Ambatosoa: see the log), with the 6 former provinces as a region filter | none expected: check | – |
| Zambia | `zm` | 10 provinces | none expected | – |
| Cameroon | `cm` | 10 regions | none expected: check | – |
| Senegal | `sn` | 14 regions | none expected: check | – (the Gambia is a hole: its own country) |

- **Angola (check the count):** a 2024 law split Moxico (Moxico, Moxico Leste), Cuando Cubango (Cuando, Cubango) and
  Luanda (Luanda, Icolo e Bengo), making 21 provinces from 2025. **Proposed: the 21**, if a source draws the new lines
  (OSM, then geoBoundaries); otherwise the 18 with a line on the three cards, recorded. Portuguese names; Cabinda's
  separatist claim: a plain line on its card.
- **Madagascar (decided by the user 2026-12-04: the 23 regions):** the 23 regions (22 until Vatovavy-
  Fitovinany was split in 2021) are the top level since the 6 provinces were abolished in 2009. **The regions** (24 now: see the log),
  with the 6 old provinces as a region filter (`groups`). (Not chosen: the 6 provinces.) Malagasy names, French where used. The Glorioso Islands (on the disputes layer, claimed from France): not
  on this map's parts.
- **Zambia:** 10 provinces (Muchinga since 2011). English names. Lake Kariba and Victoria Falls shared with Zimbabwe
  (v20).
- **Cameroon:** 10 regions. The Anglophone crisis in the North-West and South-West regions since 2016: a plain line on
  those two cards. Bakassi (Cameroon's since 2008, by the ICJ ruling): a line on South-West's card, nothing drawn.
  French and English names.
- **Senegal:** 14 regions (Kaffrine, Kédougou and Sédhiou since 2008). The Gambia sits inside: its own country, not a
  part. Casamance's separatist conflict: a plain line on the Ziguinchor and Sédhiou cards. French names, Wolof on the
  card where found.

Every country: Find and Name for the parts and capitals (games 5 and 6 where the table says), the Learning card, Focus
on, a stats tab, the high-resolution coast (Zambia is landlocked: lakes only). No timelines or layers.

## Part 1: downloads

1. Add the five to `tools/fetch_country_data.py` (local Wikipedia languages: pt, mg (and fr), en, fr (and en), fr (and
   wo)) and `COUNTRY_QID`.
2. `--extras` and `--census`, with searches for the facts below (for example "Kalandula Falls", "Kizomba", "Tundavala",
   "Avenue of the Baobabs", "Tsingy de Bemaraha", "Lemurs of Madagascar", "Victoria Falls", "Kuomboka", "Copperbelt",
   "Mount Cameroon", "Bamoun Kingdom", "Foumban", "Gorée", "Lake Retba", "Touba", "Laamb").
3. **Fonts:** Latin covers everything (check Malagasy and Wolof letters: ô ñ ë à).
4. **Shapes:** Natural Earth admin-1 where current; geoBoundaries ADM1 or OSM where not (Angola's 21, Madagascar's 23).
   Check every count (21, 23, 10, 10, 14).
5. **Populations: the latest official figure by default:** INE Angola (the 2024 census), INSTAT Madagascar (the 2018
   census or later projection), ZamStats (the 2022 census), BUCREP/INS Cameroon (the latest projection; the census is
   2005), ANSD Senegal (the 2023 census); each checked against the national total.
6. The second levels for later: Madagascar's districts, Senegal's 46 departments.
7. Download log at the end of this file.

## Part 2: builds

Order: **Zambia, Senegal, Cameroon, Madagascar, Angola** (Angola last: its count).

1. Plans first: `<Country>_plan.md` for each, with no open questions.
2. Build, wire, test (all must pass), preview, PLAN.md, results and decisions to check at the end of this file.
3. **Tests also check:** the Gambia isn't part of Senegal's map; Cabinda taps as Cabinda; Madagascar's region filter
   shows each old province.

## Learning card facts (approved by the user 2026-12-04)

Every card also has the name, kind, capital, population (latest figure), area and rank, and the flag or coat of arms
where there is one. Leave out any fact that isn't found rather than guess.

**All five: the same 17 as every batch since v5** (see [overnight_v13.md](overnight_v13.md)).

**Plus three for each country (approved 2026-12-04):**

- **Angola:** oil, diamonds or coffee; main ethnic group (Ovimbundu, Mbundu, Bakongo...); music or dance (semba,
  kizomba, kuduro).
- **Madagascar:** wildlife found only there (lemurs, chameleons, baobabs); main ethnic group (Merina, Betsileo...);
  vanilla, cloves or other crop.
- **Zambia:** copper or other mining; main language (Bemba, Nyanja, Tonga, Lozi...); traditional ceremony (Kuomboka,
  Ncwala...).
- **Cameroon:** Anglophone or Francophone; main ethnic group; traditional kingdom or chiefdom (the Bamoun sultanate,
  the Lamidat of Ngaoundéré...).
- **Senegal:** main ethnic group (Wolof, Pulaar, Serer...); music or wrestling (mbalax, laamb); fishing, groundnuts or
  other trade.

## Download log (2026-12-04)

Downloaded on 2026-12-04 (the user asked for the data straight after deciding the batches).
`python tools/fetch_country_data.py --extras --no-images <codes>`, then `--census`, `python tools/fetch_boundaries.py`
(geoBoundaries, with each file's licence in its .json), `python tools/fetch_osm_admin.py` where named, then the flags
and coats of arms (the same command without `--no-images`).

| Country | Wikidata divisions (current) | Natural Earth admin-1 | English articles | Local articles | List articles | Flags | Coats of arms | Coast | Census items | geoBoundaries (and OSM) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Angola | 18 | 18 | 18 | 17 (pt) | 8 | 0 | 0 | 0.4 MB | 19 | AGO_ADM1; OSM admin4 |
| Madagascar | 24 (by Wikidata class: see below) | 22 | 24 | 24 (mg), 24 (fr) | 8 | 0 | 6 | 1.6 MB | 1 | MDG_ADM1, MDG_ADM2 |
| Zambia | 10 | 10 | 10 | – | 7 | 0 | 0 | 0.2 MB | 1 | ZMB_ADM1 |
| Cameroon | 10 | 10 | 10 | 10 (fr) | 8 | 0 | 0 | 0.3 MB | 11 | CMR_ADM1 |
| Senegal | 14 | 14 | 14 | 14 (fr), 14 (wo) | 8 | 0 | 1 | 0.4 MB | 15 | SEN_ADM1, SEN_ADM2 |

**Shapes to use** (checked 2026-12-04):

- **Angola:** **OpenStreetMap's admin level 4** (ODbL: credit it) has 20 of the 21 provinces of 2025 (Cuando, Cubango,
  Moxico Leste are there); **Icolo e Bengo isn't mapped yet**: cut it from Luanda province by its municipalities (OSM
  level 6 or 7, to fetch at build time) and record it. geoBoundaries AGO ADM1 (public domain) and Natural Earth have
  the 18. Wikidata lists only the 18 with ISO codes: the three new provinces' articles come from the list articles.
- **Madagascar: 24 regions, not 23:** Ambatosoa (cut from Analanjirofo, Maroantsetra and Mananara Avaratra districts) is
  new. ISO 3166-2 still lists the 6 abolished provinces, so `fetch_country_data.py` gained `WD_CLASS` (the parts picked
  by their Wikidata class, region of Madagascar, Q971831). Shapes: **dissolve geoBoundaries MDG ADM2's 119 districts**
  (CC BY 3.0 IGO, BNGRC/OCHA) into the 24; ADM1 (22, OSM-derived) and Natural Earth (22) are old. The 6 provinces for
  the region filter: by the regions' lists. Census figures: from INSTAT at build time (Wikidata has 1).
- **Zambia:** Natural Earth's 10 (current); geoBoundaries ZMB ADM1 (CC BY 4.0) a check. Census: ZamStats at build time.
- **Cameroon:** Natural Earth's 10; geoBoundaries CMR ADM1 (CC BY 3.0) a check.
- **Senegal:** Natural Earth's 14; geoBoundaries SEN ADM2 the 45 departments (for later; the 46th, Keur Massar, 2021,
  is missing).
- **Games 5 and 6 off for all five**, as planned (no full flag or coat sets).

## Results (builds, 2026-12-05)

Built on the `overnight3` branch (the user: "do v17"), one commit per country, not pushed.

- **Zambia** ([Zambia_plan.md](../Zambia_plan.md)): 10 provinces, Natural Earth; the 2022 census (19,610,769); no flag
  games. `--maps zm`: 10 parts, all open their card, no names cross-accepted, every capital has a dot, tap accuracy
  100% / 100% / 100%.
- **Senegal** ([Senegal_plan.md](../Senegal_plan.md)): 14 regions, Natural Earth; the 2023 census (18,032,474); no flag
  games; the Gambia grey, not a part. `--maps sn`: 14 parts, all open their card, no names cross-accepted, every capital
  has a dot, tap accuracy 100% / 100% / 100%; a tap on the Gambia opens no region.
  - Decisions to check: Wikidata's 2023 figures (the list article's Diourbel is older), one more than the published total.
- **Cameroon** ([Cameroon_plan.md](../Cameroon_plan.md)): 10 regions, Natural Earth; INS projections for 1 January 2025
  (29,442,300); no flag games. `--maps cm`: 10 parts, all open their card, no names cross-accepted, every capital has a
  dot, tap accuracy 100% / 100% / 100%.
  - Decisions to check: the populations were looked up at build time (citypopulation.de's table of the INS projections
    from the 2005 census), as the downloads' figures were from 2007 or didn't add up.
- **Madagascar** ([Madagascar_plan.md](../Madagascar_plan.md)): **24 regions** (Ambatosoa included), dissolved from
  geoBoundaries' 119 districts (credited); the 2018 census by region (25,767,958); no flag games; the 6 former provinces
  as a region filter. `--maps mg`: 24 parts, all open their card, no names cross-accepted, every capital has a dot, tap
  accuracy 100% / 100% / 100%; each province filter shows its regions.
  - Decisions to check: the districts of the three newer regions were moved by name (Ambatosoa, Vatovavy, Fitovinany);
    the census figures are the provisional ones by region (the final total is 93,762 lower).
- **Angola** ([Angola_plan.md](../Angola_plan.md)): **the 21 provinces of 2025**, OpenStreetMap's 20 (credited) and Icolo
  e Bengo as the hole among them; the 2024 census (36,604,681); no flag games; Cabinda in place. `--maps ao`: 21 parts,
  all open their card, no names cross-accepted, every capital has a dot, tap accuracy 100% / 100% / 100%; Cabinda and
  Icolo e Bengo tap right.
  - Decisions to check: Icolo e Bengo's shape is the unmapped hole in OpenStreetMap's provinces (its area matches the
    article's within 1%); the municipalities fetched at build time (set `ao6`) didn't have it either.

**All five built** (2026-12-06), one commit each on `overnight3`, not pushed.
