"""Builds Earth mode's stage 3 data (jobs/geoscience.md) into data/earth/:

  quakes.json   the largest earthquakes since 1900: USGS's catalogue (ComCat, public domain), every one of M7 or more,
                plus a few famous smaller ones (earth3_facts.EXTRA_QUAKES); each with its depth, the plate boundary
                nearest it (PB2002, from data/earth/boundaries.json) or the plate it's inside, and a note for famous ones
  places.json   the geological wonders and the extremes (earth3_places.py), placed by Wikidata (CC0)
  craters.json  impact craters and airbursts (earth3_craters.CRATERS, placed by Wikidata), the fossil evidence for
                continental drift as rough areas (earth3_craters.FOSSILS), and famous fossil sites (FOSSIL_SITES)
  seafloor.png  the age of the ocean floor (Seton et al. 2020, EarthByte, CC BY 4.0; the 6-minute grid, GTS2012) as a
                greyscale image at 0.1 degrees (the grey level is the age), coloured by the app
  ranges.json   about 45 named mountain ranges from the GMBA Mountain Inventory v2 (Snethlage et al. 2022, CC BY 4.0),
                each the union of its basic units, simplified; with how it formed and its highest peak
                (earth3_facts.RANGES)

Downloads (tools/downloads/earth3/, git-ignored), fetched here if missing:
  usgs_m7.geojson     https://earthquake.usgs.gov/fdsnws/event/1/query (M7+, 1900 to now)
  usgs_extra_<n>.geojson   the famous smaller ones, by date and place
  gmba/GMBA_Inventory_v2.0_standard_basic.shp   https://data.earthenv.org/mountains/standard/ (unzipped)

  python tools/build_earth3.py
"""
import datetime
import json
import math
import pathlib
import subprocess
import sys
import urllib.parse
import urllib.request

import geopandas as gpd
import shapely
from shapely.geometry import Point, shape, mapping
from shapely.ops import unary_union, nearest_points
from pyproj import Geod

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import geopack  # noqa: E402
import earth3_facts as F  # noqa: E402
import earth3_places as PL  # noqa: E402
import earth3_craters as CR  # noqa: E402
from build_earth import d3_geom, label_point, area_km2, rnd  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "tools" / "downloads" / "earth3"
OUT = ROOT / "data" / "earth"
USGS = "https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson"
GEOD = Geod(ellps="WGS84")
GMBA = "https://data.earthenv.org/mountains/standard/GMBA_Inventory_v2.0_standard_basic.zip"


def fetch(url, path):
    if not path.exists():
        print("   fetching", path.name)
        subprocess.run(["curl", "-sSL", "--fail", "-o", str(path), url], check=True)  # (curl: Python's SSL fails on some sites here)
    return path


def write(name, obj):
    f = OUT / name
    f.write_text(geopack.dumps(rnd(obj), ensure_ascii=False, separators=(",", ":")), encoding="utf8")
    print(f"   {name}: {f.stat().st_size // 1024} KB")


