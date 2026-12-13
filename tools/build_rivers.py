"""Rivers, in much more detail (World_features_games.md, F2): Natural Earth's 1:10m rivers and lake centrelines plus its
detailed regional sets for Europe, North America and Australia (all public domain): about 8,000 pieces, 2,900 named.

  data/rivers-game.json        the Rivers games: each named river as one answer (its pieces joined: a river's name can
                               repeat on other continents, so the pieces are grouped by name and nearness, or by their
                               Wikidata id), with its length (measured on the lines, so shorter than the books'),
                               countries, continents, the capitals it flows through and the sets it's in
(Earth mode's rivers when zoomed in come from HydroSHEDS instead: tools/build_hydro.py.)

Run from the repo root:  python tools/build_rivers.py [--commercial]
Needs tools/downloads/features/ne_10m_rivers_* (lake_centerlines, europe, north_america, australia) and
tools/downloads/ne10/ne_10m_admin_0_countries.geojson; geopandas + shapely.
"""
import json
import math
import pathlib
import re
import sys

import geopandas as gpd
from shapely import STRtree, set_precision
from shapely.geometry import box, MultiLineString, Point, mapping
from shapely.ops import linemerge, unary_union

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import earth4_facts as F  # noqa: E402
import geopack  # noqa: E402
import sources  # noqa: E402


def plain(g):
    """a shape as GeoJSON with lists, not tuples (geopack packs only lists)"""
    return json.loads(json.dumps(mapping(g)))

ROOT = pathlib.Path(__file__).resolve().parent.parent
DL = ROOT / "tools" / "downloads"
if not (DL / "features" / "ne_10m_rivers_australia").exists():  # (a git worktree: the downloads live in the main folder)
    DL = ROOT.parent / "Geography_Game" / "tools" / "downloads"
FILES = ["ne_10m_rivers_lake_centerlines", "ne_10m_rivers_europe", "ne_10m_rivers_north_america", "ne_10m_rivers_australia"]
TOL = 0.01      # degrees: the game's lines (about 1 km)
NEAR = 0.6      # degrees: pieces of one name closer than this are one river
CAP_KM = 6      # a capital within this of a river: the river flows through it
CREDIT = "Natural Earth (public domain)"
SHOW = {"Amazonas": "Amazon", "Paraná": "Paraná", "Ob'": "Ob", "Huang": "Yellow River", "Chang Jiang": "Yangtze", "Syr Dar": "Syr Darya"}
ALT = {"Amazon": ["Amazonas"], "Yellow River": ["Huang He", "Huang"], "Yangtze": ["Chang Jiang", "Yangzi"], "Ganges": ["Ganga"],
       "Danube": ["Donau", "Duna", "Dunav"], "Rhine": ["Rhein", "Rhin"], "Nile": ["Nil"], "Congo": ["Zaire"], "Ob": ["Ob'"],
       "Mekong": ["Mekong River"], "Vistula": ["Wisła", "Wisla"], "Tagus": ["Tajo", "Tejo"], "Dnieper": ["Dnipro", "Dnepr"]}


def km_of(geom):
    """a line's length on the Earth (haversine on its points), km"""
    def one(coords):
        s = 0.0
        for (x0, y0), (x1, y1) in zip(coords, coords[1:]):
            p0, p1 = math.radians(y0), math.radians(y1)
            a = math.sin((p1 - p0) / 2) ** 2 + math.cos(p0) * math.cos(p1) * math.sin(math.radians(x1 - x0) / 2) ** 2
            s += 2 * 6371 * math.asin(min(1, math.sqrt(a)))
        return s
    return sum(one(list(g.coords)) for g in getattr(geom, "geoms", [geom]))


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-") or "river"


def lines_of(g):
    if g.geom_type == "LineString": return [g]
    if g.geom_type == "MultiLineString": return list(g.geoms)
    return [p for x in getattr(g, "geoms", []) for p in lines_of(x)]


def load():
    rows = []
    for i, f in enumerate(FILES):
        g = gpd.read_file(DL / "features" / f / f"{f}.shp")
        for r in g.itertuples():
            if r.geometry is None or r.geometry.is_empty:
                continue
            ne = (getattr(r, "name_en", None) if isinstance(getattr(r, "name_en", None), str) else None) or (r.name if isinstance(r.name, str) else None)
            alt = r.name_alt if isinstance(getattr(r, "name_alt", None), str) else None
            wd = r.wikidataid if isinstance(getattr(r, "wikidataid", None), str) and r.wikidataid else None
            local = r.name if isinstance(r.name, str) else None
            rows.append({"src": i, "name": (ne or "").strip(), "local": local, "alt": alt, "wd": wd, "rank": int(r.scalerank), "geom": r.geometry,
                         "cla": r.featurecla})
    return rows


