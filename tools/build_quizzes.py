"""The time machine's quizzes (Empires_and_wars.md, T5; js/tmgames.js): data/quizzes.json.

  name   Name the empire: [{"n": name, "y": year, "p": [states], "r": [regions], "a": [names accepted], "l": a line for after}, ...]
  foes   Enemies of ...:  [{"n": the state, "y": year, "w": the war, "p": [states], "f": [[a state and its colonies], ...], "a": [also right], "r": [regions], "l": a line}, ...]
  years  Which year is it?: [[first year, last year, states on the map], ...], every stretch in which the map stays the same

States are numbers in data/history/index.json. The words are by hand: tools/quiz_empires.py, tools/quiz_enemies.py.
Run after tools/build_history_map.py or build_empires.py:  python tools/build_quizzes.py      (a few seconds)
"""
import json
import pathlib
import re
import sys
import unicodedata

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import quiz_empires  # noqa: E402
import quiz_enemies  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
HIST = DATA / "history"
load = lambda f: json.loads((DATA / f).read_text(encoding="utf-8"))
IDX = load("history/index.json")
P = IDX["polities"]
BY_NAME = {p["n"]: i for i, p in enumerate(P)}
_era, _arcs = {}, []


def rows(y):
    """The map's rows [state, from, to, km2, shape] in a year"""
    e = next(e for e in IDX["eras"] if e["from"] <= y <= e["to"])
    if e["file"] not in _era:
        _era[e["file"]] = load("history/" + e["file"])["rows"]
    return [r for r in _era[e["file"]] if r[1] <= y <= r[2]]


def alive(y):
    return {r[0] for r in rows(y)}


# ---------- which of the app's regions a state is in: where at least a sixth of its land is ----------
def region(x, y):
    if x < -30:
        return "namerica" if y > (8 if x < -77 else 12) else "samerica"
    if (x > 112 and y < -10) or (x > 131 and y < 0) or (x > 150 and y < 25):
        return "oceania"
    if y < 36 and x < (33 if y > 28 else 43 if y > 12 else 52):
        return "africa"
    return "europe" if y > (41 if x > 27 else 35) and x < 50 else "asia"


def arcs():
    if not _arcs:
        d = load("history/arcs.json")
        for q in d["arcs"]:
            x = y = 0
            pts = []
            for i in range(0, len(q), 2):
                x, y = x + q[i], y + q[i + 1]
                pts.append((x * d["grid"], y * d["grid"]))
            _arcs.append(pts)
    return _arcs


def regions(ps, y):
    import math

    import shapely

    A, km = arcs(), {}
    for r in rows(y):
        if r[0] not in ps:
            continue
        for poly in r[4]:
            i, pts = 0, []
            for d in poly[0]:
                i += d
                pts += (A[i] if i >= 0 else A[~i][::-1])[:-1]
            g = shapely.make_valid(shapely.Polygon(pts))
            w, s, e, n = g.bounds
            step = max(0.3, max(e - w, n - s) / 40)
            got = {}
            for a in range(int((e - w) / step) + 1):
                for b in range(int((n - s) / step) + 1):
                    x0, y0 = w + (a + 0.5) * step, s + (b + 0.5) * step
                    if g.contains(shapely.Point(x0, y0)):
                        k = region(x0, y0)
                        got[k] = got.get(k, 0) + step * step * math.cos(math.radians(y0))
            if not got:
                c = g.representative_point()
                got = {region(c.x, c.y): g.area * math.cos(math.radians(c.y))}
            for k, v in got.items():
                km[k] = km.get(k, 0) + v
    total = sum(km.values())
    return sorted((k for k, v in km.items() if v * 6 >= total), key=lambda k: -km[k])


# ---------- names ----------
plain = lambda s: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode())
KINDS = r"\b(empire|dynasty|caliphate|sultanate|khaganate|khanate|kingdom|republic|confederacy|colonial|commonwealth|city-states|state)\b"
year = lambda y: f"{-y} BC" if y < 0 else f"AD {y}" if y < 1000 else str(y)


def core(n):
    """The name without its kind: "Mali Empire" -> "Mali", "Kingdom of Kongo" -> "Kongo", "Republic of Venice" -> "Venice" """
    s = re.sub(r"\(.*?\)", " ", n)
    s = re.sub(KINDS, " ", s, flags=re.I)
    s = re.sub(r"\s+", " ", re.sub(r"^\s*(of|the)\s+", "", s.strip())).strip()
    return s


def accepted(name, *more):
    out, seen = [], {plain(name)}
    for n in [core(name), *more]:
        k = plain(n)
        if len(k) >= 2 and k not in seen:
            seen.add(k)
            out.append(n)
    return out


