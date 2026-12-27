"""Shapes and helpers for the timelines and stories (Timelines.md; tools/build_timelines.py builds them).

Every piece of a land timeline or story is made from shapes already in the app or its downloads, so its coast and borders
line up with the map it's drawn on:
    country(a3)              a country of the world map (data/world-50m.json, its ISO3 code; "T-..." codes are the grey
                             territories, as the world map has them)
    admin1(a3, names)        provinces of one country (Natural Earth 1:10m admin 1, public domain; tools/downloads/ne10)
    lakes10(w, s, e, n)      Natural Earth's 1:10m lakes in a box: the world map cuts them out of its 1:10m land
    part(map, ids)           parts of one of the app's own country maps (data/<map>-*.json)
    polity(no, year)         a state as Cliopatria draws it in that year (data/history: the time machine's map, CC BY 4.0)
    box(w, s, e, n)          a lon/lat box, to cut a shape (shapely's intersection / difference)
    union(*gs)               shapes joined
    land()                   all the world map's land (pieces are cut to it: the time machine clips to the same land)
A piece is written with piece(id, name, geom, held, **props): held is [(from, to or None, holder key), ...], each the
years [from, to) a holder held it (to = the year it was lost).

Packed with tools/geopack.py; js/geo.js GG.unpack reads it.
"""
import functools
import json
import math
import pathlib
import sys

import shapely
import shapely.affinity
from shapely.geometry import box as _box, mapping, shape
from shapely.ops import unary_union

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import geopack  # noqa: E402

NE10 = ROOT / "tools" / "downloads" / "ne10"


def polygonal(g):
    """Only the areas of a shape (a collection's points and lines dropped), valid."""
    if g is None or g.is_empty:
        return shapely.Polygon()
    g = shapely.make_valid(g)
    if g.geom_type in ("Polygon", "MultiPolygon"):
        return g
    if hasattr(g, "geoms"):
        ps = [p for x in g.geoms for p in (x.geoms if x.geom_type == "MultiPolygon" else [x]) if x.geom_type in ("Polygon", "MultiPolygon")]
        return unary_union(ps) if ps else shapely.Polygon()
    return shapely.Polygon()


def box(w, s, e, n):
    return _box(w, s, e, n)


def dateline(g):
    """A map file's shape with its rings that cross the date line made whole, in -180..180. The world map's files store a
    ring that crosses it (Russia's Chukotka, Wrangel Island, Fiji) as one that jumps from 180 to -180, which d3 draws
    right on the sphere but shapely reads as a ring running back across the whole map: a false band of land around the
    world (Russia's ran over Scandinavia, the Atlantic and Canada at 65-69 N). Each such polygon's longitudes are made
    continuous, and it is cut at the date line, the part past it moved back by 360 degrees."""
    if g is None or g.is_empty or g.geom_type not in ("Polygon", "MultiPolygon"):
        return g
    jumps = lambda cs: sum(abs(a[0] - b[0]) > 180 for a, b in zip(cs, cs[1:]))

    def unwrap(cs):
        out, off, prev = [], 0.0, None
        for x, y in cs:
            if prev is not None:
                if x + off - prev > 180:
                    off -= 360
                elif prev - (x + off) > 180:
                    off += 360
            out.append((x + off, y))
            prev = x + off
        return out
    parts, fixed = [], False
    for p in getattr(g, "geoms", [g]):
        rings = [list(p.exterior.coords)] + [list(r.coords) for r in p.interiors]
        n = [jumps(r) for r in rings]
        if not any(n) or any(k % 2 for k in n):  # (none; or a ring around a pole, Antarctica's, which crosses once: as it is)
            parts.append(p)
            continue
        shell = unwrap(rings[0])
        mid = sum(x for x, _ in shell) / len(shell)  # (the shell kept where most of it is)
        k = -360 * round(mid / 360) if abs(mid) > 180 else 0
        shell = [(x + k, y) for x, y in shell]
        sp = shapely.Polygon(shell)
        holes = []
        for r in rings[1:]:
            r = unwrap(r)
            for d in (0, 360, -360):  # (a hole moved to where the shell is)
                if sp.contains(shapely.Point(r[0][0] + d, r[0][1])):
                    holes.append([(x + d, y) for x, y in r])
                    break
        fixed = True
        q = shapely.make_valid(shapely.Polygon(shell, holes))
        for lo, shift in ((-540, 360), (-180, 0), (180, -360)):
            bit = q.intersection(_box(lo, -90, lo + 360, 90))
            if not bit.is_empty:
                parts.append(shapely.affinity.translate(bit, shift))
    if not fixed:
        return g  # (as it was read: polygonal() makes it valid, as before)
    flat = [x for q in parts for x in getattr(q, "geoms", [q]) if x.geom_type == "Polygon" and not x.is_empty]
    return shapely.MultiPolygon(flat)


