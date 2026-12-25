"""Makes the world map's outlines light enough to move smoothly (the user, 2026-12-25: "the coastlines are honestly too
detailed now, you can reduce their resolution in the interest of speed, but not so rough that it gets blocky").

  thin   data/world-10m and data/world-hd: outlines simplified to about a pixel or less where each is drawn (THIN, degrees).
         A stretch of coast or border is simplified once for everything that uses it (both countries, the coast, the border
         line, a disputed area), and its ends stay put, so nothing comes apart, within a tile or between two. No polygon or
         ring goes, or changes place in its list: the Islands game picks its islands' pieces by their place
         (data/islands-land.json). Each index.json says how far its level has been thinned ("thin"), and it's done once.
  mid    data/world-mid.json: a level of its own for the middle zooms (js/mapview.js, TIERS "mid"), the 1:10m tiles at MID
         degrees, all in one file, so it's there from the start and no tile can be missing. Lakes and islands under SMALL
         across go in each tile's "small" list, by size, as in the 1:10m tiles.

After tools/build_world_detail.py and tools/even_levels.py (today, tiles, far):
    python tools/thin_levels.py thin
    python tools/thin_levels.py mid
"""
import collections
import json
import math
import pathlib
import sys
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import shapely

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import geopack  # noqa: E402

D10, DHD, OUT = ROOT / "data" / "world-10m", ROOT / "data" / "world-hd", ROOT / "data" / "world-mid.json"
THIN = {D10: 0.003, DHD: 0.0015}
MID, SMALL, SMALLEST = 0.014, 0.11, 0.035  # (2 px across where the level comes in, and where the 1:10m tiles take over)
read = lambda p: geopack.unpack(json.loads(p.read_text(encoding="utf8")))


def lines_of(o, out=None):
    """Every ring and line in a file, as (its list of points), in order."""
    out = [] if out is None else out
    if isinstance(o, list):
        for v in o:
            lines_of(v, out)
    elif isinstance(o, dict):
        t = o.get("type")
        if t in geopack.LINES and "coordinates" in o:
            out += geopack._parts(t, o["coordinates"])
        else:
            for k, v in o.items():
                if k != "properties":
                    lines_of(v, out)
    return out


def area(ps):
    a = np.asarray(ps, float)
    return abs(np.dot(a[:-1, 0] - a[0, 0], a[1:, 1] - a[0, 1]) - np.dot(a[1:, 0] - a[0, 0], a[:-1, 1] - a[0, 1])) / 2 if len(a) > 3 else 0


def thin(o, tol, part=16):
    """The file with its lines simplified, in place: cut where lines meet or part, and each stretch simplified once."""
    L = [[tuple(p) for p in ps] for ps in lines_of(o)]
    cut, beside = set(), {}
    for ps in L:
        cut.update((ps[0], ps[-1]))
        for a, p, b in zip(ps, ps[1:], ps[2:]):
            pair = (a, b) if a <= b else (b, a)
            if beside.setdefault(p, pair) != pair:
                cut.add(p)
    index, arcs, refs = {}, [], []
    for ps in L:
        r, start = [], 0
        for i in range(1, len(ps)):
            if ps[i] in cut or i == len(ps) - 1:
                seg = tuple(ps[start:i + 1])
                back = seg[::-1] < seg
                key = seg[::-1] if back else seg
                if key not in index:
                    index[key] = len(arcs)
                    arcs.append(key)
                r.append((index[key], back))
                start = i
        refs.append(r)
    # (a small ring keeps its shape: at most a 16th of its size off: Yakushima was a pentagon)
    t = np.full(len(arcs), float(tol))
    for ps, r in zip(L, refs):
        if ps[0] == ps[-1]:
            a = np.asarray(ps)
            small = max(np.ptp(a[:, 0]) * math.cos(math.radians(min(89, abs(a[0, 1])))), np.ptp(a[:, 1])) / part
            for i, _ in r:
                t[i] = min(t[i], small)
    G = [shapely.LineString(a) if len(a) > 2 else None for a in arcs]

    def made(i):
        return arcs[i] if G[i] is None or t[i] <= 0 else tuple(map(tuple, shapely.simplify(G[i], t[i], preserve_topology=False).coords)) or arcs[i]
    new = [made(i) for i in range(len(arcs))]

    def join(r):
        out = []
        for i, back in r:
            s = new[i][::-1] if back else new[i]
            out.extend(s[1:] if out else s)
        return out
    # (a ring that shrank to nothing, or lost much of its area, is simplified less)
    for turn in range(4):
        bad = set()
        for ps, r in zip(L, refs):
            if len(ps) > 3 and ps[0] == ps[-1]:
                q, a0 = join(r), area(ps)
                if len(q) < 4 or abs(area(q) - a0) > 0.25 * a0:
                    bad.update(i for i, _ in r if len(new[i]) < len(arcs[i]))
        if not bad:
            break
        for i in bad:
            t[i] = t[i] / 4 if turn < 3 else 0
            new[i] = made(i)
    for ps, r in zip(lines_of(o), refs):
        ps[:] = [list(p) for p in join(r)]
    return sum(map(len, L)), sum(len(ps) for ps in lines_of(o))


