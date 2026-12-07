"""The Bahamas' 19 census islands as one file for tools/build_country.py (tools/downloads/bs/islands.geojson).

geoBoundaries BHS ADM1 (CC BY) has the 31 local government districts and New Providence; the census counts islands, so the
districts are dissolved into them. Two labels are wrong there: its "Harbour Island" is St George's Cay (the town of Spanish
Wells), and the real Harbour Island (and the cays beside it) is filed in North Eleuthera. So Spanish Wells = its "Harbour
Island" and "Spanish Wells"; Harbour Island = North Eleuthera's pieces east of 76.665°W and north of 25.48°N (Harbour Island,
Man Island and their cays); Eleuthera = the rest of the three Eleuthera districts.

Run from the repo root:  python tools/bs_islands.py
"""
import json
import pathlib

import geopandas as gpd
from shapely.geometry import mapping
from shapely.ops import unary_union

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = ROOT / "tools" / "downloads" / "bs"
ISLANDS = {"AB": ["Central Abaco", "North Abaco", "South Abaco", "Hope Town", "Moore's Island", "Grand Cay"], "AK": ["Acklins"],
           "AN": ["North Andros", "Central Andros", "South Andros", "Mangrove Cay"], "BY": ["Berry Islands"], "BI": ["Biminis"], "CI": ["Cat Island"],
           "CK": ["Crooked Island"], "EL": ["North Eleuthera", "Central Eleuthera", "South Eleuthera"], "EX": ["Exuma", "Black Point"],
           "GB": ["City of Freeport", "East Grand Bahama", "West Grand Bahama"], "IN": ["Inagua"], "LI": ["Long Island"], "MG": ["Mayaguana"],
           "NP": ["New Providence"], "RI": ["Ragged Island"], "RC": ["Rum Cay"], "SS": ["San Salvador"], "SW": ["Harbour Island", "Spanish Wells"]}


def main():
    g = gpd.read_file(D / "geoboundaries" / "BHS_ADM1.geojson")
    used = [n for v in ISLANDS.values() for n in v]
    assert sorted(used) == sorted(g.shapeName), set(g.shapeName) ^ set(used)
    geoms = {k: [] for k in ISLANDS}
    geoms["HI"] = []
    for _, r in g.iterrows():
        isl = next(k for k, v in ISLANDS.items() if r.shapeName in v)
        for piece in getattr(r.geometry, "geoms", [r.geometry]):
            c = piece.centroid
            hi = r.shapeName == "North Eleuthera" and c.x > -76.665 and c.y > 25.48
            geoms["HI" if hi else isl].append(piece)
    feats = [{"type": "Feature", "properties": {"code": k}, "geometry": mapping(unary_union(v).buffer(0))} for k, v in geoms.items()]
    (D / "islands.geojson").write_text(json.dumps({"type": "FeatureCollection", "features": feats}), encoding="utf8")
    km2 = gpd.GeoDataFrame.from_features(feats, crs=4326).to_crs("EPSG:6933").set_index("code").area / 1e6
    print("  islands.geojson:", {k: round(v, 1) for k, v in km2.items()})


if __name__ == "__main__":
    main()
