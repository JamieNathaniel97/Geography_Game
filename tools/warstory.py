"""The stories of wars, with front lines that move (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7).

    W = War(a=dict(n="The Allies", ...), b=dict(...))       the sides; each gets a second holder, "ao", "bo": land its armies hold that isn't its own (not with taken=False: a civil war)
    W.home("a", shape, t0, t1)                              a side's own land, from t0 until t1 (None: always)
    W.take("b", shape, t0, t1)                              where a side's armies stand: what they hold there of the others' land is theirs. The later line wins
    W.other("x", shape, t0, t1)                             land of a holder of its own (a neutral, one that has left the war); a side can still take it
    W.pieces([t, ...])                                      the story's pieces, as things stood at each t (cells(), tools/empirestory.py)
    W.fronts([(t, until), ...], pairs=("ab",))              the front lines at each t: wherever two hostile sides' lands touch

    zone(line, back...)     the land on one side of a front line: the line's towns, then the corners behind it
    curve(line)             the line with its corners rounded once

A front line is never drawn apart from the land: it is where the two sides' areas meet, so the two can't disagree. The keyframes (the towns each line
ran by, on its date) are in each war's own file; tools/war_fronts.geojson has every line that came of them, one feature per war and date (written by
tools/build_timelines.py)."""
import functools

import shapely
import shapely.affinity

import tlkit
from empirestory import battle, cells, states, stop  # noqa: F401
from worldstory import discs, route  # noqa: F401

EPS = 0.03


def curve(line, n=1):
    for _ in range(n):
        out = [line[0]]
        for (a, b), (c, d) in zip(line, line[1:]):
            out += [(a * .75 + c * .25, b * .75 + d * .25), (a * .25 + c * .75, b * .25 + d * .75)]
        line = out + [line[-1]]
    return line


def zone(line, *back, smooth=1):
    return tlkit.polygonal(shapely.Polygon(curve(list(line), smooth) + list(back)))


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


def arrow(col, *p, at, name=None, to=None, dot=False, sea=False):
    """an army on the move, by the user's rules for arrows (2026-12-28)"""
    return route(list(p), at, col, name, kind="arrow", slim=True, to=to, dot=dot, sea=sea)


def ship(col, *p, at, **k):
    """…by sea: it finds its own way round the land"""
    return arrow(col, *p, at=at, sea=True, **k)


def clio(y, *nos):
    return states(*[(n, y) for n in nos])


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
        return out

    def pieces(self, times, **k):
        return cells([(t, self.at(t)) for t in times], self.H, **{"tol": 0.02, "tiny": 0.05, "clip": "50", **k})

    def area(self, t, side):
        A = self.at(t)
        return tlkit.union(*[A[k] for k in (side, side + "o") if k in A]) if side in A or side + "o" in A else shapely.Polygon()

    def fronts(self, spans, pairs=("ab",), least=0.6, within=None, tol=0.02, slim=0.025):
        """[[from, until, [[lon, lat], ...]], ...]; within: only the part inside it (a border no one was fighting on is no front); slim: slivers of land under
        twice as wide are left out first (two borders that don't quite agree)"""
        out = []
        for t, until in spans:
            for p in pairs:
                a, b = (self.area(t, s).buffer(-slim).buffer(slim) for s in (p if isinstance(p, tuple) else tuple(p)))
                if a.is_empty or b.is_empty:
                    continue
                g = a.boundary.intersection(b.buffer(EPS)).intersection(_ashore())
                w = within(t) if callable(within) else within
                if w is not None and w.is_empty:
                    continue
                if w is not None:
                    g = g.intersection(w)
                lines = [q for q in getattr(g, "geoms", [g]) if q.geom_type in ("LineString", "LinearRing")]
                if not lines:
                    continue
                m = shapely.line_merge(shapely.union_all(lines, grid_size=0.005))
                for q in getattr(m, "geoms", [m]):
                    q = q.simplify(tol)
                    if q.length >= least:
                        out.append([t, until, [[round(x, 2), round(y, 2)] for x, y in q.coords]])
        return out


@functools.cache
def _ashore():
    return tlkit.land().buffer(0.04)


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
