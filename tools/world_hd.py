"""The world map's sharpest level (tools/build_world_detail.py hd): the 1:10m level's pieces (each country cut by the
disputes over it) fitted to GSHHG 2.3.7's full-resolution shoreline (about 100 m; the same source as the country maps'
detail levels, PLAN.md "High-resolution coasts"), as tools/detail.py fits a country map: each piece cut to the shore, and
land the 1:10m outlines missed (small islands, filled-in bays) shared out to the nearest piece.

GSHHG's levels: 1 the sea's shores, 2 lakes, 3 islands in lakes, 4 ponds on those; 5 Antarctica's ice front (its outline
as the 1:10m map draws it, with the ice shelves). Unzipped once into tools/downloads/gshhg/ from the copy the country maps
downloaded (tools/downloads/uk/gshhg-shp-2.3.7.zip).

Worked in blocks of BLOCK degrees (the land clipped to each block once: the continents are huge), each block's tiles fitted
in a window a little bigger than the tile (MARGIN), so a piece is fitted with its neighbours on every side.
"""
import pathlib
import pickle
import time
import zipfile

import geopandas as gpd
import shapely
from shapely.geometry import box
from shapely.ops import unary_union

from detail import fit_to_land
from fit_disputes import polygonal

ROOT = pathlib.Path(__file__).resolve().parent.parent
DL = ROOT / "tools" / "downloads"
G = DL / "gshhg" / "GSHHS_shp" / "f"
BLOCK, MARGIN = 15, 0.6


def shoreline():
    if not (G / "GSHHS_f_L1.shp").exists():
        z = zipfile.ZipFile(DL / "uk" / "gshhg-shp-2.3.7.zip")
        for n in z.namelist():
            if n.startswith("GSHHS_shp/f/"):
                z.extract(n, DL / "gshhg")
    lv = {}
    for l in (1, 2, 3, 4, 5):
        g = gpd.read_file(G / f"GSHHS_f_L{l}.shp")
        lv[l] = list(shapely.make_valid(g.geometry.values))
        print(f"  GSHHG level {l}: {len(lv[l])} shapes", flush=True)
    return lv


def build(atoms_pkl, out_dir, deg, tol, write_tiles):
    t0 = time.time()
    atoms, water = pickle.loads(pathlib.Path(atoms_pkl).read_bytes())
    lv = shoreline()
    trees = {l: shapely.STRtree(v) for l, v in lv.items()}
    atree = shapely.STRtree([a[2] for a in atoms])
    out = []  # (id, disputes, polygon), each inside one tile
    for bx in range(-180, 180, BLOCK):
        for by in range(-90, 90, BLOCK):
            blk = box(bx - MARGIN, by - MARGIN, bx + BLOCK + MARGIN, by + BLOCK + MARGIN)

            def clip(l):
                gs = [shapely.clip_by_rect(lv[l][j], *blk.bounds) for j in trees[l].query(blk)]
                gs = [polygonal(g) for g in gs if not g.is_empty]
                return unary_union(gs) if gs else shapely.Polygon()
            land = clip(1)
            if by < -55:
                land = unary_union([land, clip(5)])
            if land.is_empty:
                continue
            for l, sign in ((2, -1), (3, 1), (4, -1)):
                g = clip(l)
                if not g.is_empty:
                    land = polygonal(land.difference(g) if sign < 0 else land.union(g))
            ai = atree.query(blk)
            if not len(ai):
                continue
            for cx in range(bx, bx + BLOCK, deg):
                for cy in range(by, by + BLOCK, deg):
                    cell = box(cx, cy, cx + deg, cy + deg)
                    win = box(cx - MARGIN, cy - MARGIN, cx + deg + MARGIN, cy + deg + MARGIN)
                    wland = polygonal(shapely.clip_by_rect(land, *win.bounds))
                    if wland.is_empty:
                        continue
                    areas = {}
                    for j in ai:
                        g = atoms[j][2]
                        if g.intersects(win):
                            q = polygonal(shapely.clip_by_rect(g, *win.bounds))
                            if not q.is_empty:
                                areas[j] = q
                    if not areas:  # (land with no 1:10m piece anywhere near: left out; a tiny far islet)
                        continue
                    fitted = fit_to_land(areas, wland)
                    keys = [k for k in fitted if not fitted[k].is_empty]
                    if not keys:
                        continue
                    geo = shapely.coverage_clean([fitted[k] for k in keys], gap_width=0.0002, snapping_distance=0.00002)
                    geo = shapely.coverage_simplify([polygonal(g) for g in geo], tol)
                    for k, g in zip(keys, geo):
                        q = polygonal(polygonal(g).intersection(cell))
                        if not q.is_empty and q.area > 0:
                            out.append((atoms[k][0], atoms[k][1], q))
            print(f"   block {bx},{by}: {len(out)} pieces so far ({time.time() - t0:.0f} s)", flush=True)
    # a dispute's water stays as the 1:10m level has it (Lake Malawi's northern part)
    write_tiles(out, {d: shapely.simplify(w, tol) for d, w in water.items()}, out_dir, deg, tol, 5)
