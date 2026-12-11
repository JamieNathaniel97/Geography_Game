# Evening run review (2026-12-11)

The summary goes here at the end of the run (jobs/EVENING.md, item E11).

## Done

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
