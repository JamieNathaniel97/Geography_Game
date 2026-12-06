# Job: overnight v16, five African and Asian country maps

Uganda, Mozambique, Côte d'Ivoire, Myanmar and Mongolia. Chosen by the user on 2026-12-02. **Decided with the user on 2026-12-02 (levels and card facts approved); the downloads are done (2026-12-02, see the log at the end); the builds aren't started.**

**Don't start this job until the user says so**, and don't change the other job files to make room for it. Don't commit
or push until the user says so.

It works like [overnight_v9.md](overnight_v9.md): the shared builder, one `NEW_MAPS` row and a projection style each,
the same tests. Where this file and the earlier ones differ, this file wins.

## The countries (proposed 2026-12-02)

| Country | Code | Parts (proposed) | Games 5 and 6 | Small parts |
| --- | --- | --- | --- | --- |
| Uganda | `ug` | 4 regions (Central, Eastern, Northern, Western), decided 2026-12-02 | none expected | – |
| Mozambique | `mz` | 10 provinces + Maputo City: 11 | none expected: check | a circle for Maputo City |
| Côte d'Ivoire | `ci` | **default:** 14 districts (12 + the autonomous districts of Abidjan and Yamoussoukro) | none (districts have no symbols) | – |
| Myanmar | `mm` | 7 regions, 7 states and the Naypyidaw Union Territory: 15 | none expected: check | – |
| Mongolia | `mn` | 21 provinces (aimags) + Ulaanbaatar: 22 | coats of arms if all are on Commons | a circle for Ulaanbaatar if needed |

- **Uganda (decided by the user 2026-12-02): the 4 regions** (Central, Eastern, Northern, Western), dissolved from the
  districts; download the districts (about 146) for a possible second set later, and don't build them now. The card
  can name the traditional kingdom(s) in each region (Buganda in Central, Busoga in Eastern, Bunyoro and Tooro in
  Western...). (Not chosen: a swap for Angola, Madagascar, Zambia or Cameroon.)
- **Mozambique:** 11 parts; Portuguese names. The insurgency in Cabo Delgado: a plain line on its card, no more.
- **Côte d'Ivoire (default: the proposal below stands unless the user says otherwise, 2026-12-02):** 14 districts (the top level since 2011) or the 31 regions inside them. **Proposed: the
  14 districts**, with the 31 regions downloaded for a second set later. Yamoussoukro is the capital, Abidjan the
  largest city: both say so on the country card.
- **Myanmar:** 15 parts; names in Burmese script: **download Noto Sans Myanmar** and subset it. The civil war since the
  2021 coup: a plain line on the country card; the parts are the official ones, with no areas of control drawn.
  Bago Region's two halves and the self-administered zones stay inside their regions.
- **Mongolia:** 22 parts; Mongolian Cyrillic (the subset has it; check ө ү) on the cards; the traditional script is left
  out (it runs top to bottom).

Every country: Find and Name for the parts and capitals (games 5 and 6 where the table says), the Learning card, Focus
on, a stats tab, the high-resolution coast. No timelines or layers.

## Part 1: downloads

1. Add the five to `tools/fetch_country_data.py` (local Wikipedia languages: en (and lg) for Uganda, pt, fr, my, mn)
   and `COUNTRY_QID`.
2. `--extras` and `--census`, with searches for the facts below (for example "Source of the Nile", "Bwindi Impenetrable
   National Park", "Kingdom of Buganda", "Island of Mozambique", "Bazaruto Archipelago", "Basilica of Our Lady of Peace
   of Yamoussoukro", "Cocoa production in Ivory Coast", "Bagan", "Shwedagon Pagoda", "Inle Lake", "Gobi Desert",
   "Naadam", "Mongolian nomads").
3. **Fonts:** Noto Sans Myanmar (new: its line in fonts/OFL-Noto.txt); Cyrillic for Mongolian; Latin for the rest.
4. **Shapes:** Natural Earth admin-1 where current; geoBoundaries ADM1 where not (Côte d'Ivoire's districts, Uganda's
   regions: dissolve the districts). Check every count.