def union(*gs):
    flat = []
    for g in gs:
        flat.extend(g if isinstance(g, (list, tuple)) else [g])
    return polygonal(unary_union([g for g in flat if g is not None and not g.is_empty]))


# ----- the world map's countries (ISO3 -> the world map's numeric id) -----

def filled(g):
    """A shape without its holes (the lakes that a district's own file leaves out)."""
    g = polygonal(g)
    return union(*[shapely.Polygon(p.exterior) for p in getattr(g, "geoms", [g])])


@functools.cache
def _countries():
    return json.loads((ROOT / "data" / "countries.json").read_text(encoding="utf8"))


@functools.cache
def _world(scale="50m"):
    import geopandas as gpd
    w = gpd.read_file(ROOT / "data" / f"world-{scale}.json", layer="countries")
    out = {}
    for i, g in zip(w["id"], w.geometry.values):
        g = polygonal(dateline(g))
        out[str(i)] = union(out[str(i)], g) if str(i) in out else g
    return out


def country(a3, scale="50m"):
    """A country of the world map by its ISO3 code (or a grey territory's world-map id, "T-..."); scale "110m": its
    land as the time machine draws it (the world map's 1:110m file)."""
    W = _world(scale)
    if a3 in W:
        return W[a3]
    ids = {c["iso"]: c["id"] for c in _countries()}
    if a3 not in ids or ids[a3] not in W:
        raise KeyError(f"no country {a3} on the world map's {scale} file")
    return W[ids[a3]]


def inside(g, *a3):
    """The part of a shape that's in those countries of today. A cut along their borders looks like a border; one along a line
    of longitude looks like a ruler's edge."""
    return polygonal(g.intersection(union(*map(country, a3)).buffer(0.05)))


@functools.cache
def land():
    return union(list(_world().values()))


@functools.cache
def _reaching(w, s, e, n):
    return union([g for g in _world().values() if g.intersects(box(w, s, e, n))])


def near(g, w, s, e, n):
    """g, in today's countries that reach into the box: so a neighbour's land ends at a border, not in a straight cut."""
    return polygonal(g.intersection(_reaching(w, s, e, n)))


@functools.cache
def land110():
    """The world map's 1:110m land: the time machine clips every story to it, so a story's pieces need no finer coast."""
    import geopandas as gpd
    w = gpd.read_file(ROOT / "data" / "world-110m.json", layer="countries")
    return union([polygonal(dateline(g)) for g in w.geometry.values])


@functools.cache
def land110_isles():
    """land110(), with the 1:50m map's islands that it leaves out (Mauritius, Malta, Barbados)."""
    L = land110()
    shapely.prepare(L)
    return union(L, *[p for g in _world().values() for p in getattr(g, "geoms", [g]) if not L.intersects(p)])


# ----- Natural Earth's provinces -----

@functools.cache
def _admin1():
    import geopandas as gpd
    return gpd.read_file(NE10 / "ne_10m_admin_1_states_provinces.geojson")


def admin1_names(a3):
    a = _admin1()
    return sorted(n for n in a[a["adm0_a3"] == a3]["name"].tolist() if isinstance(n, str))


@functools.cache
def _countries_tree():
    ids, gs = zip(*_world().items())
    return ids, gs, shapely.STRtree(gs)


