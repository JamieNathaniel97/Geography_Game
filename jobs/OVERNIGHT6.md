# Overnight run 6 (queued 2026-12-18): timelines, new feature games, a fact-check of every card, a bug hunt

Start with `/loop work through jobs/OVERNIGHT6.md` (xhigh effort). Work down the queue in order and tick each item when
it's done (`[x]`, or `[~]` for partly done with a note). Each item ends with its own commit on the `overnight6` branch
(never pushed) and its entry in [OVERNIGHT6_REVIEW.md](OVERNIGHT6_REVIEW.md). This queue is far longer than one night
**on purpose**: keep going until the session ends. A later run carries on from the first unticked item. When the queue
is done, or nothing more can be done without the user, do **Z (the last item)** and stop the loop.

The catalogue of every timeline is [Timelines.md](../Timelines.md). The plans for the other parts are in
[World_features_games.md](../World_features_games.md) (F3, F8–F12) and [Empires_and_wars.md](../Empires_and_wars.md)
(T2 stories).

## Rules

1. **This list is the user's go-ahead** to fetch, build and commit on `overnight6`. **Don't push or merge, and don't
   touch `main`'s working tree.** It holds 42 uncommitted files from another session (`*-parts.json`, `*_facts.py`,
   `build_jp.py`): leave them alone. **Don't touch the `Geography_Game-align` worktree either** (branch `uxm`, the
   user's M+ prototype, uncommitted). Work in a new worktree:
   `git worktree add ../Geography_Game-overnight6 -b overnight6 main`. Write the review file and commit it as the
   first commit. Don't pull. Use `git.exe`. Write commit messages to a file and use `git commit -F`.
2. **Disk:** check the free space on C: first, and keep at least 8 GB free. Downloads go in the main folder's
   `tools/downloads/` (git-ignored, shared).
3. **Licences:** both commercial and non-commercial builds. Every new source goes in `tools/sources.py` with its tag
   (`free`, `nc` or `ref`). Wikipedia text is CC BY-SA, so take facts from it but write your own words. Wikidata is
   CC0. Cliopatria is CC BY (credited already). Correlates of War is reference only.
4. **Make judgement calls** where the plans are silent. Record each one under "Decisions to check" in the review, with
   the alternative.
5. **Facts:** follow Timelines.md "Shared rules" (checked sources, `"check": true` when unsure, plain words, death
   tolls as sourced ranges). **Disputed land:** follow the app's dispute rules, take no side in captions, and put every
   timeline that touches a dispute on the review's "sensitive: user check" list. **Historical flags and symbols are
   shown** for accuracy (the user, 2026-12-18), as Timelines.md describes: the flag in use at that year, dated, in
   context, on cards and in legends. Germany's §86a exemption covers historical and educational use; note it in
   CREDITS.md.
6. **Tests are the bar.** After each app change, run the quick set: `python tests/run.py --port 8795` (port 8790 may be
   held by another session). Add a suite for each new feature (`tests/suites/timelines.js`, `stories.js`,
   `features2.js`). Before committing a cached-file change, run `python tools/make_manifest.py`. The perf startup
   check fails on main on this machine too: count it only if it's worse than main's. Compare perf old vs new back to
   back, after a 1 s warm-up. Bump `CACHE` once, in Z, to one above main's (main is `gaia-quest-v111`, so `v112`).
7. **Lasting code rules** (from earlier runs): map files go through `tools/geopack.py` dumps and `GG.unpack` (always
   unpack a WHOLE file); draw on the globe through `MapView.globePath`, not `d3.geoPath`; any new projection style goes
   in mapview.js `STYLES`; Wikidata: WDQS is often rate-limited, so use `wbgetentities` paced at ≥1 s, as
   `tools/people_towns.py` does; Commons images paced at 2.5 s, honouring Retry-After. Bash heredocs mangle regex
   backslashes: put patches with backslashes in a Write-tool script file.
