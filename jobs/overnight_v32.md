# Job: overnight v32, five Pacific country maps

Fiji, Solomon Islands, Vanuatu, Samoa and Tonga. Chosen by the user on 2026-12-04 (the user: "the rest, in sensible groups, not necessarily 5 per group if the
countries are tiny"). **Decided with the user (levels 2026-12-04, card facts approved 2026-12-05); the downloads
are done (2026-12-05, see the log at the end); the builds aren't started.**

**Don't start this job until the user says so**, and don't change the other job files to make room for it. Don't commit
or push until the user says so.

It works like [overnight_v17.md](overnight_v17.md): the shared builder (`tools/build_country.py`, `tools/<code>_facts.py`),
one `NEW_MAPS` row and a projection style each (add the style first), the same tests. Where this file and the earlier
ones differ, this file wins.

## The countries (proposed 2026-12-04)

| Country | Code | Parts (proposed) | Games 5 and 6 | Small parts |
| --- | --- | --- | --- | --- |
| Fiji | `fj` | **default:** 14 provinces + Rotuma: 15, with the 4 divisions as a region filter | none expected | ovals for the Lau and Lomaiviti groups; an inset for Rotuma |
| Solomon Islands | `sb` | 9 provinces + Honiara: 10 | none expected | island ovals; an inset for Temotu if needed |
| Vanuatu | `vu` | 6 provinces | none expected | island ovals |
| Samoa | `ws` | 11 districts | none expected | – |
| Tonga | `to` | 5 island divisions | none expected | island ovals |

- **Fiji (default: the proposal stands unless the user says otherwise):** 14 provinces and Rotuma (a dependency) in
  4 divisions. **Proposed: the 15**, divisions as the filter; the 180th meridian runs through Fiji: the projection must
  centre on 178°E or so, and Rotuma is an inset. Fijian and Hindi names (Devanagari is in the subset).
- **Solomon Islands:** 9 provinces and Honiara. Bougainville is Papua New Guinea's (v19), just to the north-west.
- **Vanuatu:** 6 provinces (named from their islands' initials, e.g. Torba, Sanma, Penama, Malampa, Shefa, Tafea).
  Matthew and Hunter islands (claimed from New Caledonia; on the layer): grey with their card (an inset if the window doesn't reach them).
- **Samoa:** 11 districts on Upolu and Savai'i.
- **Tonga:** 5 island divisions (Tongatapu, Vava'u, Ha'apai, 'Eua, the Niuas). The Minerva Reefs (claimed by Fiji too):
  a line on the card.

Every country: Find and Name for the parts and capitals (games 5 and 6 where the table says), the Learning card, Focus
on, a stats tab, the high-resolution coast. No timelines or layers.

## Part 1: downloads

1. Add the five to `tools/fetch_country_data.py` (local Wikipedia languages: en (and fj, hif), en, en (and fr, bi), sm, to) and `COUNTRY_QID`.
2. `--extras` and `--census`, with searches for the facts below (for example "Mamanuca Islands", "Yasawa Islands", "Levuka", "Sigatoka Sand Dunes", "Fijian cuisine", "Guadalcanal campaign", "Marovo Lagoon", "East Rennell", "Mount Yasur", "Land diving", "Champagne Beach", "To Sua Ocean Trench", "Robert Louis Stevenson Museum", "Ha'amonga 'a Maui", "Humpback whales of Tonga", "Hunga Tonga–Hunga Ha'apai").
3. **Fonts:** Latin and Devanagari (in the subsets).
4. **Shapes:** Natural Earth admin-1 where current; geoBoundaries ADM1 (or ADM2 dissolved) or OSM where not. Check every
   count (15, 10, 6, 11, 5). Licences: public domain, CC0 or CC BY; ODbL (OSM) with its credit; anything share-alike needs the
   user's approval.
5. **Populations: the latest official figure by default:** the FBoS (the 2017 census or later), the SINSO (the 2019 census), the VNSO (the 2020 census), the SBS Samoa (the 2021 census), the TSD Tonga (the 2021 census); each checked against the national total.
6. The second levels for later: Fiji's tikina, Vanuatu's area councils.
7. Download log at the end of this file.

## Part 2: builds

Order: **Samoa, Tonga, Vanuatu, Solomon Islands, Fiji (Fiji last: the antimeridian)**.

1. Plans first: `<Country>_plan.md` for each, with no open questions.
2. Build, wire, test (all must pass), preview, PLAN.md, results and decisions to check at the end of this file.
3. **Tests also check:** Fiji's map draws right across the 180th meridian and its parts tap on both sides; every island oval and inset taps right.

## Learning card facts (approved by the user 2026-12-05)

Every card also has the name, kind, capital, population (latest figure), area and rank, and the flag or coat of arms
where there is one. Leave out any fact that isn't found rather than guess, and never repeat a fact under two headings
on one card (the user, 2026-12-04: Rwanda's memorials).

**All of them: the same 17 as every batch since v5** (see [overnight_v13.md](overnight_v13.md)).

**Plus three for each country (approved 2026-12-05):**

- **Fiji:** island, beach or reef; Fijian or Indo-Fijian heritage (villages, temples, the girmit history); sugar,
  tourism or rugby.
- **Solomon Islands:** World War II site (Guadalcanal, Iron Bottom Sound...); lagoon, reef or island (Marovo, Rennell);
  custom or craft (shell money, canoes).
- **Vanuatu:** volcano (Yasur, Ambrym...); custom or ceremony (land diving on Pentecost, kastom villages); beach, reef or
  dive site.
- **Samoa:** beach, trench or waterfall (To Sua...); fa'a Samoa (the matai, the fale, tattoo); historic house or village.
- **Tonga:** ancient site or royal tombs (the Ha'amonga, the langi); whales, reef or island; volcano (Hunga Tonga–Hunga
  Ha'apai, 2022).

## Download log (2026-12-05)

Downloaded overnight on 2026-12-05 (jobs/OVERNIGHT_DOWNLOADS.md). `python tools/fetch_country_data.py --extras --no-images <codes>`,
then `--census`, `python tools/fetch_boundaries.py` (ADM1 and ADM2 for every country, with each file's licence in its .json),
`python tools/fetch_osm_admin.py` where named (and tools/fetch_osm_landmarks.py for the Vatican), then the flags and coats of
arms. Licences in the table: PD public domain, CC0, CC BY, ODbL (credit OpenStreetMap), CC BY-SA (not to be used without the
user's approval).

| Country | Wikidata divisions (current of all) | Natural Earth admin-1 | English articles | Local articles | List articles | Flags | Coats of arms | Coast | Census items | geoBoundaries and OSM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Fiji | 19 of 19 | 5 | 19 | 19 (en), 3 (fj), 19 (hif) | 5 | 0 | 0 | 0.8 MB | 8 | ADM1 4 (CC BY); ADM2 15 (CC BY) |
| Solomon Islands | 10 of 10 | 10 | 10 | 10 (en) | 4 | 10 | 0 | 1.7 MB | 4 | ADM1 10 (PD); ADM2 50 (CC BY) |
| Vanuatu | 6 of 6 | 6 | 6 | 6 (en), 6 (fr), 6 (bi) | 4 | 6 | 0 | 0.5 MB | 3 | ADM1 6 (ODbL); ADM2 66 (CC BY) |
| Samoa | 11 of 11 | 11 | 11 | 11 (sm) | 3 | 0 | 0 | 0.1 MB | 3 | ADM1 11 (CC BY-SA); ADM2 43 (CC BY) |
| Tonga | 5 of 5 | 5 | 1 | 0 (to) | 3 | 0 | 0 | 0.2 MB | 2 | ADM1 5 (ODbL); ADM2 23 (CC BY) |

**Shapes to use** (checked 2026-12-05):

- **Fiji:** geoBoundaries **FJI ADM2** (CC BY): the 14 provinces and Rotuma (15); ADM1 the 4 divisions (the filter). Natural Earth 5.
- **Solomon Islands:** Natural Earth's 10 and geoBoundaries SLB ADM1 (public domain) agree. **All 10 province flags on Commons.**
- **Vanuatu:** Natural Earth's 6 and geoBoundaries VUT ADM1 (ODbL) agree. **All 6 province flags on Commons.**
- **Samoa:** Natural Earth's 11 (geoBoundaries' are CC BY-SA: not used).
- **Tonga:** Natural Earth's 5 and geoBoundaries TON ADM1 (ODbL) agree (few English articles: 1).

## Results (builds, 2026-12-06)

Built on the `overnight5` branch (the user: "go then do the overnight runs"), one commit per country, not pushed.

- **Samoa** ([Samoa_plan.md](../Samoa_plan.md)): 11 districts, Natural Earth (public domain); the 2016 census (195,979); no flag
  games. `--maps ws`: all pass, tap accuracy 100% / 100% / 100%.
  - Decisions to check: 2016 district figures (2021 is by constituency only).
- **Tonga** ([Tonga_plan.md](../Tonga_plan.md)): 5 divisions, Natural Earth (public domain); the 2021 census (100,179); island ovals;
  no flag games. `--maps to`: all pass, tap accuracy 100% / 100% / 100%.
- **Vanuatu** ([Vanuatu_plan.md](../Vanuatu_plan.md)): 6 provinces, Natural Earth (public domain); the 2020 census (300,021); flag
  games; Matthew and Hunter with their dispute card. `--maps vu`: all pass, tap accuracy 100% / 100% / 100%.
- **Solomon Islands** ([Solomon_Islands_plan.md](../Solomon_Islands_plan.md)): 9 provinces and Honiara, Natural Earth; the 2019
  census (720,956); Temotu in an inset; flag games. `--maps sb`: all pass, tap accuracy 100% / 100% / 100%.
- **Fiji** ([Fiji_plan.md](../Fiji_plan.md)): 14 provinces and Rotuma, geoBoundaries (CC BY) joined across 180°; the 2017 census
  (884,887); divisions as filters; Rotuma inset, Lau and Lomaiviti ovals; no flag games. `--maps fj`: all pass (taps both sides
  of 180°), tap accuracy 100% / 100% / 100%. **App fix:** taps east of 180° on parts stored past 180°.

**All five built** (2026-12-07), one commit each on `overnight5`, not pushed.
