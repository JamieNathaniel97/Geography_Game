"""What was happening in each year, for the time machine's panel (js/whatshappening.js; Empires_and_wars.md, T4): data/years.json.

  pop     [[year, millions of people], ...] (Our World in Data: HYDE, Gapminder and the UN; between two of them the app draws a straight line)
  big     {"n": [[name, [polities]], ...], "at": [[from this year, its place in n or -1, tenths of a million km², % of the world's land without Antarctica], ...]}:
          the largest empire on this map, its land measured here (the shapes run on over the sea)
  city    [[from this year, the biggest city, thousands of people: lowest, highest estimate], ...]
  un      [[year, countries in the United Nations], ...]
  rulers  [[state, office, about 0/1, last year or 0 (still), [[from this year, name or 0 (nobody), the state's new name if it changes], ...]], ...]
  wars    [[name, from, to, 1 if data/war-cards.json has its card: its id], ...]
  battles [[name, what, lon, lat, first day, last day or 0], ...]; a day is [year, month, day] or [year]
  people  [[name, who, born or 0, died or 0, birthplace lon, lat, place of death lon, lat], ...], the best known first; 0: the year isn't sure
  wrecks  [[ship, what, lon, lat, day], ...]; marks [[landmark, words, lon, lat, year], ...]; nature [["quake" or "eruption", name, what it did, lon, lat, day], ...]

Run after tools/build_history_map.py, build_battles.py, build_people.py, build_wrecks.py, build_landmarks.py or build_wars.py, or a change in tools/rulers.py,
tools/year_facts.py or tools/event_dates.json:  python tools/build_years.py      (about half a minute)
"""
import csv
import json
import pathlib
import re
import sys
from collections import defaultdict
from multiprocessing import Pool

import numpy as np
import shapely

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_history_pace as pace  # noqa: E402
import rulers  # noqa: E402
import sources  # noqa: E402
import year_facts as F  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA, OUT = ROOT / "data", ROOT / "data" / "years.json"
START, END = -3000, 2024
load = lambda f: json.loads((DATA / f).read_text(encoding="utf-8"))

# ---------- the largest empire ----------
# Not empires: many states drawn as one, a people or a way of life; and a few shapes the historians' map draws far larger than the books do
SKIP = {"(Spring and Autumn States)", "(Warring States China)", "(Five Dynasties and Ten Kingdoms)", "(Eighteen Kingdoms)", "(Mahajanapadas)", "Sumerian City-States", "Indus Valley Civilization", "Scythia", "Kimek-Kipchak confederation",
        "Tibetans", "Khanate of Sibir", "Mayan City-States", "Canada", "United States of America"}
# a state the map draws on its own that was part of the empire: from, to
WITH = {"(British Empire)": [("Commonwealth of Australia", 1901, 1931)]}
SAY = {  # the names as the panel says them
    "New Kingdom of Egypt": "Egypt (the New Kingdom)", "Middle Kingdom of Egypt": "Egypt (the Middle Kingdom)", "Zhou Dynasty": "China under the Zhou", "Twenty-first Dynasty of Egypt": "Egypt", "Neo-Assyrian Empire": "The Assyrian Empire",
    "Assyrian Egypt": "The Assyrian Empire", "Median Kingdom": "The Medes", "Achaemenid Empire": "The Persian Empire (Achaemenid)", "(Macedonian Empire)": "Alexander's empire", "Macedonian Empire": "Alexander's empire", "Ptolemaic Kingdom": "Alexander's empire",
    "Xiongnu": "The Xiongnu of the steppe", "Han Dynasty": "China under the Han", "Xin Dynasty": "China under Wang Mang", "Xianbei": "The Xianbei of the steppe", "Sasanian Empire": "The Persian Empire (Sasanian)", "Western Jin": "China under the Jin",
    "Rouran Khaganate": "The Rouran of the steppe", "Göktürk Khaganate": "The Turks of the steppe", "Western Göktürks": "The Western Turks of the steppe", "Tang Dynasty": "China under the Tang", "Rashidun Caliphate": "The Caliphate (Rashidun)",
    "Umayyad Caliphate": "The Caliphate (Umayyad)", "Abbasid Caliphate": "The Caliphate (Abbasid)", "Samanid Empire": "The Samanids of Bukhara", "Northern Song": "China under the Song", "Kara-Khitans": "The Kara-Khitai of central Asia",
    "Great Seljuk Empire": "The Seljuk Empire", "Khwarezmid Empire": "The Khwarezmian Empire", "Yuan Dynasty": "China under the Mongols (Yuan)", "Ming Dynasty": "China under the Ming", "Northern Yuan": "The Mongols",
    "(Spanish Empire)": "The Spanish Empire", "Tsardom of Russia": "Russia", "Russian Empire": "The Russian Empire", "(British Empire)": "The British Empire", "Union of Soviet Socialist Republics": "The Soviet Union", "(Russian Federation)": "Russia",
    "Republics of the Soviet Union": "Soviet Russia and its allies", "Akkadian Empire": "The Akkadian Empire", "Maurya Empire": "The Maurya Empire", "Seleucid Empire": "The Seleucid Empire", "Roman Empire": "The Roman Empire",
    "Roman Republic": "The Roman Republic", "Parthian Empire": "The Parthian Empire", "Ghaznavid Empire": "The Ghaznavid Empire", "Mongol Empire": "The Mongol Empire", "Hittites": "The Hittites", "Kingdom of Kush": "Kush",
}
LEAST = 3  # tenths of a million km²: below that, no "largest empire"
_w = {}


