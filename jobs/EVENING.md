# Evening run, 2026-12-11: world features + empires and wars, groundwork

Start with `/loop work through jobs/EVENING.md`. Work down the queue in order and tick each item when it's done.
Each item ends with its own commit on the `evening1` branch (never pushed) and its entry in
[EVENING_REVIEW.md](EVENING_REVIEW.md). When the queue is done, or nothing more can be done without the user, do the
last item (full tests and the review's summary), then stop the loop. Anything unfinished stays queued for the next
run, which carries on from the first unticked item.

The plans are in [World_features_games.md](../World_features_games.md) and [Empires_and_wars.md](../Empires_and_wars.md)
(see their "Decided" sections).

## Rules (the user, 2026-12-11, plus the earlier overnight rules)

1. **This list is the user's go-ahead** to download, build and commit on `evening1`. **Don't push or merge, and don't
   touch `main`'s working tree.** Main currently holds about 53 uncommitted changed files from another session
   (island ovals, facts edits). Leave them alone. So the run works in a **separate git worktree**:
   `git worktree add ../Geography_Game-evening -b evening1 main`. Copy the two plan files, this file and the review
   file into it, and commit them as the first commit. Don't pull.
2. **Disk first.** Before any download, check the free space on C:. Don't start item E1 with less than **8 GB free**
   (the user allowed about 15 GB for downloads). If space runs short, stop downloading, write it in the review and do
   the items that don't need new data. Delete only your own temporary files.
3. **Licences: plan for both commercial and non-commercial use** (decided 2026-12-11). Tag every source `free`
   (public domain, CC0, CC BY, OGL, GPL) or `nc` (non-commercial). Use `nc` data only where a `free` fallback is also
   built. Record every licence with the exact link it was read from. If a licence can't be confirmed, treat it as
   `nc` and say so.
4. **Make judgement calls.** When a plan doesn't answer something, choose what fits the app best and carry on. Record
   each choice under "Decisions to check" in the review, with what the alternative was. Defaults for the two
   questions still open: (a) the first featured stories are **Rome, the Mongols, the British Empire, the Napoleonic
   Wars, the First and Second World Wars**; (b) **death tolls show as ranges on the war cards**. Genocides and the
   slave trade don't get stories of their own yet; that waits for the user.
5. **Missing data doesn't stop the run.** Build what has data, leave the code path ready, and list the rest under
   "Waiting for data".
6. **Tests are the bar.** After each app change: `python tests/run.py` (the quick set). Before committing a cached-file
   change: `python tools/make_manifest.py`. The perf suite also fails on main on this machine, so count a perf failure
   only if it's worse than main's. Don't bump `CACHE` per item: do it once, in the last item, to one above main's
   (main is `gaia-quest-v103`, so `v104`).
7. **Facts written by hand** (wars, empires, lakes, landmarks) must be checked against at least one source (Wikidata,
   COW, UCDP, Wikipedia). Anything uncertain gets `"check": true` and goes in the review. Write plain facts with no
   adjectives. Write death tolls as ranges with their source. Mark wars still being fought as `"ongoing": true`, with no
   end year and no winner, and date them ("as of December 2026").
8. **Stay in scope:** only the queue below. No country maps, no Earth mode, no v26–v33 decisions (saved for later by
   the user).
9. **Housekeeping:** kill only headless Chrome processes (`--headless` in the command line) and test servers you
   started. Remove temporary bench and shot files when done. Downloads go in `tools/downloads/` of the **main**
   folder (git-ignored, shared), in new folders `hist2/`, `wars/` and `features/`.

## Queue

- [x] **E0 Setup:** check the disk (rule 2), create the worktree and branch (rule 1), and write the first commit.
- [ ] **E1 Downloads, empires and wars**, saved in `hist2/` and `wars/`, each with a line in the review (size,
      licence, tag, link):
  - **Cliopatria** (Seshat, 2025): the polity shapes with their years. Confirm its licence.
  - The rest of the **historical-basemaps** snapshots (aourednik, GPL-3.0), 3000 BC to 2010. 22 are already in
    `tools/downloads/hist/`.
  - **CShapes 2.0** (1886–2019, `nc`).
  - **Correlates of War**: the inter-state, intra-state, extra-state and non-state war datasets.
  - **UCDP/PRIO Armed Conflict** and **UCDP battle-related deaths** (CC BY 4.0). Not GED: it's too big.
  - Brecke's **Conflict Catalog** (check its terms).
  - Our World in Data **long-run population** (CC BY).
  - Wikidata (CC0): every war with its start and end, participants, "part of" and location; empires and historical
    countries with their start and end years, capitals and successors (WDQS, paced; use the API if it's rate-limited,
    as `tools/people_towns.py` does).
- [ ] **E2 Downloads, world features**, saved in `features/`: Natural Earth 1:10m lakes, rivers and lake centrelines,
      geography regions (polygons and elevation points), and minor islands (all public domain). From Wikidata: peaks
      (Seven Summits, 8,000 m peaks, the highest point of each country), and landmarks (below, E6).
- [x] **E3 Sources and the commercial switch:** write `tools/sources.py`, a list of every data source in the app (old
      and new) with its licence, tag, credit line and link. Add a `--commercial` option to the new builders, which
      leaves out `nc` sources. Add a test that a commercial build holds no `nc` data and that every source has a
      credit. Don't change the existing builders, except to list their sources.
- [x] **E4 Compare the map sources:** draw Europe 1648, Africa 1914, the Americas 1500, Asia 1250 and the world in 117
      from Cliopatria, historical-basemaps and CShapes (1914 only), side by side. Measure the sizes once simplified and
      packed into era files. Publish the comparison as a private artifact page for the user to look at, and recommend
      a main source in the review.
- [x] **E5 Lakes (F1), the first new game:** write `tools/lakes_facts.py` (area, max depth, countries, rivers in and
      out, one fact, for every lake in the sets) and `tools/build_lakes_game.py`, which writes `data/lakes-game.json`
      (shapes from Natural Earth 1:10m, packed). Sets: the Great Lakes, the African Great Lakes, the 50 largest, the
      deepest, salt lakes and lakes by continent. Add a "World features" group in More games, with Find the lake and
      Name the lake (4 choices or typing, as in the History games), adaptive rings on small lakes, and a lake card in
      review. The Caspian is in (as Natural Earth has it). Reservoirs are in their own set, "Reservoirs", left out of
      the others (decision to check). Tap test 100% on every set. Commit.
- [x] **E6 Landmarks data (F7):** write `tools/landmarks_extra.py` (about 150 hand-picked landmarks spread across
      every continent, plus the Ancient and New Seven Wonders) and `tools/build_landmarks.py`, which writes
      `data/landmarks.json` (position, country, kind, year built, one fact, from Wikidata). Add photos with
      `--images` (a free licence checked file by file, 480 px WebP, credit kept, the same as the people portraits)
      into `data/landmarks/`. Data only, no game yet. Commit.
- [x] **E7 The time machine prototype (T1):** write `tools/build_history_map.py`, which takes the chosen main source
      and writes era files (`data/history/<from>_<to>.json`, packed), plus `data/history/polities.json` (each
      polity's name, years and a colour that lasts its whole life; colonies and vassals get a lighter shade). Add the
      screen in the app (History → Time machine): the uneven slider from 3000 BC to today with era labels, ‹ › to the
      next change, Play with speeds, typing a year, the ghost of today's borders, and a basic polity card (name, years,
      area at that year). Tests: the slider loads every era, and taps hit the right polity. Commit.
- [x] **E8 Wars list (T3 data):** write `tools/wars_extra.py`, about 300 wars from 3000 BC to today. Each war has its
      sides (with each member's join and leave years), winner, treaty, deaths as a range with its source, links to the
      H2 battles and H1 people, and `ongoing` where it's still being fought. Start from COW, UCDP and Wikidata, and
      check by hand. Then write `tools/build_wars.py`, which writes `data/wars.json`. Featured wars first (rule 4a).
      Commit.
- [x] **E9 Empire facts (T2 data):** write `tools/empires_facts.py` for the 40 featured empires (names in their own
      script, capitals by period, peak area and year, how they rose, how they fell, successors, government,
      languages, religion). Link each one to its polities in `polities.json`. Commit.
- [ ] **E10 If time is left** (left queued 2026-12-11: Cliopatria draws colonies as states of their own, such as
      "French Africa" and "British Raj", so a fair list of 1914's countries needs a hand-checked list of the
      sovereign states and their accepted names first): Countries of 1914, 1938 and 1960 (T5f): the Find and Name countries games on those
      years' maps from E7's data. Otherwise leave it queued.
- [x] **E11 Last:** bump `CACHE` to v104, run `make_manifest.py` and `python tests/run.py --full`, and write the
      review's summary at the top of [EVENING_REVIEW.md](EVENING_REVIEW.md): what's built, decisions to check,
      waiting for data, problems, sizes and disk used. Remove the worktree's temporary files and stop the loop.
