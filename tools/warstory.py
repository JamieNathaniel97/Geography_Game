"""The stories of wars, with front lines that move (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7).

    W = War(a=dict(n="The Allies", ...), b=dict(...))       the sides; each gets a second holder, "ao", "bo": land its armies hold that isn't its own (not with taken=False: a civil war)
    W.home("a", shape, t0, t1)                              a side's own land, from t0 until t1 (None: always)
    W.take("b", shape, t0, t1)                              where a side's armies stand: what they hold there of the others' land is theirs. The later line wins
    W.other("x", shape, t0, t1)                             land of a holder of its own (a neutral, one that has left the war); a side can still take it
    W.pieces([t, ...])                                      the story's pieces, as things stood at each t (cells(), tools/empirestory.py)
    W.fronts([(t, until), ...], pairs=("ab",))              the front lines at each t: wherever two hostile sides' lands touch

    blob([...])             an area by hand, with a smooth outline (the stories' own files call it P)
    zone(line, back...)     the land on one side of a front line: the line's towns, then the corners behind it
    curve(line)             a smooth line through all its towns

No line is drawn along a front: the colours show it (the user, 2026-12-31). fronts() is only for the builder's check that a battle shown is near the front of its date.
The keyframes (the towns each line ran by, on its date) are in each war's own file."""
import functools
import json

import numpy as np
import shapely
import shapely.affinity

import tlkit
from empirestory import battle, cells, states, stop  # noqa: F401
from worldstory import discs, route  # noqa: F401

EPS = 0.03


def curve(line, step=0.04):
    """a smooth line through all of a line's points (a centripetal Catmull-Rom curve, which never loops), a point every `step` degrees or so"""
    P = [np.array(p, float) for k, p in enumerate(line) if not k or tuple(p) != tuple(line[k - 1])]
    if len(P) < 3:
        return [tuple(p) for p in P]
    P = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]
    out = [tuple(float(v) for v in P[1])]
    for a, b, c_, d in zip(P, P[1:], P[2:], P[3:]):
        t0, t1 = 0, max(1e-6, np.linalg.norm(b - a) ** .5)
        t2 = t1 + np.linalg.norm(c_ - b) ** .5
        t3 = t2 + np.linalg.norm(d - c_) ** .5
        n = max(1, min(12, round(np.linalg.norm(c_ - b) / step)))
        for t in np.linspace(t1, t2, n + 1)[1:]:
            mix = lambda p, q, u, v: (v - t) / (v - u) * p + (t - u) / (v - u) * q
            A1, A2, A3 = mix(a, b, t0, t1), mix(b, c_, t1, t2), mix(c_, d, t2, t3)
            out.append(tuple(float(v) for v in mix(mix(A1, A2, t0, t2), mix(A2, A3, t1, t3), t1, t2)))
        out[-1] = (float(c_[0]), float(c_[1]))
    return out


def blob(pts, holes=None):
    """a hand-drawn area, its outline smooth through all its points (a side over 1.6 degrees long is straight in its middle)"""
    P = [tuple(p) for p in pts]
    P = P[:-1] if P[0] == P[-1] else P
    if len(P) < 3 or holes:
        return shapely.Polygon(pts, holes)
    out = []
    for (a, b), (x, y) in zip(P, P[1:] + P[:1]):
        n = ((x - a) ** 2 + (y - b) ** 2) ** .5
        k = min(0.3, 0.8 / n)
        out += [(a, b)] + ([(a + (x - a) * k, b + (y - b) * k), (x - (x - a) * k, y - (y - b) * k)] if n > 1.6 else [])
    m = curve(out[-2:] + out + out[:3])
    i, j = m.index(out[0]), len(m) - 1 - m[::-1].index(out[0])
    g = shapely.Polygon(m[i:j])
    return g if g.is_valid else tlkit.polygonal(shapely.Polygon(P))


def zone(line, *back, smooth=1):
    return tlkit.polygonal(shapely.Polygon((curve(list(line)) if smooth else list(line)) + list(back)))


def soft(g, r=0.35):
    """a shape with its corners rounded off, r degrees"""
    return tlkit.polygonal(g.buffer(r).buffer(-2 * r).buffer(r))


def cut(g, *q):
    return tlkit.polygonal(g.difference(tlkit.union(*q)))


