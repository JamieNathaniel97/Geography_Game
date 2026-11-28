# Job: optimise the app (a whole-code efficiency pass)

Make Gaia Quest leaner and faster **without changing what it does or how it looks**. Written 2026-11-28 with the user, for
whichever model does it (the user may give it to Fable, claude-fable-5-2). **Start only when the user says so.**

## The app in brief

A map quiz and learning app: plain JavaScript, no build step, no framework, hosted on GitHub Pages as an installable
web app (PWA) that works offline. Read `PLAN.md` and `jobs/README.md` first.

- `index.html`, `css/app.css`; scripts loaded in order: `js/splash.js`, `names.js`, `stats.js`, `geo.js` (loading
  the map data), `mapview.js` (the canvas map: globe and flat, drawing, zoom, taps), `earth.js` (Earth mode),
  `app.js` (everything else: games, menus, cards, Learning mode), `history.js` (History games), `tutorial.js`.
  `vendor/` has d3, topojson-client and d3-geo-projection. `js/quakes-live.js` is written but not loaded yet.
- `sw.js`: the service worker (offline cache). `data/`: the map data (94.5 MB, 2,424 files), built by the scripts in
  `tools/` from sources in `tools/downloads/` (git-ignored; not on your machine unless downloaded).
- Sizes now: `app.js` 2,493 lines, `mapview.js` 1,509, `earth.js` 475, `geo.js` 430, `history.js` 404.

## Rules

1. **Work on a branch** (`optimise`), never on `main`. Small commits, one idea each, with a message saying what
   changed and the numbers before and after. **Don't push or merge**: the user reviews and says "go".
2. **Run the tests after every change**: `python tests/run.py` (about 2 minutes; see `tests/README.md`). Nothing is
   committed while a test fails. Run `python tests/run.py --full` (about 30 minutes, every country map) before
   handing back, and after anything touching map data, `mapview.js` or `geo.js`.
3. **Don't update the baseline** (`tests/baseline.json`) to make a test pass. A metric may only change if the change
   is meant and explained (e.g. a timing that got faster is fine: it passes anyway).
4. **What must not change:** what the user sees (screens, maps, colours, labels, wording, card facts), how anything
   behaves (taps, games, scoring, menus, the back button, offline use), the data's content and its credits and
   licences, the job files' decisions. If an improvement would change any of these, **don't do it: list it as a
   question for the user** in the results.
5. **Keep the setup:** plain scripts with the `GG` namespace, no bundler, no new libraries or frameworks, no
   TypeScript, still served as static files from GitHub Pages. Keep the code's comment style (plain English saying why).
6. When unsure whether something is used (code, CSS, a data file), search the whole repo, including `tools/` and the
   job files, before removing it; if still unsure, leave it and list it.
7. Bump `CACHE` in `sw.js` once, at the end, if any cached file changed.

## Where the gains probably are (in order)

Measured 2026-11-28; check them yourself first.

1. **The offline cache (biggest, for phones).** On install, `sw.js` downloads **135 files, 35.7 MB** (every country
   map, the History data, 14 fonts, the Learning clip in four versions), then about 900 flags. **On every release** (each
   `CACHE` bump) it downloads all of it again (`cache: "reload"`), keeping only the terrain tiles. Ideas, safest first:
   - keep unchanged files between versions (e.g. a manifest of file hashes made by a small script in `tools/`, so
     only changed files are fetched): no change in behaviour, a much smaller update;
   - the Learning clip: only the version for the phone's theme and format, not all four (check `clipSource`);
   - caching country maps, History data and flags when first used instead of at install **would change offline
     behaviour** (an unopened map wouldn't work offline): ask the user (rule 4), don't do it.
2. **Data sizes.** The biggest files: `ru-regions.json` 1.8 MB, `tribal-au.json` 1.55, `cn-provinces.json` 1.48,
   `uk-historic.json` and `uk-ceremonial.json` 1.3 each, `tribal-ca.json` 1.25, `cl-states.json` 1.0, `se-states.json`
   0.9; the detail tiles 38 MB (761 files); flags 14 MB (904 files; Mexico's coats of arms alone 4.3 MB). Check the
   coordinate precision and TopoJSON quantisation against what's drawn (the light maps are replaced by detail tiles when
   zoomed in), and image sizes against how big they're shown. Changes go in the build scripts (`tools/`), so a rebuild
   gives the same result; the `maps` suite's tap accuracy must not drop and the maps must look the same (compare
   screenshots at the whole map and zoomed in, light and dark).
