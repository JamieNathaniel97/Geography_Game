"""Runs the time machine's shapes out to the coast (tools/build_history_map.py). Cliopatria's own coast is rough: 13% of
today's coast is more than 3 km outside its shapes, and far more of it in the older ones, so the empires stopped short of
the sea and left out headlands and islands. Here each shape is carried to the sea and a little past it (the app cuts it to
the land it has drawn, js/timemachine.js), without taking land from a neighbour or land that nobody held:

  - a gap between a shape and the sea (or a lake of LAKE km² or more) narrower than 2 x RHO km is the shape's, as is a
    headland narrower than that: by the nearest held land, going overland, up to REACH km (THIN along a headland). From
    1880, when hardly any coast was nobody's, wider gaps count too (LATE);
  - where two states meet, the gap is shared out by whichever is nearer; where a state's coast ends at land nobody held,
    the fill stops there (a morphological closing, so it doesn't creep along the empty coast);
  - an island goes to the state the source shows on it. One it leaves out (never held, or under SMALL km²) goes with the nearest land of the same
    present-day country within FOLLOW km: whoever holds that; so does one close by (NEARBY) in the years it's left
    out. With no such land, the nearest of any country's within CLOSE km. Others stay empty in those years;
  - where a shape's rough coast pokes over a strait onto land that isn't its own, that sliver (SPILL) is taken off it, unless it's
    all anyone has of an island;
  - the sea within BAND degrees goes with the nearest land, so a shape's sea side never crosses a strait onto a neighbour.
    (Wide enough for the islets only the app's sharpest coast has.)

Worked out on the shapes' own 0.02° grid, tile by tile, for every stretch of years between two changes in the tile. A row
whose neighbours change during its years is split there, if its coast changes. Needs scipy (pip install scipy).
"""
import ctypes
import hashlib
import math
import multiprocessing as mp
import pathlib
import pickle
import sys

import geopandas as gpd
import numpy as np
import shapely
from PIL import Image, ImageDraw
from scipy import ndimage as nd

RES, DEG, HALO = 0.02, 10, 1.4  # the grid, a tile, and how much round it is looked at (degrees)
RHO, REACH, THIN, FOLLOW = 10, 25, 70, 120  # km
LATE, RHO_LATE, REACH_LATE = 1880, 18, 45
NEARBY = [(1000, 30), (3000, 10)]  # an island under so many km², this near (km) to a bigger piece of its country
CLOSE = 10  # km: how near another country's land has to be for an island to go with it
SPILL = 200  # km²
HELD = 0.08  # (a state with this much of an island, spills apart, has it: Venice's patch on Corfu)
NEVER = 0.3  # (an island held less than this in every year is one the source leaves out: a neighbour's rough coast may touch it)
SMALL, LAKE = 100, 300  # km²
BAND, OUTER, OUTER_TOL = 0.42, 0.35, 0.04  # degrees: the sea filled on the grid; the line every shape is cut to
KM = 111.2
N8 = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]


def polys(g):
    if g is None or g.is_empty:
        return []
    if g.geom_type == "Polygon":
        return [g]
    return [p for x in getattr(g, "geoms", []) for p in polys(x)]


def km2(g):
    return g.area * KM * KM * math.cos(math.radians(g.centroid.y))


# ----- the land: every piece of Natural Earth's 1:10m countries, less the big lakes; which small ones follow a neighbour

