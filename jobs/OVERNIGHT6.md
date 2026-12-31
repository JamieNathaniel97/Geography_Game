# Overnight run 6 (queued 2026-12-18): timelines, war stories, History quizzes, new games and maps, a fact-check, help and accessibility, a bug hunt, translations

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
   back, after a 1 s warm-up. Bump `CACHE` once, in Z, to one above main's at the
   time (main was at `gaia-quest-v131` when it was merged in, on 2026-12-24).
   *(2026-12-24: the user chose to release T0-T2 now, as v134, and the rest in small pieces, each with its own bump.)*
7. **Lasting code rules** (from earlier runs): map files go through `tools/geopack.py` dumps and `GG.unpack` (always
   unpack a WHOLE file); draw on the globe through `MapView.globePath`, not `d3.geoPath`; any new projection style goes
   in mapview.js `STYLES`; Wikidata: WDQS is often rate-limited, so use `wbgetentities` paced at ≥1 s, as
   `tools/people_towns.py` does; Commons images paced at 2.5 s, honouring Retry-After. Bash heredocs mangle regex
   backslashes: put patches with backslashes in a Write-tool script file.
8. **Size:** the user's aim is to keep the app data small. Each timeline or story is under about 300 KB packed, loaded
   on demand, and not in the precache. Report the total added in Z.