def both(g, *q):
    return tlkit.polygonal(g.intersection(tlkit.union(*q)))


def c(*a3):
    return tlkit.union(*[tlkit.country(k) for k in a3])


def spot(x, y, r, flat=0.62):
    """a round pocket (a besieged town, a bridgehead), r degrees of longitude wide each way"""
    return shapely.affinity.scale(shapely.Point(x, y).buffer(r), 1, flat)


def arrow(col, *p, at, name=None, to=None, dot=False, sea=False, **k):
    """an army on the move, by the user's rules for arrows (2026-12-28)"""
    return route(list(p), at, col, name, kind="arrow", slim=True, to=to, dot=dot, sea=sea, **k)


def ship(col, *p, at, **k):
    """…by sea: it finds its own way round the land"""
    return arrow(col, *p, at=at, sea=True, **k)


def clio(y, *nos):
    return snapped(states(*[(n, y) for n in nos]), today=y >= 1800)


R = 0.1  # (half the width, in degrees, of a strip that is only one map's roughness beside another's)
_open = lambda g, r: g.buffer(-r).buffer(r * 1.02)


@functools.cache
def _cells(today):
    g = [p for a in tlkit._world().values() for p in getattr(a, "geoms", [a])] if today else list(tlkit.land().geoms)
    return np.array(g, dtype=object), shapely.STRtree(g)


def snapped(g, today=True):
    """An old state's shape with the world map's own coasts, and (today) its own borders, wherever the two differ by no more than a thin strip: Cliopatria's lines
    are drawn coarsely, in steps of some 10 km, and beside the detailed ones they'd leave slivers and jagged edges. A border of its own stays as it is."""
    C, tree = _cells(today)
    shapely.prepare(g)
    out = []
    for i in tree.query(g, predicate="intersects"):
        c = C[i]
        if shapely.contains_properly(g, c):
            out.append(c)
            continue
        near = shapely.box(*(np.array(shapely.bounds(c)) + [-.01, -.01, .01, .01]))
        q = tlkit.polygonal(c.intersection(g))
        if c.area < 0.15 or _open(c, R).is_empty:  # (a small one: all or nothing, unless a good part of it is somebody else's)
            out.append(c if q.area > 0.9 * c.area else q if q.area > 0.1 * c.area else shapely.Polygon())
            continue
        if _open(q, R).is_empty:
            continue
        miss = _open(tlkit.polygonal(c.difference(g)), R)
        if miss.is_empty:
            out.append(c)
            continue
        got = tlkit.polygonal(c.difference(miss.intersection(near)))
        core = _open(q, R)
        out.append(shapely.MultiPolygon([p for p in getattr(got, "geoms", [got]) if p.intersects(core)]))
    return tlkit.union(*out)


def tidied(A, r=0.045, big=0.04):
    """A hand-drawn area cuts bits off a coast or a border: a spit, a strip, a corner on the wrong side of a lagoon. Every such thin bit (under 2r wide) or
    scrap that touches another side's land goes to that side, where one of the two is land that was taken."""
    A = dict(A)
    parts = lambda g: [p for p in getattr(g, "geoms", [g]) if p.geom_type == "Polygon"]
    for _ in range(2):
        moves = []
        for k, g in A.items():
            core = g.buffer(-r)
            core = shapely.union_all([p for p in parts(core.buffer(r * 1.1)) if p.area > 0.02])  # (a small place all of its own stays, below)
            if core.is_empty:
                continue
            for p in parts(g.difference(core)):
                if not 0.0003 < p.area < big:
                    continue
                near = p.buffer(0.004)
                own = near.intersection(core).area
                best = max(((near.intersection(h).area, j) for j, h in A.items() if j != k and (j.endswith("o") or k.endswith("o")) and near.intersects(h)), default=(0, None))
                if best[0] > 0.0001 and best[0] > 0.3 * own:
                    moves.append((k, best[1], p))
        if not moves:
            break
        go = {}
        for k, j, p in moves:
            go.setdefault(k, {}).setdefault(j, []).append(p.buffer(0.0005))
        for k, to in go.items():  # (all of one side's at once: one by one it took minutes in the Pacific)
            whole = A[k]
            A[k] = cut(whole, shapely.union_all([p for ps in to.values() for p in ps]))
            for j, ps in to.items():
                A[j] = tlkit.union(A[j], both(shapely.union_all(ps), whole))
    fine = lambda g: tlkit.polygonal(shapely.set_precision(tlkit.polygonal(g.buffer(0.0008, join_style="mitre").buffer(-0.0016, join_style="mitre").buffer(0.0008, join_style="mitre")), 0.001))
    return {k: fine(g) for k, g in A.items() if not g.is_empty}  # (without the hairs that the cuts leave, which the 0.01 grid can't take)


