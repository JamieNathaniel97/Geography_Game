"""Builds data/hist-countries.json for the "Countries of 1914 / 1938 / 1960" games (Empires_and_wars.md, T5f; jobs/EVENING2.md
N7) from the hand-checked list in tools/sovereign_years.py:
  - each state's shape is the union of its Cliopatria polities in force that year (the time machine's data/history/, so
    the same borders as the time machine), plus today's borders (Natural Earth 1:10m, public domain) where Cliopatria
    has none for it;
  - a state drawn from today's borders is cut out of any Cliopatria shape it overlaps (Nigeria out of British Africa in 1960);
  - the time machine's shapes run on past the coast (tools/coast.py), and today's are taken a little out to sea too; every
    shape is then cut to the very land the game draws (data/world-50m.json), so its coast is the map's, point for point;
  - a year's states are then cut into one set of pieces that share their edges (an overlap goes to the smaller state, a
    sliver between neighbours to the one it borders most) and the lines between them simplified together to about 5 km (not the coasts), so neighbours keep the
    same line; those shared lines are the year's borders ("borders": the map draws them; coasts are left out);
  - packed (tools/geopack.py).
Colonies count as their ruler (decided 2026-12-12): British India is part of the United Kingdom's shape in 1914.

Run from the repo root:  python tools/build_hist_countries.py [--commercial]
Needs tools/downloads/ne10/ne_10m_admin_0_countries.geojson (in this folder or the main one).
"""
import json
import pathlib
import sys

import geopandas as gpd
import numpy as np
import shapely
from shapely import make_valid, set_precision, simplify
from shapely.geometry import MultiLineString, MultiPolygon, Polygon, mapping
from shapely.geometry.polygon import orient
from shapely.ops import linemerge, polygonize, unary_union

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import geopack  # noqa: E402
import sources  # noqa: E402
import sovereign_years as SY  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
DL = ROOT / "tools" / "downloads"
if not (DL / "ne10").exists():
    DL = ROOT.parent / "Geography_Game" / "tools" / "downloads"
OUT = ROOT / "data" / "hist-countries.json"
TOL, PREC = 0.1, 0.01  # (TOL: coverage_simplify's, the square root of the smallest corner's area it keeps)
CONT = {"Europe": "Europe", "Asia": "Asia", "Africa": "Africa", "North America": "North America", "South America": "South America",
        "Oceania": "Oceania"}


def history_rows(year):
    """The time machine's shapes in force in `year`: [(polity name, shapely geometry)]."""
    H = ROOT / "data" / "history"
    idx = json.loads((H / "index.json").read_text(encoding="utf8"))
    arcs_d = json.loads((H / "arcs.json").read_text(encoding="utf8"))
    grid = arcs_d["grid"]
    arcs = []
    for q in arcs_d["arcs"]:
        pts, x, y = [], 0, 0
        for i in range(0, len(q), 2):
            x += q[i]; y += q[i + 1]
            pts.append((x * grid, y * grid))
        arcs.append(pts)
    era = next(e for e in idx["eras"] if e["from"] <= year <= e["to"])
    out = []
    for p, f, t, a, polys in json.loads((H / era["file"]).read_text(encoding="utf8"))["rows"]:
        if not (f <= year <= t):
            continue
        shapes = []
        for poly in polys:
            rings = []
            for ring in poly:
                pts, i = [], 0
                for d in ring:
                    i += d
                    arc = arcs[i] if i >= 0 else arcs[~i][::-1]
                    pts += arc[:-1]
                pts.append(pts[0])
                rings.append(pts)
            if len(rings[0]) >= 4:
                shapes.append(Polygon(rings[0], [r for r in rings[1:] if len(r) >= 4]))
        if shapes:
            out.append((idx["polities"][p]["n"], make_valid(MultiPolygon(shapes) if len(shapes) > 1 else shapes[0])))
    return out


def polys_only(g):
    if g.is_empty:
        return g
    if g.geom_type in ("Polygon", "MultiPolygon"):
        return g
    return unary_union([x for x in getattr(g, "geoms", []) if x.geom_type in ("Polygon", "MultiPolygon")]) if hasattr(g, "geoms") else Polygon()


def on_grid(g):
    return shapely.transform(g, lambda c: np.round(np.round(c / PREC) * PREC, 2) + 0.0)  # (+ 0.0: no -0)


