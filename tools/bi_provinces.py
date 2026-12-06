"""Burundi's 5 provinces of the 2025 reform as one file for tools/build_country.py (tools/downloads/bi/provinces5.geojson).

No source draws them yet. They're dissolved from geoBoundaries' 119 communes of before 2025 (geoboundaries/BDI_ADM2.geojson,
CC BY 4.0), by the old provinces they made up ("Provinces of Burundi": Buhumuza = Cankuzo, Muyinga, Ruyigi; Bujumbura =
Bubanza, Bujumbura Mairie, Bujumbura Rural, Cibitoke, and Rumonge's Bugarama and Muhuta; Burunga = Bururi, Makamba, Rutana,
and Rumonge's Burambi, Buyengero and Rumonge; Butanyerera = Kayanza, Kirundo, Ngozi; Gitega = Gitega, Karuzi, Mwaro and
Muramvya). Approximate where the law moved pieces smaller than a commune, which no source draws: Muramvya's zone of
Ryarusera (to Bujumbura) and Bukeye's zone of Busangana (to Butanyerera) stay in Gitega, and Ryansoro's zone of Mahwa (to
Burunga) stays in Gitega.

Run from the repo root:  python tools/bi_provinces.py
"""
import json
import pathlib

import geopandas as gpd
from shapely.geometry import mapping
from shapely.ops import unary_union

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = ROOT / "tools" / "downloads" / "bi"
OLD = {"Buhumuza": ["Cankuzo", "Muyinga", "Ruyigi"], "Bujumbura": ["Bubanza", "Bujumbura Mairie", "Bujumbura Rural", "Cibitoke"],
       "Burunga": ["Bururi", "Makamba", "Rutana"], "Butanyerera": ["Kayanza", "Kirundo", "Ngozi"], "Gitega": ["Gitega", "Karuzi", "Mwaro", "Muramvya"]}
RUMONGE = {"Bugarama": "Bujumbura", "Muhuta": "Bujumbura", "Burambi": "Burunga", "Buyengero": "Burunga", "Rumonge": "Burunga"}


def main():
    prov = gpd.read_file(D / "geoboundaries" / "BDI_ADM1.geojson")
    com = gpd.read_file(D / "geoboundaries" / "BDI_ADM2.geojson")
    pts = com.geometry.representative_point()
    old_of = {}
    for i, p in pts.items():
        hit = prov[prov.geometry.contains(p)]
        old_of[i] = hit.shapeName.iloc[0] if len(hit) else None
    new_of_old = {o: n for n, olds in OLD.items() for o in olds}
    groups = {n: [] for n in OLD}
    unplaced = []
    for i, r in com.iterrows():
        old = old_of[i]
        new = RUMONGE.get(r.shapeName) if old and "Rumonge" in old else next((new_of_old[o] for o in new_of_old if old and o.lower() in old.lower()), None)
        (groups[new] if new else unplaced).append(r.geometry if new else (r.shapeName, old))
    assert not unplaced, unplaced
    feats = [{"type": "Feature", "properties": {"name": n}, "geometry": mapping(unary_union(gs).buffer(0))} for n, gs in groups.items()]
    (D / "provinces5.geojson").write_text(json.dumps({"type": "FeatureCollection", "features": feats}), encoding="utf8")
    km2 = gpd.GeoDataFrame.from_features(feats, crs=4326).to_crs("ESRI:54009").set_index("name").area / 1e6
    print("  provinces5.geojson:", {n: round(a) for n, a in km2.items()}, "(old provinces seen:", sorted(set(old_of.values())), ")")


if __name__ == "__main__":
    main()
