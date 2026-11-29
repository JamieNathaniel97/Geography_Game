# Stage 4 overnight run: review

(The summary goes here at the end of the run.)

## Decisions to check

- **Climate zones:** the Köppen-Geiger map for 1991-2020 (Beck et al. 2023, CC BY 4.0) at 0.1° (`data/earth/climate.png`, 185 KB); all 30 zones kept, coloured in five families (tropical greens, arid oranges, temperate yellows and light greens, cold blues and violets, polar greys, ice white), a few shades each, so the main groups read first. Each zone has a plain-English name and typical places (mine). Alternative: only the five main groups (A-E).

## Waiting for data

## Problems

## Packages installed

- rasterio (pip, with its dependencies), to read the GeoTIFF maps.

## Data sizes

- data/earth/climate.png: 185 KB (cached for offline use).

## Log

- Part 1, climate zones: built. The seafloor's raster code is now shared (loadRaster/drawRaster: one cuts out the land, the other keeps only the land).