def share_edges(geoms, land):
    """One year's shapes ({id: geometry}, overlapping and not quite meeting) as a coverage: neighbours share their edges.
    Simplified together, on the PREC grid."""
    ids = [k for k, g in geoms.items() if not g.is_empty]
    fine = [polys_only(make_valid(set_precision(geoms[k], 0.0005))) for k in ids]
    # (and the coast: it closes the gap between two neighbours where that runs out to sea)
    faces = list(polygonize(unary_union([g.boundary for g in fine] + [set_precision(land, 0.0005).boundary])))
    tree = shapely.STRtree(fine)
    size = [g.area for g in fine]
    owner = [None] * len(faces)
    for i, f in enumerate(faces):
        pt = f.representative_point()
        hits = [j for j in tree.query(pt) if fine[j].intersects(pt)]
        if hits:
            owner[i] = min(hits, key=lambda j: size[j])  # (an overlap: the smaller state's)
    ftree = shapely.STRtree(faces)
    slivers = [i for i, f in enumerate(faces) if owner[i] is None and f.buffer(-0.06).is_empty]
    give = {}
    for i in slivers:
        length = {}
        for j in ftree.query(faces[i], predicate="intersects"):
            if owner[j] is not None:
                n = faces[i].boundary.intersection(faces[j].boundary).length
                if n:
                    length[owner[j]] = length.get(owner[j], 0) + n
        if len(length) > 1:  # (between two states; a hole or lake inside one stays)
            give[i] = max(length, key=length.get)
    for i, j in give.items():
        owner[i] = j
    parts = [[] for _ in ids]
    for f, j in zip(faces, owner):
        if j is not None:
            parts[j].append(f)
    whole = [polys_only(unary_union(p)) if p else Polygon() for p in parts]
    small = shapely.coverage_simplify(np.array(whole, dtype=object), TOL, simplify_boundary=False)
    out = {}
    for k, w, g in zip(ids, whole, small):
        g = on_grid(g)
        rings = [Polygon(q.exterior, [r for r in q.interiors if Polygon(r).area > 0]) for q in getattr(g, "geoms", [g]) if not q.is_empty and Polygon(q.exterior).area > 0]
        g = MultiPolygon(rings) if len(rings) > 1 else rings[0] if rings else Polygon()
        out[k] = on_grid(g if g.is_empty or g.is_valid else polys_only(set_precision(make_valid(g), PREC)))
    return out


def shared_lines(geoms):
    """The edges two states share, joined into lines: the borders, without the coasts."""
    of = {}
    for k, g in geoms.items():
        for q in getattr(g, "geoms", [g]):
            for r in ([q.exterior, *q.interiors] if not q.is_empty else []):
                cs = [tuple(c) for c in r.coords]
                for a, b in zip(cs, cs[1:]):
                    if a != b:
                        of.setdefault((min(a, b), max(a, b)), set()).add(k)
    m = linemerge([list(e) for e, ks in of.items() if len(ks) > 1])
    return m if m.geom_type == "MultiLineString" else MultiLineString([m])


def drawn_land():
    """The land the game draws (the world map's 1:50m countries), whole. Its outlines cross the 180° line as they are (Russia's
    goes from 180 straight to -180), which flat geometry takes for a line right round the world: followed past 180 here,
    then cut there. (Antarctica, round the pole, is left out: no state of these years has any of it.)"""
    out = []
    for g in gpd.read_file(ROOT / "data" / "world-50m.json", layer="countries").geometry.values:
        for p in getattr(g, "geoms", [g]):
            rings = []
            for r in [p.exterior, *p.interiors]:
                c = np.array(r.coords)
                c[:, 0] -= 360 * np.cumsum(np.round(np.diff(c[:, 0], prepend=c[0, 0]) / 360))
                rings.append(c)
            if abs(rings[0][0, 0] - rings[0][-1, 0]) > 1:
                continue
            q = make_valid(Polygon(rings[0], [h - [360 * round((h[0, 0] - rings[0][0, 0]) / 360), 0] for h in rings[1:]]))
            out += [shapely.transform(shapely.clip_by_rect(q, -180 + s, -90, 180 + s, 90), lambda c, s=s: c - [s, 0]) for s in (-360, 0, 360)]
    return polys_only(make_valid(unary_union([make_valid(g) for g in out if not g.is_empty])))


