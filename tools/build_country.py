"""Builds a country map from one config module, tools/<code>_facts.py (jobs/overnight_v2.md: Austria, Czechia, Poland,
the Netherlands, Belgium). The same steps as tools/build_de.py, shared so each new country is just its facts file:

  data/<code>-states.json   the parts (Natural Earth 1:10m admin-1), the countries around as grey context ("T-…"),
                            lines "borders" and "coast", and "detail": the detail level's index
  data/<code>-detail/       the detail level (tools/detail.py): fitted to the GSHHG full-resolution shoreline, in tiles
  data/<code>-parts.json    names, capitals, populations (checked against the national total), areas, Learning facts
  data/flags/<code>/        the flags (Wikimedia Commons, tools/downloads/<code>/flags/), as WebP

A second set (Belgium's 3 regions) is dissolved from the parts: the module's SET2 gives its own code, id prefix,
groups and part table; it gets its own files (data/<set code>-states.json, -parts.json, -detail/).

The config module has:
  A3, A2            Natural Earth's adm0_a3 and the ISO alpha-2 code (for the capitals search)
  WINDOW            lon/lat box of the light map, wide enough for a tall phone screen (grey to the edges)
  WIDE              (optional) a wider box, for the lands its timeline shows far off the map (Denmark's Norway and Iceland): the grey
                    countries go out to it, their coasts beyond WINDOW drawn plainer and without small islands, to keep the file small
  DETAIL            where the high-resolution shoreline was downloaded (tools/fetch_country_data.py)
  POP_SOURCE, POP_YEAR, TOTAL   where the populations come from, and the national total they must add up to
                    (TOTAL_TOL: a published gap allowed, e.g. South Africa's census rounding)
  DROP              Natural Earth codes left off the map (the Caribbean Netherlands)
  PARTS             {code: dict(name, capital ("" = sits out the capitals games), capNote, capAlt, names, notTypo,
                     pop, popYear (if not POP_YEAR), area, kind)}
  FACTS             {code: dict(...)} the card facts (see the module's docstring)
  CAP_LL            {capital: [lon, lat]} for any the place list can't find
  LANDLOCKED        True: no part is coastal, whatever its lake shores
  FIT_LIGHT         True: the light map's parts are cut to the high-resolution land too (the Netherlands: Natural
                    Earth's provinces cover the IJsselmeer and the Markermeer, so Flevoland wasn't an island)
  MERGE             {new code: [Natural Earth codes]}: parts dissolved into one (Gwangju and South Jeolla, 2026)
  ALSO_A3           [Natural Earth adm0_a3]: other Natural Earth "countries" that are part of this one (Somalia's Somaliland,
                    SOL): in its outline, not drawn as neighbours
  EXTRA_A3          {code: Natural Earth adm0_a3}: a part made of another Natural Earth "country" (Finland's Åland, which
                    Natural Earth keeps apart as ALD): its admin-1 rows dissolved into one part, and it isn't grey context
  SHAPES            dict(file, name, groups): the parts from another boundaries file instead of Natural Earth's admin-1
                    (`file` in tools/downloads/<code>/, `name` its name field), each dissolved from its `groups` entry
                    {code: [the file's names]}; every name must be used (Latvia: geoBoundaries' municipalities of 2021
                    dissolved into the 5 planning regions)
  ADD               {code: dict(file, field, value, within)}: a part taken from another file (in tools/downloads/<code>/) and cut
                    out of the part it sits in (Iraq's Halabja, from OpenStreetMap's district, out of Sulaymaniyah)
  CLIP              lon/lat box (or a list of boxes) the parts are cut to (far islands left off)
  MIN_PIECE         square degrees: pieces of a part smaller than this are left off (specks in the source)
  CARVE             True: overlapping parts are cut out of the larger ones (Kazakhstan's cities inside their regions)
  CLIP_A3           True: the parts are cut to Natural Earth's outline of the country (Nepal: its claim to Kalapani, governed by India)
  FILL_A3           True: the parts are fitted to Natural Earth's outline of the country (cut to it, and the uncovered pieces given
                    to the part they touch most), so the grey neighbours meet them with no white slivers (Iraq's geoBoundaries borders)
  CONT              the continent (default "Europe")
  NE_FIX            {(Natural Earth ISO code, name): code} where Natural Earth reuses a code (Colombia: Bogotá is "CO-CUN");
                    the code may be a function of the row, where two rows share code and name (Croatia's HR-12)
  INSETS            [dict(codes, box, scale, to, frame, pad, part_box, tap, context)]: (part_box: only the part's piece inside
                    the box moves; bar_at=(lon, lat): where its scale bars start;
                    tap=False: a plain drawn frame, no square tap area (several parts: Malaysia's East
                    Malaysia); context: the neighbours' land in the box moves too (Brunei, the Kalimantan coast); bar="top": its scale bar
                    in the frame's top left instead of the bottom left)
                    parts moved (and scaled) so their box's centre lands on `to`;
                    a framed inset's part gets a square tap area the shape of its frame (dashed and shaded like an island oval)
                    (Portugal's Azores and Madeira, framed; New Zealand's Chatham Islands, 360° east across the date line,
                    unframed). The shoreline for the detail level is moved the same way.
  ISLES             [(code, (lon, lat), radius°[, lat radius°])]: a tappable oval around far islands (as Brazil's), in map coordinates;
                    or (code, "hull"[, pad°[, box]]): one shape round all the part's islands (an island group), see isle_hull
  ENCLAVES          {code: dict(a3, name, capital, kind, fill, about)}: independent countries inside the map (South
                    Africa's Lesotho and Eswatini), drawn as shapes in their `fill` colour, in Learning mode only
  LABELS            [{"ll": [lon, lat], "text": ...}]: labels on grey areas that aren't disputed (Cyprus's UK Sovereign Base Areas)
  DETAIL_LAND       "parts": the detail level's land is the parts themselves, not the shoreline file (Monaco's reclaimed land)
  NO_GREY           True: no grey neighbours (Monaco: Natural Earth's France is a coarse triangle over the sea at 2 km²)
  SIMPLIFY, DECIMALS the light map's simplify tolerance (default 0.002°) and decimals (default 3), for a city-state (Monaco)
  DETAIL_TOL        the detail level's simplify tolerance, if not 0.002° (Sweden: its archipelagos made 8 MB of tiles)
  DISPUTED          [dict(ne | shape, join | grey, name, ring)]: Natural Earth disputed areas (ne = its NAME; or shape = a unit's
                    name in the SHAPES file, for an area Natural Earth doesn't list: Moldova's Transnistria; or dispute = its id
                    on the disputes layer, data/disputes.json: Georgia's South Ossetia; cut=True: the parts are cut by it). join: added to that part
                    (governed by it), with its land edges dotted (Egypt's Hala'ib Triangle); ring: a dotted circle of that
                    radius instead, for a speck (South Korea's Dokdo); grey: its own grey, untappable area with that id,
                    dotted all round and labelled with `name` (Bir Tawil, claimed by neither Egypt nor Sudan)
  FLAG_FALLBACK     a folder in tools/downloads/<code>/ to take a part's image from when it has no flag (Egypt: coats/)
  EXTRA_ISO         {code: ISO 3166-2}: a part Natural Earth files under another country (Ukraine's Crimea and Sevastopol)
  EMBLEMS           games 5 and 6 use coats of arms (the module's FLAGS folder holds them)
  FLAGS             the flag folder in tools/downloads/<code>/, if not flags/ (Austria: flags_state/, the state flags
                    with arms, since Salzburg, Vienna and Vorarlberg share one red-white civil flag)

Run from the repo root:  python tools/build_country.py at   (or cz, pl, nl, be)
"""
import importlib
import json
import geopack  # (map files with their coordinates packed small: tools/geopack.py)
import pathlib
import sys

