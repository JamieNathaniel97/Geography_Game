# Job: overnight v13, five Eastern European and Balkan country maps

Bosnia and Herzegovina, North Macedonia, Albania, Moldova and Belarus. Chosen by the user on 2026-12-02. **Decided with
the user on 2026-12-02 (levels and card facts approved); the downloads are done (2026-12-02, see the log at the end); **builds started 2026-12-05** (the user: "do v13"), one commit per country on the `overnight3` branch, not pushed: see Results at the end.**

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

## Download log (2026-12-02)

Downloaded on 2026-12-02 (the user asked for the data straight after deciding the batches).
`python tools/fetch_country_data.py --extras --no-images <codes>`, then `--census`, `python tools/fetch_boundaries.py`
(geoBoundaries, with each file's licence in its .json), `python tools/fetch_osm_admin.py` where named, then the flags
and coats of arms at Commons' pace. Fonts: Noto Sans Georgian, Armenian and Myanmar in tools/downloads/fonts/ (OFL).

| Country | Wikidata divisions (current, every level with an ISO code) | Natural Earth admin-1 | English articles | Local articles | List articles | Flags | Coats of arms | Coast | Census items | geoBoundaries (and OSM) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bosnia and Herzegovina | 13 | 18 | 13 | 13 (bs), 13 (hr), 13 (sr) | 13 | 11 | 12 | 0.4 MB | 14 | BIH_ADM1, BIH_ADM2, BIH_ADM3 |
| North Macedonia | 86 | 84 | 85 | 86 (mk), 86 (sq) | 7 | 76 | 68 | 0.0 MB | 83 | MKD_ADM1, MKD_ADM2 |
| Albania | 37 | 12 | 37 | 37 (sq) | 8 | 10 | 13 | 0.2 MB | 26 | ALB_ADM1 |
| Moldova | 37 | 40 | 37 | 37 (ro), 37 (ru) | 10 | 34 | 32 | 0.1 MB | 37 | MDA_ADM1 |
| Belarus | 7 | 7 | 7 | 7 (be), 7 (ru) | 7 | 7 | 7 | 0.2 MB | 8 | BLR_ADM1 |

**Shapes to use** (checked 2026-12-02):

- **Bosnia and Herzegovina:** geoBoundaries **BIH ADM2** (public domain): exactly the 12 parts (10 cantons, Republika
  Srpska, Brčko District); ADM1 is the 2 entities + Brčko (for the region filter); ADM3 the 142 municipalities (for
  later). Natural Earth has the 10 cantons and 8 pieces of Republika Srpska: a cross-check only. Flags 11 and coats 12
  of 13 on Wikidata, but several cantons' symbols are disputed in court: games 5 and 6 stay off as planned.
- **North Macedonia:** geoBoundaries **MKD ADM1** (CC BY 4.0, EuroGeographics): the 8 statistical regions; ADM2 the 84
  municipalities (for later; Natural Earth has them too). Landlocked: the coast file is only Lakes Ohrid and Prespa.
- **Albania:** Natural Earth's 12 counties (current); geoBoundaries ALB ADM1 (public domain) a cross-check. Wikidata
  also lists the 36 old districts as current: ignore them. Coats of arms 13, flags 10: not all 12 counties: games 5
  and 6 off unless the county articles' infoboxes complete them.
- **Moldova:** geoBoundaries **MDA ADM1** (CC BY 3.0 IGO, UNHCR/OCHA): 37 units = the 36 parts + the left bank
  (Transnistria), which is drawn grey from the disputes layer instead. Natural Earth has 40 (old). District flags 34
  and coats 32 of 37 on Wikidata: games 5 and 6 possible if the rest are found (a judgement call in the build).
- **Belarus:** Natural Earth's 7; all 7 flags and coats of arms: games 5 and 6 on (the plan had coats of arms; flags too).
- **Second levels for later:** Bosnia's 142 municipalities (BIH ADM3), North Macedonia's 84 (MKD ADM2).

## Results (builds, 2026-12-05)

Built on the `overnight3` branch, one commit per country, not pushed. Quick test set before the first build: all passed
except perf's startup time (1,739 ms against a baseline of 781 ms), the known failure on this machine (it fails on main too:
jobs/OVERNIGHT.md rule 6).