8. **Size:** the user's aim is to keep the app data small. Each timeline or story is under about 300 KB packed, loaded
   on demand, and not in the precache. Report the total added in Z.
9. **Stay in scope:** only this queue. No new country maps, no v26–v33 decisions (those wait for the user), no UX
   redesign (that waits for the user's M+ picks).
10. **Housekeeping:** kill only the headless Chrome processes (CommandLine contains `--headless`) and test servers you
    started, never the user's own Chrome. Remove temporary files when done.
11. **Commit often:** for the long items, commit after every 5 timelines, every 10 stories or every continent, so a
    stopped run keeps its work.

## Queue

### Setup

- [ ] **S0 Setup:** check the disk, create the worktree (rule 1), write [OVERNIGHT6_REVIEW.md](OVERNIGHT6_REVIEW.md)'s
      headings and commit it.

### Part 1: timelines (the user's priority: "as many country and empire timelines as possible")

- [ ] **T0 One timeline engine.** Replace the special cases (`TL_MAX`, `tlKind`, `setRuTimeline` in app.js) with a
      data-driven engine: `data/timelines/<id>.json` (packed) describing the kind (A parts / B land held / C story, see
      Timelines.md), its stops (year, what changes, caption, camera, markers) and its shapes. `js/timelines.js` holds
      the slider, ‹ ›, Play, the caption strip and the marker set. Port **US, Australia, Brazil and Russia** to it
      first and prove they look and behave the same (the same tests pass, plus before/after screenshots compared
      pixel by pixel at 5 years each). Kind B draws on the world map, cropped around the country. Kind C plays
      keyframes, with a camera that eases between views, captions and markers. The entry points are a "Timeline ›"
      button on the country's Learning card and on its own Learning map (only where a timeline exists), and "Play its
      story" on empire cards in the time machine. Tests in `tests/suites/timelines.js`: every timeline loads, every
      stop draws without errors, years only go up, every part id exists on its map, play reaches the end, and no
      frame is over 50 ms on the perf machine. Commit.
- [ ] **T1 Priority 1 country timelines:** Germany, Japan and Mexico, exactly as in Timelines.md (the user decided
      these on 2026-11-18: Germany East red / West blue; Japan's radiation symbol and white flag). Commit each.
- [ ] **T2 Priority 2 country timelines**, in the table's order (Canada, India, Nigeria, UK & Ireland, Italy, Spain,
      Poland, Greece, Turkey, Saudi Arabia, Argentina, Chile, Bolivia, China, South Africa, Pakistan & Bangladesh,
      Yugoslavia, the USSR, Netherlands, Switzerland, Malaysia & Singapore, Indonesia, Korea, Vietnam,
      Austria/Hungary, Ethiopia & Eritrea, Sudans, Yemen, UAE, Philippines, Thailand, Iran, Morocco, Egypt,
      Colombia & Panama, Peru, Paraguay). Italy, Spain and Argentina were shelved or "to discuss" in 2026-11: build
      them anyway, and flag them in the review. Commit every 5.
- [ ] **T3 Empire stories, the 43 existing empires** (the order in Timelines.md: Mongols first). Each gets its
      keyframes (`data/stories/<empire id>.json`), using the time machine's Cliopatria shapes where they are good
      enough and hand-drawn, simplified keyframes where they're too coarse. The story has captions at key moments,
      H2 battles flashing where they happened, the capital moving, its peak, and its fall. It lasts 30–90 s. Tests:
      each story plays to the end with no errors, and every battle or person it links exists. Commit every 10.
- [ ] **T4 World stories 1–24** (Timelines.md list). Commit every 5.
- [ ] **T5 New empires (~70)**: a card in `tools/empires_facts.py`, with the same fields as the existing 43 (checked,
      rule 5), a Cliopatria link where one exists, and a story. Commit every 10.
- [ ] **T6 Priority 3 country timelines**, plus the extensions to the existing US, Brazil and Australia ones. Commit
      every 5.

### Part 2: the rest of the world-features games (World_features_games.md)

- [ ] **G1 F3 Peaks:** the Seven Summits, the 14 eight-thousanders, each continent's highest point and famous peaks,
      with Wikidata positions and heights (checked). Find the peak (scored by distance), Name the peak, and Highest
      point of a country. Mountain ranges come from `data/earth/ranges.json` as a Find/Name shape game. Commit.
- [ ] **G2 F9 Shapes and neighbours:** Silhouettes (the world, plus each country map's parts), Neighbours (tap every
      country that borders it), Border chain (shortest path, scored by length), Lines on the map (the Equator, the
      tropics, the Prime Meridian, the Arctic Circle, landlocked and doubly landlocked). Commit.
- [ ] **G3 F8 Cities:** Find the city (the 100 biggest cities from GeoNames CC BY plus UN figures; cities by
      country), Higher or lower, and Which is further north / south / east / west. Commit.
- [ ] **G4 F10 Extremes and Rank them** (drag to sort) and **F11 How far? / Which way?** Commit.
- [ ] **G5 F12 Daily challenge:** five mixed questions a day, chosen from the date (so it works offline and everyone
      gets the same five), a streak on the stats page, and History games included. Commit.

Each game has the same scoring, Hint, review cards, stats and tests as the existing feature games. A suite
`tests/suites/features2.js` checks that every target can be found by a tap at its position.

### Part 3: a fact-check of every card (the user wants a review list; **don't change app data**)

- [ ] **C1 Country cards, by continent** (Europe, Asia, Africa, the Americas, Oceania): every fact on every part card
      of all 201 country maps (`tools/*_facts.py`, `uk_facts.py`, `in_facts.py`, `facts.py` and the rest), plus the
      197 world-map country cards. Check each fact against Wikipedia and Wikidata (paced, rule 7). Look for wrong or
      out-of-date capitals and seats, populations that aren't the latest official figure (the user's rule from
      2026-11-26), wrong areas, a fact repeated on the same card (the user's rule), broken or mismatched flag and
      coat-of-arms files, licences that aren't free or `nc`-tagged, and dead credit links. Write one line per finding
      in `jobs/FACTCHECK.md` (map, part, field, what it says, what the source says, the source link, its severity:
      **wrong** / **out of date** / **doubtful**), grouped by severity. Also write **`tools/factfix.py`**: the
      proposed fixes as data, plus a function that applies them. **Don't run it.** The user approves first. Commit per
      continent.
- [ ] **C2 History and features cards:** people (1,074), battles, shipwrecks, wars (292), empires, landmarks (198),
      lakes, rivers, seas, Earth places, airports. The same method and the same file. Commit.

### Part 4: a bug hunt across the whole app (after the new code, so that's covered too)

- [ ] **B1 Read and test:** read every file in `js/`, `sw.js` and `index.html` in full. Run the full set
      (`python tests/run.py --full --port 8795`) and the tap test on all 201 maps at 3 zooms. Also test the edge cases
      the suites miss: offline after an update, a first install on a slow network (throttled CDP), rotation and
      resizing mid-game, the keyboard in every typing game, a game left running for an hour (timers, memory: heap
      size before and after), the back gesture on every screen, localStorage full or blocked, and a 0-entry stats
      page. Write `jobs/BUGHUNT.md` with each finding: file:line, what goes wrong, how to make it happen, and severity.
- [ ] **B2 Fix:** fix the clear bugs (with a test each), commit in small commits, and leave anything risky or any
      design question as a finding only. Commit.

### Last

- [ ] **Z Last:** bump `CACHE` to v112, run `make_manifest.py` and the full set, and write the summary at the top of
      [OVERNIGHT6_REVIEW.md](OVERNIGHT6_REVIEW.md): what's built (each timeline, story and game, with its size), the
      sensitive timelines for the user to check, decisions to check, what's waiting for data, the fact-check totals
      (wrong / out of date / doubtful), the bug-hunt totals (found / fixed), problems, and the total size added.
      Remove temporary files and stop the loop.
