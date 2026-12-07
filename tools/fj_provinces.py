"""Fiji's 14 provinces and Rotuma as one file for tools/build_country.py (tools/downloads/fj/provinces.geojson).

geoBoundaries FJI ADM2 (CC BY) splits Cakaudrove, Macuata and Lau at the 180th meridian (their eastern pieces at -180 to
-178.5). Every vertex west of 0° is moved 360° east, so the country runs on from 176°E to about 181.5°E without a seam (as New
Zealand's Chatham Islands are drawn at 183.5°E), and each province's pieces are joined.

Run from the repo root:  python tools/fj_provinces.py
"""
import json
import pathlib

import geopandas as gpd
import shapely
from shapely.geometry import mapping
from shapely.ops import unary_union

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = ROOT / "tools" / "downloads" / "fj"


def main():
    g = gpd.read_file(D / "geoboundaries" / "FJI_ADM2.geojson")
    feats = []
    for _, r in g.iterrows():
        # (each vertex west of 0° moved 360° east: some pieces have vertices at both -180 and +180)
        pieces = [shapely.transform(p, lambda c: c + [[360, 0] if x < 0 else [0, 0] for x in c[:, 0]]) for p in getattr(r.geometry, "geoms", [r.geometry])]
        u = unary_union([p.buffer(0) for p in pieces]).buffer(0.00001).buffer(-0.00001)  # (closes the hairline seam at 180°)
        feats.append({"type": "Feature", "properties": {"name": r.shapeName}, "geometry": mapping(u)})
    (D / "provinces.geojson").write_text(json.dumps({"type": "FeatureCollection", "features": feats}), encoding="utf8")
    out = gpd.GeoDataFrame.from_features(feats, crs=4326)
    print("  provinces.geojson:", {n: [round(v, 2) for v in b] for n, b in zip(out["name"], out.bounds.values)})


if __name__ == "__main__":
    main()
