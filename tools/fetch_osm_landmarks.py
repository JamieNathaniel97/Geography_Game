"""Vatican City's landmark map (jobs/overnight_v29.md: no divisions, so the parts are its main buildings and spaces):
the named buildings, squares, gardens and museums inside the city-state, from OpenStreetMap (ODbL: "© OpenStreetMap
contributors"), as polygons with their tags, for the build to pick about ten.

    python tools/fetch_osm_landmarks.py      writes tools/downloads/va/osm/landmarks.geojson
"""
import json, pathlib, time, urllib.parse, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "tools" / "downloads" / "va" / "osm"
API = "https://overpass-api.de/api/interpreter"
UA = {"User-Agent": "GaiaQuestBuild/1.0 (map quiz data build; offline geography app)"}
Q = """[out:json][timeout:300];
area["ISO3166-1"="VA"]["admin_level"="2"]->.a;
( way(area.a)["name"]["building"]; way(area.a)["name"]["leisure"~"garden|park"]; way(area.a)["name"]["place"="square"];
  way(area.a)["name"]["tourism"~"museum|attraction"]; way(area.a)["name"]["amenity"="place_of_worship"];
  relation(area.a)["name"]["building"]; relation(area.a)["name"]["leisure"~"garden|park"]; relation(area.a)["name"]["tourism"~"museum|attraction"];
  relation(area.a)["name"]["place"="square"]; relation(area.a)["name"]["amenity"="place_of_worship"]; );
out geom;"""


def main():
    from shapely.geometry import LineString, Polygon, mapping
    from shapely.ops import polygonize, unary_union
    for a in range(4):
        try:
            raw = json.loads(urllib.request.urlopen(urllib.request.Request(API, data=urllib.parse.urlencode({"data": Q}).encode(), headers=UA), timeout=400).read())
            break
        except Exception as e:
            print("   retry", str(e)[:80]); time.sleep(60 * (a + 1))
    else:
        raise SystemExit("gave up")
    feats = []
    for el in raw["elements"]:
        t = el.get("tags", {})
        if el["type"] == "way":
            pts = [(p["lon"], p["lat"]) for p in el.get("geometry", [])]
            if len(pts) < 4 or pts[0] != pts[-1]: continue
            g = Polygon(pts)
        else:
            lines = [LineString([(p["lon"], p["lat"]) for p in m["geometry"]]) for m in el.get("members", [])
                     if m["type"] == "way" and m.get("role") in ("outer", "") and len(m.get("geometry", [])) > 1]
            polys = list(polygonize(unary_union(lines))) if lines else []
            if not polys: continue
            g = unary_union(polys)
        keep = {k: t.get(k) for k in ("name", "name:en", "name:it", "building", "leisure", "place", "tourism", "amenity", "wikidata", "wikipedia")}
        feats.append({"type": "Feature", "geometry": mapping(g), "properties": keep | {"osm": f"{el['type']}/{el['id']}", "area_m2": round(g.area * 111320 * 111320 * 0.745)}})
    OUT.mkdir(parents=True, exist_ok=True)
    feats.sort(key=lambda f: -f["properties"]["area_m2"])
    (OUT / "landmarks.geojson").write_text(json.dumps({"type": "FeatureCollection", "features": feats}, ensure_ascii=False), encoding="utf8")
    print(f"landmarks: {len(feats)}:", ", ".join((f["properties"].get("name:en") or f["properties"]["name"]) for f in feats[:25]))


if __name__ == "__main__":
    main()
