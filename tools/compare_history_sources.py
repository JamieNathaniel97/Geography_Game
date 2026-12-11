"""Render the history map sources side by side for a few test views (evening run E4), and measure sizes."""
import json, sys, hashlib, pathlib, gzip
import geopandas as gpd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from shapely.geometry import box

DL = pathlib.Path(sys.argv[1])  # tools/downloads
OUT = pathlib.Path(sys.argv[2])
H = DL / "hist2"
land = gpd.read_file(DL / "ne10" / "ne_10m_admin_0_countries.geojson")[["geometry"]]

print("loading", flush=True)
clio = gpd.read_file(H / "cliopatria.geojson")
clio = clio[clio.Type == "POLITY"]
csh = gpd.read_file(H / "CShapes-2.0.geojson")

VIEWS = [  # (title, year, basemaps snapshot, bbox lon0 lat0 lon1 lat1)
    ("World, 117 (Rome at its largest)", 117, "world_100", (-20, -5, 150, 65)),
    ("Asia, 1250 (the Mongols)", 1250, "world_1279", (20, 0, 150, 65)),
    ("Americas, 1500", 1500, "world_1500", (-130, -56, -30, 50)),
    ("Europe, 1648 (Peace of Westphalia)", 1648, "world_1650", (-12, 34, 42, 62)),
    ("Africa, 1914", 1914, "world_1914", (-20, -36, 55, 38)),
]


def colour(name):
    h = hashlib.md5(str(name).encode()).digest()
    return (0.35 + h[0] / 400, 0.35 + h[1] / 400, 0.35 + h[2] / 400)


def draw(ax, gdf, namecol, bb, title):
    b = box(*bb)
    land.clip(b).plot(ax=ax, color="#e9e2cf", edgecolor="#cbbf9e", linewidth=0.2)
    g = gdf[gdf.intersects(b)].copy()
    g["geometry"] = g.geometry.buffer(0).clip(b)
    for _, r in g.iterrows():
        gpd.GeoSeries([r.geometry]).plot(ax=ax, color=colour(r[namecol]), edgecolor="#333", linewidth=0.3, alpha=0.85)
    big = g.assign(a=g.geometry.area).sort_values("a", ascending=False).head(14)
    for _, r in big.iterrows():
        if r.geometry.is_empty:
            continue
        p = r.geometry.representative_point()
        ax.text(p.x, p.y, str(r[namecol])[:28], fontsize=5.5, ha="center", va="center",
                bbox=dict(boxstyle="round,pad=0.1", fc="white", ec="none", alpha=0.6))
    ax.set_xlim(bb[0], bb[2]); ax.set_ylim(bb[1], bb[3]); ax.set_aspect(1.25 if bb[3] > 40 else 1)
    ax.set_title(f"{title}  ({len(g)} shapes)", fontsize=8); ax.set_xticks([]); ax.set_yticks([])


rows = []
for i, (title, y, snap, bb) in enumerate(VIEWS):
    n = 3 if y == 1914 else 2
    fig, axes = plt.subplots(1, n, figsize=(6 * n, 5), dpi=110)
    c = clio[(clio.FromYear <= y) & (clio.ToYear >= y)]
    draw(axes[0], c, "Name", bb, f"Cliopatria, {y}")
    bm = gpd.read_file(H / "basemaps" / f"{snap}.geojson")
    bm = bm[bm.geometry.notna()]
    nm = "NAME" if "NAME" in bm.columns else bm.columns[0]
    draw(axes[1], bm, nm, bb, f"historical-basemaps, {snap.replace('world_', '').replace('bc', '-')}")
    if n == 3:
        cs = csh[(csh.gwsyear <= y) & (csh.gweyear >= y)]
        draw(axes[2], cs, "cntry_name", bb, f"CShapes 2.0, {y} (non-commercial)")
    fig.suptitle(title, fontsize=10); fig.tight_layout()
    f = OUT / f"cmp{i}.png"; fig.savefig(f); plt.close(fig)
    print("wrote", f, flush=True)

# sizes: whole Cliopatria simplified to ~2 km (0.02 deg), rounded to 0.01 deg, gzip'd per 500-year era
from shapely import simplify, set_precision
eras = [(-3400, -1001), (-1000, -1), (0, 499), (500, 999), (1000, 1499), (1500, 1799), (1800, 1899), (1900, 1999), (2000, 2024)]
tot = 0; totz = 0
sizes = []
for a, b in eras:
    e = clio[(clio.ToYear >= a) & (clio.FromYear <= b)]
    geo = [set_precision(simplify(g, 0.02), 0.01) for g in e.geometry]
    feats = [{"n": n, "f": int(f), "t": int(t), "g": json.loads(gpd.GeoSeries([g]).to_json())["features"][0]["geometry"]}
             for n, f, t, g in zip(e.Name, e.FromYear, e.ToYear, geo) if not g.is_empty]
    s = json.dumps(feats, separators=(",", ":")).encode()
    z = len(gzip.compress(s))
    tot += len(s); totz += z
    sizes.append((a, b, len(e), len(s), z))
    print(a, b, len(e), round(len(s) / 1e6, 2), "MB", round(z / 1e6, 2), "MB gz", flush=True)
print("total", round(tot / 1e6, 1), "MB", round(totz / 1e6, 1), "MB gz")
json.dump(sizes, open(OUT / "sizes.json", "w"))
