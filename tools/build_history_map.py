"""Builds the time machine's map (Empires_and_wars.md, T1) from Cliopatria (Seshat Global History Databank, CC BY 4.0):
  data/history/index.json     the eras (which file holds which years), every year the map changes, and the polities:
                              name, Wikipedia and Wikidata ids, years, the empire it belongs to, and a colour that lasts
                              its whole life (an empire's colonies and vassals share its hue, lighter)
  data/history/<from>_<to>.json  one per era: every shape in force in those years [polity, from, to, area km², geometry]
Shapes are simplified to 0.1° (about 10 km), rounded to 0.02°, islands under about 100 km² dropped, and packed (geopack):
the coasts can be rough because the app clips the shapes to its own land when drawing them (js/timemachine.js).
A shape whose years span two eras is in both files.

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
from shapely.geometry import mapping

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import geopack  # noqa: E402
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
    eras, total = [], 0
    for a, b in ERAS:
        e = P[(P.ToYear >= a) & (P.FromYear <= b)]
        tol = TOL
        rows = []
        for r in e.itertuples():
            g = r.geometry
            if g is None or g.is_empty:
                continue
            g = set_precision(simplify(make_valid(g), tol, preserve_topology=True), PREC)
            # tiny islands dropped (the app clips the shapes to its own coastline, so the coast here can be rough)
            if g.geom_type == "MultiPolygon":
                from shapely.geometry import MultiPolygon
                keep = [x for x in g.geoms if x.area >= MIN_PART]
                g = MultiPolygon(keep) if keep else max(g.geoms, key=lambda x: x.area)
            if g.is_empty:
                continue
            if g.geom_type == "GeometryCollection":
                polys = [x for x in g.geoms if x.geom_type in ("Polygon", "MultiPolygon")]
                if not polys:
                    continue
                from shapely.ops import unary_union
                g = unary_union(polys)
            rows.append([pid[r.Name], int(r.FromYear), int(r.ToYear), int(r.Area), mapping(g)])
        f = OUT / f"{a}_{b}.json"
        f.write_text(geopack.dumps({"rows": rows}, separators=(",", ":")), encoding="utf8", newline="\n")
        sources.record(f, ["cliopatria"], commercial)
        size = f.stat().st_size
        total += size
        eras.append({"from": a, "to": b, "file": f.name, "rows": len(rows), "kb": size // 1024})
        print(f"{a}..{b}: {len(rows)} shapes, {size // 1024} KB", flush=True)
    idx = {"start": START, "end": 2024, "eras": eras, "changes": changes, "polities": pol,
           "credit": "Historical borders: Cliopatria, Seshat Global History Databank (CC BY 4.0)."}
    (OUT / "index.json").write_text(json.dumps(idx, ensure_ascii=False, separators=(",", ":")), encoding="utf8", newline="\n")
    sources.record(OUT / "index.json", ["cliopatria"], commercial)
    print(f"{len(pol)} polities, {len(changes)} change years; eras {total // 1024} KB in all, index {(OUT / 'index.json').stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
