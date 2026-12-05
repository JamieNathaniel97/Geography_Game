# Job: overnight v31, seven Eastern Caribbean country maps

Antigua and Barbuda, Barbados, Dominica, Grenada, Saint Kitts and Nevis, Saint Lucia and Saint Vincent and the Grenadines. Chosen by the user on 2026-12-04 (the user: "the rest, in sensible groups, not necessarily 5 per group if the
countries are tiny"). **Proposed 2026-12-04: the levels and card facts below wait for the user's approval; the downloads
aren't done; the builds aren't started.**

**Don't start this job until the user says so**, and don't change the other job files to make room for it. Don't commit
or push until the user says so.

It works like [overnight_v17.md](overnight_v17.md): the shared builder (`tools/build_country.py`, `tools/<code>_facts.py`),
one `NEW_MAPS` row and a projection style each (add the style first), the same tests. Where this file and the earlier
ones differ, this file wins.

Seven small island nations, each its own small map (one close-up each). **Decided by the user 2026-12-04:
seven maps** (not one shared Lesser Antilles map).

## The countries (proposed 2026-12-04)

| Country | Code | Parts (proposed) | Games 5 and 6 | Small parts |
| --- | --- | --- | --- | --- |
| Antigua and Barbuda | `ag` | 6 parishes + Barbuda and Redonda: 8 | none expected | ovals for Barbuda and Redonda |
| Barbados | `bb` | 11 parishes | none expected | – |
| Dominica | `dm` | 10 parishes | none expected | – |
| Grenada | `gd` | 6 parishes + Carriacou and Petite Martinique: 7 | none expected | an oval for Carriacou and Petite Martinique |
| Saint Kitts and Nevis | `kn` | 14 parishes, with St Kitts and Nevis as a region filter | none expected | – |
| Saint Lucia | `lc` | 10 quarters (11 since Dennery North, check) | none expected | – |
| Saint Vincent and the Grenadines | `vc` | 6 parishes (the Grenadines one of them) | none expected | an oval for the Grenadines |

- **One map each (decided 2026-12-04):** each country's map has a context window with its neighbours greyed.
- **Antigua and Barbuda:** 6 parishes on Antigua, and Barbuda and Redonda as dependencies (Redonda is uninhabited).
- **Barbados:** 11 parishes. A republic since 2021: a line on the country card.
- **Dominica:** 10 parishes; the Boiling Lake and the Kalinago Territory are facts.
- **Grenada:** 6 parishes and the dependency of Carriacou and Petite Martinique.
- **Saint Kitts and Nevis:** 14 parishes (9 on St Kitts, 5 on Nevis) with the two islands as a region filter.
- **Saint Lucia:** 10 quarters, or 11 if Dennery North counts (check what's drawn).
- **Saint Vincent and the Grenadines:** 6 parishes; the Grenadines parish (Bequia, Mustique...) as an oval, Union Island
  and the southern Grenadines in it too.

Every country: Find and Name for the parts and capitals (games 5 and 6 where the table says), the Learning card, Focus
on, a stats tab, the high-resolution coast. No timelines or layers.

## Part 1: downloads

1. Add the seven to `tools/fetch_country_data.py` (local Wikipedia languages: en for all seven (and fr for Dominica and Saint Lucia)) and `COUNTRY_QID`.
2. `--extras` and `--census`, with searches for the facts below (for example "Nelson's Dockyard", "Shirley Heights", "Frigate Bird Sanctuary", "Harrison's Cave", "Historic Bridgetown and its Garrison", "Crop Over", "Boiling Lake", "Morne Trois Pitons National Park", "Kalinago", "Grand Anse Beach", "Underwater Sculpture Park", "Brimstone Hill Fortress National Park", "Pitons (Saint Lucia)", "Sulphur Springs (Saint Lucia)", "La Soufrière (volcano)", "Tobago Cays", "Mustique").
3. **Fonts:** Latin covers everything.
4. **Shapes:** Natural Earth admin-1 where current; geoBoundaries ADM1 (or ADM2 dissolved) or OSM where not. Check every
   count (8, 11, 10, 7, 14, 10 or 11, 6). Licences: public domain, CC0 or CC BY; ODbL (OSM) with its credit; anything share-alike needs the
   user's approval.
5. **Populations: the latest official figure by default:** each country's statistics office (the 2021 or 2022 round of censuses where out, otherwise 2011: say so); each checked against the national total.
6. The second levels for later: none.
7. Download log at the end of this file.

## Part 2: builds

Order: **Barbados, Grenada, Dominica, Saint Lucia, Saint Vincent and the Grenadines, Saint Kitts and Nevis, Antigua and Barbuda**.

1. Plans first: `<Country>_plan.md` for each, with no open questions.
2. Build, wire, test (all must pass), preview, PLAN.md, results and decisions to check at the end of this file.
3. **Tests also check:** every parish taps at the start zoom; the dependencies' ovals tap right.

## Learning card facts (proposed 2026-12-04)

Every card also has the name, kind, capital, population (latest figure), area and rank, and the flag or coat of arms
where there is one. Leave out any fact that isn't found rather than guess, and never repeat a fact under two headings
on one card (the user, 2026-12-04: Rwanda's memorials).

**All of them: the same 17 as every batch since v5** (see [overnight_v13.md](overnight_v13.md)) (as with the small states, the country-wide facts go on the country card, not on every parish).

**Plus three for each country (proposed):**

**The same three for all seven** (small island parishes have little to tell apart):

- beach, bay or reef;
- historic site or town (fort, plantation, church...);
- volcano, rainforest or nature reserve (where there is one).

## Download log

Not started.