3. **Startup.** All 10 scripts load before anything shows; `history.js`, `tutorial.js` and `earth.js` are only needed
   later and could load when first used, if nothing changes for the user. `geo.js` already loads the world map in
   batches. The `perf` suite measures the start (`startup (ms)`).
4. **Drawing.** The `perf` suite times one draw of each main view. **Measured on the test machine (2026-11-28): the
   globe at rest takes about 145 ms a draw** (Find, Learning and Earth modes alike), against about 19 ms while spinning
   (the lighter outlines) and under 1 ms for the flat world map (its shapes are cached as `Path2D`). So every time the
   globe settles after a spin or zoom, a phone may freeze for most of a second: probably the biggest win in the app
   (for example, caching the full-detail globe's paths for the current rotation, or drawing only what's in view, or
   drawing the detail in steps). Other likely costs: the globe redraws every shape and line
   each frame (light outlines while spinning); Earth mode on the globe redraws every layer and projects all 1,209
   volcanoes each frame; `drawOverlays` (rings, ovals, bubbles) runs on every frame. Caching what doesn't change between
   frames is the usual win. Phones are 5–10 times slower than the test machine, so small savings matter.
5. **Code structure.** `app.js` grew feature by feature: repeated patterns (14 `S.mode === "explore"` checks, many
   similar card builders and menu-panel switches), code for features since replaced, and CSS for elements that no longer
   exist. Tidy where it makes the code smaller and clearer without risk; splitting `app.js` into a few files is fine
   if every script stays a plain script and the tests pass. Don't rewrite working code just for style.

## What to hand back

A **Results** section at the end of this file:

- the numbers before and after: install download (MB and files), the update download for a release, the biggest data
  files, startup and draw times (the `perf` metrics), lines of code;
- the commits on `optimise`, one line each;
- anything not done and why, and the **questions for the user** (rule 4);
- the full test run's summary (`python tests/run.py --full`).

Then stop and tell the user it's ready for review.

## Results (2026-11-28)

Done on the `optimise` branch (17 commits, listed below), **not pushed or merged**. Nothing the user sees or does
changes: every map view compared pixel by pixel with `main` is identical, and so is every Learning card. A phone
downloads far less (an update now fetches only the files that changed), the globe draws about 10 times faster as it
turns and 60 times faster when it redraws standing still, and the map is ready more than twice as soon. Questions for
the user are at the end. After the review, the changes the user asked for, and the answers (see Answers); then merged
into `main` and pushed.

### The numbers, before -> after

**Downloads and storage** (what a phone downloads: GitHub Pages gzips text files):

| | before | after |
| --- | --- | --- |
| first install (Chrome, Android) | 17.8 MB, 462 files | **10.9 MB**, 460 files (12.1 MB on a browser without webm) |
| each later release | everything again: 17.8 MB, 462 files | **only the files that changed**: a release changing app.js, index.html and app.css about 0.08 MB; this release (v83, which repacks every map file) 3.8 MB, 58 files |
| the offline cache on the phone | 38.1 MB | 21.2 MB |
| `data/` in the repo | 94.5 MB | 56.8 MB (detail tiles 38.4 -> 16.3 MB, flags 14.0 -> 11.8 MB) |

**The biggest data files** (raw, and as downloaded):

