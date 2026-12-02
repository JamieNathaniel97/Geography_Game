# Job: overnight v13, five Eastern European and Balkan country maps

Bosnia and Herzegovina, North Macedonia, Albania, Moldova and Belarus. Chosen by the user on 2026-12-02. **Decided with
the user on 2026-12-02 (levels and card facts approved); next the downloads, then the builds.**

**Don't start this job until the user says so**, and don't change the other job files to make room for it. Don't commit
or push until the user says so.

It works like [overnight_v9.md](overnight_v9.md): the shared builder (`tools/build_country.py`, `tools/<code>_facts.py`),
one `NEW_MAPS` row and a projection style each (add the style first), the same tests. Where this file and the earlier
ones differ, this file wins.

## The countries (proposed 2026-12-02)

| Country | Code | Parts (proposed) | Games 5 and 6 | Small parts |
| --- | --- | --- | --- | --- |
| Bosnia and Herzegovina | `ba` | 10 cantons of the Federation + Republika Srpska + Brčko District: 12 (decided 2026-12-02) | none expected (cantons' symbols were struck down in court for several): check | a circle for Brčko |
| North Macedonia | `mk` | 8 statistical regions | none (statistical regions have no symbols) | – |
| Albania | `al` | 12 counties (qarqe) | none expected: check | – |
| Moldova | `md` | **default:** 32 districts, 3 municipalities (Chișinău, Bălți, Bender), Gagauzia: 36, with Transnistria grey | none expected: check | circles for Bălți and Bender |
| Belarus | `by` | 6 regions (voblasts) + Minsk City: 7 | coats of arms (official, all 7) | a circle for Minsk City |

- **Bosnia and Herzegovina (decided by the user 2026-12-02: 12 parts):** the country is two entities (the Federation, Republika Srpska) and Brčko
  District; the Federation has 10 cantons, Republika Srpska has none (only 64 municipalities). **Build 12 parts**
  (the 10 cantons, Republika Srpska whole, Brčko), the usual map, with a region filter for the two entities (`groups`).
  (Not chosen: 3 parts, or Republika Srpska cut into its 7 unofficial regions.) Download
  the 143 municipalities for later either way. Names in Latin and Cyrillic both accepted.
- **North Macedonia:** 8 statistical regions (the usual map; there's no other level above the 80 municipalities).
  Download the 80 municipalities for later. Macedonian Cyrillic (the subset has it; check ѓ ќ ѕ џ љ њ) and Albanian
  names where official.
- **Albania:** 12 counties since 2000; Natural Earth may still have the 36 old districts: geoBoundaries ADM1 if so.
- **Moldova (default: the proposal below stands unless the user says otherwise, 2026-12-02): Transnistria disputed grey**, untappable as a part, with its dispute card (already on the
  disputes layer), like Kosovo on Serbia's map. **Proposed parts: 36** (32 districts, Chișinău, Bălți, Bender and
  Gagauzia), Bender kept as a part though Transnistria controls it (say so on its card). The alternative: Bender grey
  with Transnistria (35 parts). Romanian names, with Russian and Gagauz on the card where found.
- **Belarus:** 7 parts. Belarusian and Russian names both accepted (Cyrillic); the card leaves politics out except the
  plain facts.

Every country: Find and Name for the parts and capitals (games 5 and 6 where the table says), the Learning card, Focus
on, a stats tab, the high-resolution coast (Albania, Bosnia's Neum strip). No timelines or layers.

## Part 1: downloads

1. Add the five to `tools/fetch_country_data.py` (local Wikipedia languages: bs (and sr, hr), mk, sq, ro, be (and ru))
   and `COUNTRY_QID`.
2. `--extras` and `--census`, with searches for the facts below (for example "Stari Most", "Sarajevo", "Ottoman
   architecture in Bosnia", "Lake Ohrid", "Macedonian cuisine", "Albanian Riviera", "Butrint", "Bunkers in Albania",
   "Moldovan wine", "Cricova", "Gagauzia", "Białowieża Forest", "Mir Castle", "Belarusian cuisine").
3. **Fonts:** Cyrillic is in the subset (check Macedonian and Belarusian letters: ў і); Latin covers ș ț ă â î ë ç.
4. **Shapes:** Natural Earth admin-1 where current; geoBoundaries ADM1 where not (Albania probably; Bosnia's cantons
   maybe). Check every count (12, 8, 12, 36, 7). Transnistria's line: from the disputes layer.
5. **Populations: the latest official figure by default:** BHAS and the entities' offices (the 2013 census is the last:
   the latest estimates), the State Statistical Office (the 2021 census), INSTAT (the 2023 census), the NBS of Moldova
   (the 2024 census, without Transnistria: say so), Belstat (the 2019 census or a later estimate); each checked against
   the national total.
6. The second levels for later: Bosnia's 143 municipalities, North Macedonia's 80.
7. Download log at the end of this file.

## Part 2: builds

Order: **Belarus, North Macedonia, Albania, Moldova, Bosnia and Herzegovina** (the two with the most decisions last).

1. Plans first: `<Country>_plan.md` for each, with no open questions.
2. Build, wire, test (all must pass), preview, PLAN.md, results and decisions to check at the end of this file.
3. **Tests also check:** Transnistria is grey, untappable as a part, and opens its dispute card; Brčko, Bălți, Bender
   and Minsk City tap right; Bosnia's region filter shows each entity.

## Learning card facts (approved by the user 2026-12-02)

Every card also has the name, kind, capital, population (latest figure), area and rank, and the flag or coat of arms
where there is one. Leave out any fact that isn't found rather than guess.

**All five: the same 17 as every batch since v5** (name in the local language; demonym; dialect or regional language;
famous dish; famous drink; biggest festival or tradition; football: the biggest club; main river; highest point;
natural wonder or national park; historic region or old kingdom; famous castle or landmark; UNESCO World Heritage;
famous person from there; known for; famous company; largest city if it isn't the capital).

**Plus three for each country (approved 2026-12-02):**

- **Bosnia and Herzegovina:** entity (Federation or Republika Srpska); Ottoman or Austro-Hungarian heritage; river, waterfall or bridge (the user swapped "famous bridge": only ~3 of the 12 parts have one).
- **North Macedonia:** lake or mountain; Ottoman or Byzantine heritage; main ethnic groups.
- **Albania:** beach or coast; Ottoman or ancient heritage (Illyrian, Greek, Roman); castle.
- **Moldova:** wine or cellar; monastery; ethnic or language mix (Romanian, Russian, Gagauz, Ukrainian, Bulgarian).
- **Belarus:** forest or nature reserve; castle; World War II memorial.

## Download log

(Filled in when the downloads are done.)
