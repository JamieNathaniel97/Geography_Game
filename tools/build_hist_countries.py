"""Builds data/hist-countries.json for the "Countries of 1914 / 1938 / 1960" games (Empires_and_wars.md, T5f; jobs/EVENING2.md
N7) from the hand-checked list in tools/sovereign_years.py:
  - each state's shape is the union of its Cliopatria polities in force that year (the time machine's data/history/, so
    the same borders as the time machine), plus today's borders (Natural Earth 1:10m, public domain) where Cliopatria
    has none for it;
  - a state drawn from today's borders is cut out of any Cliopatria shape it overlaps (Nigeria out of British Africa in 1960);
  - every shape is clipped to the land (Natural Earth's countries) so the coasts are clean, simplified to about 5 km,
    and packed (tools/geopack.py).
Colonies count as their ruler (decided 2026-12-12): British India is part of the United Kingdom's shape in 1914.

Run from the repo root:  python tools/build_hist_countries.py [--commercial]
Needs tools/downloads/ne10/ne_10m_admin_0_countries.geojson (in this folder or the main one).
"""
import json
import pathlib
import sys

import geopandas as gpd
from shapely import make_valid, set_precision, simplify
from shapely.geometry import MultiPolygon, Polygon, mapping
from shapely.ops import unary_union

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import geopack  # noqa: E402
import sources  # noqa: E402
import sovereign_years as SY  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
DL = ROOT / "tools" / "downloads"
if not (DL / "ne10").exists():
    DL = ROOT.parent / "Geography_Game" / "tools" / "downloads"
OUT = ROOT / "data" / "hist-countries.json"
TOL, PREC = 0.05, 0.01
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


def main():
    commercial = sources.commercial_flag()
    ne = gpd.read_file(DL / "ne10" / "ne_10m_admin_0_countries.geojson")
    ne["geometry"] = ne.geometry.apply(lambda g: make_valid(simplify(g, 0.01)))
    code = {r.ADM0_A3: r.geometry for r in ne.itertuples()}
    land = make_valid(unary_union(list(ne.geometry)))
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
            from_today[sid] = unary_union(today) if today else Polygon()
        cut = unary_union([g for g in from_today.values() if not g.is_empty])
        feats, items = [], []
        for sid, name, aka, pols, isos, note in states:
            g = geoms[sid]
            if not g.is_empty:
                g = polys_only(make_valid(g.difference(cut)))
            g = polys_only(make_valid(unary_union([g, from_today[sid]]).intersection(land)))
            small = polys_only(set_precision(simplify(g, TOL, preserve_topology=True), PREC))
            g = small if not small.is_empty else polys_only(set_precision(g, 0.001))  # (a tiny state, Vatican City: kept as it is)
            if g.is_empty:
                problems.append(f"{name}: empty shape")
                continue
            biggest = max(g.geoms, key=lambda x: x.area) if g.geom_type == "MultiPolygon" else g
            pt = biggest.representative_point()
            cont = next((c for geom, c in cont_of if geom.contains(pt)), None)
            items.append({"id": f"{year}-{sid}", "name": name, "also": aka, "note": note, "cont": [CONT.get(cont, "World")] if cont else [],
                          "anchorLL": [round(pt.x, 3), round(pt.y, 3)], "today": bool(isos) and not pols})
            feats.append({"type": "Feature", "id": f"{year}-{sid}", "properties": {}, "geometry": mapping(g)})
        out["years"][str(year)] = {"states": items, "features": feats}
        print(f"{year}: {len(items)} states" + (f"; {len(problems)} problems" if problems else ""))
        for p in problems:
            print("  !", p)
    OUT.write_text(geopack.dumps(out, separators=(",", ":"), ensure_ascii=False), encoding="utf8", newline="\n")
    sources.record(OUT, ["cliopatria", "naturalearth"], commercial)
    print(f"-> {OUT} ({OUT.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
