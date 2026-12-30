"""The days of the game's battles, and of its people's births and deaths, for the time machine's "What's happening" and "On this day" (Empires_and_wars.md, T4):
tools/event_dates.json. A day is kept only where Wikidata (CC0) and the box at the top of the Wikipedia article give the same one; where the two differ by the ten
to thirteen days between the old calendar and the new, the article's; where only the article has one, that one. Any other difference: no day.

{"battles": {id: [first day, last day]}, "people": {id: [born, died]}}: a day is [year, month, day], [year] where only the year is sure, or null (about, unknown).
Before 1582 (and later in some countries) the calendar is the old one, as history books have it.

Run: python tools/fetch_event_dates.py FOLDER      (what Wikidata and Wikipedia say is kept in FOLDER)
"""
import json
import pathlib
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import wikileads  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "tools" / "event_dates.json"
MONTHS = {m: i + 1 for i, m in enumerate("january february march april may june july august september october november december".split())}
MON = "|".join(MONTHS)

# read by hand from the articles' boxes, where the two don't agree or the box is written in a way of its own; None: no day (its date is disputed, or only about)
BATTLES = {
    "Battle of Stalingrad": ["1942-7-17", "1943-2-2"], "Battle of Thermopylae": None, "Battle of Badr": ["624-3-13"], "Battle of Marathon": None, "Gallipoli Campaign": ["1915-2-19", "1916-1-9"],
    "Battle of Kursk": ["1943-7-5", "1943-8-23"], "Normandy landings": ["1944-6-6"], "Battle of the Somme": ["1916-7-1", "1916-11-18"], "Battle of Cannae": ["-216-8-2"], "Battle of Salamis": None,
    "Battle of Midway": ["1942-6-4", "1942-6-7"], "Battle of the Teutoburg Forest": None, "Battle of Moscow": ["1941-10-2", "1942-1-7"], "Battle of Actium": ["-31-9-2"], "Battle of Iwo Jima": ["1945-2-19", "1945-3-26"],
    "Battle of Gaugamela": ["-331-10-1"], "Battle of the Bulge": ["1944-12-16", "1945-1-28"], "Battle of Poltava": ["1709-7-8"], "Battle of Kosovo": ["1389-6-15"], "First Battle of the Marne": ["1914-9-5", "1914-9-12"],
    "Battle of Okinawa": ["1945-4-1", "1945-6-22"], "Battle of Zama": None, "Battle of Kadesh": None, "Battle of the Trench": None, "Battle of Ankara": None, "Bay of Pigs invasion": ["1961-4-17", "1961-4-20"],
    "Battle of Issus": ["-333-11-5"], "Battle of Plataea": None, "Battle of Tannenberg": ["1914-8-26", "1914-8-30"], "Battle of Chaeronea": None, "Battle of Alesia": None, "Battle of the Hydaspes": None,
    "Marco Polo Bridge incident": ["1937-7-7", "1937-7-9"], "Battle of Monte Cassino": ["1944-1-17", "1944-5-18"], "Battle of Carrhae": None, "Battle of the Granicus": None,
    "Second Battle of El Alamein": ["1942-10-23", "1942-11-4"], "Battle of Panipat": ["1526-4-21"], "Battle of Talas": None, "Battle of Pharsalus": ["-48-8-9"], "Battle of Lake Trasimene": ["-217-6-21"],
    "Battle of Covadonga": None, "Battle of Mu'tah": None, "Battle of Guadalete": None, "Battle of the Camel": ["656-12-8"], "Battle of Cambrai": ["1917-11-20", "1917-12-7"], "Battle of Kiev": ["1941-8-23", "1941-9-26"],
    "Battle of Fort Sumter": ["1861-4-12", "1861-4-13"], "Battle of Khaybar": None, "Second Battle of Kharkov": ["1942-5-12", "1942-5-28"], "Battle of Culloden": ["1746-4-16"], "Battle of Liège": ["1914-8-5", "1914-8-16"],
    "Battle of Leuctra": ["-371-7-6"], "Battle of Siffin": ["657-7-26", "657-7-28"], "Battle of the Trebia": None, "Battle of Aachen": ["1944-9-12", "1944-10-21"], "Battle of Red Cliffs": None,
    "Battles of Saratoga": ["1777-9-19", "1777-10-7"], "Battle of Vimy Ridge": ["1917-4-9", "1917-4-12"], "Battle of Hue": ["1968-1-31", "1968-3-2"], "Fall of Tenochtitlan": ["1521-5-26", "1521-8-13"],
    "Battle of Changping": None, "Battle of Gaixia": None, "Battle of Goose Green": ["1982-5-28", "1982-5-29"], "Battle of Algiers": None, "Battle of Diu": ["1509-2-3"], "Battle of Gate Pā": ["1864-4-29"],
    "Battle of Gettysburg": ["1863-7-1", "1863-7-3"], "Battle of Ia Drang": ["1965-11-14", "1965-11-18"], "Battle of Gravelines": ["1588-8-8"], "Battle of Lützen": ["1632-11-16"], "Battle of Mogadishu": ["1993-10-3", "1993-10-4"],
}
PEOPLE = {"Julius Caesar": [[-100, 7, 12], [-44, 3, 15]], "Isaac Newton": [[1643, 1, 4], [1727, 3, 31]]}  # (the new calendar's days, as in his article; Christmas Day 1642 in the England of his birth)


