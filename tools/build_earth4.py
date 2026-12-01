"""Builds Earth mode's stage 4 data (jobs/geoscience.md, jobs/STAGE4_OVERNIGHT.md) into data/earth/:

  climate.png   the Köppen-Geiger climate zones, 1991-2020 (Beck et al. 2023, Scientific Data 10, 724; CC BY 4.0), at
                0.1 degrees, 3600 x 1800, north at the top, from 180°W: each pixel's grey level is the zone's number
                (1-30, as in the dataset's legend.txt: 1 Af ... 30 EF), 0 for the sea. The app colours and names them.

  rivers.json   Natural Earth's rivers and lake centrelines (1:10m, public domain), scale ranks 0-8, each river's pieces
                joined under its English name, simplified; with its rank (for thinning) and, for the great rivers, the
                facts in earth4_facts.RIVERS

  drain/        the ocean floor without the water ("Drain the ocean"): NOAA's ETOPO 2022 (60 arc-second surface
                elevation, public domain) shaded like relief and tinted by depth: world.jpg (0.1°, 3600 x 1800) and
                1/<tx>_<ty>.jpg tiles (2 arc-minutes, 10° x 10° each, 300 x 300 px, only where there's sea), with
                1/index.json listing them
  depth.png     the sea's depth at 0.1° for taps: grey level = depth / 100 m (0-254), 255 on land
  level.png     the height near sea level at 0.1° for the sea-level slider: grey level = height + 150 m (0-254, so -150
                m to +104 m, clamped)

  ice.json      today's glaciers, ice caps and ice shelves (Natural Earth 1:50m, public domain), and the ice sheets of the
                last ice age (earth4_facts.LGM, drawn by hand from the standard maps; Greenland, Antarctica and Iceland
                grown out to their shelves)

Downloads go to tools/downloads/earth4/ (git-ignored), fetched if missing. Needs rasterio (pip install rasterio).
  python tools/build_earth4.py [climate ...]
"""
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "tools" / "downloads" / "earth4"
OUT = ROOT / "data" / "earth"
KOPPEN = "https://ndownloader.figshare.com/files/61012822"  # koppen_geiger_tif.zip (figshare 21789074, CC BY 4.0)


def fetch(url, path):
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        print("   fetching", path.name)
        subprocess.run(["curl", "-sSL", "--fail", "-o", str(path), url], check=True)
    return path


def rivers():
    import json
    sys.path.insert(0, str(ROOT / "tools"))
    import geopack
    import earth4_facts as F
    from build_earth import rnd
    from shapely.geometry import shape, mapping
    from shapely.ops import unary_union, linemerge
    src = fetch("https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_rivers_lake_centerlines.geojson",
                SRC / "hydro" / "ne_10m_rivers_lake_centerlines.geojson")
    fs = json.loads(src.read_text(encoding="utf8"))["features"]
    groups = {}
    for f in fs:
        p = f["properties"]
        if p["scalerank"] > 8 or not f["geometry"]:
            continue
        name = (p.get("name_en") or p.get("name") or "").strip()
        key = name or f"#{p.get('rivernum')}"
        g = groups.setdefault(key, {"name": name, "rank": 99, "geoms": []})
        g["rank"] = min(g["rank"], int(p["scalerank"])); g["geoms"].append(shape(f["geometry"]))
    feats, found = [], set()
    for key, g in groups.items():
        geom = linemerge(unary_union(g["geoms"])) if len(g["geoms"]) > 1 else g["geoms"][0]
        geom = geom.simplify(0.01 if g["rank"] <= 4 else 0.02, preserve_topology=False)
        if geom.is_empty:
            continue
        props = {"name": g["name"], "rank": g["rank"]}
        fact = F.RIVERS.get(g["name"])
        if fact:
            props.update(fact); found.add(g["name"])
        feats.append({"type": "Feature", "geometry": mapping(geom), "properties": props})
    feats.sort(key=lambda f: -f["properties"]["rank"])  # (small first: the great rivers drawn on top)
    missing = [k for k in F.RIVERS if k not in found]
    out = OUT / "rivers.json"
    out.write_text(geopack.dumps(rnd({"type": "FeatureCollection", "features": feats}), ensure_ascii=False, separators=(",", ":")), encoding="utf8")
    print(f"   rivers.json: {out.stat().st_size // 1024} KB, {len(feats)} rivers; facts for {len(found)}; not found: {missing}")


