"""Builds the time machine's map (Empires_and_wars.md, T1) from Cliopatria (Seshat Global History Databank, CC BY 4.0):
  data/history/index.json     the eras (which file holds which years), every year the map changes, and the polities:
                              name, Wikipedia and Wikidata ids, years, the empire it belongs to, and a colour that lasts
                              its whole life (an empire's colonies and vassals share its hue, lighter)
  data/history/<from>_<to>.json  one per era: every shape in force in those years [polity, from, to, area km², arcs]
  data/history/arcs.json      every stretch of border, once (shared arcs, as TopoJSON): whole steps of 0.02°, each point
                              as the step from the one before; a shape in an era file is polygons of rings of arc numbers
                              (~i: arc i walked backwards; each number but a ring's first is the change from the one before). This cut the files from 31 MB to a fraction (2026-12-12).
Shapes are simplified to 0.1° (about 10 km), rounded to 0.02°, and islands under about 100 km² dropped: the coasts can be
rough because the app clips the shapes to its own land when drawing them (js/timemachine.js). A shape whose years span
two eras is in both files (only its arc numbers); a polity's same shape in rows straight after each other is one row.
The build checks that every ring rebuilt from its arcs is exactly the ring it started as.

Run from the repo root:  python tools/build_history_map.py [--commercial]
Needs tools/downloads/hist2/cliopatria.geojson (the evening run's download).
"""
import colorsys
import hashlib
import json
import pathlib
import sys

import geopandas as gpd
from shapely import set_precision, simplify, make_valid
from shapely.geometry import MultiPolygon
from shapely.ops import unary_union

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sources  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
DL = ROOT / "tools" / "downloads"
if not (DL / "hist2").exists():
    DL = ROOT.parent / "Geography_Game" / "tools" / "downloads"
OUT = ROOT / "data" / "history"
TOL, PREC, MIN_PART = 0.1, 0.02, 0.01  # degrees, degrees, square degrees (about 10 km, 2 km, 100 km²)
START = -3000  # the time machine starts in 3000 BC (decided by the user, 2026-12-11)
ERAS = [(-3000, -1001), (-1000, -1), (0, 499), (500, 999), (1000, 1299), (1300, 1499), (1500, 1649), (1650, 1799),
        (1800, 1869), (1870, 1913), (1914, 1945), (1946, 2024)]
# hues for the famous empires (degrees), so they look as people expect; the rest are spread by name
HUES = {"Roman Empire": 285, "Roman Republic": 285, "Eastern Roman Empire": 285, "Western Roman Empire": 285, "(British Empire)": 335,
        "Ottoman Empire": 140, "Mongol Empire": 45, "Achaemenid Empire": 25, "Macedonian Empire": 210, "Russian Empire": 120,
        "(French Colonial Empire)": 220, "(Spanish Empire)": 50, "Abbasid Caliphate": 95, "Umayyad Caliphate": 100}


# the colonial empires: every polity whose name or empire mentions them shares the hue (British India, British Africa...)
WORD_HUES = [("British", 335), ("French", 220), ("Spanish", 50), ("Portuguese", 12), ("Dutch", 28), ("Belgian", 265),
             ("Italian", 160), ("German", 0), ("Japan", 355), ("Russian", 120), ("Ottoman", 140)]


def colour(key, member=False):
    h = HUES.get(key)
    if h is None and (member or key.startswith("(")):
        h = next((v for w, v in WORD_HUES if w in key), None)
    if h is None and any(w in key for w in ("Colon", "Empire", "Africa", "India", "Raj")):
        h = next((v for w, v in WORD_HUES if w in key), None)
    if h is None:
        d = hashlib.md5(key.encode()).digest()
        h = (d[0] * 256 + d[1]) * 137.508 % 360  # golden angle: neighbouring names spread round the wheel
        s, l = 0.45 + d[2] / 255 * 0.25, 0.55 + d[3] / 255 * 0.12
    else:
        s, l = 0.55, 0.56
    if member:
        l = min(0.78, l + 0.12)  # a colony or vassal: the empire's hue, lighter
    r, g, b = colorsys.hls_to_rgb(h / 360, l, s)
    return "#%02x%02x%02x" % (round(r * 255), round(g * 255), round(b * 255))


