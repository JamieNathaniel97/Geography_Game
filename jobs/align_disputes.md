# Terrain, borders and the disputed areas, lined up (2026-12-14)

**The problems (the user):** the terrain slipped off the land into the sea; disputed areas' outlines didn't sit on the
map's borders; their tap areas were too small; some could only be reached from a country's Focus map; highlights were
poor (Antarctica only partly highlighted when zoomed in); the world map was cluttered with dotted lines and there was
no way to switch them off; and a tap inside a disputed area opened the whole country's card with a line added, with the
whole country highlighted.

**The user's decisions:** (1) a Disputed chip, off at first on the world map and on for a country map, with disputes
still tappable when it's off; (2) "detail and accuracy the priority: don't artificially cut off terrain if it is not
accurate to do so" — so a more detailed map when zoomed in, and the terrain kept to the land as it really is; (3) a tap
in a disputed area shows only that area and its own card.

## What was wrong

- **Terrain:** not an offset (checked: ETOPO is cell-registered and both the CPU and graphics-card paths sample pixel
  centres). The shading comes from ETOPO's 1 km heights, blurred a little, and the coast it was laid on was the 1:50m
  map's (points about 5–10 km apart): zoomed in, shaded land showed out at sea, and real land was missing.
- **Disputed outlines:** made from Natural Earth's 1:10m breakaway areas and only roughly fitted to the 1:50m map's
  borders (`wshape`): in total 6,476 km of their outlines lay off the map's lines. On country maps the 1:10m shape was
  drawn over the map's own (different) lines.
- **Antarctica:** in the 1:50m data its mainland is a ring round the pole with the coast as a hole; the zoomed-in
  globe's culling measured only the outer ring, a small cap at the pole, so most pieces were dropped as out of view.

## What it does now