| file | before | after |
| --- | --- | --- |
| ru-regions.json | 1.80 MB (615 KB) | 0.83 MB (318 KB) |
| tribal-au.json | 1.55 MB (308 KB) | 0.72 MB (196 KB) |
| cn-provinces.json | 1.48 MB (490 KB) | 0.64 MB (242 KB) |
| uk-historic.json | 1.34 MB (373 KB) | 0.64 MB (200 KB) |
| uk-ceremonial.json | 1.31 MB (366 KB) | 0.62 MB (195 KB) |
| tribal-ca.json | 1.25 MB (266 KB) | 0.82 MB (187 KB) |
| cl-states.json | 1.01 MB (285 KB) | 0.36 MB (124 KB) |
| se-states.json | 0.90 MB (272 KB) | 0.36 MB (125 KB) |
| Mexico's coats of arms (31) | 4.38 MB | 2.18 MB |

**Speed** (one draw of the map, timed the `perf` suite's way; phones are 5–10 times slower). Each row's two numbers
were timed back to back, old and new two or three times each; the rows come from three such sets at different times of
day, and the laptop's speed swung by up to 1.7 times today (for the old code and the new alike), so compare within a
row.

| one draw of the map | before | after |
| --- | --- | --- |
| the globe standing still (Find; any redraw without a move: a tap, an answer, a card) | 136–138 ms | **2.1–2.2 ms** |
| the globe standing still, Learning mode | 177–184 ms | 3.8–4.0 ms |
| Earth mode on the globe, every layer, standing still | 142–143 ms | 3.1–3.2 ms |
| the globe at a new view each draw: each frame of a slow turn or zoom, and the first once it stops | 249 ms | **25–32 ms** |
| the globe while spinning (the lighter outlines), a new view each frame | 32 ms | 6.6–6.9 ms |
| Earth mode on the globe, every layer, a new view each draw | 245 ms | 24–25 ms |
| the world flat map, Find | 0.95–0.96 ms | 0.70–0.76 ms |
| the world flat map zoomed into Europe (Learning mode: the disputed areas) | 3.5–3.6 ms | 1.5–1.8 ms |
| the UK's historic counties | 7.3–7.4 ms | 0.3–0.4 ms |
| Earth mode on the flat map, every layer | 1.4–1.75 ms | 1.5–2.0 ms (the same: its code didn't change) |
| Russia's map | 0.2–0.35 ms | 0.3–0.35 ms (the same) |

**The start** (headless Chrome, the CPU profiler): the map was ready about 3.8 s after the scripts started; now
1.4–1.6 s. The splash used to draw its globe with d3 sixty times a second, 2.75 s of the start's work; now 0.4 s.
(Before the scripts can start, the page waits for the Google Fonts stylesheet: 0.2 s usually, up to 5.4 s at times
today, for the old app and the new alike: question 6.)

**Lines of code** (the app's own: js/, sw.js, css/, index.html): 6,669 -> 7,100. app.js 2,493 -> 2,471; mapview.js
1,509 -> 1,908 (the fast globe paths: about 380 lines, a port of d3's own steps); geo.js 430 -> 468; sw.js 89 -> 119;
app.css 471 -> 448. New: tools/geopack.py (128), tools/make_manifest.py (70), tests/suites/globe.js (102) and
tests/suites/sw.js (50).

### What was done (the commits on `optimise`)

1. `82cf9d8` The globe's paths drawn fast (`gpWrite`: d3's orthographic pipeline redone on unit vectors, giving the
   same path commands) and kept while it stands still (`globePath`); Chrome's slow closePath worked round.
2. `c07fd29` Offline cache: an update copies each unchanged file from the phone's cache (fingerprints in
   sw-manifest.json, checked against the copy's own bytes) and downloads only the rest.
3. `7cd4a76` The fingerprints are of the files as GitHub Pages serves them (LF line endings).
4. `407fd97` Faster start: the splash draws its globe the fast way, and loading pauses after 8 ms of work instead of
   every 12 shapes.
5. `cbd487a` Earth mode and the big polygons (Antarctica) on the globe: the rest of d3's work done the fast way.
6. `6075bb3` Terrain on the globe: the relief picture kept while the view doesn't change (51 -> 3 ms a redraw).
7. `e2b4ec2` Mexico's coats of arms fitted into 960 x 640 like the other flags (4.4 -> 2.2 MB).
8. `8d1da04` Tests: a suite name that doesn't exist stops the run at once.
9. `bcd6ac4` Offline cache: the Learning clip in just the format the browser plays (both themes kept).
10. `1f2cad8` Loading: the same bounds and centres no longer worked out twice (world loading work 380 -> 275 ms).
11. `255299c` Removed: the US-states-on-the-world-map code (turned off long ago) and the old menu's CSS.
12. `31cd58a` app.js: one table of loaded maps instead of 19 variables and two long chains.
13. `4143da7` Flat maps leave out disputed areas wholly off screen (the UK view: 6 -> 0.35 ms a frame).
14. `c738f10` Map files with their coordinates packed small (tools/geopack.py; the app unpacks them to the same numbers).
15. `2f05b69` CACHE gaia-quest-v83 (the one bump: the commits after it are covered by it, as nothing is released yet).
16. `b52e3c4` The globe's kept paths (about 1 MB) freed when switching to the flat map.
17. These results.

**New release step:** bump `CACHE` in sw.js **and run `python tools/make_manifest.py`** (the tests fail while the
fingerprints are out of date). Noted in sw.js, README.md and jobs/README.md. Map files are written packed: a new builder
writes through `geopack.dumps`, and a script reading a map file uses `geopack.load` (README.md).

### How "nothing changes" was checked

- **Pixels:** the map canvas in 37 views (globe and flat; Find, Learning and Earth modes; terrain; from the whole world
  down to Vatican City; a region's mask; a tapped country; disputed areas; detail tiles; 10 country maps), light and
  dark, and 10 splash frames: all identical to `main`, pixel for pixel.
- **Learning cards:** all 1,255 (every part of every country map and every country) have the same name, line, facts,
  more facts and flag.
- **The globe's paths:** tests/suites/globe.js draws every shape on the globe in 60 views (433,680 pieces) and the
  splash's globe in 40, the old way (d3) and the new: the same commands, every point within a millionth of a pixel.
- **Data:** all 810 packed files unpack in the app to exactly the old values; the loader's anchors, bounds and sizes for
  the world and 14 country maps are the same numbers; rebuilding Belgium (both sets) gives byte-identical files.
- **Offline:** tests/suites/sw.js installs the real service worker twice and checks what's copied and what's downloaded.

### Not done, and why

- **`drawOverlays`** (island ovals, rings, bubbles: brief item 4): 0.6 ms of the globe's 2–4 ms still draw, 0.8 ms of
  the flat map's 1 ms. On the flat map that's the canvas drawing about 30 dashed ovals one at a time (merging them would
  change how overlapping ovals look). On the globe it's d3 projecting about 1,000 oval points a frame; the matrix the
  globe's paths use would save about 0.4 ms a frame (about 6% of a spinning frame), but needs another pixel-by-pixel
  check: a next step if wanted.
- **Terrain on the globe at a new view** still takes about 22 ms (the relief worked out pixel by pixel); faster ways
  give slightly different rounding, so the picture would change by a shade here and there.
- **Loading history.js, tutorial.js and earth.js only when needed:** about 65 KB of the 400 KB of scripts (d3 is
  280 KB); the saving is a few milliseconds, and the History and Earth menus would then wait for a download.
- **Country maps as TopoJSON** (shared borders stored once): packing gave most of the saving; a topology would mean a
  new format and loader for every map.
- **One card builder for every country map:** the 20 builders differ in their wording; merging them is a rewrite that
  risks the cards' text.
- **The other flag folders:** already within 960 x 640 (only Mexico's were bigger).
- **The perf baseline** (tests/baseline.json) is not updated (rule 3): see question 1.

### Questions for the user

1. **The perf baseline** still holds the old timings (the globe 146 ms), so it no longer catches a slowdown.
   `python tests/run.py --full --update-baseline` would save the new ones, and the new "at a new view" metrics. Two
   things first. (a) The timings swing with how busy the laptop is (today the old code too ran 1.7 times slower for a
   while), and 1–3 ms timings with a 30% allowance will fail on a slow day. (b) A quick draw timed after other quick
   work runs while the CPU is still at a low clock, but after heavy work at full speed. That's why the perf suite
   showed the new code's flat maps about 0.3 ms slower than the old code's, whose slow globe draws ran just before:
   timed with the CPU warmed up first, they're the same or faster (the table above). A second of busy work before each
   timing in tests/suites/perf.js would fix (b). Add that, widen the allowance, then save the baseline?
2. **Offline after an update:** files you've viewed but that aren't part of the install (detail tiles, other countries'
   flags, portraits) are still dropped at each update, as before. They could now be kept when unchanged (the
   fingerprints make it safe), so more stays offline. Keep them?
3. **Caching maps only when first opened** (a smaller first install, but an unopened map wouldn't work offline): not
   done (rule 4). Want it?
4. **Mexico's coats of arms** were made smaller (960 x 640, like the other flags). They look the same at every size the
   app shows them; a big tablet's three-to-a-row flag grid comes closest to the new limit. Keep, or go back?
5. **Found, not changed:** on the wrapping world flat map, disputed areas are drawn on only one copy of the world, so
   panning past the date line shows the next copy without them. Fix it?
6. **Found, not changed:** the Google Fonts stylesheet holds up the app's scripts until it arrives (up to 5.4 s on a
   slow connection today; after the first visit the service worker serves it from the phone). Loading it without
   holding up the scripts would change how the text first appears (a moment in a stand-in font). Leave it?

### Answers (2026-11-28, after the review)

The user's answers, and what was done. Then **merged into `main` and pushed** (the user's "go").

1. *Explain*, then *yes*: `e5df060`, the perf suite does a second of busy work before each timing (so every draw is
   timed with the CPU at full speed), and a timing may be 30% and a millisecond slower than its baseline (was half a
   millisecond: small timings vary by up to half a millisecond between runs). `3865b21`, the new baseline (startup
   4,339 -> 781 ms, the globe 145.7 -> 2.29 ms, and the four "at a new view" timings added).
2. *Yes, keep:* `6497578`. An update keeps each file viewed on the phone (detail tiles, flags, portraits, Earth mode's
   notes) while it hasn't changed. sw-manifest.json now fingerprints every file the app can fetch (2,083 files: about
   33 KB downloaded with each update instead of 17 KB).
3. *All maps should be accessible offline:* they are: every map is part of the install. Nothing changed.
4. *Is there a difference in how they look?* Not a visible one: at the sizes the app shows them, on white, the average
   difference is 1–2 out of 255 per colour, and fewer than 1 pixel in 20,000 differs by more than an eighth (single
   pixels on fine lines); side by side, the worst (Jalisco) looks the same. *Keep:* kept.
5. *Yes, fix it:* `4de7d7e`, the disputed areas on every copy of the world map, and taps on them; then, also asked for,
   `ff9148d`: the History games' marks (and the airports' insets), which had the same problem.
6. *Option A:* `4210cb4`, Barlow served from fonts/ (Google's own files and rules), not from Google: the app no longer
   waits on Google to start, and the text is right offline from the first install. The install grows by 226 KB (the 15
   font files: about 11.1 MB in all). Pixels identical: the 78 map views, and the menu and Learning cards.

### The full test run

`python tests/run.py --full` on the final code (`b52e3c4`): **666 passed, 0 failed** (44 pages, 479 s), the perf
suite's timings included. An earlier full run, before the last commit, had 664 passed and 2 failed: the two flat-map
timings against the old baseline, which the old code fails too on a slow hour (question 1).
After the review's changes (`4de7d7e`): **678 passed, 0 failed** (44 pages, 514 s).
After all of them, saving the new baseline (`3865b21`): **680 passed, 0 failed** (44 pages, 422 s).