5. **Populations: the latest official figure by default:** UBOS (the 2024 census), INE Mozambique (the 2017 census or a
   later projection), INS Côte d'Ivoire (the 2021 census), Myanmar's 2024 census (partial: say so) or the 2014 one,
   the NSO of Mongolia; each checked against the national total.
6. The second levels for later: Uganda's districts, Côte d'Ivoire's 31 regions.
7. Download log at the end of this file.

## Part 2: builds

Order: **Mozambique, Mongolia, Côte d'Ivoire, Myanmar, Uganda** (Uganda last: its level).

1. Plans first: `<Country>_plan.md` for each, with no open questions.
2. Build, wire, test (all must pass), preview, PLAN.md, results and decisions to check at the end of this file.
3. **Tests also check:** Maputo City and Ulaanbaatar tap right; Burmese names show in light and dark themes.

## Learning card facts (approved by the user 2026-12-02)

The same base card and the 17 shared facts as [overnight_v13.md](overnight_v13.md).

**Plus three for each country (approved 2026-12-02):**

- **Uganda:** traditional kingdom; wildlife (gorillas, the Nile, lakes); main ethnic group.
- **Mozambique:** beach, island or coral reef; Portuguese heritage; main language besides Portuguese.
- **Côte d'Ivoire:** cocoa or coffee; main ethnic group; music or mask tradition.
- **Myanmar:** pagoda or temple; main ethnic group (Shan, Karen, Rakhine...); lake or river (Inle, the Irrawaddy).
- **Mongolia:** nomadic life or the ger; desert or steppe (the Gobi...); Naadam sport (wrestling, horse racing, archery).

## Download log (2026-12-02)

