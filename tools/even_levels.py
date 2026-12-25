"""Makes the world map's levels of detail hold the same lakes and islands (the user, 2026-12-25: "when zooming in sometimes
coastlines and lakes can appear and disappear"). Each level came from a different source: the far map (1:50m) had 111 lakes,
the next (1:10m, from 18 px a degree) over 1,000, and the closest (GSHHG, from 220) many more, and small islands the same,
so whole groups of them popped in at one step of the zoom, some of them 10 px across.

  today   data/world-hd: the Aral Sea and Lake Chad as they are now, from the 1:10m tiles (GSHHG has them at their size of
          the 1960s, so the old Aral Sea came up as you zoomed in)
  tiles   data/world-10m: the lakes and islands only the closest level had, from SMALL_10 across (under 3 px where the closest
          level takes over), are put in, as a list of their own ("small": k lake or isle, s its size in degrees, whole ones, in every tile they
          touch). The app draws each once it's big enough to see. The tile's own land stays as it is: the Islands game picks
          its islands' pieces by their place in it (tools/build_island_land.py)
  far     data/world-small.json: the lakes and islands of those tiles that the far map leaves out, from SMALL_50 across (1.3
          pixels where the tiles take over), biggest first: the app draws each once it's that big (js/mapview.js, smallNow).
          Not the wide stretches of rivers GSHHG has as water (the Ganges, the Pechora): cut-off bits of river, that far out

Run again, it changes nothing more. After tools/build_world_detail.py, run all three:
    python tools/even_levels.py today
    python tools/even_levels.py tiles
    python tools/even_levels.py far
"""
import json
import math
import pathlib
import sys
import time
from concurrent.futures import ProcessPoolExecutor

import shapely
from shapely.geometry import box, shape

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import geopack  # noqa: E402
import tlkit  # noqa: E402

D10, DHD = ROOT / "data" / "world-10m", ROOT / "data" / "world-hd"
SMALL_10, SMALL_50, DEG = 0.012, 0.07, 10
SHRUNK = {"the Aral Sea": (59.9, 45.0), "Lake Chad": (14.1, 13.2)}  # (a point in each, as it was)
NE_LAKES = ROOT / "tools" / "downloads" / "ne10" / "ne_10m_lakes.geojson"
polys = lambda g: [g] if g.geom_type == "Polygon" else [p for x in getattr(g, "geoms", []) for p in polys(x)]
size = lambda p: math.sqrt(p.area * math.cos(math.radians(p.centroid.y)))  # (degrees across)


def read(d, name):
    return geopack.unpack(json.loads((d / f"{name}.json").read_text(encoding="utf8")))


def merged(geoms):
    """The union (the same as union_all's, 10-40 times faster here: most pieces are islands touching nothing)."""
    return shapely.disjoint_subset_union_all([p for g in geoms for p in polys(g)])


class Near:
    """Land to compare small shapes with, one by one, looking only at the pieces beside each."""
    def __init__(self, geoms, step=0.5):
        self.ps = []
        for p in (q for g in geoms for q in polys(g)):
            w, s, e, n = p.bounds
            if len(p.exterior.coords) < 400:
                self.ps.append(p)
                continue
            for i in range(math.floor(w / step), math.ceil(e / step)):  # (big pieces in squares, so each look is short)
                for j in range(math.floor(s / step), math.ceil(n / step)):
                    self.ps += polys(tlkit.polygonal(shapely.clip_by_rect(p, i * step, j * step, (i + 1) * step, (j + 1) * step)))
        self.tree = shapely.STRtree(self.ps)

    def shared(self, q):  # the area of q on this land
        return sum(shapely.make_valid(self.ps[k]).intersection(q).area for k in self.tree.query(q, predicate="intersects"))

    def beside(self, q, d):
        return len(self.tree.query(q, predicate="dwithin", distance=d)) > 0


def lines(geoms):
    ls = [q for g in geoms for q in getattr(g, "geoms", [g]) if q.geom_type == "LineString" and q.length > 0]
    return [tlkit.rounded(q, 4)["coordinates"] for q in ls]


