"""The World features games' data (World_features_games.md, F4, F5, F6): seas, islands, and deserts and other regions,
each a family of the same Find / Name games as the lakes (tools/build_lakes_game.py), with its own sets.

  data/seas-game.json     the seas, gulfs and bays: no shapes of its own (they're Earth mode's, data/earth/seas.json,
                          picked by name), only each one's names, kind, ocean and sets
  data/islands-game.json  islands and island groups, from Natural Earth's geography regions (public domain)
  data/regions-game.json  deserts, peninsulas, plateaus, plains and basins, mountain ranges: the same source

Within a set no two shapes overlap much (a tap must mean one answer): a shape mostly inside a bigger one of the same set
is left out of that set (the Libyan Desert is in the Sahara).

Run from the repo root:  python tools/build_features_game.py [--commercial]
Needs tools/downloads/ne10/regions (ne_10m_geography_regions_polys) and geopandas + shapely.
"""
import json
import pathlib
import re
import sys

import geopandas as gpd
from shapely import make_valid, set_precision, simplify
from shapely.geometry import Point, mapping, shape
from shapely.ops import unary_union

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import geopack  # noqa: E402
import sources  # noqa: E402


def plain(g):
    """a shape as GeoJSON with lists, not tuples (geopack packs only lists)"""
    return json.loads(json.dumps(mapping(g)))

ROOT = pathlib.Path(__file__).resolve().parent.parent
DL = ROOT / "tools" / "downloads"
if not (DL / "ne10" / "regions").exists():  # (a git worktree: the downloads live in the main folder)
    DL = ROOT.parent / "Geography_Game" / "tools" / "downloads"
TOL = 0.01  # degrees (about 1 km), as the lakes
CREDIT = "Natural Earth (public domain)"

# ---------- seas ----------
SEA_NAMES = {  # Natural Earth's local names, in English
    "Golfo de California": "Gulf of California", "Bahía de Campeche": "Bay of Campeche", "Golfe du Lion": "Gulf of Lion",
    "Golfo de Panamá": "Gulf of Panama", "Golfo de Tehuantepec": "Gulf of Tehuantepec", "Golfo de Guayaquil": "Gulf of Guayaquil",
    "Golfo San Jorge": "San Jorge Gulf", "Golfo San Matías": "San Matías Gulf", "Golfo Corcovado": "Corcovado Gulf",
    "Golfo de Penas": "Gulf of Penas", "Baia de Maputo": "Maputo Bay", "Bo Hai": "Bohai Sea", "Gulf of Olen‘k": "Gulf of Olenyok",
}
SEA_ALT = {"Sea of Japan": ["East Sea"], "Persian Gulf": ["Arabian Gulf", "The Gulf"], "Bohai Sea": ["Bo Hai"],
           "Laccadive Sea": ["Lakshadweep Sea"], "Gulf of Lion": ["Golfe du Lion"], "Gulf of California": ["Sea of Cortez"],
           "Mediterranean Sea": ["Mediterranean"], "Caribbean Sea": ["Caribbean"]}
SEA_SKIP = {"Inner Seas", "Inner Sea", "Scotia Sea", "Boca Grande", "Baia de Maputo", "St. Helena Bay"}  # odd or tiny pieces
MED = {"Mediterranean Sea", "Adriatic Sea", "Aegean Sea", "Tyrrhenian Sea", "Ionian Sea", "Ligurian Sea", "Balearic Sea",
       "Sea of Crete", "Alboran Sea", "Gulf of Sidra", "Golfe du Lion", "Gulf of Gabès"}


