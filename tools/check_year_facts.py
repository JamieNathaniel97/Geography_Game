"""Checks tools/year_facts.py against Wikipedia: a landmark's year must stand in a sentence about finishing or opening it; an earthquake's, an eruption's or a
wreck's day must stand in its article; the United Nations' numbers must follow from its list of members. Prints what doesn't, to be looked at by hand.

Run: python tools/check_year_facts.py FOLDER      (the pages are kept in FOLDER)
"""
import collections
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import wikileads  # noqa: E402
import year_facts as F  # noqa: E402

KNOWN = {"Great Pyramid of Giza"}  # (the end of Khufu's reign in tools/rulers.py; its article says about 2600 BC and that the work took some 26 years)
DATA = pathlib.Path(__file__).resolve().parent.parent / "data"
MONTHS = "January February March April May June July August September October November December".split()
DONE = re.compile(r"complet|finish|open|inaugurat|dedicat|consecrat|unveil|built|erected|establish|declar|designat|created|begun|began|first|move|paint|strike|struck|rang|generat|structural|construction|stand|install|proclaim", re.I)


def plain(t):
    return re.sub(r"\s+", " ", re.sub(r"<ref[^>]*/>|<ref.*?</ref>|<!--.*?-->|<[^>]+>", " ", t, flags=re.S).replace("&nbsp;", " ").replace("[[", "").replace("]]", ""))


def has_day(t, y, m, d):
    y, M = abs(y), MONTHS[m - 1]
    return any(re.search(p, t, re.I) for p in (rf"\b{d}(?:st|nd|rd|th)?(?:\s*[–-]\s*\d+)?\s+{M}\b", rf"\b{M}\s+{d}\b", rf"\|\s*0?{m}\s*\|\s*0?{d}\s*[|}}]")) and str(y) in t


def main(folder):
    marks = {x["name"]: x for x in json.loads((DATA / "landmarks.json").read_text(encoding="utf-8"))}
    ships = {x["name"]: x for x in json.loads((DATA / "wrecks.json").read_text(encoding="utf-8"))}
    title = lambda x: {"Batavia (ship)": "Batavia (1628 ship)"}.get(x.get("title"), x.get("title") or x["name"])  # (moved since data/wrecks.json was made)
    pages = wikileads.leads([title(marks[f[0]]) for f in F.FINISHED] + [n[8] for n in F.NATURE] + [title(ships[w]) for w in F.WRECKS] + ["Member states of the United Nations"], folder, whole=True)
    bad = 0
    for f in F.FINISHED:
        t = plain(pages[title(marks[f[0]])])
        near = [t[max(0, m.start() - 130):m.end() + 130] for m in re.finditer(rf"(?<!\d){abs(f[1])}(?!\d)", t)]
        if not any(DONE.search(x) for x in near) and f[0] not in KNOWN:
            bad += 1
            print(f"landmark: {f[0]} {f[1]}: " + (near[0] if near else "the year isn't in its article"))
    for k, y, m, d, name, *_, page in F.NATURE:
        t = plain(pages[page])
        if not (has_day(t, y, m, d) if m and d else str(abs(y)) in t):
            bad += 1
            print(f"{k}: {name} {y}-{m}-{d}: " + ("not in " + page if t.strip() else "no such page: " + page))
    for w, (m, d) in F.WRECKS.items():
        if not has_day(plain(pages[title(ships[w])]), ships[w]["year"], m, d):
            bad += 1
            print(f"wreck: {w} {ships[w]['year']}-{m}-{d}")
    # the members' list: one row a country, with the day it joined; those of 1945 to 1991 that are gone are told in its notes
    joined = collections.Counter(int(y) for y in re.findall(r"\{\{dts\|[^}]*?(\d{4})[^}]*\}\}|", pages["Member states of the United Nations"]) if y)
    print("United Nations: today's members by the year they joined:", dict(sorted(joined.items())), "together", sum(joined.values()))
    print(f"{len(F.FINISHED)} landmarks, {len(F.NATURE)} earthquakes and eruptions, {len(F.WRECKS)} wrecks: {bad} to look at")


if __name__ == "__main__":
    main(pathlib.Path(sys.argv[1]))
