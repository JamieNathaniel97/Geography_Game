# Evening run 2 (queued 2026-12-12): fixes the user found, the 1914 quiz, landmark games, more wars, tutorial clips

Start with `/loop work through jobs/EVENING2.md`. Work down the queue in order and tick each item when it's done.
Each item ends with its own commit on the `evening2` branch (never pushed) and its entry in
[EVENING2_REVIEW.md](EVENING2_REVIEW.md). When the queue is done, or nothing more can be done without the user, do the
last item (full tests and the review's summary), then stop the loop. Anything unfinished stays queued for the next
run, which carries on from the first unticked item.

The plans are in [World_features_games.md](../World_features_games.md) (F7 landmarks) and
[Empires_and_wars.md](../Empires_and_wars.md) (T3 wars, T5f Countries of YEAR); the first run's notes are in
[EVENING_REVIEW.md](EVENING_REVIEW.md).

## Rules (as for the first evening run, plus the user's decisions since)

1. **This list is the user's go-ahead** to fetch, build and commit on `evening2`. **Don't push or merge, and don't
   touch `main`'s working tree.** It still holds about 50 uncommitted country-map files from another session; leave
   them alone. Work in a **separate git worktree**: first remove the merged one
   (`git worktree remove ../Geography_Game-evening`, everything in it is already on main; delete the `evening1`
   branch), then `git worktree add ../Geography_Game-evening2 -b evening2 main`. Write the review file and commit it
   as the first commit. Don't pull.
2. **Disk:** check the free space on C: first. Keep at least 8 GB free. This run needs little new data.
3. **Licences:** both commercial and non-commercial builds (decided 2026-12-11). Every new source goes in
   `tools/sources.py` with its tag. **Correlates of War and Brecke are reference only**: use them to check facts, but
   never copy their data into the app.
4. **Make judgement calls** where the plans are silent. Record each one under "Decisions to check" in the review, with
   the alternative.
5. **Facts written by hand** are checked against at least one source (Wikipedia, Wikidata, UCDP; COW to check only).
   Anything uncertain gets `"check": true` and goes in the review. Plain facts, no adjectives. Death tolls are ranges
   with their source. Wars still being fought are `"ongoing": true`, with no end and no winner, dated "as of" the run's
   month.
6. **Disputed places** are listed under the country that controls them, with an asterisk and a note (decided
   2026-12-12: Jerusalem's Old City = Israel\*). The same rule for any other disputed landmark or war location.
7. **Tests are the bar.** After each app change: `python tests/run.py --port 8795` (the quick set; port 8790 may be
   held by another session's server). Before committing a cached-file change: `python tools/make_manifest.py`. The
   perf startup check fails on main on this machine too: count it only if worse than main's. Bump `CACHE` once, in the
   last item, to one above main's (main is `gaia-quest-v104`, so `v105`).
8. **Stay in scope:** only the queue below. No country maps, no Earth mode work beyond N6, no v26–v33 decisions
   (saved for later).
9. **Housekeeping:** kill only headless Chrome processes and test servers you started. Remove temporary files when
   done. Downloads go in the main folder's `tools/downloads/` (git-ignored, shared).

## Queue

- [x] **N0 Setup:** check the disk, swap the worktrees (rule 1), and write the first commit.
- [x] **N1 Ongoing wars check (Gaza first):** search current news (several sources, dated) for each war marked
      `ongoing` in `tools/wars_extra.py`, starting with the **Gaza war**: is it still being fought after the October
      2025 ceasefire, or did it end (and if so, when, how, and is there a winner or "inconclusive")? Add a death-toll
      range with its source (the Gaza Health Ministry's count and the UN's figures, named as such). Do the same for the
      other ongoing wars (Russia–Ukraine and the rest), and add any war that started since the list was written.
      Update `asOf` to the run's month. Write each finding, with its links and dates, in the review. Commit.
- [x] **N2 History mode fixes (the user, 2026-12-12):**
  - **Places too specific.** A birth or death place should be the town, city or island, not a building. Napoleon died
    on **Saint Helena** (now "Longwood House"); George Washington was born at **Popes Creek, Westmoreland County,
    Virginia** (now his own "Birthplace National Monument"); Alan Turing was born in **London** (now "Maida Vale", a
    district). Rule: the place shown and asked for is the settlement (or island, for small islands), climbing
    Wikidata's "located in" (P131) from a building, hospital, estate, street or district. The building can stay on the
    card as a detail ("Longwood House, Saint Helena"). Fix it in the builder (`tools/build_people.py`, with any
    hand-written overrides in its extra list), then check **every** person, not just the 35 a word scan finds
    (Houses, Palaces, Castles, Hospitals, Farms, Estates, Streets, Monuments...). List every change in the review.
    Battles and shipwrecks: the same check on their place names.
  - **The map jumps away when the keyboard opens** (typing an answer on a phone). The keyboard resizes the page, and
    the map re-centres or re-fits. Keep the view where it is while an answer box has focus: ignore resizes caused by
    the keyboard (`visualViewport`, an input focused), or keep the map's centre and scale across them. Fix it for every
    game with typing, not only History. Test it by resizing the page's height with an input focused.
  - **Battles sometimes zoom in too much.** Cap the zoom when a battle is shown or revealed, so enough land around it
    stays in view to see where it is (a country or region around it). Check every battle's view with a test, and
    record the rule.
  - Commit.
- [x] **N3 Airport codes review (the user, 2026-12-12):** the review doesn't give the **city name**. Add it to every
      review card (airport, city, country). At the end of a game, show a **list of the answers**, right and wrong
      (code, airport, city, your answer), with a button to **review them on the map**: tapping a row shows that
      airport on the map. Tests. Commit.
- [x] **N4 Back buttons (the user, 2026-12-12):** make them more obvious, especially the **return to the world map in
      Learning mode**: a clear "‹ Back" button at the top **left**, the same look on every screen that has a way back
      (Learning mode's country maps, More games screens, Earth mode, Pangea, the time machine, history games). Keep
      the phone's own back gesture working as now. Update the tests that click the old buttons. Commit.
- [x] **N5 Famous people multiple choice (the user, 2026-12-12):** give **4 choices** (check how many there are now),
      and make the wrong ones **related to the answer**: all Greek philosophers, all US Founding Fathers, all
      Renaissance painters, all British monarchs, all Roman emperors. Add a hand-checked group list (in the people
      extra list, checked against Wikipedia/Wikidata: "Founding Fathers of the United States", "ancient Greek
      philosopher", and so on). Where a person has no group, fall back to the same kind, a nearby era and the same
      region. Tests: 4 choices, never the same person twice, related where a group exists. Commit.
- [x] **N6 Earth mode offline (the user, 2026-12-12):** some Earth mode layers don't work offline. Find each layer
      that fetches something not in the offline cache (drain tiles, sea ice years, live quakes...), and make every
      layer work offline: precache it if small, or cache it on first use and offer a "Download for offline" button
      for the big ones. Live data (today's earthquakes) shows its last saved copy offline, with its date. Add a test
      that every layer draws with the network off. Commit.
- [x] **N7 Countries of 1914, 1938 and 1960 (T5f):**
  - Write `tools/sovereign_years.py`: a hand-checked list of the sovereign states in each of the three years, with
    the names they used then (the German Empire, Austria-Hungary, Siam, Persia...), each linked to its Cliopatria
    polity in `data/history/index.json`. Check against Wikipedia's "List of sovereign states in 1914/1938/1960" and
    Wikidata. COW's state list may be used to check only (rule 3).
  - **Colonies** are drawn in their ruler's lighter shade and count as their ruler. Tapping British India answers
    "the United Kingdom" (or "the British Empire"; choose one and record it). Write the colonies-to-ruler list. Puppet
    states (Manchukuo) and protectorates get their own line and a `"check": true`.
  - Add the games in More games › History: **Find the country** and **Name the country** for each year, on the time
    machine's map of that year, with the same scoring, Hint, and review cards as the other History games. Wrong taps
    show which country it was.
  - Tests: every country of each year can be found by a tap; a colony tap counts for its ruler. Commit.
- [x] **N8 Landmark games (F7):** with `data/landmarks.json` and its photos (built in the first run):
  - In More games › World features: **Find the landmark** (tap, scored by distance, Hint), **Where is this?** (the
    photo without its name; tap the place; scored by distance; then the name, place and fact), and **Name the
    landmark** (the photo or the pin; 4 choices or typing).
  - Sets: the Ancient Seven Wonders, the New Seven Wonders, famous landmarks, natural wonders, and the kinds
    (religious, ancient ruins, castles and palaces, bridges, statues, skyscrapers), with a continent filter.
  - The card shows the photo with its credit, the country (Israel\* with the note for the Old City, rule 6), what it
    is, and a fact. **Built years** come from Wikidata and are patchy (it gives the Kaaba 680): show only the years
    checked by hand, and list the rest in the review.
  - Big areas (the Great Barrier Reef, the Galápagos) are scored like the big-area battles: a tap anywhere inside
    counts.
  - Photos load on demand and are cached once seen. Don't add them to the precache list.
  - Tests: every landmark found by a tap at its position; the photo game shows a photo and no name; the Old City card
    shows Israel\*. Commit.
- [x] **N9 More wars, to about 300:**
  - First the wars of the battles not yet linked (`python tools/build_wars.py` prints them), then gaps by region and
    era: Africa, the Americas before 1500, South and Southeast Asia, Central Asia, the Pacific, and recent wars from
    UCDP (CC BY 4.0).
  - Each war has the same fields as now, is checked (rule 5), and is linked to its battles. Keep the featured-war list
    as it is.
  - **Wikidata:** try `tools/fetch_history_wikidata.py` again, paced. If WDQS still answers 429, use the
    `wbgetentities` API instead, as `tools/people_towns.py` does. Use what comes back as a cross-check of sides and
    years. If it still fails, write it under "Waiting for data" and carry on.
  - Commit after every 50 wars or so, so a stopped run keeps its work.
- [~] **N10 Tutorial clips for review (the user, 2026-12-12):** make a short clip for each game, the way the
      Learning mode clip was made (`Learning_mode_clip.md`: `js/tutorial.js` plays the real app with a pretend finger,
      `tools/record_clip.py` records it frame by frame). **Don't add them to the app**: they're for the user to review
      first. One clip (15–25 s, calm, the finger and numbered captions as in the Learning mode clip) for each of:
      Find the country, Name the country (typing), capitals, flags, the US states and UK counties games, History's
      people, battles and shipwrecks, airport codes, lakes, the time machine, Earth mode, Rewind to Pangea, and (if
      built) the landmarks and Countries of 1914 games. Write each storyboard in `Tutorial_clips.md` first.
      - The demos run only with their `?demo=` flag; no screen links to them.
      - Save the clips (WebM + MP4 + poster, dark theme) in `review_clips/`, **git-ignored and not in the offline
        cache**, plus `review_clips/index.html`, a page that shows them all with their storyboards. Name its path in
        the review.
      - Commit the demo code and `Tutorial_clips.md` (not the videos).
- [ ] **N11 Last:** bump `CACHE` to v105, run `make_manifest.py` and `python tests/run.py --full --port 8795`, and write
      the review's summary at the top of [EVENING2_REVIEW.md](EVENING2_REVIEW.md): what's built, decisions to check,
      waiting for data, problems, sizes. Remove temporary files and stop the loop.