def thin_one(job):
    p, tol = job
    o = read(p)
    n = thin(o, tol)
    p.write_text(geopack.dumps(o, separators=(",", ":")), encoding="utf8")
    return n


def thin_all():
    for d, tol in THIN.items():
        t0, ix = time.time(), json.loads((d / "index.json").read_text(encoding="utf8"))
        if ix.get("thin") == tol:
            print(f"{d.name}: thinned already")
            continue
        files = [d / f"{t[0]}.json" for t in ix["tiles"]]
        before = sum(p.stat().st_size for p in files)
        with ProcessPoolExecutor(5) as pool:
            ns = list(pool.map(thin_one, [(p, tol) for p in files], chunksize=8))
        ix["thin"] = tol
        (d / "index.json").write_text(json.dumps(ix, separators=(",", ":")), encoding="utf8")
        print(f"{d.name}: {sum(n[0] for n in ns)} points -> {sum(n[1] for n in ns)}, {before // 1024} KB -> {sum(p.stat().st_size for p in files) // 1024} KB ({time.time() - t0:.0f} s)")


size = lambda r: math.sqrt(area(r) * max(0.02, math.cos(math.radians(sum(p[1] for p in r) / len(r)))))


def mid_one(cell):
    name, w, s, e, n = cell
    o = read(D10 / f"{name}.json")
    on_edge = lambda r: any(abs(x - w) < 1e-6 or abs(x - e) < 1e-6 or abs(y - s) < 1e-6 or abs(y - n) < 1e-6 for x, y in r)
    used = collections.Counter(tuple(p) for f in o["features"] for ps in [f["geometry"]] for q in geopack._parts(ps["type"], ps["coordinates"]) for p in {tuple(p) for p in q})
    alone = lambda r: all(used[tuple(p)] == 1 for p in r)  # (nobody else's land beside it)
    small, gone, feats = [], set(), []
    for f in o["features"]:
        g, out = f["geometry"], []
        for poly in ([g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]):
            if size(poly[0]) < SMALL and not on_edge(poly[0]) and alone(poly[0]):
                small.append((size(poly[0]), "isle", f["id"], poly[:1]))
                gone.update(map(tuple, poly[0]))
                continue
            keep = [poly[0]]
            for r in poly[1:]:
                if size(r) < SMALL and not on_edge(r) and alone(r):
                    small.append((size(r), "lake", None, [r]))
                    gone.update(map(tuple, r))
                else:
                    keep.append(r)
            out.append(keep)
        if out:
            feats.append({**f, "geometry": {"type": "MultiPolygon", "coordinates": out}})
    o["features"] = feats
    for k in ("coast", "borders"):
        g = o[k]
        g["coordinates"] = [ps for ps in g["coordinates"] if not all(tuple(p) in gone for p in ps)]
    for f in o.get("small", {"features": []})["features"]:
        g, p = f["geometry"], f["properties"]
        small.append((p["s"], p["k"], f.get("id"), g["coordinates"] if g["type"] == "Polygon" else g["coordinates"][0]))
    o["small"] = {"type": "FeatureCollection", "features": [{"type": "Feature", **({"id": i} if i else {}), "properties": {"k": k, "s": round(z, 3)}, "geometry": {"type": "Polygon", "coordinates": c}}
                                                            for z, k, i, c in sorted(small, key=lambda x: -x[0]) if z >= SMALLEST]}
    if not o["small"]["features"]:
        del o["small"]
    n0 = thin(o, MID)
    for ps in lines_of(o):  # (3 decimals, about 100 m: all this level needs)
        ps[:] = [[round(x, 3), round(y, 3)] for x, y in ps]
    return name, geopack.dumps(o, separators=(",", ":")), n0


def mid():
    t0, ix = time.time(), json.loads((D10 / "index.json").read_text(encoding="utf8"))
    with ProcessPoolExecutor(5) as pool:
        done = list(pool.map(mid_one, ix["tiles"], chunksize=8))
    out = {k: v for k, v in ix.items() if k != "thin"}
    out["tol"] = MID
    OUT.write_text(json.dumps(out, separators=(",", ":"))[:-1] + ',"fc":{' + ",".join(f'"{n}":{t}' for n, t, _ in done) + "}}", encoding="utf8")
    import gzip
    raw = OUT.read_bytes()
    print(f"world-mid.json: {sum(d[2][0] for d in done)} points -> {sum(d[2][1] for d in done)}, {len(raw) // 1024} KB, {len(gzip.compress(raw, 6)) // 1024} KB zipped ({time.time() - t0:.0f} s)")


if __name__ == "__main__":
    {"thin": thin_all, "mid": mid}[sys.argv[1]]()
