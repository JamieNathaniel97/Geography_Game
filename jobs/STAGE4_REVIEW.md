# Stage 4 overnight run: review

(The summary goes here at the end of the run.)

## Decisions to check

- **Sea level:** a slider from -130 m to +70 m in 5 m steps, with buttons for the ice age (-120 m), today and all the ice melted (+70 m), in a bar like the month bar (top left; below it when the currents' months show). At a level, the land below it is drawn flooded (blue) and the sea floor above it dry (sand), from ETOPO 2022 heights at 0.1° (about 10 km, so the coasts are blocky zoomed in; `level.png` stores -150 to +104 m in 1 m steps). It starts at the ice age (remembered on the phone). A tap anywhere gives the level's story (seven bands, from the last ice age to all the ice melted: Doggerland, Beringia, Sundaland, Sahul; deltas and cities) and that spot's height, flooded or dry. Places below sea level today (the Caspian, the Dead Sea) aren't flooded unless the sea reaches them (a simple bathtub model: no barriers, no ice-sheet weight).

- **Drain the ocean:** NOAA's ETOPO 2022 (60 arc-second surface elevation, public domain; the GEBCO alternative has its own terms) shaded like relief (light from the north-west, slopes exaggerated 12 times) and tinted by depth, pale at the shelves to deep navy in the trenches. A world image at 0.1° for the globe and zoomed out, and 555 tiles at 2 arc-minutes (about 3.7 km) for the flat map zoomed in (loaded as they come on screen, then kept by the phone). The water fades away over about 2 seconds when it's switched on. With it on, the ridge and trench lines become thin guides. A tap gives the depth (to the nearest 100 m, from a 0.1° grid), the sea it's in (when Seas is on) and a comparison. The globe always uses the 0.1° image (finer tiles only on the flat map).

- **Rivers:** Natural Earth's 1:10m rivers and lake centrelines (public domain), its scale ranks 0-8 (935 rivers, each one's pieces joined under its English name; `data/earth/rivers.json`, 472 KB): the biggest at world zoom, more as you zoom in; the great rivers named along their lines. 34 great rivers have facts (length, flow, basin, where it ends, countries, a fact: mine, rounded); the Nile is called the longest "by most measurements". The rest have a short card. No basins (see Waiting for data).

- **Climate zones:** the Köppen-Geiger map for 1991-2020 (Beck et al. 2023, CC BY 4.0) at 0.1° (`data/earth/climate.png`, 185 KB); all 30 zones kept, coloured in five families (tropical greens, arid oranges, temperate yellows and light greens, cold blues and violets, polar greys, ice white), a few shades each, so the main groups read first. Each zone has a plain-English name and typical places (mine). Alternative: only the five main groups (A-E).

## Waiting for data

- **Drainage basins:** HydroBASINS isn't CC BY: it comes under WWF's own HydroSHEDS licence agreement (free for commercial use, but terminable "in the sole discretion of WWF", with indemnification and publicity clauses), so by the job's rule 6 it's skipped. The rivers layer is built without basins; a basin layer could drop in from another open source (or with the user's OK for HydroBASINS).

## Problems

- **The perf suite's startup time** fails more often tonight (1,050-1,870 ms against its 781 ms baseline, now and then passing). `main` (v89, without any stage 4 work) measures the same (1,055 ms against 1,066 on this branch, run one after the other), so it's the machine, not stage 4. Left as it is; the baseline may want updating on a quiet run.

## Packages installed

- pypdf (pip), to read HydroSHEDS's licence in its PDF documentation.

- rasterio (pip, with its dependencies), to read the GeoTIFF maps.

## Data sizes

- data/earth/climate.png: 185 KB (cached for offline use).
- data/earth/rivers.json: 472 KB (cached).
- data/earth/drain/world.jpg: 809 KB (cached); data/earth/depth.png: 1.2 MB (cached; taps only: could go coarser); data/earth/level.png: 557 KB (cached; for the sea-level slider).
- data/earth/drain/1/: 555 tiles, 5.3 MB in all (loaded when viewed, then kept; not in the install). Not in the preview (its 512-file limit): the preview has the world image only.

## Log

- Part 1, climate zones: built. The seafloor's raster code is now shared (loadRaster/drawRaster: one cuts out the land, the other keeps only the land).
- Part 2, rivers: built (Natural Earth). Basins skipped: HydroBASINS's licence (see Waiting for data).
- Part 3, drain the ocean: built (ETOPO 2022). The preview leaves out the finer tiles.
- Part 4, sea level: built. Fixed on the way: the globe drew transparent pixels of a coloured world image as black.