def _abroad(a3, mine, w, s, e, n):
    """The other countries' land in a box round these provinces, on the world map."""
    ids, gs, tree = _countries_tree()
    near_ = [int(k) for k in tree.query(box(w, s, e, n), predicate="intersects")]
    own = {c["iso"]: c["id"] for c in _countries()}.get(a3)
    if own not in ids:  # (Kosovo, and territories: the one with most of these provinces)
        own = ids[max(near_, key=lambda k: shapely.intersection(gs[k], mine).area)] if near_ else None
    return union([polygonal(shapely.clip_by_rect(gs[k], w, s, e, n)) for k in near_ if ids[k] != own])


def admin1(a3, names, grow=0.06):
    """These provinces of one country (Natural Earth names, as admin1_names lists them), grown a little out to sea (the
    world map's coast is simpler) but not into the country's other provinces, nor over the border: grown there too, they
    put Strasbourg and Salzburg in West Germany, 7 km of Canada in the United States. (They do reach the border the world
    map draws, which is simpler as well, so no gap is left between the two.)"""
    a = _admin1()
    rows = a[a["adm0_a3"] == a3]
    have = set(rows["name"])
    missing = [n for n in names if n not in have]
    if missing:
        raise KeyError(f"{a3}: no province {missing}; it has {sorted(have)}")
    mine = union([polygonal(g) for n, g in zip(rows["name"], rows.geometry.values) if n in names])
    if not grow:
        return mine
    others = union([polygonal(g) for n, g in zip(rows["name"], rows.geometry.values) if n not in names])
    more = mine.buffer(grow)
    return union(mine, polygonal(more.difference(union(others, _abroad(a3, mine, *more.bounds)))))


@functools.cache
def _lakes10():
    import geopandas as gpd
    return [polygonal(g) for g in gpd.read_file(NE10 / "ne_10m_lakes.geojson").geometry.values]


def lakes10(w, s, e, n):
    """Natural Earth's 1:10m lakes (public domain) that reach into the box w..e, s..n: the world map cuts them out of its
    1:10m land (tools/build_world_detail.py), so a piece at that coast leaves them out too."""
    b = _box(w, s, e, n)
    return union([g for g in _lakes10() if g.intersects(b)])


# ----- the app's own country maps -----

@functools.cache
def _rivers10():
    fc = json.loads((ROOT / "tools" / "downloads" / "earth4" / "hydro" / "ne_10m_rivers_lake_centerlines.geojson").read_text(encoding="utf8"))
    return [(f["properties"].get("name_en") or f["properties"].get("name"), shape(f["geometry"])) for f in fc["features"] if f["geometry"]]


def river10(name, w, s, e, n, tol=0.01):
    """A river's points within a box, from its end nearest the box's north-west corner to the other (Natural Earth 1:10m,
    its English name): for borders that followed one."""
    line = shapely.line_merge(unary_union([g for k, g in _rivers10() if k == name])).intersection(box(w, s, e, n))
    line = max(getattr(shapely.line_merge(line) if line.geom_type == "MultiLineString" else line, "geoms", [line]), key=lambda g: g.length)
    pts = [(round(x, 3), round(y, 3)) for x, y in line.simplify(tol).coords]
    return pts if math.dist(pts[0], (w, n)) <= math.dist(pts[-1], (w, n)) else pts[::-1]


def _map_file(m):
    for pat in (f"{m}-states.json", f"{m}-provinces.json", f"{m}-regions.json", f"{m}-counties.json"):
        p = ROOT / "data" / pat
        if p.exists():
            return p
    raise FileNotFoundError(f"no shapes file for the map {m}")


@functools.cache
def map_parts(m):
    """{part id: shape} of one of the app's country maps."""
    p = _map_file(m)
    if m == "us":  # (a topology: us-atlas)
        import geopandas as gpd
        w = gpd.read_file(p, layer="states")
        return {str(i): polygonal(g) for i, g in zip(w["id"], w.geometry.values)}
    fc = geopack.load(p)
    out = {}
    for f in fc["features"]:
        g = polygonal(shape(f["geometry"]))
        out[f["id"]] = union(out[f["id"]], g) if f["id"] in out else g
    return out


def part(m, ids):
    P = map_parts(m)
    missing = [i for i in ids if i not in P]
    if missing:
        raise KeyError(f"{m}: no part {missing}")
    return union([P[i] for i in ids])


