"""Disputed areas fitted to the map they're drawn on (jobs/align_disputes.md).

A disputed area (Natural Earth 1:10m, tools/build_disputes.py) is made of two kinds of edge: stretches that follow a
country's border, coast or lakeshore, and its own lines where it cuts through a country (Kashmir's Line of Control, the
front line in Donetsk, the Korean DMZ). Drawn on a map with other borders (the 1:50m world map, a country map), the first
kind must be that map's own lines, or the dotted outline runs beside the border instead of on it (the user, 2026-12-14).
So here each map's version is made from that map's lines: its lines, plus the dispute's own lines (only where the map has
no line of its own near them, stretched a little at their ends to meet the map's lines), cut the map into faces, and the
faces mostly inside the 1:10m area are the dispute. Its outline is then exactly the map's lines (the same numbers) where it
follows one.

As a library:  fit(D, map_lines, tol, ext)          the area D fitted to map_lines (a shapely line geometry)
               own_lines(D, ref_lines, tol)        D's own lines: its outline away from ref_lines
As a tool, for the country maps (each map's light level and detail level; written to data/disputes/<code>.json, which
the app loads with the map):
    python tools/fit_disputes.py              every country map
    python tools/fit_disputes.py ua ge in     those maps
The file records the fingerprint of the map it was fitted to (tests/: it must be up to date; run this after rebuilding a
country map).
"""
import hashlib
import json
import math
import pathlib
import sys

import shapely
from shapely.geometry import LineString, MultiLineString, box, mapping, shape
from shapely.ops import polygonize, unary_union

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import geopack  # noqa: E402

# for each kind of map: how far its version of a 1:10m border may lie from it (beyond that, the map has no such line; degrees),
# and how much the lines a dispute draws itself are simplified, to the map's own detail
FAR_LIGHT, SIMP_LIGHT = 0.06, 0.002
FAR_DETAIL = 0.06


def polygonal(g):
    g = shapely.make_valid(g)
    if g.geom_type in ("Polygon", "MultiPolygon"):
        return g
    return unary_union([p for p in getattr(g, "geoms", []) if p.geom_type in ("Polygon", "MultiPolygon")])


def lines_only(g):
    if g is None or g.is_empty:
        return []
    if g.geom_type == "LineString":
        return [g]
    if g.geom_type == "LinearRing":
        return [LineString(g.coords)]
    if g.geom_type == "MultiLineString":
        return list(g.geoms)
    if g.geom_type == "Polygon":
        return [LineString(r.coords) for r in [g.exterior, *g.interiors] if len(r.coords) > 1]
    return [x for part in getattr(g, "geoms", []) for x in lines_only(part)]


class Lines:
    """A map's lines, indexed: near(area) gives those around it, clipped and joined (joining all the world's lines at once
    is slow, and a single bad shape could spoil it)."""
    def __init__(self, geoms):
        self.lines = [l for g in geoms for l in lines_only(g)]
        self.tree = shapely.STRtree(self.lines)

    def near(self, area):
        idx = self.tree.query(area)
        if not len(idx):
            return MultiLineString()
        return unary_union([self.lines[i].intersection(area) for i in idx])


def as_lines(lines, area):
    """the lines around `area`: from a Lines index, or any line geometry clipped"""
    return lines.near(area) if hasattr(lines, "near") else lines.intersection(area)  # (a Lines: also when this file runs as the script)


def outline(g):
    """an area's outline as lines"""
    return unary_union(lines_only(g.boundary)) if not g.is_empty else MultiLineString()


def own_lines(D, ref_lines, tol):
    """D's outline away from ref_lines (more than tol from them): its own lines, where it cuts through a country.
    Bits shorter than 2 tol are dropped (they're where the outline only leaves a line for a moment)."""
    near = as_lines(ref_lines, box(*D.bounds).buffer(4 * tol + 0.05))
    rest = outline(D).difference(near.buffer(tol, quad_segs=2)) if not near.is_empty else outline(D)
    return [l for l in lines_only(shapely.line_merge(rest) if not rest.is_empty else rest) if l.length > 2 * tol]


