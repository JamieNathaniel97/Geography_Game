# Job: overnight v21, five Saharan and Sahel country maps

Libya, Chad, Niger, Burkina Faso and Mauritania. Chosen by the user on 2026-12-04 (the user: "the rest, in sensible groups, not necessarily 5 per group if the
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
| Libya | `ly` | 22 districts (shabiyat) | none expected | – |
| Chad | `td` | **check the count:** 23 provinces and N'Djamena | none expected | a circle for N'Djamena if needed |
| Niger | `ne` | 7 regions + Niamey: 8 | none expected | a circle for Niamey |
| Burkina Faso | `bf` | **check the count:** 17 regions (the 2025 reform), or the 13 before it | none expected | – |
| Mauritania | `mr` | 15 regions (Nouakchott in three) | none expected | circles or a magnifier for the three Nouakchott regions |

- **Libya:** the 22 districts of 2007 (the top level in use; the 3 historical regions, Tripolitania, Cyrenaica and
  Fezzan, as a region filter). Two rival governments since 2014: a plain line on the country card, nothing drawn.
  Arabic names; Tamazight (Tifinagh, the subset has it) where official.
- **Chad (check the count):** 23 provinces since 2018, N'Djamena among them; record the count built. The Aouzou Strip
  (Libya's claim, the ICJ ruled for Chad in 1994): a line on Borkou's or Tibesti's card. French and Arabic names.
- **Niger:** 7 regions and Niamey. The 2023 coup: a plain line on the country card. French names, Hausa on the card where
  found.
- **Burkina Faso (check the count):** a 2025 decree made 17 regions from the 13 (with new names in local languages):
  build the 17 if a source draws them, otherwise the 13, recorded. The 2022 coups and the jihadist conflict: a plain
  line on the country card.
- **Mauritania:** 15 regions (Nouakchott split into three in 2014). Western Sahara is on the disputes layer already
  (grey on Morocco's map); here it's outside the country. Arabic and French names.

Every country: Find and Name for the parts and capitals (games 5 and 6 where the table says), the Learning card, Focus
on, a stats tab, the high-resolution coast (Chad, Niger and Burkina Faso are landlocked: lakes only). No timelines or layers.

## Part 1: downloads

1. Add the five to `tools/fetch_country_data.py` (local Wikipedia languages: ar, fr (and ar), fr (and ha), fr, ar (and fr)) and `COUNTRY_QID`.
2. `--extras` and `--census`, with searches for the facts below (for example "Leptis Magna", "Ghadames", "Acacus Mountains", "Lake Chad", "Ennedi Plateau", "Zakouma National Park", "Agadez", "Aïr Mountains", "W National Park", "FESPACO", "Ruins of Loropéni", "Chinguetti", "Banc d'Arguin National Park", "Richat Structure").
3. **Fonts:** Arabic and Tifinagh (both in the subsets); Latin for the rest.
4. **Shapes:** Natural Earth admin-1 where current; geoBoundaries ADM1 (or ADM2 dissolved) or OSM where not. Check every
   count (22, 23 or 24, 8, 17 or 13, 15). Licences: public domain, CC0 or CC BY; ODbL (OSM) with its credit; anything share-alike needs the
   user's approval.
5. **Populations: the latest official figure by default:** Libya's Bureau of Statistics (the latest estimate; the census is 2006: say so), INSEED Chad (the latest projection), INS Niger (the latest projection; the census is 2012), INSD Burkina Faso (the 2019 census), ANSADE Mauritania (the 2023 census); each checked against the national total.
6. The second levels for later: Burkina Faso's provinces, Mauritania's departments.
7. Download log at the end of this file.

## Part 2: builds

Order: **Mauritania, Niger, Libya, Chad, Burkina Faso (Burkina Faso last: its count)**.

1. Plans first: `<Country>_plan.md` for each, with no open questions.
2. Build, wire, test (all must pass), preview, PLAN.md, results and decisions to check at the end of this file.
3. **Tests also check:** Niamey, N'Djamena and Nouakchott's three regions tap right; Libya's region filter shows each historical region.

## Learning card facts (approved by the user 2026-12-05)

Every card also has the name, kind, capital, population (latest figure), area and rank, and the flag or coat of arms
where there is one. Leave out any fact that isn't found rather than guess, and never repeat a fact under two headings
on one card (the user, 2026-12-04: Rwanda's memorials).

**All of them: the same 17 as every batch since v5** (see [overnight_v13.md](overnight_v13.md)).

**Plus three for each country (approved 2026-12-05):**

- **Libya:** ancient site (Greek, Roman, Garamantian...); desert or oasis (the Sahara, Ghadames, the Ubari lakes);
  oil field or port.
- **Chad:** lake, desert or plateau (Lake Chad, Ennedi, Tibesti...); main ethnic group (Sara, Arab, Kanembu...); wildlife
  park (Zakouma...).
- **Niger:** desert or mountains (the Ténéré, the Aïr); main ethnic group (Hausa, Zarma, Tuareg, Fulani...); trade or
  festival town (Agadez, the Cure Salée...).
- **Burkina Faso:** main ethnic group (Mossi, Fulani, Gurunsi...); traditional kingdom or chief (the Mogho Naba...);
  craft, film or festival (bronze casting, FESPACO, masks...).
- **Mauritania:** desert town or caravan heritage (Chinguetti, Ouadane...); main group (Moors, Haalpulaar, Soninke,
  Wolof...); fishing, iron ore or the coast.

## Download log (2026-12-05)

Downloaded overnight on 2026-12-05 (jobs/OVERNIGHT_DOWNLOADS.md). `python tools/fetch_country_data.py --extras --no-images <codes>`,
then `--census`, `python tools/fetch_boundaries.py` (ADM1 and ADM2 for every country, with each file's licence in its .json),
`python tools/fetch_osm_admin.py` where named (and tools/fetch_osm_landmarks.py for the Vatican), then the flags and coats of
arms. Licences in the table: PD public domain, CC0, CC BY, ODbL (credit OpenStreetMap), CC BY-SA (not to be used without the
user's approval).

| Country | Wikidata divisions (current of all) | Natural Earth admin-1 | English articles | Local articles | List articles | Flags | Coats of arms | Coast | Census items | geoBoundaries and OSM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Libya | 22 of 22 | 22 | 22 | 22 (ar) | 6 | 0 | 0 | 0.3 MB | 5 | ADM1 22 (PD) |
| Chad | 23 of 24 | 22 | 23 | 23 (fr), 23 (ar) | 5 | 0 | 1 | 0.0 MB | 24 | ADM1 23 (CC BY); ADM2 70 (CC BY) |
| Niger | 8 of 8 | 8 | 8 | 8 (fr), 8 (ha) | 5 | 0 | 0 | 0.1 MB | 9 | ADM1 6 (ODbL); ADM2 67 (CC BY); OSM admin4 8 |
| Burkina Faso | 58 of 58 | 45 | 58 | 58 (fr) | 5 | 0 | 0 | 0.0 MB | 12 | ADM1 13 (CC BY); ADM2 45 (CC BY); OSM admin4 13 |
| Mauritania | 16 of 16 | 13 | 16 | 16 (ar), 16 (fr) | 5 | 0 | 0 | 0.4 MB | 16 | ADM1 13 (CC BY-SA); ADM2 57 (CC BY); OSM admin4 15 |

**Shapes to use** (checked 2026-12-05):

- **Libya:** Natural Earth's 22 and geoBoundaries LBY ADM1 (public domain) agree: the 22 districts.
- **Chad:** geoBoundaries **TCD ADM1** (CC BY 4.0, UNHCR): 23 provinces; Natural Earth 22. Wikidata has 23 current: check N'Djamena is among them (the plan's 23 or 24).
- **Niger:** **OSM admin level 4** (ODbL): the 7 regions and Niamey (8); geoBoundaries has only 6, Natural Earth 8.
- **Burkina Faso:** **To check: the 2025 reform's 17 regions aren't drawn anywhere yet** (OSM and geoBoundaries both have the 13): build the 13, as the plan's fallback, and record it. ADM2 the 45 provinces (CC BY, for later).
- **Mauritania:** **OSM admin level 4** (ODbL): the 15 regions with Nouakchott's three; geoBoundaries' 13 are CC BY-SA (not used), Natural Earth 13.

## Results (builds, 2026-12-06)

Built on the `overnight4` branch (the user: "do v21"), one commit per country, not pushed.

- **Mauritania** ([Mauritania_plan.md](../Mauritania_plan.md)): 15 regions (Nouakchott in three), OpenStreetMap (credited); the
  2023 census (4,927,532; Tagant's figure from the list article); no flag games. `--maps mr`: 15 parts, all open their
  card, no names cross-accepted, every capital has a dot, tap accuracy 100% / 100% / 100%; Nouakchott's three regions tap
  right with no circles needed.
  - Decisions to check: the three Nouakchott regions' seats are given as their main communes (Tevragh Zeina, Dar Naim,
    Arafat).
- **Niger** ([Niger_plan.md](../Niger_plan.md)): 7 regions and Niamey, OpenStreetMap (credited; Niamey cut out of Tillabéri);
  INS Niger's 2020 estimates by region (24,166,090; the census is 2012); no flag games. `--maps ne`: 8 parts, all open
  their card, no names cross-accepted, every capital has a dot, tap accuracy 100% / 100% / 100%; Niamey taps right with no
  circle needed.
  - Decisions to check: the 2020 estimates (the latest set for all eight) rather than Wikidata's 2024 figure for Niamey alone.
- **Libya** ([Libya_plan.md](../Libya_plan.md)): 22 districts, Natural Earth (public domain; five renamed from their 2001
  codes); the Bureau of Statistics' 2020 figures (6,931,061; the last census is 2006); no flag games. Tripolitania,
  Cyrenaica and Fezzan as a region filter. `--maps ly`: 22 parts, all open their card, no names cross-accepted, every
  capital has a dot, tap accuracy 100% / 100% / 100%; Tripoli, Jafara and Zawiya tap right; the filters show 9, 7 and 6.
  - Decisions to check: Natural Earth's shapes, though the 2007 boundaries are poorly documented (no source agrees with
    the official areas; OpenStreetMap's 23 are a muddle); Tifinagh names on three western districts' cards.
- **Chad** ([Chad_plan.md](../Chad_plan.md)): **23 provinces built** (N'Djamena among them; the old single Ennedi was split in
  2012), geoBoundaries (UNHCR, credited); INSEED's projections for 1 July 2023 (16,822,485); no flag games. The Aouzou Strip
  on Tibesti's card. `--maps td`: 23 parts, all open their card, no names cross-accepted, every capital has a dot, tap
  accuracy 100% / 100% / 100%; N'Djamena taps right with no circle needed.
  - Decisions to check: the 2023 projections come from a Wikipedia table that cites no source for the column (the latest
    set for all 23; Wikidata's 2019 ones lack three provinces).
- **Burkina Faso** ([Burkina_Faso_plan.md](../Burkina_Faso_plan.md)): **the 17 regions of the July 2025 decree built** (not the
  13: the decree made the regions of whole provinces, so geoBoundaries' 45 provinces (credited) are dissolved into them), under
  their new names with the old ones accepted; the 2019 census by province, added up (20,487,979); no flag games. `--maps
  bf`: 17 parts, all open their card, no names cross-accepted, every capital has a dot, tap accuracy 100% / 100% / 100%;
  Kadiogo taps right.
  - Decisions to check: the 17 rather than the plan's fallback of 13 (no source draws them, but they're exact from the
    provinces); the old names Boucle du Mouhoun, Est and Sahel accepted for Bankui, Goulmou and Liptako, the regions that
    kept their seats.

**All five built** (2026-12-06), one commit each on `overnight4`, not pushed.