# ----- Cliopatria (the time machine's states) -----

@functools.cache
def _clio_index():
    return json.loads((ROOT / "data" / "history" / "index.json").read_text(encoding="utf8"))


@functools.cache
def _clio_arcs():
    d = json.loads((ROOT / "data" / "history" / "arcs.json").read_text(encoding="utf8"))
    out = []
    for q in d["arcs"]:
        pts, x, y = [], 0, 0
        for i in range(0, len(q), 2):
            x += q[i]
            y += q[i + 1]
            pts.append((x * d["grid"], y * d["grid"]))
        out.append(pts)
    return out


@functools.cache
def _clio_era(fname):
    return json.loads((ROOT / "data" / "history" / fname).read_text(encoding="utf8"))["rows"]


def _clio_shape(polys):
    arcs = _clio_arcs()
    out = []
    for poly in polys:
        rings = []
        for ring in poly:
            pts, i = [], 0
            for d in ring:
                i += d
                a = arcs[i] if i >= 0 else list(reversed(arcs[~i]))
                pts.extend(a[:-1])
            if len(pts) >= 3:
                pts.append(pts[0])
                rings.append(pts)
        if rings:
            out.append(shapely.Polygon(rings[0], rings[1:]))
    return polygonal(shapely.MultiPolygon(out) if out else shapely.Polygon())


def polity_names(pattern):
    """[(number, name, from, to)] of Cliopatria's states whose name matches (a regular expression)."""
    import re
    P = _clio_index()["polities"]
    return [(i, p["n"], p["from"], p["to"]) for i, p in enumerate(P) if re.search(pattern, p["n"])]


def polity(no, year):
    """Cliopatria's shape for state `no` in `year` (empty if it has none then)."""
    idx = _clio_index()
    for e in idx["eras"]:
        if e["from"] <= year <= e["to"]:
            for p, f, t, a, polys in _clio_era(e["file"]):
                if p == no and f <= year <= t:
                    return _clio_shape(polys)
    return shapely.Polygon()


@functools.lru_cache(maxsize=80)
def polities(year):
    """(their numbers, their shapes, a tree of the shapes) of all Cliopatria's states in `year`."""
    L = [(p, _clio_shape(polys)) for e in _clio_index()["eras"] if e["from"] <= year <= e["to"] for p, f, t, a, polys in _clio_era(e["file"]) if f <= year <= t]
    return [p for p, _ in L], [g for _, g in L], shapely.STRtree([g for _, g in L])


def polity_years(no):
    """The years Cliopatria's shape for state `no` changes: [(from, to)] of each of its rows."""
    out = []
    for e in _clio_index()["eras"]:
        for p, f, t, a, polys in _clio_era(e["file"]):
            if p == no:
                out.append((f, t))
    return sorted(set(out))


# ----- writing -----

def rounded(geom, nd=2):
    def r(c):
        return [round(c[0], nd), round(c[1], nd)] if isinstance(c[0], (int, float)) else [r(x) for x in c]
    m = mapping(geom)
    return {"type": m["type"], "coordinates": r(json.loads(json.dumps(m["coordinates"])))}


def outline(g, gap=0.12, tol=0.015, least=0.05):
    """A country's outline to draw dashed: fjords and the water between islands narrower than about twice `gap` (degrees) are
    closed first, so that a coast of a thousand islands is one line; pieces under `least` (square degrees) are left out."""
    g = polygonal(g).buffer(gap).buffer(-gap).simplify(tol)
    return rounded(shapely.MultiLineString([list(p.exterior.coords) for p in getattr(g, "geoms", [g]) if p.area > least]))