def quakes():
    SRC.mkdir(parents=True, exist_ok=True)
    m7 = json.loads(fetch(f"{USGS}&starttime=1900-01-01&minmagnitude=7&orderby=time", SRC / "usgs_m7.geojson").read_text(encoding="utf8"))["features"]
    extra = []
    for i, (date, lat, lon, name) in enumerate(F.EXTRA_QUAKES):
        d = datetime.date.fromisoformat(date)
        url = (f"{USGS}&starttime={d - datetime.timedelta(days=1)}&endtime={d + datetime.timedelta(days=2)}&latitude={lat}&longitude={lon}"
               f"&maxradiuskm=150&minmagnitude=5.8&orderby=magnitude")
        fs = json.loads(fetch(url, SRC / f"usgs_extra_{i}.geojson").read_text(encoding="utf8"))["features"]
        if not fs:
            raise SystemExit("no USGS event for " + name)
        f = fs[0]; f["properties"]["title"] = name; extra.append(f)
    # the plate boundaries and plates (built by tools/build_earth.py)
    B = geopack.load(OUT / "boundaries.json"); P = geopack.load(OUT / "plates.json")
    bl = [(shape(b["geometry"]), b["properties"]) for b in B["features"]]
    pl = [(shape(p["geometry"]).buffer(0), p["properties"]["code"]) for p in P["features"]]
    btree = shapely.STRtree([g for g, _ in bl])
    rows, seen, used_notes = [], set(), set()
    for f in m7 + extra:
        if f["id"] in seen:
            continue
        seen.add(f["id"])
        p, (lon, lat, depth) = f["properties"], f["geometry"]["coordinates"]
        t = datetime.datetime.fromtimestamp(p["time"] / 1000, datetime.timezone.utc)
        pt = Point(lon, lat)
        # the plate boundary it's on: a subduction zone within 300 km (the big quakes there strike under the overriding
        # plate, up to 200 km or so from the trench), else the nearest boundary within 150 km; else inside a plate
        near = []
        for i in btree.query(pt.buffer(4)):
            g, bp = bl[i]; q = nearest_points(g, pt)[0]
            near.append((GEOD.inv(lon, lat, q.x, q.y)[2] / 1000, bp))
        sub = [n for n in near if n[1]["cls"] == "SUB" and n[0] < 300]
        best = min(sub, key=lambda n: n[0]) if sub else min(near, key=lambda n: n[0]) if near else None
        bi = [best[1]["plates"][0], best[1]["plates"][1], best[1]["cls"]] if best and (best[1]["cls"] == "SUB" and best[0] < 300 or best[0] < 150) else None
        inside = next((c for g2, c in pl if g2.contains(pt)), None)
        name = p.get("title") if f in extra else (p.get("place") or "")
        rows.append([round(p["mag"], 1), round(lon, 3), round(lat, 3), round(depth or 0), t.strftime("%Y-%m-%d"), name,
                     bi, inside, None, None])
    # the famous ones: their name and note, on the biggest quake that day
    for date, (fname, note) in F.QUAKES.items():
        day = [r for r in rows if r[4] == date]
        if not day:
            raise SystemExit("no quake on " + date)
        r = max(day, key=lambda r: r[0]); r[8], r[9] = fname, note; used_notes.add(date)
    rows.sort(key=lambda r: r[0])  # (small first: the big ones drawn on top)
    missing = [k for k in F.QUAKES if k not in used_notes]
    print(f"quakes: {len(rows)} (M7+ {len(m7)}, extra {len(extra)}); notes used {len(used_notes)}, unused: {missing}")
    for r in rows:
        if r[8]:
            print(f"   {r[0]} {r[4]} {r[5]} -> {r[8]}")
    write("quakes.json", {"cols": ["mag", "lon", "lat", "depth", "date", "place", "boundary", "plate", "name", "note"], "rows": rows,
                          "source": "USGS ComCat, M7+ since 1900 and famous smaller quakes"})


def ranges():
    shp = SRC / "gmba" / "GMBA_Inventory_v2.0_standard_basic.shp"
    if not shp.exists():
        z = fetch(GMBA, SRC / "gmba_basic.zip")
        subprocess.run(["unzip", "-o", "-q", str(z), "-d", str(SRC / "gmba")], check=True)
    g = gpd.read_file(shp)
    g["parts"] = g["Path"].fillna("").str.split(" > ")
    feats, taken = [], {}
    for r in F.RANGES:
        sel = g[g["parts"].apply(lambda ps: r["gmba"] in ps)]
        if not len(sel):
            raise SystemExit("not in GMBA: " + r["gmba"])
        for idx in sel.index:
            if idx in taken:
                print(f"   ! {r['name']} overlaps {taken[idx]}")
            taken[idx] = r["name"]
        geom = unary_union(list(sel.geometry.buffer(0)))
        area = area_km2(geom)
        # close the small gaps between its units (GMBA's units don't quite touch), so it reads as one range on the map
        geom = geom.buffer(0.12, quad_segs=3).buffer(-0.1, quad_segs=3)
        # simplify for the phone: about 4 km, then drop specks under 30 km²
        gs = geom.simplify(0.04, preserve_topology=True)
        polys = [x for x in (gs.geoms if hasattr(gs, "geoms") else [gs]) if area_km2(x) > 30 or x.area > 0.003]
        gs = unary_union(polys)
        countries = sorted({c.strip() for cs in sel["Countries"].dropna() for c in cs.split(",") if c.strip()})
        feats.append({"type": "Feature", "geometry": d3_geom(gs), "properties": dict(
            name=r["name"], kind=r["kind"], peak=r["peak"], height=r["height"], age=r["age"], how=r["how"], fact=r["fact"],
            area=round(area, -2), countries=countries, label=label_point(gs), wiki=sel.iloc[0]["WikiDataUR"] if len(sel) == 1 else None)})
        print(f"   {r['name']}: {len(sel)} units, {int(area):,} km², {len(countries)} countries")
    feats.sort(key=lambda f: -f["properties"]["area"])  # (big first: small ones drawn on top, and tapped first)
    write("ranges.json", {"type": "FeatureCollection", "features": feats})


