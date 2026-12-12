# Evening run review (2026-12-11)

## Summary

Everything is on the **`evening1` branch** in the worktree `C:/Documents/Claude/Geography_Game-evening`, one commit
per item, **not pushed and not merged**. Main's own working tree wasn't touched (it still has another session's 53
uncommitted files). CACHE is **v104**. **Full tests: 3,753 passed, 1 failed:** the perf startup timing, which fails
the same way without tonight's changes (this machine). Disk: about 380 MB of new downloads in `tools/downloads/`
(hist2 330 MB, wars 4 MB, features 45 MB); the app gained about 42 MB (time machine 31 MB raw / ~7.5 MB gzipped,
landmark photos 4.9 MB, lakes 0.26 MB, the rest small).

**New in the app:** More games › World features › **Lakes** (Find the lake, Name the lakes; 72 lakes, 7 sets, lake
cards) and More games › History › **Time machine** (states and empires from 3000 BC to 2024, slider, Play, ‹ › to
the next change, typed years, today's borders, cards with the 43 featured empires' facts).

**New data, not in a game yet:** 123 wars (`data/wars.json`, 5 ongoing), 43 featured empires (`data/empires.json`),
198 landmarks with 190 free photos (`data/landmarks.json`, `data/landmarks/`).

**Licences:** Cliopatria is CC BY 4.0 (the main map, any build). Correlates of War can't be shipped in any build
(no redistribution without written permission), so it's reference only, like Brecke's catalog. `tools/sources.py`
tags all 31 sources, and `--commercial` builds leave out the non-commercial ones (CShapes). Comparison page:
https://claude.ai/artifact/1FLuSxoJdznZCWZNVkCCzb

**Left queued:** E10 (Countries of 1914/1938/1960, which needs a hand-checked list of the sovereign states first),
the other ~180 wars, the Wikidata fetch (rate-limited all evening), and the landmark games themselves.

**To try on GitHub Pages after "go":** both new screens on the phone, especially the time machine on the spinning
globe (its shapes are drawn with d3, not the faster globe pipeline).

## Done

- **E6 Landmarks data (no game yet):** `tools/landmarks_extra.py` holds 198 landmarks: the Seven Wonders of the
  Ancient World, the New 7 Wonders and about 185 famous places on every continent, including Antarctica. Each has a
  kind (24 are natural: Uluru, Victoria Falls...). `tools/build_landmarks.py` writes `data/landmarks.json` (70 KB)
  with each place's position, country, short description and built year from Wikipedia and Wikidata. **190 have a
  photo with a free licence** (`data/landmarks/<id>.webp`, 480 px, 4.9 MB, each with its credit and licence; loaded
  only when shown, not at install). The 8 without one have no free photo on Commons.

- **E11:** CACHE v104, manifest, full tests (3,753 passed; perf startup failing as on main).
- **E9 Empire facts:** `tools/empires_facts.py`, **43 featured empires** from Akkad to the Empire of Japan (the
  planned 40 plus the Comanche, Benin and Kongo): their own name in their own script, years, capitals by period,
  largest extent and when, government, languages, religion, how each rose and fell, what came after. Rome, the
  Mongols and the British Empire are marked for the first stories. `tools/build_empires.py` -> `data/empires.json`
  (20 KB) links each to its shapes on the time machine's map (every name found; the Comanche and Benin aren't in
  Cliopatria, so they're card-only). **Already in the app:** a tap on a featured empire in the time machine shows
  them (capital that year, government, languages, religion, how it rose and fell, what came after).

- **E8 Wars list (partial: 123 of the ~300 planned):** `tools/wars_extra.py`, 123 wars from the Egyptian–Hittite war
  (1285 BC) to today, each with its sides (every member's years: Italy joined the First World War in 1915, Russia
  left in 1917), winner, treaty, deaths as a range, region, why it started and what changed, plain facts only.
  `tools/build_wars.py` -> `data/wars.json` (71 KB) checks the list and links **131 of the 214 H2 battles** to their
  war (by the battle's "part of" name within the war's years); it prints the 72 battle "part of" names still without
  a war in the list, which is a ready-made list of wars to add next. **Five wars are marked ongoing, as of December
  2026:** the Russo-Ukrainian War, the Yemeni, Myanmar and Sudanese civil wars, and the Gaza war. The four
  featured ones are complete: the Mongol conquests, the Napoleonic Wars and both world wars (the Roman and British
  empire stories are empire stories, E9). Not in the app yet (data only).

