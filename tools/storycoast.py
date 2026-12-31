"""Runs a story's pieces out to the coast (tools/build_timelines.py). They were cut to a coarse land (mostly the world map's
1:110m), so zoomed in, thin strips of coast and whole islands stayed grey. The app now cuts a story's land to the coast it has
drawn (js/timemachine.js), as it does the time machine's states, so here each piece is carried past it:

  - the sea (and the shore the coarse land left out) within OUT degrees of a piece goes with it, up to the line where some
    other land's coast is nearer, whether another piece's or a country's that isn't in the story; but a shore goes with the land
    behind it (shores()), not with a coast across a strait;
  - a bit of one country on another's mainland (Ceuta, Gaza) goes with the land round it, unless a piece has it itself;
  - an island the coarse land left out (ISLE km2 or more) goes whole with whatever piece holds the nearest coast of the same
    present-day country, up to FAR km off, unless the story says otherwise: ISLANDS = {(lon, lat) or a box (west, south,
    east, north) with the islands' middles in it: piece id, a list of them, a spot (lon, lat) whose land they go with, or None}
    (and None for a box keeps the shore in it blank too). Round the Aegean, the Baltic and elsewhere islands had histories of their own: ISLES (tools/isles.py); and a few always went with a coast that isn't their nearest: HOMES.

"dots" on a piece are its places too small to see from afar (islands, and enclaves on a mainland), [[lon, lat, size, how
far the piece's nearest bigger land is]] in degrees, the ones close together as one: the app draws a ring there when they change hands.
One that's part of a bigger land has a fifth value, the moments (by number) it may have a ring at: those at which it stands
apart from the land round it (apart()), and not when it's a scrap of a border that moves as a whole.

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
from even_levels import OWNERS

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT, STEP, ISLE, FAR, BESIDE, SHORE = 0.6, 0.08, 5, 350, 1.2, 3e-4  # degrees, degrees, km2, km, degrees, square degrees (about 3 km2)
KM = 111.2
ADDED = set()  # (id()s of the small islands ne10() adds; it keeps them)
# islands beside a border that has moved: {box round their middles: a spot on the land they've always gone with}
HOMES = {
    (10.0, 54.8, 10.95, 55.65): (9.4, 55.9),  # Funen, Langeland, Tåsinge and Ærø: with Denmark, and not with the north of Schleswig, Germany's in 1866-1920
    (9.7, 54.85, 10.0, 55.1): (9.35, 55.0),  # Als: with that
    (11.0, 54.35, 11.35, 54.6): (9.45, 54.55), (8.25, 54.4, 8.95, 54.8): (9.3, 54.55),  # Fehmarn, Föhr, Amrum and Pellworm: with the rest of Schleswig, and not with Holstein
}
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
    # (and the few islands Natural Earth itself gives to a neighbour, such as Agathonisi and Corisco, to their own country)
    wrong = [(shapely.box(*b), whose[old], whose[new]) for *b, old, new in (o[:6] for o in OWNERS if len(o) > 6) if old in whose and new in whose]
    ps = [(p, next((n for b, o, n in wrong if o == i and p.area < 0.05 and b.contains(p.representative_point())), i)) for p, i in ps]
    ps += more
    return [p for p, _ in ps], np.array([i for _, i in ps])


@functools.cache
def coarse():
    """The land every coarse coast has: the pieces were cut to the 1:110m one, the 1:50m one, or a mix of them."""
    return tlkit.polygonal(shapely.intersection(tlkit.land110(), tlkit.land()))


def tiles(g, d, room=0.0):
    """A shape cut into squares of d degrees (each with `room` more all round), so that a small place needn't be tried against all of Russia: (x, y), bit"""
    w, s, e, h = g.bounds
    for x in np.arange(math.floor(w / d) * d, e, d):
        column = shapely.clip_by_rect(g, x - room, s - 1, x + d + room, h + 1)
        if column.is_empty:
            continue
        for y in np.arange(math.floor(column.bounds[1] / d) * d, column.bounds[3], d):
            q = shapely.clip_by_rect(column, x - room, y - room, x + d + room, y + d + room)
            if not q.is_empty and q.area:
                yield (float(x), float(y)), q if q.is_valid else tlkit.polygonal(shapely.make_valid(q))  # (a cut along a line that touches itself)