def land_pieces(dl):
    N = gpd.read_file(dl / "ne10" / "ne_10m_admin_0_countries.geojson")
    lakes = gpd.read_file(dl / "ne10" / "ne_10m_lakes.geojson")
    big = [p for g in lakes.geometry.values for p in polys(shapely.make_valid(g)) if km2(p) >= LAKE]
    whole = shapely.union_all(shapely.make_valid(N.geometry.values))
    land = polys(whole)
    # each country's own land, for the islands: which country a piece is in
    ctree = shapely.STRtree(N.geometry.values)
    pts = shapely.point_on_surface(np.array(land, dtype=object))
    of = [-1] * len(land)
    for i, j in zip(*ctree.query(pts, predicate="within")):
        of[i] = int(j)
    outer = shapely.simplify(shapely.union_all(shapely.buffer(np.array(land, dtype=object), OUTER, quad_segs=2)), OUTER_TOL)
    outer = shapely.intersection(outer, shapely.box(-180, -90, 180, 90))
    # each country's own polygons, and the piece of land each is part of (touching countries are one piece)
    own, size = [], [km2(p) for p in land]
    ltree = shapely.STRtree(land)
    for g in shapely.make_valid(N.geometry.values):
        ps = [p for p in polys(g) if km2(p) >= SMALL]
        at = ltree.nearest(shapely.point_on_surface(np.array(ps, dtype=object))) if ps else []
        own.append([(p, int(i), km2(p)) for p, i in zip(ps, at)])
    return {"own": own, "land": land, "country": of, "lakes": big, "outer": outer, "km2": size}


# ----- drawing shapes on the grid

class Grid:
    def __init__(self, x0, y0):
        self.x0, self.y1 = round(x0 - HALO, 2), round(y0 + DEG + HALO, 2)
        self.n = round((DEG + 2 * HALO) / RES)
        self.h = round(HALO / RES)
        self.box = (self.x0, self.y1 - self.n * RES, self.x0 + self.n * RES, self.y1)
        self.core = np.zeros((self.n, self.n), bool)
        self.core[self.h:-self.h, self.h:-self.h] = True

    def paint(self, geoms, touched=False):
        """The cells whose middle is in the shapes (touched: any part of the cell)."""
        out = np.zeros((self.n, self.n), bool)
        ps = sorted((p for g in geoms for p in polys(shapely.clip_by_rect(g, *self.box))), key=lambda p: -p.area)
        if not ps:
            return out
        b = shapely.total_bounds(np.array(ps, dtype=object))  # (drawn three times finer, only the part they cover)
        c0, r0 = max(0, int((b[0] - self.x0) / RES) - 1), max(0, int((self.y1 - b[3]) / RES) - 1)
        c1, r1 = min(self.n, int((b[2] - self.x0) / RES) + 2), min(self.n, int((self.y1 - b[1]) / RES) + 2)
        im = Image.new("L", ((c1 - c0) * 3, (r1 - r0) * 3))
        d = ImageDraw.Draw(im)
        px = lambda ring: ((shapely.get_coordinates(ring) - [self.x0 + c0 * RES, self.y1 - r0 * RES]) * [3 / RES, -3 / RES] - 0.5).ravel().tolist()
        for p in ps:
            d.polygon(px(p.exterior), fill=1)
            for r in p.interiors:
                d.polygon(px(r), fill=0)
        a = np.asarray(im, bool)
        out[r0:r1, c0:c1] = a.reshape(r1 - r0, 3, c1 - c0, 3).any((1, 3)) if touched else a[1::3, 1::3]
        return out

    def cell(self, lon, lat):
        return int((self.y1 - lat) / RES), int((lon - self.x0) / RES)

    def outline(self, m):
        """A set of cells as a shape (its corners on the grid)."""
        e = np.diff(np.pad(m, ((0, 0), (1, 1))).astype(np.int8), axis=1)
        r, a = np.nonzero(e == 1)
        _, b = np.nonzero(e == -1)
        g = shapely.simplify(shapely.union_all(shapely.box(a, r, b, r + 1)), 0)  # (whole cells: exact)
        return shapely.transform(g, lambda c: np.round(np.column_stack([self.x0 + c[:, 0] * RES, self.y1 - c[:, 1] * RES]), 2))


_W = {}


def _init(path):
    if sys.platform == "win32":  # (in the background: the computer stays usable)
        k = ctypes.windll.kernel32
        k.GetCurrentProcess.restype = ctypes.c_void_p
        k.SetPriorityClass(ctypes.c_void_p(k.GetCurrentProcess()), 0x4000)
    _W.update(pickle.load(open(path, "rb")))
    _W["ltree"] = shapely.STRtree(_W["land"])
    _W["gtree"] = shapely.STRtree(_W["shapes"])


