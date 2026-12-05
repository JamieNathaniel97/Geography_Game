# Job: overnight v21, five Saharan and Sahel country maps

Libya, Chad, Niger, Burkina Faso and Mauritania. Chosen by the user on 2026-12-04 (the user: "the rest, in sensible groups, not necessarily 5 per group if the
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

## Learning card facts (proposed 2026-12-04)

Every card also has the name, kind, capital, population (latest figure), area and rank, and the flag or coat of arms
where there is one. Leave out any fact that isn't found rather than guess, and never repeat a fact under two headings
on one card (the user, 2026-12-04: Rwanda's memorials).

**All of them: the same 17 as every batch since v5** (see [overnight_v13.md](overnight_v13.md)).

**Plus three for each country (proposed):**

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

## Download log

Not started.
