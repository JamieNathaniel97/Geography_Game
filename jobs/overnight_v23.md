# Job: overnight v23, five Central African country maps

Central African Republic, Republic of the Congo, Gabon, Equatorial Guinea and Burundi. Chosen by the user on 2026-12-04 (the user: "the rest, in sensible groups, not necessarily 5 per group if the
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
| Central African Republic | `cf` | **check the count:** 20 prefectures (2020 reform) + Bangui | none expected | a circle for Bangui |
| Republic of the Congo | `cg` | **check the count:** 15 departments (2024), or the 12 before | none expected | circles for Brazzaville and Pointe-Noire |
| Gabon | `ga` | 9 provinces | none expected | – |
| Equatorial Guinea | `gq` | 8 provinces | none expected | Bioko, Annobón and Corisco as island ovals or an inset |
| Burundi | `bi` | **check the count:** 5 provinces (2025 reform), or the 18 before | none expected | – |

- **Central African Republic (check the count):** a 2020 law made 20 prefectures (from 16 and the economic
  prefectures) and Bangui: build what's drawn, recorded. The civil war since 2012: a plain line on the country card.
- **Republic of the Congo (check the count):** 12 departments until 2024, when three were added (Congo-Oubangui,
  Djoué-Léfini, Nkéni-Alima): build the 15 if drawn. Brazzaville and Pointe-Noire are departments of their own.
- **Gabon:** 9 provinces; the 2023 coup: a plain line on the country card. Mbanié (the ICJ ruled for Equatorial Guinea in
  2025; on the disputes layer: check its card says so): a line on Estuaire's card.
- **Equatorial Guinea:** 8 provinces (Djibloho since 2017). The capital is moving from Malabo (on Bioko) to Ciudad de la
  Paz (in Djibloho), as the world map already says. **Annobón** is 600 km south-west: **proposed: an inset**, like Costa
  Rica's Cocos Island. Spanish names.
- **Burundi (check the count):** a 2025 law cut the 18 provinces to 5 (Buhumuza, Bujumbura, Burunga, Butanyerera,
  Gitega): build the 5 if drawn (the 18 downloaded for a second set later), otherwise the 18, recorded. Gitega is the
  capital since 2019, Bujumbura the largest city.

Every country: Find and Name for the parts and capitals (games 5 and 6 where the table says), the Learning card, Focus
on, a stats tab, the high-resolution coast (the Central African Republic and Burundi are landlocked: lakes only). No timelines or layers.

## Part 1: downloads

1. Add the five to `tools/fetch_country_data.py` (local Wikipedia languages: fr (and sg), fr, fr, es (and fr), fr (and rn)) and `COUNTRY_QID`.
2. `--extras` and `--census`, with searches for the facts below (for example "Dzanga-Sangha", "Boali Falls", "Manovo-Gounda St. Floris National Park", "Odzala-Kokoua National Park", "Congo River", "Lopé National Park", "Loango National Park", "Albert Schweitzer Hospital", "Bioko", "Pico Basilé", "Annobón", "Lake Tanganyika", "Royal drummers of Burundi", "Gishora drum sanctuary").
3. **Fonts:** Latin covers everything (check Kirundi and Sango letters).
4. **Shapes:** Natural Earth admin-1 where current; geoBoundaries ADM1 (or ADM2 dissolved) or OSM where not. Check every
   count (21, 15 or 12, 9, 8, 5 or 18). Licences: public domain, CC0 or CC BY; ODbL (OSM) with its credit; anything share-alike needs the
   user's approval.
5. **Populations: the latest official figure by default:** ICASEES (the latest projection; the census is 2003), INS Congo (the 2023 census), the DGS Gabon (the 2013 census or a later projection), INEGE (the 2015 census or later), ISTEEBU (the latest projection; the census is 2008); each checked against the national total.
6. The second levels for later: Burundi's 18 old provinces (if the 5 are built), Gabon's departments.
7. Download log at the end of this file.

## Part 2: builds

Order: **Gabon, Equatorial Guinea, Republic of the Congo, Central African Republic, Burundi (the counts last)**.

1. Plans first: `<Country>_plan.md` for each, with no open questions.
2. Build, wire, test (all must pass), preview, PLAN.md, results and decisions to check at the end of this file.
3. **Tests also check:** Bangui, Brazzaville and Pointe-Noire tap right; Bioko, Corisco and the Annobón inset tap right.

## Learning card facts (approved by the user 2026-12-05)

Every card also has the name, kind, capital, population (latest figure), area and rank, and the flag or coat of arms
where there is one. Leave out any fact that isn't found rather than guess, and never repeat a fact under two headings
on one card (the user, 2026-12-04: Rwanda's memorials).

**All of them: the same 17 as every batch since v5** (see [overnight_v13.md](overnight_v13.md)).

**Plus three for each country (approved 2026-12-05):**

- **Central African Republic:** forest or wildlife park (Dzanga-Sangha, Manovo-Gounda...); main ethnic group (Gbaya,
  Banda...); river or waterfall (the Ubangi, Boali).
- **Republic of the Congo:** river or forest (the Congo, Odzala...); main ethnic group (Kongo, Teke, Mbochi...); oil,
  timber or other trade.
- **Gabon:** national park or wildlife (Lopé, Loango's surfing hippos...); main ethnic group (Fang, Punu, Nzebi...); oil,
  manganese or timber.
- **Equatorial Guinea:** island or volcano (Bioko, Pico Basilé, Annobón); main ethnic group (Fang, Bubi...); oil or
  other trade.
- **Burundi:** lake or river (Tanganyika, the Nile's southernmost source); drum tradition (the royal drummers); coffee or
  tea.

## Download log (2026-12-05)

Downloaded overnight on 2026-12-05 (jobs/OVERNIGHT_DOWNLOADS.md). `python tools/fetch_country_data.py --extras --no-images <codes>`,
then `--census`, `python tools/fetch_boundaries.py` (ADM1 and ADM2 for every country, with each file's licence in its .json),
`python tools/fetch_osm_admin.py` where named (and tools/fetch_osm_landmarks.py for the Vatican), then the flags and coats of
arms. Licences in the table: PD public domain, CC0, CC BY, ODbL (credit OpenStreetMap), CC BY-SA (not to be used without the
user's approval).

| Country | Wikidata divisions (current of all) | Natural Earth admin-1 | English articles | Local articles | List articles | Flags | Coats of arms | Coast | Census items | geoBoundaries and OSM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Central African Republic | 17 of 17 | 17 | 17 | 17 (fr), 17 (sg) | 4 | 0 | 0 | 0.0 MB | 18 | ADM1 17 (CC BY); ADM2 72 (CC BY); OSM admin4 17 |
| Republic of the Congo | 11 of 11 | 12 | 10 | 10 (fr) | 4 | 0 | 0 | 0.1 MB | 11 | ADM1 12 (CC BY); ADM2 46 (PD); OSM admin4 12 |
| Gabon | 9 of 9 | 9 | 9 | 9 (fr) | 4 | 1 | 9 | 0.3 MB | 10 | ADM1 9 (CC BY-SA); ADM2 49 (CC BY) |
| Equatorial Guinea | 10 of 10 | 7 | 10 | 10 (es), 10 (fr) | 5 | 1 | 1 | 0.2 MB | 5 | ADM1 7 (ODbL); ADM2 28 (CC BY); OSM admin4 8 |
| Burundi | 2 of 18 | 17 | 2 | 2 (fr), 2 (rn) | 4 | 0 | 0 | 0.0 MB | 3 | ADM1 18 (PD); ADM2 119 (PD); OSM admin4 18 |

**Shapes to use** (checked 2026-12-05):

- **Central African Republic:** **To check: the 2020 reform's 20 prefectures aren't drawn anywhere yet** (OSM, geoBoundaries and Natural Earth have the 16 and Bangui, 17): build the 17 and record it.
- **Republic of the Congo:** **To check: the 2024 departments (15) aren't drawn yet**: OSM and geoBoundaries have the 12 (with Brazzaville and Pointe-Noire): build the 12 and record it.
- **Gabon:** Natural Earth's 9 (geoBoundaries' are CC BY-SA: not used). **All 9 province coats of arms on Commons**: games 5 and 6 possible with coats of arms (the plan said none).
- **Equatorial Guinea:** **OSM admin level 4** (ODbL): the 8 provinces with Djibloho; geoBoundaries 7, Natural Earth 7. Annobón's inset: its own coast window was downloaded.
- **Burundi:** **To check: the 2025 reform's 5 provinces aren't drawn anywhere yet** (Wikidata marks the 18 as ended, but only 2 of the new 5 have ISO codes; OSM and geoBoundaries have the 18): build the 18, the plan's fallback, and record it.

## Results (builds, 2026-12-06)

Built on the `overnight4` branch (the user: "merge then do next"), one commit per country, not pushed.

- **Gabon** ([Gabon_plan.md](../Gabon_plan.md)): 9 provinces, Natural Earth (public domain); the 2013 census
  (1,811,079); **coat-of-arms games** (all 9 on Commons). Mbanié on Estuaire's card. `--maps ga`: 9 parts, all open their
  card, no names cross-accepted, every capital has a dot, 9 coats of arms load, tap accuracy 100% / 100% / 100%.
  - Decisions to check: the 2013 census, as the 2026 census (3,518,621, validated in August 2026) isn't published by province
    yet; Estuaire's capital is Libreville (Wikidata has Akanda); coat-of-arms games on (the plan expected none).
- **Equatorial Guinea** ([Equatorial_Guinea_plan.md](../Equatorial_Guinea_plan.md)): 8 provinces (Djibloho among them),
  OpenStreetMap (credited); Annobón in a framed inset, Corisco and the Elobeys in an island oval; the 2015 census (Djibloho
  about 2,000, from Le Monde); no flag games. `--maps gq`: 8 parts, all open their card, no names cross-accepted, every
  capital has a dot, tap accuracy 100% / 100% / 100%; Bioko, Corisco, the Annobón inset and Djibloho tap right.
  - Decisions to check: Djibloho's population is a newspaper's estimate (no official figure); Bioko Norte's capital is
    Malabo (the provinces table says Rebola, accepted too).
- **Republic of the Congo** ([Republic_of_the_Congo_plan.md](../Republic_of_the_Congo_plan.md)): **the 12 departments
  before 2024 built** (the 3 added in 2024 aren't drawn anywhere), OpenStreetMap (credited); the 2023 census on the 12's
  boundaries (6,142,180); no flag games. `--maps cg`: 12 parts, all open their card, no names cross-accepted, every capital
  has a dot, tap accuracy 100% / 100% / 100%; Brazzaville and Pointe-Noire tap right.
  - Decisions to check: the 12 rather than the 15 (no shapes yet for Congo-Oubangui, Nkéni-Alima and Djoué-Léfini).
- **Central African Republic** ([Central_African_Republic_plan.md](../Central_African_Republic_plan.md)): **17 parts built**
  (the 16 prefectures before 2020 and Bangui: the 2020 law's 3 new ones aren't drawn anywhere), Natural Earth (public
  domain); ICASEES's 2024 estimates, the new prefectures added back (6,470,307); no flag games. `--maps cf`: 17 parts, all
  open their card, no names cross-accepted, every capital has a dot, tap accuracy 100% / 100% / 100%; Bangui taps right.
  - Decisions to check: the 17 rather than the 20; Ombella-M'Poko's capital is Boali (the table; Bimbo, the old one,
    accepted too).
- **Burundi** ([Burundi_plan.md](../Burundi_plan.md)): **the 5 provinces of the 2025 reform built** (not the 18: the
  2024 census is by the 5, and the 18 are abolished), dissolved from geoBoundaries' old communes (credited); the 2024 census
  (12,332,788); no flag games. `--maps bi`: 5 parts, all open their card, no names cross-accepted, every capital has a dot,
  tap accuracy 100% / 100% / 100%.
  - Decisions to check: the 5 rather than the plan's fallback of 18; three zones smaller than a commune (about 300 km²)
    drawn in Gitega instead of Bujumbura, Butanyerera and Burunga.

**All five built** (2026-12-06), one commit each on `overnight4`, not pushed.