def group(rows):
    """named pieces -> rivers: by Wikidata id where there is one, then by name and nearness"""
    named = [r for r in rows if r["name"]]
    by = {}
    for r in named:
        by.setdefault(r["name"], []).append(r)
    rivers = []
    for name, rs in by.items():
        # clusters: pieces sharing a Wikidata id, or within NEAR of each other
        parent = list(range(len(rs)))
        def find(i):
            while parent[i] != i:
                parent[i] = parent[parent[i]]; i = parent[i]
            return i
        tree = STRtree([r["geom"] for r in rs])
        for i, r in enumerate(rs):
            for j in tree.query(r["geom"].buffer(NEAR)):
                if j != i and (r["wd"] is None or rs[j]["wd"] is None or r["wd"] == rs[j]["wd"]) and r["geom"].distance(rs[j]["geom"]) < NEAR:
                    parent[find(i)] = find(int(j))
        for i, r in enumerate(rs):
            if r["wd"]:
                for j, s in enumerate(rs):
                    if s["wd"] == r["wd"] and r["geom"].distance(s["geom"]) < WD_NEAR:  # (Natural Earth's ids are
                        parent[find(j)] = find(i)                                          # sometimes on far namesakes)
        cl = {}
        for i, r in enumerate(rs):
            cl.setdefault(find(i), []).append(r)
        for members in cl.values():
            rivers.append({"ne": name, "pieces": members})
    return rivers


WD_NEAR = 4  # degrees: pieces sharing a Wikidata id but further apart than this are kept apart
PREFER = {"Severn": "GBR", "Thames": "GBR", "Shannon": "IRL"}  # which of the namesakes keeps the plain name


def unclash(items, feats, known):
    """Rivers sharing a name (the Colorado of the USA and of Argentina): the most important keeps the name, the others
    get their country after it, "Mackenzie (Australia)"; a second river of the same name in the same country is left out."""
    order = {"great": 0, "major": 1, "capitals": 2, "more": 3}
    by = {}
    for it in items:
        by.setdefault(it["name"], []).append(it)
    drop = set()
    for name, its in by.items():
        if len(its) < 2:
            continue
        its.sort(key=lambda i: (PREFER.get(name) not in i["countries"], min(order[s] for s in i["sets"]), i["rank"], -i["km"]))
        seen = {}
        for it in its[1:]:
            iso = next((c for c in it["countries"] if c not in its[0]["countries"]), it["countries"][0])
            label = f"{name} ({known[iso]['name']})"
            if label in seen or iso in its[0]["countries"] and len(it["countries"]) == 1:
                drop.add(it["id"]); continue
            seen[label] = 1
            it["name"] = label
            if name not in it["names"]: it["names"].insert(0, name)
    return [i for i in items if i["id"] not in drop], [f for f in feats if f["id"] not in drop]


def split_paraguay(rows):
    """Natural Earth's "Paraná River" line is the lower Paraná and, past their meeting near Corrientes, the Paraguay River
    up to its source. Cut it there: the part upstream (north) of the meeting is the Paraguay, the rest joins the Paraná."""
    out = []
    north = box(-63, -27.28, -54, -10)
    for r in rows:
        if r["name"] == "Paraná River" and r["geom"].intersects(north):
            up, down = r["geom"].intersection(north), r["geom"].difference(north)
            out.append(dict(r, name="Paraná", geom=down, wd="Q127892"))
            out.append(dict(r, name="Paraguay", local="Paraguay", alt="Río Paraguay;Rio Paraguai", geom=up, wd=None))
        else:
            out.append(r)
    return out


