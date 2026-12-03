# Overnight run (from the next night after 2026-12-02)

Start with `/loop work through jobs/OVERNIGHT.md`. Work down the queue in order; each country ends with its tests
passing, its own commit on the `overnight2` branch, the preview updated and its entry in
[OVERNIGHT_REVIEW.md](OVERNIGHT_REVIEW.md). When the queue is done (or nothing more can be done without the user), do
the last item (the full test run), write the review's summary and stop the loop. Whatever isn't finished stays queued
for the next night: the next run carries on from the first unticked item.

(The run of the night of 2026-11-29, batches v5 to v8, is merged and live (e2ab04d); it and its review are in git
history. The user chose on 2026-12-02 to run all of v9 to v12, over as many nights as it takes.)

## Rules (decided by the user, 2026-11-29; updated 2026-12-02)

1. **The user's go-ahead for this queue:** the batch files below (overnight_v9 to v12) say "don't start until the user
   says so" and "don't commit": this list is that go-ahead, and the commits are as in rule 2.
2. **One commit per country, on the `overnight2` branch, never pushed.** Before the first build: `git checkout main`,
   check `git status` is clean, then `git checkout -b overnight2` (if it already exists from an earlier night, check it
   out and carry on on it). The old `overnight` branch is already merged: leave it alone. Each country's commit holds
   everything for that country (its facts file, data, flags, app rows, styles, tests, the job file's updates, the
   regenerated manifest), made only once its tests pass.
   **Don't push, don't merge, don't touch `main` or the Earth branches** (`earth-stage2` to `earth-stage5`, `earth-smooth`;
   `earth-stage5` is work in progress), and don't pull: another session may push plans; note any new remote commits in
   the review, without merging them.
3. **Keep the preview updated:** after each country, `python tools/make_preview.py <scratchpad>/preview2` and republish
   the preview artifact (https://claude.ai/artifact/FozfGxc5xd1StWG7MZaAnf) with the page and that country's new
   files (its data files, merged detail tiles): **at most 255 files a publish**, so send only what's new or changed.
   A publish that times out (408): retry once with fewer files. **Room in the preview (checked 2026-12-02):** it holds
   487 of its 511 files and the page is 13.9 of its 16 MB (the flags are inside the page). So, before the first
   country: (a) remove from the preview only (pass `null`) the detail tiles (`data/<code>-detail/`) of the 22 maps of
   v5 to v8 (about 130 files; the user agreed to the same for the earlier maps on 2026-11-29) and, if more room is
   needed later, the terrain showcase tiles (`data/relief/43200/`, 26) and the drain tiles (`data/earth/drain/1/`, 13);
   the app itself keeps them all; (b) if the page passes 15 MB, shrink the preview's flags from 320 to 240 px wide in
   `tools/make_preview.py` (preview only) and say so in the review. Add each new map's two data files to
   make_preview.py's copy list (and its detail tiles, as the earlier ones).
4. **Make judgement calls.** When a plan doesn't answer something, choose what fits the app and the existing countries
   best, carry on, and record the choice in that batch file's "Decisions to check" and in the review, with what the
   alternative was.
5. **Missing data doesn't stop a build.** Build everything that has its data; leave the missing part ready to drop in
   (the code path written, the part sitting out the affected game), and list it under "Waiting for data" in the review
   and in the batch file.
6. **Tests are the bar.** Each build follows the checklist in [build_countries.md](build_countries.md) and the batch
   file. After each country: `python tests/run.py` (the quick set) and `python tests/run.py --maps <code>` (that map's
   page in the `maps` suite: add the country to it as the earlier ones are). If a test can't be made to pass with
   reasonable effort, record it under "Problems" in the review, leave that country uncommitted (`git stash` it under
   its name, so the next one starts clean) and move on. **The perf suite fails on main too on this machine (since
   2026-12-01):** compare a perf failure with main's (`git stash`, run, `git stash pop`, or a worktree) and count it only
   if the new map makes it worse.
7. **Since the last overnight run** (2026-11-29): map files are written with their coordinates packed (the builders
   use `tools/geopack.py`); after any change to a file the app caches, run `python tools/make_manifest.py` (the files
   test fails while it's stale); the fonts are in fonts/ (a new script's Noto subset needs its line in
   fonts/OFL-Noto.txt, see tools/build_fonts.py; rebuilding rewrites every woff: `git checkout` the unchanged ones). The
   terrain and Earth pictures are drawn with WebGL (js/glraster.js) and the heavy loading waits for the splash
   (`GG.afterSplash`): nothing a country map needs, but don't load country data during the splash either. Don't bump
   `CACHE` per country: once, in the last item (to `gaia-quest-v92`, or one above whatever main has then).
8. **Stay in scope:** only the queue below. Not tonight: timelines (after all the countries: jobs/README.md), Earth
   mode, the History and airport games, batches v13 to v16 (still being planned), the other future ideas.
9. Housekeeping: kill only headless Chrome processes (`--headless` in the command line) and the test servers you
   start; temporary bench files (`_bench*`, `_shot*`) go when done.

## Queue

Each batch file has the countries, their decisions, their card facts (approved by the user) and the download log. Tick
a country here when its commit is made (or mark it "stashed: see the review").

(Done on the night of 2026-11-29: v5 to v8, 22 countries.)

1. [overnight_v9.md](overnight_v9.md): [x] Croatia, [x] Serbia, [x] Bulgaria, [x] Slovakia, [x] Slovenia
2. [overnight_v10.md](overnight_v10.md): [x] Venezuela, [x] Ecuador, [x] Bolivia, [x] Uruguay, [x] Cuba
3. [overnight_v11.md](overnight_v11.md): [x] Bangladesh, [x] Sri Lanka, [x] Nepal, [ ] Kazakhstan, [x] Uzbekistan
4. [overnight_v12.md](overnight_v12.md): [ ] Algeria, [ ] Tunisia, [ ] Ghana, [ ] Tanzania, [ ] DR Congo
5. **At the end of the night** (whether the queue is finished or not): bump `CACHE` in sw.js once, run
   `python tools/make_manifest.py`, commit that on `overnight2`; then `python tests/run.py --full` and put its summary
   (passes, fails, anything flaky) at the top of the review.

After each country: its commit, its entry in the review, the batch file updated (what's built, decisions to check),
the preview republished; then the next country.