def wikidata(titles):
    """Each English Wikipedia title's Wikidata coordinates [lon, lat] (P625), cached in tools/downloads/earth3/."""
    cache = SRC / "wikidata_places.json"
    have = json.loads(cache.read_text(encoding="utf8")) if cache.exists() else {}
    want = [t for t in titles if t not in have]
    for i in range(0, len(want), 40):
        chunk = want[i:i + 40]
        url = ("https://www.wikidata.org/w/api.php?action=wbgetentities&sites=enwiki&props=claims|sitelinks&sitefilter=enwiki"
               "&redirects=yes&format=json&titles=" + urllib.parse.quote("|".join(chunk)))
        out = subprocess.run(["curl", "-sSL", "--fail", "-A", "GaiaQuestBuild/1.0 (map quiz data build)", url], check=True, capture_output=True).stdout
        ents = json.loads(out).get("entities", {})
        found = {}
        for q, e in ents.items():
            title = ((e.get("sitelinks") or {}).get("enwiki") or {}).get("title")
            c = (e.get("claims") or {}).get("P625")
            ll = None
            if c:
                v = c[0]["mainsnak"].get("datavalue", {}).get("value")
                if v:
                    ll = [round(v["longitude"], 4), round(v["latitude"], 4)]
            if title:
                found[title] = {"q": q, "ll": ll}
        for t in chunk:  # (a redirected title comes back under its target's name)
            have[t] = found.get(t) or next((v for k, v in found.items() if k.replace("_", " ").lower() == t.lower()), None) or {"q": None, "ll": None}
        cache.write_text(json.dumps(have, ensure_ascii=False, indent=1), encoding="utf8")
    return have


def places():
    allp = PL.WONDERS + PL.EXTREMES
    wd = wikidata([p["wiki"] for p in allp])
    for p in allp:
        w = wd.get(p["wiki"]) or {}
        mine = p["ll"]
        if w.get("ll"):
            km = GEOD.inv(mine[0], mine[1], w["ll"][0], w["ll"][1])[2] / 1000
            if km > 80:
                print(f"   ! {p['name']}: Wikidata {w['ll']} is {km:.0f} km from {mine}: kept mine")
            else:
                p["ll"] = w["ll"]
        else:
            print(f"   - {p['name']}: no Wikidata position ({w.get('q')}); mine")
        p["q"] = w.get("q")
    keep = lambda d, ks: {k: d[k] for k in ks if d.get(k) is not None}
    out = {"wonders": [keep(p, ["name", "kind", "country", "ll", "how", "fact", "age"]) for p in PL.WONDERS],
           "extremes": [keep(p, ["name", "record", "group", "ll", "value", "note", "country"]) for p in PL.EXTREMES]}
    print(f"places: {len(out['wonders'])} wonders, {len(out['extremes'])} extremes")
    write("places.json", out)


def craters():
    wd = wikidata([c["wiki"] for c in CR.CRATERS + CR.FOSSIL_SITES])
    rows = []
    for c in CR.CRATERS:
        w = wd.get(c["wiki"]) or {}; ll = c["ll"]
        if w.get("ll"):
            km = GEOD.inv(ll[0], ll[1], w["ll"][0], w["ll"][1])[2] / 1000
            if km > 60:
                print(f"   ! {c['name']}: Wikidata {w['ll']} is {km:.0f} km from {ll}: kept mine")
            else:
                ll = w["ll"]
        else:
            print(f"   - {c['name']}: no Wikidata position; mine")
        rows.append({k: v for k, v in dict(name=c["name"], country=c["country"], ll=ll, d=c["diameter"], age=c["age"], note=c["note"], kind=c["kind"]).items() if v})
    rows.sort(key=lambda r: -r.get("d", 0))  # (big first: the small ones drawn on top)
    feats = []
    for f in CR.FOSSILS:
        polys = []
        for lon, lat, rx, ry in f["areas"]:
            ring = [[lon + rx * math.cos(a), lat + ry * math.sin(a)]
                    for a in [2 * math.pi * i / 36 for i in range(36)]]
            ring.append(ring[0])
            polys.append(shapely.Polygon(ring))
        g = unary_union(polys)
        feats.append({"type": "Feature", "geometry": d3_geom(g), "properties": {k: f[k] for k in ("id", "name", "what", "age", "note")}
                      | {"labels": [[a[0], a[1]] for a in f["areas"]]}})
    sites = []
    for s in CR.FOSSIL_SITES:
        w = wd.get(s["wiki"]) or {}; ll = s["ll"]
        if w.get("ll"):
            km = GEOD.inv(ll[0], ll[1], w["ll"][0], w["ll"][1])[2] / 1000
            if km > 60:
                print(f"   ! {s['name']}: Wikidata {w['ll']} is {km:.0f} km from {ll}: kept mine")
            else:
                ll = w["ll"]
        else:
            print(f"   - {s['name']}: no Wikidata position; mine")
        sites.append(dict(name=s["name"], country=s["country"], ll=ll, age=s["age"], found=s["found"], note=s["note"]))
    print(f"craters: {len(rows)}; fossils: {len(feats)}; fossil sites: {len(sites)}")
    write("craters.json", {"craters": rows, "fossils": {"type": "FeatureCollection", "features": feats}, "sites": sites})


