"""Builds Earth mode's stage 4 data (jobs/geoscience.md, jobs/STAGE4_OVERNIGHT.md) into data/earth/:

  climate.png   the Köppen-Geiger climate zones, 1991-2020 (Beck et al. 2023, Scientific Data 10, 724; CC BY 4.0), at
                0.1 degrees, 3600 x 1800, north at the top, from 180°W: each pixel's grey level is the zone's number
                (1-30, as in the dataset's legend.txt: 1 Af ... 30 EF), 0 for the sea. The app colours and names them.

  rivers.json   Natural Earth's rivers and lake centrelines (1:10m, public domain), scale ranks 0-8, each river's pieces
                joined under its English name, simplified; with its rank (for thinning) and, for the great rivers, the
                facts in earth4_facts.RIVERS

Downloads go to tools/downloads/earth4/ (git-ignored), fetched if missing. Needs rasterio (pip install rasterio).
  python tools/build_earth4.py [climate ...]
"""
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "tools" / "downloads" / "earth4"
OUT = ROOT / "data" / "earth"
KOPPEN = "https://ndownloader.figshare.com/files/61012822"  # koppen_geiger_tif.zip (figshare 21789074, CC BY 4.0)


def fetch(url, path):
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        print("   fetching", path.name)
        subprocess.run(["curl", "-sSL", "--fail", "-o", str(path), url], check=True)
    return path


def rivers():
    import json
    sys.path.insert(0, str(ROOT / "tools"))
    import geopack
    import earth4_facts as F
    from build_earth import rnd
    from shapely.geometry import shape, mapping
    from shapely.ops import unary_union, linemerge
    src = fetch("https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_rivers_lake_centerlines.geojson",
                SRC / "hydro" / "ne_10m_rivers_lake_centerlines.geojson")
    fs = json.loads(src.read_text(encoding="utf8"))["features"]
    groups = {}
    for f in fs:
        p = f["properties"]
        if p["scalerank"] > 8 or not f["geometry"]:
            continue
        name = (p.get("name_en") or p.get("name") or "").strip()
        key = name or f"#{p.get('rivernum')}"
        g = groups.setdefault(key, {"name": name, "rank": 99, "geoms": []})
        g["rank"] = min(g["rank"], int(p["scalerank"])); g["geoms"].append(shape(f["geometry"]))
    feats, found = [], set()
    for key, g in groups.items():
        geom = linemerge(unary_union(g["geoms"])) if len(g["geoms"]) > 1 else g["geoms"][0]
        geom = geom.simplify(0.01 if g["rank"] <= 4 else 0.02, preserve_topology=False)
        if geom.is_empty:
            continue
        props = {"name": g["name"], "rank": g["rank"]}
        fact = F.RIVERS.get(g["name"])
        if fact:
            props.update(fact); found.add(g["name"])
        feats.append({"type": "Feature", "geometry": mapping(geom), "properties": props})
    feats.sort(key=lambda f: -f["properties"]["rank"])  # (small first: the great rivers drawn on top)
    missing = [k for k in F.RIVERS if k not in found]
    out = OUT / "rivers.json"
    out.write_text(geopack.dumps(rnd({"type": "FeatureCollection", "features": feats}), ensure_ascii=False, separators=(",", ":")), encoding="utf8")
    print(f"   rivers.json: {out.stat().st_size // 1024} KB, {len(feats)} rivers; facts for {len(found)}; not found: {missing}")


def climate():
    import numpy as np
    import rasterio
    from PIL import Image
    tif = SRC / "koppen" / "1991_2020" / "koppen_geiger_0p1.tif"
    if not tif.exists():
        z = fetch(KOPPEN, SRC / "koppen" / "koppen_geiger_tif.zip")
        subprocess.run(["unzip", "-o", "-q", str(z), "-d", str(SRC / "koppen")], check=True)
    with rasterio.open(tif) as r:
        a = r.read(1)
        assert (r.width, r.height) == (3600, 1800) and abs(r.bounds.left + 180) < 1e-6 and abs(r.bounds.top - 90) < 1e-6
    a = np.where((a >= 1) & (a <= 30), a, 0).astype("uint8")
    out = OUT / "climate.png"
    Image.fromarray(a, "L").save(out, optimize=True)
    print(f"   climate.png: {out.stat().st_size // 1024} KB; land with a zone {(a > 0).mean():.0%} of the grid")


if __name__ == "__main__":
    for w in sys.argv[1:] or ["climate", "rivers"]:
        globals()[w]()
