# Evening run review (2026-12-11)

The summary goes here at the end of the run (jobs/EVENING.md, item E11).

## Done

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

- **A third tag, `ref` (reference only):** Correlates of War's terms forbid commercial use *and* passing the data to
  anyone without the COW director's written permission, so it can't ship even in the non-commercial build. Brecke's
  catalog states no licence. Both are used only to check hand-written war facts; nothing from them goes in the app.
  The alternative was asking COW for permission (possible later, for the non-commercial build).

## Waiting for data

## Problems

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