- **E7 The time machine (prototype):** More games › History › **Time machine** (marked New). The world map (globe
  or flat) with the states and empires of any year from 3000 BC to 2024 drawn over it from Cliopatria, clipped to the
  map's own coastline, names on the ones big enough on screen. The bar: the year (tap it to type "1066" or "44 BC"),
  the era and how many states, an uneven slider (antiquity short, recent centuries long), ‹ › to the previous or next
  of the 506 years the map changes, Play (by era: 100 years a second in antiquity down to 2 a second after 1900) with
  1×/3×/10×, **Today's borders** (dotted, on top) and Leave. A tap on a state opens its card: name, years, area that
  year, area at its largest (and when), the empire it belonged to, its Wikipedia article name. **Colours:** each
  state keeps one colour all its life; colonies and vassals take their empire's hue, lighter (the British Empire
  pink, France and its colonies blue, Rome purple, the Ottomans green, the Mongols gold). Builder
  `tools/build_history_map.py` -> `data/history/index.json` (229 KB: 1,594 polities, the change years) and 12 era
  files (31 MB raw, about 7.5 MB gzipped as GitHub Pages serves them; each loaded only when the slider reaches it and
  cached once seen, not at install). New test suite `timemachine` (12 checks: every era has states, a tap on Rome
  in AD 117 gives the Roman Empire, ‹ ›, typed years, the slider's scale, Leave). Screenshots of 117 and 1914 checked.

- **E5 Lakes (F1), the first World features game:** More games now has a **World features** column with **Lakes**
  (marked New). Find the lake or Name the lakes (Sporcle-style: tap any lake and type), sets The Great Lakes (5,
  played on North America's map), African Great Lakes (7, Africa's map), 50 largest, 20 deepest, Salt lakes,
  Reservoirs, All lakes (62 natural), with a region choice for the bigger sets. 72 lakes with hand-written facts
  (`tools/lakes_facts.py`; area, deepest point, countries, rivers in and out, one fact), shapes from Natural Earth
  1:10m (`tools/build_lakes_game.py` -> `data/lakes-game.json`, 263 KB, in the offline cache). Lakes are drawn in a
  water blue over grey countries; small ones get the adaptive circles. After a game, a tap on a lake opens its card.
  Names without "Lake" count ("Malawi", "Great Bear"), and other names (Lake Nyasa, Lake Rudolf, Lac Léman). New test
  suite `lakes` (in the quick set): every set, a whole 62-lake Find game tapped lake by lake (62/62), the card, names.

- **E4 Map sources compared:** https://claude.ai/artifact/1FLuSxoJdznZCWZNVkCCzb (five test views; script
  `tools/compare_history_sources.py <downloads> <outdir>`). **Recommendation: Cliopatria is the main map** (CC BY;
  the most accurate states; each shape has its own years; "relation" rows group colonies and vassals under their
  empire). **historical-basemaps is a faint second layer** (GPL) for the peoples and cultures Cliopatria leaves blank
  (the Americas in 1500, much of Africa) and for named colonies (the Scramble for Africa). **CShapes is for the
  normal build only**, 1886–2019, with its anachronistic colony names replaced. **Size:** Cliopatria in 500-year era
  files, simplified to 0.02° and rounded to 0.01°, is 51 MB raw and 13.9 MB gzipped; most of that is repeated
  outlines (a whole shape is stored again at every change). Shared arcs plus geopack are needed to reach the
  10 MB target.
- **E3 Sources and the commercial switch:** `tools/sources.py` lists 30 sources (old and new) with licence, tag
  (`free`, `nc`, or `ref` = reference only, never shipped), credit and link. New builders call `commercial_flag()`,
  `usable(key, commercial)` and `record(path, keys)` (which writes `data/sources.json`). The tests' file checks now
  check the list, the record, and that the switch filters (CShapes out of a commercial build, COW out of every build).
  `python tools/sources.py --check-commercial` checks a commercial build.

## Decisions to check

- **Landmarks:** the Western Wall and the Dome of the Rock are listed as Israel\* with a note that the Old City's
  status is disputed (decided 2026-12-12). Built years come from Wikidata and are patchy
  (it gives the Kaaba 680), so check them before a game shows them. Some places in the list are big areas (the
  Great Barrier Reef, the Galápagos), which the find game will need to treat like the big-area battles.

