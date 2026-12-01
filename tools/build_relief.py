"""Builds the terrain (shaded relief) layer from Natural Earth's shaded relief rasters.

  data/relief.jpg            4096x2048 whole world, from SR_50M. Used by the globe and the zoomed-out flat map.
  data/relief/<level>/x_y.jpg  512 px tiles from SR_HR (1:10m, 21600x10800) at two sharper levels,
                             8192 and 16384 px wide, for the zoomed-in flat map. Tiles that are all
                             flat ground or sea, or outside the flat map's 85N-60S, are skipped.
  data/relief/43200/x_y.jpg  the sharpest level, for zooming right in (drawn on the graphics card only, js/glraster.js):
                             600 px tiles of 5°, hill shading made here from NOAA's ETOPO 2022 heights at 30 arc-seconds
                             (about 1 km; public domain), in the same style (flat ground and sea white, only the shadows
                             drawn). Land only, and only tiles with some shading. `python tools/build_relief.py etopo`
                             makes just this level.
  data/relief/index.json     which tiles exist (a level with its own "tile" size is the graphics card's only).

The sources are greyscale plate carree images where flat ground and sea are about 206. They are
re-levelled so flat ground and sea are white (255): the app blends the layer over the map with
"multiply", so white changes nothing (sea stays clean) while shadowed slopes darken the land
colour underneath (classic hill shading).

Run from the repo root:  python tools/build_relief.py
"""
import json
import pathlib
import shutil
import urllib.request
import zipfile

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
DL = ROOT / "tools" / "downloads"
SOURCES = {
    "SR_50M": "https://naciscdn.org/naturalearth/50m/raster/SR_50M.zip",
    "SR_HR": "https://naciscdn.org/naturalearth/10m/raster/SR_HR.zip",
}
FLAT, CONTRAST, DARKEST = 206, 2.0, 105
WORLD_SIZE = (4096, 2048)
TILE = 512
TILE_LEVELS = [8192, 16384]  # widths; heights are half
LUT = [255 - min(255 - DARKEST, max(0, round((FLAT - v) * CONTRAST))) for v in range(256)]


def source(name):
    DL.mkdir(parents=True, exist_ok=True)
    z = DL / f"{name}.zip"
    if not z.exists():
        print("downloading", SOURCES[name])
        urllib.request.urlretrieve(SOURCES[name], z)
    folder = DL / name.lower()
    tif = folder / f"{name}.tif"
    if not tif.exists():
        zipfile.ZipFile(z).extractall(folder)
    Image.MAX_IMAGE_PIXELS = None
    return Image.open(tif).convert("L")


