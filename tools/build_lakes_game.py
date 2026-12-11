"""Builds data/lakes-game.json for the lakes games (World_features_games.md, F1): every lake in tools/lakes_facts.py,
its shape from Natural Earth 1:10m lakes (public domain; bays drawn as their own shapes merged into their lake), the
Caspian from Earth mode's seas, plus its facts, continents and the sets it's in.

Run from the repo root:  python tools/build_lakes_game.py [--commercial]
Needs tools/downloads/features/ne_10m_lakes (the evening run's download) and geopandas + shapely.
"""
import json
import pathlib
import sys

import geopandas as gpd
from shapely import set_precision, simplify, make_valid
from shapely.geometry import mapping, shape
from shapely.ops import unary_union

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import geopack  # noqa: E402
import lakes_facts as F  # noqa: E402
import sources  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
DL = ROOT / "tools" / "downloads"
if not (DL / "features").exists():  # (a git worktree: the downloads live in the main folder)
    DL = ROOT.parent / "Geography_Game" / "tools" / "downloads"
OUT = ROOT / "data" / "lakes-game.json"
TOL = 0.01  # degrees (about 1 km): simplification, enough for the world map zoomed in on a lake
LARGEST = 50


def main():
    commercial = sources.commercial_flag()
    ne = gpd.read_file(DL / "features" / "ne_10m_lakes" / "ne_10m_lakes.shp")
    seas = geopack.load(ROOT / "data" / "earth" / "seas.json")
    caspian = shape(next(f for f in seas["features"] if f["properties"].get("name") == "Caspian Sea")["geometry"])
    countries = {c["iso"]: c for c in json.loads((ROOT / "data" / "countries.json").read_text(encoding="utf8"))}

    feats, items, missing = [], [], []
    for lid, L in F.LAKES.items():
        parts = []
        for nm in L["ne"]:
            if nm == "caspian":
                parts.append(caspian)
                continue
            if nm.startswith("@"):  # an unnamed Natural Earth lake, picked by a point inside it
                from shapely.geometry import Point
                x, y = map(float, nm[1:].split(","))
                rows = ne[ne.intersects(Point(x, y))]
            else:
                rows = ne[ne["name"] == nm]
            if not len(rows):
                missing.append(f"{lid}: no Natural Earth lake named {nm!r}")
            parts += [make_valid(g) for g in rows.geometry]
        if not parts:
            continue
        g = unary_union(parts)
        g = set_precision(simplify(g, TOL, preserve_topology=True), 0.001)
        if g.is_empty:
            missing.append(f"{lid}: empty after simplifying")
            continue
        if g.geom_type == "GeometryCollection":
            g = unary_union([p for p in g.geoms if p.geom_type in ("Polygon", "MultiPolygon")])
        cont = sorted({k for iso in L["c"] for k in countries.get(iso, {}).get("cont", [])})
        if not cont:
            missing.append(f"{lid}: no continent (countries {L['c']})")
        # a point inside the lake (its biggest piece), for its label and a tap's aim: a curved lake's centre can be on land
        big = max(g.geoms, key=lambda p: p.area) if g.geom_type == "MultiPolygon" else g
        ip = big.representative_point()
        names = [L["n"]] + L.get("alt", [])
        # the name without "Lake" counts too ("Malawi", "Great Bear"), but not "of the Woods"
        for nm in list(names):
            short = nm[5:] if nm.startswith("Lake ") else nm[:-5] if nm.endswith(" Lake") else None
            if short and not short.startswith("of ") and short not in names:
                names.append(short)
        feats.append({"type": "Feature", "id": "LK-" + lid, "geometry": mapping(g)})
        items.append({"id": "LK-" + lid, "iso": "LK-" + lid, "name": L["n"], "names": names, "cont": cont,
                      "anchorLL": [round(ip.x, 3), round(ip.y, 3)],
                      "countries": L["c"], "area": L["area"], "depth": L.get("depth"), "kind": L["kind"],
                      "inn": L.get("inn") or [], "out": L.get("out"), "fact": L["fact"], "check": bool(L.get("check"))})

    # the sets (each lake can be in several)
    nonres = [i for i in items if i["kind"] != "reservoir"]
    largest = {i["id"] for i in sorted(nonres, key=lambda i: -i["area"])[:LARGEST]}
    deepest = {i["id"] for i in sorted([i for i in nonres if i["depth"]], key=lambda i: -i["depth"])[:20]}
    for i in items:
        k = i["id"][3:]
        s = []
        if k in F.GREAT: s.append("great")
        if k in F.AFRICAN: s.append("african")
        if i["id"] in largest: s.append("largest")
        if i["id"] in deepest: s.append("deepest")
        if i["kind"] == "salt": s.append("salt")
        if i["kind"] == "reservoir": s.append("reservoirs")
        else: s.append("all")
        i["sets"] = s

    out = {"type": "FeatureCollection", "features": feats, "lakes": items,
           "credit": "Lakes: Natural Earth (public domain); facts from Wikipedia's lake articles."}
    OUT.write_text(geopack.dumps(out), encoding="utf8", newline="\n")
    sources.record(OUT, ["naturalearth"], commercial)
    print(f"{len(items)} lakes -> {OUT} ({OUT.stat().st_size // 1024} KB)")
    for s in ("great", "african", "largest", "deepest", "salt", "reservoirs", "all"):
        print(f"  {s}: {sum(s in i['sets'] for i in items)}")
    for m in missing:
        print("  !", m)


if __name__ == "__main__":
    main()