@functools.cache
def shores():
    """The shore the coarse land leaves out, of the lands it has (an island it doesn't have is another matter: reach()), in bits of at most half
    a degree: [bit], [the coarse land of the same polygon just behind it], [the polygon's number in ne10()]"""
    P10, _ = ne10()
    L, bits, lands, of = {}, [], [], []
    for p in polys(coarse()):
        for at, q in tiles(p, 4, 1.2):
            L.setdefault(at, []).append(q)
    L = {at: shapely.union_all(qs) for at, qs in L.items()}
    for j, p in enumerate(P10):
        if km2(p) < ISLE:
            continue
        mine, had = [], 0
        for at, q in tiles(p, 4, 1.2):
            if at not in L:
                continue
            land, inner = shapely.intersection(q, L[at]), shapely.clip_by_rect(q, at[0], at[1], at[0] + 4, at[1] + 4)
            had += shapely.clip_by_rect(land, at[0], at[1], at[0] + 4, at[1] + 4).area
            for s in polys(shapely.difference(inner, shapely.buffer(L[at], 0.004, quad_segs=1))):
                mine += [(b, land) for _, t in tiles(s, 0.5) for b in polys(t) if b.area > SHORE / 3] if s.area >= SHORE else []
        if had < 0.5 * p.area:
            continue
        for s, land in mine:
            for r in (0.2, 0.5, 1.0):  # (the coarse Caspian is 50 km too wide in the north)
                behind = shapely.intersection(land, shapely.buffer(s, r, quad_segs=2))
                if behind.area >= 0.002:
                    bits.append(s), lands.append(behind), of.append(j)
                    break
    return np.array(bits, dtype=object), np.array(lands, dtype=object), np.array(of)


def shares(places, gs):
    """How much of each place each of the shapes has: {place's number: {shape's number: 0 to 1}}"""
    cut = [(q, n) for n, g in enumerate(gs) if g is not None and not g.is_empty for _, q in tiles(g, 2)]
    out = {}
    if cut and len(places):
        q, n = np.array([t for t, _ in cut], dtype=object), np.array([n for _, n in cut])
        a, b = shapely.STRtree(q).query(places, predicate="intersects")
        try:
            both = shapely.intersection(places[a], q[b])
        except shapely.errors.GEOSException:  # (two outlines that all but touch, off Maine: on a grid of 10 cm they do)
            both = shapely.intersection(places[a], q[b], grid_size=1e-6)
        for i, m, v in zip(a.tolist(), n[b].tolist(), (shapely.area(both) / shapely.area(places[a])).tolist()):
            if v > 0:
                out.setdefault(i, {})[m] = out.get(i, {}).get(m, 0) + v
    return out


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


def dots(g, near=0.35, big=1.2, most=40, parts=False):
    """A piece's small places: groups of land within `near` degrees of each other with nothing `big` in them: [[lon, lat, size,
    how far the piece's nearest bigger land is (9: far)]], all in degrees. Not a scrap along a border: a bit of a bigger land,
    when the piece holds far more elsewhere. parts: with those too, each part of a bigger land with a fifth value, for apart()."""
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
        part = id(p) not in whole
        if size(p) < big and (parts or not (part and size(p) < 0.3 and top > 5 * size(p))):
            c = p.representative_point()
            far = min((p.distance(q) for q in land[:n] if size(q) > 2 * size(p)), default=9)
            out.append([round(c.x, 2), round(c.y, 2), max(0.01, round(size(p), 2)), min(9, round(far, 2)), *([[]] if parts and part else [])])
    return out if parts else out[:most]


# a part of a bigger land stands apart when at most this much of the land round it has its holder; "round it" is these many pixels
# off on a phone (whose map is about SPAN pixels wide for a moment's span) or these many times its size, whichever is more
APART, SPAN, ROUND = 0.15, 382, ((8, 1.2), (16, 2), (26, 3))


def holder_at(held, y):
    return next((h[2] for h in held if h[0] <= y and (h[1] is None or y < h[1])), None)


