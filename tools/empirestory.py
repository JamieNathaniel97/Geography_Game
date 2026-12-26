"""Pieces for the empire stories (Timelines.md, "C. Empire stories"; jobs/OVERNIGHT6.md T3) from the time machine's own states.

An empire's shape at each moment is Cliopatria's for a year (tlkit.polity), or anything else made with tlkit. Drawn whole at
every moment, land that was lost would only vanish, and the same border would be stored many times. So cells() lays all the
moments' shapes over each other and cuts them into the fewest pieces: all the land with one history (the same holder at every
moment) is one piece. The borders between two moments then move just where land changed hands.

    moments = [(year, {holder: shape}), ...]   the year each picture of the map starts, and who holds what in it
                                               (where two holders overlap, the first one listed has it)
    battle("Battle of Ain Jalut", "Ain Jalut") a story's marker for one of the app's battles (data/battles.json), where the app has it
"""
import functools
import json

import numpy as np
import shapely
from shapely.ops import polygonize, unary_union

import tlkit


def states(*pairs):
    """Cliopatria's shapes for [(state number, year), ...], as one."""
    out = []
    for no, year in pairs:
        g = tlkit.polity(no, year)
        if g.is_empty:
            raise ValueError(f"Cliopatria has no shape for state {no} in {year}")
        out.append(g)
    return tlkit.union(*out)


def year_text(y):
    y = int(np.floor(y))
    return f"{-y} BC" if y < 0 else str(y)


def _faces(shapes):
    """The areas that all the shapes' borders together divide the map into."""
    lines = unary_union([shapely.set_precision(g, 0.01).boundary for g in shapes])
    return [p for p in polygonize(lines) if p.area > 1e-9]


def cells(moments, holders, tol=0.03, tiny=0.06, clip="110", coast=True):
    """The story's pieces (see above). holders: the story's HOLDERS (for the words on a piece's card); tol: how far a border may
    be simplified (degrees); tiny: a bit of land smaller than this (square degrees) beside a bigger one gets that one's
    history, unless it's an island or an enclave of its own at every moment. coast False (for soft areas, which blur at the edge
    and which the map cuts to its land itself): the shapes go a little out to sea, without the coast's detail, so they paint fast."""
    ground = {"110": tlkit.land110, "110+": tlkit.land110_isles}.get(clip, tlkit.land)()  # ("110+": with the small islands of the 1:50m map)
    ms = []
    for y, H in moments:
        taken, out = None, {}
        for h, g in H.items():
            if h not in holders:
                raise KeyError(f"unknown holder {h}")
            g = tlkit.polygonal(shapely.set_precision(g.intersection(ground), 0.01))
            if taken is not None:
                g = tlkit.polygonal(g.difference(taken))
            taken = g if taken is None else tlkit.union(taken, g)
            out[h] = g
        ms.append((y, out))
    faces = _faces([g for _, H in ms for g in H.values() if not g.is_empty])
    pts = shapely.points([f.representative_point().coords[0] for f in faces])
    hist = np.full((len(faces), len(ms)), "", dtype=object)
    for m, (_, H) in enumerate(ms):
        for h, g in H.items():
            if g.is_empty:
                continue
            shapely.prepare(g)
            hist[shapely.contains(g, pts), m] = h
    keep = [i for i in range(len(faces)) if any(hist[i])]
    faces, hist = [faces[i] for i in keep], [tuple(hist[i]) for i in keep]
    # slivers take the history of the neighbour they share the longest border with
    tree = shapely.STRtree(faces)
    area = np.array([f.area for f in faces])
    for i in np.argsort(area):
        if area[i] >= tiny:
            break
        best = {}
        for j in tree.query(faces[i], predicate="intersects"):
            if j != i and area[j] > area[i] and hist[j] != hist[i]:
                n = faces[i].boundary.intersection(faces[j].boundary).length
                if n > 0:
                    best[hist[j]] = best.get(hist[j], 0) + n
        same = sum(faces[i].boundary.intersection(faces[j].boundary).length for j in tree.query(faces[i], predicate="intersects")
                   if j != i and hist[j] == hist[i])
        if best and max(best.values()) > max(same, 0.25 * faces[i].length):
            hist[i] = max(best, key=best.get)
    groups = {}
    for f, h in zip(faces, hist):
        groups.setdefault(h, []).append(f)
    keys = sorted(groups, key=lambda h: (next(i for i, x in enumerate(h) if x), h))
    shapes = [tlkit.union(groups[h]) for h in keys]
    shapes = [tlkit.polygonal(g) for g in shapely.coverage_simplify(np.array(shapes, dtype=object), tol)]
    out = []
    ys = [y for y, _ in ms]
    for n, (h, g) in enumerate(zip(keys, shapes)):
        if not coast:
            g = tlkit.polygonal(shapely.union_all([p for p in getattr(g, "geoms", [g]) if p.area > 0.1]).buffer(0.25, quad_segs=2).simplify(0.2))
        g = tlkit.polygonal(shapely.set_precision(g, 0.01))  # (as piece() will: what's too thin for its grid goes here)
        g = shapely.MultiPolygon([p for p in getattr(g, "geoms", [g]) if p.area > 5e-4])
        if g.is_empty or tlkit.tidy(g, tol=0, clip=False).is_empty:  # (a scrap thinner than a piece's grid; never more than that)
            if g.area > 0.05:
                raise ValueError(f"{g.area:.2f} square degrees with the history {h} would be lost, at {g.centroid.coords[0]}")
            continue
        held, words, was = [], [], ""
        for i, x in enumerate(h):
            if x == was:
                continue
            if held and held[-1][1] is None:
                held[-1][1] = ys[i]
            if x:
                held.append([ys[i], None, x])
                name = holders[x].get("short") or holders[x]["n"]
                if name != (was and (holders[was].get("short") or holders[was]["n"])):  # (not "Israel, by 1948; Israel, by 1949")
                    words.append(f"{name}, {'from' if i == 0 else 'by'} {year_text(ys[i])}")
            else:
                words.append(f"lost by {year_text(ys[i])}")
            was = x
        first = next(i for i, x in enumerate(h) if x)
        name = f"Held by {year_text(ys[first])}"
        out.append(tlkit.piece(f"p{n}", name, g, [tuple(x) for x in held], clip=False, tol=0, land="; ".join(words)))
    return out


@functools.cache
def _battles():
    L = json.loads((tlkit.ROOT / "data" / "battles.json").read_text(encoding="utf8"))
    out = {}
    for b in L:
        out.setdefault(b["name"], b)
    return out


def battle(name, label):
    b = _battles().get(name)
    if not b:
        raise KeyError(f"the app has no battle called {name}")
    return ("battle", round(b["ll"][0], 2), round(b["ll"][1], 2), label)


def colour(no):
    """The colour the time machine draws state `no` in (an empire keeps its colour in its story)."""
    return tlkit._clio_index()["polities"][no]["col"]


def stop(y, t, v, m=(), **k):
    return {"y": y, "t": t, "v": list(v), "m": [list(x) for x in m], **k}


CREDIT = "Borders: Cliopatria (CC BY 4.0) and the app's world map; approximate."