def _init():
    raw = load("history/arcs.json")
    arcs = [list(zip(np.cumsum(q[0::2]).tolist(), np.cumsum(q[1::2]).tolist())) for q in raw["arcs"]]
    _w["kept"], _w["polygon"] = pace.polygons(arcs, raw["grid"])
    _w["land"] = {c: shapely.make_valid(shapely.simplify(g, 8)) for c, g in pace.land_cells().items()}
    _w["cells"] = list(_w["land"].values())
    _w["tree"] = shapely.STRtree(_w["cells"])


def _area(job):
    k, polys = job
    if k == "land":  # all the land but Antarctica (the rows of cells south of 60 S)
        return k, sum(g.area for c, g in _w["land"].items() if c >= 36 * 3)
    g = shapely.union_all([shapely.make_valid(shapely.simplify(_w["kept"][_w["polygon"](q)], 4)) for q in polys])
    return k, sum(pace.meet(_w["cells"][i], g).area for i in _w["tree"].query(g, "intersects"))


def largest():
    idx = load("history/index.json")
    P, num = idx["polities"], {p["n"]: i for i, p in enumerate(idx["polities"])}
    for n in SKIP | set(SAY) | set(WITH) | {w[0] for v in WITH.values() for w in v}:
        assert n in num, f"no such polity: {n}"
    rows = {}
    for e in idx["eras"]:
        for p, f, t, a, q in load("history/" + e["file"])["rows"]:
            rows[(p, f, t, json.dumps(q))] = (a, q)
    starts, ends = defaultdict(list), defaultdict(list)
    for k in rows:
        starts[k[1]].append(k)
        ends[k[2] + 1].append(k)
    skip, now, jobs, years = {num[n] for n in SKIP}, defaultdict(set), {"land": []}, {}
    for y in sorted(set(starts) | set(ends) | {y for v in WITH.values() for _, a, b in v for y in (a, b + 1)}):
        for k in ends[y]:
            now[k[0]].discard(k)
        for k in starts[y]:
            now[k[0]].add(k)
        if y > END:
            break
        cand = []
        for p in sorted((p for p in now if now[p] and p not in skip), key=lambda p: -sum(rows[k][0] for k in now[p]))[:7]:
            ps = [p] + [num[n] for n, a, b in WITH.get(P[p]["n"], []) if a <= y <= b]
            parts = sorted({k[3] for q in ps for k in now[q]})
            key = "|".join(parts)
            jobs.setdefault(key, [json.loads(s) for s in parts])
            cand.append((p, ps, key))
        years[y] = cand
    jobs["land"] = []
    jobs = {k: [q for s in v for q in s] for k, v in jobs.items()}
    with Pool(6, _init) as pool:
        area = dict(pool.imap_unordered(_area, list(jobs.items()), 4))
    world, names, at = area["land"], [], []
    for y, cand in years.items():
        p, ps, key = max(cand, key=lambda c: area[c[2]])
        a = round(area[key] / 1e5)
        if a < LEAST:
            line = [y, -1, 0, 0]
        else:
            n = [SAY.get(P[p]["n"]) or "The " + P[p]["n"].strip("()"), ps]
            if P[p]["n"] not in SAY:
                print("  ! no name in SAY for", P[p]["n"], y)
            i = next((i for i, m in enumerate(names) if m[0] == n[0] and m[1] == ps), None)
            if i is None:
                names.append(n)
                i = len(names) - 1
            line = [y, i, a, round(100 * area[key] / world, 1) if area[key] < 0.1 * world else round(100 * area[key] / world)]
        if not at or line[1:] != at[-1][1:]:
            at.append(line)
    print(f"  the world's land without Antarctica: {world / 1e6:.1f} million km²")
    return {"n": names, "at": at}


