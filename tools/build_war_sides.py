"""The wars' sides as the time machine's states (Empires_and_wars.md, T5a "Who's at war?" and T5b "Pick the sides").

data/wars.json names each side's members in plain words ("France", "Prussia"); the time machine's map
(data/history/, Cliopatria) has its own names, which change over the years ("Kingdom of France" until 1791, "First
French Empire" in 1805, "French Third Republic" in 1914). For each war this finds, in the year it shows (the year in its
first 15 when the most members are on the map), the states each member was: by the names in ALIAS (patterns), else by
a state whose name holds the member's name as whole words. Groupings (names in brackets: "(British Empire)") and
colonies are left out: a game's answers are the countries themselves.

Writes data/history/war-sides.json: {"wars": [{"id", "n", "y", "a": [state numbers], "b": [...]}]}, only the wars with
both sides on the map. Run after tools/build_history_map.py and whenever data/wars.json changes:
    python tools/build_war_sides.py
"""
import json
import pathlib
import re
import unicodedata

ROOT = pathlib.Path(__file__).resolve().parent.parent
HIST = ROOT / "data" / "history"

# member name -> a pattern for the states' names (lower case, without brackets), for names that don't simply appear in them
ALIAS = {
    "France": r"^(kingdom of france|bourbon kingdom of france|first french empire|second french empire|french (first|second|third|fourth|fifth) republic|french consulate|french directory|vichy france|france|french republic)$",
    "Free France": r"^(french (third|fourth) republic|france)$",
    "Russia": r"^(russian empire|tsardom of russia|russian federation|russian republic|russian state|union of soviet socialist republics)$",
    "Soviet Union": r"^(union of soviet socialist republics|republics of the soviet union)$",
    "Soviet Russia": r"^(republics of the soviet union|russian republic|russian state|union of soviet socialist republics)$",
    "Prussia": r"^(kingdom of prussia|brandenburg prussia|duchy of prussia|north german confederation|german empire)$",
    "Portugal": r"^(kingdom of portugal|portuguese republic|portugal)$",
    "Syria": r"^(syrian arab republic|second syrian republic|republic of syria)$",
    "Sparta": r"^peloponnesian league$",
    "Great Britain": r"^(kingdom of great britain|united kingdom|kingdom of england)$",
    "England": r"^(kingdom of england|commonwealth of england|norman england|anglo saxon england)$",
    "United Kingdom": r"^(united kingdom|kingdom of great britain)$",
    "Britain": r"^(united kingdom|kingdom of great britain)$",
    "Denmark–Norway": r"^denmark norway$",
    "Poland–Lithuania": r"^(polish lithuanian commonwealth|polish lithuania kingdom)$",
    "Poland": r"^(kingdom of poland|second polish republic|republic of poland|polish lithuanian commonwealth|duchies of poland)$",
    "United States": r"^united states of america$",
    "Austria": r"^(habsburg monarchy|austrian empire|austria hungary|republic of austria|second republic of austria)$",
    "Habsburg Monarchy": r"^(habsburg monarchy|austrian empire)$",
    "Austria-Hungary": r"^austria hungary$",
    "Iran": r"^(safavid dynasty|afsharid iran|qajar dynasty|pahlavi dynasty|islamic republic of iran)$",
    "Persia": r"^(achaemenid empire|parthian empire|sasanian empire|safavid dynasty|afsharid iran|qajar dynasty|pahlavi dynasty)$",
    "Qajar Iran": r"^qajar dynasty$",
    "Israel": r"^state of israel$",
    "Egypt": r"^(arab republic of egypt|kingdom of egypt|khedivate of egypt|united arab republic|muhammad ali dynasty|mamluk sultanate)$",
    "Macedonia": r"^(macedonian empire|antigonid macedonia)$",
    "Spain": r"^(kingdom of spain|francoist spain|crown of castile)$",
    "Habsburg Spain": r"^kingdom of spain$",
    "Sweden": r"^(kingdom of sweden|united kingdoms of sweden and norway)$",
    "Konbaung Burma": r"^(konbaung dynasty|burma)$",
    "Zulu Kingdom": r"^zululand$",
    "Argentina": r"^(argentine republic|argentine confederation)$",
    "India": r"^republic of india$",
    "Pakistan": r"^islamic republic of pakistan$",
    "China": r"^(people s republic of china|republic of china|qing dynasty|ming dynasty)$",
    "South Korea": r"^republic of korea$",
    "North Korea": r"^democratic people s republic of korea$",
    "North Vietnam": r"^democratic republic of vietnam$",
    "South Vietnam": r"^republic of vietnam$",
    "Libya": r"libya",
    "Iraq": r"^(iraqi republic|kingdom of iraq|republic of iraq)$",
    "Kingdom of Italy": r"^kingdom of italy$",
    "Italy": r"^(kingdom of italy|republic of italy)$",
    "Hittite Empire": r"^hittites$",
    "Ptolemies": r"^ptolemaic kingdom$",
    "Antigonids": r"^(antigonid dynasty|antigonid macedonia)$",
    "Seleucids": r"^seleucid empire$",
    "Seleucid Empire": r"^seleucid empire$",
    "Thebes": r"^theban hegemony$",
    "Yuan dynasty": r"^yuan dynasty$",
    "Japan": r"^(empire of japan|japan|tokugawa shogunate)$",
    "Ottomans": r"^ottoman empire$",
    "Mughals": r"^mughal empire$",
    "Marathas": r"^maratha empire$",
    "Aztecs": r"^aztec triple alliance$",
    "Incas": r"^inca empire$",
    "Venice": r"^republic of venice$",
    "Genoa": r"^republic of genoa$",
    "Germany": r"^(german empire|weimar republic|nazi germany|german reich|federal republic of germany|germany)$",
    "Nazi Germany": r"^(nazi germany|german reich)$",
    "Netherlands": r"^(dutch republic|kingdom of the netherlands|netherlands|batavian republic)$",
    "Dutch Republic": r"^dutch republic$",
    "Greece": r"^(kingdom of greece|first hellenic republic|second hellenic republic|third hellenic republic|greece)$",
    "Turkey": r"^(republic of turkey|turkey|ottoman empire)$",
    "Ethiopia": r"^(ethiopian empire|ethiopia)$",
    "Vietnam": r"^(socialist republic of vietnam|democratic republic of vietnam)$",
    "Mexico": r"^(mexico|united mexican states|first mexican empire|second mexican empire)$",
}

