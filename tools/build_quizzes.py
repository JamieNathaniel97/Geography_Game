"""The time machine's quizzes (Empires_and_wars.md, T5; js/tmgames.js): data/quizzes.json.

  name   Name the empire: [{"n": name, "y": year, "p": [states], "r": [regions], "a": [names accepted], "l": a line for after}, ...]
  foes   Enemies of ...:  [{"n": the state, "y": year, "w": the war, "p": [states], "f": [[a state and its colonies], ...], "a": [also right], "r": [regions], "l": a line}, ...]
  years  Which year is it?: [[first year, last year, states on the map], ...], every stretch in which the map stays the same
  ruler  Who ruled here?: [{"n": the place, "y": year, "ll": [lon, lat], "p": [the state there], "a": who, "c": [wrong answers to pick three from], "r": [region], "l": a line}, ...]
  won    Who won?: [{"t": "wars" or "battles", "n": name, "ask": what the question calls it, if that's not its name, "y": year, "s": [side, side], "w": 0, 1 or null (neither), "p": [[states], [states]] or "ll", "r", "l"}, ...]
  order  Order them: [{"t": "events", "wars", "battles" or "empires", "n": what happened, "y": year, "u": 1 if about, "ll" or "p": where, "m": the map's year if not y, "d": its years in words}, ...]

States are numbers in data/history/index.json. The words are by hand: tools/quiz_empires.py, quiz_enemies.py, quiz_rulers.py, quiz_wins.py, quiz_events.py.
Run after tools/build_history_map.py or build_empires.py:  python tools/build_quizzes.py      (a few seconds)
"""
import json
import math
import pathlib
import re
import sys
import unicodedata

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import quiz_empires  # noqa: E402
import quiz_enemies  # noqa: E402
import quiz_events  # noqa: E402
import quiz_rulers  # noqa: E402
import quiz_wins  # noqa: E402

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
    import shapely

    km = {}
    for r in rows(y):
        if r[0] not in ps:
            continue
        for poly in r[4]:
            g = shapely.make_valid(shapely.Polygon(outline(poly[0])))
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


# ---------- who ruled here ----------
def outline(ring):
    A, i, pts = arcs(), 0, []
    for d in ring:
        i += d
        pts += (A[i] if i >= 0 else A[~i][::-1])[:-1]
    return pts


def holders(x, y, yr):
    """The states whose land a point is on in a year"""
    import shapely

    out = set()
    for r in rows(yr):
        for poly in r[4]:
            pts = outline(poly[0])
            if min(a for a, _ in pts) <= x <= max(a for a, _ in pts) and min(b for _, b in pts) <= y <= max(b for _, b in pts):
                if shapely.make_valid(shapely.Polygon(pts, [outline(h) for h in poly[1:]])).contains(shapely.Point(x, y)):
                    out.add(P[r[0]]["n"])
    return out


# (in the choices, without the words that only fit one place: "Britain (the Palestine mandate)" would answer itself)
short = lambda w: re.sub(r" \((?:the \w+ mandate|with Egypt|New Netherland|Indochina|the Grand Principality|the Dutch East Indies|the Danelaw|Norse kings)\)$", "", w)


def rulers():
    out, every = [], [(n, x, y, *q) for n, x, y, qs in quiz_rulers.RULERS for q in qs]
    alike = lambda a, b: a == b or short(a) == short(b) or any(a in g and b in g for g in quiz_rulers.ALIKE)
    for n, x, y, yr, who, pol, line in every:
        assert pol in holders(x, y, yr), f"{n} {yr}: the map has {holders(x, y, yr)}, not {pol}"
        assert len(line) <= 130, (len(line), line)
        # wrong answers: who else has held it, the nearest in time first, then who held places near it about then
        own = sorted((q for q in every if q[0] == n), key=lambda q: abs(q[3] - yr))
        near = sorted((q for q in every if q[0] != n), key=lambda q: (region(q[1], q[2]) != region(x, y)) * 60 + abs(q[3] - yr) / 8 + math.hypot((q[1] - x) * math.cos(math.radians(y)), q[2] - y))
        c = []
        for k, q in enumerate([*own, *near]):
            if len(c) == 6 or (k < len(own) and len(c) == 5):
                continue
            if q[5] != pol and not alike(q[4], who) and not any(alike(q[4], b) for b in c):
                c.append(q[4])
        assert len(c) >= 3, (n, yr, c)
        out.append({"n": n, "y": yr, "ll": [x, y], "p": [BY_NAME[pol]], "a": short(who), "c": [short(w) for w in c], "r": [region(x, y)], "l": line, **({"full": who} if short(who) != who else {})})
    return out


# ---------- who won ----------
bare = lambda n: re.sub(r" \([^)]*\d[^)]*\)$", "", n)  # ("Gothic War (535–554)": the years are shown beside it)


