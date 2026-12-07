"""Tuvalu's 9 islands as one file for tools/build_country.py (tools/downloads/tv/islands.geojson).

geoBoundaries TUV ADM1 (ODbL) has 8; Niulakita (the census counts it apart) is missing there and in Natural Earth, so its
outline is taken from the high-resolution shoreline download (coast_f.geojson, the piece south of 10°S).

Run from the repo root:  python tools/tv_islands.py
"""
import json
import pathlib

import geopandas as gpd
from shapely.geometry import mapping
from shapely.ops import unary_union

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = ROOT / "tools" / "downloads" / "tv"


def main():
    g = gpd.read_file(D / "geoboundaries" / "TUV_ADM1.geojson")
    feats = [{"type": "Feature", "properties": {"name": r.shapeName}, "geometry": mapping(r.geometry)} for _, r in g.iterrows()]
    coast = gpd.read_file(D / "coast_f.geojson")
    pieces = [p for geom in coast.geometry for p in getattr(geom, "geoms", [geom]) if p.centroid.y < -10]
    assert pieces, "Niulakita not in the shoreline file"
    feats.append({"type": "Feature", "properties": {"name": "Niulakita"}, "geometry": mapping(unary_union(pieces))})
    (D / "islands.geojson").write_text(json.dumps({"type": "FeatureCollection", "features": feats}), encoding="utf8")
    print("  islands.geojson:", [f["properties"]["name"] for f in feats])


if __name__ == "__main__":
    main()