def names():
    out = []
    for e in load("empires.json"):
        if e["id"] in quiz_empires.SKIP or not e["pol"]:
            continue
        y = quiz_empires.YEAR.get(e["id"]) or (e["peak"][1] if e.get("peak") and e["peak"][1] is not None else sum(e["years"]) // 2)
        here = [p for p in e["pol"] if p in alive(y)]
        if not here:
            print(f"  not on the map in {year(y)}, left out: {e['n']}")
            continue
        cap = [c for c in e["caps"] if c[0] <= y]
        cap = cap[-1][1] if cap else ""
        line = f"{year(e['years'][0])} – {year(e['years'][1])}" + (f". Capital in {year(y)}: {cap}" if cap else "") + f". {e['rose']}"
        out.append({"n": e["n"], "y": y, "p": here, "r": regions(here, y), "a": accepted(e["n"], *quiz_empires.ALIASES.get(e["id"], []), *([e["own"]] if plain(e.get("own") or "") else [])), "l": line})
    for n, pol, y, also, line in quiz_empires.MORE:
        p = BY_NAME[pol]
        assert p in alive(y), f"{pol} isn't on the map in {y}"
        out.append({"n": n, "y": y, "p": [p], "r": regions([p], y), "a": accepted(n, *also), "l": f"{year(P[p]['from'])} – {year(P[p]['to'])} on this map. {line}"})
    ids = {e["id"] for e in load("empires.json")}
    assert not (set(quiz_empires.ALIASES) | quiz_empires.SKIP) - ids, (set(quiz_empires.ALIASES) | quiz_empires.SKIP) - ids
    seen = [q["n"] for q in out]
    assert len(set(seen)) == len(seen)
    return out


# ---------- enemies ----------
# a group in the map's data whose members are one ruler's lands: a tap on a colony is a tap on its ruler
COLONIAL = {"(British Empire)", "(Kingdom of England)", "(French Third Republic)", "(Second French Empire)", "(Kingdom of France)", "(French Fourth Republic)", "(Spanish Empire)", "(Portuguese Empire)",
            "(Netherlands)", "(Dutch Republic)", "(Habsburg Monarchy)"}
WHOLE = {"(Duchies of Poland)", "(Holy Roman Empire)"}  # (every member, where the group itself is named)
SAY = {"Warring States Japan": "Japan", "Great Jin": "the Jin dynasty", "Polish-Lithuanian Commonwealth": "Poland–Lithuania", "Denmark-Norway": "Denmark–Norway", "Second Polish Republic": "Poland",
       "Democratic People's Republic of Korea": "North Korea", "Democratic Republic of Vietnam": "North Vietnam", "French First Republic": "France", "First French Empire": "Napoleon's France", "Iraqi Republic": "Iraq",
       "State of Israel": "Israel", "Empire of Japan": "Japan", "Republic of Chile": "Chile", "Kingdom of Great Britain": "Great Britain", "Eastern Roman Empire": "the Byzantine Empire", "Republic of Venice": "Venice", "Qing Dynasty": "Qing China",
       "Democratic Republic of the Congo": "DR Congo", "Kingdom of France": "France", "Kingdom of Spain": "Spain", "Kingdom of Prussia": "Prussia", "Kingdom of Mysore": "Mysore", "Kingdom of Bulgaria": "Bulgaria",
       "Kingdom of Serbia": "Serbia", "Kingdom of Romania": "Romania", "Habsburg Monarchy": "Austria (the Habsburg Monarchy)", "Cao Wei": "Wei", "Goguryeo": "Goguryeo (northern Korea)"}
THE = re.compile(r"Empire$|Republic$|Order$|Dynasty$|Monarchy$")


def foes():
    out = []
    for name, y, war, enemies, also, line in quiz_enemies.ENEMIES:
        here = alive(y)
        rel = lambda g: {p for p in here if P[p]["rel"] == g or P[p]["n"] == g}

        def lands(n):
            """A state's numbers in that year, its own first, with its colonies'"""
            p = BY_NAME.get(n)
            assert p in here, f"{n} isn't on the map in {y} ({war})"
            g = n if n in WHOLE else P[p]["rel"]
            alone = n not in WHOLE and sum(P[BY_NAME[m]]["rel"] == g for m in [name, *enemies] if m in BY_NAME) > 1  # (Flanders and France: one group, two sides)
            return [p, *sorted(rel(g) - {p})] if (g in COLONIAL or n in WHOLE) and not alone else [p]

        me, f, a = lands(name), [lands(n) for n in enemies], [BY_NAME[n] for n in also if BY_NAME.get(n) in here]
        # (a member of a group that has its own place in the question isn't part of the others)
        own = {me[0], *(q[0] for q in f), *a}
        f = [[q[0], *(p for p in q[1:] if p not in own)] for q in f]
        me = [me[0], *(p for p in me[1:] if p not in own)]
        flat = [p for q in [me, *f] for p in q]
        assert len(flat) == len(set(flat)), f"{name} {y}: one state twice: {[P[p]['n'] for p in flat if flat.count(p) > 1]}"
        assert len(line) <= 200, (len(line), line)
        say = SAY.get(name, ("the " if THE.search(name) else "") + name)
        out.append({"n": say, "y": y, "w": war, "p": me, "f": f, "a": a, "r": regions([me[0]], y), "l": line})
    return out


def years():
    """Every stretch of years in which the map stays the same"""
    c = sorted({IDX["start"], *IDX["changes"]})
    ends = [n - 1 for n in c[1:]] + [IDX["end"]]
    out = [[a, b, len(alive(a))] for a, b in zip(c, ends)]
    for a, b, n in out[::40]:
        assert alive(a) == alive(b)
    return out


def main():
    d = {"name": names(), "foes": foes(), "years": years()}
    (DATA / "quizzes.json").write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print({k: len(v) for k, v in d.items()}, f"{(DATA / 'quizzes.json').stat().st_size / 1000:.0f} KB")
    for k in ("name", "foes"):
        n = {}
        for q in d[k]:
            for r in q["r"]:
                n[r] = n.get(r, 0) + 1
        print(k, n)


if __name__ == "__main__":
    main()
