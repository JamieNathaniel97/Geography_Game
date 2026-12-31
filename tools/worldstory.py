"""Helpers for the world stories (Timelines.md, "C. World stories"; jobs/OVERNIGHT6.md T4).

    route(points, at, ...)      a line that a ship or a people travels, for a story's ROUTES
    whole(holder, codes, a, b)  today's countries as one holder, for a story's ISO table
    merge(a, b, ...)            several ISO tables as one, each country's spans in order
"""
import functools
import heapq
import math

import numpy as np
import shapely

import tlkit
from empirestory import battle, cells, states, stop  # noqa: F401  (the stories take them from here)

WORLD = "Borders: the app's world map (Natural Earth)."


def _arc(a, b, step):
    """Points along the shortest way between two places on the globe, `step` degrees apart (b included, a not)"""
    r = math.radians
    va, vb = [(math.cos(r(y)) * math.cos(r(x)), math.cos(r(y)) * math.sin(r(x)), math.sin(r(y))) for x, y in (a, b)]
    w = math.acos(max(-1, min(1, sum(p * q for p, q in zip(va, vb)))))
    n = max(1, math.ceil(math.degrees(w) / step))
    out = []
    for i in range(1, n + 1):
        t = i / n
        k0, k1 = (math.sin((1 - t) * w) / math.sin(w), math.sin(t * w) / math.sin(w)) if w > 1e-9 else (0, 1)
        x, y, z = (k0 * p + k1 * q for p, q in zip(va, vb))
        out.append((round(math.degrees(math.atan2(y, x)), 2), round(math.degrees(math.asin(max(-1, min(1, z)))), 2)))
    return out


@functools.cache
def _land():
    """The time machine's land (1:110m), 0.12 degrees smaller, so that a harbour isn't inland, and again 360 degrees to each side"""
    g = tlkit.land110().buffer(-0.12)
    return shapely.union_all([g, shapely.transform(g, lambda c: c + [360, 0]), shapely.transform(g, lambda c: c - [360, 0])])


@functools.cache
def _by_sea(a, b):
    """The way from a to b (b included, a not) round the land: the cheapest over a grid of sea, where land costs 40 times as much (so a strait
    the map doesn't show can still be passed), then without the grid's needless corners. Straight there if nothing's in the way."""
    bx = b[0] + 360 * round((a[0] - b[0]) / 360)
    land = shapely.clip_by_rect(_land(), min(a[0], bx) - 13, min(a[1], b[1]) - 13, max(a[0], bx) + 13, max(a[1], b[1]) + 13)
    clear = lambda p, q: shapely.LineString([p, q]).intersection(land).length < 0.02
    if clear(a, (bx, b[1])):
        return [b]
    big = max(abs(a[0] - bx), abs(a[1] - b[1]))
    g = 0.25 if big < 25 else 0.5
    m = 5 if big < 12 else 12
    x0, x1, y0, y1 = min(a[0], bx) - m, max(a[0], bx) + m, max(-78, min(a[1], b[1]) - m), min(80, max(a[1], b[1]) + m)
    nx, ny = int((x1 - x0) / g) + 1, int((y1 - y0) / g) + 1
    X, Y = np.meshgrid(x0 + g * np.arange(nx), y0 + g * np.arange(ny))
    near = land.buffer(0.35)
    cost = np.where(shapely.contains_xy(land, X, Y), 40.0, np.where(shapely.contains_xy(near, X, Y), 2.0, 1.0))
    at = lambda p: (round((p[1] - y0) / g), round((p[0] - x0) / g))
    s, t = at(a), at((bx, b[1]))
    kx = np.cos(np.radians(Y[:, 0]))
    best, came, heap = {s: 0.0}, {}, [(0.0, s)]
    while heap:
        d, u = heapq.heappop(heap)
        if u == t:
            break
        if d > best[u] + 1e-9:
            continue
        for i, j in ((0, 1), (1, 0), (0, -1), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)):
            v = (u[0] + i, u[1] + j)
            if 0 <= v[0] < ny and 0 <= v[1] < nx:
                e = d + math.hypot(i, j * kx[u[0]]) * (cost[u] + cost[v]) / 2
                if e < best.get(v, 1e18):
                    best[v], came[v] = e, u
                    heapq.heappush(heap, (e, v))
    way = [t]
    while way[-1] != s:
        way.append(came[way[-1]])
    way = [a] + [(float(X[p]), float(Y[p])) for p in reversed(way[1:-1])] + [(bx, b[1])]
    out, i = [], 0
    while i < len(way) - 1:
        j = next((k for k in range(min(len(way) - 1, i + 60), i + 1, -1) if clear(way[i], way[k])), i + 1)
        out.append(way[j])
        i = j
    return [(round((x + 180) % 360 - 180, 2), round(y, 2)) for x, y in out[:-1]] + [b]


