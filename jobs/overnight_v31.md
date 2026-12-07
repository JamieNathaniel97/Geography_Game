# Job: overnight v31, seven Eastern Caribbean country maps

Antigua and Barbuda, Barbados, Dominica, Grenada, Saint Kitts and Nevis, Saint Lucia and Saint Vincent and the Grenadines. Chosen by the user on 2026-12-04 (the user: "the rest, in sensible groups, not necessarily 5 per group if the
countries are tiny"). **Decided with the user (levels 2026-12-04, card facts approved 2026-12-05); the downloads
are done (2026-12-05, see the log at the end); the builds aren't started.**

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

## Learning card facts (approved by the user 2026-12-05)

Every card also has the name, kind, capital, population (latest figure), area and rank, and the flag or coat of arms
where there is one. Leave out any fact that isn't found rather than guess, and never repeat a fact under two headings
on one card (the user, 2026-12-04: Rwanda's memorials).

**All of them: the same 17 as every batch since v5** (see [overnight_v13.md](overnight_v13.md)) (as with the small states, the country-wide facts go on the country card, not on every parish).

**Plus three for each country (approved 2026-12-05):**

**The same three for all seven** (small island parishes have little to tell apart):

- beach, bay or reef;
- historic site or town (fort, plantation, church...);
- volcano, rainforest or nature reserve (where there is one).

## Download log (2026-12-05)

Downloaded overnight on 2026-12-05 (jobs/OVERNIGHT_DOWNLOADS.md). `python tools/fetch_country_data.py --extras --no-images <codes>`,
then `--census`, `python tools/fetch_boundaries.py` (ADM1 and ADM2 for every country, with each file's licence in its .json),
`python tools/fetch_osm_admin.py` where named (and tools/fetch_osm_landmarks.py for the Vatican), then the flags and coats of
arms. Licences in the table: PD public domain, CC0, CC BY, ODbL (credit OpenStreetMap), CC BY-SA (not to be used without the
user's approval).

| Country | Wikidata divisions (current of all) | Natural Earth admin-1 | English articles | Local articles | List articles | Flags | Coats of arms | Coast | Census items | geoBoundaries and OSM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Antigua and Barbuda | 8 of 8 | 8 | 8 | 8 (en) | 3 | 0 | 0 | 0.0 MB | 9 | ADM1 8 (PD) |
| Barbados | 11 of 11 | 11 | 11 | 11 (en) | 4 | 0 | 0 | 0.0 MB | 12 | ADM1 11 (CC BY) |
| Dominica | 10 of 10 | 10 | 10 | 10 (en), 10 (fr) | 4 | 0 | 0 | 0.0 MB | 11 | ADM1 10 (CC BY) |
| Grenada | 7 of 7 | 7 | 7 | 7 (en) | 3 | 0 | 0 | 0.0 MB | 8 | ADM1 7 (CC BY-SA) |
| Saint Kitts and Nevis | 16 of 16 | 14 | 16 | 16 (en) | 2 | 1 | 0 | 0.0 MB | 17 | ADM1 14 (CC BY-SA) |
| Saint Lucia | 10 of 12 | 11 | 10 | 10 (en), 9 (fr) | 3 | 1 | 0 | 0.0 MB | 10 | ADM1 10 (PD); ADM2 547 (CC BY) |
| Saint Vincent and the Grenadines | 6 of 6 | 6 | 6 | 6 (en) | 4 | 0 | 0 | 0.1 MB | 2 | ADM1 6 (ODbL) |

**Shapes to use** (checked 2026-12-05):

- **Antigua and Barbuda:** Natural Earth's 8 and geoBoundaries ATG ADM1 (public domain) agree.
- **Barbados:** Natural Earth's 11 and geoBoundaries BRB ADM1 (CC BY) agree.
- **Dominica:** Natural Earth's 10 and geoBoundaries DMA ADM1 (CC BY) agree.
- **Grenada:** Natural Earth's 7 (geoBoundaries' are CC BY-SA: not used).
- **Saint Kitts and Nevis:** Natural Earth's 14 (geoBoundaries' are CC BY-SA: not used).
- **Saint Lucia:** geoBoundaries **LCA ADM1** (CC0): the 10 quarters (Natural Earth 11 with Dennery North? **check**).
- **Saint Vincent and the Grenadines:** Natural Earth's 6 and geoBoundaries VCT ADM1 (ODbL) agree.

## Results (builds, 2026-12-06)

Built on the `overnight5` branch (the user: "go then do the overnight runs"), one commit per country, not pushed.

- **Barbados** ([Barbados_plan.md](../Barbados_plan.md)): 11 parishes, Natural Earth (public domain); the 2021 estimates (269,090;
  the 2021 count was incomplete); no flag games. `--maps bb`: all pass, tap accuracy 100% / 98.3% / 100%.
  - Decisions to check: five parishes without a clear main town sit out the capitals games.
- **Grenada** ([Grenada_plan.md](../Grenada_plan.md)): 6 parishes and Carriacou and Petite Martinique (an oval), Natural Earth;
  the 2022 census (108,279); no flag games. `--maps gd`: all pass, tap accuracy 100% / 100% / 100%.
- **Dominica** ([Dominica_plan.md](../Dominica_plan.md)): 10 parishes, Natural Earth (public domain); the 2011 census (71,293);
  no flag games. `--maps dm`: all pass, tap accuracy 100% / 100% / 100%.
  - Decisions to check: the 2011 census is the latest by parish found.
- **Saint Lucia** ([Saint_Lucia_plan.md](../Saint_Lucia_plan.md)): 10 districts, geoBoundaries (CC0); the 2010 census (159,585);
  no flag games. `--maps lc`: all pass, tap accuracy 100% / 100% / 100%.
  - Decisions to check: 2010 census figures (the latest by district found); their sum is below the table's total.
- **Saint Vincent and the Grenadines** ([Saint_Vincent_and_the_Grenadines_plan.md](../Saint_Vincent_and_the_Grenadines_plan.md)): 6
  parishes, Natural Earth; the 2023 census by division, summed into parishes (108,764); the Grenadines an oval; no flag games.
  `--maps vc`: all pass, tap accuracy 100% / 100% / 100%.
  - Decisions to check: which census divisions make up St George and Charlotte (Marriaqua put in Charlotte).
- **Saint Kitts and Nevis** ([Saint_Kitts_and_Nevis_plan.md](../Saint_Kitts_and_Nevis_plan.md)): 14 parishes, Natural Earth; the 2011
  census (47,195); island filters; no capital or flag games. `--maps kn`: all pass, tap accuracy 100% / 95% / 100%.
  - Decisions to check: no capital games (the names already hold the towns); 2011 figures (the 2022 parish figures weren't
    found from an official source).
- **Antigua and Barbuda** ([Antigua_and_Barbuda_plan.md](../Antigua_and_Barbuda_plan.md)): 6 parishes, Barbuda and Redonda (ovals),
  Natural Earth; the 2011 census (85,567); no flag games. `--maps ag`: all pass, tap accuracy 100% / 96.7% / 100%.
  - Decisions to check: 2011 figures (no 2021 parish figures found); four parishes without a clear seat.

**All seven built** (2026-12-07), one commit each on `overnight5`, not pushed (Barbados' and Grenada's app wiring went in with the Bahamas' commit).