def apart(feats, stops, others=(), most=40):
    """The features (from reach(), parts=True), each with the small places the app may draw a ring round: whole islands, and the
    parts of a bigger land that stand apart from what's round them as they change hands (before it or after it): Hong Kong in
    1860, not a scrap that a whole province's border left. None for a feature marked "quiet": a small place that changes in a
    moment about somewhere else, where a ring would only draw the eye away. others: more land in the story, its countries of today (ISO)."""
    F = [*feats, *others]
    held = [f["properties"]["held"] for f in F]
    G = [shapely.make_valid(shape(f["geometry"])) for f in F]
    P10, _ = ne10()
    tree, land = shapely.STRtree(G), shapely.STRtree(P10)

    def holders(pts, y):
        out = [None] * len(pts)
        for i, n in sorted(zip(*(a.tolist() for a in tree.query(pts, predicate="intersects")))):
            if out[i] is None:
                out[i] = holder_at(held[n], y)
        return out
    ring = np.array([(math.cos(a * math.pi / 8), math.sin(a * math.pi / 8)) for a in range(16)])
    out = []
    for f in feats:
        D = f["properties"].get("dots", [])
        H = [holder_at(f["properties"]["held"], s["y"]) for s in stops]
        moved = [i for i in range(1, len(stops)) if H[i] != H[i - 1]]
        for d in D:
            if len(d) < 5:
                continue
            here = shapely.points([d[:2]])
            for i in moved:
                was, now = holders(here, stops[i - 1]["y"])[0], holders(here, stops[i]["y"])[0]
                if was == now:  # (the same holder's before, in another piece)
                    continue
                ppd = SPAN / (stops[i].get("v") or (0, 0, 60))[2]
                q = np.vstack([ring * max(px / ppd, k * d[2]) for px, k in ROUND]) / (max(0.2, math.cos(math.radians(d[1]))), 1) + d[:2]
                pts = shapely.points(q)
                pts = pts[np.unique(land.query(pts, predicate="intersects")[0])]
                for j, own in ((i - 1, was), (i, now)):
                    if own is not None and sum(h == own for h in holders(pts, stops[j]["y"])) <= APART * len(pts):
                        d[4].append(i)
                        break
        D = [d for d in D if len(d) < 5 or d[4]][:most]
        pr = {k: v for k, v in f["properties"].items() if k not in ("dots", "quiet")}
        out.append({**f, "properties": {**pr, "dots": D} if D and not f["properties"].get("quiet") else pr})
    return out


