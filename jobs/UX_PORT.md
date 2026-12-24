# UX port: the M+ picks into the real app

Branch `uxport` (worktree `../Geography_Game-uxport`, off main 61a5159c). Started 2026-12-21 at max effort.
The rule (the user, 2026-12-21): **gameplay and the map's look stay exactly as they are; only the menus and the
screens around the map change.** Anything that would be removed or would behave differently is listed below for the
user to OK first. No app code until they have.

## What gets ported (the user's liked picks)

| Part | Pick |
| --- | --- |
| Look | Glass (light) and Night (dark): one look, two modes. Settings > Theme keeps Auto / Light / Dark |
| Title | Big globe (the splash's globe, turning) with "Gaia Quest" under it, no tagline |
| Top right of the menu | Help, Scores, Settings: outline icons with their words |
| Play / Learn / Earth | a switch (one bar in three) |
| Choosing a game | two steps: **Where?** (Continents or One country, then Next), then **Choose a game** (Start) |
| One country | "Continents / One country" switch; One country = search box + continents that fold (closed at first); the chosen country is a chip with × |
| Game icons | Outline |
| More games | a tile on the main menu ("Or something different") |
| Game screen | full-screen map; title centred at the top; the box shows only the name (or capital, or flag) |
| Count, clock and arrows | in the box: ‹ name ›, with "0 / 197 · 0 wrong   0:03" under it |
| Pause | replaces the ☰ menu button: the clock stops, the map is blurred; progress, Resume, Give up |
| Completion card | Game over / Perfect! / Finished!, big score, %, missed, time, hints used, personal best line; Review / Play again / Menu |
| Review | after the game: "‹ Menu" and "Play again" at the top; tap any country to see it (the real dark green / dark red stays) |
| Hint | Find games: a Hint button bottom left; a small note "It's in Southern Europe"; once per question; counted; any hint = no personal best |
| Zoom | + and − buttons, bottom right |
| Text size, motion | as today (Normal, Still) |

## Stays exactly the same

The map engine and everything drawn on it: colours (sea, land, borders, green and red, the yellow flash, dark green and
dark red in review, capital dots, greyed regions), circles and ovals round small countries, tap rules, the globe and
flat map, terrain, borders, disputed areas, the magnifier inset itself, scale bar. Every game's rules and scoring, the
‹ › arrows going round the ones left, Name games' typing (no OK button, typo note), Name the flags' grid and flags per
row, the timer and knowledge gaps, Learning cards, Focus on, timelines, reservations, Earth layers, Pangea, the time
machine and its games, History games, airports, lakes, seas, rivers, islands, deserts, Countries of 1914/38/60, stats
data, saved settings, offline use, the splash.

## Removed or different: needs the user's OK

Numbered so they can answer by number.

**Removed**

1. **No game running behind the menu.** Today the app opens with your last game already started behind "New game",
   and ☰ opens the menu mid-game with the clock still going. New: the menu is its own page and a game starts only from
   Start. Your last choices are still remembered and pre-selected.
2. **☰ in the game becomes Pause.** To leave a game for the menu: Pause, Give up, then Menu on the completion card
   (the game ends). There's no leaving a game to come back to it later.
3. **"Tap again to give up"** in the top bar goes: Give up is in the Pause card (one tap there; Pause is the safety step).
4. **The stats (chart) button leaves the game screen.** Scores is on the menu, top right.
5. **The Globe / Flat map switch on the menu goes.** The Flat map / Globe chip on the map does the same and is
   remembered for the next world game. Learning mode's own Globe / Flat choice stays in Settings.
6. **The menu's Close button goes** (no game behind it any more).
7. **The small ⌄ scroll arrow in menus goes**: the pages scroll normally and Next / Start stay pinned at the bottom.
8. **Region and game are no longer unselected each time the menu opens** (with Start greyed until both are chosen):
   your last choice is selected, so Next and Start work straight away.

**Different**

9. **Phone back in a game pauses it** (today it opens the menu). On the Games page it goes back to Where; on the
   main menu, "Press back again to exit" as today.
10. **Results**: "Games list" is now "Menu". New lines: hints used, and a personal best line. The app's own
    personal-best rule stays (best %, then fastest at that %; knowledge gaps games don't count; the first game isn't
    a "new best"), plus: **a game with any hint can't set one**. "Time's up!" (timer) and the airports' answer list stay.
11. **Hint (new for the country, capital and flag Find games, on the world and every country map)**: "It's in
    <sub-region>" (world and continents: Southern Europe, Western Africa...; a country's map: its own region where
    the data has one, else "the north-east" etc.). Not in Name games. History keeps its own "Hint (half points)".
    Lakes, seas, rivers, islands, deserts and the Countries of 1914 get no hint (as today).