def main():
    commercial = sources.commercial_flag()
    rows = load()
    print(f"{len(rows)} pieces, {sum(1 for r in rows if r['name'])} named")
    world = gpd.read_file(DL / "ne10" / "ne_10m_admin_0_countries.geojson")
    known = {c["iso"]: c for c in json.loads((ROOT / "data" / "countries.json").read_text(encoding="utf8"))}
    world = world[world["ADM0_A3"].isin(known)]
    ctree = STRtree(list(world.geometry)); cisos = list(world["ADM0_A3"])
    caps = [(Point(ll), name, c["iso"]) for c in known.values() for name, ll in zip(c.get("capitals", []), c.get("capLL", []))]

    rows = split_paraguay(rows)
    rivers = group(rows)
    # a great river's facts go to the longest river of its name (the Nile's main stem, not a far-off namesake)
    best_of = {}
    for rv in rivers:
        for p in rv["pieces"]:
            f = F.RIVERS.get(rv["ne"]) or F.RIVERS.get(p.get("local"))
            if f:
                rv["_km"] = rv.get("_km") or km_of(unary_union([q["geom"] for q in rv["pieces"]]))
                if f["name"] not in best_of or rv["_km"] > best_of[f["name"]]["_km"]: best_of[f["name"]] = rv
                break
    items, feats, used = [], [], set()
    for rv in rivers:
        ps = rv["pieces"]
        u = unary_union([p["geom"] for p in ps])
        geom = linemerge(u) if u.geom_type == "MultiLineString" else u
        rank = min(p["rank"] for p in ps)
        main_src = any(p["src"] == 0 for p in ps)
        km = km_of(geom)
        if km < 15:
            continue
        name = SHOW.get(rv["ne"], rv["ne"])
        if name.endswith(" River") and name != "Yellow River" and " Fork " not in name:
            name = name[:-6]  # "Paraná River" -> "Paraná", like the others
        isos = sorted({cisos[i] for i in ctree.query(geom) if world.geometry.iloc[i].intersects(geom)})
        if name == "Grande" and "USA" in isos:
            name = "Rio Grande"
        names = [name] + ALT.get(name, [])
        for p in ps:
            if p["alt"]:
                names += [a.strip() for a in re.split(r"[;,/]", p["alt"]) if a.strip()]
        m = re.match(r"^(.*) River$", name) or re.match(r"^River (.*)$", name) or re.match(r"^Rio (.*)$", name)
        if m: names.append(m.group(1))
        names = list(dict.fromkeys(n for n in names if n))
        cont = sorted({k for iso in isos for k in known[iso].get("cont", [])})
        if not cont:
            continue  # (a river outside the countries we know)
        through = [(nm, iso) for pt, nm, iso in caps if geom.distance(pt) * 111 < CAP_KM]
        longest = max(lines_of(geom), key=lambda l: l.length)
        mid = longest.interpolate(0.5, normalized=True)
        base = "RV-" + slug(name)
        iid, k = base, 2
        while iid in used:
            iid = f"{base}-{k}"; k += 1
        used.add(iid)
        fact = F.RIVERS.get(rv["ne"]) or next((F.RIVERS[p["local"]] for p in ps if p.get("local") in F.RIVERS), None)
        if fact and best_of.get(fact["name"]) is not rv:
            fact = None  # (another, longer river of that name has the facts)
        sets = []
        if fact: sets.append("great")
        if through and (rank <= 10 or main_src): sets.append("capitals")
        if main_src and rank <= 5: sets.append("major")
        if main_src and rank <= 8 or fact: sets.append("more")
        if not sets:
            continue
        simple = set_precision(geom.simplify(TOL, preserve_topology=False), 0.001)
        if simple.is_empty:
            continue
        item = {"id": iid, "iso": iid, "name": name, "names": names, "cont": cont, "anchorLL": [round(mid.x, 3), round(mid.y, 3)],
                "rank": rank, "km": int(round(km, -1)), "countries": isos, "caps": [nm for nm, _ in through], "sets": sets,
                "wd": next((p["wd"] for p in ps if p["wd"]), None)}
        if fact:
            item.update({k: fact[k] for k in ("length", "flow", "basin", "mouth", "fact") if fact.get(k)})
        items.append(item)
        feats.append({"type": "Feature", "id": iid, "geometry": plain(simple)})
    items, feats = unclash(items, feats, known)
    out = ROOT / "data" / "rivers-game.json"
    out.write_text(geopack.dumps({"type": "FeatureCollection", "features": feats, "items": items, "credit": CREDIT}), encoding="utf8", newline="\n")
    sources.record(out, ["naturalearth"], commercial)
    counts = {}
    for i in items:
        for s in i["sets"]: counts[s] = counts.get(s, 0) + 1
    print(f"{len(items)} rivers -> {out.name} ({out.stat().st_size // 1024} KB)  {counts}")
    missing = [k for k in F.RIVERS if not any(i.get("fact") == F.RIVERS[k].get("fact") for i in items)]
    if missing: print("  ! great rivers not found:", missing)


if __name__ == "__main__":
    main()