- **The world map's finer levels** (`tools/build_world_detail.py`; `js/mapview.js`, `TIERS`, `tierReady`):
  - **1:10m** (Natural Earth, simplified 0.001°) from 18 px a degree: `data/world-10m/`, 10° tiles, 462 tiles, 5.5 MB.
  - **Full resolution** (Natural Earth 1:10m fitted to GSHHG's full-resolution shoreline, about 100 m; simplified
    0.0008°) from 220 px a degree: `data/world-hd/`, 3° tiles, 3,166 tiles, 73 MB (the largest 870 KB: the Finnish archipelago; built in 55 minutes).
  - Every shape has the 1:50m map's id (the quiz countries' ids first, then the 1:50m shape it mostly covers), so
    colours, cards and taps work unchanged; the 1:10m map's few extra shapes (Gibraltar, the Spratlys, Scarborough
    Shoal, Bajo Nuevo, Serranilla, Clipperton, the Coral Sea Islands, the US Minor Outlying Islands) are grey territories
    with cards. Lakes are cut out of the land. Tiles load as they come near the screen (a ring of them ahead of a pan)
    and are cached as they're viewed (not part of the install); until the ones on screen are in, the level below
    shows. Taps (`landAt`, `greyAt`, the sea snap) use what's drawn. Earth mode's land and sea masks too.
  - **The same lakes and islands at every level** (2026-12-25, `tools/even_levels.py`): the 1:50m map lacked over 1,800 lakes and
    nearly 400 islands of 0.07° or more that the tiles have (`data/world-small.json`, drawn with it), and the 1:10m tiles
    those only the full resolution had (each tile's `small` list). Each is drawn once it's 2 px across (`smallNow`,
    `tierSet`), so nothing appears at a change of level. The Aral Sea and Lake Chad in `data/world-hd` are today's.
    A tile or index that doesn't come (offline, never viewed) is asked for again only after 20 s, not at every frame;
    a screen needing more tiles than a level keeps skips that level (they'd push each other out).
  - **Lighter outlines, and a level for the middle zooms** (2026-12-25, `tools/thin_levels.py`). The levels now: the 1:50m map
    thinned (`GG.midLevel`) below 18 px a degree; `data/world-mid.json` (the 1:10m tiles at 0.014°, all in one file, so none can be
    missing) from 18; the 1:10m tiles, thinned to 0.003°, from 42; full resolution, thinned to 0.0015°, from 220. The Islands game
    skips the middle one. The level goes by the zoom alone, never by whether the map moves. Each stretch of
    coast or border is thinned once for everything that uses it, so neighbours still meet; no polygon goes or changes place.
  - **Speed** (a laptop): the flat map keeps each tile's paths, so a frame at full resolution is about 10 ms even over
    the Finnish archipelago. The globe projects every point anew at each new view: 85 ms a frame there at full
    resolution against 7 at 1:10m, so while it turns the 1:10m level stands in, and the full resolution is drawn once
    it stops (its tiles load meanwhile). Below 40 px a degree a turning globe keeps the 1:50m map (many 1:10m tiles).
- **The terrain is kept to the land as drawn** (`drawFlat`, `drawGlobe`: a clip to the filled land): it can't shade the
  sea, and with the finer levels the land it shades is the real shape.
- **Disputed areas fitted to the lines they're drawn with** (`tools/build_disputes.py`, `tools/fit_disputes.py`): each
  area's own lines, plus stretches of 1:10m border the map hasn't got, are joined exactly to the map's lines and the
  map is cut along them, keeping the faces mostly inside the area. On the world map: `s50` (fitted to the 1:50m map:
  526 km off its lines in total, from 6,476), `s110` (to the 1:110m map, while the globe spins light), and the finer
  levels' own pieces (the tiles cut the areas out of the land, so they meet exactly). On each country map:
  `data/disputes/<map>.json`, fitted to its light level and, where its detail tiles cover the area, to those (the file
  records the map's fingerprint; tests/run.py checks it's up to date). Where a fit fails its check, the area's own
  shape is used (Bhutan's valleys on five neighbours' maps).
- **Taps** (`disputeAt`): inside an area as drawn; a speck's ring, or an area under 10 px across (it gets a ring too),
  within 16 px over the sea; over land, a ring within its drawn circle once zoomed in. A tap in an area opens its own
  card (governed by, claimed by, since when, why) with **only the area highlighted**, and a link to the card of the
  country or part it's on ("India's card ›"). On a country map where a whole part is disputed (Crimea, Guyana's west),
  the part's card is one tap further, through that link.
- **The Disputed chip** (Learning mode): the dotted outlines and rings on or off; off at first on the world map, on for
  a country map; each remembered (`dspWorld`, `dspMaps`). Off, the picked one still shows, and all can be tapped.
- **Antarctica:** a piece's cap is measured over all its rings (`capOf`).
- **Country maps' detail level at their edges** (`detailReady`): it used to be drawn only when the whole view was
  inside its index's `bounds`, so a country's edges (Sevastopol) never got detail. Now it's drawn inside a window and
  the light map outside it. The window is the loaded tiles' cells within `bounds`, less where a tile's shapes are cut
  off straight short of its cell (`cutSides`): on 73 maps the tiles stop short of `bounds` over land (San Marino's at
  12.40°E, cutting off Acquaviva's tip at 12.386°; Lesotho's hold little of South Africa), which showed as blank
  "sea" when zoomed in there; now the light map fills it. A coast that merely ends short of the cell keeps the cell
  (else the light map's coarser coast pokes out past the detail's cape: Crimea's west). At a cut the window stops
  1.5 px short (the tiles draw that edge as a line). Taps follow the same window (`detailIn`). The maps suite taps
  each part where it's drawn (`asDrawn`).

## Tests

`tests/suites/align.js` (quick set): the tiles' ids against the 1:50m map; the 1:10m and full-resolution levels drawn
and tapped at the Cyclades (flat and globe), 1:10m standing in while the globe turns, a tile that doesn't come not
asked for at every frame; no sea pixel changed by the terrain (Norway's fjords, flat and globe);
Antarctica highlighted all over when zoomed in; the chip, the card and its link; every area found from inside at the
whole world and zoomed in; rings found 10 px off over the sea (at least 90%). `tests/run.py` (files): the country maps'
fitted disputes up to date. `tests/suites/maps.js`: a part that's a disputed area opens the dispute's card with a link
to its own.

## Rebuilding

```
python tools/build_disputes.py          data/disputes.json (needs tools/downloads: Natural Earth 1:10m)
python tools/fit_disputes.py [maps]     data/disputes/<map>.json, after any country map is rebuilt
python tools/build_world_detail.py 10m  data/world-10m (a few minutes)
python tools/build_world_detail.py hd   data/world-hd (GSHHG full resolution in tools/downloads/gshhg; about an hour)
python tools/even_levels.py today       after either: today's Aral Sea and Lake Chad in data/world-hd
python tools/even_levels.py tiles       ...then the small lakes and islands in data/world-10m
python tools/even_levels.py far         ...then data/world-small.json (a minute and a half for all three)
python tools/thin_levels.py thin        ...then lighter outlines in data/world-10m and data/world-hd (once: index.json says it's done)
python tools/thin_levels.py mid         ...then data/world-mid.json
python tools/build_island_land.py       ...then the Islands game's pieces
```