import math

import geopandas as gpd
import shapely
from PIL import Image
from shapely import affinity
from shapely.geometry import mapping, MultiLineString, LineString, box
from shapely.ops import unary_union, linemerge

ROOT = pathlib.Path(__file__).resolve().parent.parent
NE = ROOT / "tools" / "downloads" / "ne10"
sys.path.insert(0, str(ROOT / "tools"))
from detail import build_detail, polygonal, lines_only, land, fit_to_land  # noqa: E402

SIMPLIFY = 0.002   # these countries are small: half Germany's tolerance
FAR, FAR_ISLE = 0.035, 0.012  # (the lands beyond WINDOW, for a WIDE map: degrees, and the smallest island in square degrees)
PART_GEOM = {}     # each part's final shape (for the island hulls)
ND = 3             # decimals kept in the light map (a config's DECIMALS: 4 for Monaco and the Vatican)


def rounded(geom, nd=None):
    nd = ND if nd is None else nd
    def r(c):
        if not c:  # (an empty piece: Kyrgyzstan's coast lines, where the enclaves' edges leave a zero-length line)
            return c
        return [round(c[0], nd), round(c[1], nd)] if isinstance(c[0], (int, float)) else [r(x) for x in c if x]
    m = mapping(geom)
    return {"type": m["type"], "coordinates": r(json.loads(json.dumps(m["coordinates"])))}


def inset_tf(ins):
    """The move (and scale) of one inset: a function on geometries."""
    w, s_, e, n = ins["box"]
    cx, cy = (w + e) / 2, (s_ + n) / 2
    k = ins.get("scale", 1)
    return lambda g: affinity.translate(affinity.scale(g, k, k, origin=(cx, cy)), ins["to"][0] - cx, ins["to"][1] - cy)


def frames(cfg):
    out = []
    for ins in getattr(cfg, "INSETS", []):
        if ins.get("frame", True):
            g = inset_tf(ins)(box(*ins["box"]))
            out.append(g.buffer(ins.get("pad", 0.25), join_style=2))
    return out