def today():
    hd = json.loads((DHD / "index.json").read_text(encoding="utf8"))["tiles"]
    for what, (x, y) in SHRUNK.items():
        near = [t for t in hd if t[1] < x + 4 and t[3] > x - 4 and t[2] < y + 4 and t[4] > y - 4]
        T = {t[0]: read(DHD, t[0]) for t in near}
        shapes = {n: {f["id"]: shapely.make_valid(shape(f["geometry"])) for f in t["features"]} for n, t in T.items()}
        U = merged([g for fs in shapes.values() for g in fs.values()])
        old = max((shapely.Polygon(r) for p in polys(U) for r in p.interiors if shapely.Polygon(r).buffer(0.3).contains(shapely.Point(x, y))), key=lambda q: q.area, default=None)
        if old is None:
            print(f"{what}: as it is now already")
            continue
        Z = old.buffer(0.01)
        ten = [read(D10, f"{i}_{j}") for i in range(math.floor(Z.bounds[0] / DEG), math.floor(Z.bounds[2] / DEG) + 1) for j in range(math.floor(Z.bounds[1] / DEG), math.floor(Z.bounds[3] / DEG) + 1)]
        land = {}
        for t in ten:
            for f in t["features"]:
                land.setdefault(f["id"], []).append(shapely.make_valid(shape(f["geometry"])))
        land = {i: tlkit.polygonal(merged(v).intersection(Z)) for i, v in land.items()}
        dry = shapely.union_all(list(land.values()))
        if old.intersection(dry).area < 0.5 * old.area:
            print(f"{what}: as it is now already")
            continue
        n = 0
        for name, w, s, e, no in near:
            cell = box(w, s, e, no)
            if not Z.intersects(cell):
                continue
            t, fs = T[name], shapes[name]
            for i in set(fs) | set(land):
                a, b = fs.get(i, shapely.Polygon()), land.get(i, shapely.Polygon()).intersection(cell)
                g = tlkit.polygonal(shapely.union_all([a.difference(Z), b], grid_size=1e-5))
                fs[i] = g
            t["features"] = [{"type": "Feature", "id": i, "geometry": tlkit.rounded(g, 4)} for i, g in fs.items() if not g.is_empty]
            for k in ("coast", "borders"):
                mine = shape(t[k]).difference(Z)
                theirs = shapely.union_all([shape(q[k]) for q in ten]).intersection(Z).intersection(cell)
                t[k]["coordinates"] = lines([mine, theirs])
            (DHD / f"{name}.json").write_text(geopack.dumps(t, separators=(",", ":")), encoding="utf8")
            n += 1
        print(f"{what}: {old.area:.2f} square degrees of water before, {old.difference(dry).area:.2f} now; {n} tiles")


def one_tile(job):
    name, near = job
    ix, iy = map(int, name.split("_"))
    cell = box(ix * DEG, iy * DEG, (ix + 1) * DEG, (iy + 1) * DEG)
    t = read(D10, name)
    L10 = Near([shapely.make_valid(shape(f["geometry"])) for f in t["features"]])
    H = {}
    for n in near:
        for f in read(DHD, n)["features"]:
            H.setdefault(f["id"], []).append(shapely.make_valid(shape(f["geometry"])))
    ps = polys(merged([g for v in H.values() for g in v]))
    H = {i: Near(v) for i, v in H.items()}
    inner = [p for p in ps if SMALL_10 <= size(p) < 1]  # (islands, in the lakes too)
    tree = shapely.STRtree(inner)
    edge = shapely.box(*cell.buffer(0.9).bounds).exterior
    inside = lambda g: shapely.clip_by_rect(g, *cell.bounds)
    cut = lambda g: tlkit.rounded(tlkit.polygonal(shapely.simplify(g, 0.002)), 4)
    out, count = [], [0, 0]
    for p in ps:
        for r in p.interiors:
            q = shapely.Polygon(r)
            if size(q) < SMALL_10:
                continue
            a = inside(q)
            if a.area > 2e-6 and L10.shared(a) > 0.8 * a.area:
                held = [inner[k] for k in tree.query(q, predicate="contains")]
                out.append((size(q), {"k": "lake"}, None, cut(q.difference(shapely.union_all(held)) if held else q)))
                count[0] += 1
    for p in inner:
        if inside(p).area > 2e-6 and not L10.beside(p, 5e-4) and not shapely.dwithin(p, edge, 1e-3):
            out.append((size(p), {"k": "isle"}, max(H, key=lambda i: H[i].shared(p)), cut(shapely.Polygon(p.exterior))))
            count[1] += 1
    t.pop("small", None)
    if out:
        out.sort(key=lambda o: -o[0])
        t["small"] = {"type": "FeatureCollection", "features": [{"type": "Feature", **({"id": i} if i else {}), "properties": {**k, "s": round(s, 3)}, "geometry": g} for s, k, i, g in out if g["coordinates"]]}
    (D10 / f"{name}.json").write_text(geopack.dumps(t, separators=(",", ":")), encoding="utf8")
    return name, *count


