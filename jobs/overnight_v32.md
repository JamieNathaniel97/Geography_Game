# Job: overnight v32, five Pacific country maps

Fiji, Solomon Islands, Vanuatu, Samoa and Tonga. Chosen by the user on 2026-12-04 (the user: "the rest, in sensible groups, not necessarily 5 per group if the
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

## Learning card facts (proposed 2026-12-04)

Every card also has the name, kind, capital, population (latest figure), area and rank, and the flag or coat of arms
where there is one. Leave out any fact that isn't found rather than guess, and never repeat a fact under two headings
on one card (the user, 2026-12-04: Rwanda's memorials).

**All of them: the same 17 as every batch since v5** (see [overnight_v13.md](overnight_v13.md)).

**Plus three for each country (proposed):**

- **Fiji:** island, beach or reef; Fijian or Indo-Fijian heritage (villages, temples, the girmit history); sugar,
  tourism or rugby.
- **Solomon Islands:** World War II site (Guadalcanal, Iron Bottom Sound...); lagoon, reef or island (Marovo, Rennell);
  custom or craft (shell money, canoes).
- **Vanuatu:** volcano (Yasur, Ambrym...); custom or ceremony (land diving on Pentecost, kastom villages); beach, reef or
  dive site.
- **Samoa:** beach, trench or waterfall (To Sua...); fa'a Samoa (the matai, the fale, tattoo); historic house or village.
- **Tonga:** ancient site or royal tombs (the Ha'amonga, the langi); whales, reef or island; volcano (Hunga Tonga–Hunga
  Ha'apai, 2022).

## Download log

Not started.
