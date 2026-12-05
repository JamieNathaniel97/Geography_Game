# Job: overnight v33, six Pacific small-state maps

Kiribati, Marshall Islands, Micronesia, Nauru, Palau and Tuvalu. Chosen by the user on 2026-12-04 (the user: "the rest, in sensible groups, not necessarily 5 per group if the
countries are tiny"). **Proposed 2026-12-04: the levels and card facts below wait for the user's approval; the downloads
aren't done; the builds aren't started.**

**Don't start this job until the user says so**, and don't change the other job files to make room for it. Don't commit
or push until the user says so.

It works like [overnight_v17.md](overnight_v17.md): the shared builder (`tools/build_country.py`, `tools/<code>_facts.py`),
one `NEW_MAPS` row and a projection style each (add the style first), the same tests. Where this file and the earlier
ones differ, this file wins.

Six very small or very spread-out nations. Most parts are atolls: ovals, as on the world map.

## The countries (proposed 2026-12-04)

| Country | Code | Parts (proposed) | Games 5 and 6 | Small parts |
| --- | --- | --- | --- | --- |
| Kiribati | `ki` | 3 island groups (Gilbert, Phoenix, Line) | none | island ovals; one map across 4,000 km |
| Marshall Islands | `mh` | the 24 atolls (decided 2026-12-04), with the 2 chains (Ratak, Ralik) as a region filter | none | atoll ovals |
| Micronesia | `fm` | 4 states (Yap, Chuuk, Pohnpei, Kosrae) | flags (all 4) | island ovals |
| Nauru | `nr` | 14 districts | none | – |
| Palau | `pw` | 16 states | flags if all 16 are on Commons | ovals for the southwest islands |
| Tuvalu | `tv` | 9 islands | none | island ovals |

- **Kiribati:** the 3 island groups (the world map already draws Kiribati as a figure 8 of the Gilberts and the
  Phoenix and Line Islands). The 180th meridian runs through it: the projection centres on about 180°.
- **Marshall Islands (decided by the user 2026-12-04: the 24 atolls):** the 24 municipalities are atolls and islands
  (Majuro, Kwajalein, Bikini...), each an oval, with the Ratak and Ralik chains as a region filter. Bikini's nuclear
  tests: a line on its card.
- **Micronesia:** 4 states, spread over 2,700 km; full flag set.
- **Nauru:** 14 districts on one 21 km² island: a close-up map.
- **Palau:** 16 states; the southwest islands (Sonsorol, Hatohobei) far off: ovals or an inset.
- **Tuvalu:** 9 islands (atolls and reef islands), each an oval; sea-level rise: a line on the country card.

Every country: Find and Name for the parts and capitals (games 5 and 6 where the table says), the Learning card, Focus
on, a stats tab, the high-resolution coast. No timelines or layers.

## Part 1: downloads

1. Add the six to `tools/fetch_country_data.py` (local Wikipedia languages: en (and gil), en (and mh), en, en (and na), en, en) and `COUNTRY_QID`.
2. `--extras` and `--census`, with searches for the facts below (for example "Christmas Island (Kiribati)", "Phoenix Islands Protected Area", "Tarawa", "Bikini Atoll", "Kwajalein Atoll", "Majuro", "Nan Madol", "Chuuk Lagoon", "Rai stones", "Lelu Island", "Phosphate mining in Nauru", "Rock Islands", "Jellyfish Lake", "Funafuti", "Tuvalu and climate change").
3. **Fonts:** Latin covers everything.
4. **Shapes:** Natural Earth admin-1 where current; geoBoundaries ADM1 (or ADM2 dissolved) or OSM where not. Check every
   count (3, 24, 4, 14, 16, 9). Licences: public domain, CC0 or CC BY; ODbL (OSM) with its credit; anything share-alike needs the
   user's approval.
5. **Populations: the latest official figure by default:** each country's statistics office (the 2020 or 2021 round of censuses); each checked against the national total.
6. The second levels for later: none.
7. Download log at the end of this file.

## Part 2: builds

Order: **Nauru, Tuvalu, Palau, Micronesia, Marshall Islands, Kiribati (Kiribati last: the antimeridian)**.

1. Plans first: `<Country>_plan.md` for each, with no open questions.
2. Build, wire, test (all must pass), preview, PLAN.md, results and decisions to check at the end of this file.
3. **Tests also check:** Kiribati's map draws right across the 180th meridian; every atoll oval taps at the start zoom.

## Learning card facts (proposed 2026-12-04)

Every card also has the name, kind, capital, population (latest figure), area and rank, and the flag or coat of arms
where there is one. Leave out any fact that isn't found rather than guess, and never repeat a fact under two headings
on one card (the user, 2026-12-04: Rwanda's memorials).

**All of them: the same 17 as every batch since v5** (see [overnight_v13.md](overnight_v13.md)) (the country-wide facts go on the country card, not on every part).

**Plus three for each country (proposed):**

**The same three for all six:**

- atoll, lagoon or reef;
- World War II or nuclear history, or an ancient site (Tarawa, Bikini, Nan Madol...) where there is one;
- island life (fishing, canoes, the rai stones...) or the threat from the sea.

## Download log

Not started.