def inset_scale_bars(cfg, parts=None, prefix=None):
    """A fixed scale bar for each framed inset (its own scale: the Azores are at half size), in map coordinates: two
    segments (km and miles) along the frame's bottom-left, each a round distance about a third of the frame's width."""
    out = []
    nice = lambda v: (lambda p: (5 if v / p >= 5 else 2 if v / p >= 2 else 1) * p)(10 ** math.floor(math.log10(v)))
    for ins in getattr(cfg, "INSETS", []):
        if not ins.get("frame", True):
            continue
        k = ins.get("scale", 1)
        w0, s0, e0, n0 = ins["box"]
        km_per_deg = 111.32 * math.cos(math.radians((s0 + n0) / 2))  # along the original latitude
        fw, fs, fe, fn = inset_tf(ins)(box(*ins["box"])).buffer(ins.get("pad", 0.25), join_style=2).bounds
        target = (fe - fw) * 0.34 / k * km_per_deg  # km for a third of the frame
        x0, step = fw + (fe - fw) * 0.06, (fn - fs) * 0.07
        if parts and not ins.get("part_box"):  # start no further left than the islands themselves (the frame's edge can run off the screen)
            x0 = max(x0, min(parts[f"{prefix}-{c}"].bounds[0] for c in ins["codes"] if f"{prefix}-{c}" in parts))
        if ins.get("bar_at"):  # (where the km bar starts, in the box's empty part: Temotu's lay on Vanikoro)
            x0 = ins["bar_at"][0]
        for i, (unit, per_km) in enumerate((("km", 1), ("mi", 1 / 1.609344))):
            d = nice(target * per_km)
            length = d / per_km / km_per_deg * k
            y = (fn - (fn - fs) * 0.1 - i * step) if ins.get("bar") == "top" else (fs + (fn - fs) * 0.08 + (1 - i) * step)  # bar="top": above the land
            if ins.get("bar_at"):
                y = ins["bar_at"][1] - i * step
            out.append({"from": [round(x0, 4), round(y, 4)], "to": [round(x0 + length, 4), round(y, 4)], "label": f"{d:g} {unit}"})
    return out


def land_poly(cfg, code):
    """The shoreline's land for the detail level, with the insets' land moved like their parts."""
    lp = land(code, cfg.DETAIL)
    extra = [inset_tf(ins)(land(code, ins["box"])) for ins in getattr(cfg, "INSETS", [])]
    return polygonal(unary_union([lp] + extra)) if extra else lp


def dkey(x):
    """A DISPUTED entry's key: its Natural Earth NAME, its name in the SHAPES file, or its id on the disputes layer."""
    return x.get("ne") or x.get("shape") or x["dispute"]


def disputed_areas(cfg):
    if not getattr(cfg, "DISPUTED", None):
        return {}
    d = gpd.read_file(NE / "ne_10m_admin_0_disputed_areas.geojson")
    out = {}
    for x in cfg.DISPUTED:
        if x.get("dispute"):  # the disputes layer's own shape (data/disputes.json; Georgia's South Ossetia, which Natural Earth doesn't list)
            from shapely.geometry import shape as _shape
            ds = {e["id"]: e for e in json.loads((ROOT / "data" / "disputes.json").read_text(encoding="utf8"))}
            out[x["dispute"]] = polygonal(shapely.make_valid(_shape(geopack.unpack(ds[x["dispute"]]["shape"]))))
            continue
        if x.get("shape"):  # an area that's a unit of the SHAPES file instead (Moldova's Transnistria, which Natural Earth doesn't list)
            g = gpd.read_file(ROOT / "tools" / "downloads" / cfg.__name__.split("_")[0] / cfg.SHAPES["file"])
            out[x["shape"]] = polygonal(shapely.make_valid(unary_union(list(g[g[cfg.SHAPES["name"]] == x["shape"]].geometry))))
            continue
        # (ne = the area's NAME; brk, if given, picks among areas sharing a name: Western Sahara's two sides are both "W. Sahara")
        out[x["ne"]] = polygonal(d[(d["NAME"] == x["ne"]) & ((d["BRK_NAME"] == x["brk"]) if "brk" in x else True)].geometry.iloc[0])
    return out