- **Empire own names:** some are in scripts the app's fonts don't have yet (cuneiform for Akkad and Assyria, Old
  Persian, Parthian, Mongolian, Ge'ez, Khmer): they'll show as boxes until `tools/build_fonts.py` gets those Noto
  subsets. Nothing was added to the fonts tonight.

- **Wars:** 57 of the 123 are marked `check` (mostly death tolls, where histories disagree widely). The **Gaza
  war** is marked ongoing with no death toll: the October 2025 ceasefire and what followed need checking against the
  news before the card ships. The **Syrian civil war** ends in December 2024 (the fall of Assad), won by "side a"
  (the opposition), which is a simplification of a war with many sides. Genocides and atrocities appear only as a
  line in "what changed" (the Holocaust, Srebrenica), per the default in rule 4b.

- **Time machine:** Cliopatria only for now (no historical-basemaps peoples layer, no CShapes yet: the Americas before
  1500 are mostly empty). It starts at 1914. It uses Learning mode's world map with country borders off. The coarse
  shapes (10 km) are clipped to the app's land when drawn, so coasts stay sharp. Shapes are drawn with d3's path each
  frame, not the faster globe pipeline (MapView.globePath): fine on this machine, to check on the phone while the
  globe spins.
- **Time machine size:** done the next day (2026-12-12): shared border arcs cut the files from 31 MB to 6.5 MB raw
  (1.16 MB compressed, was about 7.5 MB); see Empires_and_wars.md, T1.

- **Lakes:** the Caspian Sea is in (largest lake, salt). Reservoirs are their own set only (not in "All lakes" or the
  50 largest). The Aral Sea is one answer (its north and south parts together). Lake Eyre's figures are for when it's
  full. The Great Lakes and African Great Lakes have no region choice (they're played on their continent's map).
  Name the lakes is the tap-any-and-type game; the 4-choices option is left for later. Lake figures marked
  `check: True` in `tools/lakes_facts.py` (14, mostly lakes that change size: Urmia, Chad, Aral, Tonlé Sap, Poyang...)
  need a second look.
- **Dataset key `lakes`:** the first try used `lk`, which is Sri Lanka's map; the lakes game loaded Sri Lanka's
  provinces. Renamed. (The airport and lakes games now share `isWorldSet()`; `isAirports()` means only the airports.)

- **A third tag, `ref` (reference only):** Correlates of War's terms forbid commercial use *and* passing the data to
  anyone without the COW director's written permission, so it can't ship even in the non-commercial build. Brecke's
  catalog states no licence. Both are used only to check hand-written war facts; nothing from them goes in the app.
  The alternative was asking COW for permission (possible later, for the non-commercial build).

## Waiting for data

- **Wikidata's wars and historical states** (`python tools/fetch_history_wikidata.py all`): the Wikidata Query
  Service answered every try with "429 Too Many Requests" and asked us to wait 1,000 s each time, and the script
  gave up after four tries (over an hour). Nothing depends on it yet: it's for adding more wars and checking
  the states' start and end years. Run it again another day. (The landmarks used Wikipedia's and Wikidata's
  ordinary APIs instead, which worked.)
- **Wars:** 123 of the ~300 planned. The 72 battle "part of" names that `build_wars.py` prints are the next ones to add.
- **E10 Countries of 1914 / 1938 / 1960:** not started (see its note in EVENING.md).

## Problems

- **Tests: port 8790 is taken** by another session's test server for the main folder (it was left running), so this
  run's tests used `--port 8795`. With the default port, every page reported to the other server and timed out.
- **Perf startup** fails (1,057–1,246 ms against 781) with and without tonight's changes: the machine, not the code.

## Licences and sources

| Source | Folder | Size | Licence (link) | Tag |
| --- | --- | --- | --- | --- |
| Cliopatria v(main, Nov 2026), 14K rows, 3400 BC–2024 | hist2/cliopatria.geojson (177 MB; zip 47 MB) | 177 MB | CC BY 4.0 ([LICENSE.md](https://github.com/Seshat-Global-History-Databank/cliopatria/blob/main/LICENSE.md)) | free |
| historical-basemaps (aourednik), 59 snapshots 123,000 BC–2012 + places | hist2/basemaps/ | 80 MB | GPL-3.0 ([repo licence](https://github.com/aourednik/historical-basemaps)) | free |
| CShapes 2.0 (ETH ICR), 1886–2019 | hist2/CShapes-2.0.geojson | 26 MB | CC BY-NC-SA 4.0 ([icr.ethz.ch/data/cshapes](https://icr.ethz.ch/data/cshapes/)) | nc |
| Correlates of War: inter-, intra-, extra-, non-state wars, dyadic | wars/*.csv, *.zip | 1.3 MB | **No commercial use and no redistribution without the COW director's written permission** ([correlatesofwar.org/data-sets](https://correlatesofwar.org/data-sets/)) | nc, **reference only: never shipped, used only to check hand-written facts** |
| UCDP/PRIO Armed Conflict, Dyadic, Battle-related deaths, Non-state, v26.1 (1946–2025) | wars/*_v26_1.csv | 3 MB | CC BY 4.0, cite the publications ([ucdp.uu.se/downloads](https://ucdp.uu.se/downloads/)) | free |
| Brecke Conflict Catalog (1400–2000) + pre-1400 Europe | wars/Conflict-Catalog-18-vars.xlsx, Brecke-Pre-1400-*.xlsx | 0.4 MB | no licence stated (notes PDF has none) | nc, reference only |
| Our World in Data, long-run population (HYDE 3.3, Gapminder, UN WPP 2024), 10,000 BC–2023 | wars/owid_population.csv | 1.6 MB | CC BY 4.0 (OWID) | free |
| Natural Earth 1:10m lakes (+ Europe, N. America supplements), rivers and lake centrelines (+ supplements), geography regions (polys, points, elevation points), minor islands, geographic lines | features/ne_10m_* | 12 MB zipped | public domain ([naturalearthdata.com](https://www.naturalearthdata.com/about/terms-of-use/)) | free |
