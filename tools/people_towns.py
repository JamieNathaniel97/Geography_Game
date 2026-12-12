"""History games, people: birth and death places as towns (the user, 2026-12-05: "some location names are long and too
specific, like their hospital name: it should be a town name").

Wikidata's place of birth (P19) or death (P20) is sometimes a building, an estate, a street or a neighbourhood (the
Apostolic Palace, the Führerbunker, UCLA Ronald Reagan Medical Center, 668 St. Cloud Road, Greenwich Village). For each
such place this walks up "located in the administrative territorial entity" (P131) to the first town or city (an
instance of a subclass of human settlement, Q486972, that isn't a neighbourhood or city district) and uses its name and
coordinates instead. Places that are already a town are left alone; places with no town above them within a few
steps are left alone and printed, for a hand fix in TOWN_FIX below.

Used by tools/build_people.py (apply), and on its own on the shipped file (keeps the portraits and everything else):
    python tools/people_towns.py          rewrites data/people.json's bp/bll and dp/dll where a town was found
Source: Wikidata (CC0). Lookups cached in tools/downloads/people/towns.json.
"""
import json, pathlib, re, sys, time, urllib.parse, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
DL = ROOT / "tools" / "downloads" / "people"
CACHE = DL / "towns.json"
ENDPOINT = "https://query.wikidata.org/sparql"
UA = {"User-Agent": "GaiaQuestBuild/1.0 (map quiz data build; offline geography app)", "Accept": "application/sparql-results+json"}

# by hand, where the walk finds nothing sensible: the place's Wikidata id -> [town name, lon, lat]
TOWN_FIX = {
}
# neighbourhood, city district, borough, quarter, ward, suburb: settlements by Wikidata's classes, but not towns
NOT_TOWN = ["Q123705", "Q2983893", "Q1394476", "Q5195043", "Q188509", "Q15715406", "Q17343829", "Q19953632"]
# a place that is any of these is a town whatever else it is (Rome is a comune and a big city as well as other things):
# city, town, village, municipality, big city, capital, county-level city of China, comune of Italy, commune of France, municipality of Germany
TOWN = ["Q515", "Q3957", "Q532", "Q15284", "Q1549591", "Q5119", "Q1070990", "Q747074", "Q484170", "Q262166"]
# never stepped up to: wider areas named like towns (and they're not what a person is "from")
WIDE = re.compile(r"^(Metropolitan City of|Metropolis of|Métropole|Greater |Canton of|Province of|Region )|(County|Prefecture|metropolitan area| district|Municipality|Region)$")
# the walk's answer renamed: a borough or a wide name to the city everyone knows
LABEL_FIX = {"City of Westminster": "London", "Royal Borough of Kensington and Chelsea": "London", "London Borough of Camden": "London",
             "Bangkok Noi": "Bangkok", "Tanglin": "Singapore", "Chiyoda": "Tokyo", "Moto-Akasaka": "Tokyo", "Beşiktaş": "Istanbul",
             "Classical Athens": "Athens", "Maryina Roshcha District": "Moscow", "Taitō-ku": "Tokyo", "Charlottenburg borough": "Berlin",
             "Dvortsovy Municipal Okrug": "Saint Petersburg", "Üsküdar": "Istanbul", "Vicente López Partido": "Olivos"}


def sparql(q):
    url = ENDPOINT + "?" + urllib.parse.urlencode({"query": q, "format": "json"})
    for t in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
                return json.load(r)["results"]["bindings"]
        except Exception as e:  # (429s and timeouts: wait and retry)
            print("   retry", e); time.sleep(5 * (t + 1))
    raise SystemExit("Wikidata didn't answer")


API = "https://www.wikidata.org/w/api.php"


def entities(ids):
    """The Wikidata API's entities (50 a call): it stays up when the query service is down (2026-12-05: rate-limited)."""
    out = {}
    for i in range(0, len(ids), 50):
        url = API + "?" + urllib.parse.urlencode({"action": "wbgetentities", "ids": "|".join(ids[i:i + 50]), "props": "labels|claims",
                                                  "languages": "en", "format": "json"})
        for t in range(6):
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA["User-Agent"]}), timeout=60) as r:
                    out.update(json.load(r).get("entities", {})); break
            except Exception as e:
                print("   retry", e); time.sleep(5 * (t + 1))
        time.sleep(0.3)
    return out


def claims(e, prop):
    return [c["mainsnak"]["datavalue"]["value"] for c in e.get("claims", {}).get(prop, []) if c["mainsnak"].get("datavalue")]


