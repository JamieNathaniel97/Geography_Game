"""Index of the countries' own maps for the M+ prototype (prototype/ux2/maps.json).

One row per country map the generic loader can draw (data/<a2>-states.json or -provinces.json plus data/<a2>-parts.json):
its name, continent, the word for its parts (from js/app.js), how many parts, and how many have a flag (data/flags/...).
The United States uses its own files (region "usa"). Run from the repo root: python tools/build_mix_maps.py
"""
import json, os, re, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "data")
app = open(os.path.join(ROOT, "js", "app.js"), encoding="utf-8").read()
words = {}
for m in re.finditer(r'\b(\w+): \{[^{}]*?noun: "([^"]+)", nouns: "([^"]+)", Nouns: "([^"]+)"[^{}]*?\}', app):
    k, n, ns, Ns = m.groups()
    blob = m.group(0)
    words[k] = {"noun": n, "nouns": ns, "Nouns": Ns, "emb": "emblems: true" in blob or "coat of arms" in blob}
countries = json.load(open(os.path.join(D, "countries.json"), encoding="utf-8"))
by_a2 = {c["a2"].lower(): c for c in countries if c.get("a2")}
rows = []
for parts in sorted(glob.glob(os.path.join(D, "*-parts.json"))):
    a2 = os.path.basename(parts)[:-11]
    shapes = next((f"{a2}-{k}.json" for k in ("states", "provinces") if os.path.exists(os.path.join(D, f"{a2}-{k}.json"))), None)
    c = by_a2.get(a2)
    if not shapes or not c or a2 == "us":
        continue
    items = json.load(open(parts, encoding="utf-8"))
    if len(items) < 2:
        continue
    flags = sum(1 for x in items if os.path.exists(os.path.join(D, "flags", (x.get("flagKey") or f"{a2}/{x['iso']}") + ".webp")))
    caps = sum(1 for x in items if x.get("capitals"))
    w = words.get(a2, {"noun": "region", "nouns": "regions", "Nouns": "Regions", "emb": False})
    rows.append({"r": "c:" + a2, "a2": a2, "iso": c["iso"], "name": c["name"], "cont": c["cont"], "shapes": shapes,
                 "n": len(items), "flags": flags, "caps": caps, **w})
us = next(c for c in countries if c["iso"] == "USA")
rows.append({"r": "usa", "a2": "us", "iso": "USA", "name": us["name"], "cont": us["cont"], "n": 50, "flags": 50, "caps": 50,
             "noun": "state", "nouns": "states", "Nouns": "States", "emb": False})
rows.sort(key=lambda r: r["name"])
json.dump(rows, open(os.path.join(ROOT, "prototype", "ux2", "maps.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(rows), "maps;", sum(1 for r in rows if r["flags"] >= r["n"] * 0.8), "with flags;", sum(1 for r in rows if r["noun"] == "region"), "say 'region'")