def _tile_land(G):
    b = shapely.box(*G.box)
    ids = sorted(int(i) for i in _W["ltree"].query(b, predicate="intersects"))
    lk = [p for p in _W["lakes"] if p.intersects(b)]
    land = G.paint([_W["land"][i] for i in ids], touched=True) & ~G.paint(lk)
    return ids, land


def ever(tile):
    """How much of each smaller piece of land is ever held: {piece: [its cells, those held in any year]} (this tile's own)"""
    G = Grid(*tile)
    ids, land = _tile_land(G)
    small = [i for i in ids if _W["km2"][i] < 5000]
    if not small:
        return {}
    held = G.paint([])
    for j in _W["gtree"].query(shapely.box(*G.box), predicate="intersects"):
        held |= G.paint([_W["shapes"][j]])
    out = {}
    for i in small:
        m = G.paint([_W["land"][i]], touched=True) & G.core
        if m.any():
            out[i] = [int(m.sum()), int((m & held).sum())]
    return out


def tile(tile):
    """[(shape number, [(from year, outline as WKB)])]: what each shape in the tile gains at the coast, over its years"""
    G = Grid(*tile)
    ids, land = _tile_land(G)
    core = G.core
    if not (land & core).any():
        return []
    sea = ~land
    if not (sea & nd.binary_dilation(core, iterations=int(BAND / RES))).any():
        return []
    n = G.n
    lat = tile[1] + DEG / 2
    cos = max(0.15, math.cos(math.radians(lat)))
    km = (RES * KM, RES * KM * cos)
    # each sea cell near land goes with its nearest land cell
    near = nd.distance_transform_edt(sea) * RES <= BAND + RES
    to = nd.distance_transform_edt(sea, sampling=km, return_distances=False, return_indices=True)
    sp = np.flatnonzero(sea & near)
    sl = (to[0] * n + to[1]).ravel()[sp]
    toSea = nd.distance_transform_edt(land, sampling=km)
    # headlands and islands narrower than 2 x RHO: what a closing of the sea alone fills
    thins = [land & (nd.distance_transform_edt(np.pad(toSea <= rho, 1, constant_values=True), sampling=km)[1:-1, 1:-1] > rho) for rho in (RHO, RHO_LATE)]
    # the islands that follow a neighbour: their cells, and the cell on that neighbour
    follow, isl = {}, np.full((n, n), -1, np.int32)
    for i in ids:
        if i not in _W["follow"]:
            continue
        m = G.paint([_W["land"][i]], touched=True) & land & (isl < 0)
        if not m.any():
            continue
        a = _W["follow"][i]
        at = None
        if a is not None:
            r, c = G.cell(*a)
            if 0 <= r < n and 0 <= c < n:
                w = slice(max(0, r - 2), r + 3), slice(max(0, c - 2), c + 3)  # (the nearest land cell there, not the island's own)
                rr, cc = np.nonzero(land[w] & ~m[w])
                if len(rr):
                    k = np.argmin((rr + w[0].start - r) ** 2 + (cc + w[1].start - c) ** 2)
                    at = (rr[k] + w[0].start) * n + cc[k] + w[1].start
        follow[i] = (np.flatnonzero(m), at)
        isl[m] = i
    main = land & (isl < 0)
    names = list(follow)
    icell = np.concatenate([follow[i][0] for i in names]) if names else np.zeros(0, np.int64)  # every such island's cells...
    iof = np.concatenate([np.full(len(follow[i][0]), k) for k, i in enumerate(names)]) if names else np.zeros(0, np.int64)  # ...whose they are...
    size = np.maximum(1, np.bincount(iof, minlength=len(names)))
    iat = np.array([-1 if follow[i][1] is None else follow[i][1] for i in names], np.int64)  # ...and the land each follows
    piece = np.zeros((n, n), np.int32)  # which piece of land each cell is (1, 2...)
    for k, i in enumerate(sorted(ids, key=lambda i: -_W["km2"][i])):
        piece[G.paint([_W["land"][i]], touched=True) & land] = k + 1
    whole = np.bincount(piece.ravel(), minlength=len(ids) + 1)
    # the shapes here, drawn, less what pokes over a strait, and their years
    rows, off, spilt = {}, {}, {}
    for j in _W["gtree"].query(shapely.box(*G.box), predicate="intersects"):
        m = G.paint([_W["shapes"][j]])
        lab, _ = nd.label(m, structure=np.ones((3, 3)))
        at = np.flatnonzero(m & land)
        if len(at):
            pair, inv, cnt = np.unique(lab.ravel()[at].astype(np.int64) * (len(ids) + 1) + piece.ravel()[at], return_inverse=True, return_counts=True)
            of, on = np.divmod(pair, len(ids) + 1)
            most = np.zeros(lab.max() + 1, np.int64)
            np.maximum.at(most, of, cnt)
            spill = (cnt * km[0] * km[1] < SPILL) & (cnt < 0.1 * most[of]) & (cnt < 0.5 * whole[on])
            if spill.any():
                s = np.zeros(n * n, bool)
                s[at[spill[inv]]] = True
                s = s.reshape(n, n)
                spilt[int(j)] = np.bincount(iof, weights=s.ravel()[icell], minlength=len(names)) / size
                mine = m & land & ~s
                m = m & ~s
                s = nd.binary_dilation(s, structure=np.ones((3, 3), bool)) & ~mine & core
                if s.any():
                    off[int(j)] = shapely.to_wkb(G.outline(s))
        if m.any() or int(j) in off:
            rows[int(j)] = m
    if not rows:
        return []
    share = {j: np.bincount(iof, weights=m.ravel()[icell], minlength=len(names)) / size for j, m in rows.items()}
    years = sorted({_W["years"][j][0] for j in rows} | {_W["years"][j][1] + 1 for j in rows})
    zones = [main & (toSea <= 2 * rho) for rho in (RHO, RHO_LATE)]
    coastal = land & (toSea <= 5 * RHO_LATE)  # (a change further inland than this makes no difference at the coast)
    last = None
    nb = [dy * n + dx for dy, dx in N8]
    out, seen, outlines = {j: [] for j in rows}, {}, {}
    yy, xx = np.divmod(np.arange(n * n), n)
    for y in years:
        act = [j for j in rows if _W["years"][j][0] <= y <= _W["years"][j][1]]
        if not act:
            continue
        U = np.zeros((n, n), bool)
        for j in act:
            U |= rows[j]
        late = y >= LATE
        rho, thin, zone = (RHO_LATE if late else RHO), thins[late], zones[late]
        uk = hashlib.md5(np.packbits(U & coastal).tobytes()).digest() + bytes([late])
        if uk not in seen:
            if len(seen) > 6:
                seen.clear()
            # the gaps to fill: a closing of (held land + sea), by the coast
            full = U | sea
            wide = nd.distance_transform_edt(~full, sampling=km) <= rho
            wide = np.pad(wide, 1, constant_values=True)
            closed = nd.distance_transform_edt(wide, sampling=km)[1:-1, 1:-1] > rho
            gap = zone & ~U & (closed | thin)
            gap[[0, -1]] = False; gap[:, [0, -1]] = False
            # each from the nearest held land, going overland (steps from cell to cell, the distance to the source itself)
            g = np.flatnonzero(gap)
            src = np.full(n * n, -1, np.int64)
            hold = (U & land).ravel()
            src[hold] = np.flatnonzero(hold)
            if len(g):
                dist = np.full(n * n, -1.0); dist[g] = 1e9  # (-1: not a gap, never filled)
                lim = np.where(thin.ravel(), THIN, REACH_LATE if late else REACH)
                front = np.flatnonzero(hold.reshape(n, n) & nd.binary_dilation(gap, structure=np.ones((3, 3), bool)))
                front = front[(yy[front] > 0) & (yy[front] < n - 1) & (xx[front] > 0) & (xx[front] < n - 1)]  # (gaps are never at the edge)
                while len(front):
                    new = []
                    for d in nb:
                        q, s = front + d, src[front]
                        c = np.hypot((yy[s] - yy[q]) * km[0], (xx[s] - xx[q]) * km[1])
                        ok = (c < dist[q] - 1e-6) & (c <= lim[q])
                        q = q[ok]
                        src[q] = s[ok]; dist[q] = c[ok]
                        new.append(q)
                    front = np.unique(np.concatenate(new))
                g = g[src[g] >= 0]
            near2 = np.zeros(n * n, bool)
            near2[g] = True; near2[sp] = True
            near2[icell] = True
            near2 = nd.binary_dilation(near2.reshape(n, n), structure=np.ones((3, 3), bool), iterations=2)
            seen[uk] = (g, src[g], (near2 & core).ravel())
        g, gs, region = seen[uk]
        # the islands: who holds each one outright
        best = np.max([share[j] for j in act], axis=0) if names else np.zeros(0)
        best[best < HELD] = 0
        # (those nobody has, not even the land they follow: whoever's rough coast touches them)
        last_hope = np.max([spilt[j] for j in act if j in spilt], axis=0) if names and any(j in spilt for j in act) else np.zeros(len(names))
        if last_hope.any():
            H = U.ravel().copy()
            H[g] = True
            for _ in range(3):
                got = (best > 0) | ((iat >= 0) & H[iat])
                H[icell] = got[iof]
            last_hope[got | (last_hope < HELD / 2)] = 0
        now = (uk, best.tobytes(), last_hope.tobytes())
        for j in act:
            if now == last and out[j]:
                continue  # (the coast is as it was: so is what each shape has of it)
            m = rows[j].ravel()
            M = m.copy()
            M[g] = m[gs]
            if names:
                for _ in range(3):  # (an island may follow one that follows another)
                    own = np.where(best > 0, share[j] >= 0.8 * best, (iat >= 0) & M[iat])
                    if j in spilt:
                        own |= (last_hope > 0) & (spilt[j] >= 0.8 * last_hope)
                    M[icell] = own[iof]
            M[sp] = M[sl]
            M &= region
            h = hashlib.md5(np.packbits(M).tobytes()).digest()
            if out[j] and out[j][-1][1] == h:
                continue
            if h not in outlines:
                outlines[h] = shapely.to_wkb(G.outline(M.reshape(n, n))) if M.any() else None
            out[j].append((y, h))
        last = now
    return [(j, [(y, outlines[h]) for y, h in v], off.get(j)) for j, v in out.items() if j in off or any(outlines[h] for _, h in v)]