def tidy(g, tol=0.02, nd=2, clip=True):
    """A piece ready to write: cut to the world's land (clip True: the 1:50m land; clip "110": the 1:110m land the time
    machine draws, for stories, whose pieces it draws without a clip of its own; clip "50": the 1:50m land exactly, for a
    story's piece with a coast that a moment shows close up) or not, simplified (tol degrees), on a 10^-nd grid."""
    g = polygonal(g)
    if clip == "110":
        g = polygonal(g.intersection(land110()))
    elif clip == "50":
        g = polygonal(g.intersection(land()))
    elif clip:
        g = polygonal(g.intersection(land().buffer(0.05)))
    g = polygonal(g.simplify(tol, preserve_topology=True))
    g = polygonal(shapely.set_precision(g, 10 ** -nd))
    return shapely.orient_polygons(g, exterior_cw=True)  # (d3's winding: outer rings clockwise, holes anticlockwise)


def view(w, s, e, n, pad=1.2):
    """A story moment's camera (lon, lat, span) that shows the box w..e, s..n in the part of a phone's map the story's
    caption doesn't cover. The time machine centres (lon, lat) on its canvas, with `span` degrees across 90% of its
    width; on a 390 px phone the caption covers all but about 0.28 span below the centre, and the buttons the top, so the
    band left is about 1.05 span tall and 1.1 span wide, its middle about 0.25 span above the centre. (Approximate
    beyond a span of about 60, where the globe curves away.) The box itself comes after them: the app fits it to the room
    its pane really leaves (js/timelines.js, viewOf)."""
    mid = (s + n) / 2
    span = pad * max((e - w) * math.cos(math.radians(mid)) / 1.1, (n - s) / 1.05)
    return (round((w + e) / 2, 2), round(mid - 0.25 * span, 2), round(span, 1), w, s, e, n)


def view_low(w, s, e, n, pad=1.15):
    """view() for a moment whose caption carries a legend of three or more holders: the band left above it is about 1.0
    span tall, its middle about 0.44 span above the centre."""
    mid = (s + n) / 2
    span = pad * max((e - w) * math.cos(math.radians(mid)) / 1.1, n - s)
    return (round((w + e) / 2, 2), round(mid - 0.44 * span, 2), round(span, 1), w, s, e, n)


def label_point(g):
    """Where the app should put a piece's name, if not where it would (the middle of the piece's biggest polygon): when
    that middle is off the polygon, or close to its edge (a piece wrapped around another, as northern Luzon is around
    the Cordillera), the point of the polygon farthest from its edges, [lon, lat]; otherwise None."""
    from shapely.ops import polylabel
    big = max(getattr(g, "geoms", [g]), key=lambda p: p.area)
    c = big.centroid
    if big.contains(c) and big.boundary.distance(c) > 0.1 * math.sqrt(big.area):
        return None
    p = polylabel(big, tolerance=0.01)
    return [round(p.x, 2), round(p.y, 2)]


def piece(pid, name, geom, held, clip=True, tol=0.02, nd=2, **props):  # (clip "110" for stories: see tidy)
    """A feature for a land timeline or story: held = [(from, to or None, holder), ...]; on a land timeline, whose years
    are whole, (1829, 1829) is land gained and lost within 1829. nd: its grid, 10^-nd degrees (3 for a piece as small as
    Hong Kong, drawn close up)."""
    g = tidy(geom, tol=tol, nd=nd, clip=clip)
    if g.is_empty:
        raise ValueError(f"piece {pid} ({name}) is empty")
    pr = {"n": name, "held": [list(h) for h in held]}
    lab = label_point(g)
    if lab:
        pr["lab"] = lab
    # (from_: the "from" note, Python's keyword spelled with a trailing underscore)
    pr.update({("from" if k == "from_" else k): v for k, v in props.items() if v not in (None, "", [])})
    return {"type": "Feature", "id": pid, "properties": pr, "geometry": rounded(g, nd)}


def join_to(feats, spot, geom):
    """A story's pieces, with this bit of land joined to the one that has the spot (lon, lat), and less what the others have: for a cape or a bay that the simpler
    coast leaves out, and that would go with the land behind it (storycoast.reach)"""
    G = [shape(f["geometry"]) for f in feats]
    at = [n for n, g in enumerate(G) if g.intersects(shapely.Point(spot))]
    if len(at) != 1:
        raise ValueError(f"{len(at)} pieces at {spot}")
    n = at[0]
    more = polygonal(geom).difference(union([g for m, g in enumerate(G) if m != n and g.intersects(geom)]))
    return [f if m != n else {**f, "geometry": rounded(union(G[n], more), 2)} for m, f in enumerate(feats)]