def ask(ids):
    u = "https://www.wikidata.org/w/api.php?" + urllib.parse.urlencode(dict(action="wbgetentities", ids="|".join(ids), props="claims", format="json"))
    for _ in range(6):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "map-facts-checker/1.0"}), timeout=60))["entities"]
        except urllib.error.HTTPError as e:
            if e.code != 429:
                raise
            time.sleep(int(e.headers.get("Retry-After") or 20))
    raise SystemExit("Wikidata is busy; try again later")


def day(ent, *props):
    """The day of the first of these properties that has one: the preferred statement, else the only day the others agree on."""
    for p in props:
        got = {}
        for c in ent.get("claims", {}).get(p, []):
            v = c["mainsnak"].get("datavalue", {}).get("value")
            if v and v["precision"] == 11 and c["rank"] != "deprecated" and v["time"][0] == "+":
                got.setdefault(c["rank"], set()).add(re.sub(r"^\+0*", "", v["time"])[:-10])
        best = got.get("preferred") or got.get("normal")
        if best and len(best) == 1:
            return best.pop()
    return None


def wikidata(sets, folder):
    f = folder / "wikidata.json"
    if f.exists():
        return json.loads(f.read_text(encoding="utf-8"))
    ids, ent = sorted({x["id"] for s in sets.values() for x in s if re.fullmatch(r"Q\d+", x["id"])}), {}
    for i in range(0, len(ids), 50):
        ent.update(ask(ids[i:i + 50]))
        time.sleep(1.5)
    e = lambda x: ent.get(x["id"], {})
    out = {"battles": {x["id"]: [day(e(x), "P580", "P585"), day(e(x), "P582", "P585")] for x in sets["battles"]}, "people": {x["id"]: [day(e(x), "P569"), day(e(x), "P570")] for x in sets["people"]}}
    f.write_text(json.dumps(out), encoding="utf-8")
    return out


def field(text, name):
    m = re.search(r"\n\s*\|\s*" + name + r"\s*=(.*?)(?=\n\s*\||\n\}\})", text, flags=re.S | re.I)
    return re.sub(r"<ref.*?(</ref>|/>)|<!--.*?-->", " ", m.group(1), flags=re.S).replace("&nbsp;", " ") if m else ""


def days(s):
    """Every day the field gives: {(month, day)}."""
    out = {(int(m[1]), int(m[2])) for m in re.finditer(r"\|\s*\d{1,4}\s*\|\s*(\d{1,2})\s*\|\s*(\d{1,2})\s*(?=[|}])", s)}
    s = re.sub(r"[\[\]]", " ", s)
    out |= {(MONTHS[m[2].lower()], int(m[1])) for m in re.finditer(r"(\d{1,2})\s+(" + MON + r")\b", s, flags=re.I)}
    out |= {(MONTHS[m[1].lower()], int(m[2])) for m in re.finditer(r"(" + MON + r")\s+(\d{1,2})(?!\d)", s, flags=re.I)}
    out |= {(MONTHS[m[2].lower()], int(m[1])) for m in re.finditer(r"(\d{1,2})\s*(?:[–-]|and|to|/)\s*\d{1,2}\s+(" + MON + ")", s, flags=re.I)}
    return {(m, d) for m, d in out if 1 <= m <= 12 and 1 <= d <= 31}


