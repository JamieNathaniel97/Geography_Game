"""The disputes layer: every disputed territory in Natural Earth's 1:10m admin-0 disputed areas, with the facts in
tools/disputes_facts.py.

  data/disputes.json   [{id, name, admin, claim, since, info, country?, ring?: [lon, lat], isles?: GeoJSON, shape?: GeoJSON,
                         s50?: GeoJSON, s110?: GeoJSON}]
                       ring: a speck (Dokdo, Rockall...) drawn as a dotted ring, with its islands (`isles`, Natural Earth 1:10m)
                       so they show when zoomed in (the world map's 1:50m shapes leave most of them out);
                       shape: an area, at 1:10m (simplified to about 200 m);
                       s50, s110: the same fitted to the world map's own lines at 1:50m and 1:110m (tools/fit_disputes.py:
                       where it follows a border or coast, it is that line, so the dotted outline lies on it; the user,
                       2026-12-14). The world map's detailed levels (tools/build_world_detail.py) carry their own, and each
                       country map has its own in data/disputes/<code>.json;
                       country: the whole of a world-map country (Taiwan, Kosovo...), shown on that country's card instead.

In Learning mode the app draws them and a tap opens a small "Disputed" card (js/app.js showDisputeCard).
Run from the repo root:  python tools/build_disputes.py   (then python tools/fit_disputes.py for the country maps)
"""
import json
import geopack  # (map files with their coordinates packed small: tools/geopack.py)
import pathlib
import sys

import geopandas as gpd
import shapely
from shapely.geometry import mapping, shape
from shapely.ops import unary_union

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from disputes_facts import DISPUTES, EXTRA  # noqa: E402
from detail import polygonal  # noqa: E402

SPECK = 0.004   # areas smaller than this (square degrees, about 40 km²) are drawn as rings


def rounded(geom, nd=3):
    def r(c):
        return [round(c[0], nd), round(c[1], nd)] if isinstance(c[0], (int, float)) else [r(x) for x in c]
    m = mapping(geom)
    return {"type": m["type"], "coordinates": r(json.loads(json.dumps(m["coordinates"])))}


def key_for(brk):
    b = brk.replace("﻿", "").strip()
    for k in DISPUTES:
        kk = k.replace("﻿", "")
        if kk == b or kk.startswith(b) or b.startswith(kk):
            return k
    return None


NE10 = ROOT / "tools" / "downloads" / "ne10"


def groups():
    """The disputes in the order of their ids (D-00...: the app refers to some by id, so the order never changes): each
    {"id", "facts", "geom" (the whole 1:10m area, or None for a whole-country dispute), "ring" (a speck), "country"}."""
    d = gpd.read_file(NE10 / "ne_10m_admin_0_disputed_areas.geojson")
    found, missing = {}, []
    for _, r in d.iterrows():
        # ("BRK_NAME|NAME" first: one dispute in two areas with their own cards, Western Sahara's two sides of the berm)
        k = f'{r["BRK_NAME"]}|{r["NAME"]}' if f'{r["BRK_NAME"]}|{r["NAME"]}' in DISPUTES else key_for(str(r["BRK_NAME"]))
        if not k:
            missing.append(r["BRK_NAME"])
            continue
        f = DISPUTES[k]
        if f.get("skip"):
            continue
        g = f.get("group", k)
        found.setdefault(g, {"facts": f, "geoms": []})
        if f.get("group") and k.startswith("East Jerusalem"):  # the group's main entry gives its facts
            found[g]["facts"] = f
        found[g]["geoms"].append(polygonal(r.geometry))
    out = []
    for i, (g, v) in enumerate(sorted(found.items())):
        f = v["facts"]
        item = {"id": f"D-{i:02d}", "facts": f, "name": f["name"] if not f.get("group") or g != "Jerusalem" else "East Jerusalem",
                "country": f.get("country"), "geom": None, "ring": False}
        if not f.get("country"):
            item["geom"] = polygonal(unary_union(v["geoms"]))
            item["ring"] = item["geom"].area < SPECK
        out.append(item)
    for k, f in EXTRA.items():  # disputes Natural Earth doesn't draw (Lake Malawi's border): after the others, so their ids stay
        out.append({"id": f"D-{len(out):02d}", "facts": f, "name": f["name"], "country": None, "geom": polygonal(f["shape"]()), "ring": False})
    if missing:
        print("no facts for:", missing)
    return out


def ten_m_lines():
    """The 1:10m countries' borders and coasts, and the 1:10m lakes' shores: the lines a dispute's outline follows where it
    isn't one of its own"""
    import fit_disputes as F
    c = gpd.read_file(NE10 / "ne_10m_admin_0_countries.geojson")
    lk = gpd.read_file(NE10 / "ne_10m_lakes.geojson")
    return F.Lines(list(shapely.make_valid(c.geometry.values)) + list(shapely.make_valid(lk.geometry.values)))


def world_lines(res):
    """The world map's own lines at 1:50m or 1:110m: every shape's outline, and the lakes' shores (data/lakes.json)"""
    import fit_disputes as F
    w = gpd.read_file(ROOT / "data" / f"world-{res}.json", layer="countries")
    lk = geopack.load(str(ROOT / "data" / "lakes.json"))
    # (each shape's own rings, as they are: repairing them first would move the lines)
    return F.Lines(list(w.geometry.values) + [shape(f["geometry"]) for f in lk["features"]])


def main():
    from shapely.geometry import shape as _shape  # noqa: F401
    import fit_disputes as F
    lines10 = ten_m_lines()
    # (each world level: its lines; how far its version of a 1:10m border can be from it; how much a dispute's own lines are
    # simplified, to the level's detail)
    worlds = {"s50": (world_lines("50m"), 0.15, 0.01), "s110": (world_lines("110m"), 0.35, 0.03)}
    out = []
    for g in groups():
        f = g["facts"]
        item = {"id": g["id"], "name": g["name"], **{k: f[k] for k in ("admin", "claim", "since", "info", "country") if k in f}}
        geom = g["geom"]
        if geom is not None:
            if g["ring"]:
                c = geom.centroid
                item["ring"] = [round(c.x, 3), round(c.y, 3)]
                item["isles"] = rounded(polygonal(shapely.simplify(geom, 0.0005, preserve_topology=True)), 4)
            else:
                item["shape"] = rounded(shapely.simplify(geom, 0.002, preserve_topology=True), 4)
                for key, (lines, far, simp) in worlds.items():
                    s = F.fit(geom, lines, lines10, far, simp)
                    note = F.check(geom, s, f"{g['id']} {g['name']} {key}")
                    if note:  # (an area too small for the map to have its lines (Ceuta at 1:50m): its own shape, simplified)
                        print("   own shape:", note)
                        s = shapely.simplify(geom, simp, preserve_topology=True)
                    item[key] = rounded(s, 4)
        out.append(item)
    (ROOT / "data" / "disputes.json").write_text(geopack.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf8")
    print(f"wrote data/disputes.json: {len(out)} disputes ({sum('ring' in x for x in out)} rings, {sum('shape' in x for x in out)} areas, "
          f"{sum('country' in x for x in out)} on country cards)")


if __name__ == "__main__":
    main()