def cut_subparts(m, path, field, groups):
    """{sub-part name: shape} for a parts timeline's sub-parts (SUBS: provinces that moved between a map's regions): each
    one's own shape, from a GeoJSON file of them (its name in `field`), cut to its part on the map m (groups: {part id:
    [names]}). The bits of a part that none of its sub-parts covers (the map's coast and borders were fitted and
    simplified; the file's weren't) go to the sub-part they share the longest border with, so that the sub-parts tile
    their part and the borders between them meet the map's own borders."""
    fc = json.loads(pathlib.Path(path).read_text(encoding="utf8"))
    names_all, geoms = [], []
    for f in fc["features"]:
        names_all.append(f["properties"][field])
        geoms.append(polygonal(shape(f["geometry"]).buffer(0)))
    # (simplified together, so neighbours keep one border: the file's detail is far finer than any map draws)
    geoms = list(shapely.coverage_simplify(shapely.GeometryCollection(geoms).geoms, 0.001))
    raw = {}
    for n, g in zip(names_all, geoms):
        g = polygonal(g.buffer(0))
        raw[n] = union(raw[n], g) if n in raw else g
    P = map_parts(m)
    out = {}
    for pid, names in groups.items():
        missing = [n for n in names if n not in raw]
        if missing:
            raise KeyError(f"{path}: no {missing}")
        R = P[pid].buffer(0)
        pieces = {n: polygonal(raw[n].intersection(R)) for n in names}
        bnd = {n: pieces[n].boundary for n in names}
        rest = polygonal(R.difference(unary_union(list(pieces.values()))))
        extra = {n: [] for n in names}
        for g in getattr(rest, "geoms", [rest]):
            if g.is_empty or g.area < 1e-12:
                continue
            gb = g.buffer(1e-6)
            touch = {n: gb.intersection(bnd[n]).length for n in names if gb.intersects(bnd[n])}
            if touch and max(touch.values()) > 0:
                best = max(touch, key=touch.get)
            else:
                p = g.representative_point()
                best = min(names, key=lambda n: p.distance(bnd[n]))
            extra[best].append(g)
        for n in names:
            if extra[n]:
                pieces[n] = polygonal(unary_union([pieces[n]] + extra[n]))
        out.update(pieces)
    return out


@functools.cache
def units(code, level):
    """{name: shape} of a country's districts (geoBoundaries: tools/fetch_boundaries.py saves them in
    tools/downloads/<code>/geoboundaries/), simplified together, so that neighbours keep one border; those that share a
    name are joined."""
    path = next((ROOT / "tools" / "downloads" / code / "geoboundaries").glob(f"*_{level}.geojson"))
    fc = json.loads(path.read_text(encoding="utf8"))
    geoms = shapely.coverage_simplify([polygonal(shape(f["geometry"]).buffer(0)) for f in fc["features"]], 0.001)
    out = {}
    for f, g in zip(fc["features"], geoms):
        n = f["properties"]["shapeName"].strip()
        out[n] = union(out[n], polygonal(g.buffer(0))) if n in out else polygonal(g.buffer(0))
    return out


def districts(code, level, names):
    """These districts of a country, joined (names: a list, or one string with commas). Old provinces are cut along them."""
    U = units(code, level)
    names = [n.strip() for n in names.split(",")] if isinstance(names, str) else names
    missing = [n for n in names if n not in U]
    if missing:
        raise KeyError(f"{code} {level}: no {missing}")
    return union(*[U[n] for n in names])