def _rounded(way):
    """The way (its legs, each a list of points) with its corners on the open sea rounded off: a corner within a degree of land stays"""
    flat = [(i, p) for i, leg in enumerate(way) for p in leg]
    land, out = _land(), [list(way[0])] + [[] for _ in way[1:]]
    for (_, a), (i, p), (j, b) in zip(flat, flat[1:], flat[2:]):
        ax, bx = (q[0] + 360 * round((p[0] - q[0]) / 360) for q in (a, b))
        la, lb = math.hypot(ax - p[0], a[1] - p[1]), math.hypot(bx - p[0], b[1] - p[1])
        r = min(7, la * 0.4, lb * 0.4)
        if r < 0.5 or abs(p[1]) > 60 or land.distance(shapely.Point(p)) < 1:
            out[i].append(p)
            continue
        u, v = (p[0] + (ax - p[0]) * r / la, p[1] + (a[1] - p[1]) * r / la), (p[0] + (bx - p[0]) * r / lb, p[1] + (b[1] - p[1]) * r / lb)
        curve = [tuple((1 - t) ** 2 * u[k] + 2 * t * (1 - t) * p[k] + t * t * v[k] for k in (0, 1)) for t in (0, 0.2, 0.4, 0.6, 0.8, 1)]
        if shapely.LineString(curve).intersects(land):
            out[i].append(p)
            continue
        curve = [(round((x + 180) % 360 - 180, 2), round(y, 2)) for x, y in curve]
        out[i] += curve[:4]
        out[j] += curve[4:]
    out[flat[-1][0]].append(flat[-1][1])
    return out


def _smooth(pts, sea):
    """The way as one smooth curve: the cubic nearest to it, with the same start and end (least squares, on the globe seen from above the
    middle of the way). A way at sea may not cross land the way it came from didn't: where it does it's drawn harder to that way, and if
    that isn't enough it gets a bend more; so does one that strays from a winding way by more than a thirtieth of its length."""
    r = np.radians(np.array(pts, float))
    P = np.stack([np.cos(r[:, 1]) * np.cos(r[:, 0]), np.cos(r[:, 1]) * np.sin(r[:, 0]), np.sin(r[:, 1])], 1)
    c = P[0] + P[-1]
    c /= np.linalg.norm(c)
    e = np.cross([0, 0, 1.0], c)
    e /= np.linalg.norm(e)
    F = np.stack([e, np.cross(c, e), c])
    U = P @ F.T
    a = np.arccos(np.clip(U[:, 2], -1, 1))
    Q = U[:, :2] * (a / np.maximum(np.sin(a), 1e-12))[:, None]  # (equal distances from the middle)
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]
    s = np.linspace(0, d[-1], 161)
    Q = np.stack([np.interp(s, d, Q[:, i]) for i in (0, 1)], 1)
    fine = np.linspace(0, 1, 2001)

    def lonlat(G):
        a = np.linalg.norm(G, axis=1)
        V = np.c_[G * np.where(a > 1e-9, np.sin(a) / np.maximum(a, 1e-9), 1)[:, None], np.cos(a)] @ F
        return np.degrees(np.unwrap(np.arctan2(V[:, 1], V[:, 0]))), np.degrees(np.arcsin(np.clip(V[:, 2], -1, 1)))

    on_land = lambda ll: shapely.LineString(np.c_[ll]).intersection(_land()).length
    limit = on_land(lonlat(Q)) + 0.3 if sea else 0
    good = None
    for deg in range(3, 11):
        bern = lambda t: np.stack([math.comb(deg, k) * (1 - t) ** (deg - k) * t ** k for k in range(deg + 1)], 1)
        pull = np.ones(len(s))
        for _ in range(10 if sea else 1):
            t = s / d[-1]
            for _ in range(12):
                A, w = bern(t), np.sqrt(pull)[:, None]
                B = np.linalg.lstsq(A[:, 1:-1] * w, (Q - A[:, :1] * Q[0] - A[:, -1:] * Q[-1]) * w, rcond=None)[0]
                G = bern(fine) @ np.vstack([Q[0], B, Q[-1]])
                t = np.maximum.accumulate(fine[((Q[:, None] - G[None]) ** 2).sum(2).argmin(1)])
                t[0], t[-1] = 0, 1
            if not sea or on_land(lonlat(G)) <= limit:
                break
            x, y = lonlat(bern(t) @ np.vstack([Q[0], B, Q[-1]]))
            pull[shapely.dwithin(_land(), shapely.points(x, y), 0.3)] *= 3
        else:
            continue
        good = G
        if max(np.sqrt(((q - G) ** 2).sum(1).min()) for q in Q) < d[-1] / 30:
            break
    if good is None:
        raise ValueError(f"no smooth way from {pts[0]} to {pts[-1]} that keeps off the land")
    G = good
    D = np.r_[0, np.cumsum(np.linalg.norm(np.diff(G, axis=0), axis=1))]
    n = max(40, min(110, math.ceil(math.degrees(D[-1]) / 0.6)))  # (enough that it's a curve in a close view too)
    x, y = lonlat(np.stack([np.interp(np.linspace(0, D[-1], n + 1), D, G[:, i]) for i in (0, 1)], 1))
    out = [(round((a + 180) % 360 - 180, 3), round(b, 3)) for a, b in zip(x.tolist(), y.tolist())]
    return [tuple(pts[0])] + out[1:-1] + [tuple(pts[-1])]


