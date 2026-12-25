# Tests

The real app, driven in headless Chrome at a phone's size (390 × 844), plus a few checks of the files. Run them after
every change; nothing is committed while one fails.

```
python tests/run.py                 the quick set, about 2 minutes
python tests/run.py --full          also every country map, about 30 minutes (before handing work back)
python tests/run.py earth menu      just those suites
python tests/run.py --maps at,es    just those country maps
python tests/run.py --online        also the live earthquake feed (needs the internet)
python tests/run.py -v              every check, note and metric
```

Needs Python 3 and Google Chrome (found in the usual places, or `--chrome PATH`, or the `CHROME` environment variable).
No other packages. It exits with 0 when everything passed.

## The suites (`tests/suites/`)

| Suite | What it checks |
| --- | --- |
| files (no browser) | every file in the offline cache (`sw.js`) exists, the page's scripts and styles exist, every script is cached, `sw-manifest.json` (the files' fingerprints: `python tools/make_manifest.py`) is up to date |
| smoke | the app starts; every world game starts on the globe and the flat map; a region game, Learning mode, Earth mode; the menu, stats and themes |
| menu | the Countries list; Belgium's and Spain's sets; a Belgium regions game; the stats tabs; Focus on Austria; South Africa's enclaves; Sweden's coats of arms; the US and Russia timelines |
| timelines | the timelines on countries' own maps (js/timelines.js): each one's years, captions, borders, cards and legend (`--timelines pe,cl`: only those) |
| stories | the stories on the time machine's map: every moment's year, caption, short text, flags, markers and states; the pane, open and short; islands; taps; Play (equal times, no stray colours, interruptions); how fast they draw (`--stories egypt,japan`: only those, a page each) |
| levels | the world map's levels of detail hold the same lakes and islands: big lakes at every zoom, today's Aral Sea and Lake Chad, more of the small ones as you zoom in and never fewer, the same moving as still, taps on small islands |
| storylist | Learn › History › Timelines and stories: everything is in the list; what opens from it, from an empire's card and from a country's; the ways back from each |
| fixes | a missed (red) country doesn't count as a guess; Ireland's own page and game; the Countries list is alphabetical; games use the ceremonial counties |
| back | the phone's back button closes one thing at a time (CloseWatcher, no history entries), then "Press back again to exit" |
| earth | Earth mode: the tab; plates and seas the right way round; taps on volcanoes, hotspots, named ridges and trenches, a boundary, the Ring of Fire, seas and plates on the globe and the flat map; the Layers panel; leaving and coming back |
| globe | the globe's fast paths (js/mapview.js, gpWrite) against d3.geoPath itself: every shape drawn on the globe, in 60 views, and the splash's globe in 40, must give d3's path commands, each point within a millionth of a pixel; and flat maps leave out only disputed areas wholly off screen (150 random views) |
| spin | the globe turning on a slow device: islands never vanish, a slow spell passes, and the 1:10m coastlines stay while it turns if they draw in time |
| coast | the full-resolution coast stays while the map moves: moved paths match fresh ones, a drag with slow tiles never drops to a coarser level, a pinch about the threshold does not flip it |
| sw | the real service worker: a first install caches the app's files and flags; a new version copies each file whose copy is right from the old cache (not downloading it), downloads one whose copy is wrong, and deletes the old cache |
| perf | how long the app takes to start, and one draw of the map in each main view, the same view again and at a new view each time (run on its own, after the others) |
| maps (`--full`) | each country map: every part opens its own card; names, unaccented names and capitals are accepted and no part takes another's; capital dots; flags; the tap test at the whole map and zoomed in (with the detail level) |
| quakes (`--online`) | the live earthquake module: the USGS feed, the cache, the offline fallback |

## The baseline (`tests/baseline.json`)

Suites also report **metrics**: counts, tap accuracy, timings. The runner compares each with the baseline:

- a number may not drop below its baseline (accuracy, parts, flags);
- a timing (a name ending "(ms)") may not be more than 30% and a millisecond slower (timings vary between runs: the
  small ones by up to half a millisecond). The perf suite does a second of busy work before each timing, so every draw
  is timed with the CPU at full speed; even so, timings taken while the laptop is busy with something else can fail:
  run the perf suite again when it's quiet;
- text must match.

`python tests/run.py --full --update-baseline` saves the current metrics as the new baseline. Only do that after checking
that a change in them is meant (for example, a country map rebuilt with more parts), and say so in the commit.

## How it works

`tests/run.py` starts a small web server (a separate process) that serves the repo. `/__test__<suite>.html` is
`index.html` with `tests/harness.js` and the suite added, so the suite drives the real app: it calls the app's own
functions (`GG.debug`, `GG.Earth`), clicks its buttons and taps its map. Each page opens in its own headless Chrome with
a fresh profile; three run at a time (`--jobs`). Suites report through `T.check`, `T.eq`, `T.metric` and `T.info`
(see `tests/harness.js`); a script error on the page is a fail. A page that fails is tried once more (a busy machine can drop
a request); a pass on the second try is shown as FLAKY with -v, so a test that keeps needing it can be looked at. Each page's messages are kept in `tests/.runs/`
(git-ignored) while it runs.

To add a test: a new `tests/suites/<name>.js` that calls `T.run(async () => { await T.ready(); ... })`, and its name
in `QUICK` in `tests/run.py` if it belongs in the quick set.