def drawn_lines(D, lines10, map_lines, far, tol10=0.002):
    """The stretches of D's outline the map has no line for, so the dispute draws them itself: its own lines (away from
    every 1:10m border, coast and shore: a front line, a buffer zone's edge), and the stretches along a 1:10m line the map
    leaves out (more than `far` from any of its lines: the administrative boundary round Bir Tawil, which the 1:50m map
    doesn't have). Every other stretch follows a 1:10m line the map has its own version of, and the map's version is used."""
    frame = box(*D.bounds).buffer(far + 0.1)
    o = outline(D)
    l10 = as_lines(lines10, frame)
    own = o.difference(l10.buffer(tol10, quad_segs=2)) if not l10.is_empty else o
    along = o.intersection(l10.buffer(tol10, quad_segs=2)) if not l10.is_empty else MultiLineString()
    ml = as_lines(map_lines, frame)
    missing = along.difference(ml.buffer(far, quad_segs=2)) if not (along.is_empty or ml.is_empty) else along
    parts = unary_union([g for g in (own, missing) if not g.is_empty]) if not (own.is_empty and missing.is_empty) else MultiLineString()
    return [l for l in lines_only(shapely.line_merge(parts) if not parts.is_empty else parts) if l.length > 2 * tol10]


def joined(line, ml, reach):
    """the line with each open end joined to the map's nearest line (within reach) by a short straight piece that just
    crosses it, so the two meet exactly when the lines are cut into faces"""
    c = list(line.coords)
    if len(c) < 2 or c[0] == c[-1] or ml.is_empty:
        return line
    out = c[:]
    for end in (0, -1):
        p = shapely.Point(c[end])
        d = p.distance(ml)
        if d > reach:
            continue
        q = shapely.ops.nearest_points(p, ml)[1]
        dx, dy = q.x - p.x, q.y - p.y
        n = math.hypot(dx, dy)
        if n < 1e-9:  # (already on it: carry on a hair in the line's own direction)
            r = c[1] if end == 0 else c[-2]
            dx, dy = p.x - r[0], p.y - r[1]
            n = math.hypot(dx, dy) or 1
            tip = (p.x + dx / n * 1e-5, p.y + dy / n * 1e-5)
        else:
            tip = (q.x + dx / n * 1e-5, q.y + dy / n * 1e-5)
        if end == 0:
            out = [tip] + out
        else:
            out = out + [tip]
    return LineString(out)


def fit(D, map_lines, lines10, far, simp, share=0.5, extra=None):
    """D fitted to the map: the faces the map's lines and the lines D draws itself (drawn_lines, simplified by `simp` to the
    map's detail, each end joined to the map's nearest line) cut the map into, those with more than `share` of their area
    inside D. extra: the map's own lines that may stop short of the others (a country map's dotted disputed lines), joined
    to them the same way. Returns the area (empty if nothing fitted)."""
    frame = box(*D.bounds).buffer(far + 0.3, join_style=2)
    if extra is not None:
        ex = as_lines(extra, frame)
        if not ex.is_empty:
            base = as_lines(map_lines, frame)
            ex = [joined(l, base, 2.5 * far + 0.02) for l in lines_only(shapely.line_merge(ex))]
            map_lines = Lines([base, *ex])
    own = drawn_lines(D, lines10, map_lines, far)
    ml = as_lines(map_lines, frame)
    own = [joined(shapely.simplify(l, simp) if simp else l, ml, 2.5 * far + 0.02) for l in own]
    noded = unary_union([g for g in [ml, frame.exterior] + own if not g.is_empty])
    keep = []
    for f in polygonize(noded):
        if f.area <= 0 or not f.intersects(D):
            continue
        if f.intersection(D).area > share * f.area:
            keep.append(f)
    return polygonal(unary_union(keep)) if keep else shapely.Polygon()


def rounded(geom, nd):
    def r(c):
        return [round(c[0], nd), round(c[1], nd)] if isinstance(c[0], (int, float)) else [r(x) for x in c]
    m = mapping(geom)
    return {"type": m["type"], "coordinates": r(json.loads(json.dumps(m["coordinates"])))}


def check(D, got, label):
    """how the fitted area compares with the 1:10m one (printed when it's far off: a fit to look at)"""
    if got.is_empty:
        return f"{label}: nothing fitted"
    a, b = D.area, got.area
    inter = got.intersection(D).area
    if b > 1.6 * a + 0.002 or inter < 0.6 * a - 0.002:
        return f"{label}: area {b:.4f} vs {a:.4f} (overlap {inter:.4f})"
    return None


# ----- the country maps

def fingerprint(paths):
    h = hashlib.sha256()
    for p in paths:
        h.update(p.read_bytes())
    return h.hexdigest()[:16]


