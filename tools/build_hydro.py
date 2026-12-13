"""Earth mode's drainage basins and detailed rivers, from WWF's HydroSHEDS v1 (HydroBASINS v1c and HydroRIVERS v1.0;
used under the HydroSHEDS licence agreement, with its required statement shown in the app: decided by the user 2026-12-13).

  data/earth/basins.json        the land coloured by where its water goes: one shape for each ocean (Atlantic, Pacific,
                                Indian, Arctic, Southern) and one for land with no outlet to the sea (inland); and the
                                great basins (over 100,000 km2) each its own outlined shape, named after its river where
                                one of the world map's rivers runs through it, with its area and the sea its outlet is on
  data/earth/hydrorivers.json   the river network when zoomed in: every HydroRIVERS reach draining 10,000 km2 or more,
                                joined into lines by river and by flow class (1-5, by the mean flow), with each line's
                                flow and drained area (for its card)
  data/earth/hydrorivers/<x>_<y>.json   zoomed in further: reaches draining 2,000-10,000 km2, in 30-degree tiles

Run from the repo root:  python tools/build_hydro.py [--commercial]
Needs tools/downloads/hydrosheds/lev05/hybas_*_lev05_v1c.shp and HydroRIVERS_v10_shp/ (https://www.hydrosheds.org).
"""
import json
import math
import pathlib
import sys

import geopandas as gpd
import pandas as pd
import pyogrio
from shapely import STRtree, make_valid, set_precision
from shapely.geometry import mapping, shape
from shapely.ops import linemerge, unary_union

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import geopack  # noqa: E402
import sources  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
DL = ROOT / "tools" / "downloads" / "hydrosheds"
if not DL.exists():
    DL = ROOT.parent / "Geography_Game" / "tools" / "downloads" / "hydrosheds"
OUT = ROOT / "data" / "earth"
BIG = 100000        # km2: a great basin, outlined and named
TOL_B = 0.03        # degrees: the basins' simplification
TOL_R = 0.02        # the rivers'
TILE = 30           # degrees: the finer rivers' tiles
UP_MAIN, UP_FINE = 10000, 2000   # km2 drained: the two river levels
QCLASS = [50, 300, 1500, 8000]   # m3/s: flow class edges (class 1 below 50 ... class 5 from 8,000)


def plain(g):
    return json.loads(json.dumps(mapping(g)))


def tidy(g):
    """simplified, valid, on the 0.001-degree grid (polygons only)"""
    g = make_valid(make_valid(g).simplify(TOL_B, preserve_topology=True))
    g = make_valid(set_precision(g, 0.001, mode="pointwise"))
    if g.geom_type == "GeometryCollection":
        g = unary_union([x for x in g.geoms if x.geom_type in ("Polygon", "MultiPolygon")])
    return g


def ocean_of(name):
    n = (name or "").lower()
    for k in ("atlantic", "pacific", "indian", "arctic", "southern"):
        if k in n:
            return k
    return None