ETOPO = "https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/60s/60s_surface_elev_gtif/ETOPO_2022_v1_60s_N90W180_surface.tif"


def _relief_rgb(z, cell_deg, lat):
    """Depth-tinted, hill-shaded colours for an elevation grid (north at the top): the sea floor from pale (shallow) to
    deep navy (the trenches); land a pale sand (cut out by the app, it only shows along the coast's edge)."""
    import numpy as np
    # hill shading: light from the north-west, the slopes exaggerated (the ocean floor is gentle at this scale)
    dy = cell_deg * 111320.0
    dx = dy * np.maximum(np.cos(np.radians(lat))[:, None], 0.05)
    gy, gx = np.gradient(z.astype("float32"))
    gx, gy = gx / dx * 12, -gy / dy * 12  # (east and north slopes)
    az, alt = np.radians(315), np.radians(40)
    slope = np.arctan(np.hypot(gx, gy)); aspect = np.arctan2(-gx, gy)
    shade = np.sin(alt) * np.cos(slope) + np.cos(alt) * np.sin(slope) * np.cos(az - aspect)
    shade = np.clip(shade, 0, 1)
    # the depth tint (a smooth ramp in four stops)
    d = np.clip(-z / 7000.0, 0, 1.25)
    stops = np.array([[0, 205, 236, 244], [0.08, 128, 196, 222], [0.35, 52, 128, 182], [0.75, 18, 58, 120], [1.25, 6, 20, 58]], "float32")
    rgb = np.stack([np.interp(d, stops[:, 0], stops[:, k]) for k in (1, 2, 3)], -1)
    rgb = rgb * (0.62 + 0.55 * shade[..., None])
    land = z >= 0
    rgb[land] = (226, 216, 190)
    return np.clip(rgb, 0, 255).astype("uint8")


# the sea-level slider's steps (js/earth.js LEVEL_EDGES is the same list): fine near today's level, coarser further off,
# from the deepest trench to above the highest peak. level.png's code i: a height from LEVEL_EDGES[i] to LEVEL_EDGES[i+1].
LEVEL_SEGS = [(-10500, -2000, 500), (-2000, -500, 100), (-500, -150, 25), (-150, -50, 5), (-50, 50, 1), (50, 200, 5),
              (200, 500, 25), (500, 2000, 100), (2000, 6500, 500)]
LEVEL_EDGES = [v for a, b, s in LEVEL_SEGS for v in range(a, b, s)] + [LEVEL_SEGS[-1][1]]


def level_codes(z):
    import numpy as np
    return np.clip(np.searchsorted(np.array(LEVEL_EDGES), z, side="right") - 1, 0, len(LEVEL_EDGES) - 2).astype("uint8")


def level():
    """Only level.png (the sea-level heights), from the 0.1° average of ETOPO."""
    import rasterio
    from rasterio.enums import Resampling
    from PIL import Image
    tif = fetch(ETOPO, SRC / "etopo" / "etopo60s.tif")
    with rasterio.open(tif) as r:
        z0 = r.read(1, out_shape=(1800, 3600), resampling=Resampling.average)
    Image.fromarray(level_codes(z0), "L").save(OUT / "level.png", optimize=True)
    print(f"   level.png: {(OUT / 'level.png').stat().st_size // 1024} KB; {len(LEVEL_EDGES) - 1} steps; heights {z0.min():.0f} to {z0.max():.0f} m")


