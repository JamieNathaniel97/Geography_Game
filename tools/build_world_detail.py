"""The world map's detailed levels for zooming in (jobs/align_disputes.md; the user, 2026-12-14: "detail and accuracy to be
the priority"). The 1:50m map is about 5 km out in places: zoomed in, islands were missing and the coast ran past the
terrain (which is from 1 km heights). Two levels, in tiles the app fetches only for the part on screen:

  data/world-10m/   Natural Earth 1:10m countries (about 1 km, the terrain's own detail), simplified to TOL_10 (about
                    100 m); 10° tiles. Drawn from about 18 px a degree.
  data/world-hd/    the same countries fitted to GSHHG's full-resolution shoreline (about 100 m; the country maps' detail
                    levels use it too), simplified to TOL_HD; 3° tiles. Drawn from about 220 px a degree.

Each tile: {"type": "FeatureCollection", "features": [{id, geometry}] (each country's or territory's part of the tile,
with the world map's own ids), "coast", "borders" (lines, clipped to the tile), "disputes": [{id, geometry, outline}]
(each disputed area's part of the tile, made from the same pieces as the countries, so its outline is their lines
exactly; outline: its outline's lines in the tile, without the tile's edges)}. index.json: {"deg", "tol", "tiles":
[[name, w, s, e, n], ...]} (a tile not listed is all sea).

The ids: each 1:10m shape has its own country's id, as the 1:50m world map has it, so the colours, taps and games are the
same at every zoom (and the world map's own choices hold: Crimea is Ukraine's, Somaliland Somalia's, Ceuta and Melilla are
part of Morocco's shape, with their dispute's outline). A shape the 1:50m map leaves out takes the id of the nearest shape
its own country's other pieces took (a French Guiana islet stays with France's overseas regions), or failing that its own
grey territory ("T-" and its name). The 1:50m Russia and Fiji cross the date line: read without tlkit.dateline() they ran
round the whole world as bands, which took the Lofoten islands and hundreds of islets off Norway, Greenland, Canada and
Sweden for Russia, and some of French Polynesia's for Fiji (found 2026-12-27; tools/even_levels.py's "ids" put the files right).

Lakes (Natural Earth 1:10m lakes; GSHHG's for the sharper level) are cut out of the land, so they show as water with their
real shores.

    python tools/build_world_detail.py 10m      the 1:10m level
    python tools/build_world_detail.py hd       the sharper level (needs the 1:10m level's pieces: run 10m first)
"""
import json
import math
import pathlib
import pickle
import sys
import time
import zipfile

import geopandas as gpd
import numpy as np
import shapely
from shapely.geometry import box, mapping
from shapely.ops import unary_union, linemerge

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import geopack  # noqa: E402
import build_disputes as B  # noqa: E402
import tlkit  # noqa: E402
from fit_disputes import polygonal, lines_only  # noqa: E402

DL = ROOT / "tools" / "downloads"
NE10 = DL / "ne10"
CACHE = DL / "world-detail"  # (the 1:10m level's pieces, kept for the sharper level)
TOL_10, DEG_10 = 0.001, 10
TOL_HD, DEG_HD = 0.0008, 3


def rounded(geom, nd):
    def r(c):
        return [round(c[0], nd), round(c[1], nd)] if isinstance(c[0], (int, float)) else [r(x) for x in c]
    m = mapping(geom)
    return {"type": m["type"], "coordinates": r(json.loads(json.dumps(m["coordinates"])))}


def polys(g):
    g = polygonal(g)
    return [] if g.is_empty else list(g.geoms) if g.geom_type == "MultiPolygon" else [g]


# ----- the ids

QUIZ_A3 = {"KOS": "XKX", "SOL": "706", "CYN": "196"}  # (Kosovo; Somaliland and Northern Cyprus, merged as the world map does)

def world50():
    w = gpd.read_file(ROOT / "data" / "world-50m.json", layer="countries")
    out = []
    for i, g in zip(w["id"], w.geometry.values):
        for p in polys(shapely.make_valid(tlkit.dateline(g))):
            if p.area > 0:
                out.append((i, p))
    return out