def basins():
    parts = [gpd.read_file(p) for p in sorted((DL / "lev05").glob("hybas_*_lev05_v1c.shp"))]
    g = pd.concat(parts, ignore_index=True)
    print(f"{len(g)} level-5 basins")
    # each main basin: its pieces, its area, its outlet piece (the one the main basin is named by), inland or not
    seas = geopack.load(ROOT / "data" / "earth" / "seas.json")["features"]
    sea_shapes = [make_valid(shape(f["geometry"])) for f in seas]
    sea_ocean = [ocean_of(f["properties"]["name"]) if f["properties"]["kind"] == "Ocean" else ocean_of(f["properties"].get("ocean")) for f in seas]
    stree = STRtree(sea_shapes)
    rivers = geopack.load(ROOT / "data" / "rivers-game.json")
    rshape = {f["id"]: shape(f["geometry"]) for f in rivers["features"]}
    ritems = [i for i in rivers["items"] if "major" in i["sets"] or "great" in i["sets"]]
    rtree = STRtree([rshape[i["id"]] for i in ritems])

    out, rest = [], {}
    for mb, rows in g.groupby("MAIN_BAS"):
        outlet = rows[rows.HYBAS_ID == mb]
        o = outlet.iloc[0] if len(outlet) else rows.iloc[0]
        area = float(rows.SUB_AREA.sum())
        inland = int(o.ENDO) == 2
        if inland:
            oc = "inland"
        else:
            j = stree.nearest(o.geometry)
            oc = "inland" if seas[int(j)]["properties"].get("lake") else (sea_ocean[int(j)] or "atlantic")  # (the Caspian: inland)
        geom = unary_union([make_valid(x) for x in rows.geometry])
        if area < BIG:
            rest.setdefault(oc, []).append(geom)
            continue
        # its river: the world map's big river with the most of its length in the basin (and most of it inside)
        best, bl = None, 0
        for k in rtree.query(geom):
            it = ritems[int(k)]; ln = rshape[it["id"]]
            inside = ln.intersection(geom).length
            if inside > 0.5 * ln.length and inside > bl:
                best, bl = it, inside
        pt = o.geometry.representative_point()
        out.append({"geom": geom, "props": {"name": f"{best['name']} basin" if best else "", "river": best["name"] if best else "",
                                            "ocean": oc, "area": int(round(area, -3)), "outlet": [round(pt.x, 2), round(pt.y, 2)]}})
    feats = []
    for oc, gs in rest.items():  # (all the smaller basins of an ocean: one shape, filled, not outlined)
        u = tidy(unary_union(gs))
        feats.append({"type": "Feature", "geometry": plain(u), "properties": {"ocean": oc, "rest": 1}})
    out.sort(key=lambda b: -b["props"]["area"])
    for b in out:
        u = tidy(b["geom"])
        feats.append({"type": "Feature", "geometry": plain(u), "properties": b["props"]})
    named = sum(1 for b in out if b["props"]["name"])
    return {"type": "FeatureCollection", "features": feats}, len(out), named


def qclass(q):
    return 1 + sum(q >= e for e in QCLASS)


def hydrorivers():
    path = DL / "HydroRIVERS_v10_shp" / "HydroRIVERS_v10.shp"
    df = pyogrio.read_dataframe(path, columns=["MAIN_RIV", "UPLAND_SKM", "DIS_AV_CMS"], where=f"UPLAND_SKM >= {UP_FINE}")
    print(f"{len(df)} reaches draining {UP_FINE:,} km2 or more")
    df["q"] = df.DIS_AV_CMS.map(qclass)
    df["fine"] = df.UPLAND_SKM < UP_MAIN

    def lines(sub):
        feats = []
        for (mr, q), rows in sub.groupby(["MAIN_RIV", "q"]):
            m = linemerge(list(rows.geometry))
            m = set_precision(m.simplify(TOL_R), 0.001)
            if m.is_empty:
                continue
            feats.append({"type": "Feature", "geometry": plain(m),
                          "properties": {"q": int(q), "f": round(float(rows.DIS_AV_CMS.max()), 0), "a": int(round(float(rows.UPLAND_SKM.max()), -2))}})
        feats.sort(key=lambda f: f["properties"]["q"])  # (thin first, the big rivers on top)
        return feats

    main = lines(df[~df.fine])
    fine = df[df.fine]
    tiles = {}
    for idx, geom in zip(fine.index, fine.geometry):
        c = geom.coords[0]
        tiles.setdefault((int(math.floor(c[0] / TILE)), int(math.floor(c[1] / TILE))), []).append(idx)
    tiled = {k: lines(fine.loc[ix]) for k, ix in tiles.items()}
    return main, tiled


def write(path, obj, commercial):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(geopack.dumps(obj, separators=(",", ":")), encoding="utf8", newline="\n")
    sources.record(path, ["hydrosheds"], commercial)
    return path.stat().st_size


def main():
    commercial = sources.commercial_flag()
    fc, big, named = basins()
    n = write(OUT / "basins.json", fc, commercial)
    print(f"basins.json: {n // 1024} KB, {big} great basins ({named} named)")
    main_l, tiled = hydrorivers()
    n = write(OUT / "hydrorivers.json", {"type": "FeatureCollection", "features": main_l, "tile": TILE,
                                         "tiles": sorted(f"{x}_{y}" for x, y in tiled)}, commercial)
    print(f"hydrorivers.json: {n // 1024} KB, {len(main_l)} lines")
    total = 0
    for (x, y), feats in tiled.items():
        total += write(OUT / "hydrorivers" / f"{x}_{y}.json", {"type": "FeatureCollection", "features": feats}, commercial)
    print(f"hydrorivers/: {len(tiled)} tiles, {total // 1024} KB")


if __name__ == "__main__":
    main()