def drain():
    import json
    import numpy as np
    import rasterio
    from rasterio.enums import Resampling
    from PIL import Image
    tif = fetch(ETOPO, SRC / "etopo" / "etopo60s.tif")
    out = OUT / "drain"; (out / "1").mkdir(parents=True, exist_ok=True)
    with rasterio.open(tif) as r:
        z0 = r.read(1, out_shape=(1800, 3600), resampling=Resampling.average)       # 0.1°
        z1 = r.read(1, out_shape=(5400, 10800), resampling=Resampling.average)      # 2 arc-minutes
    lat0 = 90 - (np.arange(1800) + 0.5) * 0.1
    Image.fromarray(_relief_rgb(z0, 0.1, lat0)).save(out / "world.jpg", quality=86, optimize=True)
    # the depth for taps, the height near sea level for the slider
    Image.fromarray(np.where(z0 < 0, np.clip(np.round(-z0 / 100), 0, 254), 255).astype("uint8"), "L").save(OUT / "depth.png", optimize=True)
    Image.fromarray(level_codes(z0), "L").save(OUT / "level.png", optimize=True)
    # the finer tiles (only where there's sea)
    lat1 = 90 - (np.arange(5400) + 0.5) / 30
    rgb1 = _relief_rgb(z1, 1 / 30, lat1)
    have, total = [], 0
    for ty in range(18):
        for tx in range(36):
            zz = z1[ty * 300:(ty + 1) * 300, tx * 300:(tx + 1) * 300]
            if not (zz < 0).any():
                continue
            f = out / "1" / f"{tx}_{ty}.jpg"
            Image.fromarray(rgb1[ty * 300:(ty + 1) * 300, tx * 300:(tx + 1) * 300]).save(f, quality=80, optimize=True)
            have.append(f"{tx}_{ty}"); total += f.stat().st_size
    (out / "1" / "index.json").write_text(json.dumps({"size": 300, "deg": 10, "tiles": have}, separators=(",", ":")), encoding="utf8")
    sizes = {n: (OUT / n).stat().st_size // 1024 for n in ("depth.png", "level.png")}
    print(f"   drain/world.jpg: {(out / 'world.jpg').stat().st_size // 1024} KB; {len(have)} tiles, {total // 1024} KB; {sizes}")


def glaciers():
    import json
    sys.path.insert(0, str(ROOT / "tools"))
    import geopack
    import earth4_facts as F
    from build_earth import rnd, d3_geom
    from shapely.geometry import shape, Polygon, box
    from shapely.ops import unary_union
    ne = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/"
    today = []
    for name, kind in (("ne_50m_glaciated_areas", "glacier"), ("ne_50m_antarctic_ice_shelves_polys", "shelf")):
        src = fetch(ne + name + ".geojson", SRC / "ice" / (name + ".geojson"))
        g = unary_union([shape(f["geometry"]).buffer(0) for f in json.loads(src.read_text(encoding="utf8"))["features"]]).simplify(0.02)
        today.append({"type": "Feature", "geometry": d3_geom(g), "properties": {"kind": kind}})
    lgm = []
    for s in F.LGM:
        g = Polygon(s["ring"]).buffer(0).simplify(0.02)
        lgm.append({"type": "Feature", "geometry": d3_geom(g), "properties": {k: v for k, v in s.items() if k != "ring"}})
    countries = json.loads((ROOT / "tools" / "downloads" / "ne10" / "ne_10m_admin_0_countries.geojson").read_text(encoding="utf8"))["features"]
    for a3, (deg, info) in F.BUFFER.items():
        c = next(f for f in countries if f["properties"].get("ADM0_A3") == a3)
        g = shape(c["geometry"]).buffer(0)
        g = g.buffer(deg, quad_segs=4).intersection(box(-180, -89.99, 180, 89.99)).simplify(0.05)
        lgm.append({"type": "Feature", "geometry": d3_geom(g), "properties": info})
    out = OUT / "ice.json"
    out.write_text(geopack.dumps(rnd({"today": {"type": "FeatureCollection", "features": today}, "lgm": {"type": "FeatureCollection", "features": lgm}}),
                                 ensure_ascii=False, separators=(",", ":")), encoding="utf8")
    print(f"   ice.json: {out.stat().st_size // 1024} KB; ice-age sheets: {len(lgm)}")


def climate():
    import numpy as np
    import rasterio
    from PIL import Image
    tif = SRC / "koppen" / "1991_2020" / "koppen_geiger_0p1.tif"
    if not tif.exists():
        z = fetch(KOPPEN, SRC / "koppen" / "koppen_geiger_tif.zip")
        subprocess.run(["unzip", "-o", "-q", str(z), "-d", str(SRC / "koppen")], check=True)
    with rasterio.open(tif) as r:
        a = r.read(1)
        assert (r.width, r.height) == (3600, 1800) and abs(r.bounds.left + 180) < 1e-6 and abs(r.bounds.top - 90) < 1e-6
    a = np.where((a >= 1) & (a <= 30), a, 0).astype("uint8")
    out = OUT / "climate.png"
    Image.fromarray(a, "L").save(out, optimize=True)
    print(f"   climate.png: {out.stat().st_size // 1024} KB; land with a zone {(a > 0).mean():.0%} of the grid")


if __name__ == "__main__":
    for w in sys.argv[1:] or ["climate", "rivers", "drain", "glaciers"]:
        globals()[w]()
