"""Earth mode, stage 5 (Rewind to Pangea): groundwork. Builds the data for the continents' drift over the last 200
million years from the Seton et al. (2012) plate model (EarthByte, CC BY 4.0):

  data/earth/drift.json
    steps   the times, in millions of years ago (0 to 200, every 5)
    rot     for each plate: its rotation from today to each step, as a unit quaternion [w, x, y, z] rounded to 5 places
            (the app blends between steps: the phone never runs the model)
    land    the continents, cut into one piece per plate: today's land and the shallow seas round it, down to 1,000 m
            (ETOPO 2022), the continents' true edges, the edge used in the classic fit of the continents. Each piece
            has its plate (`p`) and the time it appears (`from`, from its coastline's age in the model: Iceland, say)

The plate of each part of the land: the plate of the nearest of the model's coastlines (each tagged with its plate).
A rough way, for the groundwork; to check by eye against the model's own maps.

Rotations: the model's rotation file gives each plate's finite rotations relative to another plate at set times;
between them a plate turns about a fixed pole (a quaternion slerp), and its rotation relative to the spin axis is its
fixed plate's (worked out the same way, down to plate 000) followed by its own.

Downloads go to tools/downloads/earth5/. Run from the repo root:  python tools/build_earth5.py
"""
import json
import math
import pathlib
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "tools" / "downloads" / "earth5" / "seton2012"
OUT = ROOT / "data" / "earth"
BASE = "https://earthbyte.org/webdav/ftp/Data_Collections/Seton_etal_2012_ESR/"
FILES = ["Rotations/Seton_etal_ESR2012_2012.1.rot", "License.txt"] + [
    f"Coastlines/Seton_etal_ESR2012_Coastline_2012.1_polyline.{x}" for x in ("shp", "shx", "dbf", "prj")]
STEPS = list(range(0, 201, 5))
CELL = 0.25  # degrees: the land grid the plates are given out on
SHELF = -1000  # metres: the continents' edge


def fetch():
    SRC.mkdir(parents=True, exist_ok=True)
    for f in FILES:
        p = SRC / pathlib.Path(f).name
        if not p.exists():
            print("  downloading", f); urllib.request.urlretrieve(BASE + f, p)


# ----- rotations -----
def quat(lat, lon, ang):
    """A finite rotation (pole lat, lon; angle, degrees) as a unit quaternion."""
    la, lo, a = math.radians(lat), math.radians(lon), math.radians(ang)
    x, y, z = math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)
    s = math.sin(a / 2)
    return (math.cos(a / 2), x * s, y * s, z * s)


def qmul(a, b):
    w1, x1, y1, z1 = a; w2, x2, y2, z2 = b
    return (w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2, w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2,
            w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2, w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2)


def slerp(a, b, f):
    d = sum(p * q for p, q in zip(a, b))
    if d < 0: b, d = tuple(-q for q in b), -d
    if d > 0.9995:
        r = tuple(p + (q - p) * f for p, q in zip(a, b))
    else:
        th = math.acos(d); s = math.sin(th)
        r = tuple((math.sin((1 - f) * th) * p + math.sin(f * th) * q) / s for p, q in zip(a, b))
    n = math.sqrt(sum(c * c for c in r)); return tuple(c / n for c in r)


def read_rot(path):
    seqs = {}  # plate -> list of (time, quat, fixed), in the file's order
    for line in path.read_text(encoding="latin-1").splitlines():
        parts = line.split("!")[0].split()
        if len(parts) < 6: continue
        try:
            pid, t, lat, lon, ang, fix = int(parts[0]), float(parts[1]), float(parts[2]), float(parts[3]), float(parts[4]), int(parts[5])
        except ValueError:
            continue
        if pid in (999, 0) or pid == fix: continue
        seqs.setdefault(pid, []).append((t, quat(lat, lon, ang), fix))
    return seqs


