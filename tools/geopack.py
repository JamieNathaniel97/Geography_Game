"""Map files with their coordinates packed small: each geometry's rings and lines as whole numbers in steps of 10^-s degrees
(s is 3, about 100 m, unless the geometry needs finer: the detail tiles use 4), each point but the first written as the
step from the one before. About half the size, gzipped or not. js/geo.js (GG.unpack) turns them back into exactly the same
numbers the plain file held: q / 10^s is the same double as the plain file's "87.288".

A packed geometry is {"type": ..., "q": [...], "s": 4} ("s" left out when it's 3), in place of "coordinates". A geometry
with a coordinate on no such grid (s up to 6) or a third number (height) is left as it was. A -0 is packed as 0: it's
the same place (only the sign a rounding left), and it once kept whole files from being packed. Nothing under
"properties" is packed (the app doesn't look for geometries there).

Shared borders (2026-12-12): the border between two areas was in the file three times, in each area's outline and again
in the file's border lines (57% of the country maps' line segments were repeats). share() keeps each stretch once, in the
file's "arcs": {"q": [...], "s": 4}, each arc packed as a line is ("s" left out when it's 3). A geometry then lists its
rings' and lines' arcs in "a" in place of "q": arc i, or ~i (that is -1 - i) for arc i backwards. A ring or line is its
arcs joined end to end, each arc starting on the point the one before it ended on (that point written once). Every ring
is cut at its own first point, so the rings come back exactly as they were, from the same first point.

The builders write their map files with geopack.dumps; build_uk.py reads one back with geopack.load.
    python tools/geopack.py FILE...      packs existing files in place (the same as building them again)
"""
import collections
import json
import math
import pathlib
import sys
import zlib

GEOMS ={"Point", "MultiPoint", "LineString", "MultiLineString", "Polygon", "MultiPolygon"}
LINES = {"LineString", "MultiLineString", "Polygon", "MultiPolygon"}  # (the geometries whose lines can share arcs)


def _points(t, c):
    """The geometry's points ([lon, lat] lists), whatever its type."""
    if t == "Point":
        return [c]
    if t in ("MultiPoint", "LineString"):
        return c
    if t in ("MultiLineString", "Polygon"):
        return [p for r in c for p in r]
    return [p for poly in c for r in poly for p in r]


def _on_grid(v, s):
    """v is exactly a whole number of 10^-s steps (a -0 is 0: q / 10^s gives 0 back, the same place)."""
    f = 10 ** s
    return round(v * f) / f == v


def pack_geom(g):
    t, c = g.get("type"), g.get("coordinates")
    if t not in GEOMS or not isinstance(c, list):
        return g
    pts = _points(t, c)
    if not all(isinstance(p, list) and len(p) == 2 and all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in p) for p in pts):
        return g
    s = next((s for s in range(7) if all(_on_grid(v, s) for p in pts for v in p)), None)
    if s is None:
        return g
    f = 10 ** s

    def line(ps):
        out, px, py = [], 0, 0
        for x, y in ps:
            x, y = round(x * f), round(y * f)
            out += [x - px, y - py]
            px, py = x, y
        return out

    q = ([round(c[0] * f), round(c[1] * f)] if t == "Point" else line(c) if t in ("MultiPoint", "LineString")
         else [line(r) for r in c] if t in ("MultiLineString", "Polygon") else [[line(r) for r in poly] for poly in c])
    out = {}
    for k, v in g.items():
        if k == "coordinates":
            out["q"] = q
            if s != 3:
                out["s"] = s
        else:
            out[k] = v
    return out


def pack(o):
    """A copy of a JSON value with every geometry in it packed (except under "properties")."""
    if isinstance(o, list):
        return [pack(v) for v in o]
    if isinstance(o, dict):
        if o.get("type") in GEOMS and "coordinates" in o:
            return pack_geom(o)
        return {k: (v if k == "properties" else pack(v)) for k, v in o.items()}
    return o


def _unline(a, f):
    out, x, y = [], 0, 0
    for i in range(0, len(a), 2):
        x += a[i]; y += a[i + 1]
        out.append([x / f, y / f])
    return out


def _parts(t, n):
    """A packed geometry's lines (its "q" or "a" for each ring or line), in order."""
    return [n] if t == "LineString" else n if t in ("MultiLineString", "Polygon") else [r for p in n for r in p]


def _nest(t, n, lines):
    """The geometry's nesting (as `n`), with each line taken in order from the iterator `lines`."""
    return next(lines) if t == "LineString" else [next(lines) for _ in n] if t in ("MultiLineString", "Polygon") \
        else [[next(lines) for _ in p] for p in n]


def _absolute(a):
    """A packed line's points, as whole-number (x, y) pairs."""
    out, x, y = [], 0, 0
    for i in range(0, len(a), 2):
        x += a[i]; y += a[i + 1]
        out.append((x, y))
    return out


def _steps(pts):
    """The points packed as a line: the first, then each as the step from the one before."""
    out, px, py = [], 0, 0
    for x, y in pts:
        out += [x - px, y - py]
        px, py = x, y
    return out