def wins():
    out = []
    W, S, B = {w["id"]: w for w in load("wars.json")}, {w["id"]: w for w in load("history/war-sides.json")["wars"]}, {b["id"]: b for b in load("battles.json")}
    assert not set(quiz_wins.ASK) - set(quiz_wins.WARS) - set(quiz_wins.BATTLES) and not set(quiz_wins.SIDES) - set(quiz_wins.WARS)
    for i, (a, b) in quiz_wins.WARS.items():
        w = W[i]
        if i in quiz_wins.SIDES:
            y, *names = quiz_wins.SIDES[i]
            sides = [[BY_NAME[n] for n in g] for g in names]
        else:
            y, sides = S[i]["y"], [S[i]["a"], S[i]["b"]]
        here = alive(y)
        assert i not in quiz_wins.SIDES or all(p in here for g in sides for p in g), (i, y, [P[p]["n"] for g in sides for p in g if p not in here])
        sides = [[p for p in g if p in here] for g in sides]
        assert all(sides), (i, y, sides)
        both = sorted({r for g in sides for r in regions([g[0]], y)})
        out.append({"t": "wars", "n": bare(w["name"]), "y": y, "d": span(w["start"], w["end"]), "s": [a, b], "w": {"a": 0, "b": 1, "draw": None}[w["win"]], "p": sides, "r": both, "l": w["changed"],
                    **({"ask": quiz_wins.ASK[i]} if i in quiz_wins.ASK else {})})
    for i, (a, b, w, line) in quiz_wins.BATTLES.items():
        x = B[i]
        out.append({"t": "battles", "n": x["name"], "y": x["year"], "s": [a, b], "w": w, "ll": x["ll"], "r": [region(*x["ll"])], "l": line, **({"ask": quiz_wins.ASK[i]} if i in quiz_wins.ASK else {})})
    return out


# ---------- order them ----------
def span(a, b):
    """1914–1918, 264–241 BC, 27 BC – AD 476"""
    if a == b:
        return year(a)
    if a < 0 and b < 0:
        return f"{-a}–{-b} BC"
    return f"{year(a)} – {year(b)}" if a < 0 else f"{'AD ' if a < 1000 else ''}{a}–{b}"


def order():
    out = []
    for n, y, lat, lon, _ in quiz_events.EVENTS:
        about = isinstance(y, str)
        out.append({"t": "events", "n": n, "y": int(y.split()[1]) if about else y, "ll": [lon, lat], **({"u": 1} if about else {})})
    W = {w["id"]: w for w in load("wars.json")}
    for i, q in zip(quiz_wins.WARS, wins()):
        w = W[i]
        if re.search(r"\d", w["name"]) and not i.startswith("gothic"):
            continue  # (several wars of one name: Russo-Turkish, Russo-Persian...)
        n = q["n"]
        n = {"War in Afghanistan": "US-led war in Afghanistan"}.get(n, n)
        n = ("" if re.match(r"\w+'s |Wars of Alex", n) else "The ") + n + (" begin" if re.search(r"\b[Ww]ars\b", n) else " begins")
        out.append({"t": "wars", "n": n, "y": w["start"], "p": q["p"], "m": q["y"], "d": q["d"]})
    B = {b["id"]: b for b in load("battles.json")}
    for i in quiz_wins.BATTLES:
        b = B[i]
        out.append({"t": "battles", "n": ("" if b["name"].startswith("Normandy") else "The ") + b["name"], "y": b["year"], "ll": b["ll"]})
    E = {e["id"]: e for e in load("empires.json")}
    for i, n in quiz_events.EMPIRES.items():
        e = E[i]
        y = next(y for y in range(e["years"][0], e["years"][1] + 1) if y and set(e["pol"]) & alive(y))
        top = (e.get("peak") or [0, None])[1]
        y = top if top and set(e["pol"]) & alive(top) else y
        out.append({"t": "empires", "n": n + " begins", "y": e["years"][0], "p": [[p for p in e["pol"] if p in alive(y)], []], "m": y, "d": span(*e["years"])})
    assert len({q["n"] for q in out}) == len(out), [q["n"] for q in out if sum(q["n"] == o["n"] for o in out) > 1]
    assert max(len(q["n"]) for q in out) <= 50, [q["n"] for q in out if len(q["n"]) > 50]
    return out


def main():
    d = {"name": names(), "foes": foes(), "years": years(), "ruler": rulers(), "won": wins(), "order": order()}
    (DATA / "quizzes.json").write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print({k: len(v) for k, v in d.items()}, f"{(DATA / 'quizzes.json').stat().st_size / 1000:.0f} KB")
    for k in ("name", "foes", "ruler", "won"):
        n = {}
        for q in d[k]:
            for r in q["r"]:
                n[r] = n.get(r, 0) + 1
        print(k, n)


if __name__ == "__main__":
    main()