def lookup(qids):
    """{qid: {"town": bool, "label": str, "ll": [lon, lat] or None, "up": [parent qids]}} for the places, from each
    place's classes (P31), coordinates (P625), parents (P131) and label; a class is a town if its subclass-of chain
    (P279, walked here, up to 8 steps) reaches human settlement and no neighbourhood or district."""
    cache = json.loads(CACHE.read_text(encoding="utf8")) if CACHE.exists() else {}
    places, classes = cache.setdefault("places", {}), cache.setdefault("classes", {})
    todo = [q for q in qids if q not in places]
    if todo:
        E = entities(todo)
        for q in todo:
            e = E.get(q, {})
            c = claims(e, "P625")
            places[q] = {"label": e.get("labels", {}).get("en", {}).get("value"), "ll": [round(c[0]["longitude"], 4), round(c[0]["latitude"], 4)] if c else None,
                         "up": [v["id"] for v in claims(e, "P131")], "cls": [v["id"] for v in claims(e, "P31")]}
        CACHE.write_text(json.dumps(cache, ensure_ascii=False), encoding="utf8")
        print(f"   looked up {len(todo)} places")
    # the classes' parents, fetched until every chain ends or reaches 8 steps
    parents = cache.setdefault("parents", {})
    level = {c for q in qids for c in places[q]["cls"]}
    for _ in range(8):
        need = sorted(c for c in level if c not in parents)
        if need:
            E = entities(need)
            for c in need: parents[c] = [v["id"] for v in claims(E.get(c, {}), "P279")]
        level = {p for c in level for p in parents.get(c, [])}
        if not level: break
    CACHE.write_text(json.dumps(cache, ensure_ascii=False), encoding="utf8")
    memo = {}
    def reaches(c, roots, seen=None):  # (the class's subclass-of chain reaches one of the roots)
        key = (c, roots)
        if key in memo: return memo[key]
        seen = seen or set()
        if c in seen: return False
        seen.add(c)
        r = c in roots or any(reaches(p, roots, seen) for p in parents.get(c, []))
        memo[key] = r; return r
    strong, settle, nt = frozenset(TOWN), frozenset(["Q486972"]), frozenset(NOT_TOWN)
    out = {}
    for q, d in places.items():
        cls = d["cls"]
        town = any(reaches(c, strong) for c in cls) or (any(reaches(c, settle) for c in cls) and not any(reaches(c, nt) for c in cls))
        out[q] = {"town": town, "label": d["label"], "ll": d["ll"], "up": d["up"]}
    return out


def towns(qids):
    """{place qid: [town label, ll] or None (already a town, or nothing found)}."""
    info = lookup(qids)
    level = set(qids)
    for _ in range(4):  # (up to 4 steps up the chain)
        ups = {u for q in level for u in info[q]["up"] if u not in info}
        if not ups: break
        info = lookup(list(ups))
        level = {u for q in level for u in info[q]["up"]}
    out = {}
    for q in qids:
        if q in TOWN_FIX: out[q] = [TOWN_FIX[q][0], TOWN_FIX[q][1:]]; continue
        if info.get(q, {}).get("town"): out[q] = None; continue
        seen, frontier, hit = {q}, [q], None
        for _ in range(4):
            nxt = [u for f in frontier for u in info.get(f, {}).get("up", []) if u not in seen]
            hit = next((u for u in nxt if info.get(u, {}).get("town") and info[u]["ll"] and info[u]["label"] and not WIDE.search(info[u]["label"])), None)
            if hit or not nxt: break
            seen.update(nxt); frontier = nxt
        out[q] = [LABEL_FIX.get(info[hit]["label"], info[hit]["label"]), info[hit]["ll"]] if hit else None
    return out


def place_ids():
    """{person id: (birth place qid, death place qid)} from the people build's cached queries (the first row, as it keeps)."""
    ids = {}
    for f in sorted(DL.glob("*.json")):
        if f.name == CACHE.name: continue
        for r in json.loads(f.read_text(encoding="utf8"))["results"]["bindings"]:
            pid = r["p"]["value"].rsplit("/", 1)[1]
            if pid not in ids:
                ids[pid] = tuple(r[k]["value"].rsplit("/", 1)[1] if k in r else None for k in ("bp", "dp")), (r.get("bpLabel", {}).get("value"), r.get("dpLabel", {}).get("value"))
    return ids


