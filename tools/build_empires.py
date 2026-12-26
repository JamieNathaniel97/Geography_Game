"""Builds data/empires.json for the featured empires' cards and stories (Empires_and_wars.md, T2) from
tools/empires_facts.py, linking each empire to its polities on the time machine's map (data/history/index.json, made by
tools/build_history_map.py): "pol" becomes the polities' numbers there. Prints names it can't find.

Run from the repo root:  python tools/build_empires.py [--commercial]
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import empires_facts as F  # noqa: E402
import sources  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "empires.json"


def main():
    commercial = sources.commercial_flag()
    idx = json.loads((ROOT / "data" / "history" / "index.json").read_text(encoding="utf8"))
    num = {p["n"]: i for i, p in enumerate(idx["polities"])}

    def area(p, year):
        era = next(x for x in idx["eras"] if x["from"] <= year <= x["to"])
        rows = json.loads((ROOT / "data" / "history" / era["file"]).read_text(encoding="utf8"))["rows"]
        return next(r[3] for r in rows if r[0] == p and r[1] <= year <= r[2])

    out, missing = [], []
    for k, e in F.EMPIRES.items():
        pols = []
        for n in e["pol"]:
            if n in num:
                pols.append(num[n])
            else:
                missing.append(f"{k}: {n}")
        rec = {"id": k, **{x: e[x] for x in ("n", "own", "years", "caps", "gov", "lang", "rel", "rose", "fell", "after")},
               "peak": list(e["peak"]), "pol": pols}
        big = {num[n]: [area(num[n], F.AT_LARGEST[n]), F.AT_LARGEST[n]] for n in e["pol"] if n in F.AT_LARGEST}
        if big:
            rec["big"] = big  # (the state's size and year for "At its largest", where the map's own largest isn't right)
        if e.get("story"):
            rec["story"] = True
        if e.get("check"):
            rec["check"] = True
        if not e["pol"]:
            rec["noMap"] = True  # (not on Cliopatria's map: the Comanche, Benin)
        out.append(rec)
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=0) + "\n", encoding="utf8", newline="\n")
    sources.record(OUT, ["own", "cliopatria"], commercial)
    print(f"{len(out)} empires -> {OUT} ({OUT.stat().st_size // 1024} KB); stories: {[r['n'] for r in out if r.get('story')]}")
    print("  not on the map:", [r["n"] for r in out if r.get("noMap")])
    for m in missing:
        print("  ! polity not found:", m)


if __name__ == "__main__":
    main()
