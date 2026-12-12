"""Fetch wars and historical states/empires from Wikidata (CC0) for the Empires and wars plans.

Writes tools/downloads/wars/wd_wars.json and tools/downloads/hist2/wd_states.json (raw query rows, merged per item).
Run: python tools/fetch_history_wikidata.py [wars|states|all]
Uses the Wikidata Query Service, paced; one retry with a long wait on 429.
"""
import json, os, sys, time, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
MAIN = os.path.join(os.path.dirname(ROOT), "..", "Geography_Game", "tools", "downloads")
if not os.path.isdir(MAIN):
    MAIN = os.path.join(ROOT, "downloads")
UA = "GaiaQuestBuild/1.0 (offline geography quiz; data build script)"
WDQS = "https://query.wikidata.org/sparql"


def sparql(q, tries=4):
    url = WDQS + "?" + urllib.parse.urlencode({"query": q, "format": "json"})
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/sparql-results+json"})
            with urllib.request.urlopen(req, timeout=300) as r:
                return json.load(r)["results"]["bindings"]
        except urllib.error.HTTPError as e:
            wait = int(e.headers.get("Retry-After", "60")) if e.code == 429 else 20 * (i + 1)
            print("  HTTP", e.code, "- waiting", wait, "s", flush=True)
            time.sleep(wait)
        except Exception as e:  # timeouts
            print("  error", e, "- retrying", flush=True)
            time.sleep(20 * (i + 1))
    raise RuntimeError("query failed")


def val(b, k):
    return b[k]["value"] if k in b else None


def qid(u):
    return u.rsplit("/", 1)[-1] if u else None


def year(t):
    if not t:
        return None
    neg = t.startswith("-")
    y = int(t.lstrip("+-").split("-")[0])
    return -y if neg else y


# wars: instances of war (Q198) or its subclasses (civil war, world war, war of independence...), with
# at least 8 Wikipedia language articles; participants, dates, location, part of
WARS_Q = """
SELECT ?w ?wLabel ?start ?end ?pt ?ptLabel ?coord ?partOf ?partOfLabel ?links ?desc WHERE {
  { ?w wdt:P31 wd:Q198 } UNION { ?w wdt:P31 ?c . ?c wdt:P279 wd:Q198 }
  ?w wikibase:sitelinks ?links .
  FILTER(?links >= %d)
  OPTIONAL { ?w wdt:P580 ?start } OPTIONAL { ?w wdt:P582 ?end }
  OPTIONAL { ?w wdt:P585 ?start }
  OPTIONAL { ?w wdt:P710 ?pt } OPTIONAL { ?w wdt:P625 ?coord }
  OPTIONAL { ?w wdt:P361 ?partOf }
  OPTIONAL { ?w schema:description ?desc FILTER(lang(?desc)="en") }
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}"""

# historical states, empires, kingdoms (Q3024240 historical country; Q48349 empire; Q417175 kingdom (historical))
STATES_Q = """
SELECT ?s ?sLabel ?inc ?dis ?cap ?capLabel ?follows ?followedBy ?links ?desc WHERE {
  VALUES ?cls { wd:Q3024240 wd:Q48349 wd:Q28171280 wd:Q1250464 }
  ?s wdt:P31 ?cls ; wikibase:sitelinks ?links .
  FILTER(?links >= %d)
  OPTIONAL { ?s wdt:P571 ?inc } OPTIONAL { ?s wdt:P576 ?dis }
  OPTIONAL { ?s wdt:P36 ?cap }
  OPTIONAL { ?s wdt:P155 ?follows } OPTIONAL { ?s wdt:P156 ?followedBy }
  OPTIONAL { ?s schema:description ?desc FILTER(lang(?desc)="en") }
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}"""


def merge(rows, key, label):
    out = {}
    for b in rows:
        k = qid(val(b, key))
        r = out.setdefault(k, {"id": k, "name": val(b, label), "links": int(val(b, "links") or 0), "desc": val(b, "desc")})
        for f, multi in (("start", 0), ("end", 0), ("inc", 0), ("dis", 0)):
            if val(b, f) and f not in r:
                r[f] = year(val(b, f))
        for f in ("pt", "partOf", "cap", "follows", "followedBy"):
            if val(b, f):
                lst = r.setdefault(f, [])
                item = [qid(val(b, f)), val(b, f + "Label")]
                if item not in lst:
                    lst.append(item)
        if val(b, "coord") and "ll" not in r:
            p = val(b, "coord").replace("Point(", "").rstrip(")").split()
            try:
                r["ll"] = [round(float(p[0]), 3), round(float(p[1]), 3)]
            except ValueError:
                pass
    return sorted(out.values(), key=lambda r: -r["links"])


def main():
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("wars", "all"):
        print("wars...", flush=True)
        rows = sparql(WARS_Q % 8)
        wars = merge(rows, "w", "wLabel")
        p = os.path.join(MAIN, "wars", "wd_wars.json")
        json.dump(wars, open(p, "w", encoding="utf8"), ensure_ascii=False, indent=0)
        print(" ", len(wars), "wars ->", p)
        time.sleep(10)
    if what in ("states", "all"):
        print("states...", flush=True)
        rows = sparql(STATES_Q % 10)
        st = merge(rows, "s", "sLabel")
        p = os.path.join(MAIN, "hist2", "wd_states.json")
        json.dump(st, open(p, "w", encoding="utf8"), ensure_ascii=False, indent=0)
        print(" ", len(st), "states ->", p)


if __name__ == "__main__":
    main()