def seas():
    src = geopack.load(ROOT / "data" / "earth" / "seas.json")
    items = []
    for f in src["features"]:
        p = f["properties"]
        ne = p["name"]
        if p.get("lake") or ne in SEA_SKIP:
            continue
        name = SEA_NAMES.get(ne, ne)
        names = [name] + SEA_ALT.get(name, [])
        if p["kind"] == "Ocean" and name.split()[0] in ("North", "South"):
            names.append(name.replace(" Ocean", ""))  # "North Atlantic"
        elif p["kind"] in ("Sea", "Ocean") and name.endswith((" Sea", " Ocean")) and not name.startswith("Sea of"):
            names.append(name.rsplit(" ", 1)[0])  # "Adriatic", "Indian"
        sets = []
        if p["kind"] == "Ocean": sets.append("oceans")
        else:
            if p["rank"] <= 2: sets.append("big")
            if ne in MED: sets.append("med")
            if p["kind"] in ("Gulf", "Bay") and p["rank"] <= 4: sets.append("gulfs")
            sets.append("all")
        items.append({"id": "SEA-" + re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-"), "ne": ne, "name": name, "names": names,
                      "cont": [], "anchorLL": p.get("label"), "kind": p["kind"], "area": round(p["area"] or 0, -2),
                      "ocean": p.get("ocean"), "deepest": p.get("deepest"), "sets": sets})
    assert len({i["id"] for i in items}) == len(items), "two seas with one id"
    return {"items": items, "src": "data/earth/seas.json", "credit": CREDIT}


# ---------- straits (F4): as areas ----------
# Earth mode's 37 straits (data/earth/straits.json: points with facts) are the "famous" set; each one's area is Natural
# Earth's marine polygon of that name where it has one, else the water within a distance of its point (land cut away,
# the piece round the point kept). "All": those and Natural Earth's other straits, channels and sounds.
STRAIT_NE = {"Straits of Florida": "Florida Strait", "Strait of Singapore": "Singapore Strait"}
STRAIT_SKIP = {"Saint Lawrence River", "Minto Inlet", "Canal Perigoso", "Canal do Sul", "Canal do Norte", "Seno Skyring", "Seno Otway",
               "Ronne Entrance", "George VI Sound", "McMurdo Sound", "Bransfield Strait"}


def straits(missing):
    from shapely import STRtree
    marine = json.loads((DL / "earth" / "ne_10m_geography_marine_polys.geojson").read_text(encoding="utf8"))["features"]
    marine = {(f["properties"].get("name_en") or f["properties"]["name"]): f for f in marine
              if f["properties"]["featurecla"] in ("strait", "channel", "sound") and f["geometry"]}
    famous = geopack.load(ROOT / "data" / "earth" / "straits.json")["straits"]
    land = gpd.read_file(DL / "ne10" / "ne_10m_admin_0_countries.geojson")
    ltree = STRtree(list(land.geometry))
    land_cont = list(land["CONTINENT"])
    # the continents a strait touches: Natural Earth's continent outlines (a country's continent would put the
    # Mozambique Channel in Europe, France having Mayotte, and the Bosporus only in Asia)
    rg = gpd.read_file(DL / "ne10" / "regions" / "ne_10m_geography_regions_polys.shp")
    rg = rg[rg.FEATURECLA == "Continent"]
    ctree = STRtree([make_valid(g) for g in rg.geometry])
    cont_of = [{"Australia": "Oceania"}.get(n, n) for n in rg["NAME"].str.title()]

    def around(ll, km):
        pt = Point(ll)
        circ = pt.buffer(km / 111.0)  # (a circle in degrees: a little wide east-west away from the Equator, which is fine)
        near = [land.geometry.iloc[i] for i in ltree.query(circ)]
        water = circ.difference(unary_union([make_valid(g) for g in near])) if near else circ
        parts = getattr(water, "geoms", [water])
        return min(parts, key=lambda g: g.distance(pt))

    def conts(g):
        hits = [cont_of[i] for i in ctree.query(g.buffer(0.3), predicate="intersects")]
        if not [c for c in hits if c in CONT.values()]:  # (islands: the outlines leave them out; then the countries' own)
            hits = [land_cont[i] for i in ltree.query(g.buffer(0.3), predicate="intersects")]
        return sorted({c for c in hits if c in CONT.values()})

    feats, items, done = [], [], set()
    def add(name, geom, kind, extra, sets):
        g = set_precision(simplify(make_valid(geom), 0.005, preserve_topology=True), 0.001)
        if g.geom_type == "GeometryCollection":
            g = unary_union([x for x in g.geoms if x.geom_type in ("Polygon", "MultiPolygon")])
        if g.is_empty:
            missing.append(f"straits: {name} empty"); return
        big = max(g.geoms, key=lambda x: x.area) if g.geom_type == "MultiPolygon" else g
        ip = big.representative_point()
        iid = "ST-" + slug(name)
        names = [name] + [n for n in short_names(name)]
        m = re.match(r"^(Strait|Straits) of (.*)$", name)
        if m: names.append(m.group(2) + " Strait")
        feats.append({"type": "Feature", "id": iid, "geometry": plain(g)})
        items.append({"id": iid, "iso": iid, "name": name, "names": list(dict.fromkeys(names)), "cont": conts(g),
                      # (Earth mode's point where it's in the water of the area; some are on a shore: then a point inside)
                      "anchorLL": extra["ll"] if extra.get("ll") and g.contains(Point(extra["ll"])) else [round(ip.x, 3), round(ip.y, 3)],
                      "kind": kind, "sets": sets,
                      **{k: extra[k] for k in ("links", "between", "width", "fact") if extra.get(k)}, "_g": g})
        done.add(name)
    for st in famous:
        ne = STRAIT_NE.get(st["name"], st["name"])
        if ne in marine and shape(marine[ne]["geometry"]).area > 0.01:  # (Natural Earth's Drake Passage is a sliver)
            geom = shape(marine[ne]["geometry"])
        else:
            w = re.search(r"([\d,.]+) km", st.get("width") or "")
            km = max(40.0, min(400.0, 1.2 * float(w.group(1).replace(",", "")))) if w else 60.0
            geom = around(st["ll"], km)
        add(st["name"], geom, st.get("kind", "Strait"), st, ["famous", "all"])
        done.add(ne)
    for name, f in marine.items():
        if name in done or name in STRAIT_SKIP or f["properties"]["scalerank"] > 7 or shape(f["geometry"]).area < 0.01:
            continue
        add(name, shape(f["geometry"]), f["properties"]["featurecla"].capitalize(), {}, ["all"])
    # within "all", a famous strait inside a bigger area (Dover in the English Channel) keeps its own: the bigger one goes
    keep = []
    fam = [i for i in items if "famous" in i["sets"]]
    for i in items:
        if "famous" not in i["sets"] and any(i["_g"].intersection(j["_g"]).area > 0.2 * j["_g"].area for j in fam):
            i["sets"].remove("all")
            print(f"    all: {i['name']} left out (round a famous strait)")
    for i in items:
        del i["_g"]
    pairs = [(f, i) for f, i in zip(feats, items) if i["sets"]]
    return {"type": "FeatureCollection", "features": [f for f, _ in pairs], "items": [i for _, i in pairs], "credit": CREDIT}