# ---- shared arcs (as TopoJSON): each stretch of border stored once ----
def quantise(g):
    """The shape as polygons of rings of whole grid steps (PREC), closing point dropped, repeated points removed."""
    polys = [g] if g.geom_type == "Polygon" else list(g.geoms)
    out = []
    for poly in polys:
        rings = []
        for ring in [poly.exterior, *poly.interiors]:
            pts = []
            for x, y in ring.coords[:-1]:
                q = (round(x / PREC), round(y / PREC))
                if not pts or pts[-1] != q:
                    pts.append(q)
            while len(pts) > 1 and pts[0] == pts[-1]:
                pts.pop()
            if len(pts) >= 3:
                rings.append(pts)
        if rings:
            out.append(rings)
    return out


def same_ring(a, b):
    if len(a) != len(b):
        return False
    k = b.index(a[0]) if a[0] in b else -1
    return k >= 0 and b[k:] + b[:k] == a


class Topology:
    """Rings are cut at junctions (points with other than two neighbours over all the rings); each piece is an arc,
    kept once and used forwards (i) or backwards (~i). A ring with no junction is one closed arc, started at its
    smallest point so the same ring in another row finds it."""
    def __init__(self):
        self.arcs, self.key, self.nb, self.rings = [], {}, {}, []

    def ring(self, pts):
        return self._ring_arcs(pts)

    def _ring_arcs(self, pts):
        n = len(pts)
        cuts = [i for i in range(n) if self.junction(pts[i])]
        if not cuts:
            k = pts.index(min(pts))
            return [self._arc(pts[k:] + pts[:k] + [pts[k]], closed=True)]
        res = []
        for c, d in zip(cuts, cuts[1:] + [cuts[0] + n]):
            res.append(self._arc([pts[i % n] for i in range(c, d + 1)]))
        return res

    def junction(self, p):
        return len(self.nb.get(p, ())) != 2

    def add_neighbours(self, pts):
        n = len(pts)
        for i in range(n):
            a, b = pts[i], pts[(i + 1) % n]
            self.nb.setdefault(a, set()).add(b)
            self.nb.setdefault(b, set()).add(a)

    def _arc(self, line, closed=False):
        t = tuple(line)
        if t in self.key:
            return self.key[t]
        r = t[::-1]
        if closed:  # a closed ring backwards: start it at its smallest point too
            body = list(r[:-1])
            k = body.index(min(body))
            r = tuple(body[k:] + body[:k] + [body[k]])
        if r in self.key:
            return ~self.key[r]
        self.key[t] = len(self.arcs)
        self.arcs.append(line)
        return self.key[t]

    def rebuild(self, aring):
        pts = []
        for i in aring:
            a = self.arcs[i] if i >= 0 else self.arcs[~i][::-1]
            pts += a[:-1]
        return pts


def delta1(ring):
    """A ring's arc numbers, each but the first as the change from the one before (runs of arcs become 1, 1, 1)."""
    return ring[:1] + [b - a for a, b in zip(ring, ring[1:])]


def delta(line):
    out, px, py = [], 0, 0
    for x, y in line:
        out += [x - px, y - py]
        px, py = x, y
    return out


