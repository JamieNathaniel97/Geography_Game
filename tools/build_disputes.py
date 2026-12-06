"""The disputes layer: every disputed territory in Natural Earth's 1:10m admin-0 disputed areas, with the facts in
tools/disputes_facts.py.

  data/disputes.json   [{id, name, admin, claim, since, info, country?, ring?: [lon, lat], isles?: GeoJSON, shape?: GeoJSON,
                         wshape?: GeoJSON}]
                       ring: a speck (Dokdo, Rockall...) drawn as a dotted ring, with its islands (`isles`, Natural Earth 1:10m)
                       so they show when zoomed in (the world map's 1:50m shapes leave most of them out); shape: an area drawn
                       with a dotted outline (the country maps' builder cuts parts with it); wshape: the same fitted to the
                       world map's own borders and coasts (snapped to them; a world-map territory's own outline where it is
                       one: the Falklands), so the world map's outline and grey match (the user, 2026-12-06);
                       country: the whole of a world-map country (Taiwan, Kosovo...), shown on that country's card instead.

In Learning mode the app draws them and a tap opens a small "Disputed" card (js/app.js showDisputeCard).
Run from the repo root:  python tools/build_disputes.py
"""
import json
import geopack  # (map files with their coordinates packed small: tools/geopack.py)
import pathlib
import sys

import geopandas as gpd
import shapely
from shapely.geometry import mapping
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


# a dispute that is exactly one of the world map's grey territories: that territory's outline
SAME_AS = {"Falkland Islands (Malvinas)": "T-238"}


def world50():
    """The world map's shapes (data/world-50m.json), its land and its borders."""
    w = gpd.read_file(ROOT / "data" / "world-50m.json", layer="countries")
    w["geometry"] = shapely.make_valid(w.geometry.values)
    land = unary_union(list(w.geometry))
    lines = unary_union([g.boundary for g in w.geometry])
    return w.set_index("id").geometry, land, lines


def fit_world(geom, name, w):
    """`geom` fitted to the world map: snapped to its borders (within about 5 km) and cut to its land, unless that loses most
    of it (an area of water, or islands the 1:50m map leaves out)."""
    shapes, land, lines = w
    if name in SAME_AS:
        return polygonal(shapes[SAME_AS[name]])
    snapped = polygonal(shapely.make_valid(shapely.snap(geom, lines, 0.05)))
    cut = polygonal(snapped.intersection(land))
    return cut if cut.area >= 0.5 * geom.area else snapped


def main():
    w = world50()
    d = gpd.read_file(ROOT / "tools" / "downloads" / "ne10" / "ne_10m_admin_0_disputed_areas.geojson")
    groups, missing = {}, []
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
        groups.setdefault(g, {"facts": f, "geoms": []})
        if f.get("group") and k.startswith("East Jerusalem"):  # the group's main entry gives its facts
            groups[g]["facts"] = f
        groups[g]["geoms"].append(polygonal(r.geometry))
    out = []
    for i, (g, v) in enumerate(sorted(groups.items())):
        f = v["facts"]
        item = {"id": f"D-{i:02d}", "name": f["name"] if not f.get("group") or g != "Jerusalem" else "East Jerusalem",
                **{k: f[k] for k in ("admin", "claim", "since", "info", "country") if k in f}}
        if not f.get("country"):
            geom = polygonal(unary_union(v["geoms"]))
            if geom.area < SPECK:
                c = geom.centroid
                item["ring"] = [round(c.x, 3), round(c.y, 3)]
                item["isles"] = rounded(polygonal(shapely.simplify(geom, 0.0005, preserve_topology=True)), 4)
            else:
                item["shape"] = rounded(shapely.simplify(geom, 0.01, preserve_topology=True))
                item["wshape"] = rounded(shapely.simplify(fit_world(geom, item["name"], w), 0.01, preserve_topology=True))
        out.append(item)
    for k, f in EXTRA.items():  # disputes Natural Earth doesn't draw (Lake Malawi's border): after the others, so their ids stay
        geom = polygonal(f["shape"]())
        out.append({"id": f"D-{len(out):02d}", **{x: f[x] for x in ("name", "admin", "claim", "since", "info") if x in f},
                    "shape": rounded(shapely.simplify(geom, 0.01, preserve_topology=True)),
                    "wshape": rounded(shapely.simplify(fit_world(geom, f["name"], w), 0.01, preserve_topology=True))})
    (ROOT / "data" / "disputes.json").write_text(geopack.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf8")
    print(f"wrote data/disputes.json: {len(out)} disputes ({sum('ring' in x for x in out)} rings, {sum('shape' in x for x in out)} areas, "
          f"{sum('country' in x for x in out)} on country cards)")
    if missing:
        print("no facts for:", missing)


if __name__ == "__main__":
    main()