Downloaded on 2026-12-02 (the user asked for the data straight after deciding the batches).
`python tools/fetch_country_data.py --extras --no-images <codes>`, then `--census`, `python tools/fetch_boundaries.py`
(geoBoundaries, with each file's licence in its .json), `python tools/fetch_osm_admin.py` where named, then the flags
and coats of arms at Commons' pace. Fonts: Noto Sans Georgian, Armenian and Myanmar in tools/downloads/fonts/ (OFL).

| Country | Wikidata divisions (current, every level with an ISO code) | Natural Earth admin-1 | English articles | Local articles | List articles | Flags | Coats of arms | Coast | Census items | geoBoundaries (and OSM) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Uganda | 133 | 112 | 133 | – | 8 | 1 | 0 | 0.2 MB | 133 | UGA_ADM1, UGA_ADM2 |
| Mozambique | 11 | 11 | 11 | 11 (pt) | 7 | 4 | 0 | 1.2 MB | 12 | MOZ_ADM1 |
| Côte d'Ivoire | 17 | 19 | 17 | 17 (fr) | 8 | 0 | 1 | 0.2 MB | 9 | CIV_ADM1, CIV_ADM2 |
| Myanmar | 15 | 14 | 15 | 15 (my) | 8 | 15 | 0 | 3.2 MB | 16 | MMR_ADM1; OSM admin4 |
| Mongolia | 22 | 22 | 22 | 22 (mn) | 7 | 22 | 22 | 0.2 MB | 23 | MNG_ADM1 |

**Shapes to use** (checked 2026-12-02):

- **Uganda:** the 4 regions **dissolved from geoBoundaries UGA ADM2** (public domain, 151 districts as of 2006; the
  regions haven't changed); geoBoundaries UGA ADM1 (OSM-derived, ODbL) as a check. Wikidata has the 133 current
  districts (for the second set later). No local-language Wikipedia articles.
- **Mozambique:** Natural Earth's 11 (current); geoBoundaries' 10 lacks Maputo City.
- **Côte d'Ivoire:** geoBoundaries **CIV ADM1** (CC BY 4.0, World Bank/OCHA): the 14 districts; CIV ADM2 the 33
  regions (31 + the 2 autonomous districts; for later). Natural Earth has 19 old regions.
- **Myanmar:** **OpenStreetMap's 15** (`osm/admin4.geojson`, ODbL: credit it), the only source with Naypyidaw Union
  Territory; geoBoundaries MMR ADM1 (CC BY 4.0) has 12 and Natural Earth 14. **All 15 flags are on Commons** (the
  states' and regions' flags): games 5 and 6 can be on, unlike the plan's "none expected" (a judgement call).
- **Mongolia:** Natural Earth's 22 (21 aimags + Ulaanbaatar; current). All 22 flags and coats of arms: games 5 and 6
  on (coats of arms, as planned).
- **Fonts:** Noto Sans Myanmar downloaded; Mongolian Cyrillic is in the subset.

## Results (builds, 2026-12-05)

Built on the `overnight3` branch (the user: "do v16"), one commit per country, not pushed.

- **Mozambique** ([Mozambique_plan.md](../Mozambique_plan.md)): 10 provinces and Maputo City, Natural Earth; the 2017
  census (28,861,863); no flag games. `--maps mz`: 11 parts, all open their card, no names cross-accepted, every capital
  has a dot, tap accuracy 100% / 100% / 100%; Maputo City and Maputo Province tap apart.
  - Decisions to check: the census table used throughout (Wikidata's Tete figure differs); the 2017 census is the latest
    in the downloads.
- **Mongolia** ([Mongolia_plan.md](../Mongolia_plan.md)): 21 aimags and Ulaanbaatar, Natural Earth; the 2020 census
  (3,296,866); coats of arms for games 5 and 6. `--maps mn`: 22 parts, all open their card, no names cross-accepted,
  every capital has a dot, 22 coats of arms, tap accuracy 100% / 100% / 100%; Ulaanbaatar taps right and shows its
  Cyrillic name.
  - Decisions to check: the 2020 census (the latest in the downloads). The detail level has 55 tiles (a big country).
- **Côte d'Ivoire** ([Cote_d_Ivoire_plan.md](../Cote_d_Ivoire_plan.md)): the 14 districts, geoBoundaries (credited, fitted
  to Natural Earth's outline); the 2014 census (22,671,331); no flag games. `--maps ci`: 14 parts, all open their card,
  no names cross-accepted, every capital has a dot, tap accuracy 100% / 100% / 100%.
  - Decisions to check: the 2014 census (the 2021 one was downloaded for only a few regions).
- **Myanmar** ([Myanmar_plan.md](../Myanmar_plan.md)): 15 parts (7 regions, 7 states, Naypyidaw), OpenStreetMap (credited,
  fitted to Natural Earth's outline); the 2024 census (51,316,756); flags for games 5 and 6. New font subset: Noto Sans
  Myanmar. `--maps mm`: 15 parts, all open their card, no names cross-accepted, every capital has a dot, 15 flags, tap
  accuracy 100% / 100% / 100%; Yangon's card shows its Burmese name.
  - Decisions to check: games 5 and 6 on with the 15 flags (the plan expected none). The 2024 census was held under
    military rule and partly estimated (its card source says so). The detail level is 702 KB (a long, intricate coast).
- **Uganda** ([Uganda_plan.md](../Uganda_plan.md)): the 4 regions, dissolved from geoBoundaries' 151 counties (each
  placed by its centre in the ADM1 regions); the 2014 census (34,634,650); no flag games. `--maps ug`: 4 parts, all open
  their card, no names cross-accepted, every capital has a dot, tap accuracy 100% / 100% / 100%.
  - Decisions to check: the 2014 census (the 2024 one's regional figures weren't downloaded). The regions' capitals in
    the games are their chief towns (Kampala, Mbale, Gulu, Mbarara).

**All five built** (2026-12-06), one commit each on `overnight3`, not pushed.