# ---------- the rest ----------
def population(f):
    out = []
    for r in csv.DictReader(open(f, encoding="utf-8")):
        y, v = int(r["year"]), float(r["population_historical"]) / 1e6
        if y >= START:
            out.append([y, round(v, 1 if v < 1000 else 0) if v >= 100 else round(v, 1)])
    keep = [p for i, p in enumerate(out) if i in (0, len(out) - 1) or abs(out[i - 1][1] + (out[i + 1][1] - out[i - 1][1]) * (p[0] - out[i - 1][0]) / (out[i + 1][0] - out[i - 1][0]) - p[1]) > 0.0005 * p[1]]
    return keep


def ruled():
    out = []
    for office, last, rs in rulers.parse():
        rows, state = [], rs[0][1]
        for y, st, name in rs:
            if y > END:
                break
            rows.append([y, name or 0] + ([st] if st != (rows and state) and rows else []))
            state = st
        out.append([rs[0][1], office.replace(" (about)", ""), int("(about)" in office), last or 0, rows])
    return out


def first_line(s, n=110):
    s = re.sub(r"\s*\([^)]*\)", "", s or "").strip()
    while len(s) > n:  # (without its last clause)
        s = re.sub(r"(, | and |; )(?!.*(, | and |; )).*$", "", s) if re.search(r", | and |; ", s) else ""
    return s[:1].upper() + s[1:]


def events():
    dates, ll = json.loads((ROOT / "tools" / "event_dates.json").read_text(encoding="utf-8")), lambda p: [round(p[0], 1), round(p[1], 1)] if p else [0, 0]
    battles = []
    for b in load("battles.json"):
        d = dates["battles"][b["id"]] or [[b["year"]]] + ([[b["end"]]] if b["end"] != b["year"] else [])
        assert d[0][0] == b["year"] and d[-1][0] == (b["end"] or b["year"]), (b["name"], b["year"], b["end"], d)
        battles.append([b["name"], b["war"] or "", *ll(b["ll"]), d[0], d[1] if len(d) > 1 else 0])
    people = []
    for p in sorted(load("people.json"), key=lambda p: -p["links"]):
        b, d = dates["people"][p["id"]]
        if (b and b[0] <= END) or d:
            people.append([p["name"], first_line(p["desc"]), b or 0, d or 0, *ll(p["bll"]), *ll(p["dll"])])
    wrecks = [[w["name"], first_line(w["desc"]), *ll(w["ll"]), [w["year"], *F.WRECKS.get(w["name"], ())]] for w in load("wrecks.json")]
    names = {w["name"] for w in load("wrecks.json")}
    assert set(F.WRECKS) <= names, set(F.WRECKS) - names
    marks, at = [], {x["name"]: x for x in load("landmarks.json")}
    for name, y, *words in F.FINISHED:
        marks.append([name, words[0] if words else "is finished", *ll(at[name]["ll"]), y])
    nature = [[k, name, what, lon, lat, [v for v in (y, m, d) if v]] for k, y, m, d, name, lon, lat, what, _ in F.NATURE]
    q = load("earth/quakes.json")
    col = {c: i for i, c in enumerate(q["cols"])}
    for r in q["rows"]:
        if r[col["note"]]:
            y, m, d = (int(v) for v in r[col["date"]].split("-"))
            name = r[col["name"]]
            if y <= END:
                nature.append(["quake", re.sub(r"^\d{4} | earthquake$", "", name), r[col["note"]], *ll([r[col["lon"]], r[col["lat"]]]), [y, *F.QUAKE_DAYS.get(name, (m, d))]])
    assert set(F.QUAKE_DAYS) <= {r[col["name"]] for r in q["rows"]}
    return {"battles": battles, "people": people, "wrecks": wrecks, "marks": marks, "nature": sorted(nature, key=lambda n: n[5])}


def main():
    cards = {w["id"] for w in load("war-cards.json")["wars"]}
    wars = [[w["name"], w["start"], w["end"] or 0] + ([w["id"]] if w["id"] in cards else []) for w in load("wars.json") if w["start"] <= END]
    out = {"pop": population(ROOT / "tools" / "world_population.csv"), "big": largest(), "city": [list(c) for c in F.CITIES], "un": [list(u) for u in F.UN], "rulers": ruled(), "wars": sorted(wars, key=lambda w: w[1]), **events()}
    OUT.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8", newline="\n")
    sources.record(OUT, ["owid_pop", "cliopatria", "naturalearth", "wikidata", "usgs", "own"])
    print(f"{OUT.relative_to(ROOT)}: {OUT.stat().st_size // 1024} KB; " + ", ".join(f"{k} {len(v['at'] if k == 'big' else v)}" for k, v in out.items()))


if __name__ == "__main__":
    main()
