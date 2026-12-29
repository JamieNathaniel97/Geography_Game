"""Builds data/war-cards.json: the cards of the wars that have a story on the time machine (jobs/OVERNIGHT6.md T7; js/timemachine.js, "the wars"),
from data/wars.json (tools/build_wars.py), data/battles.json (the names of its battles) and the stories in data/timelines/.

Each card: {id, n (name), from, to, sides: [[[member, its years, if they aren't the war's], ...], [...]], won: 0, 1, "draw" or "none", treaty,
deaths: [low, high], unsure: the sources disagree a lot, why, changed, battles: [name, ...], v (where the map goes: its story's first view), stories: [[id, title], ...]}

A war story names its war itself (WAR, tools/timelines/<id>.py). ALSO has the other wars that a story tells, and the wars told by stories that were there before.

Run from the repo root, after tools/build_wars.py or tools/build_timelines.py:  python tools/build_war_cards.py
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sources  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "war-cards.json"
ALSO = {
    "punicwars": ["first-punic", "third-punic"], "opiumwars": ["second-opium"], "germanunificationwars": ["second-schleswig", "austro-prussian", "franco-prussian"],
    "alexander": ["alexander"], "vikings": ["viking-britain"], "crusades": ["first-crusade", "second-crusade", "third-crusade", "fourth-crusade"], "mongolempire": ["mongol-conquests"],
    "rashiduncaliphate": ["muslim-conquests"], "iberia": ["reconquista"], "napoleon": ["napoleonic"], "israelpalestine": ["arab-israeli-1948", "suez", "six-day", "yom-kippur"],
}


def year(y):
    return f"{-y} BC" if y < 0 else str(y)


def years(a, b):
    if a == b:
        return year(a)
    return f"{-a}–{-b} BC" if b < 0 else f"{year(a)}–{year(b)}"


def members(side, war):
    """each once, in the list's order, with its years where they aren't the whole war's"""
    by = {}
    for m in side:
        by.setdefault(m["n"], []).append((m["from"], m["to"]))
    return [[n] + ([] if y == [(war["start"], war["end"])] else [", ".join(years(*q) for q in y)]) for n, y in by.items()]


def main():
    wars = {w["id"]: w for w in json.loads((ROOT / "data" / "wars.json").read_text(encoding="utf8"))}
    battles = {b["id"]: b for b in json.loads((ROOT / "data" / "battles.json").read_text(encoding="utf8"))}
    tell, view = {}, {}
    for p in sorted((ROOT / "data" / "timelines").glob("*.json")):
        if p.name == "index.json":
            continue
        d = json.loads(p.read_text(encoding="utf8"))
        for k in ([d["war"]] if d.get("war") else []) + ALSO.get(d["id"], []):
            if k not in wars:
                raise SystemExit(f"{d['id']}: no war {k} in data/wars.json")
            tell.setdefault(k, []).append([d["id"], d["title"]])
            view.setdefault(k, d["stops"][0]["v"])
    out = []
    for k, told in tell.items():
        w = wars[k]
        if w["end"] is None:
            raise SystemExit(f"{k}: still being fought: no before and after")
        bs = sorted((battles[b] for b in w["battles"]), key=lambda b: b["year"])
        out.append({"id": k, "n": w["name"], "from": w["start"], "to": w["end"], "sides": [members(s, w) for s in w["sides"]], "won": {"a": 0, "b": 1, "draw": "draw"}.get(w["win"], "none"),
                    **({"treaty": w["treaty"]} if w["treaty"] else {}), **({"deaths": w["deaths"]} if w["deaths"] else {}), **({"unsure": 1} if w.get("check") else {}), "why": w["why"], "changed": w["changed"],
                    **({"battles": [f"{b['name']} ({year(b['year'])})" for b in bs]} if bs else {}), "v": view[k], "stories": told})
    out.sort(key=lambda c: (c["from"], c["to"]))
    OUT.write_text(json.dumps({"wars": out}, ensure_ascii=False, separators=(",", ":")), encoding="utf8")
    sources.record("data/war-cards.json", ["own", "wikidata"])
    print(f"wrote data/war-cards.json: {len(out)} wars, {OUT.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