def split(whole, groups, reach=0.05):
    """{key: shape} of `whole` cut along `groups` (shapes that roughly cover parts of it, in order: each takes only what the
    ones before it left, so no two overlap), and under None what's left. The slivers between them (whole's coast is
    simpler than theirs) go to the group they lie closest to: a bit is a sliver if it's under 0.05 square degrees and all of
    it is within `reach` of a group."""
    import numpy as np
    out, taken, keys = {}, shapely.Polygon(), list(groups)
    area = whole.buffer(reach)
    for k, g in groups.items():
        out[k] = polygonal(whole.intersection(g).difference(taken))
        taken = union(taken, g)
    left = polygonal(whole.difference(taken))
    bits = [b for b in getattr(left, "geoms", [left]) if not b.is_empty and b.area >= 1e-7]
    small = [b for b in bits if b.area < 0.05]
    rest = [b for b in bits if b.area >= 0.05]
    if small:
        edge = [shapely.get_coordinates(shapely.segmentize(groups[k].boundary.intersection(area), reach / 3)) for k in keys]
        whose = np.repeat(np.arange(len(keys)), [len(e) for e in edge])
        tree = shapely.STRtree(shapely.points(np.concatenate(edge)))
        at, of = shapely.get_coordinates(small, return_index=True)
        (ask, hit), far = tree.query_nearest(shapely.points(at), return_distance=True, all_matches=False)
        more = {k: [] for k in keys}
        for n, b in enumerate(small):
            mine = of[ask] == n
            if far[mine].max() <= reach:
                more[keys[np.bincount(whose[hit[mine]]).argmax()]].append(b)
            else:
                rest.append(b)
        for k in keys:
            if more[k]:
                out[k] = polygonal(union(out[k], *more[k]))
    out[None] = polygonal(union(*rest)) if rest else shapely.Polygon()
    return out


def near_borders(parts, eps=1e-5, tol=0.002, nd=3):
    """[[a, b, lines]] for every pair of shapes that meet, as shared_borders gives, but found within eps degrees rather
    than exactly (shapes cut by cut_subparts share their borders to within rounding, not vertex for vertex), and
    simplified (tol degrees)."""
    ids = sorted(parts)
    tree = shapely.STRtree([parts[i] for i in ids])
    out = []
    for a in ids:
        ga = parts[a]
        for m in tree.query(ga.buffer(eps)):
            b = ids[m]
            if b <= a:
                continue
            line = ga.boundary.intersection(parts[b].buffer(eps))
            ls = [x for x in getattr(line, "geoms", [line]) if x.geom_type in ("LineString", "MultiLineString")]
            if not ls:
                continue
            merged = shapely.line_merge(unary_union(ls))
            if merged.is_empty or merged.length < 1e-3:
                continue
            merged = merged.simplify(tol)
            out.append([a, b, rounded(merged, nd)])
    return out


def past_coast(parts, others=(), reach=0.1, nd=3):
    """{id: geometry} of shapes that tile a map's land, each run a little out to sea (js/mapview.js, draw, cuts them to the coast it
    has drawn, which is finer or coarser with the zoom) but not into another, or into `others` (the countries next door)"""
    out = {}
    for k, g in parts.items():
        near = [h for h in [*(h for n, h in parts.items() if n != k), *others] if h.intersects(g.buffer(reach * 1.5))]
        big = polygonal(union(g.buffer(reach, quad_segs=2).simplify(reach / 4), g).difference(union(*near)) if near else union(g.buffer(reach, quad_segs=2).simplify(reach / 4), g))
        bits = [p for p in getattr(big, "geoms", [big]) if p.area > 1e-4]
        out[k] = rounded(shapely.orient_polygons(shapely.MultiPolygon(bits) if len(bits) > 1 else bits[0], exterior_cw=True), nd)  # (d3's winding)
    return out


def shared_borders(parts, nd=3):
    """[[a, b, lines]] for every pair of parts that share a border (for a parts timeline on a map with no border pairs of
    its own: only the borders between parts in different units are drawn)."""
    ids = sorted(parts)
    tree = shapely.STRtree([parts[i] for i in ids])
    out = []
    for n, a in enumerate(ids):
        ga = parts[a]
        for m in tree.query(ga.buffer(0.001)):
            b = ids[m]
            if b <= a:
                continue
            gb = parts[b]
            line = ga.boundary.intersection(gb.boundary)
            ls = [x for x in getattr(line, "geoms", [line]) if x.geom_type in ("LineString", "MultiLineString")]
            if not ls:
                continue
            merged = shapely.line_merge(unary_union(ls))
            if merged.is_empty or merged.length < 1e-4:
                continue
            out.append([a, b, rounded(merged, nd)])
    return out
