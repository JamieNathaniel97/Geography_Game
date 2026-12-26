"""Runs a story's pieces out to the coast (tools/build_timelines.py). They were cut to a coarse land (mostly the world map's
1:110m), so zoomed in, thin strips of coast and whole islands stayed grey. The app now cuts a story's land to the coast it has
drawn (js/timemachine.js), as it does the time machine's states, so here each piece is carried past it:

  - the sea (and the shore the coarse land left out) within OUT degrees of a piece goes with it, up to the line where some
    other land's coast is nearer, whether another piece's or a country's that isn't in the story;
  - an island the coarse land left out (ISLE km2 or more) goes whole with whatever piece holds the nearest coast of the same
    present-day country, up to FAR km off, unless the story says otherwise: ISLANDS = {(lon, lat) or a box (west, south,
    east, north) with the islands' middles in it: piece id, a list of them, or None}.

"dots" on a piece are its places too small to see from afar (islands, and enclaves on a mainland), [[lon, lat, size, how
far the piece's nearest bigger land is]] in degrees, the ones close together as one: the app draws a ring there when they change hands.

With STRIPS, a story's strips along coasts far from a piece's own land (what's left where one map's shape of a state was
taken from another's) go. A piece's inland borders don't change, and nor do the years it's held.
"""
import functools
import math
import os
import pathlib

import numpy as np
import shapely
from shapely.geometry import shape

import geopack
import tlkit

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT, STEP, ISLE, FAR, BESIDE = 0.6, 0.08, 5, 350, 1.2  # degrees, degrees, km2, km, degrees
KM = 111.2
ADDED = set()  # (id()s of the small islands ne10() adds; it keeps them)
polys = lambda g: [g] if g.geom_type == "Polygon" else [p for x in getattr(g, "geoms", []) for p in polys(x)]
km2 = lambda g: g.area * KM * KM * math.cos(math.radians(g.centroid.y))


@functools.cache
def ne10():
    """Natural Earth's 1:10m countries: [(polygon, country number)]"""
    import geopandas as gpd
    g = gpd.read_file(tlkit.NE10 / "ne_10m_admin_0_countries.geojson").geometry.values
    ps = [(p, i) for i, x in enumerate(g) for p in polys(shapely.make_valid(x))]
    # (and the small islands the app draws besides, from the full-resolution coast: tools/even_levels.py. Kume, off Okinawa, stayed grey)
    tree, seen, land, more = shapely.STRtree([p for p, _ in ps]), set(), {}, []
    for f in sorted((ROOT / "data" / "world-10m").glob("*_*.json")):
        t = geopack.load(f)
        for q in t["features"]:
            big = max(polys(shapely.make_valid(shape(q["geometry"]))), key=lambda p: p.area)
            if big.area > land.get(q["id"], (0, None))[0]:
                land[q["id"]] = (big.area, big.representative_point())
        for q in t.get("small", {"features": []})["features"]:
            p = max(polys(shapely.make_valid(shape(q["geometry"]))), key=lambda x: x.area)
            key = tuple(round(v, 3) for v in p.bounds)  # (whole, in each tile it touches)
            if q["properties"]["k"] == "isle" and key not in seen and km2(p) >= ISLE:
                seen.add(key)
                more.append((p, q["id"]))
    whose = {i: ps[int(tree.nearest(at))][1] for i, (_, at) in land.items()}
    more = [(p, whose[i]) for p, i in more if i in whose and not len(tree.query(p, predicate="intersects"))]
    ADDED.update(id(p) for p, _ in more)
    ps += more
    return [p for p, _ in ps], np.array([i for _, i in ps])


@functools.cache
def coarse():
    """The land every coarse coast has: the pieces were cut to the 1:110m one, the 1:50m one, or a mix of them."""
    return tlkit.polygonal(shapely.intersection(tlkit.land110(), tlkit.land()))


def join(gs):
    """Shapes as one. (Where two almost touch, GEOS can fail on their raw points: then on a fine grid)"""
    try:
        return shapely.union_all(gs)
    except shapely.errors.GEOSException:
        return shapely.union_all([tlkit.polygonal(shapely.make_valid(g)) for g in gs if not g.is_empty], grid_size=1e-4)