# ---------- islands and regions (Natural Earth's geography regions) ----------
CONT = {"Asia": "Asia", "Oceania": "Oceania", "North America": "North America", "Africa": "Africa", "Europe": "Europe",
        "South America": "South America", "Antarctica": "Antarctica"}
OPEN_SEA = {  # the "Seven seas" ones: their continent by hand
    "Seychelles": "Africa", "Azores": "Europe", "Maldive Islands": "Asia", "Andaman Islands": "Asia", "Nicobar Islands": "Asia",
    "Kerguelen Islands": "Africa", "Mauritius Island": "Africa", "South Georgia": "South America", "Mascarene Islands": "Africa",
    "Chagos Archipelago": "Asia", "Middle Andaman": "Asia", "South Andaman Island": "Asia", "North Andaman Island": "Asia",
    "Great Nicobar Island": "Asia", "Laccadive Islands": "Asia",
}
RENAME = {
    "Mainland Tasmania": "Tasmania", "Hainan Island": "Hainan", "Halmahera Island": "Halmahera", "Seram Island": "Seram",
    "Palawan Island": "Palawan", "Bangka Island": "Bangka", "Galapagos Islands": "Galápagos Islands", "Zanzibar Archipelago": "Zanzibar",
    "Mauritius Island": "Mauritius", "Madeira Island": "Madeira", "Okinawa Island": "Okinawa", "Japan": "Japanese archipelago",
    "Hawaii": "Hawaiʻi (Big Island)", "Maldive Islands": "Maldives", "Bahama Islands": "Bahamas", "horn of Africa": "Horn of Africa",
    "Nullabor Plain": "Nullarbor Plain", "Pamir mountains": "Pamir Mountains", "Amazon basin": "Amazon Basin",
    "Congo basin": "Congo Basin", "Murray–Darling basin": "Murray–Darling Basin", "Ahag": "Ahaggar Mountains",
    "Yucatan Peninsula": "Yucatán Peninsula", "Kola": "Kola Peninsula", "Absheron peninsula": "Absheron Peninsula",
    "Tuamotus": "Tuamotu Islands", "Pemba Island": "Pemba", "Phuket": "Phuket",
}
ALT = {"Great Britain": ["Britain"], "Hispaniola": ["Haiti and the Dominican Republic"], "Sri Lanka": ["Ceylon"],
       "Taiwan": ["Formosa"], "Falkland Islands": ["Malvinas", "Falklands"], "Bioko": ["Fernando Po"], "Sulawesi": ["Celebes"],
       "Galápagos Islands": ["Galápagos", "Galapagos"], "Hawaiʻi (Big Island)": ["Hawaii", "Big Island"],
       "Rub' al Khali": ["Empty Quarter"], "Iberian Peninsula": ["Iberia"], "Indian subcontinent": ["South Asia"],
       "Mainland Southeast Asia": ["Indochina"], "Anatolia": ["Asia Minor"], "Himalayas": ["Himalaya"],
       "Kyzyl Kum": ["Kyzylkum"], "Karakum Desert": ["Kara Kum"], "Taklamakan": ["Taklamakan Desert"],
       "Nullarbor Plain": ["Nullarbor"], "Mallorca": ["Majorca"], "Zealand": ["Sjælland"], "Corsica": ["Corse"],
       "Sardinia": ["Sardegna"], "Sicily": ["Sicilia"], "Svalbard": ["Spitsbergen"]}