@functools.cache
def _coast():
    """the land in small pieces (1:50m), to look things up in quickly"""
    P = np.array([q for p in tlkit.land().geoms for x in range(-180, 180, 10) for y in range(-90, 90, 10)
                  if p.intersects(shapely.box(x, y, x + 10, y + 10)) for q in [shapely.clip_by_rect(p, x, y, x + 10, y + 10)] if not q.is_empty], dtype=object)
    return P, shapely.STRtree(P)


def _wet(pts):
    """how much of a way is over the sea, in degrees (the coast's own roughness and narrow straits aside)"""
    if len(pts) < 2 or max(abs(a[0] - b[0]) for a, b in zip(pts, pts[1:])) > 90:
        return 0
    L = shapely.LineString([p[:2] for p in pts])
    P, tree = _coast()
    return L.difference(shapely.union_all(P[tree.query(L, predicate="dwithin", distance=0.1)]).buffer(0.06)).length


def _march(points, at, col, name, kind, to, dot, over):
    """a march by its real way, smooth through all its places (see route)"""
    import warstory
    P = [tuple(p[:2]) for p in points]
    C = warstory.curve(P, 0.1)
    C = [(round(x, 3), round(y, 3)) for x, y in C]
    n = [min(range(len(C)), key=lambda i: math.hypot(C[i][0] - p[0], C[i][1] - p[1])) for p in P]
    n[0], n[-1] = 0, len(C) - 1
    for k in range(1, len(n)):  # (a way that comes back past a place: in the order it's travelled)
        if n[k] <= n[k - 1]:
            n[k] = min(range(n[k - 1] + 1, len(C)), key=lambda i: math.hypot(C[i][0] - P[k][0], C[i][1] - P[k][1]))
    for k, (i, j) in enumerate(zip(n, n[1:]), 1):
        if k not in over and _wet(C[i:j + 1]) > 0.05:
            raise ValueError(f"march {name}: from {P[k - 1]} to {P[k]} it crosses the sea ({_wet(C[i:j + 1]):.2f} degrees)")
    keep = set(n) | {C.index(p) for p in shapely.LineString(C).simplify(0.01).coords if p in C}
    far = lambda a, b: math.hypot((b[0] - a[0]) * math.cos(math.radians((a[1] + b[1]) / 2)), b[1] - a[1])
    pts = [C[i] for i in sorted(keep)]
    long = [0.0]
    for a, b in zip(pts, pts[1:]):
        long.append(long[-1] + far(a, b))
    where = {i: long[q] for q, i in enumerate(sorted(keep))}
    at = [(at, len(P))] if isinstance(at, (int, float)) else at
    if any(m < 1 or m > len(P) for _, m in at):
        raise ValueError(f"march {name}: it has {len(P)} points, not {at}")
    r = {"col": col, "kind": kind, "pts": [list(p) for p in pts], "at": [[y, round(where[n[m - 1]] / long[-1], 4)] for y, m in at]}
    r.update({k: v for k, v in (("n", name), ("slim", 1), ("dot", dot and 1)) if v})
    r["to"] = at[-1][0] if to is None else to
    return r