class War:
    def __init__(self, others=None, **sides):
        self.sides, self.H = list(sides), {}
        for k, h in sides.items():
            h = dict(h)
            taken = h.pop("taken", None)
            self.H[k] = h
            if taken is not False:
                self.H[k + "o"] = {"n": f"Held by {h.get('by', h['n'])}", "short": f"Held by {h.get('by', h['n'])}", "col": h["col"], "hatch": True,
                                   "note": "Land its armies had taken. The front lines are approximate.", **(taken or {})}
        for h in self.H.values():
            h.pop("by", None)
        self.H.update(others or {})
        self.homes, self.takes, self._at = [], [], {}

    @property
    def HOLDERS(self):
        return self.H

    def home(self, side, g, t0=None, t1=None):
        self.homes.append((side, g, t0, t1))

    other = home

    def take(self, side, g, t0=None, t1=None):
        self.takes.append((side, g, t0, t1))

    def at(self, t):
        if t not in self._at:
            self._at[t] = self._lands(t)
        return self._at[t]

    def _lands(self, t):
        on = lambda L: [(s, g) for s, g, a, b in L if (a is None or a <= t) and (b is None or t < b)]
        own = {}
        done = None
        for s, g in reversed(on(self.homes)):  # (the later line wins)
            g = g if done is None else cut(g, done)
            done = g if done is None else tlkit.union(done, g)
            own[s] = tlkit.union(own[s], g) if s in own else g
        held, done = {}, None
        for s, g in reversed(on(self.takes)):
            g = g if done is None else cut(g, done)
            done = g if done is None else tlkit.union(done, g)
            held[s] = tlkit.union(held[s], g) if s in held else g
        out = {}
        for s, z in held.items():
            for o, g in own.items():
                q = both(g, z)
                if not q.is_empty:
                    k = s if o == s or s + "o" not in self.H else s + "o"
                    out[k] = tlkit.union(out[k], q) if k in out else q
        for o, g in own.items():
            q = g if done is None else cut(g, done)
            if not q.is_empty:
                out[o] = tlkit.union(out[o], q) if o in out else q
        return tidied(out) if held else out

    def pieces(self, times, **k):
        return cells([(t, self.at(t)) for t in times], self.H, **{"tol": 0.02, "tiny": 0.05, "clip": "50", **k})

    def area(self, t, side):
        A = self.at(t)
        return tlkit.union(*[A[k] for k in (side, side + "o") if k in A]) if side in A or side + "o" in A else shapely.Polygon()

    drawn = None  # the finished pieces, [(held, shape)], once tools/build_timelines.py has carried them out to the coast

    def _drawn(self, t, side):
        return shapely.union_all([g for held, g in self.drawn if any(h[2] in (side, side + "o") and h[0] <= t and (h[1] is None or t < h[1]) for h in held)])

    def fronts(self, spans, pairs=("ab",), least=0.6, within=None, tol=0.02, slim=0.025):
        """[[from, until, [[lon, lat], ...]], ...]; within: only the part inside it (a border no one was fighting on is no front); slim: slivers of land under
        twice as wide are left out (two borders that don't quite agree). The lines are the pieces' own edges, as they are on the map"""
        out = []
        for t, until in spans:
            for p in pairs:
                a, b = (self._drawn(t, s) for s in (p if isinstance(p, tuple) else tuple(p)))
                if a.is_empty or b.is_empty:
                    continue
                g = a.boundary.intersection(b.boundary.buffer(0.011))  # (edge to edge: off the coast one side's pieces can run on a little over the other's)
                if g.is_empty:
                    continue
                g = g.intersection(_ashore(tuple(round(v) for v in g.buffer(1).bounds)))
                A, B = (shapely.intersection(x, g.buffer(0.5)).buffer(-slim).buffer(slim * 1.05) for x in (a, b))
                g = g.intersection(A.buffer(slim)).intersection(B.buffer(slim))  # (not round a sliver)
                w = within(t) if callable(within) else within
                if w is not None and w.is_empty:
                    continue
                if w is not None:
                    g = g.intersection(w)
                lines = [q for q in getattr(g, "geoms", [g]) if q.geom_type in ("LineString", "LinearRing")]
                if not lines:
                    continue
                out += [[t, until, L] for L in joined(lines, least)]
        return lasting(out)