AS_THE_WORLD_MAP = {("643", "804"), ("724", "504")}  # (Crimea; Ceuta, Melilla and the other places Spain holds on Morocco's coast: disputes)


def assign_ids(ne, w50):
    """[(id, polygon)] for every 1:10m piece (see the top of this file)"""
    ids50 = {i for i, _ in w50}
    quiz = {c["id"] for c in json.loads((ROOT / "data" / "countries.json").read_text(encoding="utf8"))}
    tree = shapely.STRtree([p for _, p in w50])
    shapes50 = {}
    for i, p in w50:
        shapes50.setdefault(i, []).append(p)
    shapes50 = {i: unary_union(v) for i, v in shapes50.items()}
    pieces = []  # (feature index, polygon, id or None)
    for fi, row in ne.iterrows():
        # the quiz country it is, by its code (the 1:50m Vatican is a little off: by overlap alone it went to Italy)
        own = QUIZ_A3.get(row["ADM0_A3"]) or (str(row["ISO_N3"]) if str(row["ISO_N3"]) in quiz else None)
        for p in polys(row.geometry):
            best, ba, mine = None, 0.0, 0.0
            for j in tree.query(p):
                a = p.intersection(w50[j][1]).area
                if w50[j][0] == own:
                    mine += a
                if a > ba:
                    best, ba = w50[j][0], a
            # (its own country's shape where it touches it; else, for a territory or a disputed place, the shape it mostly
            # overlaps: Crimea, in Russia's 1:10m shape, overlaps only the 1:50m Ukraine's. Not a neighbour's coarse coast:
            # Borkum went to the Netherlands, Point Roberts to Canada)
            if own and not mine and own in shapes50 and shapes50[own].distance(p) < 0.05:
                mine = 1  # (near enough: the 1:50m Vatican is 1.3 km west of the real one)
            other = best if ba > 0.3 * p.area and (own is None or best.startswith("T-") or (own, best) in AS_THE_WORLD_MAP) else None
            pid = own if own and mine > 0 else other
            pieces.append([fi, p, pid])
    own_of = {fi: (QUIZ_A3.get(row["ADM0_A3"]) or (str(row["ISO_N3"]) if str(row["ISO_N3"]) in quiz else None)) for fi, row in ne.iterrows()}
    # (the 1:50m Antarctica is a ring round the pole with the coast as a hole: no overlap is measured with it, so by code)
    a3 = {fi: row["ADM0_A3"] for fi, row in ne.iterrows()}
    iso = {fi: str(row["ISO_N3"]) for fi, row in ne.iterrows()}
    name = {fi: row["NAME"] for fi, row in ne.iterrows()}
    for pc in pieces:
        if pc[2] is None and a3[pc[0]] == "ATA":
            pc[2] = "T-010"
    # the rest: the nearest piece of the same country that has an id
    by_feature = {}
    for fi, p, i in pieces:
        if i is not None:
            by_feature.setdefault(fi, []).append((p, i))
    for pc in pieces:
        if pc[2] is not None:
            continue
        fi, p = pc[0], pc[1]
        mine = by_feature.get(fi)
        if own_of[fi] and not mine:  # (a quiz country the 1:50m map leaves out: Tuvalu)
            pc[2] = own_of[fi]
        elif mine:
            near = min(mine, key=lambda q: q[0].distance(p))
            pc[2] = near[1]
        elif iso[fi] in ids50 or ("T-" + iso[fi]) in ids50:
            pc[2] = iso[fi] if iso[fi] in ids50 else "T-" + iso[fi]
        else:
            pc[2] = "T-" + name[fi]
    return [(i, p) for _, p, i in pieces]


# ----- the pieces: each country cut by the disputes over it, with the lakes cut out