def make_total(seqs):
    memo = {}

    def rel(pid, t):
        """The plate's rotation relative to its fixed plate at time t, and that fixed plate (None outside the model)."""
        s = seqs.get(pid)
        if not s: return None, None
        for (t0, q0, f0), (t1, q1, f1) in zip(s, s[1:]):
            if f0 != f1 or t1 <= t0: continue  # (a change of fixed plate: a new sequence starts)
            if t0 <= t <= t1:
                return slerp(q0, q1, (t - t0) / (t1 - t0)), f0
        return None, None

    def total(pid, t, depth=0):
        if pid == 0 or depth > 40: return (1.0, 0.0, 0.0, 0.0)
        k = (pid, t)
        if k in memo: return memo[k]
        r, fix = rel(pid, t)
        q = None if r is None else (lambda qf: None if qf is None else qmul(qf, r))(total(fix, t, depth + 1))
        memo[k] = q
        return q
    return total


# ----- the land, plate by plate -----
def land_by_plate():
    import numpy as np
    import geopandas as gpd
    import rasterio
    from rasterio.enums import Resampling
    from rasterio.features import rasterize, shapes
    from rasterio.transform import from_origin
    from shapely.geometry import shape
    W, H = int(360 / CELL), int(180 / CELL)
    tf = from_origin(-180, 90, CELL, CELL)
    tif = ROOT / "tools" / "downloads" / "earth4" / "etopo" / "etopo60s.tif"
    with rasterio.open(tif) as r:
        z = r.read(1, out_shape=(H, W), resampling=Resampling.average)  # (each cell: its average height)
    crust = z > SHELF
    coast = gpd.read_file(SRC / "Seton_etal_ESR2012_Coastline_2012.1_polyline.shp")
    coast = coast[coast.PLATEID1 > 0]
    # the coastlines drawn into the grid, each with its plate (and the age it appears)
    lab = rasterize(((g, int(p)) for g, p in zip(coast.geometry, coast.PLATEID1)), out_shape=(H, W), transform=tf, fill=0, dtype="int32", all_touched=True)
    age = {int(p): float(a) for p, a in zip(coast.PLATEID1, coast.FROMAGE)}
    # every crust cell takes the plate of the nearest coastline cell: a breadth-first spread from the coastlines over the
    # crust (wrapping round at 180°), so a plate never crosses the ocean
    from collections import deque
    out = np.where(crust, lab, 0).astype("int32")
    q = deque(zip(*np.nonzero(out)))
    while q:
        y, x = q.popleft(); v = out[y, x]
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            yy, xx = y + dy, (x + dx) % W
            if 0 <= yy < H and crust[yy, xx] and out[yy, xx] == 0:
                out[yy, xx] = v; q.append((yy, xx))
    feats = []
    for geom, v in shapes(out, mask=out > 0, transform=tf):
        g = shape(geom).simplify(0.12)
        if g.is_empty or g.area < 0.3: continue
        feats.append({"type": "Feature", "properties": {"p": int(v), "from": age.get(int(v), 250)},
                      "geometry": json.loads(json.dumps(g.__geo_interface__))})
    return feats


def main():
    fetch()
    seqs = read_rot(SRC / "Seton_etal_ESR2012_2012.1.rot")
    total = make_total(seqs)
    land = land_by_plate()
    plates = sorted({f["properties"]["p"] for f in land})
    rot, missing = {}, []
    for p in plates:
        qs = []
        for t in STEPS:
            q = total(p, float(t))
            if q is None: qs.append(None); continue
            qs.append([round(c, 5) for c in q])
        if all(q is None for q in qs): missing.append(p); continue
        rot[str(p)] = qs
    # (rounded coordinates)
    for f in land:
        g = f["geometry"]
        rnd = lambda ring: [[round(x, 2), round(y, 2)] for x, y in ring]
        g["coordinates"] = [rnd(r) for r in g["coordinates"]] if g["type"] == "Polygon" else [[rnd(r) for r in p] for p in g["coordinates"]]
    out = OUT / "drift.json"
    out.write_text(json.dumps({"steps": STEPS, "rot": rot, "land": {"type": "FeatureCollection", "features": land}}, separators=(",", ":")), encoding="utf8")
    print(f"   drift.json: {out.stat().st_size // 1024} KB; {len(land)} pieces of land on {len(plates)} plates; no rotation for {missing}")


if __name__ == "__main__":
    main()
