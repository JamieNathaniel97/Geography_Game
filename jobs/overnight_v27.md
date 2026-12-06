# Job: overnight v27, five Asian country maps

Turkmenistan, Tajikistan, North Korea, Bhutan and Timor-Leste. Chosen by the user on 2026-12-04 (the user: "the rest, in sensible groups, not necessarily 5 per group if the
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
| Turkmenistan | `tm` | 5 regions + Ashgabat + Arkadag city: 7 | none expected | circles for Ashgabat and Arkadag |
| Tajikistan | `tj` | 2 regions + Gorno-Badakhshan + Dushanbe + the Districts of Republican Subordination: 5 | flags or coats if all 5 are on Commons | a circle for Dushanbe |
| North Korea | `kp` | 9 provinces + Pyongyang, Rason and Nampo: 12 (check) | none expected | a circle for Nampo if needed |
| Bhutan | `bt` | 20 districts (dzongkhags) | none expected | – |
| Timor-Leste | `tl` | 13 municipalities + Atauro: 14 (check) | none expected | Atauro as an island oval; Oecusse is an exclave (drawn, no inset) |

- **Turkmenistan:** 5 regions (welayatlar), Ashgabat and Arkadag (a city with regional status since 2023: check).
  Turkmen Latin (check ň ž ý ş ç ä ö ü). The Darvaza gas crater: a fact.
- **Tajikistan:** Sughd, Khatlon, Gorno-Badakhshan (autonomous), Dushanbe and the Districts of Republican Subordination
  (a real unit, though not a region in name). The Vorukh enclave inside Kyrgyzstan: part of Sughd, drawn (check
  Kyrgyzstan's map, v18, shows it as Tajikistan's). Tajik Cyrillic (check ғ ӣ қ ӯ ҳ ҷ).
- **North Korea (check the count):** 9 provinces and the directly governed cities (Pyongyang, Rason, Nampo since 2004 or
  2010 on and off): build what Natural Earth or geoBoundaries draws, recorded. Facts only, from reliable sources; the
  country card says it's one of the most closed countries. Korean names (Hangul subset since v4).
- **Bhutan:** 20 districts. Dzongkha names (Tibetan script: download **Noto Serif Tibetan** (there's no Sans) and subset
  it, or leave Dzongkha out if it doesn't render well: a judgement call). Doklam (held by China, claimed by Bhutan; on the
  disputes layer): grey with its card, drawn as held, as Kalapani was.
- **Timor-Leste (check the count):** 13 municipalities until Atauro became the 14th in 2022; Oecusse is a special
  administrative region (an exclave in Indonesian Timor). Tetum and Portuguese names.

Every country: Find and Name for the parts and capitals (games 5 and 6 where the table says), the Learning card, Focus
on, a stats tab, the high-resolution coast (Turkmenistan has the Caspian coast; Tajikistan and Bhutan are landlocked: lakes only). No timelines or layers.

## Part 1: downloads

1. Add the five to `tools/fetch_country_data.py` (local Wikipedia languages: tk (and ru), tg (and ru), ko, dz, pt (and tet)) and `COUNTRY_QID`.
2. `--extras` and `--census`, with searches for the facts below (for example "Darvaza gas crater", "Merv", "Nisa, Turkmenistan", "Akhal-Teke", "Pamir Mountains", "Pamir Highway", "Iskanderkul", "Mount Paektu", "Kumgangsan", "Kaesong", "Arirang Mass Games", "Paro Taktsang", "Punakha Dzong", "Gross National Happiness", "Atauro Island", "Cristo Rei of Dili", "Jaco Island").
3. **Fonts:** Cyrillic and Hangul (in the subsets; check the Tajik letters); **Tibetan** (new, for Dzongkha: Noto Serif Tibetan); Latin for Turkmen and Tetum.
4. **Shapes:** Natural Earth admin-1 where current; geoBoundaries ADM1 (or ADM2 dissolved) or OSM where not. Check every
   count (7, 5, 12, 20, 14). Licences: public domain, CC0 or CC BY; ODbL (OSM) with its credit; anything share-alike needs the
   user's approval.
5. **Populations: the latest official figure by default:** the Turkmen statistics office (the 2022 census: its figures are doubted, say so), TajStat (the 2020 census or later), North Korea (the 2008 census with UN help: say so), the NSB Bhutan (the 2017 census or a later projection), the INE Timor-Leste (the 2022 census); each checked against the national total.
6. The second levels for later: Bhutan's gewogs (if a source has them), Turkmenistan's districts.
7. Download log at the end of this file.

## Part 2: builds

Order: **Bhutan, Timor-Leste, Tajikistan, Turkmenistan, North Korea**.

1. Plans first: `<Country>_plan.md` for each, with no open questions.
2. Build, wire, test (all must pass), preview, PLAN.md, results and decisions to check at the end of this file.
3. **Tests also check:** Ashgabat, Arkadag and Dushanbe tap right; Oecusse taps as Oecusse; Atauro's oval taps right; Dzongkha names (if kept) show in light and dark themes.

## Learning card facts (approved by the user 2026-12-05)

Every card also has the name, kind, capital, population (latest figure), area and rank, and the flag or coat of arms
where there is one. Leave out any fact that isn't found rather than guess, and never repeat a fact under two headings
on one card (the user, 2026-12-04: Rwanda's memorials).

**All of them: the same 17 as every batch since v5** (see [overnight_v13.md](overnight_v13.md)).

**Plus three for each country (approved 2026-12-05):**

- **Turkmenistan:** desert or crater (the Karakum, Darvaza); ancient Silk Road city (Merv, Nisa, Kunya-Urgench...);
  horse, carpet or gas (the Akhal-Teke, Turkmen carpets).
- **Tajikistan:** mountain, lake or road (the Pamirs, Iskanderkul, the Pamir Highway); main group (Tajik, Pamiri, Uzbek...);
  river or dam (the Vakhsh, Rogun, Nurek).
- **North Korea:** mountain or scenery (Paektu, Kumgang, Myohyang); historic site (Koguryo tombs, Kaesong); industry or
  port.
- **Bhutan:** dzong or monastery (Paro Taktsang, Punakha...); festival (tshechu); mountain, valley or wildlife (the
  black-necked crane, Gangkhar Puensum...).
- **Timor-Leste:** island, reef or mountain (Atauro, Jaco, Mount Ramelau); Portuguese or resistance history; coffee or
  oil.

## Download log (2026-12-05)

Downloaded overnight on 2026-12-05 (jobs/OVERNIGHT_DOWNLOADS.md). `python tools/fetch_country_data.py --extras --no-images <codes>`,
then `--census`, `python tools/fetch_boundaries.py` (ADM1 and ADM2 for every country, with each file's licence in its .json),
`python tools/fetch_osm_admin.py` where named (and tools/fetch_osm_landmarks.py for the Vatican), then the flags and coats of
arms. Licences in the table: PD public domain, CC0, CC BY, ODbL (credit OpenStreetMap), CC BY-SA (not to be used without the
user's approval).

| Country | Wikidata divisions (current of all) | Natural Earth admin-1 | English articles | Local articles | List articles | Flags | Coats of arms | Coast | Census items | geoBoundaries and OSM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Turkmenistan | 6 of 6 | 5 | 6 | 6 (tk), 6 (ru) | 5 | 0 | 1 | 0.1 MB | 7 | ADM1 5 (PD); ADM2 59 (CC BY-SA); OSM admin4 6 |
| Tajikistan | 5 of 5 | 5 | 5 | 5 (tg), 5 (ru) | 4 | 0 | 1 | 0.0 MB | 6 | ADM1 5 (ODbL); ADM2 58 (ODbL) |
| North Korea | 13 of 13 | 11 | 13 | 13 (ko) | 5 | 0 | 0 | 0.9 MB | 14 | ADM1 11 (CC BY); ADM2 179 (CC BY); OSM admin4 13 |
| Bhutan | 20 of 20 | 20 | 20 | 20 (dz) | 4 | 0 | 0 | 0.0 MB | 21 | ADM1 20 (CC BY); ADM2 205 (CC BY) |
| Timor-Leste | 13 of 13 | 13 | 13 | 13 (pt), 13 (tet) | 4 | 1 | 0 | 0.2 MB | 14 | ADM1 13 (ODbL); ADM2 65 (CC BY); OSM admin4 14 |

**Shapes to use** (checked 2026-12-05):

- **Turkmenistan:** **OSM admin level 4** (ODbL): the 5 regions and Ashgabat (6); **Arkadag isn't drawn as a region yet**: cut it from Ahal by its city outline at build time, or build 6 and record it.
- **Tajikistan:** Natural Earth's 5 and geoBoundaries TJK ADM1 (ODbL) agree.
- **North Korea:** **OSM admin level 4** (ODbL): 13 (the 9 provinces, Pyongyang, Rason, Nampo and Kaesong): check Kaesong (made a special city in 2003, merged back into North Hwanghae since; record it); geoBoundaries 11.
- **Bhutan:** Natural Earth's 20 and geoBoundaries BTN ADM1 (CC BY) agree. Font: Noto Serif Tibetan downloaded.
- **Timor-Leste:** **OSM admin level 4** (ODbL): the 13 municipalities and Atauro (14); geoBoundaries and Natural Earth 13.

## Results (builds, 2026-12-06)

Built on the `overnight5` branch (the user: "go then do the overnight runs"), one commit per country, not pushed.

- **Bhutan** ([Bhutan_plan.md](../Bhutan_plan.md)): 20 districts, Natural Earth (public domain); the 2017 census (727,145);
  Dzongkha names (Noto Serif Tibetan added); no flag games. `--maps bt`: all pass, tap accuracy 100% / 100% / 100%.
  - Decisions to check: **Doklam isn't grey**: the app's dispute card (and Natural Earth) has it governed by Bhutan, claimed
    by China, so a tap there shows Haa's card with the dispute (the batch file said "held by China").
- **Timor-Leste** ([Timor-Leste_plan.md](../Timor-Leste_plan.md)): 14 municipalities, OpenStreetMap (ODbL); the 2022 census
  (1,341,737); Oecusse drawn as an exclave, Atauro an island oval; no flag games. `--maps tl`: all pass (Oecusse and Atauro tap
  right), tap accuracy 100% / 100% / 100%.
- **Tajikistan** ([Tajikistan_plan.md](../Tajikistan_plan.md)): 5 units, Natural Earth (public domain); the 2024 estimates
  (10,288,300); a circle for Dushanbe; Vorukh drawn as Sughd's; Tajik Cyrillic names; no flag games. `--maps tj`: all pass,
  tap accuracy 100% / 100% / 100%.
- **Turkmenistan** ([Turkmenistan_plan.md](../Turkmenistan_plan.md)): 5 regions and Ashgabat, OpenStreetMap (ODbL); the 2022 census
  (7,057,841; doubted); a circle for Ashgabat; no flag games. `--maps tm`: all pass, tap accuracy 100% / 100% / 100%.
  - Decisions to check: **Arkadag isn't drawn** (no outline in OpenStreetMap yet; 567 people in the census): Ahal's seat and a line on its card.
- **North Korea** ([North_Korea_plan.md](../North_Korea_plan.md)): 9 provinces and 4 special cities, OpenStreetMap (ODbL); the 2008
  census (23,349,859, the three cities taken out of their provinces); no flag games. `--maps kp`: all pass, tap accuracy 100% /
  100% / 100%. **Also:** Turkmenistan's source line now says its census figures are doubted.

**All five built** (2026-12-06), one commit each on `overnight5`, not pushed.
