# Job: overnight v33, six Pacific small-state maps

Kiribati, Marshall Islands, Micronesia, Nauru, Palau and Tuvalu. Chosen by the user on 2026-12-04 (the user: "the rest, in sensible groups, not necessarily 5 per group if the
countries are tiny"). **Decided with the user (levels 2026-12-04, card facts approved 2026-12-05); the downloads
are done (2026-12-05, see the log at the end); the builds aren't started.**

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

## Learning card facts (approved by the user 2026-12-05)

Every card also has the name, kind, capital, population (latest figure), area and rank, and the flag or coat of arms
where there is one. Leave out any fact that isn't found rather than guess, and never repeat a fact under two headings
on one card (the user, 2026-12-04: Rwanda's memorials).

**All of them: the same 17 as every batch since v5** (see [overnight_v13.md](overnight_v13.md)) (the country-wide facts go on the country card, not on every part).

**Plus three for each country (approved 2026-12-05):**

**The same three for all six:**

- atoll, lagoon or reef;
- World War II or nuclear history, or an ancient site (Tarawa, Bikini, Nan Madol...) where there is one;
- island life (fishing, canoes, the rai stones...) or the threat from the sea.

## Download log (2026-12-05)

Downloaded overnight on 2026-12-05 (jobs/OVERNIGHT_DOWNLOADS.md). `python tools/fetch_country_data.py --extras --no-images <codes>`,
then `--census`, `python tools/fetch_boundaries.py` (ADM1 and ADM2 for every country, with each file's licence in its .json),
`python tools/fetch_osm_admin.py` where named (and tools/fetch_osm_landmarks.py for the Vatican), then the flags and coats of
arms. Licences in the table: PD public domain, CC0, CC BY, ODbL (credit OpenStreetMap), CC BY-SA (not to be used without the
user's approval).

| Country | Wikidata divisions (current of all) | Natural Earth admin-1 | English articles | Local articles | List articles | Flags | Coats of arms | Coast | Census items | geoBoundaries and OSM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Kiribati | 3 of 3 | 2 | 2 | 2 (en), 0 (gil) | 4 | 0 | 0 | 0.4 MB | 4 | ADM1 3 (ODbL); ADM2 24 (ODbL) |
| Marshall Islands | 26 of 26 | 2 | 26 | 26 (en), 0 (mh) | 4 | 2 | 0 | 0.5 MB | 16 | ADM1 24 (ODbL) |
| Micronesia | 4 of 4 | 4 | 3 | 3 (en) | 5 | 4 | 0 | 0.3 MB | 5 | ADM1 4 (CC BY); ADM2 75 (CC BY) |
| Nauru | 14 of 14 | 14 | 14 | 14 (en), 0 (na) | 2 | 0 | 0 | 0.0 MB | 10 | ADM1 14 (PD) |
| Palau | 16 of 16 | 16 | 16 | 16 (en) | 3 | 15 | 0 | 0.1 MB | 7 | ADM1 16 (ODbL); ADM2 77 (CC BY) |
| Tuvalu | 8 of 8 | 1 | 8 | 8 (en) | 3 | 0 | 0 | 0.0 MB | 3 | ADM1 8 (ODbL); ADM2 34 (CC BY) |

**Shapes to use** (checked 2026-12-05):

- **Kiribati:** geoBoundaries **KIR ADM1** (ODbL): the 3 island groups; Natural Earth 2.
- **Marshall Islands:** geoBoundaries **MHL ADM1** (ODbL): the 24 atolls and islands (Natural Earth 2, the chains).
- **Micronesia:** Natural Earth's 4 and geoBoundaries FSM ADM1 (CC BY) agree. **All 4 state flags.**
- **Nauru:** Natural Earth's 14 and geoBoundaries NRU ADM1 (public domain) agree.
- **Palau:** Natural Earth's 16 and geoBoundaries PLW ADM1 (ODbL) agree. 15 of 16 state flags.
- **Tuvalu:** geoBoundaries **TUV ADM1** (ODbL): 8 units (**check**: the plan's 9 islands; Niulakita may be inside Niutao's); Natural Earth 1.

## Results (builds, 2026-12-06)

Built on the `overnight5` branch (the user: "go then do the overnight runs"), one commit per country, not pushed.

- **Nauru** ([Nauru_plan.md](../Nauru_plan.md)): 14 districts, geoBoundaries (public domain); the 2021 census (11,680); a close-up
  map; no capital or flag games. `--maps nr`: all pass, tap accuracy 100% / 100% / 100%.
- **Tuvalu** ([Tuvalu_plan.md](../Tuvalu_plan.md)): 9 islands (Niulakita added from the shoreline), geoBoundaries (ODbL); the 2022
  census (10,632); ovals; no capital or flag games. `--maps tv`: all pass, tap accuracy 100% / 100% / 100%.
- **Palau** ([Palau_plan.md](../Palau_plan.md)): 16 states, Natural Earth (public domain); the 2020 census (17,413); the southwest
  islands in an inset; no capital or flag games (15 of 16 flags). `--maps pw`: all pass, tap accuracy 100% / 95.3% / 100%.
  - Decisions to check: no capital games; Ngiwal's missing flag keeps games 5 and 6 off.
- **Micronesia** ([Micronesia_plan.md](../Micronesia_plan.md)): 4 states, Natural Earth (public domain); the 2023 census (75,818);
  island ovals; flag games. `--maps fm`: all pass, tap accuracy 100% / 100% / 100%.
- **Marshall Islands** ([Marshall_Islands_plan.md](../Marshall_Islands_plan.md)): 24 atolls and islands, geoBoundaries (ODbL); the
  2021 census (42,478); ovals; Ratak and Ralik filters; no capital or flag games. `--maps mh`: all pass, tap accuracy 100% /
  100% / 100%.
- **Kiribati** ([Kiribati_plan.md](../Kiribati_plan.md)): 3 island groups, geoBoundaries (ODbL) joined across 180°; the 2020
  census (119,438); group ovals; no flag games. `--maps ki`: all pass (taps both sides of 180°), tap accuracy 100% / 100% / 100%.
  - Decisions to check: only Kanton and the northern Line Islands are drawn (geoBoundaries lacks the uninhabited others).

**All six built** (2026-12-07), one commit each on `overnight5`, not pushed.