KIND = {"Island": "Island", "Island group": "Island group", "Desert": "Desert", "Plateau": "Plateau", "Basin": "Basin",
        "Pen/cape": "Peninsula", "Peninsula": "Peninsula", "Plain": "Plain", "Lowland": "Lowland", "Tundra": "Plain",
        "Range/mtn": "Mountain range", "Geoarea": "Region", "Wetlands": "Wetland", "Depression": "Depression"}

LARGEST_ISLANDS = 30
NOT_ISLANDS = {"Labrador", "Nova Scotia", "Peloponnese"}  # peninsulas (the Peloponnese only by a canal)
GROUPS = ["Hawaiian Islands", "Canary Islands", "Azores", "Galapagos Islands", "British Isles", "Japan", "Philippines",
          "Svalbard", "Maldive Islands", "Cape Verde", "Seychelles", "Aleutian Islands", "Kuril Islands", "Balearic Islands",
          "Faroe Islands", "Falkland Islands", "Cyclades", "Outer Hebrides", "Shetland Islands", "Orkney Islands",
          "Andaman Islands", "Bahama Islands", "Greater Antilles", "Lesser Antilles", "Ryukyu Islands", "Solomon Islands",
          "Society Islands", "Marquesas Islands", "Mascarene Islands", "Comoros", "Fiji", "Vanuatu", "Tonga", "Samoan Islands",
          "Novaya Zemlya", "Franz Josef Land", "New Siberian Islands", "Canadian Arctic Archipelago", "Spratly Islands",
          "Kerguelen Islands", "Nicobar Islands", "Tuamotus", "Marshall Islands", "Mariana Islands", "New Zealand",
          "Maluku Islands", "Greater Sunda Islands", "Lesser Sunda Islands", "Severnaya Zemlya", "Alexander Archipelago"]
FAMOUS = ["Iceland", "Sri Lanka", "Cuba", "Jamaica", "Ireland", "Great Britain", "Sicily", "Sardinia", "Corsica", "Crete",
          "Cyprus", "Malta", "Mallorca", "Ibiza", "Tenerife", "Madeira Island", "Bali", "Phuket", "Zanzibar Archipelago",
          "Socotra", "Mauritius Island", "Taiwan", "Hainan Island", "Sakhalin", "Mainland Tasmania", "Long Island",
          "Puerto Rico", "Trinidad", "Hispaniola", "Madagascar", "Greenland", "Spitsbergen", "Lesbos", "Rhodes", "Gotland",
          "Zealand", "Lofoten", "Kodiak Island", "Vancouver Island", "Wrangel Island", "South Georgia", "Pitcairn Island",
          "Bioko", "Okinawa Island", "Tahiti", "Hawaii", "Java", "Honshu", "Borneo", "New Guinea"]

