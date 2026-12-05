# Job: overnight v29, ten small-state maps (the European microstates and five small Asian states)

Andorra, Liechtenstein, San Marino, Monaco, Vatican City, Qatar, Bahrain, Singapore, Brunei and Maldives. Chosen by the user on 2026-12-04 (the user: "the rest, in sensible groups, not necessarily 5 per group if the
countries are tiny"). **Proposed 2026-12-04: the levels and card facts below wait for the user's approval; the downloads
aren't done; the builds aren't started.**

**Don't start this job until the user says so**, and don't change the other job files to make room for it. Don't commit
or push until the user says so.

It works like [overnight_v17.md](overnight_v17.md): the shared builder (`tools/build_country.py`, `tools/<code>_facts.py`),
one `NEW_MAPS` row and a projection style each (add the style first), the same tests. Where this file and the earlier
ones differ, this file wins.

Ten countries in one batch: all are small, and most have few parts. Each map is close-up (no detail
level needed for the microstates: the high-resolution coast and borders are already the whole map).

## The countries (proposed 2026-12-04)

| Country | Code | Parts (proposed) | Games 5 and 6 | Small parts |
| --- | --- | --- | --- | --- |
| Andorra | `ad` | 7 parishes | coats of arms (all 7) | – |
| Liechtenstein | `li` | 11 municipalities, with Oberland and Unterland as a region filter | coats of arms (all 11) | – |
| San Marino | `sm` | 9 castelli | coats of arms if all 9 are on Commons | – |
| Monaco | `mc` | the 9 wards (decided 2026-12-04) | none | – |
| Vatican City | `va` | **a landmark map** (decided 2026-12-04): see below | none | – |
| Qatar | `qa` | 8 municipalities | none expected | – |
| Bahrain | `bh` | 4 governorates | none expected | Hawar islands as an oval |
| Singapore | `sg` | **default:** the 5 regions (the planning regions), with the 55 planning areas for later | none expected | – |
| Brunei | `bn` | 4 districts | none expected | – |
| Maldives | `mv` | **check the count:** the 20 administrative atolls + Malé city (and the other cities) | none expected | atoll ovals |

- **Andorra, Liechtenstein, San Marino:** the parishes, municipalities and castelli; full coat-of-arms sets
  expected (check). Catalan, German and Italian names.
- **Monaco (decided by the user 2026-12-04: the 9 wards):** the 2 km² city-state has no real level of government below the commune; the official map
  has 9 wards (Monaco-Ville, Monte Carlo, La Condamine, Fontvieille...). **The 9 wards** as a tiny close-up map, with
  Monte Carlo and the Grand Prix circuit on the cards.
- **Vatican City (decided by the user 2026-12-04: a landmark map):** no divisions at all, so the parts are its main
  places, drawn from OpenStreetMap's outlines (ODbL: credit it): **proposed about 10:** St Peter's Basilica, St Peter's
  Square, the Apostolic Palace, the Sistine Chapel, the Vatican Museums, the Vatican Gardens, the Governorate Palace,
  Casina Pio IV, the railway station and the Ethiopian College (check what OSM outlines; the extraterritorial
  properties in Rome, Castel Gandolfo among them, as a line on the country card). **New in the builder:** parts that
  are buildings and spaces, not divisions: the parts file from OSM polygons, no capitals (games 3 and 4 off), no
  population or area on the cards (a "what it is" line, built, architect instead). Build it **last** in the batch, and
  stash it rather than block the night if the new code path needs more than reasonable effort.
- **Qatar:** 8 municipalities (Al Shamal, Al Khor, Al-Shahaniya...). Arabic names.
- **Bahrain:** 4 governorates since 2014. The Hawar islands (the ICJ ruled for Bahrain, 2001): an oval in Southern.
- **Singapore (default: the proposal stands unless the user says otherwise):** no states or provinces; the 5 planning
  regions (Central, East, North, North-East, West) are the official top level of the land-use plan. **Proposed: the 5
  regions**, with the 55 planning areas downloaded for a second set later (that set would be the more interesting one
  to learn). English, Chinese, Malay and Tamil names (all four scripts are in the subsets).
- **Brunei:** 4 districts; Temburong is an exclave (drawn). Malay names, Jawi (Arabic script) too.
- **Maldives (check the count):** 20 administrative atolls and the cities (Malé, Addu, Fuvahmulah, Kulhudhuffushi...):
  build what's drawn, each atoll an oval. Dhivehi names (Thaana script: download **Noto Sans Thaana** and subset it).

Every country: Find and Name for the parts and capitals (games 5 and 6 where the table says), the Learning card, Focus
on, a stats tab, the high-resolution coast (Andorra, Liechtenstein, San Marino and the Vatican are landlocked). No timelines or layers.

## Part 1: downloads

1. Add the ten to `tools/fetch_country_data.py` (local Wikipedia languages: ca, de, it, fr, it, ar, ar, en (and zh, ms, ta), ms, dv) and `COUNTRY_QID`.
2. `--extras` and `--census`, with searches for the facts below (for example "Casa de la Vall", "Grandvalira", "Vaduz Castle", "Gutenberg Castle", "Three Towers of San Marino", "Monte Titano", "Monte Carlo Casino", "Prince's Palace of Monaco", "Circuit de Monaco", "Museum of Islamic Art, Doha", "Khor Al Adaid", "Qal'at al-Bahrain", "Tree of Life (Bahrain)", "Gardens by the Bay", "Marina Bay Sands", "Sultan Omar Ali Saifuddien Mosque", "Kampong Ayer", "Ulu Temburong National Park", "Malé", "Coral reefs of the Maldives").
3. **Fonts:** Latin, Arabic, Chinese and Tamil (in the subsets); **Noto Sans Thaana** (new, for Dhivehi).
4. **Shapes:** Natural Earth admin-1 where current; geoBoundaries ADM1 (or ADM2 dissolved) or OSM where not. Check every
   count (7, 11, 9, 9, 8, 4, 5, 4, 21 or more). Licences: public domain, CC0 or CC BY; ODbL (OSM) with its credit; anything share-alike needs the
   user's approval.
5. **Populations: the latest official figure by default:** Andorra's statistics department, the Amt für Statistik Liechtenstein, the UPECEDS San Marino, IMSEE Monaco, the PSA Qatar (the 2020 census or later), the IGA Bahrain, SingStat (the latest year), DEPS Brunei (the 2021 census), the NBS Maldives (the 2022 census); each checked against the national total.
6. The second levels for later: Singapore's 55 planning areas, Malta-style close-ups for none of these.
7. Download log at the end of this file.

## Part 2: builds

Order: **Liechtenstein, Andorra, San Marino, Bahrain, Qatar, Brunei, Singapore, Maldives, Monaco, Vatican City (the new landmark map last)**.

1. Plans first: `<Country>_plan.md` for each, with no open questions.
2. Build, wire, test (all must pass), preview, PLAN.md, results and decisions to check at the end of this file.
3. **Tests also check:** every part of the microstates taps at their start zoom; the Maldives' atoll ovals and Bahrain's Hawar oval tap right; Thaana names show in light and dark themes.

## Learning card facts (proposed 2026-12-04)

Every card also has the name, kind, capital, population (latest figure), area and rank, and the flag or coat of arms
where there is one. Leave out any fact that isn't found rather than guess, and never repeat a fact under two headings
on one card (the user, 2026-12-04: Rwanda's memorials).

**All of them: the same 17 as every batch since v5** (see [overnight_v13.md](overnight_v13.md)) (on these tiny maps many will be the same for every part: put the country-wide ones on the country card, not on every part, so the cards don't repeat).

**Plus three for each country (proposed):**

- **Andorra:** ski area or mountain; church or historic house (the Romanesque churches, Casa de la Vall); shopping or
  tourism.
- **Liechtenstein:** castle (Vaduz, Gutenberg); Oberland or Unterland; industry or finance.
- **San Marino:** tower or fortress (the Three Towers); Monte Titano or a view; old town or tradition.
- **Monaco:** landmark (the casino, the palace, the oceanographic museum); the Grand Prix (which part of the
  circuit); port or beach.
- **Qatar:** landmark or museum; desert, inland sea or coast (Khor Al Adaid...); gas, pearling or the 2022 World Cup's
  stadiums.
- **Bahrain:** fort or ancient site (Qal'at al-Bahrain, the Dilmun burial mounds); pearling or oil; landmark (the Tree of
  Life, the Grand Prix circuit, the World Trade Center).
- **Singapore:** landmark (Marina Bay Sands, Gardens by the Bay...); hawker centre or food; neighbourhood or heritage area
  (Chinatown, Little India, Kampong Glam...).
- **Brunei:** mosque or palace; rainforest (Ulu Temburong...); oil or water village (Kampong Ayer).
- **Vatican City (for its landmarks):** what it is and what's inside (the Pietà, Michelangelo's ceiling...); who
  built or designed it, and when; what happens there (papal audiences, the conclave, Masses...).
- **Maldives:** reef, dive site or resort; island life (fishing, the boduberu drum); what's built there (the airport, the
  capital, Hulhumalé...).

## Download log

Not started.
