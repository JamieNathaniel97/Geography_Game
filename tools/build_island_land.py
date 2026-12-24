"""Which pieces of the map's own land each island and island group of the Islands game is (data/islands-land.json), at each
level of detail, so an island is coloured right up to the coast that's drawn (the user, 2026-12-24: grey inlets on Scotland's
west coast, where Natural Earth's outline of the island was smoother than the map's).

A landmass (the pieces that share an edge: a tile's cut, a border) belongs to an island when more than half of it is inside
the island's shape (data/islands-game.json): whole, never in part. An island joined to other land goes piece by piece.

  "50m", "110m"   {island id: [[lon, lat], ...]}  a point inside each of its polygons on that map
  "10m", "hd"     {tile: [[feature index, island id, [polygon indices]], ...]}  (0 for the indices: all of them)

Run after build_features_game.py (islands) or build_world_detail.py, then make_manifest.py."""
import json
import pathlib
import sys

import numpy as np
import shapely
from shapely import STRtree, make_valid
from shapely.affinity import translate
from shapely.geometry import Polygon, box, shape

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import geopack  # noqa: E402
import sources  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


def polys(g):
    return [] if not g else g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]] if g["type"] == "Polygon" else []


def topo_pieces(path):
    """a TopoJSON world's polygons: [(None, None, None, polygon)]"""
    t = json.loads(path.read_text(encoding="utf8"))
    (sx, sy), (tx, ty) = t["transform"]["scale"], t["transform"]["translate"]
    arcs = [np.cumsum(np.array(a), axis=0) * [sx, sy] + [tx, ty] for a in t["arcs"]]

    def ring(ids):
        out = []
        for i in ids:
            a = arcs[i] if i >= 0 else arcs[~i][::-1]
            out.append(a if not out else a[1:])
        return np.concatenate(out)
    out = []
    for g in t["objects"]["countries"]["geometries"]:
        for p in ([g["arcs"]] if g["type"] == "Polygon" else g.get("arcs", [])):
            rs = [ring(r) for r in p]
            q = make_valid(Polygon(rs[0], [r for r in rs[1:] if len(r) > 3]))
            if np.ptp(rs[0][:, 0]) > 180 and rs[0][:, 1].min() > -80:  # (over the date line: its two sides, as one shape; not Antarctica)
                q = make_valid(Polygon([(x + 360 if x < 0 else x, y) for x, y in rs[0]]))
                q = shapely.union(shapely.intersection(q, box(0, -90, 180, 90)), translate(shapely.intersection(q, box(180, -90, 360, 90)), -360))
            elif rs[0][:, 1].min() <= -80:
                continue
            out.append((None, None, None, q))
    return out


def tile_pieces(d):
    """a tiled level's polygons: [(tile, feature index, polygon index, polygon)]"""
    out = []
    for name, *_ in json.loads((d / "index.json").read_text(encoding="utf8"))["tiles"]:
        for fi, f in enumerate(geopack.load(d / f"{name}.json")["features"]):
            for pi, p in enumerate(polys(f["geometry"])):
                out.append((name, fi, pi, make_valid(Polygon(p[0], p[1:]))))
    return out


def landmasses(geoms):
    """each polygon's landmass number: those that share a stretch of edge are one"""
    a, b = STRtree(geoms).query(geoms, predicate="intersects")
    m = a < b
    a, b = a[m], b[m]
    ok = shapely.length(shapely.intersection(geoms[a], geoms[b])) > 1e-5
    up = list(range(len(geoms)))

    def top(i):
        while up[i] != i:
            up[i] = up[up[i]]
            i = up[i]
        return i
    for i, j in zip(a[ok], b[ok]):
        up[top(int(i))] = top(int(j))
    return np.array([top(i) for i in range(len(geoms))])


def owners(pieces, isl, label):
    """{island id: [piece numbers]}"""
    geoms = np.array([p[3] for p in pieces], dtype=object)
    mass, area, tree = landmasses(geoms), shapely.area(geoms), STRtree(geoms)
    total = np.bincount(mass, area, len(geoms))
    out, odd = {}, []
    for iid, g in isl.items():
        q = tree.query(g, predicate="intersects")
        if not len(q):
            odd.append(f"{iid}: none")
            continue
        inside = shapely.area(shapely.intersection(geoms[q], g))
        sums = np.bincount(mass[q], inside, len(geoms))
        whole = {int(i) for i in np.unique(mass[q]) if sums[i] > 0.5 * total[i]}
        own = set(np.flatnonzero(np.isin(mass, list(whole))).tolist())
        if sums[list(whole)].sum() < 0.6 * inside.sum():  # (joined to other land)
            own |= {int(i) for i, a in zip(q, inside) if a > 0.5 * area[i]}
            odd.append(f"{iid}: by piece")
        if own:
            out[iid] = sorted(own)
        else:
            odd.append(f"{iid}: none")
    print(f"{label}: {len(pieces)} polygons, {len(out)} of {len(isl)} islands; " + "; ".join(odd))
    return out


def build():
    D = geopack.load(DATA / "islands-game.json")
    isl = {f["id"]: make_valid(shape(f["geometry"])) for f in D["features"]}
    shapely.prepare(list(isl.values()))
    out = {}
    for key in ("50m", "110m"):
        ps = topo_pieces(DATA / f"world-{key}.json")
        out[key] = {i: [[round(c, 4) for c in ps[n][3].representative_point().coords[0]] for n in own] for i, own in owners(ps, isl, key).items()}
    for key in ("10m", "hd"):
        ps = tile_pieces(DATA / f"world-{key}")
        count, tiles = {}, {}
        for t, fi, *_ in ps:
            count[t, fi] = count.get((t, fi), 0) + 1
        for iid, own in owners(ps, isl, key).items():
            by = {}
            for n in own:
                by.setdefault(ps[n][:2], []).append(ps[n][2])
            for (t, fi), pis in by.items():
                tiles.setdefault(t, []).append([fi, iid, 0 if len(pis) == count[t, fi] else pis])
        out[key] = {t: tiles[t] for t in sorted(tiles)}
    return out


if __name__ == "__main__":
    path = DATA / "islands-land.json"
    path.write_text(json.dumps(build(), separators=(",", ":")), encoding="utf8", newline="\n")
    sources.record(path, ["naturalearth", "gshhg"], sources.commercial_flag())
    print(path.name, path.stat().st_size // 1024, "KB")