DESERT_SKIP = {"Punjab", "Caatinga", "Big Bend", "Jabal as Sawdä’"}
PENINSULA_SKIP = {"Cape Cà Mau", "Cape Zhelaniya", "Cape Chelyuskin", "Mainland Southeast Asia", "Enugu Nigeria"}
PENINSULA_ADD = {"Iberian Peninsula", "Anatolia", "Jutland"}
PLATEAU_SKIP = {"Iberian Peninsula", "Stanovoy Range", "Grande Sertão Veredas National Park", "Kolyma Mountains"}
PLAIN_CLASSES = {"Basin", "Plain", "Lowland", "Tundra", "Wetlands"}
PLAIN_ADD = {"Patagonia", "Mesopotamia", "Sudd"}
PLAIN_SKIP = {"Jabal Nafüsah", "Laurentides", "North-Estonian Coastal Plain", "Iwembere Steppe", "Chaco Boreal", "Chaco Austral"}


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def short_names(name):
    """the name without its kind word, as typed answers ("Gobi", "Kamchatka", "Canary")"""
    out = []
    m = re.match(r"^(.*?) (Island|Islands|Desert|Peninsula|Plateau|Mountains|Range|Basin|Plain|Archipelago|Highlands)$", name)
    if m and len(m.group(1)) > 2 and not m.group(1).endswith(" of"):
        out.append(m.group(1))
    return out


def regions_source():
    g = gpd.read_file(DL / "ne10" / "regions" / "ne_10m_geography_regions_polys.shp")
    g["km2"] = g.to_crs("ESRI:54034").area / 1e6  # (an equal-area projection)
    g["nm"] = g["NAME_EN"].fillna(g["NAME"])
    return g


def merged(g, cls, name):
    """one feature's shape: every Natural Earth piece of that class and name (the Brazilian Highlands are two)"""
    rows = g[(g.FEATURECLA.isin(cls if isinstance(cls, (set, list)) else [cls])) & (g.nm == name)]
    return rows, unary_union([make_valid(x) for x in rows.geometry]), float(rows.km2.sum())


def build(g, picks, prefix, missing, tol=TOL):
    """picks: [(ne class(es), ne name, [sets])] -> features, items (one per name)"""
    feats, items, seen = [], {}, {}
    for cls, ne, sets in picks:
        if ne in seen:
            items[seen[ne]]["sets"] = sorted(set(items[seen[ne]]["sets"]) | set(sets))
            continue
        rows, geom, km2 = merged(g, cls, ne)
        if not len(rows):
            missing.append(f"{prefix}: no Natural Earth {cls} named {ne!r}")
            continue
        g2 = set_precision(simplify(geom, tol, preserve_topology=True), 0.001)
        if g2.geom_type == "GeometryCollection":
            g2 = unary_union([p for p in g2.geoms if p.geom_type in ("Polygon", "MultiPolygon")])
        if g2.is_empty:
            missing.append(f"{prefix}: {ne} empty after simplifying")
            continue
        r = rows.iloc[0]
        region = r.REGION
        cont = [CONT[region]] if region in CONT else [OPEN_SEA[ne]] if ne in OPEN_SEA else []
        if not cont:
            missing.append(f"{prefix}: {ne}: no continent ({region})")
        name = RENAME.get(ne, ne)
        names = [name] + ALT.get(name, []) + short_names(name)
        names = list(dict.fromkeys(names))
        big = max(g2.geoms, key=lambda p: p.area) if g2.geom_type == "MultiPolygon" else g2
        ip = big.representative_point()
        iid = prefix + slug(name)
        feats.append({"type": "Feature", "id": iid, "geometry": plain(g2)})
        seen[ne] = iid
        items[iid] = {"id": iid, "iso": iid, "name": name, "names": names, "cont": cont,
                      "anchorLL": [round(ip.x, 3), round(ip.y, 3)], "kind": KIND.get(r.FEATURECLA, r.FEATURECLA),
                      "area": int(round(km2, -2 if km2 < 100000 else -3)), "wd": r.WIKIDATAID if isinstance(r.WIKIDATAID, str) and r.WIKIDATAID else None, "sets": list(sets),
                      "_g": geom}
    # within a set, no two shapes overlap much: a shape more than 40% inside a bigger one of the set leaves the set
    for s in sorted({s for i in items.values() for s in i["sets"]}):
        members = sorted([i for i in items.values() if s in i["sets"]], key=lambda i: -i["_g"].area)
        kept = []
        for i in members:
            gi = i["_g"]
            over = next((k for k in kept if gi.intersection(k["_g"]).area > 0.4 * gi.area), None)
            if over:
                i["sets"].remove(s)
                print(f"    {s}: {i['name']} left out (inside {over['name']})")
            else:
                kept.append(i)
    out = []
    for f in feats:
        i = items[f["id"]]
        del i["_g"]
        if i["sets"]:
            out.append((f, i))
    return [f for f, _ in out], [i for _, i in out]


