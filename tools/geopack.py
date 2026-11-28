"""Map files with their coordinates packed small: each geometry's rings and lines as whole numbers in steps of 10^-s degrees
(s is 3, about 100 m, unless the geometry needs finer: the detail tiles use 4), each point but the first written as the
step from the one before. About half the size, gzipped or not. js/geo.js (GG.unpack) turns them back into exactly the same
numbers the plain file held: q / 10^s is the same double as the plain file's "87.288".

A packed geometry is {"type": ..., "q": [...], "s": 4} ("s" left out when it's 3), in place of "coordinates". A geometry
with a coordinate on no such grid (s up to 6), a -0, or a third number (height) is left as it was. Nothing under
"properties" is packed (the app doesn't look for geometries there).

The builders write their map files with geopack.dumps; build_uk.py reads one back with geopack.load.
    python tools/geopack.py FILE...      packs existing files in place (the same as building them again)
"""
import json
import math
import pathlib
import sys

GEOMS = {"Point", "MultiPoint", "LineString", "MultiLineString", "Polygon", "MultiPolygon"}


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
    """v is exactly a whole number of 10^-s steps (and not -0, which q / 10^s can't give back)."""
    f = 10 ** s
    q = round(v * f)
    return q / f == v and math.copysign(1.0, q / f) == math.copysign(1.0, v)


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


def unpack(o):
    """The plain value again (as js/geo.js GG.unpack does)."""
    if isinstance(o, list):
        return [unpack(v) for v in o]
    if isinstance(o, dict):
        if "q" in o and o.get("type") in GEOMS:
            t, q, f = o["type"], o["q"], 10 ** o.get("s", 3)
            c = ([q[0] / f, q[1] / f] if t == "Point" else _unline(q, f) if t in ("MultiPoint", "LineString")
                 else [_unline(r, f) for r in q] if t in ("MultiLineString", "Polygon") else [[_unline(r, f) for r in p] for p in q])
            return {("coordinates" if k == "q" else k): (c if k == "q" else v) for k, v in o.items() if k != "s"}
        return {k: (v if k in ("properties", "coordinates") else unpack(v)) for k, v in o.items()}
    return o


def dumps(obj, **kw):
    """json.dumps of the object with its geometries packed (the same options as json.dumps)."""
    return json.dumps(pack(obj), **kw)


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