def _kept(t):
    """tile(t), kept in the work folder, so a build that stops part-way goes on from there"""
    f = pathlib.Path(_W["work"]) / f"tile_{t[0]}_{t[1]}.pkl"
    if f.exists():
        return pickle.load(open(f, "rb"))
    r = tile(t)
    pickle.dump(r, open(f.with_suffix(".part"), "wb"))
    f.with_suffix(".part").replace(f)
    return r


def _whole(job):
    """One shape's versions: [(from, to, geometry)]"""
    j, parts = job
    g, (f, t) = _W["shapes"][j], _W["years"][j]
    less = [w for _, w in parts if w]
    parts = [p for p, _ in parts]
    cuts = sorted({f} | {y for p in parts for y, _ in p if f < y <= t})
    out = []
    for k, y in enumerate(cuts):
        add = [w for p in parts for w in [next((w for yy, w in reversed(p) if yy <= y), None)] if w]
        s = g
        if less:
            s = shapely.difference(s, shapely.union_all([shapely.from_wkb(w) for w in less]))
        if add:
            s = shapely.union_all([s] + [shapely.from_wkb(w) for w in add])
        s = shapely.intersection(s, _W["outer"])
        out.append((y, (cuts[k + 1] - 1 if k + 1 < len(cuts) else t), shapely.to_wkb(s)))
    return j, out