def apply(people):
    """Rewrites bp/bll and dp/dll in place where the place is a building, estate, street or neighbourhood; only where the
    name is still Wikidata's own (a hand fix in build_people.FIXES wins)."""
    ids = place_ids()
    need = sorted({q for (b, d), _ in ids.values() for q in (b, d) if q})
    T = towns(need)
    changed, left = [], []
    for p in people:
        if p["id"] not in ids: continue
        (bq, dq), (bl, dl) = ids[p["id"]]
        for q, lab, kn, kl in ((bq, bl, "bp", "bll"), (dq, dl, "dp", "dll")):
            if not q or p.get(kn) != lab: continue
            t = T.get(q)
            if t and t[0] != lab:
                changed.append(f"{p['name']}: {lab} -> {t[0]}"); p[kn] = t[0]; p[kl] = t[1]
    print(f"towns: {len(changed)} places changed to their town")
    return changed + by_hand(people)


# ---- by hand (the user, 2026-12-12: "places too specific: Napoleon died on St Helena, you put the building only;
# George Washington's birthplace listed as his own memorial; Maida Vale"). The walk above misses places whose parent
# is an island or a county (Longwood House, the Birthplace National Monument) and districts Wikidata calls
# settlements (Maida Vale). Every person's places were listed and checked by hand (jobs/EVENING2_REVIEW.md, N2).
# A district inside a big city becomes the city; a building, estate, street, parish or hospital becomes its town. The
# old name stays as a detail on the card ("London (Maida Vale)"). Separate towns (Beverly Hills, Bromley, Downe,
# Neuilly-sur-Seine) and islands, seas and rivers (people who died there) are left as they are.
CITY = {"London": [-0.1276, 51.5072], "New York City": [-74.006, 40.7128], "Paris": [2.3522, 48.8566], "Tokyo": [139.6917, 35.6895],
        "Moscow": [37.6173, 55.7558], "Berlin": [13.405, 52.52], "Los Angeles": [-118.2437, 34.0522], "Vienna": [16.3738, 48.2082],
        "Rome": [12.4964, 41.9028], "Stockholm": [18.0686, 59.3293], "Oslo": [10.7522, 59.9139], "Manchester": [-2.2426, 53.4808],
        "Montreal": [-73.5673, 45.5017], "Washington, D.C.": [-77.0369, 38.9072], "Copenhagen": [12.5683, 55.6761],
        "Edinburgh": [-3.1883, 55.9533], "Cardiff": [-3.1791, 51.4816], "Portsmouth": [-1.0872, 50.8198], "Caracas": [-66.9036, 10.4806],
        "Brussels": [4.3517, 50.8503], "New Delhi": [77.209, 28.6139], "Adelaide": [138.6007, -34.9285], "Omaha": [-95.9345, 41.2565],
        "Jerusalem": [35.2137, 31.7683], "Nashville": [-86.7816, 36.1627], "Uppsala": [17.6389, 59.8586], "Oxford": [-1.2577, 51.752]}
DISTRICT = {  # Wikidata's place -> its city
    "London": ["Kensington", "West Kensington", "Chelsea", "Hampstead", "Hampstead Garden Suburb", "Maida Vale", "Walworth",
               "Newington Butts", "Tower Hill", "City of Westminster", "Westminster", "City of London", "St Luke's", "Leytonstone",
               "Pentonville", "Somers Town", "Brixton", "Marylebone", "Spitalfields", "Notting Hill", "Belgravia", "Ealing", "Putney",
               "Mayfair", "Paddington", "East Finchley", "Deptford", "17 Bruton Street", "27 And 28, Hyde Park Gate Sw7",
               "London Borough of Camden"],
    "New York City": ["Manhattan", "Brooklyn", "The Bronx", "Queens", "Q189074"],
    "Paris": ["Passy"], "Tokyo": ["Honjo", "Ōi", "Seijō", "Shinjuku"], "Moscow": ["Kuntsevo Dacha", "Kolomenskoye", "Zarechye"],
    "Berlin": ["East Berlin"], "Los Angeles": ["Woodland Hills", "Laurel Canyon", "Westwood", "San Pedro"], "Vienna": ["Vindobona"],
    "Rome": ["ancient Roma", "Palatine Hill"], "Oslo": ["Vestre Aker", "Ekely", "Rikshospitalet"], "Manchester": ["Cheetham Hill", "Moss Side"],
    "Montreal": ["Lachine"], "Washington, D.C.": ["Washington metropolitan area"],
    "Stockholm": ["Hedvig Eleonora parish", "Jakob and Johannes parish", "Katarina church parish", "Högalid Parish", "Gustav Vasa parish"],
    "Copenhagen": ["Rolighed"], "Edinburgh": ["Simpson Memorial Maternity Hospital"], "Cardiff": ["Llandaff"], "Portsmouth": ["Landport"],
    "Caracas": ["Hospital Militar de Caracas"], "Brussels": ["Rue Keyenveld – Keienveldstraat"], "New Delhi": ["Gandhi Smriti"],
    "Adelaide": ["Kensington Park"], "Omaha": ["Gerald R. Ford Birthsite and Gardens"], "Jerusalem": ["Calvary"],
    "Nashville": ["The Hermitage"], "Uppsala": ["Wik Castle"], "Oxford": ["Beaumont Palace"]}