ABOUT = re.compile(r"circa|\bc\.|unknown|between|\bor\b|tradition|before|after|early|late |century|likely|probab|\?|/|–|\{\{c", re.I)
of_year = lambda m, d: sum((0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30)[:m]) + d


def person(year, wd, text):
    """[year, month, day], [year] or None."""
    if text.startswith("\n" + "'" * 3):
        w = tuple(int(v) for v in wd.split("-")[-2:]) if wd else None
        return [year, *w] if w in days(text) else [year] if w else None
    plain = re.sub(r"\(.*?\)|\{\{efn.*|\{\{(Gregorian|New Style)[^}]*\}\}", "", text, flags=re.S)
    if ABOUT.search(plain) or (text.strip() and str(abs(year)) not in re.findall(r"\d+", text)):
        return None
    text = re.sub(r"\|\s*[dm]f\s*=\s*\w+", "", text)
    got, w = days(re.sub(r"(\|\s*\d{1,4}\s*\|\s*\d{1,2}\s*\|\s*\d{1,2}\s*)\|\s*\d{1,4}\s*\|[^}]*", r"\1", text)), tuple(int(v) for v in wd.split("-")[-2:]) if wd else None
    if w in got:
        return [year, *w]
    if len(got) == 1 or "Gregorian to Julian" in text:
        g = next(iter(got), None)
        if g and (not w or 9 <= (of_year(*g) - of_year(*w)) % 365 <= 14):
            return [year, *g]
    return [year] if text.strip() or w else None


def told(text, name):
    """A box's field; without one (composers have no box), the article's first sentences."""
    m = field(text, name)
    p = re.search(r"\n'{3}.{0,900}", text, flags=re.S)
    return m if m.strip() or not p else re.sub(r"<ref.*?(</ref>|/>)", " ", p.group(0), flags=re.S)


def main(folder):
    folder.mkdir(parents=True, exist_ok=True)
    load = lambda f: json.loads((ROOT / "data" / f).read_text(encoding="utf-8"))
    sets = {"battles": load("battles.json"), "people": load("people.json")}
    wd, title = wikidata(sets, folder), lambda x: x.get("title") or x["name"]
    text = wikileads.leads([title(x) for s in sets.values() for x in s], folder)
    out, odd = {"battles": {}, "people": {}}, []
    split = lambda s: [int(v) * (-1 if s[0] == "-" and i == 0 else 1) for i, v in enumerate(s.lstrip("-").split("-"))]
    for x in sets["battles"]:
        if x["name"] in BATTLES:
            v = BATTLES[x["name"]]
            out["battles"][x["id"]] = [split(d) for d in v] if v else None
            continue
        v, box = [split(d) for d in wd["battles"].get(x["id"], [None, None]) if d], days(field(text[title(x)], "date"))
        if not v or any(tuple(d[1:]) not in box for d in v):
            odd.append(f"{x['name']}: Wikidata {v}, the article {sorted(box)}")
            v = None
        out["battles"][x["id"]] = v[:1] if v and v[0] == v[-1] else v
    for x in sets["people"]:
        w = wd["people"].get(x["id"], [None, None])
        out["people"][x["id"]] = PEOPLE.get(x["name"]) or [person(x[k], w[i], told(text[title(x)], f)) for i, (k, f) in enumerate((("born", "birth_date"), ("died", "death_date")))]
    OUT.write_text(json.dumps(out, separators=(",", ":")), encoding="utf-8", newline="\n")
    ps = [d for v in out["people"].values() for d in v]
    print(f"battles: {sum(bool(v) for v in out['battles'].values())} of {len(out['battles'])} with a day; births and deaths: {sum(bool(d) and len(d) == 3 for d in ps)} with a day, {sum(bool(d) and len(d) == 1 for d in ps)} with only the year, {ps.count(None)} unsure")
    print("\n".join(odd))


if __name__ == "__main__":
    main(pathlib.Path(sys.argv[1]))
