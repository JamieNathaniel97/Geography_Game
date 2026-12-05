# Job: overnight v23, five Central African country maps

Central African Republic, Republic of the Congo, Gabon, Equatorial Guinea and Burundi. Chosen by the user on 2026-12-04 (the user: "the rest, in sensible groups, not necessarily 5 per group if the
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

## Learning card facts (proposed 2026-12-04)

Every card also has the name, kind, capital, population (latest figure), area and rank, and the flag or coat of arms
where there is one. Leave out any fact that isn't found rather than guess, and never repeat a fact under two headings
on one card (the user, 2026-12-04: Rwanda's memorials).

**All of them: the same 17 as every batch since v5** (see [overnight_v13.md](overnight_v13.md)).

**Plus three for each country (proposed):**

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

## Download log

Not started.
