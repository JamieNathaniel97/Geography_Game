# The globe's detail while it spins (2026-12-13)

**The problem (the user):** turning the globe, the coastlines dropped in detail and islands flickered on and off. While
it moved, the globe drew the 1:110m map (8,246 points), which leaves out most small islands; when it stopped, the 1:50m
map (80,617 points in the topology) came back.

**What it does now** (the user chose options 2 and 3):

- **A middle level** (`js/geo.js`, `simplifyTopo`, `buildMid`): the 1:50m map simplified to 0.05° (about a fifth of a
  pixel with the whole globe on a phone). Built in the browser, in short steps, 1.5 s after the world map loads (about
  30 ms of work on a laptop): no extra download. It's simplified on the topology's shared arcs, so neighbouring countries
  still meet, and every arc keeps its 2 (or, for an arc that's a whole island, 3) most important points, so **no island
  or lake drops out**: 1,614 pieces of land, the same as the full map, with 28,129 points against 99,461. `GG.midLevel`;
  `GG.midReady` resolves when it's built.
- **Each device picks its level** (`js/mapview.js`, `spinLevel`, `drawLevel`, `landSet`): every draw of the main map at
  a new view is timed (a redraw at the same view reuses its paths, so doesn't count). As a gesture starts, the globe
  picks what to draw while it moves: the **full map** if its draws take under 14 ms (about 60 frames a second with time
  to spare), else the **middle level** while its draws take under 28 ms (about 30), else the 1:110m map as before.
  The medians are kept between visits (`localStorage` "gq-spin"), so a phone knows from its first spin. Standing still,
  zoomed in (k ≥ 4) or on a country's own map: always the full map, as before.
- Earth mode's land and sea masks, and the reserves on the globe, use the same level.

**Costs per spinning frame** on the laptop (tests/suites/perf.js, a new view each draw): 1:110m 3.6 ms, middle level
5.8 ms, full map 10.4 ms. A phone is perhaps 3 to 4 times slower: mid-range phones are likely to spin with the middle
level, recent ones with the full map.

**Not changed:** the relief shading (Terrain) still drops to 0.4 resolution while spinning (a softer picture, not
flicker); the splash's globe still uses the 1:110m map.

**Tests:** tests/suites/globe.js (the middle level keeps every piece, under 40% of the points, nothing inside out; which
level a draw uses; draws are timed), tests/suites/perf.js (a spin at each level).

**To check on a real phone:** spin the globe and watch the islands (Greece, the Philippines, the Caribbean). The level
the phone picked: `GG.spinTimes()` in the console (remote debugging).

## Islands vanishing again (2026-12-22)

**The problem (the user):** coastlines dropped out again while the globe turned, noticed after the UX port (v114). The
port wasn't the cause: v113 and v114 do the same on a slowed CPU (4x), and the drawing code hadn't changed.

**The cause:** once the middle level's draws took over 28 ms, a spin dropped to the 1:110m map. The middle level was only
timed while it was drawn, so it never got another chance, and the slow time was kept in `localStorage`, so reopening the
app didn't help.

**Now (v115):**

- A spin never draws less than the middle level once that's built. On a slowed CPU (4x) it takes about 43 ms a draw
  against 25 for the 1:110m map: less smooth on a slow phone, but nothing vanishes. (A lighter level at 0.15°, every
  island kept, was tried: 37 ms, not worth it.)
- Zoomed in a little (18 to 40 px a degree) the 1:10m coastlines stay while it turns if their draws take under 28 ms
  (`spinNear`); before, never. Too slow: the 1:50m map until it stops, as before.
- The draw as the globe stops is timed too, so a slow spell passes. Close-ups (k >= 4) no longer count as the full map's time.

**Superseded for the world map (2026-12-25):** its level goes by the zoom alone, moving or still, on any device (`drawLevel`);
`spinNear` is gone. What's above holds only for games whose map has no tiled levels.

**Not changed:** from 220 px a degree, the 1:10m level still stands in for the full-resolution coast while it turns.

**Tests:** tests/suites/spin.js. On a phone: `GG.spinTimes()`.
