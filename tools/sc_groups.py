"""The Seychelles' 4 island groups as one file for tools/build_country.py (tools/downloads/sc/groups4.geojson).

geoBoundaries' SYC ADM2 (CC BY 4.0): Mahé in five units, Praslin, La Digue and "Other Islands" (1,057 pieces). Grouped as the
2022 census reports them: Mahé; Praslin; La Digue and the Inner Islands (the other islands' pieces of the granitic group
south of 4.2°S: Silhouette, North, Frégate...); the Outer Islands (the rest, Bird and Denis among them, as the census counts
them, out to Aldabra). Simplified to 0.0002° (about 20 m): the source's 85,000-point rings make the builder's coverage clean-up
drop Mahé and Aldabra.

Run from the repo root:  python tools/sc_groups.py
"""
import json
import pathlib

import geopandas as gpd
from shapely.geometry import box, mapping
from shapely.ops import unary_union

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = ROOT / "tools" / "downloads" / "sc"
INNER = box(55.0, -5.0, 56.2, -4.2)


def main():
    g = gpd.read_file(D / "geoboundaries" / "SYC_ADM2.geojson")
    groups = {"MA": [], "PR": [], "LD": [], "OU": []}
    for _, r in g.iterrows():
        n = r.shapeName.strip()
        pieces = list(getattr(r.geometry, "geoms", [r.geometry]))
        if "Mahe" in n:
            groups["MA"] += pieces
        elif n == "Praslin":
            groups["PR"] += pieces
        elif n == "La Digue":
            groups["LD"] += pieces
        else:
            for p in pieces:
                groups["LD" if p.centroid.within(INNER) else "OU"].append(p)
    feats = [{"type": "Feature", "properties": {"code": k}, "geometry": mapping(unary_union(v).buffer(0).simplify(0.0002, preserve_topology=True))} for k, v in groups.items()]
    (D / "groups4.geojson").write_text(json.dumps({"type": "FeatureCollection", "features": feats}), encoding="utf8")
    km2 = gpd.GeoDataFrame.from_features(feats, crs=4326).to_crs("EPSG:6933").set_index("code").area / 1e6
    print("  groups4.geojson:", {k: round(v, 1) for k, v in km2.items()})


if __name__ == "__main__":
    main()