def atoms_10m():
    t0 = time.time()
    ne = gpd.read_file(NE10 / "ne_10m_admin_0_countries.geojson")
    ne["geometry"] = shapely.make_valid(ne.geometry.values)
    named = assign_ids(ne, world50())
    print(f"  ids: {len(named)} pieces, {len({i for i, _ in named})} ids ({time.time() - t0:.0f} s)")
    lakes = gpd.read_file(NE10 / "ne_10m_lakes.geojson")
    lk = unary_union([polygonal(g) for g in shapely.make_valid(lakes.geometry.values)])
    groups = [g for g in B.groups() if g["geom"] is not None]
    dtree = shapely.STRtree([g["geom"] for g in groups])
    ltree = shapely.STRtree(list(lk.geoms) if lk.geom_type == "MultiPolygon" else [lk])
    lparts = list(ltree.geometries)
    atoms = []  # (id, frozenset of dispute ids, polygon)
    for i, p in named:
        near = [lparts[j] for j in ltree.query(p)]
        if near:
            p = polygonal(p.difference(unary_union(near)))
        parts = [(frozenset(), p)]
        for j in dtree.query(p):
            D, did = groups[j]["geom"], groups[j]["id"]
            nxt = []
            for ds, q in parts:
                if not q.intersects(D):
                    nxt.append((ds, q))
                    continue
                inside, outside = polygonal(q.intersection(D)), polygonal(q.difference(D))
                if not inside.is_empty and inside.area > 1e-10:
                    nxt.append((ds | {did}, inside))
                if not outside.is_empty and outside.area > 1e-10:
                    nxt.append((ds, outside))
            parts = nxt
        for ds, q in parts:
            for pp in polys(q):
                atoms.append((i, ds, pp))
    # a dispute's water (Lake Malawi's northern part): its own piece, outside the land
    land = unary_union([a[2] for a in atoms])
    water = {}
    for g in groups:
        w = polygonal(g["geom"].difference(land))
        if not w.is_empty and w.area > 0.2 * g["geom"].area:
            water[g["id"]] = w
    print(f"  {len(atoms)} pieces after the disputes and lakes ({time.time() - t0:.0f} s); disputed water: {sorted(water)}")
    return atoms, water


def clean(atoms, tol):
    """the pieces made a clean coverage (no gaps or overlaps between neighbours) and simplified together, so shared edges
    stay shared"""
    geoms = [a[2] for a in atoms]
    t0 = time.time()
    cleaned = shapely.coverage_clean(geoms, gap_width=0.0001, snapping_distance=0.00001)
    simp = shapely.coverage_simplify([polygonal(g) for g in cleaned], tol) if tol else cleaned
    out = []
    for (i, ds, _), g in zip(atoms, simp):
        g = polygonal(g)
        if not g.is_empty:
            out.append((i, ds, g))
    print(f"  cleaned and simplified to {tol}: {len(out)} pieces ({time.time() - t0:.0f} s)")
    return out


# ----- the tiles

