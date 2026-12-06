"""Sierra Leone's 16 districts as one file for tools/build_country.py (tools/downloads/sl/districts16.geojson).

OpenStreetMap's district level (osm/admin5.geojson, ODbL) has 15: Karene is drawn, but Falaba (made in 2017) is still part of
Koinadugu. Falaba is cut out of it from geoBoundaries' chiefdoms of 2016 (geoboundaries/SLE_ADM3.geojson, CC BY 4.0): the five
whole chiefdoms that moved (Dembelia-Sinkunia, Folosaba-Dembelia, Mongo, Neya, Sulima, as the Falaba and Koinadugu District
articles say). Falaba also took two new chiefdoms carved out of Nieni (Wollay Barawa) and Sengbe (Kamadu Yiraia), which no
source draws: they stay in Koinadugu, so Falaba is drawn at about 5,700 km² of its 7,423 (the cards give the official areas).

Run from the repo root:  python tools/sl_districts.py
"""
import json
import pathlib

import geopandas as gpd
from shapely.ops import unary_union

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = ROOT / "tools" / "downloads" / "sl"
FALABA = ["Dembelia - Sink", "Folosaba Dembel", "Mongo", "Neya", "Sulima"]  # (geoBoundaries' names, cut to 15 letters)


def main():
    dist = gpd.read_file(D / "osm" / "admin5.geojson")
    chief = gpd.read_file(D / "geoboundaries" / "SLE_ADM3.geojson")
    ko_i = dist.index[dist["name"] == "Koinadugu District"][0]
    ko = dist.geometry[ko_i]
    picked = chief[chief.shapeName.isin(FALABA)]
    assert len(picked) == len(FALABA), sorted(picked.shapeName)
    falaba = unary_union(list(picked.geometry)).buffer(0).intersection(ko)
    feats = []
    for i, r in dist.iterrows():
        g = ko.difference(falaba) if i == ko_i else r.geometry
        feats.append({"type": "Feature", "properties": {"name": r["name"]}, "geometry": json.loads(gpd.GeoSeries([g]).to_json())["features"][0]["geometry"]})
    feats.append({"type": "Feature", "properties": {"name": "Falaba District"}, "geometry": json.loads(gpd.GeoSeries([falaba]).to_json())["features"][0]["geometry"]})
    (D / "districts16.geojson").write_text(json.dumps({"type": "FeatureCollection", "features": feats}), encoding="utf8")
    eq = gpd.GeoDataFrame.from_features(feats, crs=4326).to_crs("ESRI:54009").set_index("name").area / 1e6
    print(f"  districts16.geojson: {len(feats)} districts; Falaba {eq['Falaba District']:,.0f} km², Koinadugu {eq['Koinadugu District']:,.0f} km²")


if __name__ == "__main__":
    main()