def settled(feats, r=0.03):
    """A war's pieces as they show on the detailed land, tidied where two sides meet at the coast (warstory's stories only). Carried out to sea, two pieces may
    cover the same bit of shore: it goes to the one with more of the land round it. And a scrap of one side's shore stuck to the other's land (a spit, a
    lagoon's edge, the end of an island) goes to that other side. Only between pieces that are on the map together with different holders."""
    P10, _ = ne10()
    tree = shapely.STRtree(P10)
    G = [tlkit.polygonal(shapely.make_valid(shape(f["geometry"]))) for f in feats]
    held = [[(h[0], 9999 if h[1] is None else h[1], h[2]) for h in f["properties"]["held"]] for f in feats]
    clash = functools.cache(lambda n, m: any(a0 < b1 and b0 < a1 and a != b for a0, a1, a in held[n] for b0, b1, b in held[m]))
    covers = functools.cache(lambda m, n: all(any(b0 <= a0 and a1 <= b1 for b0, b1 in years(m)) for a0, a1 in years(n)))

    def years(m):  # (when a piece is on the map, one span after another joined up)
        out = []
        for a, b, _ in sorted(held[m]):
            if out and a <= out[-1][1]:
                out[-1][1] = max(b, out[-1][1])
            else:
                out.append([a, b])
        return out
    b = shapely.total_bounds(np.array(G, dtype=object))
    land = [q for k in tree.query(shapely.box(*b), predicate="intersects") for q in polys(shapely.clip_by_rect(P10[int(k)], *b))]
    land = shapely.union_all(np.array(land, dtype=object))  # (neighbours' borders gone: only the coast is left)
    land = np.array([q for g in polys(land) for q in polys(g)], dtype=object)
    ltree, coast = shapely.STRtree(land), shapely.union_all(shapely.boundary(land))
    shapely.prepare(coast)
    on_land = lambda g: tlkit.polygonal(shapely.union_all([shapely.intersection(land[int(k)], g) for k in ltree.query(g, predicate="intersects")]))
    changed = set()
    for n in range(len(G)):
        for m in range(n + 1, len(G)):
            if not clash(n, m) or not shapely.intersects(G[n], G[m]):
                continue
            for o in polys(tlkit.polygonal(shapely.intersection(G[n], G[m]))):
                if o.area < 1e-6:
                    continue
                hood = shapely.buffer(o, 0.1, quad_segs=2)
                here = on_land(hood)
                size = {k: shapely.intersection(G[k], here if here.area else hood).area for k in (n, m)}
                loser = min(size, key=size.get)
                G[loser] = tlkit.polygonal(shapely.difference(G[loser], o))
                changed.add(loser)
    for _ in range(2):
        moves = []
        shown = [on_land(g) for g in G]
        gtree = shapely.STRtree(np.array(shown, dtype=object))
        for n, g in enumerate(shown):
            core = shapely.union_all([p for p in polys(tlkit.polygonal(shapely.buffer(shapely.buffer(g, -r), r * 1.1))) if p.area > 0.02])
            if core.is_empty:
                continue
            for p in polys(tlkit.polygonal(shapely.difference(g, core))):
                if not 1e-4 < p.area < 0.04 or shapely.intersection(p.boundary, shapely.buffer(shapely.clip_by_rect(coast, *shapely.buffer(p, 0.02).bounds), 0.003)).length < 0.25 * p.length:
                    continue
                near = shapely.buffer(p, 0.03 if p.area < 0.003 and not shapely.dwithin(p, core, 0.03) else 0.006, quad_segs=2)  # (an islet just off the other side's shore too)
                own = shapely.intersection(near, core).area
                best = max(((shapely.intersection(near, shown[m]).area, int(m)) for m in gtree.query(near, predicate="intersects") if m != n and clash(n, int(m)) and covers(int(m), n)), default=(0, None))
                if best[0] > 5e-5 and best[0] > 0.4 * own:
                    moves.append((n, best[1], shapely.difference(shapely.buffer(p, 0.03, quad_segs=2), core)))
        if not moves:
            break
        for n, m, p in moves:
            q = tlkit.polygonal(shapely.intersection(p, G[n]))
            G[n] = tlkit.polygonal(shapely.difference(G[n], q))
            G[m] = tlkit.polygonal(shapely.union(G[m], shapely.buffer(q, 0.002, quad_segs=1)))
            changed |= {n, m}
    out = []
    for n, f in enumerate(feats):
        if n in changed:
            g = shapely.MultiPolygon([p for p in polys(tlkit.polygonal(shapely.set_precision(G[n], 0.01))) if p.area > 2e-4])
            if g.is_empty:
                continue
            f = {**f, "geometry": tlkit.rounded(shapely.orient_polygons(g, exterior_cw=True), 2)}
        out.append(f)
    return out