PLACE_FIX = {  # Wikidata's place -> [town, lon, lat]
    "Longwood House": ["Saint Helena", -5.7089, -15.965],
    "George Washington Birthplace National Monument": ["Popes Creek, Virginia", -76.9208, 38.1857],
    "Abbotsford House": ["Melrose", -2.718, 55.598], "Ashfield": ["Torquay", -3.5254, 50.4619],
    "Balmoral Castle": ["Ballater", -3.0378, 57.0496], "Beinn Bhreagh": ["Baddeck", -60.7555, 46.1005],
    "Childwickbury Manor": ["St Albans", -0.336, 51.752], "Dunfermline Palace": ["Dunfermline", -3.4583, 56.0719],
    "Dysart Castle": ["Thomastown", -7.137, 52.527], "Greenwich Palace": ["Greenwich", -0.0098, 51.4826],
    "Richmond Palace": ["Richmond", -0.3037, 51.4613], "White Lodge": ["Richmond", -0.3037, 51.4613],
    "Kamakahonu": ["Kailua-Kona", -155.9969, 19.64], "Knutstorp Castle": ["Svalöv", 13.1095, 55.9136],
    "Kohala Historical Sites State Monument": ["Kohala, Hawaii", -155.83, 20.23], "LBJ Ranch House": ["Stonewall, Texas", -98.6567, 30.238],
    "Linlithgow Palace": ["Linlithgow", -3.6013, 55.9771], "Lismore Castle": ["Lismore", -7.931, 52.137],
    "Monticello": ["Charlottesville", -78.4767, 38.0293], "Montpelier": ["Orange, Virginia", -78.1111, 38.2454],
    "Mount Auburn Hospital": ["Cambridge, Massachusetts", -71.1097, 42.3736], "Mount Vernon": ["Mount Vernon, Virginia", -77.0861, 38.7293],
    "Polhøgda": ["Lysaker", 10.639, 59.91], "Rydal Mount": ["Rydal", -2.981, 54.447],
    "Sinking Spring Farm": ["Hodgenville, Kentucky", -85.7397, 37.5739], "Stony Batter": ["Mercersburg, Pennsylvania", -77.9036, 39.8279],
    "Stratford Hall": ["Montross, Virginia", -76.8275, 38.0943], "The Brontë Birthplace": ["Thornton", -1.855, 53.788],
    "The Chestnuts": ["Guildford", -0.5704, 51.2362], "York Cottage": ["Sandringham", 0.51, 52.829],
    "Vimmerby Parish": ["Vimmerby", 15.8566, 57.6655], "Fårö parish": ["Fårö", 19.18, 57.92],
    "Östra Ämtervik church parish": ["Östra Ämtervik", 13.15, 59.73]}


def by_hand(people):
    """The hand table above, on every person; the old name kept as bdet/ddet for the card."""
    city_of = {d: c for c, ds in DISTRICT.items() for d in ds}
    changed = []
    for p in people:
        for kn, kl, kd in (("bp", "bll", "bdet"), ("dp", "dll", "ddet")):
            lab = p.get(kn)
            if lab in city_of:
                new = [city_of[lab], CITY[city_of[lab]]]
            elif lab in PLACE_FIX:
                new = [PLACE_FIX[lab][0], PLACE_FIX[lab][1:]]
            else:
                continue
            if not lab.startswith("Q"):
                p[kd] = lab
            p[kn], p[kl] = new
            changed.append(f"{p['name']}: {lab} -> {new[0]}")
    print(f"towns by hand: {len(changed)} places")
    return changed


if __name__ == "__main__":
    path = ROOT / "data" / "people.json"
    people = json.loads(path.read_text(encoding="utf8"))
    ch = apply(people)
    for c in ch: print("  ", c)
    path.write_text(json.dumps(people, ensure_ascii=False, separators=(",", ":")), encoding="utf8")