def strips(g, shore):
    """The parts of a piece that are only strips of coast, away from the rest of it."""
    ps = polys(g)
    thin = [p.area < 0.05 * max(q.area for q in ps) and 2 * p.area / p.length < 0.12 and p.distance(shore) < 0.05 for p in ps]
    rest = shapely.union_all([p for p, x in zip(ps, thin) if not x])
    return [p for p, x in zip(ps, thin) if x and p.distance(rest) > 0.15]


def dots(g, near=0.35, big=1.2, most=40):
    """A piece's small places: groups of land within `near` degrees of each other with nothing `big` in them: [[lon, lat, size,
    how far the piece's nearest bigger land is (9: far)]], all in degrees. Not a scrap along a border: a bit of a bigger land,
    when the piece holds far more elsewhere."""
    P10, _ = ne10()
    shapely.prepare(g)
    land, whole = [], set()
    for k in shapely.STRtree(P10).query(g, predicate="intersects"):
        p = P10[int(k)]
        if shapely.intersection(p, g).area > 0.9 * p.area:
            land.append(p)
            whole.add(id(p))
        else:  # (part of a bigger land: an enclave, not a sliver along a border)
            land += [q for q in polys(shapely.intersection(p, shapely.clip_by_rect(g, *p.bounds))) if 4 * math.pi * q.area > 0.2 * q.length ** 2]
    size = lambda p: math.sqrt(max(km2(p), 0)) / KM
    land = sorted((p for p in land if km2(p) > 0.5), key=size, reverse=True)
    if not land:
        return []
    a, b = shapely.STRtree(land).query(land, predicate="dwithin", distance=near)
    of = list(range(len(land)))

    def root(n):
        while of[n] != n:
            of[n] = of[of[n]]
            n = of[n]
        return n
    added, by = [id(p) in ADDED for p in land], {}
    for x, y in zip(a.tolist(), b.tolist()):
        if added[x]:
            by.setdefault(x, []).append(y)
        elif not added[y]:
            r, s = sorted((root(x), root(y)))
            of[s] = r  # (the biggest is each group's root)
    # (an added islet goes with land near it, but doesn't join two groups: stepping stones made one of Rhodes and the coast)
    for x in sorted(by):
        beside = [y for y in by[x] if y != x and (y < x or not added[y])]
        if beside:
            of[x] = root(min(beside, key=lambda y: (added[y], land[y].distance(land[x]))))
    # (a long chain of small islands gets more than one: a place well away from its group's others, the Kurils' Shiashkotan)
    out, top, told = [], size(land[0]), {}
    for n, p in enumerate(land):
        r = root(n)
        if r != n and (size(land[r]) >= big or added[n] or any(p.distance(q) < 1.5 * near for q in told.get(r, [land[r]]))):
            continue
        told.setdefault(r, []).append(p)
        if size(p) < big and not (id(p) not in whole and size(p) < 0.3 and top > 5 * size(p)):
            c = p.representative_point()
            far = min((p.distance(q) for q in land[:n] if size(q) > 2 * size(p)), default=9)
            out.append([round(c.x, 2), round(c.y, 2), max(0.01, round(size(p), 2)), min(9, round(far, 2))])
    return out[:most]


