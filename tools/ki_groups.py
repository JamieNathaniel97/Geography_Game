"""Kiribati's 3 island groups as one file for tools/build_country.py (tools/downloads/ki/groups.geojson).

geoBoundaries KIR ADM1 (ODbL) has the Gilbert, Phoenix and Line Islands; the 180th meridian runs between the Gilberts and the
Phoenix group, so every vertex west of 0° is moved 360° east (and Banaba, filed with the Phoenix
Islands there, goes with the Gilberts, as the census counts it), and the country runs from 169°E (Banaba) to about 210°E
(Flint Island, 150°W) without a seam (as Fiji's Lau group, tools/fj_provinces.py).

Run from the repo root:  python tools/ki_groups.py
"""
import json
import pathlib

import geopandas as gpd
import shapely
from shapely.geometry import mapping
from shapely.ops import unary_union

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
    feats = [{"type": "Feature", "properties": {"name": k}, "geometry": mapping(unary_union(v))} for k, v in groups.items()]
    (D / "groups.geojson").write_text(json.dumps({"type": "FeatureCollection", "features": feats}), encoding="utf8")
    out = gpd.GeoDataFrame.from_features(feats, crs=4326)
    print("  groups.geojson:", {n: [round(v, 2) for v in b] for n, b in zip(out["name"], out.bounds.values)})


if __name__ == "__main__":
    main()
