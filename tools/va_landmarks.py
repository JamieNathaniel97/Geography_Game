"""Vatican City's landmark parts as one file for tools/build_country.py (tools/downloads/va/osm/parts.geojson).

Vatican City has no divisions, so its map's parts are its main places (decided by the user 2026-12-04), from OpenStreetMap's
outlines (ODbL): osm/landmarks.geojson (tools/fetch_osm_landmarks.py) for the buildings and spaces, and the state boundary,
relation 36989 (osm/boundary_36989.osm, from the OpenStreetMap API; Natural Earth's is a 1.2 ha placeholder). Each landmark
is dissolved from its OpenStreetMap pieces; whatever of the state is left is "the Vatican Gardens and grounds" (the gardens
cover about half of it), so the whole state is tappable. Overlaps (the Sistine Chapel inside the Apostolic Palace's
outline) are carved by the builder (CARVE).

Run from the repo root:  python tools/va_landmarks.py
"""
import json
import pathlib
import xml.etree.ElementTree as ET

import geopandas as gpd
from shapely.geometry import LineString, mapping
from shapely.ops import polygonize, unary_union

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = ROOT / "tools" / "downloads" / "va" / "osm"
PARTS = {  # code: the OpenStreetMap names dissolved into it
    "SPB": ["Basilica di San Pietro", "Cupola di San Pietro"],
    "SPS": ["Piazza San Pietro", "Colonnato del Bernini", "Sagrato della Basilica", "Obelisco Vaticano"],
    "APA": ["Palatium Apostolicum"],
    "SIS": ["Cappella Sistina"],
    "MUS": ["Musei Vaticani", "Pinacoteca Vaticana", "Cortile del Belvedere"],
    "GOV": ["Palazzo del Governatorato"],
    "CPI": ["Casina di Pio IV"],
    "STA": ["Stazione di Città del Vaticano"],
    "ETH": ["Collegio Etiopico"],
}


def boundary():
    root = ET.parse(D / "boundary_36989.osm").getroot()
    nodes = {n.get("id"): (float(n.get("lon")), float(n.get("lat"))) for n in root.iter("node")}
    rel = next(r for r in root.iter("relation") if r.get("id") == "36989")
    outer = {m.get("ref") for m in rel.iter("member") if m.get("type") == "way" and m.get("role") in ("outer", "")}
    lines = [LineString([nodes[nd.get("ref")] for nd in w.iter("nd")]) for w in root.iter("way") if w.get("id") in outer]
    return unary_union(list(polygonize(unary_union(lines))))


def main():
    state = boundary()
    lm = gpd.read_file(D / "landmarks.geojson")
    names = {n for v in PARTS.values() for n in v}
    assert names <= set(lm["name"]), names - set(lm["name"])
    geoms = {k: unary_union(list(lm[lm["name"].isin(v)].geometry)).intersection(state) for k, v in PARTS.items()}
    geoms["GAR"] = state.difference(unary_union(list(geoms.values())))
    feats = [{"type": "Feature", "properties": {"code": k}, "geometry": mapping(g.buffer(0))} for k, g in geoms.items()]
    (D / "parts.geojson").write_text(json.dumps({"type": "FeatureCollection", "features": feats}), encoding="utf8")
    ha = gpd.GeoDataFrame.from_features(feats, crs=4326).to_crs("EPSG:6933").set_index("code").area / 1e4
    print("  parts.geojson:", {k: round(v, 2) for k, v in ha.items()}, "ha; the state:",
          round(gpd.GeoSeries([state], crs=4326).to_crs("EPSG:6933").area.iloc[0] / 1e4, 1), "ha")


if __name__ == "__main__":
    main()