def build_set(cfg, parts, dl_code, out_code, enclaves=None, prefix=None):
    """parts: {id: polygon}. Adds the grey neighbours, cleans and simplifies the coverage, finds the lines, builds the
    detail level. Returns the shapes file and, per part, coastal / borders / anchorLL."""
    a0 = gpd.read_file(NE / "ne_10m_admin_0_countries.geojson")
    enclaves = enclaves or {}
    areas = dict(parts, **enclaves)
    dsp = disputed_areas(cfg)
    grey_dsp = {}
    for x in getattr(cfg, "DISPUTED", []):
        if x.get("grey"):
            grey_dsp[x["grey"]] = dsp[dkey(x)]
    skip = {cfg.A3} | set(getattr(cfg, "ALSO_A3", [])) | {e["a3"] for e in getattr(cfg, "ENCLAVES", {}).values()} | set(getattr(cfg, "EXTRA_A3", {}).values())
    country = unary_union(list(areas.values()) + list(grey_dsp.values()))
    fr = unary_union(frames(cfg)) if frames(cfg) else None
    names, win0 = {}, box(*cfg.WINDOW)
    win = box(*cfg.WIDE) if getattr(cfg, "WIDE", None) else win0
    ctx_boxes = [box(*i["box"]) for i in getattr(cfg, "INSETS", []) if i.get("context")]
    near = a0.intersects(win) if not ctx_boxes else (a0.intersects(win) | a0.intersects(unary_union(ctx_boxes)))
    for _, r in a0[near].iterrows():
        a3 = r["ADM0_A3"]
        if a3 in skip or getattr(cfg, "NO_GREY", False):  # (NO_GREY: Natural Earth's neighbours too coarse to draw at a city-state's scale)
            continue
        g = polygonal(polygonal(r.geometry).intersection(win).difference(country))
        if fr is not None:
            g = polygonal(g.difference(fr))
        for ins in getattr(cfg, "INSETS", []):  # the neighbours' land inside a "context" inset moves with it
            if ins.get("context"):
                fi = inset_tf(ins)(box(*ins["box"])).buffer(ins.get("pad", 0.25), join_style=2)
                piece = polygonal(polygonal(r.geometry).intersection(box(*ins["box"])))
                if not piece.is_empty:
                    g = polygonal(unary_union([g, polygonal(inset_tf(ins)(piece).intersection(fi).difference(country))]))
        g = unary_union([p for p in getattr(g, "geoms", [g]) if p.area > min(0.002, win.area / 200)])  # (scraps; smaller for a city-state's window)
        if not g.is_empty:
            areas["T-" + a3] = polygonal(g)
            names["T-" + a3] = r["NAME"]
    for x in getattr(cfg, "DISPUTED", []):  # grey disputed areas (Bir Tawil): their own untappable shape
        if x.get("grey"):
            areas[x["grey"]] = grey_dsp[x["grey"]]
            names[x["grey"]] = x["name"]
    areas = {k: polygonal(g) for k, g in areas.items()}  # (only polygons: a cut can leave lines or points behind)
    keys = [k for k in areas if not areas[k].is_empty]
    geo = shapely.coverage_clean([areas[k] for k in keys], gap_width=0.002, snapping_distance=0.0001)
    geo = shapely.coverage_simplify([polygonal(g) for g in geo], SIMPLIFY)
    if win is not win0:  # (beyond WINDOW: plainer; the two meet on its straight edges)
        plain = shapely.coverage_simplify(list(geo), FAR)
        geo = [polygonal(unary_union([polygonal(g.intersection(win0))] + [q for q in getattr(polygonal(p.difference(win0)), "geoms", [polygonal(p.difference(win0))])
                                                                          if q.area > FAR_ISLE or q.distance(win0) < 1e-6])) for g, p in zip(geo, plain)]
    geo = {k: polygonal(shapely.set_precision(polygonal(g), 10 ** -ND)) for k, g in zip(keys, geo)}
    borders = []
    for i, a in enumerate(keys):
        for b in keys[i + 1:]:
            A, B = geo[a].bounds, geo[b].bounds
            if A[0] > B[2] or B[0] > A[2] or A[1] > B[3] or B[1] > A[3]:
                continue
            borders += lines_only(geo[a].boundary.intersection(geo[b].boundary))
    bu = unary_union(borders)
    coast = lines_only(unary_union([g.boundary for g in geo.values()]).difference(bu.buffer(1e-7)).difference(win.exterior.buffer(0.01)))
    disputed, labels = [], []
    if dsp:
        coast_b = unary_union(coast).buffer(0.01) if coast else None
        for x in cfg.DISPUTED:
            g = dsp[dkey(x)]
            if x.get("ring"):
                c = g.centroid
                disputed.append(LineString(c.buffer(x["ring"], quad_segs=12).exterior.coords))
            else:
                edge = g.boundary if coast_b is None else g.boundary.difference(coast_b)
                disputed += lines_only(shapely.simplify(edge, SIMPLIFY))
            if x.get("grey"):
                p = shapely.maximum_inscribed_circle(g, 0.01).coords[0]
                labels.append({"ll": [round(p[0], 3), round(p[1], 3)], "text": x["name"]})
        borders = lines_only(unary_union(borders).difference(unary_union(disputed).buffer(0.003)))
    # (the insets' frames aren't drawn as lines: each framed inset's part gets a square tap area the same shape, below)
    merged = lambda ls: linemerge(ls) if ls else MultiLineString([])
    # (DETAIL_LAND "parts": the parts themselves are the land: Monaco, whose reclaimed Fontvieille the shoreline file lacks)
    lp_detail = polygonal(unary_union(list(parts.values()))) if getattr(cfg, "DETAIL_LAND", None) == "parts" else land_poly(cfg, dl_code)
    detail = build_detail(areas, dl_code, cfg.DETAIL, name=out_code, land_poly=lp_detail, tol=getattr(cfg, "DETAIL_TOL", 0.002), prec=min(0.0002, 10 ** -ND))
    out = {"type": "FeatureCollection",
           "features": [{"type": "Feature", "id": k, "geometry": rounded(g)} for k, g in geo.items() if not g.is_empty],
           "borders": rounded(merged(borders)), "coast": rounded(merged(coast)), "detail": detail}
    if disputed:
        out["disputed"] = rounded(merged(disputed))  # drawn dotted (js/mapview.js), even with Borders off
    labels += getattr(cfg, "LABELS", [])  # other grey areas' labels (Cyprus's UK bases)
    if labels:
        out["labels"] = labels
    shaded = [x["grey"] for x in getattr(cfg, "DISPUTED", []) if x.get("grey") and x.get("shade")]
    if shaded:
        out["shaded"] = shaded  # grey areas drawn a darker grey (Western Sahara's Sahrawi-controlled zone)
    plain = [inset_tf(i)(box(*i["box"])).buffer(i.get("pad", 0.25), join_style=2) for i in getattr(cfg, "INSETS", [])
             if i.get("frame", True) and i.get("tap") is False]
    if plain:  # frames with no tap area, drawn straight by the app (as Spain's Canaries)
        out["frames"] = [[[round(x, 3), round(y, 3)] for x, y in f.exterior.coords] for f in plain]
    bars = inset_scale_bars(cfg, parts, prefix)
    if bars:
        out["scaleBars"] = bars  # the insets' own fixed scale bars
    # "coastal" means on the sea: the outer edge of all the land in the window (enclosed lakes such as the IJsselmeer,
    # Lake Geneva or Lake Constance are holes inside it, so their shores don't count), not the window's own edge
    land_all = unary_union(list(geo.values()))
    sea_edge = unary_union([LineString(p.exterior.coords) for p in getattr(land_all, "geoms", [land_all])]).difference(win.exterior.buffer(0.01))
    coast_u = sea_edge.buffer(1e-4) if not sea_edge.is_empty and not getattr(cfg, "LANDLOCKED", False) else None
    extra = {}
    for k, g in geo.items():
        if k in parts or k in enclaves:
            nb = sorted({names[j] for j, h in geo.items() if j.startswith("T-") and g.boundary.intersection(h.boundary).length > 0.01})
            PART_GEOM[k] = g
            extra[k] = {"coastal": bool(coast_u is not None and g.boundary.intersection(coast_u).length > 0.03), "borders": nb}
            main = max(getattr(g, "geoms", [g]), key=lambda p: p.area)
            # (also when the centre is near an edge or a hole: the app's spherical centre can fall just outside, e.g. Gyeonggi's in Seoul)
            # (and when far islands pull the whole part's centre off its mainland: Ho Chi Minh City's Côn Đảo, 2025)
            if not main.contains(main.centroid) or main.boundary.distance(main.centroid) < 0.05 or not main.buffer(-0.02).contains(g.centroid):
                # (inside the full-detail shape too: the light shape can smooth over a bay the detail level keeps, so the
                # anchor would be in the sea there: Muharraq's, 2026-12-20)
                full = areas[k] if k in areas else main
                if lp_detail is not None and not lp_detail.is_empty and full.intersects(lp_detail):
                    full = full.intersection(lp_detail)
                both = polygonal(main.intersection(full))
                both = max(getattr(both, "geoms", [both]), key=lambda p: p.area) if not both.is_empty else main
                p = shapely.maximum_inscribed_circle(both, min(0.01, math.sqrt(both.area) / 50)).coords[0]  # (tolerance: a 50 m building's is metres)
                extra[k]["anchorLL"] = [round(p[0], ND), round(p[1], ND)]
    return out, extra


