"""Kiribati's 3 island groups as one file for tools/build_country.py (tools/downloads/ki/groups.geojson).

geoBoundaries KIR ADM1 (ODbL) has the Gilbert, Phoenix and Line Islands; the 180th meridian runs between the Gilberts and the
Phoenix group, so every vertex west of 0° is moved 360° east (and Banaba, filed with the Phoenix
Islands there, goes with the Gilberts, as the census counts it), and the country runs from 169°E (Banaba) to about 210°E
(Flint Island, 150°W) without a seam (as Fiji's Lau group, tools/fj_provinces.py).

geoBoundaries draws only Kanton of the Phoenix Islands and only the northern Line Islands. The uninhabited others
(Enderbury, Rawaki, Birnie, Manra, Orona, Nikumaroro and McKean; Malden, Starbuck, Vostok, Caroline and Flint) are added
from the downloaded full-resolution coastline (coast_f.geojson: GSHHG, LGPL), each joined to its group by where it lies
(the user asked for them, 2026-12-20). Only coastline pieces within 0.2° of each island's position (Wikipedia's; Rawaki's and
Starbuck's from the coastline itself) are taken: the file also holds neighbours' islands (Palmyra, Jarvis, Howland and
Baker are the United States'; Penrhyn, Manihiki and Rakahanga the Cook Islands').

Run from the repo root:  python tools/ki_groups.py
"""
import json
import pathlib

import geopandas as gpd
import shapely
import shapely.geometry
from shapely.geometry import mapping
from shapely.ops import unary_union

# the uninhabited islands geoBoundaries leaves out: (lon east of Greenwich, 0-360, lat)
ADD = {"Phoenix Islands": {"Enderbury": (188.917, -3.133), "Rawaki": (189.29, -3.72), "Birnie": (188.45, -3.583),
                           "Manra": (188.733, -4.45), "Orona": (187.833, -4.5), "Nikumaroro": (185.482, -4.676),
                           "McKean": (185.877, -3.596)},
       "Line Islands": {"Malden": (205.067, -4.017), "Starbuck": (204.12, -5.62), "Vostok": (207.687, -10.062),
                        "Caroline": (209.787, -9.955), "Flint": (208.181, -11.43)}}
ROOT = pathlib.Path(__file__).resolve().parent.parent
D = ROOT / "tools" / "downloads" / "ki"


def main():
    g = gpd.read_file(D / "geoboundaries" / "KIR_ADM1.geojson")
    groups = {}
    for _, r in g.iterrows():
        for p in getattr(r.geometry, "geoms", [r.geometry]):
            p = shapely.transform(p, lambda c: c + [[360, 0] if x < 0 else [0, 0] for x in c[:, 0]])
            # (Banaba, at 169.5°E, is filed with the Phoenix Islands there; the census counts it with the Gilberts)
            name = "Gilbert Islands" if p.centroid.x < 180 else r.shapeName  # (and any other piece west of 180°)
            groups.setdefault(name, []).append(p.buffer(0))
    # the islands geoBoundaries leaves out, from the coastline file (only near the islands in ADD)
    have = unary_union([q for v in groups.values() for q in v]).buffer(0.05)
    added = {}
    near = {g: [shapely.geometry.Point(ll).buffer(0.2) for ll in isl.values()] for g, isl in ADD.items()}
    for _, r in gpd.read_file(D / "coast_f.geojson").iterrows():
        for p in getattr(r.geometry, "geoms", [r.geometry]):
            p = shapely.transform(p, lambda c: c + [[360, 0] if x < 0 else [0, 0] for x in c[:, 0]]).buffer(0)
            name = next((g for g, zs in near.items() if any(z.contains(p.centroid) for z in zs)), None)
            if name and not have.intersects(p.centroid):
                groups[name].append(p); added[name] = added.get(name, 0) + 1
    print("  added from the coastline:", added)
    feats = [{"type": "Feature", "properties": {"name": k}, "geometry": mapping(unary_union(v))} for k, v in groups.items()]
    (D / "groups.geojson").write_text(json.dumps({"type": "FeatureCollection", "features": feats}), encoding="utf8")
    out = gpd.GeoDataFrame.from_features(feats, crs=4326)
    print("  groups.geojson:", {n: [round(v, 2) for v in b] for n, b in zip(out["name"], out.bounds.values)})


if __name__ == "__main__":
    main()
