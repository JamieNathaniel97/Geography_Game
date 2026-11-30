# Overnight run: Earth mode, stage 4 (from the night of 2026-11-29)

Start with `/loop work through jobs/STAGE4_OVERNIGHT.md`. Build the parts in the queue's order; each part ends with its
tests passing, its own commit on the `earth-stage4` branch, the preview updated and its entry in
[STAGE4_REVIEW.md](STAGE4_REVIEW.md). When the queue is done (or nothing more can be done without the user), do the last
item, write the review's summary at the top and stop the loop. Whatever isn't finished stays queued for the next night.

The plan for stage 4 is in [geoscience.md](geoscience.md) ("Stage 4: the ocean floor and the water"); this file is the
go-ahead and the rules. Stage 3's layers, code and tools (js/earth.js, tools/build_earth3.py) are the model to follow.

## Rules (decided by the user, 2026-11-29)

1. **The go-ahead:** the user asked for all of stage 4 in one overnight run. Build it, commit each part as in rule 2.
2. **One commit per part, on the `earth-stage4` branch (made from `main` after the v89 release), never pushed.** Don't
   push, don't merge, don't touch `main`; don't pull (note new remote commits in the review without merging them).
3. **Keep the preview updated:** after each part, `python tools/make_preview.py <scratchpad>/preview2` and republish
   https://claude.ai/artifact/FozfGxc5xd1StWG7MZaAnf with the page plus that part's new or changed data files passed in
   `files` (at most 255 files a publish; the artifact holds at most 512 files in all, so tile sets for the preview
   should be merged into a few files or a coarse subset: the repo keeps the full set). A 408 timeout: retry once.
4. **Make judgement calls.** When the plan doesn't answer something, choose what fits the app and stage 3 best, carry
   on, and record it in the review's "Decisions to check" with the alternative.
5. **Missing or unusable data doesn't stop the run:** build what has its data, leave the rest ready to drop in, and list
   it under "Waiting for data" in the review.
6. **Licences:** use public-domain, CC0 or CC BY data (credit it in the Layers panel and the card, as stage 3 does).
   Avoid share-alike, non-commercial or unclear terms: skip that source, look for another, and note it in the review.
   (The user approved the GPL-3.0 Hasterok data for the shelves only.)
7. **Python packages:** the user allowed installing what the build tools need (e.g. `pip install h5py netCDF4 rasterio`)
   for this machine; list what was installed in the review.
8. **Disk:** downloads and working files may use up to about 15 GB (in tools/downloads/, git-ignored). The app's own
   new data should stay reasonable for a phone (aim for under about 20 MB in all for stage 4, cached for offline use
   only if it's under about 10 MB; otherwise the finer tiles load when needed): the user will help whittle it down
   later, so note each file's size in the review.
9. **The user's style choices so far** (stage 3 reviews): simple colour scales with few colours, smooth gradients rather
   than coarse bands, no gaps that look odd, each layer distinct from the others (merge ones that feel alike), and the
   cards in plain English with the source credited. Hand-written facts in my own words (no share-alike text).
10. **Tests are the bar:** after each part `python tests/run.py` (the quick set, with the Earth suite extended for the
    part: a tap that opens its card, the layer drawing on the globe and the flat map). Screenshots at phone width, light
    and dark (scratchpad cap/cap_ui2.py with a ui_*.js). A perf timing that fails once: rerun the perf suite alone.
11. **Manifest and cache:** after changing any cached file, `python tools/make_manifest.py`. Don't bump `CACHE` per
    part: once, in the last item (to v90).
12. **Stay in scope:** only stage 4. Not tonight: the parked improvement ideas (geoscience.md), Earth stage 5, the
    country batches v9-v12, the other games.
13. Housekeeping: kill only headless Chrome processes (`--headless`) and the test servers you start.

## Queue

Tick each part when its commit is made (or mark it "waiting: see the review").

1. [x] **Climate zones:** the Köppen-Geiger map (Beck et al. 2018 or its 2023 update, CC BY 4.0), simplified to its
   main zones, as a coloured image like the seafloor age (smooth, few colours: group by the main letters A-E with
   shades), with a card per zone (its code, meaning, typical places). Its own layer.
2. [x] **Rivers and basins:** (rivers built; basins waiting: see the review) Natural Earth rivers (public domain), named, the big ones labelled; the great drainage
   basins (HydroBASINS if its licence is CC BY or similar, otherwise another source or Natural Earth-derived), coloured
   by the ocean they drain to; cards: length, discharge, basin area, the sea it reaches.
3. [x] **Drain the ocean:** a global depth grid (GEBCO or NOAA ETOPO 2022; check the licence) as shaded, depth-tinted
   relief tiles (a coarse world level plus finer ones for zooming, like the terrain relief and the country detail
   tiles), drawn on the globe and the flat map; a "Drain the ocean" switch that fades the water away over a couple of
   seconds; taps give the depth there and the named feature (from the existing ridges and trenches, seas). The ridges
   and trenches then show by themselves (geoscience.md's improvement idea 4: make the lines thinner guides while the
   relief is on).
4. [x] **Sea-level slider:** from the same grid: the coast at any level from -130 m (the ice age) to +70 m (all the ice
   melted), drawn as the land growing or flooding, with a slider (and marks for -120 m, today, +70 m) and a card for the
   level (what's flooded or what appears: Doggerland, the Bering land bridge, Sundaland).
5. [x] **Glaciers and the ice age:** (ice-age sheets drawn by hand: see the review) today's glaciers and ice sheets (Natural Earth, public domain); an "ice age" view:
   the Last Glacial Maximum's ice sheets (published reconstructions: check licences; Dalton et al. 2020 for North
   America, DATED for Eurasia, or another open set) with the sea at -120 m (the slider's level), and cards (the ice
   sheet, how thick, when it melted; the land bridges).
6. [ ] **Last:** the full test run (`python tests/run.py --full`), bump `CACHE` to v90 and regenerate the manifest, commit,
   write the summary at the top of STAGE4_REVIEW.md (what was built, decisions to check, waiting for data, problems,
   packages installed, data sizes), update geoscience.md's stage 4 section, and stop the loop.