def extend(shapes, years, dl, work, jobs=None, log=print, only=None):
    """shapes: [valid geometry], years: [(from, to)] -> [[(from, to, geometry), ...] for each shape]"""
    work = pathlib.Path(work)
    work.mkdir(parents=True, exist_ok=True)
    W = land_pieces(dl)
    log(f"{len(W['land'])} pieces of land", flush=True)
    W.update(shapes=np.array(shapes, dtype=object), years=years, follow={}, work=str(work))
    path = work / "coast.pkl"
    pickle.dump(W, open(path, "wb"))
    tiles = only or [(x, y) for y in range(-90, 90, DEG) for x in range(-180, 180, DEG)]
    tree = shapely.STRtree(W["shapes"])  # (the busiest first, so none is left running on its own at the end)
    busy = {t: len(tree.query(shapely.box(t[0], t[1], t[0] + DEG, t[1] + DEG))) for t in tiles}
    tiles = sorted((t for t in tiles if busy[t]), key=lambda t: -busy[t])
    jobs = jobs or max(1, mp.cpu_count() - 4)
    kept = work / "follow.pkl"
    if kept.exists():
        W["follow"], held, K = pickle.load(open(kept, "rb"))
    else:
        with mp.Pool(jobs, _init, (str(path),)) as pool:
            cells = {}
            for d in pool.imap_unordered(ever, tiles):
                for i, (a, b) in d.items():
                    c = cells.setdefault(i, [0, 0]); c[0] += a; c[1] += b
        held = {i: b / a for i, (a, b) in cells.items()}
        # the islands that follow: with the nearest point of a bigger piece, ever held, of the same country
        L, K = W["land"], W["km2"]
        ltree = shapely.STRtree(L)
        for i in range(len(L)):
            near = FOLLOW if K[i] < SMALL or (K[i] < 5000 and held.get(i, 1) < NEVER) else max([d for a, d in NEARBY if K[i] < a], default=0)
            if not near:
                continue
            at, c = None, L[i].centroid
            cos = max(0.15, math.cos(math.radians(c.y)))
            w = shapely.box(*(np.array(L[i].bounds) + np.array([-1 / cos, -1, 1 / cos, 1]) * (near / KM)))
            sq = lambda g: shapely.transform(g, lambda q: q * [cos, 1])
            me, bd = sq(L[i]), near
            mine = W["own"][W["country"][i]] if W["country"][i] >= 0 else []
            anyones = lambda: ((L[k], int(k), K[k]) for k in ltree.query(w, predicate="intersects"))  # (no such land of its own country's near:
            for p, k, a in (q for src in (lambda: mine, anyones) if at is None for q in src()):       # the nearest, if that's close: Samos)
                if k == i or a < 2 * K[i] or not (K[k] >= 5000 or held.get(k, 1) >= NEVER) or not shapely.box(*p.bounds).intersects(w):
                    continue
                if p is L[k]:
                    bd = min(bd, CLOSE)
                part = shapely.clip_by_rect(p, *w.bounds)
                if part.is_empty:
                    continue
                q = shapely.shortest_line(me, sq(part))
                if q is not None and q.length * KM < bd:
                    bd = q.length * KM
                    x, yv = q.coords[-1]
                    at = (x / cos, yv)
            W["follow"][i] = at
        pickle.dump((W["follow"], held, K), open(kept, "wb"))
    log(f"{len(W['follow'])} islands follow a neighbour's land ({sum(1 for a in W['follow'].values() if a is None)} have none near); "
        f"{sum(1 for i, h in held.items() if h < NEVER and K[i] >= SMALL)} of them over {SMALL} km²", flush=True)
    pickle.dump(W, open(path, "wb"))
    parts = {}
    with mp.Pool(jobs, _init, (str(path),)) as pool:
        for k, r in enumerate(pool.imap_unordered(_kept, tiles)):
            for j, v, less in r:
                parts.setdefault(j, []).append((v, less))
            if k % 100 == 99:
                log(f"  {k + 1} of {len(tiles)} tiles", flush=True)
        res = dict(pool.imap_unordered(_whole, [(j, parts.get(j, [])) for j in range(len(shapes))], chunksize=20))
    return [[(a, b, shapely.from_wkb(g)) for a, b, g in res[j]] for j in range(len(shapes))]