def write_tiles(atoms, water, out_dir, deg, tol, nd):
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.glob("*.json"):
        old.unlink()
    tree = shapely.STRtree([a[2] for a in atoms])
    # each disputed area whole (for its outline: its edges inside the tile, not the tile's)
    dwhole = {}
    for i, ds, g in atoms:
        for d in ds:
            dwhole.setdefault(d, []).append(g)
    for d, w in water.items():
        dwhole.setdefault(d, []).append(w)
    dwhole = {d: unary_union(v) for d, v in dwhole.items()}
    dtree_ids = list(dwhole)
    dtree = shapely.STRtree([dwhole[d] for d in dtree_ids])
    tiles, total = [], 0
    t0 = time.time()
    for ix in range(-180 // deg, 180 // deg):
        for iy in range(-90 // deg, math.ceil(90 / deg)):
            cell = box(ix * deg, iy * deg, (ix + 1) * deg, (iy + 1) * deg)
            idx = tree.query(cell)
            if not len(idx):
                continue
            pieces = []
            for j in idx:
                i, ds, g = atoms[j]
                q = polygonal(g.intersection(cell))
                if not q.is_empty and q.area > 0:
                    pieces.append((i, ds, q))
            if not pieces:
                continue
            by_id = {}
            for i, ds, q in pieces:
                by_id.setdefault(i, []).append(q)
            feats = []
            for i, qs in by_id.items():
                g = polygonal(unary_union(qs))
                if not g.is_empty:
                    feats.append({"type": "Feature", "id": i, "geometry": rounded(g, nd)})
            # lines: each piece's outline, as borders (between pieces of two ids), coast (on no other piece), or neither
            # (between pieces of one country: a dispute's line, drawn by the dispute)
            frame = cell.exterior.buffer(1e-9)
            borders, coast = [], []
            ptree = shapely.STRtree([q for _, _, q in pieces])
            for a, (i, ds, q) in enumerate(pieces):
                ring = q.boundary
                shared_other, shared_same = [], []
                for b in ptree.query(q):
                    if b == a:
                        continue
                    s = ring.intersection(pieces[b][2].boundary)
                    ls = lines_only(s)
                    if not ls:
                        continue
                    (shared_other if pieces[b][0] != i else shared_same).extend(ls)
                borders.extend(shared_other)  # (each found from both sides: joined once below)
                rest = ring
                if shared_other or shared_same:
                    rest = ring.difference(unary_union(shared_other + shared_same).buffer(1e-9))
                rest = rest.difference(frame)
                coast.extend(lines_only(rest))
            bu = linemerge(lines_only(unary_union(borders))) if borders else None
            cu = linemerge(lines_only(unary_union(coast))) if coast else None

            def ml(g):
                ls = lines_only(g) if g is not None and not g.is_empty else []
                return rounded(shapely.MultiLineString(ls), nd) if ls else {"type": "MultiLineString", "coordinates": []}
            disputes = []
            for j in dtree.query(cell):
                d = dtree_ids[j]
                g = polygonal(dwhole[d].intersection(cell))
                if g.is_empty or g.area <= 0:
                    continue
                o = unary_union(lines_only(dwhole[d].boundary)).intersection(cell).difference(frame)
                disputes.append({"id": d, "geometry": rounded(g, nd), "outline": ml(o)})
            name = f"{ix}_{iy}"
            tile = {"type": "FeatureCollection", "features": feats, "coast": ml(cu), "borders": ml(bu)}
            if disputes:
                tile["disputes"] = disputes
            p = out_dir / f"{name}.json"
            p.write_text(geopack.dumps(tile, separators=(",", ":")), encoding="utf8")
            total += p.stat().st_size
            tiles.append([name, ix * deg, iy * deg, (ix + 1) * deg, (iy + 1) * deg])
        print(f"   column {ix}: {len(tiles)} tiles, {total // 1024} KB ({time.time() - t0:.0f} s)", flush=True)
    # (the disputes mostly at sea: the app draws those whole, as a tile is only written where there's land)
    index = {"deg": deg, "tol": tol, "tiles": tiles, "sea": sorted(water)}
    (out_dir / "index.json").write_text(json.dumps(index, separators=(",", ":")), encoding="utf8")
    print(f"  {out_dir.name}: {len(tiles)} tiles, {total // 1024} KB")


def main(what):
    CACHE.mkdir(parents=True, exist_ok=True)
    if what in ("10m", "all"):
        atoms, water = atoms_10m()
        cleaned = clean(atoms, 0)  # (the coverage made clean, unsimplified: the sharper level starts from it)
        (CACHE / "atoms10.pkl").write_bytes(pickle.dumps((cleaned, water)))
        simp = clean(cleaned, TOL_10)
        write_tiles(simp, {d: shapely.simplify(w, TOL_10) for d, w in water.items()}, ROOT / "data" / "world-10m", DEG_10, TOL_10, 4)
    if what in ("hd", "all"):
        import world_hd
        world_hd.build(CACHE / "atoms10.pkl", ROOT / "data" / "world-hd", DEG_HD, TOL_HD, write_tiles)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "10m")