def route(points, at, col, name=None, kind="ship", w=None, dash=False, to=None, step=2.5, sea=None, slim=False, dot=False, land=None, over=False):
    """points: [(lon, lat), ...] or [(lon, lat, year), ...], the places on the way. at: when it's travelled, [(year, how many of the
    points it has reached by then), ...] (or just a year: all of it then). kind: "ship", "arrow" or "line" (what goes ahead of it). to: the
    year it goes. name: its entry in the key. sea: it finds
    its own way round the land between two points (as every ship does). slim (the user's choice, 2026-12-28): one smooth curve, drawn as a thin
    arrow that thickens a little on its way (all of them alike: w isn't used); dot: with a tiny dot where it sets off, only for a real place, such
    as a port, not for people leaving a whole region. A route that has stopped goes at its "to" (but
    not before a moment has shown it: a march that ended before the moment it's told in); one still going, but not new, is faded. With no "to"
    it stops where it arrives, as an army's march does. land: a march by its real way: it goes through every place given, and mustn't cross the
    sea, but for the legs whose numbers (from 1) are in land, such as land=(3,), or land=() for none. over: an arrow that isn't a ship's but does
    cross the sea (planes, a voyage told roughly); without it such an arrow stops the build."""
    if land is not None:
        return _march(points, at, col, name, kind, to, dot, land)
    sea = kind == "ship" if sea is None else sea
    pts, reach, d = [tuple(points[0][:2])], [0.0], 0.0
    way = [[p[:2] for p in points[:1]]] + [_by_sea(a[:2], b[:2]) if sea else [b[:2]] for a, b in zip(points, points[1:])]
    if sea:
        way = _rounded(way)
    for before, leg in zip(way, way[1:]):
        legs = before[-1:] + leg
        for q in [q for p, r in zip(legs, legs[1:]) for q in _arc(p, r, step)]:
            x0, y0, x1, y1 = map(math.radians, (*pts[-1], *q))
            d += math.acos(max(-1, min(1, math.sin(y0) * math.sin(y1) + math.cos(y0) * math.cos(y1) * math.cos(x1 - x0))))
            pts.append(q)
        reach.append(d)
    if slim:
        # (how far along it each place is, over the ground, as the app measures it)
        far = lambda a, b: math.hypot(((b[0] - a[0] + 180) % 360 - 180) * math.cos(math.radians((a[1] + b[1]) / 2)), b[1] - a[1])
        long = lambda q: np.r_[0, np.cumsum([far(a, b) for a, b in zip(q, q[1:])])]
        pts = _smooth(pts, sea)
        near = lambda p: min(range(len(pts)), key=lambda i: far(pts[i], p))
        l = long(pts)
        reach, d = [0.0] + [float(l[near(p)]) for p in points[1:-1]] + [float(l[-1])], float(l[-1])
    if slim and not sea and not over and _wet(pts) > 0.3:
        raise ValueError(f"route {name or points}: a land arrow crosses the sea ({_wet(pts):.1f} degrees)")
    at = [(at, len(points))] if isinstance(at, (int, float)) else at
    to = at[-1][0] if slim and to is None else to
    r = {"col": col, "kind": kind, "pts": [list(p) for p in pts], "at": [[y, round(reach[n - 1] / d, 4)] for y, n in at]}
    if any(n < 1 or n > len(points) for _, n in at):
        raise ValueError(f"route {name}: it has {len(points)} points, not {at}")
    r.update({k: v for k, v in (("n", name), ("w", w), ("dash", dash), ("slim", slim and 1), ("dot", dot and 1)) if v})
    if to is not None:  # (it can be the year 0, or before)
        r["to"] = to
    return r


def whole(holder, codes, a, b=None):
    return {c: [(a, b, holder)] for c in (codes.split() if isinstance(codes, str) else codes)}


def merge(*tables):
    out = {}
    for t in tables:
        for c, held in t.items():
            out.setdefault(c, []).extend(held)
    for c, held in out.items():
        held.sort(key=lambda h: h[0])
        for (a, b, h), (a2, _, h2) in zip(held, held[1:]):
            if b is None or b > a2:
                raise ValueError(f"{c}: {h} until {b} and {h2} from {a2} overlap")
    return out


def discs(places, r=0.35):
    """Small round spots, for places too small to have a shape of their own on the map"""
    import shapely
    return tlkit.union(*[shapely.Point(p).buffer(r, quad_segs=6) for p in places])