def share(obj):
    """The packed file (pack's result) with the stretches its rings and lines share kept once, in its "arcs" (see the top
    of this file). Changes obj itself and returns it; a file it wouldn't make smaller is left as it was."""
    if not isinstance(obj, dict) or "arcs" in obj or obj.get("type") == "Topology":
        return obj
    found = []

    def walk(o):
        if isinstance(o, list):
            for v in o:
                walk(v)
        elif isinstance(o, dict):
            if o.get("type") in LINES and "q" in o:
                found.append(o)
                return
            for k, v in o.items():
                if k != "properties":
                    walk(v)
    walk(obj)
    # the arcs have one scale: the one most points use (a geometry on another keeps its own "q"; so does one with a line of
    # fewer than two points)
    use = collections.Counter()
    for g in found:
        use[g.get("s", 3)] += sum(len(p) for p in _parts(g["type"], g["q"]))
    if not use:
        return obj
    s = use.most_common(1)[0][0]
    geoms = [g for g in found if g.get("s", 3) == s and all(len(p) >= 4 for p in _parts(g["type"], g["q"]))]
    lines = [_absolute(p) for g in geoms for p in _parts(g["type"], g["q"])]
    if len(lines) < 2:
        return obj
    # cut each line where lines meet or part: at its ends (a ring's first point), and at a point whose neighbours on
    # this line aren't the ones it has on another (or elsewhere on this one)
    cut, beside = set(), {}
    for pts in lines:
        cut.add(pts[0])
        cut.add(pts[-1])
        for i in range(1, len(pts) - 1):
            a, b = pts[i - 1], pts[i + 1]
            pair = (a, b) if a <= b else (b, a)
            if beside.setdefault(pts[i], pair) != pair:
                cut.add(pts[i])
    arcs, index = [], {}

    def arc(seg):
        k = index.get(seg)
        if k is None:
            back = index.get(seg[::-1])
            if back is not None:
                return ~back
            k = index[seg] = len(arcs)
            arcs.append(seg)
        return k

    def refs(pts):
        out, start = [], 0
        for i in range(1, len(pts)):
            if pts[i] in cut or i == len(pts) - 1:
                out.append(arc(tuple(pts[start:i + 1])))
                start = i
        return out
    text = lambda v: json.dumps(v, separators=(",", ":"), ensure_ascii=False).encode("utf8")
    before = text(obj)
    it, kept = iter([refs(pts) for pts in lines]), []
    for g in geoms:
        n = _nest(g["type"], g["q"], it)
        items = list(g.items())
        kept.append((g, items))
        g.clear()
        for k, v in items:
            if k == "q":
                g["a"] = n
            elif k != "s":
                g[k] = v
    obj["arcs"] = {"q": [_steps(seg) for seg in arcs], **({"s": s} if s != 3 else {})}
    # kept only if the file is smaller both as it's stored and as it's sent (zipped): a file of many little islands shares
    # little, and its arcs' first points can zip worse than its lines did
    after = text(obj)
    if len(after) >= len(before) or len(zlib.compress(after, 6)) >= len(zlib.compress(before, 6)):
        for g, items in kept:
            g.clear()
            g.update(items)
        del obj["arcs"]
    return obj


def _unshare(o):
    """A file with shared arcs (share's result) as one with each geometry's own coordinates."""
    A = o["arcs"]
    f = 10 ** A.get("s", 3)
    arcs = [_absolute(a) for a in A["q"]]

    def join(rs):
        pts = []
        for r in rs:
            seg = arcs[r] if r >= 0 else arcs[~r][::-1]
            pts.extend(seg[1:] if pts else seg)
        return [[x / f, y / f] for x, y in pts]

    def walk(v):
        if isinstance(v, list):
            return [walk(x) for x in v]
        if isinstance(v, dict):
            if "a" in v and v.get("type") in LINES:
                c = _nest(v["type"], v["a"], iter([join(rs) for rs in _parts(v["type"], v["a"])]))
                return {("coordinates" if k == "a" else k): (c if k == "a" else x) for k, x in v.items()}
            return {k: (x if k in ("properties", "coordinates") else walk(x)) for k, x in v.items()}
        return v
    return walk({k: v for k, v in o.items() if k != "arcs"})


def _unpack(o):
    if isinstance(o, list):
        return [_unpack(v) for v in o]
    if isinstance(o, dict):
        if "q" in o and o.get("type") in GEOMS:
            t, q, f = o["type"], o["q"], 10 ** o.get("s", 3)
            c = ([q[0] / f, q[1] / f] if t == "Point" else _unline(q, f) if t in ("MultiPoint", "LineString")
                 else [_unline(r, f) for r in q] if t in ("MultiLineString", "Polygon") else [[_unline(r, f) for r in p] for p in q])
            return {("coordinates" if k == "q" else k): (c if k == "q" else v) for k, v in o.items() if k != "s"}
        return {k: (v if k in ("properties", "coordinates") else _unpack(v)) for k, v in o.items()}
    return o


def unpack(o):
    """The plain value again (as js/geo.js GG.unpack does): a whole file, whose shared arcs are at its top."""
    if isinstance(o, dict) and isinstance(o.get("arcs"), dict) and "q" in o["arcs"]:
        o = _unshare(o)
    return _unpack(o)


def dumps(obj, **kw):
    """json.dumps of the object with its geometries packed and their shared borders kept once (the same options as
    json.dumps)."""
    return json.dumps(share(pack(obj)), **kw)


def load(path):
    """A map file, unpacked (it may be packed or plain)."""
    return unpack(json.loads(pathlib.Path(path).read_text(encoding="utf8")))


def main(paths):
    for p in map(pathlib.Path, paths):
        raw = p.read_bytes()
        obj = json.loads(raw.decode("utf8"))
        # the same options the builders write with: compact, and raw non-ASCII letters if the file has them
        out = dumps(unpack(obj), separators=(",", ":"), ensure_ascii=not any(b > 127 for b in raw))
        if unpack(json.loads(out)) != unpack(obj):
            sys.exit(f"{p}: packing would change it")
        p.write_bytes(out.encode("utf8"))
        print(f"{p}: {len(raw) / 1e3:.0f} -> {len(out.encode('utf8')) / 1e3:.0f} KB")


if __name__ == "__main__":
    main(sys.argv[1:])