def reach(feats, islands=None, tidy=False):
    """The features, each carried out to sea; and what became of the bigger islands: [(km2, (lon, lat), piece ids)]"""
    islands = dict(islands or {})
    G = [tlkit.polygonal(shape(f["geometry"])) for f in feats]
    ids = [f["id"] for f in feats]
    B = shapely.total_bounds(np.array(G, dtype=object))
    b = (max(-180, B[0] - 2), max(-89, B[1] - 2), min(180, B[2] + 2), min(89, B[3] + 2))
    L = tlkit.polygonal(shapely.clip_by_rect(coarse(), *b))
    step = max(STEP, (b[2] - b[0]) / 1800)
    c = np.unique(np.round(np.vstack([shapely.get_coordinates(shapely.segmentize(p.exterior, step)) for p in polys(L)]), 4), axis=0)
    c = c[shapely.distance(shapely.points(c), shapely.box(*b).boundary) > 1e-3]
    near = shapely.points(c)
    shore = shapely.multipoints(c)
    shapely.prepare(shore)
    for n, g in enumerate(G if tidy else []):
        cut = strips(g, shore)
        G[n] = shapely.MultiPolygon([p for p in polys(g) if not any(p is q for q in cut)])
    V = shapely.get_parts(shapely.voronoi_polygons(shapely.multipoints(c), extend_to=shapely.box(*b)))
    i, j = shapely.STRtree(V).query(near, predicate="intersects")
    of = np.zeros(len(c), int)
    of[i] = j
    cells = V[of]
    # the islands the coarse land left out, and what each goes with
    P10, C10 = ne10()
    tree = shapely.STRtree(P10)
    whose = C10[tree.nearest(near)]
    shapely.prepare(L)
    left = [int(k) for k in tree.query(shapely.box(*b), predicate="intersects")
            if ISLE <= km2(P10[k]) < 3e5 and shapely.intersection(P10[k], L).area < 0.05 * P10[k].area]
    gtree = shapely.STRtree(G)
    spans = [[(h[0], 9999 if h[1] is None else h[1]) for h in f["properties"]["held"]] for f in feats]
    together = lambda n, m: any(a0 < b1 and b0 < a1 for a0, a1 in spans[n] for b0, b1 in spans[m])
    go, told = {}, set()  # island -> the pieces it goes with; those the story itself gives
    shared = functools.cache(lambda n, j: shapely.intersection(G[n], P10[j]).area)  # (once for each: a country's mainland has hundreds of islands)
    for k in left:
        mid = P10[k].centroid
        forced = [v for w, v in islands.items() if (w[0] <= mid.x <= w[2] and w[1] <= mid.y <= w[3] if len(w) == 4 else shapely.distance(P10[k], shapely.Point(w)) < 0.05)]
        if forced:
            v = forced[0] if isinstance(forced[0], (list, tuple)) else [forced[0]]
            bad = [x for x in v if x is not None and x not in ids]
            assert not bad, f"ISLANDS: no piece {bad}"
            go[k] = {ids.index(x) for x in v if x is not None}
            told.add(k)
            continue
        go[k] = {int(n) for n in gtree.query(P10[k]) if shapely.intersection(G[n], P10[k]).area > 0.3 * P10[k].area}  # (has it already, at a finer coast)
        same = np.flatnonzero(whose == C10[k])
        if len(same):
            q = shapely.get_coordinates(P10[k].exterior)
            q = q[:: max(1, len(q) // 40)]
            d = np.hypot((c[same][:, None, 0] - q[None, :, 0]) * math.cos(math.radians(q[0][1])), c[same][:, None, 1] - q[None, :, 1]).min(1) * KM
            if d.min() <= FAR:
                at = near[int(same[d.argmin()])]
                by = sorted((at.distance(G[n]), int(n)) for n in gtree.query(shapely.buffer(at, 0.03)))
                for dn, n in by:  # (where two pieces of one time meet there, the one it's on the side of)
                    if dn <= 0.03 and not any(together(n, m) for m in go[k]):
                        go[k].add(n)
    # (an island still left goes with the nearest bigger land of the same country, if a piece holds most of that: Kume with Okinawa.
    # The nearest piece won't do: a story's land may only touch that country, as occupied Greece's did Turkey, and Marmara
    # Island turned German; ISLANDS=1 in the environment lists what this gives, to be checked)
    for k in [k for k in go if not go[k] and k not in told]:
        big = [(shapely.distance(P10[j], P10[k]), int(j)) for j in tree.query(P10[k], predicate="dwithin", distance=BESIDE) if C10[j] == C10[k] and P10[j].area > 2 * P10[k].area]
        if not big:
            continue
        land = P10[min(big)[1]]
        for n in sorted(map(int, gtree.query(land)), key=lambda n: -shared(n, min(big)[1])):
            if shared(n, min(big)[1]) > 0.5 * land.area and not any(together(n, m) for m in go[k]):
                go[k].add(n)
        if go[k] and os.environ.get("ISLANDS"):
            print("  island", ids[0], [round(v, 1) for v in P10[k].centroid.coords[0]], round(km2(P10[k])), "km2:", [ids[n] for n in go[k]])
    grown = []
    # each spot of coast: of the pieces there that are on the map together, the one with the most land around it (a strip or a
    # sliver beside another piece's coast doesn't take its sea)
    has = np.zeros((len(G), len(c)), bool)
    ptree = shapely.STRtree(near)
    for n, g in enumerate(G):
        has[n, ptree.query(shapely.buffer(g, 0.03), predicate="intersects")] = True
    many = np.flatnonzero(has.sum(0) > 1)
    discs = shapely.buffer(near[many], 0.15, quad_segs=2)
    size = np.zeros((len(G), len(many)))
    for n, g in enumerate(G):
        k = np.flatnonzero(has[n, many])
        if len(k):
            # (in tiles: a disc against the whole of Russia is slow)
            w, s, e, h = shapely.total_bounds(discs[k])
            tiles = np.array([q for x in np.arange(w, e, 2.0) for y in np.arange(s, h, 2.0) if not (q := shapely.clip_by_rect(g, x, y, x + 2, y + 2)).is_empty])
            a, b1 = shapely.STRtree(tiles).query(discs[k])
            size[n, k] = np.bincount(a, shapely.area(shapely.intersection(discs[k][a], tiles[b1])), len(k)) + 1e-6
    keep = has.copy()
    for k, at in enumerate(many):
        ns = sorted(np.flatnonzero(has[:, at]), key=lambda n: -size[n, k])
        won = []
        for n in ns:
            if any(together(n, m) for m in won):
                keep[n, at] = False
            else:
                won.append(n)
    for n, g in enumerate(G):
        mine = keep[n]
        ours = [k for k, v in go.items() if n in v]
        if not mine.any() and not ours:
            grown.append(None)
            continue
        box = shapely.buffer(g, OUT, quad_segs=2)
        # (land that isn't its own: the rest of the coarse land, and pieces beside it, less the slivers between two versions of one border)
        beside = [G[m] for m in gtree.query(box) if m != n and shapely.intersection(G[m], g).area < 0.02 * min(G[m].area, g.area)]
        other = shapely.difference(join([shapely.clip_by_rect(L, *box.bounds), *beside]), shapely.buffer(g, 0.03, quad_segs=1))
        other = shapely.buffer(shapely.buffer(tlkit.polygonal(other), -0.02, quad_segs=1), 0.02, quad_segs=1)
        theirs = [shapely.buffer(P10[k], 0.04, quad_segs=1) for k in go if k not in ours and shapely.intersects(P10[k], box)]
        zone = shapely.simplify(tlkit.polygonal(shapely.intersection(join(list(cells[mine])), box)), 0.03) if mine.any() else shapely.Polygon()
        zone = shapely.simplify(tlkit.polygonal(shapely.difference(zone, join([other, *theirs]))), 0.02)
        zone = shapely.difference(zone, join(beside)) if beside else zone
        isles = [shapely.simplify(shapely.buffer(P10[k], 0.06, quad_segs=1), 0.03) for k in ours]
        now = [G[m] for m in gtree.query(box) if m != n and together(n, m) and shapely.intersection(G[m], g).area < 0.02 * min(G[m].area, g.area)] if isles else []
        if now:  # (never over a neighbour's land: the Gaza Strip, no island, counts as one the coarse land left out, and its hatching ran over the border)
            isles = [shapely.difference(join(isles), join(now))]
        grown.append(tlkit.polygonal(join([g, zone, *isles])))
    out = []
    for f, g, G1 in zip(feats, G, grown):
        pr = dict(f["properties"])
        if "lab" not in pr:  # (its name stays where it was: on the middle of its land, not of its land and sea)
            m = max(polys(g), key=lambda p: p.area).centroid
            pr["lab"] = [round(m.x, 2), round(m.y, 2)]
        if G1 is None:
            out.append({**f, "properties": pr}); continue
        G1 = tlkit.polygonal(shapely.set_precision(shapely.intersection(G1, shapely.box(-180, -90, 180, 90)), 0.01))
        G1 = shapely.MultiPolygon([p for p in polys(G1) if p.area > 2e-4])
        small = dots(G1)
        if small:
            pr["dots"] = small
        out.append({**f, "properties": pr, "geometry": tlkit.rounded(shapely.orient_polygons(G1, exterior_cw=True), 2)})
    U = shapely.union_all(G)
    return out, sorted(((round(km2(P10[k])), tuple(round(v, 1) for v in P10[k].centroid.coords[0]), sorted(ids[n] for n in v), round(float(shapely.distance(U, P10[k])), 1))
                        for k, v in go.items() if km2(P10[k]) >= 100), reverse=True)
