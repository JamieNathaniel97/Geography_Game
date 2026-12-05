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
    return changed


if __name__ == "__main__":
    path = ROOT / "data" / "people.json"
    people = json.loads(path.read_text(encoding="utf8"))
    ch = apply(people)
    for c in ch: print("  ", c)
    path.write_text(json.dumps(people, ensure_ascii=False, separators=(",", ":")), encoding="utf8")
