"""Earth mode, Rewind to Pangea (its own screen; jobs/geoscience.md stage 5, decided with the user 2026-12-06): the data for
the continents' drift over the last 230 million years, from the Müller et al. (2016) plate model (EarthByte, CC BY 4.0;
Müller, R.D. et al., Ocean basin evolution and global-scale plate reorganization events since Pangea breakup, Annual
Review of Earth and Planetary Sciences 44, 2016):

  data/earth/pangea.json   (coordinates packed by tools/geopack.py)
    steps    the times, in millions of years ago (0 to 230, every 2.5)
    rot      for each plate: the index of its sequence in `seqs`: its rotation from today to each step, a unit quaternion
             [w, x, y, z] as whole numbers (x qscale, 10,000; null where the model has none), each sequence stored once. The app blends between steps (slerp), so the phone never runs the model.
    land     today's land (Natural Earth 1:10m, the countries joined) cut by the model's present-day static plate polygons:
             each piece has its plate `p` and the age its crust appears `a` (FROMAGE: Iceland's is young), so it rides its
             own plate and shows only once it exists
    shelf    the same for the shallow seas round the land, down to 200 m (NOAA ETOPO 2022): the continental shelves, drawn
             pale round the land
    crust    the model's continental crust (its static polygons of type ClosedContinentalBoundary): the land, the shelves and
             the stretched margins between them, which filled the gaps between today's coastlines while the continents were
             joined; the app paints it as land through Pangaea's time and fades it to sea as the oceans open
    fossils  the Fossils layer's four Permian and Triassic fossil areas (Mesosaurus, Glossopteris, Lystrosaurus, Cynognathus),
             cut the same way, so they line up as the continents close
    labels   continent and ocean names, each a present-day point carried by a plate, shown over a span of time

The plate rotations: tools/build_earth5.py's reader (the model's finite rotations, slerped between their times and
composed down to plate 000).

Run from the repo root (the downloads are in tools/downloads/earth5/muller2016/):  python tools/build_pangea.py
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import geopack  # noqa: E402
from build_earth5 import read_rot, make_total  # noqa: E402

SRC = ROOT / "tools" / "downloads" / "earth5" / "muller2016"
STEPS = [round(i * 2.5, 1) for i in range(93)]  # 0 to 230
SHELF = -200  # metres: the shelves' edge

# continent and ocean names: [name, kind, present-day lon, lat, the plate that carries it, shown from, to (Ma)]
LABELS = [
    ["Pangaea", "supercontinent", 15, 5, 701, 230, 185],
    ["Panthalassa", "ocean", -150, 0, 0, 230, 160],
    ["Tethys Ocean", "ocean", 62, 15, 301, 230, 45],
    ["Laurasia", "continent", 45, 55, 301, 185, 95],
    ["Gondwana", "continent", 20, -15, 701, 185, 120],
    ["North America", "continent", -100, 45, 101, 95, 0],
    ["South America", "continent", -60, -12, 201, 115, 0],
    ["Africa", "continent", 20, 5, 701, 115, 0],
    ["Eurasia", "continent", 80, 55, 301, 95, 0],
    ["India", "continent", 78, 20, 501, 125, 0],
    ["Australia", "continent", 134, -25, 801, 85, 0],
    ["Antarctica", "continent", 30, -80, 802, 85, 0],
    ["Atlantic Ocean", "ocean", -35, 10, 0, 120, 0],
    ["Indian Ocean", "ocean", 75, -25, 0, 80, 0],
    ["Pacific Ocean", "ocean", -150, 0, 0, 160, 0],
]


def rnd(g, nd):
    def r(c):
        return [round(c[0], nd), round(c[1], nd)] if isinstance(c[0], (int, float)) else [r(x) for x in c]
    m = g.__geo_interface__
    return {"type": m["type"], "coordinates": r(json.loads(json.dumps(m["coordinates"])))}


def polys(g):
    from shapely.geometry import MultiPolygon, Polygon
    if g.is_empty:
        return []
    if isinstance(g, Polygon):
        return [g]
    if isinstance(g, MultiPolygon):
        return list(g.geoms)
    return [p for p in getattr(g, "geoms", []) if isinstance(p, Polygon)]


def cut(geom, static, tree, tol, min_area):
    """geom cut by the static plate polygons: [(plate, fromage, piece)]."""
    from shapely.geometry import MultiPolygon
    out = []
    for i in tree.query(geom):
        sp = static.geometry.iloc[i]
        if not sp.intersects(geom):
            continue
        piece = sp.intersection(geom)
        ps = [p.simplify(tol, preserve_topology=True) for p in polys(piece) if p.area >= min_area]
        ps = [p for p in ps if p.is_valid and not p.is_empty and p.area >= min_area]
        ps = [c for p in ps for c in split(p, min_area)]
        if ps:
            out.append((int(static.PLATEID1.iloc[i]), float(static.FROMAGE.iloc[i]), MultiPolygon(ps) if len(ps) > 1 else ps[0]))
    return out


GRID = 20  # degrees


def split(p, min_area):
    """a big polygon cut into GRID-degree cells, so the app can skip the cells on the globe's far side and draw those on the
    near side without clipping (only the cells across the globe's edge need it)"""
    from shapely.geometry import box
    x0, y0, x1, y1 = p.bounds
    if x1 - x0 <= GRID and y1 - y0 <= GRID:
        return [p]
    out = []
    for gx in range(int(x0 // GRID) * GRID, int(x1) + GRID, GRID):
        for gy in range(int(y0 // GRID) * GRID, int(y1) + GRID, GRID):
            out += [q for q in polys(p.intersection(box(gx, gy, gx + GRID, gy + GRID))) if q.area >= min_area * 0.25]
    return out


def land_geom():
    import geopandas as gpd
    import shapely
    from shapely.ops import unary_union
    a0 = gpd.read_file(ROOT / "tools" / "downloads" / "ne10" / "ne_10m_admin_0_countries.geojson")
    g = unary_union([shapely.make_valid(x) for x in a0.geometry])
    return g.simplify(0.02, preserve_topology=True)


def shelf_geom():
    """The sea floor shallower than SHELF (and the land), as smooth polygons, from ETOPO at 0.1°."""
    import numpy as np
    import rasterio
    from rasterio.enums import Resampling
    from rasterio.features import shapes
    from rasterio.transform import from_origin
    from shapely.geometry import shape
    from shapely.ops import unary_union
    cell = 0.1
    W, H = int(360 / cell), int(180 / cell)
    with rasterio.open(ROOT / "tools" / "downloads" / "earth4" / "etopo" / "etopo60s.tif") as r:
        z = r.read(1, out_shape=(H, W), resampling=Resampling.average)
    m = (z > SHELF).astype("uint8")
    tf = from_origin(-180, 90, cell, cell)
    ps = [shape(gm) for gm, v in shapes(m, mask=m > 0, transform=tf)]
    g = unary_union(ps)
    # rounded off: the grid's steps smoothed (out and back in), then simplified
    return g.buffer(0.12, quad_segs=2).buffer(-0.12, quad_segs=2).simplify(0.05, preserve_topology=True)


def main():
    import geopandas as gpd
    from shapely.strtree import STRtree
    from shapely.geometry import shape
    seqs = read_rot(SRC / "Global_EarthByte_230-0Ma_GK07_AREPS.rot")
    total = make_total(seqs)
    static = gpd.read_file(SRC / "static.shp")
    static = static[static.geometry.notna()].reset_index(drop=True)
    static["geometry"] = static.geometry.buffer(0)
    tree = STRtree(list(static.geometry))
    print("  land..."); land = land_geom()
    print("  shelves..."); shelf = shelf_geom().difference(land.buffer(0.01))
    crust_p = []
    for i, r in static[static.GPGIM_TYPE == "gpml:ClosedContinentalBoundary"].iterrows():
        ps = [q.simplify(0.08, preserve_topology=True) for q in polys(r.geometry) if q.area >= 0.02]
        ps = [q for q in ps if q.is_valid and not q.is_empty]
        ps = [c for q in ps for c in split(q, 0.02)]
        if ps:
            from shapely.geometry import MultiPolygon
            crust_p.append((int(r.PLATEID1), float(r.FROMAGE), MultiPolygon(ps) if len(ps) > 1 else ps[0]))
    land_p = cut(land, static, tree, 0.06, 0.004)
    shelf_p = cut(shelf, static, tree, 0.12, 0.015)
    # the fossils (the Fossils layer's areas)
    fos = geopack.unpack(json.loads((ROOT / "data" / "earth" / "craters.json").read_text(encoding="utf8")))["fossils"]["features"]
    fossils = []
    for f in fos:
        for p, a, g in cut(shape(f["geometry"]), static, tree, 0.05, 0.0001):
            fossils.append({"id": f["properties"]["id"], "p": p, "g": rnd(g, 2)})
    plates = sorted({p for p, _, _ in land_p + shelf_p + crust_p} | {f["p"] for f in fossils} | {l[4] for l in LABELS if l[4]})
    # rotations as whole numbers (x 10,000: about 0.6 km on the ground), each different sequence stored once (many small
    # plates move exactly with a bigger one): rot maps a plate to its sequence in `seqs`
    rot, missing, seqs_out, index = {}, [], [], {}
    for p in plates:
        qs = [total(p, float(t)) for t in STEPS]
        if all(q is None for q in qs):
            missing.append(p)
            continue
        flat = [None if q is None else [round(c * 10000) for c in q] for q in qs]
        key = json.dumps(flat)
        if key not in index:
            index[key] = len(seqs_out)
            seqs_out.append(flat)
        rot[str(p)] = index[key]
    keep = lambda lst: [x for x in lst if str(x[0]) in rot]
    out = {
        "steps": STEPS, "rot": rot, "seqs": seqs_out, "qscale": 10000,
        "land": [{"p": p, "a": round(a, 1), "g": rnd(g, 2)} for p, a, g in keep(land_p)],
        "shelf": [{"p": p, "a": round(a, 1), "g": rnd(g, 2)} for p, a, g in keep(shelf_p)],
        "crust": [{"p": p, "a": round(a, 1), "g": rnd(g, 2)} for p, a, g in keep(crust_p)],
        "fossils": [f for f in fossils if str(f["p"]) in rot],
        "labels": [{"name": n, "kind": k, "ll": [lo, la], "p": p, "from": f, "to": t} for n, k, lo, la, p, f, t in LABELS],
        "credit": "Plate model and continental crust: Müller et al. (2016), EarthByte (CC BY 4.0). Land: Natural Earth. Shelves: NOAA ETOPO 2022.",
    }
    path = ROOT / "data" / "earth" / "pangea.json"
    path.write_text(geopack.dumps(out, separators=(",", ":")), encoding="utf8")
    print(f"  pangea.json: {path.stat().st_size // 1024} KB; {len(out['land'])} land, {len(out['shelf'])} shelf and {len(out['crust'])} crust pieces on {len(rot)} plates; "
          f"{len(out['fossils'])} fossil pieces; no rotation for {missing[:20]}{'...' if len(missing) > 20 else ''} ({len(missing)})")


if __name__ == "__main__":
    main()