AGE_URL = "https://www.earthbyte.org/webdav/ftp/earthbyte/agegrid/2020/Grids/age.2020.1.GTS2012.6m.xyz"


def seafloor():
    """data/earth/seafloor.png: the age of the ocean floor at 0.1 degrees, 3600 x 1800, north at the top, from 180°W; each
    pixel's grey level is the ocean floor's age in million years (0-200, 200 meaning 200 or more); where there's no ocean
    floor (the continental shelves, and the land, which the app cuts out), 201 + the index in earth3_craters.OROGENS of
    the last mountain-building event that shaped the continental crust there (Hasterok et al. 2022); 255 where neither
    is known. The app colours it as it draws (red, new, to blue, old, then deeper blues for the continents' old crust)."""
    import numpy as np
    import pandas as pd
    from PIL import Image
    (SRC / "age").mkdir(parents=True, exist_ok=True)
    xyz = fetch(AGE_URL, SRC / "age" / "age6m.xyz")
    df = pd.read_csv(xyz, sep=r"\s+", header=None, names=["x", "y", "z"], dtype={"x": "float32", "y": "float32", "z": "float32"})
    nx, ny = 3601, 1801
    z = df["z"].to_numpy().reshape(ny, nx)  # (north to south: the file starts at 90°N)
    print(f"   grid {z.shape}, ages {np.nanmin(z):.1f}-{np.nanmax(z):.1f} Myr, oceanic crust {np.isfinite(z).mean():.0%} of the grid")
    c = z[:1800, :3600]  # (every 0.1 degree, from 90°N and 180°W)
    img = np.where(np.isfinite(c), np.clip(np.round(c), 0, 200), 255).astype("uint8")  # (ocean floor: 0-200 Myr; 200 means 200+)
    # the continental crust where there's no ocean floor age (the continental shelves; land too, cut out by the app):
    # Hasterok et al. (2022)'s geological provinces (GPL-3.0), each one's last mountain-building event as a code, 201 + its
    # index in CR.OROGENS; 255 where no province (or one with no event) covers it
    from PIL import ImageDraw
    prov = SRC / "crust" / "global_tectonics-main" / "plates&provinces" / "shp" / "global_gprv.shp"
    if not prov.exists():
        z2 = fetch("https://github.com/dhasterok/global_tectonics/archive/refs/heads/main.zip", SRC / "crust" / "global_tectonics.zip")
        subprocess.run(["unzip", "-o", "-q", str(z2), "-d", str(SRC / "crust")], check=True)
    g = gpd.read_file(prov)
    codes = {name: 201 + i for i, (name, *_rest) in enumerate(CR.OROGENS)}
    cm = Image.new("L", (3600, 1800), 255); dr = ImageDraw.Draw(cm)
    g = g.assign(a=g.geometry.area).sort_values("a", ascending=False)  # (big first: provinces inside others drawn over them)
    xy = lambda ring: [((x + 180) * 10, (90 - y) * 10) for x, y in ring.coords]
    missing = set()
    for r in g.itertuples():
        code = codes.get(r.lastorogen)
        if code is None:
            missing.add(r.lastorogen); continue
        for poly in (r.geometry.geoms if hasattr(r.geometry, "geoms") else [r.geometry]):
            dr.polygon(xy(poly.exterior), fill=code)
            for h in poly.interiors:
                dr.polygon(xy(h), fill=255)
    print("   provinces with no dated event:", sorted(str(m) for m in missing))
    cmap = np.array(cm)
    img = np.where(img == 255, cmap, img).astype("uint8")
    print(f"   continental crust with an age: {((img > 200) & (img < 255)).mean():.0%} of the grid (land included); unknown {(img == 255).mean():.0%}")
    out = OUT / "seafloor.png"
    Image.fromarray(img, "L").save(out, optimize=True)
    old = OUT / "seafloor.json"
    if old.exists():
        old.unlink()
    print(f"   seafloor.png: {out.stat().st_size // 1024} KB")

if __name__ == "__main__":
    which = sys.argv[1:] or ["quakes", "ranges", "places", "craters", "seafloor"]
    for w in which:
        globals()[w]()
