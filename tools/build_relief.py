"""Builds the terrain (shaded relief) layer.

Every level now comes from one hill shading, made here from NOAA's ETOPO 2022 heights at 30 arc-seconds (about 1 km;
public domain): the sharpest level at full size, and the others (and data/relief.jpg) the same shading averaged down. So
zooming in only adds detail and nothing moves (Natural Earth's shaded relief, which the coarser levels came from before,
sat a few km off ETOPO and was shaded differently: the terrain jumped as the levels changed).
  python tools/build_relief.py           all of it (ETOPO is downloaded first if need be: 1.6 GB)
  python tools/build_relief.py etopo     only the sharpest level and the averaged shading (relief21600.npy)
  python tools/build_relief.py levels    only the coarser levels and relief.jpg, from relief21600.npy
  python tools/build_relief.py natural   the old way, from Natural Earth (no 43200 level)

The old way's notes:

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
HALF = DL / "earth4" / "etopo" / "relief21600.npy"
# the hill shading: light from the north-west, 45° up, the slopes exaggerated (HD_Z); half from the heights lightly smoothed
# (the detail) and half from them smoothed more (the broad shapes of hills and valleys, as Natural Earth's levels show
# them); how much darker than flat ground a slope is drawn (flat = white, as the Natural Earth levels are re-levelled),
# easing off towards DARKEST. Matched by eye and by the land's average to the 16384 level (the Alps and the Rhine).
HD_Z, HD_CONTRAST, HD_SMOOTH = 6.0, 2.0, (0.7, 3.0)


def _blur(a, s):
    """Gaussian blur (s in cells): rows clamped at the edges, columns wrapping round the world."""
    import numpy as np
    if s <= 0:
        return a
    r = max(1, int(3 * s)); k = np.exp(-0.5 * (np.arange(-r, r + 1) / s) ** 2); k /= k.sum()
    p = np.pad(a, ((r, r), (0, 0)), mode="edge"); o = sum(k[i] * p[i:i + a.shape[0]] for i in range(2 * r + 1))
    p = np.pad(o, ((0, 0), (r, r)), mode="wrap"); return sum(k[i] * p[:, i:i + a.shape[1]] for i in range(2 * r + 1))


def shade_grid(z, ppd, lat_top, zf, smooth=None):
    """The hill shading of a grid of heights (ppd cells a degree, its top edge at lat_top, whole rows round the world):
    flat ground and sea 255, shadows darker; zf exaggerates the slopes."""
    import numpy as np
    az, alt = np.radians(315), np.radians(45)
    cell = 111320.0 / ppd
    lat = lat_top - (np.arange(z.shape[0]) + 0.5) / ppd
    dx = cell * np.maximum(np.cos(np.radians(lat)), 0.02)[:, None]

    def shading(zz):
        gx = (np.roll(zz, -1, 1) - np.roll(zz, 1, 1)) / (2 * dx) * zf  # (east: wraps round at 180°)
        gy = -np.gradient(zz, axis=0) / cell * zf  # (rows run south: north is up)
        slope = np.arctan(np.hypot(gx, gy)); aspect = np.arctan2(-gx, gy)
        return np.sin(alt) * np.cos(slope) + np.cos(alt) * np.sin(slope) * np.cos(az - aspect)
    s1, s2 = smooth or HD_SMOOTH
    shade = 0.5 * shading(_blur(z, s1)) + 0.5 * shading(_blur(z, s2))
    m = 255 - DARKEST
    v = 255 - m * np.tanh(np.clip((np.sin(alt) - shade) * HD_CONTRAST * 255, 0, None) / m)
    v[z <= 0] = 255  # (the sea, and land below sea level, left white)
    return v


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
    half = np.full((HD_W // 4, HD_W // 2), 255, "uint8")  # (the shading averaged 2x2: the source of the other levels)
    az, alt = np.radians(315), np.radians(45)
    flat = np.sin(alt)
    cell = 1 / 120 * 111320.0  # metres a cell, north-south
    with rasterio.open(tif) as r:
        assert r.width == HD_W and r.height == HD_W // 2, (r.width, r.height)
        for ty in range(HD_W // 2 // HD_TILE):
            r0 = ty * HD_TILE
            a, b = max(0, r0 - 12), min(r.height, r0 + HD_TILE + 12)  # (a margin for the smoothing)
            z = r.read(1, window=Window(0, a, r.width, b - a)).astype("float32")
            v = shade_grid(z, 120, 90 - a / 120, HD_Z)[r0 - a:r0 - a + HD_TILE]
            half[r0 // 2:(r0 + HD_TILE) // 2] = np.round(v.reshape(HD_TILE // 2, 2, HD_W // 2, 2).mean((1, 3))).astype("uint8")
            v = np.round(v).astype("uint8")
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
    np.save(HALF, half)
    ix_path = ROOT / "data" / "relief" / "index.json"
    index = json.loads(ix_path.read_text(encoding="utf8"))
    index["levels"] = [l for l in index["levels"] if l["w"] != HD_W] + [{"w": HD_W, "h": HD_W // 2, "tile": HD_TILE, "tiles": names}]
    ix_path.write_text(json.dumps(index, separators=(",", ":")), encoding="utf8")
    print(f"level {HD_W}: {len(names)} tiles, {total // 1024} KB")


def levels():
    """The coarser tile levels (TILE_LEVELS, 512 px tiles) and the whole-world relief.jpg, all from ETOPO like the sharpest
    level, so they sit exactly under it: at each size, the sharp shading averaged down (relief21600.npy, made by etopo():
    the texture of the hills) darkened by the shading of the heights averaged to that size (the broad shapes, which the
    averaging alone washes out). Matched in tone to the Natural Earth relief the app had before."""
    import numpy as np
    import rasterio
    from rasterio.enums import Resampling
    Image.MAX_IMAGE_PIXELS = None
    data = ROOT / "data"
    half = Image.fromarray(np.load(HALF), "L")
    tif = DL / "earth4" / "etopo" / "etopo30s.tif"

    def level(width):
        ppd = width / 360
        fine = np.asarray(half.resize((width, width // 2), Image.LANCZOS), "float32")
        with rasterio.open(tif) as r:
            z = r.read(1, out_shape=(width // 2, width), resampling=Resampling.average).astype("float32")
        zf = LV_Z * (ppd / 11.4) ** -0.22  # (gentler at finer sizes, where the slopes come out steeper)
        out = np.empty((width // 2, width), "uint8")
        for r0 in range(0, width // 2, 512):  # (in bands, with a margin for the smoothing)
            a, b = max(0, r0 - 4), min(width // 2, r0 + 512 + 4)
            broad = shade_grid(z[a:b], ppd, 90 - a / ppd, zf, smooth=(0, 0.8))[r0 - a:r0 - a + 512]
            d = (255 - fine[r0:r0 + 512]) * LV_FINE + (255 - broad) * LV_BROAD
            out[r0:r0 + 512] = np.clip(np.round(255 - d), DARKEST, 255).astype("uint8")
        return Image.fromarray(out, "L")

    world = level(WORLD_SIZE[0])
    world.save(data / "relief.jpg", quality=82, optimize=True, progressive=True)
    print("relief.jpg", (data / "relief.jpg").stat().st_size // 1024, "KB")
    out = data / "relief"
    ix_path = out / "index.json"
    index = json.loads(ix_path.read_text(encoding="utf8")) if ix_path.exists() else {"tile": TILE, "levels": []}
    index["tile"] = TILE
    done = []
    for width in TILE_LEVELS:
        im = level(width)
        names, total = [], 0
        shutil.rmtree(out / str(width), ignore_errors=True); (out / str(width)).mkdir(parents=True)
        for ty in range(width // 2 // TILE):
            for tx in range(width // TILE):
                tile = im.crop((tx * TILE, ty * TILE, (tx + 1) * TILE, (ty + 1) * TILE))
                if tile.getextrema()[0] >= 250:  # nothing but flat ground or sea
                    continue
                f = out / str(width) / f"{tx}_{ty}.jpg"
                tile.save(f, quality=80, optimize=True)
                names.append(f"{tx}_{ty}"); total += f.stat().st_size
        done.append({"w": width, "h": width // 2, "tiles": names})
        print(f"level {width}: {len(names)} tiles, {total // 1024} KB")
    index["levels"] = done + [l for l in index["levels"] if l.get("tile")]
    ix_path.write_text(json.dumps(index, separators=(",", ":")), encoding="utf8")


# the coarser levels' mix (levels()): how strongly the averaged sharp shading and the broad shading darken the ground, and
# the broad shading's slope exaggeration at the world image's size
LV_FINE, LV_BROAD, LV_Z = 0.9, 0.3, 10.0


if __name__ == "__main__":
    import sys
    what = sys.argv[1:]
    if what == ["natural"]:
        main()
    elif what == ["etopo"]:
        etopo()
    elif what == ["levels"]:
        levels()
    else:
        etopo(); levels()