def lasting(F):
    """a line that stays where it is from one moment to the next is there once"""
    out, last = [], {}
    for t, until, L in F:
        k = json.dumps(min(L, L[::-1]))
        if k in last and last[k][1] == t:
            last[k][1] = until
        else:
            last[k] = [t, until, L]
            out.append(last[k])
    return out


def pack(F):
    """[from, until, [x, y, dx, dy, dx, dy, ...]], in hundredths of a degree (js/timelines.js unpacks them)"""
    out = []
    for t, until, L in F:
        q = [(round(x * 100), round(y * 100)) for x, y in L]
        out.append([t, until, [v for k, (x, y) in enumerate(q) for v in ((x, y) if not k else (x - q[k - 1][0], y - q[k - 1][1]))]])
    return out


def unpack(F):
    return [[t, until, [[round(float(v), 2) for v in p] for p in np.cumsum(np.array(q).reshape(-1, 2), axis=0) / 100]] for t, until, q in F]


def joined(lines, least, gap=0.07):
    """lines as few and as long as they go: the ends of two that all but meet are joined, and what's still shorter than `least` (with all that touches it) goes"""
    m = shapely.line_merge(shapely.union_all(lines))
    L = [[tuple(round(v, 2) for v in p) for p in q.coords] for q in getattr(m, "geoms", [m]) if q.length > 0.02]
    far = lambda p, q: ((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2) ** .5
    while len(L) > 1:  # (the nearest two ends first)
        E = [(i, e, L[i][e]) for i in range(len(L)) for e in (0, -1)]
        d, a, b = min(((far(p[2], q[2]), p, q) for k, p in enumerate(E) for q in E[k + 1:] if q[0] != p[0]), key=lambda z: z[0])
        if d > gap:
            break
        i, j = a[0], b[0]
        new = (L[i][::-1] if a[1] == 0 else L[i]) + (L[j] if b[1] == 0 else L[j][::-1])
        L = [q for k, q in enumerate(L) if k not in (i, j)] + [new]
    out = []
    for q in L:
        g = shapely.LineString(q).simplify(0.004) if len(set(q)) > 1 else None
        if g is None:
            continue
        near = sum(shapely.LineString(o).length for o in L if len(set(o)) > 1 and shapely.LineString(o).distance(g) < gap)  # (itself too)
        if near >= least and g.length > 0.05:
            out.append([[round(x, 2), round(y, 2)] for x, y in g.coords])
    return out


@functools.cache
def _ashore(box):
    """the land the app draws (1:10m), in a box: a front line ends at the coast"""
    import storycoast
    return shapely.union_all([shapely.clip_by_rect(p, *box) for p in storycoast.ne10()[0] if p.intersects(shapely.box(*box))]).buffer(0.004)


def spans(times, end):
    """each moment's lines last until the next moment"""
    return list(zip(times, list(times[1:]) + [end]))


@functools.cache
def _story(id):
    import importlib

    from shapely.geometry import shape
    m = importlib.import_module("timelines." + id)
    P = m.pieces() if hasattr(m, "pieces") else m.PIECES
    return [(f["properties"]["held"], shape(f["geometry"])) for f in P] + [(held, tlkit.country(k)) for k, held in getattr(m, "ISO", {}).items()]


@functools.cache
def told(id, y, *keys):
    """the land that some holders have at a moment in another story, as that story draws it (and the hairlines between its pieces closed)"""
    g = tlkit.union(*[g for held, g in _story(id) if any(h[2] in keys and h[0] <= y and (h[1] is None or y < h[1]) for h in held)])
    return tlkit.polygonal(g.buffer(0.025, join_style="mitre").buffer(-0.025, join_style="mitre"))
