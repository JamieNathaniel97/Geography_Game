"""Cabo Verde's 10 islands as one file for tools/build_country.py (tools/downloads/cv/islands10.geojson).

The 22 municipalities (geoboundaries/CPV_ADM1.geojson, from OpenStreetMap: ODbL) grouped by island; each municipality is on
one island. Santa Luzia (uninhabited) and its islets Branco and Raso are filed inside Tarrafal de São Nicolau's shape there:
its pieces west of 24.5°W go to Santa Luzia.

Run from the repo root:  python tools/cv_islands.py
"""
import json
import pathlib

import geopandas as gpd
from shapely.geometry import mapping
from shapely.ops import unary_union

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = ROOT / "tools" / "downloads" / "cv"
ISLANDS = {"SA": ["Porto Novo", "Ribeira Grande", "Paul"], "SV": ["São Vicente"], "SN": ["Ribeira Brava", "Tarrafal de São Nicolau"], "SL": ["Sal"],
           "BV": ["Boa Vista"], "MA": ["Maio"], "ST": ["Tarrafal", "Santa Catarina", "Santa Cruz", "São Salvador do Mundo", "São Lourenço dos Órgãos",
                                                    "São Domingos", "Praia", "Ribeira Grande de Santiago", "São Miguel"],
           "FO": ["Mosteiros", "Santa Catarina do Fogo", "São Filipe"], "BR": ["Brava"]}


def main():
    m = gpd.read_file(D / "geoboundaries" / "CPV_ADM1.geojson")
    used = [n for v in ISLANDS.values() for n in v]
    assert sorted(used) == sorted(m.shapeName), set(m.shapeName) ^ set(used)
    geoms = {k: [] for k in ISLANDS}
    geoms["LU"] = []
    for _, r in m.iterrows():
        isl = next(k for k, v in ISLANDS.items() if r.shapeName in v)
        for piece in getattr(r.geometry, "geoms", [r.geometry]):
            (geoms["LU"] if r.shapeName == "Tarrafal de São Nicolau" and piece.centroid.x < -24.5 else geoms[isl]).append(piece)
    feats = [{"type": "Feature", "properties": {"code": k}, "geometry": mapping(unary_union(v).buffer(0))} for k, v in geoms.items()]
    (D / "islands10.geojson").write_text(json.dumps({"type": "FeatureCollection", "features": feats}), encoding="utf8")
    km2 = gpd.GeoDataFrame.from_features(feats, crs=4326).to_crs("EPSG:6933").set_index("code").area / 1e6
    print("  islands10.geojson:", {k: round(v) for k, v in km2.items()})


if __name__ == "__main__":
    main()