12. **Wording**: the tabs read Play / Learn / Earth (were Game / Learning mode / Earth); World / Countries reads
    Continents / One country; the game's title reads "Find the country · Europe" (was "FIND · EUROPE"); "Your stats"
    is "Scores"; Help is rewritten for the new buttons.
13. **A country's own options** (the UK's set, region and Crown Dependencies; Spain's communities or provinces;
    India's union territories; Turkey's and others' regions) move to the Choose a game page, above the six games.
14. **Capitals and Flags games a map doesn't have** are shown greyed ("No flags here") instead of hidden.
15. **Knowledge gaps and the Timer stay in Settings**; when either is on, the Choose a game page says so in a line
    above Start, and Settings has a dot (as the cog's badge today).
16. **Zoom + / − buttons come back** (bottom right). They were taken out on 2026-11-17; the user liked them in M+.
17. **Caribbean** is on the Where page (the prototype left it out; the app has it).
18. **The continent jump bar stays** at the bottom of world games and Learning mode; Hint and zoom sit just above it.
19. **Learning mode** opens from Learn: the clip, then Discover (the world) or One country (opens its map). In
    Learning mode, Earth and the time machine the top left is "‹ Menu" (nothing to pause).
20. **The map isn't drawn under the box** (that would shift every region's framing); the area round the box is the
    map's own background colour, so it looks like the prototype.
21. **The Learning mode clip** shows the old look until it's re-recorded (`python tools/record_clip.py`).

**Questions**