def tiles():
    t0 = time.time()
    hd = json.loads((DHD / "index.json").read_text(encoding="utf8"))["tiles"]
    jobs = []
    for name, w, s, e, n in json.loads((D10 / "index.json").read_text(encoding="utf8"))["tiles"]:
        near = [t[0] for t in hd if t[1] < e + 1 and t[3] > w - 1 and t[2] < n + 1 and t[4] > s - 1]
        if near:
            jobs.append((name, near))
    jobs.sort(key=lambda x: -sum((DHD / f"{n}.json").stat().st_size for n in x[1]))
    with ProcessPoolExecutor(5) as pool:
        done = list(pool.map(one_tile, jobs))
    print(f"world-10m: {sum(d[1] for d in done)} lakes and {sum(d[2] for d in done)} islands put in; {sum(p.stat().st_size for p in D10.glob('*.json')) // 1024} KB ({time.time() - t0:.0f} s)")


def far():
    t0 = time.time()
    ix = json.loads((D10 / "index.json").read_text(encoding="utf8"))
    by, small = {}, {}
    for t in ix["tiles"]:
        d = read(D10, t[0])
        for f in d["features"]:
            by.setdefault(f["id"], []).append(shapely.make_valid(shape(f["geometry"])))
        for f in d.get("small", {"features": []})["features"]:  # (whole, and in each tile they touch: once here)
            if f["properties"]["s"] >= SMALL_50:
                g = shapely.make_valid(shape(f["geometry"]))
                small[tuple(round(v, 3) for v in g.bounds)] = (f["properties"]["k"], f.get("id"), g)
    by = {i: merged(v) for i, v in by.items()}
    U = merged(by.values())
    land = tlkit.land()
    big = json.loads((ROOT / "data" / "lakes.json").read_text(encoding="utf8"))
    L = shapely.union_all([shapely.make_valid(shape(f["geometry"])) for f in geopack.unpack(big)["features"]])
    dry = Near([land.difference(L)], 5)
    land = Near([land], 5)
    cut = lambda p: tlkit.rounded(tlkit.polygonal(shapely.simplify(p, 0.012)), 3)
    known = Near([shapely.make_valid(shape(f["geometry"])) for f in json.loads(NE_LAKES.read_text(encoding="utf8"))["features"]])
    river = lambda q: 4 * math.pi * q.area / q.length ** 2 < 0.12 and known.shared(q) < 0.6 * q.area
    lakes, isles, rivers = [], [], 0
    for q in [shapely.Polygon(r) for p in polys(U) for r in p.interiors] + [g for k, _, g in small.values() if k == "lake"]:
        if size(q) >= SMALL_50 and dry.shared(q) > 0.6 * q.area:
            if river(q):
                rivers += 1
                part = shapely.union_all([shapely.make_valid(known.ps[k]).intersection(q) for k in known.tree.query(q, predicate="intersects")])
                lakes += [(size(g), g) for g in polys(part) if size(g) >= SMALL_50 and dry.shared(g) > 0.6 * g.area]  # (Poyang Lake, joined to the Yangtze)
            else:
                lakes.append((size(q), q))
    for k, i, g in small.values():
        if k == "isle" and i != "T-010" and not land.beside(g, 0):
            isles.append((size(g), i, g))
    for i, g in by.items():
        if i == "T-010":  # (Antarctica: its ice shelves and islands under them, not its coast)
            continue
        for p in polys(g):
            if SMALL_50 <= size(p) < 1.5 and not land.beside(p, 0):
                isles.append((size(p), i, p))
    lakes.sort(key=lambda x: -x[0]); isles.sort(key=lambda x: -x[0])
    out = {"type": "FeatureCollection", "features": [{"type": "Feature", "properties": {"k": "lake", "s": round(s, 3)}, "geometry": cut(q)} for s, q in lakes]
           + [{"type": "Feature", "id": i, "properties": {"k": "isle", "s": round(s, 3)}, "geometry": cut(p)} for s, i, p in isles]}
    p = ROOT / "data" / "world-small.json"
    p.write_text(geopack.dumps(out, separators=(",", ":")), encoding="utf8")
    print(f"world-small.json: {len(lakes)} lakes ({rivers} bits of river left out), {len(isles)} islands, {p.stat().st_size // 1024} KB ({time.time() - t0:.0f} s); biggest: {[(round(s, 2), [round(v, 1) for v in q.centroid.coords[0]]) for s, q in lakes[:5]]}, {[(round(s, 2), i, [round(v, 1) for v in p.centroid.coords[0]]) for s, i, p in isles[:8]]}")


if __name__ == "__main__":
    {"today": today, "tiles": tiles, "far": far}[sys.argv[1]]()