def main():
    commercial = sources.commercial_flag()
    C = gpd.read_file(DL / "hist2" / "cliopatria.geojson")
    P = C[(C.Type == "POLITY") & (C.ToYear >= START)].copy()
    P["FromYear"] = P.FromYear.clip(lower=START)
    names = sorted(P.Name.unique())
    pid = {n: i for i, n in enumerate(names)}
    # each polity: its years, ids, the empire it's most often in, and its colour
    pol = []
    for n in names:
        rows = P[P.Name == n]
        mem = rows.MemberOf.dropna()
        mem = mem[mem != ""]
        rel = mem.mode().iloc[0] if len(mem) else None
        rel = rel.split(";")[0] if rel else None
        pol.append({"n": n, "from": int(rows.FromYear.min()), "to": int(rows.ToYear.max()),
                    "wp": next((w for w in rows.Wikipedia if isinstance(w, str) and w), None),
                    "wd": next((w for w in rows.Wikidata if isinstance(w, str) and w), None),
                    "peak": int(rows.Area.max()), "peakYear": int(rows.loc[rows.Area.idxmax(), "FromYear"]),
                    "rel": rel, "col": colour(rel or n, member=bool(rel) and rel.strip("()") != n)})
    changes = sorted({int(y) for y in P.FromYear} | {int(y) + 1 for y in P.ToYear if y < 2024})
    OUT.mkdir(parents=True, exist_ok=True)
    for f in OUT.glob("*.json"):
        f.unlink()
    # every Cliopatria row's shape, simplified once (a row whose years span two eras is in both files, as arc numbers)
    shapes = {}
    for r in P.itertuples():
        g = r.geometry
        if g is None or g.is_empty:
            continue
        g = set_precision(simplify(make_valid(g), TOL, preserve_topology=True), PREC)
        if g.geom_type == "GeometryCollection":
            polys = [x for x in g.geoms if x.geom_type in ("Polygon", "MultiPolygon")]
            if not polys:
                continue
            g = unary_union(polys)
        if g.geom_type == "MultiPolygon":  # tiny islands dropped (the app clips the shapes to its own coastline)
            keep = [x for x in g.geoms if x.area >= MIN_PART]
            g = MultiPolygon(keep) if keep else max(g.geoms, key=lambda x: x.area)
        if g.is_empty or g.geom_type not in ("Polygon", "MultiPolygon"):
            continue
        shapes[r.Index] = quantise(g)
    topo = Topology()
    for polys in shapes.values():
        for poly in polys:
            for ring in poly:
                topo.add_neighbours(ring)
    arcsof = {k: [[topo.ring(ring) for ring in poly] for poly in polys] for k, polys in shapes.items()}
    for k, polys in shapes.items():  # the check: every ring rebuilt from its arcs is the same ring
        for poly, apoly in zip(polys, arcsof[k]):
            for ring, aring in zip(poly, apoly):
                assert same_ring(ring, topo.rebuild(aring)), (k, ring[:4])
    arcs_out = [delta(a) for a in topo.arcs]
    af = OUT / "arcs.json"
    af.write_text(json.dumps({"grid": PREC, "arcs": arcs_out}, separators=(",", ":")), encoding="utf8", newline="\n")
    sources.record(af, ["cliopatria"], commercial)
    total = af.stat().st_size
    print(f"{len(shapes)} shapes -> {len(topo.arcs)} arcs ({sum(len(a) for a in topo.arcs)} points), arcs.json {total // 1024} KB", flush=True)
    eras = []
    for a, b in ERAS:
        e = P[(P.ToYear >= a) & (P.FromYear <= b)].sort_values(["Name", "FromYear"])
        rows = []
        for r in e.itertuples():
            if r.Index not in arcsof:
                continue
            row = [pid[r.Name], int(r.FromYear), int(r.ToYear), int(r.Area), [[delta1(ring) for ring in poly] for poly in arcsof[r.Index]]]
            last = rows[-1] if rows else None  # the same shape again straight after: one row with longer years
            if last and last[0] == row[0] and last[2] + 1 >= row[1] and last[4] == row[4]:
                last[2] = max(last[2], row[2])
                continue
            rows.append(row)
        f = OUT / f"{a}_{b}.json"
        f.write_text(json.dumps({"rows": rows}, separators=(",", ":")), encoding="utf8", newline="\n")
        sources.record(f, ["cliopatria"], commercial)
        size = f.stat().st_size
        total += size
        eras.append({"from": a, "to": b, "file": f.name, "rows": len(rows), "kb": size // 1024})
        print(f"{a}..{b}: {len(rows)} shapes, {size // 1024} KB", flush=True)
    idx = {"start": START, "end": 2024, "eras": eras, "changes": changes, "polities": pol,
           "credit": "Historical borders: Cliopatria, Seshat Global History Databank (CC BY 4.0)."}
    (OUT / "index.json").write_text(json.dumps(idx, ensure_ascii=False, separators=(",", ":")), encoding="utf8", newline="\n")
    sources.record(OUT / "index.json", ["cliopatria"], commercial)
    print(f"{len(pol)} polities, {len(changes)} change years; arcs and eras {total // 1024} KB in all, index {(OUT / 'index.json').stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