def flag(src, dst):
    im = Image.open(src).convert("RGBA")
    bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
    Image.alpha_composite(bg, im).convert("RGB").save(dst, "WEBP", quality=88)


def isle_hull(cfg, g, pad=None, within=None):
    """A tap area round all of a part's islands: their convex hull, grown by `pad` degrees (1.5% of the map's width by
    default). The part's mainland (its largest piece, if 8% of the map's width or more: tappable by itself) and the islets
    within 1% of the width of it are left out; `within` (a box) keeps only the islands inside it (Nicaragua's Corn Islands)."""
    W = cfg.WINDOW[2] - cfg.WINDOW[0]
    pad = pad or 0.015 * W
    polys = list(getattr(g, "geoms", [g]))
    ext = lambda q: max(q.bounds[2] - q.bounds[0], q.bounds[3] - q.bounds[1])
    main = max(polys, key=lambda q: q.area)
    if ext(main) >= 0.08 * W:
        near = main.buffer(0.01 * W)
        polys = [q for q in polys if q is not main and not near.contains(q.representative_point())]
    if within:
        polys = [q for q in polys if box(*within).contains(q.representative_point())]
    if not polys:
        return None
    h = unary_union(polys).convex_hull.buffer(pad, 6).simplify(pad * 0.08)
    ring = [[round(x, 3), round(y, 3)] for x, y in h.exterior.coords[:-1]]
    c = h.centroid
    return {"center": [round(c.x, 3), round(c.y, 3)], "ring": ring}