- **Belarus** ([Belarus_plan.md](../Belarus_plan.md)): 6 regions and Minsk City, Natural Earth; Belstat 1 January 2026
  (9,056,080); coats of arms for games 5 and 6. `--maps by`: 7 parts, all open their card, no names cross-accepted,
  every capital has a dot, 7 coats of arms, tap accuracy 100% / 100% / 100%.
  - Decisions to check: Minsk Region sits out the capitals games (its offices are in Minsk City, a separate part), as
    Czechia's Central Bohemia; the region's bare name "Minsk" goes to the city. The flags are complete too, but the coats
    of arms (the plan's choice) are the games' symbols.
- **North Macedonia** ([North_Macedonia_plan.md](../North_Macedonia_plan.md)): the 8 statistical regions; 2021 census
  (1,836,713); no flag games. `--maps mk`: 8 parts, all open their card, no names cross-accepted, every capital has a
  dot, tap accuracy 100% / 100% / 100%.
  - Decisions to check: geoBoundaries' MKD ADM1 has only 2 of the 8 regions, so the regions are merged from Natural
    Earth's 84 municipalities by their 2020 ISO codes (first digit = region). The capitals games use each region's
    main town.
- **Albania** ([Albania_plan.md](../Albania_plan.md)): 12 counties, Natural Earth; INSTAT 2023 census (2,402,113);
  coats of arms for games 5 and 6. `--maps al`: 12 parts, all open their card, no names cross-accepted, every capital
  has a dot, 12 coats of arms, tap accuracy 100% / 100% / 100%.
  - Decisions to check: games 5 and 6 are on with the counties' coats of arms: the plan expected some missing, but all
    12 were downloaded.
- **Moldova** ([Moldova_plan.md](../Moldova_plan.md)): 32 districts, Chișinău, Bălți, Bender and Gagauzia (36),
  geoBoundaries; the 2024 census (2,409,207) plus Bender's Transnistrian estimate (83,919, 2023); no flag games.
  Transnistria grey, dotted and labelled, its dispute card on a tap. `--maps md`: 36 parts, all open their card (Bender
  too), no names cross-accepted, every capital has a dot, tap accuracy 100% / 100% / 100%; the Transnistria tap passes.
  - Decisions to check: no flag games (34 of 36 flags: Briceni's and Bender's missing; shown on the cards). Bender's
    population is the Transnistrian authorities' 2023 estimate, as the census didn't count it. Dubăsari District's
    capital is Cocieri. New builder option: a grey disputed area taken from the boundaries file (`DISPUTED` `shape`).
- **Bosnia and Herzegovina** ([Bosnia_and_Herzegovina_plan.md](../Bosnia_and_Herzegovina_plan.md)): the 10 cantons,
  Republika Srpska and Brčko District (12), geoBoundaries ADM2; the 2013 census (BHAS, 3,531,159); no flag games; the
  two entities as a region filter. `--maps ba`: 12 parts, all open their card (Brčko too), no names cross-accepted, every
  capital has a dot, tap accuracy 100% / 100% / 100%; each entity's filter shows its own parts.
  - Decisions to check: populations are all from the 2013 census (estimates exist for Republika Srpska and Brčko, not
    the cantons), with Republika Srpska's BHAS figure (its own institute's is lower, 1,170,342). Republika Srpska's
    capital in the games is Banja Luka. Brčko is in neither entity's filter. The map's unit is "Cantons and entities".

**All five built** (2026-12-05), one commit each on `overnight3`, not pushed.
