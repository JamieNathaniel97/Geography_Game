"""How much of the time machine's map changes in each year, and where: data/history/pace.json. Play slows down by it (the
user, 2026-12-23: "some empires are fast during slow change, which is ideal, but this is then too fast during periods of
rapid change"), counting only what's on screen and, when following empires, only theirs (js/timemachine.js, "pace").

  {"cell": 10, "land": {cell: k}, "years": {"117": [polity, n, cell, k, cell, k, ..., polity, n, ...]}}

land: the land there is in each cell, in thousands of km². For each year and polity: the land it gained and lost, in thousands of km², by 10-degree cell of the map (cell = 36 * row
from 90 S + column from 180 W), n cells of it. Polity -1 is the whole map: land that changed hands counts once there, not
for its loser and its winner. A state that carries on from one that ended (the Roman Republic, then the Empire) changes
only by the difference, as it's drawn. Sea isn't counted (the shapes run on past the coast).

Made from the built files (data/history/), so run it after tools/build_history_map.py, which does it itself:
  python tools/build_history_pace.py
"""
import json
import math
import pathlib
import sys
from collections import defaultdict

import geopandas as gpd
import numpy as np
import shapely

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sources  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
DL = ROOT / "tools" / "downloads"
if not (DL / "ne10").exists():
    DL = ROOT.parent / "Geography_Game" / "tools" / "downloads"
DATA = ROOT / "data" / "history"
CELL, R = 10, 6371.0
LEAST, SHARE = 5, 0.02  # thousand km²; share of the polity at its largest: a change in a cell smaller than both isn't kept
SAME = 0.3  # (a new state with this much of its land from one that just ended, in its colour, carries on from it: as js/timemachine.js)


def flat(g):
    """Longitude and latitude to an equal-area map in km, so areas are true wherever they are."""
    return shapely.transform(g, lambda c: np.column_stack([np.radians(c[:, 0]) * R, np.sin(np.radians(c[:, 1])) * R]))


def land_cells():
    """The land (Natural Earth 1:10m, to about 5 km) in each 10-degree cell: {cell: shape}, on the equal-area map."""
    N = shapely.make_valid(shapely.simplify(gpd.read_file(DL / "ne10" / "ne_10m_admin_0_countries.geojson").geometry.values, 0.05))
    tree, out = shapely.STRtree(N), {}
    for row in range(180 // CELL):
        for col in range(360 // CELL):
            box = shapely.box(col * CELL - 180, row * CELL - 90, (col + 1) * CELL - 180, (row + 1) * CELL - 90)
            near = N[tree.query(box, "intersects")]
            g = shapely.union_all(shapely.intersection(near, box)) if len(near) else None
            if g is not None and not g.is_empty:
                out[36 * row + col] = flat(shapely.make_valid(g))
    return out


def meet(a, b):
    """a and b's common part (and again on a fine grid, if a sliver in one of them trips the exact way up)."""
    try:
        return shapely.intersection(a, b)
    except shapely.errors.GEOSException:
        return shapely.intersection(shapely.make_valid(a), shapely.make_valid(b), grid_size=0.01)


def polygons(arcs, grid):
    """A row's polygons, each made once: arc numbers -> shape, on the equal-area map."""
    kept = {}

    def ring(q):
        pts, i = [], 0
        for d in q:
            i += d
            a = arcs[i] if i >= 0 else arcs[~i][::-1]
            pts.extend(a[:-1])
        return [(x * grid, y * grid) for x, y in pts + pts[:1]]

    def polygon(poly):
        k = json.dumps(poly)
        if k not in kept:
            kept[k] = flat(shapely.make_valid(shapely.Polygon(ring(poly[0]), [ring(h) for h in poly[1:]])))
        return k
    return kept, polygon


def build(log=print):
    idx = json.loads((DATA / "index.json").read_text(encoding="utf8"))
    raw = json.loads((DATA / "arcs.json").read_text(encoding="utf8"))
    arcs = [list(zip(np.cumsum(q[0::2]).tolist(), np.cumsum(q[1::2]).tolist())) for q in raw["arcs"]]
    kept, polygon = polygons(arcs, raw["grid"])
    rows = {}  # (a shape whose years span two eras is in both files)
    for e in idx["eras"]:
        for p, f, t, _, q in json.loads((DATA / e["file"]).read_text(encoding="utf8"))["rows"]:
            rows.setdefault((p, f, t, json.dumps(q)), q)
    starts, ends = defaultdict(list), defaultdict(list)  # year -> the rows that begin then, or that ended the year before
    for (p, f, t, _), q in rows.items():
        r = (p, f, t, frozenset(polygon(poly) for poly in q))
        starts[f].append(r)
        ends[t + 1].append(r)
    featured = [set(E["pol"]) for E in json.loads((ROOT / "data" / "empires.json").read_text(encoding="utf8"))]
    col = [P["col"] for P in idx["polities"]]
    akin = lambda a, b: col[a] == col[b] or any(a in E and b in E for E in featured)
    union = lambda keys: shapely.union_all([kept[k] for k in keys]) if keys else shapely.Polygon()
    land = land_cells()
    cells, tree = list(land), shapely.STRtree(list(land.values()))

    def by_cell(g, least=LEAST):
        out = []
        for i in sorted(tree.query(g, "intersects")):
            k = round(meet(land[cells[i]], g).area / 1000)
            if k and k >= least:
                out += [cells[i], k]
        return out

    now, years = defaultdict(set), {}  # now: polity -> its rows in force
    for y in sorted(set(starts) | set(ends)):
        touched = {r[0] for r in starts[y] + ends[y]}
        keys = lambda: {p: frozenset().union(*(r[3] for r in now[p])) for p in touched}
        before = keys()
        for r in ends[y]:
            now[r[0]].discard(r)
        for r in starts[y]:
            now[r[0]].add(r)
        after = keys()
        if y <= idx["start"] or y > idx["end"]:
            continue
        # a new state that carries on from one that ended: its change is the difference between the two
        gone = {p for p in touched if before[p] and not after[p]}
        for p in sorted(p for p in touched if after[p] and not before[p]):
            new = union(after[p])
            q = next((q for q in sorted(gone) if akin(p, q) and meet(new, union(before[q])).area >= SAME * new.area), None)
            if q is not None:
                before[p] = before[q]
                before[q] = frozenset()
                gone.discard(q)
        line, all_ = [], []
        for p in sorted(touched):
            lost, won = before[p] - after[p], after[p] - before[p]
            if not lost and not won:
                continue
            d = shapely.symmetric_difference(union(lost), union(won))
            c = by_cell(d, min(LEAST, SHARE * idx["polities"][p]["peak"] / 1000))
            if c:
                line += [p, len(c) // 2] + c
                all_.append(d)
        if all_:
            c = by_cell(shapely.union_all(all_))
            years[y] = [-1, len(c) // 2] + c + line
    out = DATA / "pace.json"
    out.write_text(json.dumps({"cell": CELL, "land": {c: round(g.area / 1000) for c, g in land.items()}, "years": years}, separators=(",", ":")), encoding="utf8", newline="\n")
    sources.record(out, ["cliopatria", "naturalearth"])
    log(f"pace: {len(years)} years with changes, {out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    build()