- **Q1. The Magnifier chip** (games, top right): keep it (recommended: it's a gameplay aid), or remove it as in M+?
- **Q2. The airport games' hint** (zoom to the area / first letter, free today): count it like the new hints
  (recommended, so every hint works the same), or keep it free?

## The user's answers (2026-12-21)

All approved except:
- **5**: keep the Globe / Flat map switch, on the Choose a game page next to "You're playing The world".
- **7**: keep the ⌄ scroll arrow in the menus.
- **8**: keep clearing the choices each time the menu opens (nothing selected; Next / Start greyed until chosen, with
  "Please choose..." as today). New: when the map you were on is one country's (e.g. France), the Where page has a
  "**France menu**" button that goes straight to that country's Choose a game page (with the region you played).
- **17**: no Caribbean on the Where page (it stays on the map's jump bar).
- **21**: re-record the Learning mode clip after the port.
- **Q1**: remove the Magnifier chip from the screen, but keep its code in the files for later.
- **Q2**: yes, the airport games' hint counts as a hint (no personal best with one).

## Plan (after the OK)

1. **Look**: new UI colour variables (`--ui-*`) for Night and Glass, used only by menus and the game's top bar, box,
   chips, cards. The map keeps reading the old variables (`--sea`, `--land`, `--good`, `--bg`, `--panel`, `--fg`...),
   unchanged. A test compares `main.col` (every colour the map reads) before and after, light and dark.
2. **Menu page** (#setup becomes a full page): globe title, Help / Scores / Settings, Play / Learn / Earth;
   Play = Where (Continents incl. Caribbean, One country search + folding list, More games tile, Next) then Choose a
   game (You're playing X + Change, the country's own options, two rows of three tiles, a line, Start). Learn = clip,
   Discover, One country. Earth = the layer groups, Pangea, Start. More games = the list, then each game's own options
   page with Start. Settings = game mode, timer, theme, Learning map. Help. Scores (the stats page).
3. **Game screen**: top row (Pause or ‹ Menu, title, Play again when finished), the box (‹ › arrows, name / capital /
   flag / typing box, count and clock), chips top right as today (+ the ones only some games have), Hint bottom left,
   zoom bottom right, toast, jump bar. Pause card. Completion card (+ airports' list). Review.
4. **Other modes**: Learning, Earth, the time machine, History, airports, lakes etc. keep their own bars; their top row
   and box take the new look (Pause for scored History games, ‹ Menu otherwise).
5. **Back button, start-up, Help text, demos** (js/tutorials.js), **tests** (update smoke / menu / fixes / back...;
   new: pause, hints and personal bests, completion card, the map's colours), screenshots in both themes, then
   CACHE v114 + `python tools/make_manifest.py`, and the full test run.
6. Offer: re-record the Learning mode clip.

## Notes for the build

- Keep the element ids that other files use (history.js: eyebrow, target, score; tmgames.js; earth.js; tutorial.js /
  tutorials.js: setup, setupClose, menuBtn, moreBtn...): move them, don't rename, or update every user.
- Stats.game gets `hints`: no best when hints > 0; store `score` with bests so the card can say "45 / 47".
- The menu globe: reuse splash.js's world-110m (already cached); 30 fps, stops when hidden, still with reduced motion.
- Where tiles: continent shapes from world-110m with REGIONS' crop boxes (Caribbean too).

## Progress (2026-12-21, paused mid-build: pick up here)

**Done** (local WIP commit on uxport, not pushed):
- css/app.css: the new look (`--ui-*`; body re-sets --panel/--fg/--muted/--line/--accent/--accent-fg, :root untouched so
  the map's colours don't change), menu page, tiles, country picker, Choose a game page, More games list, start bar,
  results and pause cards, Hint and zoom chips, Scores page; old menu rules removed; Hint/zoom hidden under #learnCard.
- index.html: the new menu (#pgMain, #pgGames, #tabMore, #tabOptions, #tabHelp, #startBar, #menuToast), the game bar
  (#pauseBtn, #menuBtn, #eyebrow, #againBtn, #gameBox with #nameLine and .subbar), #hintBtn, #zoomCtl, #results,
  #paused, and #histSkip ("Don't know").
- js/stats.js: `Stats.game(..., hints)` returns `{ newBest, blocked, best }`; bests store score and total; games store hints.
- js/history.js: #histSkip shown only in the "which" phase (calls giveUpRound); `GG.History.over / quit / progress`.

**Not done: js/app.js.** The app is broken until it's rewritten (it still uses old ids: worldPanel, cpName, stepInstr,
gameRow, .tabpanel..., and treats Stats.game's result as a boolean). Then the tests, a demos check, screenshots,
v114 + manifest, the full test run, and the clip re-record.

**app.js, in order:**
1. State: `let hints = 0, hinted = new Set(), pausedAt = 0;` reset in newGame (and unpause()). tickClock uses
   `pausedAt || Date.now()`; no timeUp while paused. finish: `endTime = pausedAt || Date.now()`.
2. show(): eyebrow `gameTitle() · placeName()` (+ " · knowledge gaps"); finished: "Finished · place"; Learning, Earth
   and the time machine as before. Hint hidden unless hintable() and not finished; disabled if the current question
   (airports: apAsked(), else target) is in `hinted`. #zoomCtl shown when zoomable(). Input home: #apBigInput; or
   #gameBox before .subbar (prompted); or #nameLine before #nameClose. Drop the giveup/resetGiveUp/wideinput lines.
   Call setTopRow().
3. Hint click: once per question, hints++. Airports as before (apHintFor for Name the code). Find games: toast
   "💡 It's " + hintWhere(c), 3500 ms. hintWhere: groupOf(c) is the world's info.sub ("the Caribbean"); uk/ukc's
   info.nation ("the Republic of Ireland"); else info.region || info.facts.region, with "(…)" stripped, cut at the
   first comma and any leading "The " dropped. Lower-case names (Venezuela) read "in the east" ("coast" reads "on
   the coast"); others read "in the X region", never "region" twice. Use it only if the game's parts have ≥2 groups
   (country maps also ≤ max(2, parts/3)), the answer's group has more than 1 part, and the group isn't the game's
   region name or the answer's name. Otherwise use hintDirection: the anchors of regionCountries(), longitudes cut
   at the widest gap (for the date line), thirds → "in the north-east" / "in the centre".
4. Pause (#pauseBtn), only while a scored game is on (inPlay: History active and not over; else Find or Name and not
   finished). Card: title = eyebrow; bar = done / total; `<b>nGood</b> / total · nBad wrong` (or "named") and
   "⏱ " + the clock's text; "N capitals/flags/countries to go · 💡 N hints used". History: Round x of y, points
   (progress()). `#app.paused` blurs the map. Resume: `startTime += now − pausedAt`. Give up (#giveup, one tap):
   History → GG.History.quit(); otherwise mark the rest bad, gaveUp = true, finish(), then unpause.
5. setTopRow: #pauseBtn while inPlay, else #menuBtn; #againBtn when a finished scored game isn't History (newGame).
   menuBtn: in the time machine → tmExit.click(), else openSetup. A MutationObserver on #histEnd's hidden attribute
   calls setTopRow; also call it after History starts.
6. Results: call Stats.game(..., hints). Card: eyebrow gameTitle · place; title Time's up! / Game over / Perfect! /
   Finished!; #resultsHints (hintable games only): "💡 N hints used" or "No hints used". newBest → #resultsBest;
   blocked → #resultsNoBest, plus "Personal best: X / Y" if there is one; otherwise "Personal best: X / Y · m:ss"
   (old bests show pct%); no best line for knowledge gaps games. Review: closeResults + toast. The airport rows go
   straight to review (no reviewBar).
7. startHistory: drop the giveup lines. In the panel functions, setupTitle → moreTitle (History keeps its Beta span).
8. Menu rewrite (replaces showData, showOptPanel, showMorePanel, showHelpPanel and showStep): menuPage is main /
   games / more / options / help.
   - openSetup clears the region and game (Next and Start greyed, with "Please choose a place/game"); pick.view comes
     from prefs.worldView, learnView from prefs.learnView || "globe", weak, timer and paces from S.
   - #countryMenuBtn "<country> menu" shows when the map was a country's: it goes to that country's Choose a game page
     with the region played.
   - The menu opens on Learn or Earth if you were there, and reopens the More games panel being played.
   - Menu globe (splash palette, 30 fps, only while #pgMain shows) and the background SVG.
   - Region tiles (no Caribbean) with world-110m silhouettes. Country rows `.crow` (flag, name, "N nouns");
     continents fold, closed at first; search with accents folded, at most 30 results, `.cnone` when none match.
   - The Learn list opens that country's Learning map.
   - Start bar: Next › / ▶ Discover / ▶ Start, with the what-line; hidden on More, Settings and Help.
   - Games page: wPic, stepChosen, #viewField (world only, next to "You're playing"), changeBtn, the cp* options (old
     logic), six tiles with outline icons, greyed "No flags here" / "No capitals here", #gameLine, #optLine.
   - Settings: segPace (Find) + segPaceName (Name), paceTotal, theme, segLearnView → prefs.learnView; the badge counts
     weak + timer.
9. Scroll hint: on #setup, watching .mcol (the ⌄ arrow stays: answer 7).
10. backStep: pangea → stats → results (Review) → paused (stays paused) → menu (Help, Options and More go back; a More
    panel goes to the list; Games → Where; main → "Press back again to exit" in #menuToast) → inset → layers →
    learn card → nameClose → worldBtn → scored game in play: pause → finished game: menu. Escape does the same as back;
    the arrow keys are ignored while paused or in the menu.
11. Start-up: `startGame(mode, region, view, data, opts)`, where opts.idle skips savePrefs(game). start() opens an idle
    Learning world map, then the menu. Restore borders and terrain, and S.weak/timer/paces from prefs.game. Keep
    #setupClose (hidden) = closeSetup: tests and demos use it. #magBtn stays hidden (keep its code).
12. Tests: update airports.js (Pause, then Give up), back.js, smoke.js, menu.js, fixes.js, earth.js, and history,
    lakes, hc, landmarks, timemachine and demos as needed. New tests: pause, hints and personal bests, the completion
    card, and the map's colours unchanged (main.col, light and dark, before = after).

**Tell the user when it's done**: History's old Give up (which showed the answer in "Which one?") is now the "Don't
know" chip; the airport hint is once a question and counts as a hint; zoom shows only in scored map games.

### Status: 2026-12-21, evening
- app.js steps 1-11 are done (commit 21a26eae). The smoke test passes, and so does the whole quick suite except:
  - **menu, fixes, back**: these tests still drive the old menu. Update them to the new ids: region tiles
    `#regions [data-v]`, `#segData`, `#countryList .chead` / `.crow[data-v]`, Next and Start are `#startBtn`, games are
    `#segGame` / `#segGame2 [data-v]`, `#stepBack`, `#optBtn`. back.js also needs: back in a game pauses, and the exit
    message is in #menuToast when the menu is open.
  - **files, sw**: the manifest is stale; `python tools/make_manifest.py` at release fixes them.
- features, earth and airports tests are updated (moreTitle; the Earth tab; Pause, then Give up).
- Next: those 3 suites; the new tests from step 12; check the demos (js/tutorials.js) still run; screenshots of every
  menu page, the game, Pause and results in both themes (**nothing checked by eye yet**); then v114 + make_manifest +
  the full run; re-record the clip.

### Status: 2026-12-21, night
- All the quick suites pass (menu, fixes and back rewritten for the new menu), the demos too; a new `uxport` suite
  (34 checks): the map's colours as before in light and dark (main.col against main 61a5159c's values), Pause, Hint
  once a question and counted, personal bests (new / blocked by hints / the one to beat), the completion card, Review's
  dark red, History's Pause and Give up.
- Screenshots of every menu page and game screen, both themes (scratchpad port_shots.py, more_shots.py): fixed the Hint
  chip over the flat map's scale bar (it sits above it on flat maps: #mapwrap.flatmap), the ⌄ arrow over a More games
  page's Start, and a hint note left over from the last question or game.
- The "<country> menu" button also comes back after a country's second set (Belgium's regions, Spain's provinces) and
  after Learning mode's UK & Ireland countries view.
- Then: the Learning clip re-recorded (both themes), CACHE v114 + make_manifest, the full test run.

### Status: 2026-12-21, after the full run
- v114 built (CACHE gaia-quest-v114, make_manifest), the Learning clip re-recorded (both themes): commit 2f17d717.
- The first full run: 3970 passed, 4 failed. **perf startup** fails on main too (1554 ms on main against its 781 ms
  baseline: this machine, not the port). **maps:cn (Hebei > Beijing) and maps:kg (Vorukh > Batken Region)** were the
  tests, not the map: Chrome rounds a made-up click's clientX/Y down to whole pixels, and the new top row and box
  moved the map's canvas to another fraction of a pixel (top 82.58 px on main, 155.55 px now), so the test's tap
  landed up to 1 px off. Hebei's anchor and the Vorukh point are both less than half a pixel from a border at the
  whole-map view; at the exact points the map gives the right answers on both versions (same lon/lat, same part:
  mapview.js and the data are unchanged). Fix: tests/harness.js T.tap sets the exact point on the event.
- Seen while checking: in Learning mode (and every game) on a phone the new top row and box take 156 px at the top
  (was 83 px), so the map's area is 73 px shorter. Wide maps keep their scale (centred lower); tall ones (Chile...)
  are drawn about 10% smaller on a 390x844 phone. That's the approved M+ layout (the box at the top), but tell the user.
- The second full run (exact taps): 3971 passed, 3 failed: perf startup (the machine) and maps:ru "Arkhangelsk Oblast >
  Nenets": the test's point for a part with no anchor is the middle of its whole shape, and Arkhangelsk's (pulled
  north-east by Novaya Zemlya and Franz Josef Land) is on the coast just inside Nenets on main too; the rounded-down taps
  had landed on the right side by luck. Now in maps.js KNOWN, and the ru baseline is 82 (ru, cn, kg pass).
- Asked the user (2026-12-21): the smaller map: 1 a slimmer header (recommended: on wide screens the box in the top
  row beside Pause, slimmer everywhere), 2 the map under the box (old size and place; the box hides a strip), or
  3 keep it. Then their review; nothing merged or pushed until "go".

### Status: 2026-12-21, the user's phone test (round 2)
- The user tested on their phone (served from this PC: scratchpad phone_server.py, port 8080, no-cache) and asked for:
  Next floating at the bottom (it was inside the scrolling page: now a child of #setup); the menu globe not restarting
  its spin (one start time, mgT0); no flash of the last game's map (a given-up Asia, red) while another map loads
  (startGame clears state and hides #map, #mapwrap.swapping); **4a**: nothing stays chosen: the "<country> menu"
  button is gone, One country lists have a "Recent" group (prefs.recent: the last 3 country maps opened, with the set
  and region played); **Learn like Play**: The world (Globe / Flat switch) or One country (search, list, chip), then
  Discover, which plays the magnifying-glass zoom into the world or the country's map.
- Quick suite passes (menu and fixes tests updated) except perf startup (the machine).
- Still open: the smaller map (1 slimmer header / 2 map under the box / 3 keep).

### 2026-12-23: Play / Learn (v123, branch `learnmenu`)
- The user's rule: **Play has a score, Learn doesn't.** The main tabs are Play and Learn. Learn is three large tiles
  (#learnTiles), each its own page in #pgLearn (menuPage "learn", `learnPage`; openLearn): **Countries today**
  (#learnPanel, Learning mode), **History** (#tmPanel, the time machine's page) and **The Earth** (#earthPanel, with
  Rewind to Pangea). This replaces the Earth tab and the Time machine row in More games.
- Back: a chosen country, the page, the tiles. ‹ Menu on a map returns to the page it was opened from; a time machine
  game (Find the empire, Who's at war?, Pick the sides) to More games, where the scored history games stay.
- **When `overnight6` is merged:** its "Timelines and stories" row (it adds it to More games) moves to Learn › History
  (no score). *(Done 2026-12-24, on `overnight6`: main merged into it; the list is a page of its own, #storyPanel,
  opened from the top of History.)*
- Tests: tests/suites/learn.js.
