# Overnight run 6 – review

The queue is [OVERNIGHT6.md](OVERNIGHT6.md). The work is on branch `overnight6` in the worktree
`../Geography_Game-overnight6` and isn't pushed.

## Summary

(written in item Z)

## Sensitive timelines: user check before release

## Decisions to check

- **T0: stories play in the time machine**, on its world map of that year (Cliopatria drawn faintly behind), not on a
  country's own map. A country's story is opened from a "▶ <story title>" button on its Learning card on the world map
  (shown only where a story exists), from the new "Stories and timelines" list at the top of More games › History, and
  an empire's from "▶ Play its story" on its time-machine card. *Alternative:* country stories on the country's own map
  (but most stories reach past today's borders, so the world map fits better).
- **T0: ✕ on a story** opened from the list leaves you in the time machine (its own slider back); opened from a Learning
  card, ✕ takes you back to that card. *Alternative:* always back to where it was opened from.
- **T0: border pairs are stored in the timeline file** (`PAIRS = True` in its module) for maps whose own file has none
  (only `au-states.json` had them). Brazil's timeline still draws all of today's borders, as before; adding its pairs
  would show only the borders that existed each year (a small, visible improvement, left for the user to approve).

## Waiting for data

## Problems

## Per item

### S0 Setup (2026-12-19)

- C: had 125 GB free (the rule is 8 GB).
- Worktree `../Geography_Game-overnight6` on branch `overnight6`, made from main 610c6125.
- `tools/downloads` in the worktree is a **directory junction** to the main folder's `tools/downloads` (git-ignored),
  so builders find the shared downloads. **Before removing this worktree, delete the junction first with
  `rmdir tools\downloads`** (that removes only the link), so nothing follows it into the main folder's downloads.

### T0 One timeline engine (2026-12-19)

- **One engine, `js/timelines.js`**, three kinds, each a packed file in `data/timelines/<id>.json` listed in
  `data/timelines/index.json` (loaded on demand, not precached):
  - `parts` (a country map's own parts forming, joining, splitting, merging; US, Australia, Brazil),
  - `land` (land held over time on the country's own map; Russia), able to show several holders in their colours,
  - `story` (a guided story on the time machine's map: camera keyframes, captions, markers, holders with colours and
    dated historical flags, pieces and/or Cliopatria states, the world of that year drawn faintly behind).
- **Builder:** `tools/build_timelines.py` with one module per timeline in `tools/timelines/` (`tools/tlkit.py` holds the
  shape helpers: today's countries, Natural Earth provinces, the app's own map parts, Cliopatria's states, border pairs).
  `tools/build_ru.py` now writes `data/timelines/ru.json`; the old `data/ru-history.json` is gone.
- **app.js special cases removed** (`TL_MAX`, `tlKind`, `tlYear`, `setTimeline`, `setRuTimeline`, `AU_TL`, `BR_TL`,
  `isUnformed`, `tlBorders`, `joinYears`...); the app now calls `GG.Timelines.bar.openFor(map)` and asks it which parts
  hide, which are new and how they're filled.
- **Port proved:** the old and new apps (a detached copy of the S0 commit beside the new one) were shot at 5 years each
  of the US, Australia, Brazil and Russia, plus at open: **identical canvas pixel hashes** at every one, and identical
  labels, legends, taps, arrows and Play. Two small intended fixes: the arrows' labels on the US/Australia/Brazil bars
  now say "Previous/Next state to join" (they said "change"), and a part's card no longer adds a note naming itself.
- **Marker set** (drawn on the canvas, no image files): battle swords, capital, city, white flag, radiation symbol,
  treaty scroll, crown, ship, star, wall, a label, and a historical flag (from `data/flags/hist/`).
- **Tests:** new `timelines` suite (39 checks: every file sound, years in order, every part on its map, each stop draws
  under 50 ms and says its year, parts not yet formed can't be tapped, ‹ › and Play, the US/Russia wording, a tap on
  Lithuania in Russia's 1795) and `stories` suite (every story opens, each moment shows its caption and year and draws
  under 50 ms, taps, ‹ ›, ✕, Play, leaving the time machine ends it; vacuous until T1). Quick set: **610 passed, 1
  failed**, the known perf timing (world flat Europe 2.97 ms; it was 2.95 ms on the unchanged code, so it's this
  machine, not the change).
