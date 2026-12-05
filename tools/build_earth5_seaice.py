"""Earth mode: sea ice for the Glaciers & ice layer, every month from November 1978 to now, both poles (the user,
2026-12-05: "in glaciers include sea ice" and "download enough data to see the yearly ice fluctuation from now and into
the past on a sliding scale").

Source: the NSIDC Sea Ice Index, version 4 (G02135): the monthly sea-ice extent polygons (where the ice covers at
least 15% of the sea, from passive-microwave satellites, at 25 km). Fetterer, F., Knowles, K., Meier, W. N., Savoie, M.
& Windnagel, A. K. Sea Ice Index (G02135). National Snow and Ice Data Center. https://doi.org/10.7265/N5K072F8. NSIDC
names no licence; its condition is that the data be cited (approved by the user, 2026-12-05, with the credit on the card).

    python tools/build_earth5_seaice.py [download] [build]

download: every monthly polygon zip into tools/downloads/earth5/seaice/ (about 1,150 files, 70 MB; skips what's there).
build:    data/earth/seaice/<year>.json, one a year: {"y": 2025, "N": [12 months], "S": [12]}, each month a
          MultiPolygon in lon/lat (simplified to about 20 km in the polar projection first, rounded to 0.1°, packed by tools/geopack.py), or null
          where there's no data (the satellite gap of December 1987 and January 1988, and months not yet out);
          data/earth/seaice/index.json: {"years": [first, last], "N": [[12 areas, million km²] a year], "S": [...]}, the
          extent's area each month (measured in an equal-area projection), for the card and the slider.
"""
import io, json, pathlib, sys, time, urllib.request, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "tools" / "downloads" / "earth5" / "seaice"
OUT = ROOT / "data" / "earth" / "seaice"
BASE = "https://noaadata.apps.nsidc.org/NOAA/G02135/{h}/monthly/shapefiles/shp_extent/{mm:02d}_{mon}/extent_{H}_{y}{mm:02d}_polygon_v4.0.zip"
MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
FIRST, LAST = 1978, 2026
TOL, MIN_AREA = 20000, 60000 * 60000  # simplified to 20 km; patches and holes under about 60 x 60 km left out
UA = {"User-Agent": "GaiaQuestBuild/1.0 (map quiz data build; offline geography app)"}


def download():
    SRC.mkdir(parents=True, exist_ok=True)
    got = miss = 0
    for y in range(FIRST, LAST + 1):
        for m in range(1, 13):
            for h, H in (("north", "N"), ("south", "S")):
                f = SRC / f"{H}_{y}{m:02d}.zip"
                if f.exists() or (SRC / f"{H}_{y}{m:02d}.none").exists(): continue
                url = BASE.format(h=h, H=H, y=y, mm=m, mon=MON[m - 1])
                for t in range(4):
                    try:
                        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r: f.write_bytes(r.read())
                        got += 1; break
                    except urllib.error.HTTPError as e:
                        if e.code == 404: (SRC / f"{H}_{y}{m:02d}.none").write_text("404"); miss += 1; break
                        time.sleep(5 * (t + 1))
                    except Exception:
                        time.sleep(5 * (t + 1))
                time.sleep(0.2)
        print(f"   {y}: {got} downloaded so far, {miss} not there")
    print(f"download: {got} files, {miss} months not there")


def build():
    import geopandas as gpd
    from pyproj import Transformer
    from shapely.geometry import Polygon
    sys.path.insert(0, str(ROOT / "tools")); from geopack import pack
    from shapely.ops import unary_union
    from shapely.validation import make_valid
    OUT.mkdir(parents=True, exist_ok=True)
    areas = {"N": [], "S": []}
    years = [y for y in range(FIRST, LAST + 1) if any(SRC.glob(f"?_{y}??.zip"))]
    for y in years:
        rec = {"y": y, "N": [None] * 12, "S": [None] * 12}
        for H in ("N", "S"):
            row = []
            for m in range(1, 13):
                f = SRC / f"{H}_{y}{m:02d}.zip"
                if not f.exists(): row.append(None); continue
                with zipfile.ZipFile(f) as z:
                    shp = next(n for n in z.namelist() if n.endswith(".shp"))
                    g = gpd.read_file(f"zip://{f.as_posix()}!{shp}")
                if g.empty: row.append(None); continue
                geom = unary_union([make_valid(x) for x in g.geometry if x is not None]).buffer(0)  # (a few months' polygons aren't valid as they come)
                # the area, in an equal-area projection (EASE-Grid 2.0, north or south)
                ea = gpd.GeoSeries([geom], crs=g.crs).to_crs(6931 if H == "N" else 6932).iloc[0]
                row.append(round(ea.area / 1e12, 2))
                # simplified in the polar projection (no trouble at the pole or 180°), then each vertex to lon/lat
                s = geom.simplify(TOL, preserve_topology=True)
                s = s.buffer(0)
                polys = [p for p in (s.geoms if s.geom_type == "MultiPolygon" else [s]) if p.area > MIN_AREA]
                tr = Transformer.from_crs(g.crs, 4326, always_xy=True)
                def ring(r):
                    xs, ys = zip(*r.coords)
                    lon, lat = tr.transform(xs, ys)
                    out = []
                    for a, b in zip(lon, lat):
                        pt = [round(a, 1), round(b, 1)]
                        if not out or out[-1] != pt: out.append(pt)
                    return out if len(out) >= 4 else None
                mp = []
                for p in polys:
                    rings = [ring(p.exterior)] + [ring(i) for i in p.interiors if Polygon(i).area > MIN_AREA]
                    rings = [r for r in rings if r]
                    if rings: mp.append(rings)
                rec[H][m - 1] = {"type": "MultiPolygon", "coordinates": mp} if mp else None
            areas[H].append(row)
        (OUT / f"{y}.json").write_text(json.dumps(pack(rec), separators=(",", ":")), encoding="utf8")
        print(f"   {y}: {(OUT / f'{y}.json').stat().st_size // 1024} KB; March N {areas['N'][-1][2]}, September N {areas['N'][-1][8]} million km²")
    (OUT / "index.json").write_text(json.dumps({"years": [years[0], years[-1]], **areas}, separators=(",", ":")), encoding="utf8")
    total = sum(f.stat().st_size for f in OUT.glob("*.json"))
    print(f"build: {len(years)} years, {total // 1024} KB in all")


if __name__ == "__main__":
    for w in sys.argv[1:] or ["download", "build"]:
        {"download": download, "build": build}[w]()