def islands(g, missing):
    isl = g[(g.FEATURECLA == "Island") & (g.REGION != "Antarctica") & ~g.nm.isin(NOT_ISLANDS)].sort_values("km2", ascending=False)
    picks = [("Island", ne, ["largest"]) for ne in isl.nm.head(LARGEST_ISLANDS)]
    picks += [("Island group", ne, ["groups"]) for ne in GROUPS]
    picks += [({"Island", "Island group"}, ne, ["famous"]) for ne in FAMOUS]
    feats, items = build(g, picks, "ISL-", missing)
    return {"type": "FeatureCollection", "features": feats, "items": items, "credit": CREDIT}


def regions(g, missing):
    ok = g[g.REGION != "Antarctica"]
    by = lambda cls, rank: ok[ok.FEATURECLA.isin(cls) & (ok.SCALERANK <= rank)].sort_values("km2", ascending=False)  # noqa: E731
    picks = [("Desert", ne, ["deserts"]) for ne in by(["Desert"], 5).nm if ne not in DESERT_SKIP]
    picks += [(["Pen/cape", "Peninsula", "Plateau", "Geoarea"], ne, ["peninsulas"])
              for ne in list(by(["Pen/cape"], 5).nm) + list(by(["Peninsula"], 1).nm) + sorted(PENINSULA_ADD)
              if ne not in PENINSULA_SKIP and (ne in PENINSULA_ADD or float(ok[ok.nm == ne].km2.sum()) >= 1000)]
    picks += [("Plateau", ne, ["plateaus"]) for ne in by(["Plateau"], 4).nm if ne not in PLATEAU_SKIP]
    picks += [(PLAIN_CLASSES | {"Geoarea"}, ne, ["plains"]) for ne in list(by(PLAIN_CLASSES, 4).nm) + sorted(PLAIN_ADD)
              if ne not in PLAIN_SKIP]
    picks += [("Range/mtn", ne, ["ranges"]) for ne in by(["Range/mtn"], 2).nm]
    feats, items = build(g, picks, "RG-", missing, 0.02)  # (big, vague shapes: coarser)
    return {"type": "FeatureCollection", "features": feats, "items": items, "credit": CREDIT}


def write(path, obj, commercial, label):
    path.write_text(geopack.dumps(obj), encoding="utf8", newline="\n")
    sources.record(path, ["naturalearth"], commercial)
    sets = {}
    for i in obj["items"]:
        for s in i["sets"]:
            sets[s] = sets.get(s, 0) + 1
    print(f"{len(obj['items'])} {label} -> {path.name} ({path.stat().st_size // 1024} KB)  " + ", ".join(f"{k}: {v}" for k, v in sets.items()))


def main():
    commercial = sources.commercial_flag()
    missing = []
    write(ROOT / "data" / "seas-game.json", seas(), commercial, "seas")
    write(ROOT / "data" / "straits-game.json", straits(missing), commercial, "straits")
    g = regions_source()
    write(ROOT / "data" / "islands-game.json", islands(g, missing), commercial, "islands")
    write(ROOT / "data" / "regions-game.json", regions(g, missing), commercial, "regions")
    for m in missing:
        print("  !", m)


if __name__ == "__main__":
    main()
