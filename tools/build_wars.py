"""Builds data/wars.json for the war layer, war cards and war quizzes (Empires_and_wars.md, T3/T5) from the hand-checked
list in tools/wars_extra.py: each war's sides with every member's years, the winner, treaty, deaths, region, and the
H2 battles (data/battles.json) that belong to it (by the battle's "war" name, within the war's years).
Also checks the list: unknown winners, members' years outside the war, ongoing wars with an end, duplicate ids.

Run from the repo root:  python tools/build_wars.py [--commercial]
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sources  # noqa: E402
import wars_extra as X  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "wars.json"
AS_OF = "December 2026"


def member(s, start, end):
    m = re.match(r"^(.*?)@(-?\d+)?(?:\.\.(-?\d+))?$", s)  # "Name@join..leave", "Name@join", "Name@..leave"
    if not m:
        return {"n": s, "from": start, "to": end}
    a = int(m.group(2)) if m.group(2) else start
    b = int(m.group(3)) if m.group(3) else end
    return {"n": m.group(1), "from": a, "to": b}


def main():
    commercial = sources.commercial_flag()
    battles = json.loads((ROOT / "data" / "battles.json").read_text(encoding="utf8"))
    problems, out, ids = [], [], set()
    for w in X.WARS:
        if w["id"] in ids:
            problems.append(f"{w['id']}: duplicate id")
        ids.add(w["id"])
        end = w["end"] if w["end"] is not None else 2026
        if w["ongoing"] and (w["end"] is not None or w["win"] is not None):
            problems.append(f"{w['id']}: ongoing but has an end or a winner")
        if not w["ongoing"] and w["win"] not in ("a", "b", "draw", "inconclusive"):
            problems.append(f"{w['id']}: winner {w['win']!r}")
        sides = []
        for side in (w["a"], w["b"]):
            ms = []
            for s in side:
                mm = member(s, w["start"], end)
                if mm["from"] < w["start"] or mm["to"] > end or mm["from"] > mm["to"]:
                    problems.append(f"{w['id']}: {s} years outside the war ({w['start']}..{end})")
                ms.append(mm)
            sides.append(ms)
        names = {w["name"], *w["aka"]}
        linked = [b["id"] for b in battles if b.get("war") in names and w["start"] - 1 <= (b.get("year") or 0) <= end + 1]
        rec = {"id": w["id"], "name": w["name"], "start": w["start"], "end": w["end"], "sides": sides, "win": w["win"],
               "treaty": w["treaty"], "deaths": list(w["deaths"]) if w["deaths"] else None, "src": w["src"], "region": w["region"],
               "why": w["why"], "changed": w["changed"], "battles": linked}
        if w["ongoing"]:
            rec["ongoing"] = True
            rec["asOf"] = AS_OF
        if w["featured"]:
            rec["featured"] = True
        if w["check"]:
            rec["check"] = True
        out.append(rec)
    out.sort(key=lambda r: (r["start"], r["name"]))
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=0) + "\n", encoding="utf8", newline="\n")
    sources.record(OUT, ["own"], commercial)
    linked = {b for r in out for b in r["battles"]}
    print(f"{len(out)} wars -> {OUT} ({OUT.stat().st_size // 1024} KB); {len(linked)} of {len(battles)} battles linked to a war")
    print(f"  ongoing: {[r['name'] for r in out if r.get('ongoing')]}")
    print(f"  featured: {[r['name'] for r in out if r.get('featured')]}")
    print(f"  to check: {sum(1 for r in out if r.get('check'))}")
    unlinked = sorted({b.get("war") for b in battles if b["id"] not in linked and b.get("war")})
    print(f"  battles' wars not in the list ({len(unlinked)}): {', '.join(unlinked[:60])}")
    for p in problems:
        print("  !", p)


if __name__ == "__main__":
    main()
