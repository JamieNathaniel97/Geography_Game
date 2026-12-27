"""Tidies a story's borders (tools/timelines/germany.py). Cliopatria's shapes are coarse: straight runs of tens of km, up to
about 20 km out. Where one follows a border that's still there (a country's, a province's), `snap` gives it that border's
own line; `fill` gives the thin gaps left between a moment's pieces to the piece they touch most.

Both go by shape alone: a strip is where a state stops just short of a border, or runs just over it, along a good part of
the strip's own edge. A strip that isn't thin, or only meets the border at a corner, stays as it is.
"""
import functools

import numpy as np
import shapely

import tlkit

polys = lambda g: [g] if g.geom_type == "Polygon" else [p for x in getattr(g, "geoms", []) for p in polys(x)]


def thin(g, d):
    """The parts of a shape narrower than d."""
    fat = shapely.buffer(shapely.buffer(g, -d / 2, quad_segs=2), d / 2 + 1e-6, quad_segs=2)
    return [p for p in polys(shapely.difference(g, fat)) if p.area > 1e-7]


def along(p, line, share):
    """Does a good part of a strip's edge run along a line?"""
    w, s, e, n = p.bounds
    near = shapely.clip_by_rect(line, w - 1e-3, s - 1e-3, e + 1e-3, n + 1e-3)
    return not near.is_empty and shapely.intersection(p.exterior, shapely.buffer(near, 2e-4, quad_segs=1)).length > share * p.exterior.length


def snap(g, cells, d=0.22, share=0.3):
    """The shape, with its borders on the cells' where they're within about d degrees."""
    if shapely.buffer(g, -d).is_empty:
        return g  # (a city or a statelet: a strip of it could be most of it)
    add, cut, mine = [], [], g.boundary
    for c in cells:
        if not shapely.intersects(c, g):
            continue
        inn, out = shapely.intersection(g, c), shapely.difference(c, g)
        if inn.area < 0.02 * c.area and not shapely.buffer(inn, -d / 2).area:
            cut.append(inn)  # (only a rim of it)
            continue
        edge = c.boundary  # (a strip lies between the shape's own border and the cell's: a good part of its edge on each)
        add += [p for p in thin(out, d) if along(p, edge, share) and along(p, mine, share)]
        cut += [p for p in thin(inn, d) if along(p, edge, share) and along(p, mine, share)]
    add, cut = [shapely.union_all([shapely.buffer(p, 1e-5, quad_segs=1) for p in ps if p.area > 5e-5]) for ps in (add, cut)]
    return tlkit.polygonal(shapely.simplify(shapely.difference(shapely.union(g, add), cut), 0.01))


@functools.cache
def admin(a3, names=None):
    """A country made of Natural Earth's provinces, or some of them: the 1:10m borders."""
    a = tlkit._admin1()
    rows = a[a["adm0_a3"] == a3]
    ps = list(rows.geometry.values)
    ps = shapely.coverage_simplify(np.array([shapely.make_valid(g) for g in ps], dtype=object), 0.01)  # (neighbours keep one line)
    u = tlkit.union([tlkit.polygonal(shapely.set_precision(g, 1e-5)) for n, g in zip(rows["name"], ps) if names is None or n in names])
    u = shapely.intersection(u, tlkit.land110())  # (the coarse coast a story's pieces have until tools/storycoast.py)
    return shapely.MultiPolygon([p for p in polys(u) if p.area > 0.02 * u.area])  # (small islands have no borders to follow)


def _square(q, x, y):
    """q's part in the 1° square from (x, y)"""
    try:
        return shapely.clip_by_rect(q, x, y, x + 1, y + 1)
    except shapely.errors.GEOSException:  # (clip_by_rect, the quick way, stumbles over a ring that only touches the square's edge)
        return shapely.intersection(q, shapely.box(x, y, x + 1, y + 1))


def fill(shapes, d=0.12, within=None):
    """{id: shape} of pieces on the map together: the gaps between them narrower than d go to the piece they touch most.
    (within: only gaps in here)"""
    ids = list(shapes)
    U = shapely.union_all([shapes[i] for i in ids])
    shut = shapely.buffer(shapely.buffer(U, d / 2, quad_segs=2), -d / 2, quad_segs=2)
    if within is not None:
        shut = shapely.intersection(shut, within)
    more = {i: [] for i in ids}
    bits = [(i, q) for i in ids for q in polys(shapes[i]) if not q.is_empty]
    # (cut into squares: a small gap against a whole empire is slow)
    tiles = [(i, c) for i, q in bits for x in np.arange(np.floor(q.bounds[0]), q.bounds[2], 1.0) for y in np.arange(np.floor(q.bounds[1]), q.bounds[3], 1.0)
             if not (c := _square(q, x, y)).is_empty]
    tree = shapely.STRtree([c for _, c in tiles])
    for p in polys(shapely.difference(shut, U)):
        if p.area < 1e-7:
            continue
        near = shapely.buffer(p, 1e-3)
        meet = {}
        for k in tree.query(near, predicate="intersects"):
            i, c = tiles[int(k)]
            meet[i] = meet.get(i, 0) + shapely.intersection(c, near).area
        if meet:
            more[max(meet, key=meet.get)].append(shapely.buffer(p, 1e-4))
    return {i: tlkit.polygonal(shapely.union(shapes[i], shapely.union_all(more[i]))) if more[i] else shapes[i] for i in ids}