9. **Stay in scope:** only this queue. No new country maps beyond G7's second sets, no v26–v33 decisions (those wait for the user), no UX
   redesign (that waits for the user's M+ picks).
10. **Housekeeping:** kill only the headless Chrome processes (CommandLine contains `--headless`) and test servers you
    started, never the user's own Chrome. Remove temporary files when done.
11. **Commit often:** for the long items, commit after every 5 timelines, every 10 stories or every continent, so a
    stopped run keeps its work.

## Queue

### Setup

- [x] **S0 Setup:** check the disk, create the worktree (rule 1), write [OVERNIGHT6_REVIEW.md](OVERNIGHT6_REVIEW.md)'s
      headings and commit it.

### Part 1: timelines (the user's priority: "as many country and empire timelines as possible")

- [x] **T0 One timeline engine.** Replace the special cases (`TL_MAX`, `tlKind`, `setRuTimeline` in app.js) with a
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
- [x] **T1 Priority 1 country timelines:** Germany, Japan and Mexico, exactly as in Timelines.md (the user decided
      these on 2026-11-18: Germany East red / West blue; Japan's radiation symbol and white flag). Commit each.
- [x] **T2 Priority 2 country timelines**, in the table's order (Canada, India, Nigeria, UK & Ireland, Italy, Spain,
      Poland, Greece, Turkey, Saudi Arabia, Argentina, Chile, Bolivia, China, South Africa, Pakistan & Bangladesh,
      Yugoslavia, the USSR, Netherlands, Switzerland, Malaysia & Singapore, Indonesia, Korea, Vietnam,
      Austria/Hungary, Ethiopia & Eritrea, Sudans, Yemen, UAE, Philippines, Thailand, Iran, Morocco, Egypt,
      Colombia & Panama, Peru, Paraguay). Italy, Spain and Argentina were shelved or "to discuss" in 2026-11: build
      them anyway, and flag them in the review. Commit every 5.
      *Done so far: Canada, India, Nigeria, UK & Ireland, Italy, Spain, Poland, Greece, Turkey, Saudi Arabia, Argentina, Chile, Bolivia, China, South Africa, Pakistan & Bangladesh, Yugoslavia, the USSR, Netherlands, Switzerland, Malaysia & Singapore, Indonesia, Korea, Vietnam, Austria and Hungary, Ethiopia and Eritrea, Sudan and South Sudan, Yemen, the UAE, the Philippines, Thailand, Iran, Morocco, Egypt, Colombia and Panama, Peru, Paraguay.*
      **Parked after Yemen at the user's request (2026-12-20); resumed from the UAE on 2026-12-22 (the user: "carry on
      from the UAE"), paused after Morocco, and resumed from Egypt on 2026-12-23 (stop before T3).** All 37 of 37 done, on 2026-12-24.
- [x] **T2b The stories' coasts, before T3 (the user, 2026-12-24; done that day, with the stories' new playback and panes:
      see "T2b" in the review).** Merge `main` in first
      (v133 or later). Then redo the shapes of the 21 stories that stop short of the coast (all but the Philippines')
      with the `tools/coast.py` method, so no grey strips or grey islands are left (Jeju, Socotra, Saaremaa): see
      "Stories stop short of the coast" in [OVERNIGHT6_REVIEW.md](OVERNIGHT6_REVIEW.md).
- [x] **T3 Empire stories, the 43 existing empires** (the order in Timelines.md: Mongols first). Each gets its
      keyframes (`data/stories/<empire id>.json`), using the time machine's Cliopatria shapes where they are good
      enough and hand-drawn, simplified keyframes where they're too coarse. The story has captions at key moments,
      H2 battles flashing where they happened, the capital moving, its peak, and its fall. It lasts 30–90 s. Tests:
      each story plays to the end with no errors, and every battle or person it links exists. Commit every 10.
      *All 43 done on 2026-12-25 (the user: "start T3"). Not live, and not yet seen by the user: see "T3" in the review.*
- [x] **T4 World stories 1–24** (Timelines.md list). Commit every 5.
      *All 24 done on 2026-12-25 (the user: "start T4"). Not live, and not yet seen by the user: see "T4" in the review.*
- [x] **T5 New empires (~70)**: a card in `tools/empires_facts.py`, with the same fields as the existing 43 (checked,
      rule 5), a Cliopatria link where one exists, and a story. Commit every 10.
      *All 65 done on 2026-12-26 (the user: "start t5"). Not live, and not yet seen by the user: see "T5" in the review.*
- [x] **T6 Priority 3 country timelines**, plus the extensions to the existing US, Brazil and Australia ones. Commit
      every 5.
      *All 31 done on 2026-12-26 (the user: "t6"): 34 timelines, as France, DR Congo, and Sweden and Norway have two each.
      Not live, and not yet seen by the user: see "T6" in the review. All of T3 to T6's maps were gone over once more on
      2026-12-27: see "The maps gone over once more" there.*
- [x] **T7 War stories with moving front lines** (Empires_and_wars.md T3, "Featured war stories", about 30 wars across
      its era table). Hand-drawn front-line keyframes go in `tools/war_fronts.geojson` (one feature per war per date;
      month by month for the world wars, Korea and the American Civil War, year by year elsewhere). Show the armies as
      arrows, the H2 battles flashing, the sides in their colours with their historical flags (rule 5), and captions.
      They play on the time machine from the war's card ("Play its story"), together with the card's **Before and
      after** toggle. Front lines are approximate and drawn from public sources: say so on the card. Tests: each story
      plays to the end, and every battle it shows is inside the front zone of that date or marked as an exception.
      Commit every 5.
      *38 stories and the wars' cards, all built on 2026-12-29 (the user: "start T7"), live in v137 on 2026-12-30: see
      "T7" in the review.*
- [x] **T8 "What's happening in YEAR"** (Empires_and_wars.md T4): a panel on the time machine for the slider's year.
      It shows the world (population from HYDE / Our World in Data CC BY, the largest empire and its share of the land,
      the biggest city, how many independent states), the rulers of the big polities (a hand-checked list in
      `tools/rulers.py`: England/UK, France, China, Rome/Byzantium, the Ottomans, the Mughals, the papacy, Russia,
      Japan, the US presidents...), wars going on, battles that year, people born and died, shipwrecks, landmarks
      finished, eruptions and earthquakes, and an "On this day" for the date the app is opened. Tests. Commit.
      *Built on 2026-12-30. Not live, and not yet read by the user: see "T8" in the review.*
- [~] **T9 The History quizzes not built yet** (Empires_and_wars.md T5): check which are in the app (Find the empire,
      Who's at war, Pick the sides and Countries of 1914/38/60 are), then build the rest: **T5c** Enemies of...,
      **T5e** Name the empire, **T5g** Which year is it?, **T5h** Who ruled here?, **T5i** Who won?, **T5j** Order
      them, **T5k** Bigger empire?, **T5l** Free from whom?, **T5m** Empire capitals. Each has the usual setup, scoring,
      review cards and tests. Commit every 3.
      Batch 1 (T5c, T5e, T5g) and batch 2 (T5h, T5i, T5j) are built, checked and committed, not live; T5k, T5l and T5m remain.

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

- [ ] **G6 Territories quiz** (the user wanted it from the start, PLAN.md "Non-country territories" and "Caribbean
      sub-region"). The grey territories (Greenland, Puerto Rico, French Guiana, Guadeloupe, the Caymans, Tokelau...)
      become a game set: Find and Name the territory, and territory flags (53 flags already in
      `data/flags/territories/`). The card shows the sovereign state, the status (overseas region, crown dependency,
      unincorporated territory...) and the population. The **Caribbean quiz gains an option to include the
      territories**. Territories stay grey and can't be tapped in every other game, as now. Disputed ones follow the
      dispute rules. Tests. Commit.
- [ ] **G7 Expert second-level maps**, using the other level already downloaded for these countries (see each batch
      file's "shapes to use"): **Bangladesh** 64 districts, **Sri Lanka** 25 districts, **Latvia** (the other level),
      **the Philippines** provinces, **Turkey** (the other level). **Italy's 107 provinces** (the open question from
      the 2026-11-18 agenda, now a yes) is fetched from ISTAT (CC BY) if it isn't downloaded yet. Each is a second set
      on its country page (like the UK's historic / ceremonial), labelled "Expert", with games 1–4 and Learning-mode
      cards with basic facts (capital, population as the latest official figure, area). Same builder
      (`tools/build_country.py` SET2) and the same tests as the other maps, with the tap test at 100%. Commit each.
- [ ] **G8 Small quizzes from PLAN.md:**
  - **US state abbreviations:** tap the state for "TX", or type the code for the highlighted state.
  - **Airport city codes:** LON, NYC, TYO, PAR, CHI, MIL, WAS..., in the airport codes game as an extra set.
  - **Sub-region quizzes:** every UN sub-region and well-known area in `tools/facts.py` `SUBREGION_NAMES` (the
    Balkans, Scandinavia, the Levant, West Africa, the Horn of Africa, the Maghreb, the Guianas...) becomes a region
    scope in the region list, cropped like the continents.
  - Tests. Commit.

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

### Part 4: help and accessibility

- [ ] **A1 Help screen:** the "?" button still says "Help is coming soon". Write the help: a short page for every game
      and mode (how to play, how scoring works, the tap rules for tiny countries, Hint, the magnifier, Learning mode,
      Focus, the time machine, Earth mode, Pangea, timelines, stats), opened from "?" on the page you're on. Keep the
      wording plain and short. Link the existing Learning mode clip where it fits (the tutorial clips aren't recorded
      yet: leave a place for them). It works offline. Tests: every screen's "?" opens its own page. Commit.
- [ ] **A2 Colour blindness and screen readers:**
  - Take screenshots of every mode and a sample of maps (the world, 10 country maps, Earth layers, the time machine,
    the stories), and simulate protanopia, deuteranopia and tritanopia on them (Machado 2009 matrices) in
    `tools/cvd_check.py`. Flag every pair of colours that carries meaning (right/wrong, red/blue sides, layer scales,
    empire neighbours) and can't be told apart. Fix with lightness differences, patterns or labels, keeping the look
    (the user likes the colours). Add an Options switch **"Colour-blind friendly"** only if a fix would change the
    normal look.
  - Check the contrast of all text against WCAG AA, give every button an accessible name, make the menus, cards and
    typing games work with a screen reader and a keyboard (the map itself can't be fully accessible: say so in the
    help).
  - Tests. Commit.

### Part 5: a bug hunt across the whole app (after the new code, so that's covered too)

- [ ] **B1 Read and test:** read every file in `js/`, `sw.js` and `index.html` in full. Run the full set
      (`python tests/run.py --full --port 8795`) and the tap test on all 201 maps at 3 zooms. Also test the edge cases
      the suites miss: offline after an update, a first install on a slow network (throttled CDP), rotation and
      resizing mid-game, the keyboard in every typing game, a game left running for an hour (timers, memory: heap
      size before and after), the back gesture on every screen, localStorage full or blocked, and a 0-entry stats
      page. Write `jobs/BUGHUNT.md` with each finding: file:line, what goes wrong, how to make it happen, and severity.
- [ ] **B2 Fix:** fix the clear bugs (with a test each), commit in small commits, and leave anything risky or any
      design question as a finding only. Commit.

### Part 6: translations (the bottom of the queue, as the user asked)

- [ ] **L1 The framework:** `js/i18n.js` holds the strings, with one file per language (`data/i18n/<lang>.json`),
      loaded on demand. Every UI string in `index.html` and `js/` goes through it (English stays the default and the
      fallback). A language picker goes in Options. Text that's built from pieces (`noun()`, `nouns()`, plurals,
      "N / total · X wrong") is handled per language. Tests: no string left in English in the other languages (a
      scan), and nothing in the layout overflows in the longest language (German). Commit.
- [ ] **L2 Names:** country, capital, part, territory, sea, lake, river, peak, empire and war names in **Spanish,
      French, German and Portuguese**, from Wikidata labels (CC0, paced) and CLDR for countries (Unicode licence, free),
      with hand fixes listed in the review. Accepted answers in each language, with the English names still accepted
      too. Commit per language.
- [ ] **L3 The cards:** every card fact, caption and help page in those four languages, translated by Claude.
      Translated text is marked `"mt": true` so a native speaker can check it later. Keep numbers, dates and units in
      local formats (`Intl`). Order: the world map cards, then the help, the country maps by continent, History,
      Earth, then the timelines and stories. Commit per language per part.

### Last

- [ ] **Z Last:** bump `CACHE` to one above main's, run `make_manifest.py` and the full set, and write the summary at the top of
      [OVERNIGHT6_REVIEW.md](OVERNIGHT6_REVIEW.md): what's built (each timeline, story and game, with its size), the
      sensitive timelines for the user to check, decisions to check, what's waiting for data, the fact-check totals
      (wrong / out of date / doubtful), the bug-hunt totals (found / fixed), problems, and the total size added.
      Remove temporary files and stop the loop.