def ten_m_disputes():
    """{id: 1:10m area} for the disputes drawn as areas (tools/build_disputes.py), and the 1:10m countries' lines"""
    import build_disputes
    groups = build_disputes.groups()
    areas = {g["id"]: g["geom"] for g in groups if g.get("geom") is not None and not g.get("ring") and not g.get("country")}
    return areas, build_disputes.ten_m_lines()


def map_geoms(fc):
    """a map file's areas (by id) and all its lines"""
    areas = {}
    for f in fc["features"]:
        g = polygonal(shape(f["geometry"]))
        if not g.is_empty:
            areas[f["id"]] = unary_union([areas[f["id"]], g]) if f["id"] in areas else g
    lines = list(areas.values())
    for k in ("borders", "coast"):
        if fc.get(k):
            lines.append(shape(fc[k]))
    return areas, Lines(lines), (Lines([shape(fc["disputed"])]) if fc.get("disputed") else None)


def detail_geoms(code, fc):
    """the detail level's areas (the tiles' pieces joined again) and lines, or None"""
    d = fc.get("detail")
    if not d:
        return None, None, []
    pieces, lines, files = {}, [], []
    for name, *_ in d["tiles"]:
        p = ROOT / d["dir"] / f"{name}.json"
        files.append(p)
        t = geopack.load(str(p))
        for f in t["features"]:
            pieces.setdefault(f["id"], []).append(polygonal(shape(f["geometry"])))
        for k in ("coast", "borders"):
            if t.get(k) and t[k].get("coordinates"):
                lines.append(shape(t[k]))
    areas = {k: polygonal(unary_union(v)) for k, v in pieces.items()}
    # (the lines: each area's outline, less the tiles' cut lines, which the joined areas no longer have)
    return areas, Lines(list(areas.values())), files


def fit_map(code, areas10, lines10):
    src = ROOT / "data" / f"{code}-states.json"
    fc = geopack.load(str(src))
    if not isinstance(fc, dict) or "features" not in fc:
        return None
    areas, lines, dsp = map_geoms(fc)
    land = unary_union(list(areas.values()))
    dareas, dlines, dfiles = detail_geoms(code, fc)
    out = {"src": fingerprint([src] + dfiles), "light": {}, "detail": {}}
    notes = []
    for did, D in areas10.items():
        if not D.intersects(land) or D.intersection(land).area < 0.05 * D.area:
            continue
        g = fit(D, lines, lines10, FAR_LIGHT, SIMP_LIGHT, extra=dsp)
        n = check(D, g, f"{code} {did} light")
        if n:  # (too small for the map to have its lines, or out among the grey neighbours: its own shape, simplified)
            notes.append(n)
            g = shapely.simplify(D, SIMP_LIGHT, preserve_topology=True)
        if not g.is_empty:
            out["light"][did] = rounded(g, 4)
        if dareas:
            dl = unary_union(list(dareas.values()))
            # (only where the detail tiles cover it: elsewhere the map shows its light level there)
            if D.intersection(dl).area >= 0.9 * D.intersection(land).area:
                g2 = fit(D, dlines, lines10, FAR_DETAIL, 0, extra=dsp)
                n = check(D, g2, f"{code} {did} detail")
                if n:
                    notes.append(n)
                    g2 = D
                if not g2.is_empty:
                    out["detail"][did] = rounded(g2, 5)
    if not out["light"]:
        return None, notes
    return out, notes


def codes():
    return sorted(p.name[:-len("-states.json")] for p in (ROOT / "data").glob("*-states.json")
                  if p.name not in ("us-states.json",))


def main(args):
    areas10, lines10 = ten_m_disputes()
    dest = ROOT / "data" / "disputes"
    dest.mkdir(exist_ok=True)
    todo = args or codes()
    for code in todo:
        try:
            res = fit_map(code, areas10, lines10)
        except Exception as e:  # (a map file of another shape: the UK's, the time machine's)
            print(f"{code}: skipped ({e})")
            continue
        if res is None:
            continue
        out, notes = res
        p = dest / f"{code}.json"
        if out is None:
            if p.exists():
                p.unlink()
            continue
        p.write_text(geopack.dumps(out, separators=(",", ":")), encoding="utf8")
        print(f"{code}: {len(out['light'])} disputes ({len(out['detail'])} at the detail level), {p.stat().st_size // 1024} KB")
        for n in notes:
            print("   check:", n)


if __name__ == "__main__":
    main(sys.argv[1:])