def make_items(cfg, table, facts, prefix, flag_dir, flag_key, extra, cap_ll_cache, moved=None):
    import capitals
    out_flags = ROOT / "data" / "flags" / flag_key
    out_flags.mkdir(parents=True, exist_ok=True)
    items, missing = [], []
    for code, row in table.items():
        iso = f"{prefix}-{code}"
        src = flag_dir / f"{row.get('flagIso', cfg.A2 + '-' + code)}.png"
        if not src.exists() and getattr(cfg, "FLAG_FALLBACK", None):  # no flag: its emblem instead (Egypt's Cairo and Luxor)
            src = flag_dir.parent / cfg.FLAG_FALLBACK / src.name
        if src.exists():
            flag(src, out_flags / f"{iso}.webp")
        cap = row.get("capital", "")
        it = {"iso": iso, "id": iso, "name": row["name"], "names": list(dict.fromkeys([row["name"]] + row.get("names", []))),
              "capitals": ([cap] + row.get("capAlt", [])) if cap else [], "cont": [getattr(cfg, "CONT", "Europe")], "car": False, "a2": iso,
              "info": {"abbr": code, "kind": row.get("kind", ""), "pop": row["pop"], "popYear": row.get("popYear", cfg.POP_YEAR),
                       "area": round(row["area"]), "flag": src.exists(), "facts": facts.get(code, {}),
                       **({"capNote": row["capNote"]} if row.get("capNote") else {}),
                       **{k: v for k, v in extra.get(iso, {}).items() if k != "anchorLL"}},
              "flagKey": f"{flag_key}/{iso}"}
        if "anchorLL" in extra.get(iso, {}):
            it["anchorLL"] = extra[iso]["anchorLL"]
        if row.get("notTypo"):
            it["notTypo"] = row["notTypo"]
        lls = []
        for c in it["capitals"][:1] + row.get("capAlso", []):  # split capitals (Poland) get a dot each
            if c not in cap_ll_cache:
                cap_ll_cache[c] = cfg.CAP_LL.get(c) or capitals.find(c, a2=cfg.A2)
            if cap_ll_cache[c]:
                ll = cap_ll_cache[c]
                if moved and code in moved:  # a part in an inset: its capital moves with it
                    pt = moved[code](shapely.Point(ll))
                    ll = [round(pt.x, 3), round(pt.y, 3)]
                lls.append(ll)
            else:
                missing.append(c)
        it["capLL"] = lls
        isles = [{"center": list(c), "ring": [[round(c[0] + r[0] * math.cos(a), 3), round(c[1] + (r[1] if len(r) > 1 else r[0] * 0.75) * math.sin(a), 3)]
                                              for a in [i * math.pi / 12 for i in range(24)]]}
                 for k, c, *r in getattr(cfg, "ISLES", []) if k == code and table is cfg.PARTS and c != "hull"]
        for k, c, *r in getattr(cfg, "ISLES", []):  # one shape round a whole island group (Kiribati's Gilberts), not an oval each
            if k == code and c == "hull" and table is cfg.PARTS and iso in PART_GEOM:
                h = isle_hull(cfg, PART_GEOM[iso], *r)
                if h:
                    isles.append(h)
        for ins in getattr(cfg, "INSETS", []):  # a framed inset: its tap area is the frame itself, drawn dashed and shaded
            if code in ins["codes"] and ins.get("frame", True) and ins.get("tap", True) and table is cfg.PARTS:
                fr = inset_tf(ins)(box(*ins["box"])).buffer(ins.get("pad", 0.25), join_style=2)
                w, s_, e, n = fr.bounds
                isles.append({"center": [round((w + e) / 2, 3), round((s_ + n) / 2, 3)], "square": True,
                              "ring": [[round(w, 3), round(s_, 3)], [round(e, 3), round(s_, 3)], [round(e, 3), round(n, 3)], [round(w, 3), round(n, 3)]]})
        if isles:
            it["isles"] = isles
        items.append(it)
    if missing:
        print("  capitals not found:", missing)
    by_area = sorted(items, key=lambda c: -c["info"]["area"])
    for it in items:
        it["info"]["areaRank"] = by_area.index(it) + 1
        it["info"]["of"] = len(items)
    return sorted(items, key=lambda s: s["name"])


def write(code, fc, items):
    (ROOT / "data" / f"{code}-states.json").write_text(geopack.dumps(fc, separators=(",", ":")), encoding="utf8")
    (ROOT / "data" / f"{code}-parts.json").write_text(json.dumps(items, ensure_ascii=False, indent=0), encoding="utf8")
    print(f"  wrote data/{code}-states.json and data/{code}-parts.json: {len(items)} parts;",
          sum(it["info"]["flag"] for it in items), "flags;", len(fc["detail"]["tiles"]) if fc.get("detail") else 0, "detail tiles")