def main():
    commercial = sources.commercial_flag()
    ne = gpd.read_file(DL / "ne10" / "ne_10m_admin_0_countries.geojson")
    ne["geometry"] = ne.geometry.apply(lambda g: make_valid(simplify(g, 0.01)))
    code = {r.ADM0_A3: r.geometry for r in ne.itertuples()}
    ne_land = make_valid(unary_union(list(ne.geometry)))
    land = drawn_land()
    lakes = make_valid(unary_union(list(make_valid(gpd.GeoDataFrame.from_features(geopack.load(str(ROOT / "data" / "lakes.json"))).geometry.values))))
    # today's shape of some countries, and the sea by them (their own coast is Natural Earth's finer one, a little off the map's)
    seaward = lambda g: polys_only(unary_union([g, make_valid(g.buffer(0.08, quad_segs=2).difference(ne_land))]))
    cont_of = [(r.geometry, r.CONTINENT) for r in ne.itertuples()]
    out = {"credit": "Borders: Cliopatria, Seshat Global History Databank (CC BY 4.0); where it has none, today's borders (Natural Earth).",
           "years": {}}
    for year, states in SY.YEARS.items():
        rows = history_rows(year)
        by_name = {}
        for n, g in rows:
            by_name.setdefault(n, []).append(g)
        problems = []
        geoms, from_today = {}, {}
        for sid, name, aka, pols, isos, note in states:
            parts = []
            for p in pols:
                if p in by_name:
                    parts += by_name[p]
                else:
                    problems.append(f"{name}: no Cliopatria shape '{p}' in {year}")
            today = [code[c] for c in isos if c in code]
            for c in isos:
                if c not in code:
                    problems.append(f"{name}: no Natural Earth shape {c}")
            geoms[sid] = unary_union(parts) if parts else Polygon()
            from_today[sid] = seaward(unary_union(today)) if today else Polygon()
        cut = unary_union([g for g in from_today.values() if not g.is_empty])
        feats, items = [], []
        exact = {}
        for sid, *_ in states:
            g = geoms[sid]
            if not g.is_empty:
                g = polys_only(make_valid(g.difference(cut)))
            exact[sid] = polys_only(make_valid(unary_union([g, from_today[sid]]).intersection(land)))
        met = share_edges(exact, land)
        for sid, name, aka, pols, isos, note in states:
            g = met.get(sid, Polygon())
            if g.is_empty:
                g = polys_only(set_precision(exact[sid], 0.001))  # (a tiny state, Vatican City: kept as it is)
            if g.is_empty:
                problems.append(f"{name}: empty shape")
                continue
            # outlines clockwise, as d3 reads them (the other way round is the whole world but that shape: the sea turned to land)
            g = MultiPolygon([orient(q, -1.0) for q in g.geoms]) if g.geom_type == "MultiPolygon" else orient(g, -1.0)
            biggest = max(g.geoms, key=lambda x: x.area) if g.geom_type == "MultiPolygon" else g
            pt = biggest.representative_point()
            cont = next((c for geom, c in cont_of if geom.contains(pt)), None)
            items.append({"id": f"{year}-{sid}", "name": name, "also": aka, "note": note, "cont": [CONT.get(cont, "World")] if cont else [],
                          "anchorLL": [round(pt.x, 3), round(pt.y, 3)], "today": bool(isos) and not pols})
            feats.append({"type": "Feature", "id": f"{year}-{sid}", "properties": {}, "geometry": mapping(g)})
        lines = shared_lines(met).difference(lakes)  # (none across the open water of a lake: the source has its own rough shores there)
        lines = lines if lines.geom_type == "MultiLineString" else MultiLineString([lines])
        out["years"][str(year)] = {"states": items, "features": feats, "borders": mapping(lines)}
        print(f"{year}: {len(items)} states, {len(lines.geoms)} border lines" + (f"; {len(problems)} problems" if problems else ""))
        for p in problems:
            print("  !", p)
    # (json there and back: the packer takes lists, and shapely gives tuples)
    OUT.write_text(geopack.dumps(json.loads(json.dumps(out)), separators=(",", ":"), ensure_ascii=False), encoding="utf8", newline="\n")
    sources.record(OUT, ["cliopatria", "naturalearth"], commercial)
    print(f"-> {OUT} ({OUT.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