def reach(feats, islands=None, tidy=False, parts=False, nd=2):
    """The features, each carried out to sea; and what became of the bigger islands: [(km2, (lon, lat), piece ids)].
    nd: the grid, 10^-nd degrees (a story's ND)"""
    islands = dict(islands or {})
    G = [tlkit.polygonal(shape(f["geometry"])) for f in feats]
    ids = [f["id"] for f in feats]
    B = shapely.total_bounds(np.array(G, dtype=object))
    b = (max(-180, B[0] - 2), max(-89, B[1] - 2), min(180, B[2] + 2), min(89, B[3] + 2))
    L = tlkit.polygonal(shapely.clip_by_rect(coarse(), *b))
    step = max(STEP, (b[2] - b[0]) / 1800)
    rings = [r for p in polys(L) for r in (p.exterior, *(r for r in p.interiors if shapely.Polygon(r).area > 1))]  # (the Caspian has a coast too)
    c = np.unique(np.round(np.vstack([shapely.get_coordinates(shapely.segmentize(r, step)) for r in rings]), 4), axis=0)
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
    shapely.prepare(L)
    inbox = [int(k) for k in tree.query(shapely.box(*b), predicate="intersects")]
    part = {k: 1 if km2(P10[k]) >= 3e5 else shapely.intersection(P10[k], L).area / max(shapely.clip_by_rect(P10[k], *b).area, 1e-9) for k in inbox if km2(P10[k]) >= ISLE}  # (of what the box has of it: all of Java turned Srivijaya's, half outside it)
    left, kept = [k for k, a in part.items() if a <= 0.5], np.array([k for k, a in part.items() if a > 0.5], int)  # (an island it has only a bit of, Als or Krk, is left out too)
    # (the country each spot of the coarse coast is in: that of the nearest land the coarse map has, and not of an island off it, or
    # one it overlaps a little: Turkey's coast would be Greek beside Lesbos and Samos)
    whose = C10[kept[shapely.STRtree([P10[k] for k in kept]).nearest(near)]] if len(kept) else np.full(len(near), -1)
    named = lambda mid, k: [v for w, v in [*islands.items(), *HOMES.items()] if (w[0] <= mid.x <= w[2] and w[1] <= mid.y <= w[3] if len(w) == 4 else shapely.distance(P10[k], shapely.Point(w)) < 0.05)]
    # (no island, but a bit of one country on the edge of another's mainland, too small for the coarse land: Ceuta went with Spain, and Gaza with the
    # West Bank, whoever held the land round them. They go with that land. Not Sylt or Usedom, just off their own country)
    beside_land = lambda k: any(C10[j] != C10[k] and P10[j].area > 20 * P10[k].area and shapely.intersection(P10[j], L).area > 0.5 * shapely.clip_by_rect(P10[j], *b).area
                                for j in map(int, tree.query(P10[k], predicate="dwithin", distance=0.01))) and not any(
                                C10[j] == C10[k] and P10[j].area > 2 * P10[k].area for j in map(int, tree.query(P10[k], predicate="dwithin", distance=0.1)))
    exclaves = {k for k in left if not named(P10[k].centroid, k) and beside_land(k)}
    gtree, out_ = shapely.STRtree(G), set(left)
    spans = [[(h[0], 9999 if h[1] is None else h[1]) for h in f["properties"]["held"]] for f in feats]
    together = lambda n, m: any(a0 < b1 and b0 < a1 for a0, a1 in spans[n] for b0, b1 in spans[m])
    # (side by side, but for slivers; more of a tiny piece may be one: Sidi Ifni)
    apart_ = lambda a, b: shapely.intersection(a, b).area < max(0.02 * min(a.area, b.area), min(5e-4, 0.1 * min(a.area, b.area)))
    kept_by = [[(h[0], 9999 if h[1] is None else h[1], h[2]) for h in f["properties"]["held"]] for f in feats]
    clash = lambda n, m: any(a0 < b1 and b0 < a1 and a != b for a0, a1, a in kept_by[n] for b0, b1, b in kept_by[m])  # (on the map together, with different holders)
    # (n may have a place that the pieces `got` have too: it has it at other times, or longer, and never with somebody else's colour)
    adds = lambda n, got: not any(clash(n, m) for m in got) and (not got or any(not any(a0 <= a and b <= b0 for m in got for a0, b0, _ in kept_by[m]) for a, b, _ in kept_by[n]))
    outlasts = lambda n, m: kept_by[n] != kept_by[m] and all(any(a0 <= b0 and b1 <= a1 and a == h for a0, a1, a in kept_by[n]) for b0, b1, h in kept_by[m])  # (n has all of m's years, with its holders, and more)
    go, told = {}, set()  # island -> the pieces it goes with; those the story itself gives
    coasts = set(C10[kept]) if len(kept) else set()  # (countries the coarse land has some of: the shapes of the others come from finer land, simplified, and may lie a little off)
    shared = functools.cache(lambda n, j: shapely.intersection(G[n], P10[j]).area)  # (once for each: a country's mainland has hundreds of islands)
    for k in left:
        mid = P10[k].centroid
        forced = named(mid, k)
        if forced and isinstance(forced[0], tuple) and not isinstance(forced[0][0], str):  # (a spot: with whatever has the land there)
            go[k] = {int(n) for n in gtree.query(shapely.Point(forced[0]), predicate="intersects")}
            told.add(k)
            continue
        if forced:
            v = forced[0] if isinstance(forced[0], (list, tuple)) else [forced[0]]
            bad = [x for x in v if x is not None and x not in ids]
            assert not bad, f"ISLANDS: no piece {bad}"
            go[k] = {ids.index(x) for x in v if x is not None}
            told.add(k)
            continue
        go[k] = {int(n) for n in gtree.query(P10[k]) if shapely.intersection(G[n], P10[k]).area > (0.3 if C10[k] in coasts else 0.1) * P10[k].area}  # (has it already, at a finer coast)
        if k in exclaves:
            hood = shapely.buffer(P10[k], 0.3)
            round_ = shapely.intersection(shapely.union_all([shapely.intersection(P10[int(j)], hood) for j in tree.query(hood, predicate="intersects") if C10[j] != C10[k]]), L)
            has = sorted(((shapely.intersection(G[n], round_).area, int(n)) for n in gtree.query(hood, predicate="intersects")), reverse=True)
            for a, n in has:
                if a > 0.5 * round_.area and adds(n, go[k]):  # (more than half of it: Gaza turned Egyptian with the Sinai)
                    go[k].add(n)
            told.add(k)
            continue
        same = np.flatnonzero(whose == C10[k])
        if len(same):
            q = shapely.get_coordinates(P10[k].exterior)
            q = q[:: max(1, len(q) // 40)]
            d = np.hypot((c[same][:, None, 0] - q[None, :, 0]) * math.cos(math.radians(q[0][1])), c[same][:, None, 1] - q[None, :, 1]).min(1) * KM
            if d.min() <= FAR:
                at = near[int(same[d.argmin()])]
                by = sorted((at.distance(G[n]), int(n)) for n in gtree.query(shapely.buffer(at, 0.15)))
                # (it must hold some of that country's land there, and not just touch its border)
                # (less the islands the coarse land left out, which no piece has yet: among the Bissagos they were most of it)
                home = shapely.union_all([shapely.intersection(P10[int(j)], shapely.buffer(at, 0.3)) for j in tree.query(shapely.buffer(at, 0.3), predicate="intersects") if C10[j] == C10[k] and int(j) not in out_])
                share = {n: shapely.intersection(G[n], home).area / max(home.area, 1e-9) for _, n in by}
                for dn, n in by:  # (where two pieces of one time meet there, the one it's on the side of; or one that stops short of the shore but has
                    # most of the land there: East Germany's outline, 0.06 degrees off, and Usedom stayed grey)
                    if (share[n] > 0.2 if dn <= 0.03 else share[n] > 0.5) and adds(n, go[k]):
                        # (a strip of shore whose holder has the land behind it for longer: Bhola, off Bengal, goes with that)
                        longer = [m for _, m in by if share[m] > 0.2 and outlasts(m, n) and adds(m, go[k])]
                        go[k].add(max(longer, key=share.get) if longer else n)
    # (an island still left goes with the nearest bigger land of the same country, if a piece holds most of that: Kume with Okinawa.
    # The nearest piece won't do: a story's land may only touch that country, as occupied Greece's did Turkey, and Marmara
    # Island turned German; ISLANDS=1 in the environment lists what this gives, to be checked. When that land is itself an island
    # the coarse land left out, it goes with what that one goes with, so the biggest come first)
    for k in sorted((k for k in go if not go[k] and k not in told), key=lambda k: -P10[k].area):
        big = [(shapely.distance(P10[j], P10[k]), int(j)) for j in tree.query(P10[k], predicate="dwithin", distance=BESIDE) if C10[j] == C10[k] and P10[j].area > 2 * P10[k].area]
        if not big:
            continue
        land = P10[min(big)[1]]
        if go.get(min(big)[1]) and min(big)[1] not in exclaves:
            go[k] |= go[min(big)[1]]
        for n in sorted(map(int, gtree.query(land)), key=lambda n: -shared(n, min(big)[1])):
            # (and the near part of it: Rome's Britain doesn't take Orkney, nor England's king the Hebrides)
            if shared(n, min(big)[1]) > 0.5 * land.area and shapely.distance(G[n], P10[k]) < min(big)[0] + 0.3 and adds(n, go[k]):
                go[k].add(n)
        if go[k] and os.environ.get("ISLANDS"):
            print("  island", ids[0], [round(v, 1) for v in P10[k].centroid.coords[0]], round(km2(P10[k])), "km2:", [ids[n] for n in go[k]])
    grown = []

    @functools.cache
    def rim(k):
        """An island with the sea just round it, and not the land beside it (the rim of Gaza left a hole in Egypt's shore at Rafah)"""
        g = shapely.buffer(P10[k], 0.04, quad_segs=1)
        near_ = [int(j) for j in tree.query(g, predicate="intersects") if j != k and km2(P10[j]) > 0.5 * km2(P10[k])]
        return shapely.difference(g, join([shapely.clip_by_rect(P10[j], *g.bounds) for j in near_])) if near_ else g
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
        beside = [G[m] for m in gtree.query(box) if m != n and apart_(G[m], g)]
        other = shapely.difference(join([shapely.clip_by_rect(L, *box.bounds), *beside]), shapely.buffer(g, 0.03, quad_segs=1))
        other = shapely.buffer(shapely.buffer(tlkit.polygonal(other), -0.02, quad_segs=1), 0.02, quad_segs=1)
        theirs = [rim(k) for k in go if k not in ours and shapely.intersects(P10[k], box)]
        zone = shapely.simplify(tlkit.polygonal(shapely.intersection(join(list(cells[mine])), box)), 0.03) if mine.any() else shapely.Polygon()
        zone = shapely.simplify(tlkit.polygonal(shapely.difference(zone, join([other, *theirs]))), 0.02)
        zone = shapely.difference(zone, join(beside)) if beside else zone
        isles = [shapely.simplify(shapely.buffer(P10[k], 0.06, quad_segs=1), 0.03) for k in ours]
        # (and not over the land beside it: Samos is a mile off Turkey's coast, which turned Greek; and half of Usedom is Poland's)
        by_isle = [(m, int(j)) for m, k in enumerate(ours) for j in tree.query(isles[m], predicate="intersects") if j not in ours and (C10[j] != C10[k] or km2(P10[j]) >= ISLE)]
        for m in {m for m, _ in by_isle}:
            isles[m] = shapely.difference(isles[m], join([shapely.simplify(tlkit.polygonal(shapely.clip_by_rect(P10[j], *shapely.buffer(isles[m], 0.1).bounds)), 0.01) for q, j in by_isle if q == m]))
        now = [G[m] for m in gtree.query(box) if m != n and clash(n, m) and apart_(G[m], g)] if isles else []
        if now:  # (never over a neighbour's land: the Gaza Strip, no island, counts as one the coarse land left out, and its hatching ran over the border. A piece
            # with the same holder is no neighbour: the first one had the middle of the Isle of Wight until 1763, and nobody after)
            isles = [shapely.difference(join(isles), join(now))]
        grown.append(tlkit.polygonal(join([g, zone, *isles])))
    # shore that the coarse land left out goes with the land behind it, not with a nearer coast over a strait or a border: the
    # Asian side of the Dardanelles went with Gallipoli, the Polish end of Usedom with Germany, Rafah with Gaza; and Nouadhibou, whose
    # own bay is wider than the spit it's on, with nobody
    S, land, of = shores()
    out_to_sea = np.array([shapely.Point() if g is None else g for g in grown], dtype=object)
    some = np.union1d(shapely.STRtree(land).query(G, predicate="intersects")[1], shapely.STRtree(S).query(out_to_sea, predicate="intersects")[1])
    S, land, of = S[some], land[some], of[some]
    behind, own, has_ = shares(land, G), shares(S, G), shares(S, grown)
    nobody, mids = [w for w, v in islands.items() if v is None and len(w) == 4], shapely.get_coordinates(shapely.centroid(S))
    times = sorted({t for held in kept_by for a, b, _ in held for t in (a, b) if t < 9999})
    when = [[next((h for a, b, h in held if a <= t < b), None) for t in times] for held in kept_by]
    cut, given = {}, {}
    for i in range(len(S)):
        share, mine, now = behind.get(i, {}), own.get(i, {}), has_.get(i, {})
        won = [m for m in sorted(mine, key=mine.get, reverse=True) if mine[m] > 0.3]  # (the story draws it itself: Hong Kong)
        blank = any(w <= mids[i][0] <= e and s <= mids[i][1] <= n for w, s, e, n in nobody)  # (ISLANDS says it's nobody's: Tangier, among Spain's Morocco)
        # at each moment it's whoever's most of the land behind is, or nobody's. A piece that isn't always that one's gets it only if it's
        # right more often than wrong, and only for what the others leave: Nice went from France with its hills in 1814, though France kept
        # the next valley
        most = []
        for k in range(len(times)):
            by = {None: 1.0}
            for m, v in share.items():
                if when[m][k] is not None:
                    by[when[m][k]] = by.get(when[m][k], 0) + v
                    by[None] -= v
            most.append(max(by, key=by.get))
        right = {m: {k for k, h in enumerate(when[m]) if h is not None and h == most[k]} for m in share}
        wrong = {m: sum(h is not None and h != most[k] for k, h in enumerate(when[m])) for m in share}
        done = {k for m in won for k, h in enumerate(when[m]) if h is not None}
        for sure in (True, False) if not blank else ():
            for m in sorted(share, key=share.get, reverse=True):
                more = right[m] - done
                if m not in won and more and (not wrong[m] if sure else len(more) >= wrong[m]) and not any(clash(m, q) for q in won):
                    won.append(m)
                    done |= right[m]
        lose = [n for n, v in now.items() if v > 0.01 and n not in won and (blank or share.get(n, 0) <= 0.15 or right[n])]
        gain = [m for m in won if now.get(m, 0) < 0.98]
        if lose or gain:
            g = shapely.buffer(S[i], 0.03, quad_segs=1)
            g = shapely.difference(g, join([shapely.clip_by_rect(P10[int(k)], *g.bounds) for k in tree.query(g, predicate="intersects") if k != of[i]]))
            for n in lose:
                cut.setdefault(n, []).append(g)
            for m in gain:
                given.setdefault(m, []).append(g)
    for n, gs in cut.items():
        grown[n] = tlkit.polygonal(shapely.difference(grown[n], shapely.difference(join(gs), G[n])))
    both = [*((g, n) for n, g in enumerate(G)), *((g, n) for n, g in enumerate(grown) if g is not None)]
    btree = shapely.STRtree([g for g, _ in both])
    for m, gs in given.items():
        more = join(gs)
        others = [both[int(q)][0] for q in btree.query(more, predicate="intersects") if both[int(q)][1] != m and clash(m, both[int(q)][1])]
        grown[m] = tlkit.polygonal(join([G[m] if grown[m] is None else grown[m], shapely.difference(more, join(others)) if others else more]))
    out = []
    for f, g, G1 in zip(feats, G, grown):
        pr = dict(f["properties"])
        if "lab" not in pr:  # (its name stays where it was: on the middle of its land, not of its land and sea)
            m = max(polys(g), key=lambda p: p.area).centroid
            pr["lab"] = [round(m.x, 2), round(m.y, 2)]
        if G1 is None:  # (no coast of its own: an enclave, a country inland)
            small = dots(g, parts=parts)
            out.append({**f, "properties": {**pr, "dots": small} if small else pr}); continue
        G1 = tlkit.polygonal(shapely.set_precision(shapely.intersection(G1, shapely.box(-180, -90, 180, 90)), 10 ** -nd))
        G1 = shapely.MultiPolygon([p for p in polys(G1) if p.area > (2e-4 if nd == 2 else 1e-6)])
        small = dots(G1, parts=parts)
        if small:
            pr["dots"] = small
        out.append({**f, "properties": pr, "geometry": tlkit.rounded(shapely.orient_polygons(G1, exterior_cw=True), nd)})
    U = shapely.union_all(G)
    return out, sorted(((round(km2(P10[k])), tuple(round(v, 1) for v in P10[k].centroid.coords[0]), sorted(ids[n] for n in v), round(float(shapely.distance(U, P10[k])), 1))
                        for k, v in go.items() if km2(P10[k]) >= 100), reverse=True)