def main():
    data = ROOT / "data"
    world = source("SR_50M").resize(WORLD_SIZE, Image.LANCZOS).point(LUT)
    world.save(data / "relief.jpg", quality=82, optimize=True, progressive=True)
    print("relief.jpg", (data / "relief.jpg").stat().st_size // 1024, "KB")

    hr = source("SR_HR")
    out = data / "relief"
    if out.exists():
        shutil.rmtree(out)
    index = {"tile": TILE, "levels": []}
    for width in TILE_LEVELS:
        im = hr.resize((width, width // 2), Image.LANCZOS).point(LUT)
        names, total = [], 0
        (out / str(width)).mkdir(parents=True)
        for ty in range(width // 2 // TILE):
            for tx in range(width // TILE):
                lat_top = 90 - ty * TILE * 180 / (width // 2)
                lat_bottom = lat_top - TILE * 180 / (width // 2)
                if lat_bottom >= 85 or lat_top <= -60:  # outside the flat map (85N-60S)
                    continue
                tile = im.crop((tx * TILE, ty * TILE, (tx + 1) * TILE, (ty + 1) * TILE))
                if tile.getextrema()[0] >= 250:  # nothing but flat ground or sea
                    continue
                p = out / str(width) / f"{tx}_{ty}.jpg"
                tile.save(p, quality=80, optimize=True)
                names.append(f"{tx}_{ty}")
                total += p.stat().st_size
        index["levels"].append({"w": width, "h": width // 2, "tiles": names})
        print(f"level {width}: {len(names)} tiles, {total // 1024} KB")
    (out / "index.json").write_text(json.dumps(index, separators=(",", ":")), encoding="utf8")


ETOPO30 = "https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/30s/30s_surface_elev_gtif/ETOPO_2022_v1_30s_N90W180_surface.tif"
HD_W, HD_TILE = 43200, 600  # 120 px a degree, 5° tiles
# the hill shading: light from the north-west, 45° up, the slopes exaggerated (HD_Z); half from the heights lightly smoothed
# (the detail) and half from them smoothed more (the broad shapes of hills and valleys, as Natural Earth's levels show
# them); how much darker than flat ground a slope is drawn (flat = white, as the Natural Earth levels are re-levelled),
# easing off towards DARKEST. Matched by eye and by the land's average to the 16384 level (the Alps and the Rhine).
HD_Z, HD_CONTRAST, HD_SMOOTH = 6.0, 2.0, (0.7, 3.0)


def _blur(a, s):
    """Gaussian blur (s in cells): rows clamped at the edges, columns wrapping round the world."""
    import numpy as np
    r = int(3 * s); k = np.exp(-0.5 * (np.arange(-r, r + 1) / s) ** 2); k /= k.sum()
    p = np.pad(a, ((r, r), (0, 0)), mode="edge"); o = sum(k[i] * p[i:i + a.shape[0]] for i in range(2 * r + 1))
    p = np.pad(o, ((0, 0), (r, r)), mode="wrap"); return sum(k[i] * p[:, i:i + a.shape[1]] for i in range(2 * r + 1))


def etopo():
    import numpy as np
    import rasterio
    from rasterio.windows import Window
    tif = DL / "earth4" / "etopo" / "etopo30s.tif"
    if not tif.exists():
        print("downloading", ETOPO30); tif.parent.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(ETOPO30, tif)
    out = ROOT / "data" / "relief" / str(HD_W)
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    names, total = [], 0
    az, alt = np.radians(315), np.radians(45)
    flat = np.sin(alt)
    cell = 1 / 120 * 111320.0  # metres a cell, north-south
    with rasterio.open(tif) as r:
        assert r.width == HD_W and r.height == HD_W // 2, (r.width, r.height)
        for ty in range(HD_W // 2 // HD_TILE):
            r0 = ty * HD_TILE
            a, b = max(0, r0 - 12), min(r.height, r0 + HD_TILE + 12)  # (a margin for the smoothing)
            z = r.read(1, window=Window(0, a, r.width, b - a)).astype("float32")
            lat = 90 - (np.arange(a, b) + 0.5) / 120
            dx = cell * np.maximum(np.cos(np.radians(lat)), 0.02)[:, None]

            def shading(zz):
                gx = (np.roll(zz, -1, 1) - np.roll(zz, 1, 1)) / (2 * dx) * HD_Z  # (east: wraps round at 180°)
                gy = -np.gradient(zz, axis=0) / cell * HD_Z  # (rows run south: north is up)
                slope = np.arctan(np.hypot(gx, gy)); aspect = np.arctan2(-gx, gy)
                return np.sin(alt) * np.cos(slope) + np.cos(alt) * np.sin(slope) * np.cos(az - aspect)
            shade = 0.5 * shading(_blur(z, HD_SMOOTH[0])) + 0.5 * shading(_blur(z, HD_SMOOTH[1]))
            m = 255 - DARKEST
            v = 255 - m * np.tanh(np.clip((flat - shade) * HD_CONTRAST * 255, 0, None) / m)
            v[z <= 0] = 255  # (the sea, and land below sea level, left white)
            v = v[r0 - a:r0 - a + HD_TILE].astype("uint8")
            land = z[r0 - a:r0 - a + HD_TILE] > 0
            for tx in range(HD_W // HD_TILE):
                sl = slice(tx * HD_TILE, (tx + 1) * HD_TILE)
                if not land[:, sl].any():
                    continue
                tile = v[:, sl]
                if tile.min() >= 250:
                    continue
                f = out / f"{tx}_{ty}.jpg"
                Image.fromarray(tile, "L").save(f, quality=78, optimize=True)
                names.append(f"{tx}_{ty}"); total += f.stat().st_size
            print(f"  row {ty}: {len(names)} tiles so far, {total // 1024 // 1024} MB", flush=True)
    ix_path = ROOT / "data" / "relief" / "index.json"
    index = json.loads(ix_path.read_text(encoding="utf8"))
    index["levels"] = [l for l in index["levels"] if l["w"] != HD_W] + [{"w": HD_W, "h": HD_W // 2, "tile": HD_TILE, "tiles": names}]
    ix_path.write_text(json.dumps(index, separators=(",", ":")), encoding="utf8")
    print(f"level {HD_W}: {len(names)} tiles, {total // 1024} KB")


if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["etopo"]:
        etopo()
    else:
        main()
        if (DL / "earth4" / "etopo" / "etopo30s.tif").exists():
            etopo()