def main(code):
    global SIMPLIFY, ND
    cfg = importlib.import_module(f"{code}_facts")
    SIMPLIFY, ND = getattr(cfg, "SIMPLIFY", SIMPLIFY), getattr(cfg, "DECIMALS", ND)  # (a city-state needs finer lines)
    dl = ROOT / "tools" / "downloads" / code
    prefix = cfg.A2
    a1 = gpd.read_file(NE / "ne_10m_admin_1_states_provinces.geojson")
    rows = a1[a1["adm0_a3"] == cfg.A3]
    parts = {}
    for _, r in rows.iterrows():
        c = getattr(cfg, "NE_FIX", {}).get((r["iso_3166_2"], r["name"])) or r["iso_3166_2"].split("-", 1)[1]
        if callable(c):  # two rows with the same code and name (Croatia's Požega-Slavonia is filed as a second Brod-Posavina)
            c = c(r)
        if c in getattr(cfg, "DROP", ()) or r["iso_3166_2"].split("-", 1)[0] != prefix:
            continue
        parts[f"{prefix}-{c}"] = polygonal(r.geometry)
    for c, a3 in getattr(cfg, "EXTRA_A3", {}).items():  # a part that's its own "country" in Natural Earth (Åland)
        parts[f"{prefix}-{c}"] = polygonal(unary_union(list(a1[a1["adm0_a3"] == a3].geometry)))
    for c, iso in getattr(cfg, "EXTRA_ISO", {}).items():  # a part Natural Earth files under another country (Crimea, Sevastopol)
        parts[f"{prefix}-{c}"] = polygonal(unary_union(list(a1[a1["iso_3166_2"] == iso].geometry)))
    if getattr(cfg, "SHAPES", None):  # the parts from another file, dissolved by groups (Latvia's planning regions)
        sh = cfg.SHAPES
        g = gpd.read_file(dl / sh["file"])
        g["geometry"] = shapely.make_valid(g.geometry.values)  # (the Philippines' geoBoundaries file has a few invalid rings)
        names = set(g[sh["name"]])
        want = [n for ns in sh["groups"].values() for n in ns] + list(sh.get("skip", []))
        missing, unused = [n for n in want if n not in names], sorted(names - set(want))
        if missing or unused:
            sys.exit(f"SHAPES: names not in {sh['file']}: {missing}; names not in any group: {unused}")
        parts = {f"{prefix}-{c}": polygonal(unary_union(list(g[g[sh['name']].isin(ns)].geometry))) for c, ns in sh["groups"].items()}
    for c, a in getattr(cfg, "ADD", {}).items():  # a part cut from another file out of the part it sits in (Iraq's Halabja,
        # from OpenStreetMap's district, out of Sulaymaniyah: no boundaries file has the 19th governorate of 2025 yet)
        g = gpd.read_file(dl / a["file"])
        piece = polygonal(shapely.make_valid(unary_union(list(g[g[a["field"]] == a["value"]].geometry))))
        host = f"{prefix}-{a['within']}"
        parts[f"{prefix}-{c}"] = polygonal(piece.intersection(parts[host]))
        parts[host] = polygonal(parts[host].difference(piece))
    if getattr(cfg, "CARVE", False):  # overlapping parts: each cut out of the larger ones round it (OpenStreetMap's Akmola Region has
        # no hole for Astana; the cleaning would give the overlap to the region and leave the city empty)
        order = sorted(parts, key=lambda k: parts[k].area)
        for i, small in enumerate(order):
            for big in order[i + 1:]:
                if parts[big].intersects(parts[small]) and parts[big].intersection(parts[small]).area > 1e-6:
                    parts[big] = polygonal(parts[big].difference(parts[small]))
    if getattr(cfg, "CLIP_A3", False):  # cut to Natural Earth's outline of the country: claimed areas another country governs
        # (Nepal's official map of 2020 includes Kalapani, which India governs) fall to the neighbour, and the disputes layer's card
        a0c = gpd.read_file(NE / "ne_10m_admin_0_countries.geojson")
        outline = polygonal(unary_union(list(a0c[a0c["ADM0_A3"].isin([cfg.A3, *getattr(cfg, "ALSO_A3", [])])].geometry)))
        parts = {k: polygonal(v.intersection(outline)) for k, v in parts.items()}
    if getattr(cfg, "FILL_A3", False):  # fitted to Natural Earth's outline of the country, so the grey neighbours meet the parts with
        # no white slivers (Iraq: geoBoundaries' borders and Natural Earth's differ by up to a few km): cut to the outline, and
        # each piece of the outline no part covers goes to the part it touches most
        a0c = gpd.read_file(NE / "ne_10m_admin_0_countries.geojson")
        outline = polygonal(unary_union(list(a0c[a0c["ADM0_A3"].isin([cfg.A3, *getattr(cfg, "ALSO_A3", [])])].geometry)))
        parts = {k: polygonal(v.intersection(outline)) for k, v in parts.items()}
        left = outline.difference(unary_union(list(parts.values())))
        for piece in getattr(left, "geoms", [left]):
            if piece.geom_type != "Polygon" or piece.area < 1e-7:
                continue
            best = max(parts, key=lambda k: (piece.buffer(1e-4).intersection(parts[k]).area, -parts[k].distance(piece)))
            parts[best] = polygonal(unary_union([parts[best], piece]))
    if getattr(cfg, "MIN_PIECE", 0):  # specks in the source left off (a 100 m² slip in Bangladesh's Rangpur, on the Brahmaputra)
        parts = {k: polygonal(unary_union([q for q in getattr(v, "geoms", [v]) if q.area >= cfg.MIN_PIECE])) for k, v in parts.items()}
    for b in getattr(cfg, "CUT", []):  # cut at a border the data doesn't have (Morocco's regions at 27°40'N, Western Sahara)
        parts = {k: polygonal(v.difference(box(*b))) for k, v in parts.items()}
    if getattr(cfg, "CLIP", None):  # far islands left off (South Africa's Prince Edward Islands)
        boxes = cfg.CLIP if isinstance(cfg.CLIP[0], (list, tuple)) else [cfg.CLIP]  # one box, or several
        keep = unary_union([box(*b) for b in boxes])
        parts = {k: polygonal(v.intersection(keep)) for k, v in parts.items()}
    for x in getattr(cfg, "DISPUTED", []):  # a grey area that overlaps the parts (South Ossetia over Shida Kartli and its neighbours): cut out
        if x.get("grey") and x.get("cut"):
            g = disputed_areas(cfg)[dkey(x)]
            parts = {k: polygonal(v.difference(g)) for k, v in parts.items()}
    for x in getattr(cfg, "DISPUTED", []):  # governed by a part: joined to it (Hala'ib to the Red Sea, Dokdo to North Gyeongsang)
        if x.get("join"):
            k = f"{prefix}-{x['join']}"
            parts[k] = polygonal(unary_union([parts[k], disputed_areas(cfg)[dkey(x)]]))
    moved = {}
    for ins in getattr(cfg, "INSETS", []):
        for c in ins["codes"]:
            k = f"{prefix}-{c}"
            if ins.get("part_box"):  # only the part's islands inside the box move (Chile's Easter Island, Valparaíso's)
                b = box(*ins["box"])
                parts[k] = polygonal(unary_union([parts[k].difference(b), inset_tf(ins)(parts[k].intersection(b))]))
                continue
            moved[c] = inset_tf(ins)
            parts[k] = polygonal(moved[c](parts[k]))
    for new, members in getattr(cfg, "MERGE", {}).items():  # parts merged since Natural Earth's data (South Korea, July 2026)
        parts[f"{prefix}-{new}"] = polygonal(unary_union([parts.pop(f"{prefix}-{m}") for m in members]))
    assert set(parts) == {f"{prefix}-{c}" for c in cfg.PARTS}, sorted(set(parts) ^ {f"{prefix}-{c}" for c in cfg.PARTS})
    if getattr(cfg, "FIT_LIGHT", False):
        # the shoreline's land near the country, less the neighbours' land (so none of it is grown into the parts)
        a0 = gpd.read_file(NE / "ne_10m_admin_0_countries.geojson")
        here = unary_union(list(parts.values()))
        others = unary_union([polygonal(g) for g, a3 in zip(a0.geometry, a0["ADM0_A3"]) if a3 != cfg.A3 and a3 not in getattr(cfg, "ALSO_A3", []) and g.intersects(here.buffer(0.1))])
        lp = polygonal(land(code, cfg.DETAIL).intersection(here.buffer(0.05)).difference(others))
        parts = fit_to_land(parts, lp)
    total = sum(p["pop"] for p in cfg.PARTS.values())
    print(f"  population {total:,} ({cfg.POP_SOURCE}: {cfg.TOTAL:,}) {'OK' if abs(total - cfg.TOTAL) <= getattr(cfg, "TOTAL_TOL", 0) else 'MISMATCH'}")
    cache = {}
    enc = {}
    if getattr(cfg, "ENCLAVES", None):
        a0 = gpd.read_file(NE / "ne_10m_admin_0_countries.geojson")
        for c, e in cfg.ENCLAVES.items():
            enc[f"{prefix}-{c}"] = polygonal(a0[a0["ADM0_A3"] == e["a3"]].geometry.iloc[0])
            for k in parts:  # Natural Earth's provinces can overlap the enclave's outline a little
                parts[k] = polygonal(parts[k].difference(enc[f"{prefix}-{c}"]))
    fc, extra = build_set(cfg, parts, code, code, enc, prefix)
    items = make_items(cfg, cfg.PARTS, cfg.FACTS, prefix, dl / getattr(cfg, "FLAGS", "flags"), code, extra, cache, moved)
    if enc:  # the enclaves: independent countries, in Learning mode only, filled in their colour
        world = {c["iso"]: c for c in json.loads((ROOT / "data" / "countries.json").read_text(encoding="utf8"))}
        for c, e in cfg.ENCLAVES.items():
            iso, w = f"{prefix}-{c}", world[e["a3"]]
            it = {"iso": iso, "id": iso, "name": e["name"], "names": [e["name"]] + e.get("names", []), "capitals": [e["capital"]],
                  "cont": [getattr(cfg, "CONT", "Europe")], "car": False, "a2": iso, "capLL": [],
                  "info": {"kind": e["kind"], "enclave": True, "fill": e["fill"], "pop": w["info"]["pop"], "popYear": "2025",
                           "area": round(w["info"].get("area") or e.get("area", 0)), "flag": True, "facts": {"about": e["about"]},
                           **{k: v for k, v in extra.get(iso, {}).items() if k != "anchorLL"}},
                  "flagKey": e["a3"]}
            if "anchorLL" in extra.get(iso, {}):
                it["anchorLL"] = extra[iso]["anchorLL"]
            items.append(it)
        items.sort(key=lambda s: s["name"])
    write(code, fc, items)
    s2 = getattr(cfg, "SET2", None)
    if s2:  # the second set, dissolved from the first
        p2 = {f"{s2['prefix']}-{g}": unary_union([parts[f"{prefix}-{m}"] for m in members]) for g, members in s2["groups"].items()}
        fc2, extra2 = build_set(cfg, p2, code, s2["code"])
        total2 = sum(p["pop"] for p in s2["parts"].values())
        print(f"  {s2['code']} population {total2:,} {'OK' if total2 == cfg.TOTAL else 'MISMATCH'}")
        write(s2["code"], fc2, make_items(cfg, s2["parts"], s2["facts"], s2["prefix"], dl / "flags", code, extra2, cache))


if __name__ == "__main__":
    main(sys.argv[1])
