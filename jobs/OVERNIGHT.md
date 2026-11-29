# Overnight run (from the night of 2026-11-29)

Start with `/loop work through jobs/OVERNIGHT.md`. Work down the queue in order; each country ends with its tests
passing, its own commit on the `overnight` branch, the preview updated and its entry in
[OVERNIGHT_REVIEW.md](OVERNIGHT_REVIEW.md). When the queue is done (or nothing more can be done without the user), do
the last item (the full test run), write the review's summary and stop the loop. Whatever isn't finished stays queued
for the next night: the next run carries on from the first unticked item.

(The earlier run, the night of 2026-11-18, and its review are in git history.)

## Rules (decided by the user, 2026-11-29)

1. **The user's go-ahead for this queue:** the batch files below (overnight_v5 to v12) say "don't start until the user
   says so" and "don't commit": this list is that go-ahead, and the commits are as in rule 2.
2. **One commit per country, on the `overnight` branch, never pushed.** Before the first build: `git checkout main`,
   check `git status` is clean, then `git checkout -b overnight` (if the branch already exists from an earlier night,
   check it out and carry on on it). Each country's commit holds everything for that country (its facts file, data,
   flags, app rows, styles, tests, the job file's updates, the regenerated manifest), made only once its tests pass.
   **Don't push, don't merge, don't touch `main` or the `earth-stage2` branch** (Earth mode's parked stage 2), and
   don't pull: another session may push plans; note any new remote commits in the review, without merging them.
3. **Keep the preview updated:** after each country, `python tools/make_preview.py <scratchpad>/preview` and republish
   the preview artifact (https://claude.ai/artifact/FozfGxc5xd1StWG7MZaAnf) with the page and that country's new
   files (its data files, merged detail tiles and flags): **at most 255 files a publish**, so send only what's new or
   changed (the relief tiles and media clips don't change). A publish that times out (408): retry once with fewer files.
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
   its name, so the next one starts clean) and move on. A perf timing that fails once while other work runs: run the
   perf suite again on its own before counting it.
7. **Since the last overnight run** (2026-11-28/29): map files are written with their coordinates packed (the
   builders use `tools/geopack.py`: `geopack.dumps`, and `geopack.load` to read one back); after any change to a file
   the app caches, run `python tools/make_manifest.py` (the files test fails while it's stale); the fonts are in
   fonts/ (Barlow; a new script's Noto subset needs its line in fonts/OFL-Noto.txt, see tools/build_fonts.py); the
   menus' Start buttons stay at the bottom and a panel's scroll arrow shows by itself. Don't bump `CACHE` per country:
   once, in the last item.
8. **Stay in scope:** only the queue below. Not tonight: timelines (after all the countries: jobs/README.md), Earth
   mode, the History and airport games, the other future ideas.
9. Housekeeping: kill only headless Chrome processes (`--headless` in the command line) and the test servers you
   start; temporary bench files (`_bench*`, `_shot*`) go when done.

## Queue

Each batch file has the countries, their decisions, their card facts (approved by the user) and the download log. Tick
a country here when its commit is made (or mark it "stashed: see the review").

1. [overnight_v5.md](overnight_v5.md): [ ] Norway, [ ] Denmark, [ ] Finland, [ ] Iceland, [x] Estonia, [ ] Latvia, [x] Lithuania
2. [overnight_v6.md](overnight_v6.md): [ ] Greece, [ ] Turkey, [ ] Ukraine, [ ] Romania, [ ] Hungary
3. [overnight_v7.md](overnight_v7.md): [ ] Vietnam, [ ] Thailand, [ ] the Philippines, [ ] Indonesia, [ ] Pakistan
4. [overnight_v8.md](overnight_v8.md): [ ] Morocco, [ ] Kenya, [ ] Ethiopia, [ ] Saudi Arabia, [ ] Iran
5. [overnight_v9.md](overnight_v9.md): [ ] Croatia, [ ] Serbia, [ ] Bulgaria, [ ] Slovakia, [ ] Slovenia
6. [overnight_v10.md](overnight_v10.md): [ ] Venezuela, [ ] Ecuador, [ ] Bolivia, [ ] Uruguay, [ ] Cuba
7. [overnight_v11.md](overnight_v11.md): [ ] Bangladesh, [ ] Sri Lanka, [ ] Nepal, [ ] Kazakhstan, [ ] Uzbekistan
8. [overnight_v12.md](overnight_v12.md): [ ] Algeria, [ ] Tunisia, [ ] Ghana, [ ] Tanzania, [ ] DR Congo
9. **At the end of the night** (whether the queue is finished or not): bump `CACHE` in sw.js once, run
   `python tools/make_manifest.py`, commit that on `overnight`; then `python tests/run.py --full` and put its summary
   (passes, fails, anything flaky) at the top of the review.

After each country: its commit, its entry in the review, the batch file updated (what's built, decisions to check),
the preview republished; then the next country.