# (and where the name meant another state from a year on: "China" is the People's Republic from 1950, not Taiwan)
FROM_YEAR = {"China": (1950, r"^people s republic of china$")}

norm = lambda s: re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode())).strip()


def main():
    idx = json.loads((HIST / "index.json").read_text(encoding="utf8"))
    P = idx["polities"]
    alive = {}  # state -> [(from, to)]
    for e in idx["eras"]:
        for r in json.loads((HIST / e["file"]).read_text(encoding="utf8"))["rows"]:
            alive.setdefault(r[0], []).append((r[1], r[2], r[3]))
    names = [norm(p["n"]) for p in P]
    real = [i for i, p in enumerate(P) if not p["n"].startswith("(") and not re.search(r"colon|africa$|\bindia$|indochina|mandate|protectorate", p["n"], re.I)]
    area = lambda i, y: max([a for f, t, a in alive.get(i, []) if f <= y <= t] or [0])

    def states(member, y):
        pat = ALIAS.get(member)
        if member in FROM_YEAR and y >= FROM_YEAR[member][0]:
            pat = FROM_YEAR[member][1]
        if pat:
            hits = [i for i in real if re.search(pat, names[i]) and area(i, y)]
        else:
            k = norm(member)
            hits = [i for i in real if names[i] == k and area(i, y)]
            if not hits and len(k) >= 4:
                hits = [i for i in real if re.search(r"\b" + re.escape(k) + r"\b", names[i]) and area(i, y)]
        return sorted(hits, key=lambda i: -area(i, y))[:2]

    wars = json.loads((ROOT / "data" / "wars.json").read_text(encoding="utf8"))
    out = []
    for w in wars:
        if len(w["sides"]) < 2:
            continue
        end = w["end"] if w.get("end") is not None else idx["end"]
        best = None
        for y in range(max(w["start"], idx["start"]), min(end, w["start"] + 15, idx["end"]) + 1):
            sides = []
            for side in w["sides"][:2]:
                got = []
                for m in side:
                    if (m.get("from") is None or m["from"] <= y) and (m.get("to") is None or m["to"] >= y):
                        got += [s for s in states(m["n"], y) if s not in got]
                sides.append(got)
            a, b = sides
            both = set(a) & set(b)  # (a civil war on one state's map: no use to a game)
            a, b = [s for s in a if s not in both], [s for s in b if s not in both]
            if a and b and (best is None or len(a) + len(b) > len(best[1]) + len(best[2])):
                best = (y, a, b)
        if best:
            out.append({"id": w["id"], "n": w["name"], "y": best[0], "a": best[1], "b": best[2]})
    (HIST / "war-sides.json").write_text(json.dumps({"wars": out}, ensure_ascii=False, separators=(",", ":")), encoding="utf8")
    print(f"{len(out)} of {len(wars)} wars have both sides on the time machine's map")
    for x in out[:: max(1, len(out) // 25)]:
        print(f"  {x['y']}: {x['n']}: {[P[i]['n'] for i in x['a']]} v {[P[i]['n'] for i in x['b']]}")


if __name__ == "__main__":
    main()
