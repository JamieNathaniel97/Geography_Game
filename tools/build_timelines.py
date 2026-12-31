"""Builds the timelines and stories (Timelines.md; jobs/OVERNIGHT6.md T0): data/timelines/<id>.json and
data/timelines/index.json, which the app reads with js/timelines.js.

Each timeline is a module in tools/timelines/ (one file per id), defining:
    TITLE        what it's called in menus ("How the United States grew", "Germany, 1815–1990")
    KIND         "parts": a country map's own parts forming, joining, splitting and merging (the US statehood timeline)
                 "land":  land a country held, year by year, drawn on its own map (Russia's timeline)
                 "story": a guided story on the world map in the time machine: the camera moves, captions, markers
    MAP          the map it's drawn on: a country map's dataset key ("us", "ru"), or "world" (stories)
    GROUP        "country", "empire", "world" or "war" (the stories menu's sections)
    SUBJECTS     what it belongs to: ISO3 codes of the countries it's about, or empire ids, for the "story" buttons
    MIN, MAX     its years (MAX is "today" for a land timeline)
    STOPS        [(year, caption)] for parts and land, or (year, caption, {"f": [(flag file, whose)]}) to show the flags
                 of that year's changes beside its caption; for stories a list of dicts (see below)
    CREDIT       the sources, shown with it
  parts:  PARTS  {part id: [(year, unit), ...]}: each part's unit from that year on (unit "@" = the part itself; a key
                 of UNITS = part of that unit; "~KEY" = belonged to another country then, UNITS[KEY] says which; "#sea" =
                 under the sea then, as the Dutch polders were; before its first year the land is "not yet formed")
          UNITS  {key: name}
          COUNT  ("state", "states", "All 50 states") to say how many there are when STOPS has no caption for a year
          PAIRS  True to work out the borders between the map's parts (a map whose file has no border pairs)
          LINES  [(from, to, line)] (or a function giving them): extra borders drawn in those years, inside a part
                 (Baden-Württemberg's three Länder of 1945–1952, divided Berlin)
          SUBS   for a map whose parts' own pieces moved between units (the Philippines' provinces between its
                 regions): {sub id: (part id, name, [(year, unit), ...])}, each sub-part's units as PARTS gives a part's
                 (keys of UNITS; "@" = its part's own unit), with PARTS = {}. Then SELF {part id: unit key}: the unit a part
                 is in today (its card has no note while all its sub-parts are in it), and sub_shapes(): {sub id: shape},
                 cut to the map's parts (tlkit.cut_subparts), for the borders between sub-parts (tlkit.near_borders)
          LIT    True to colour the sub-parts on their own (New Zealand's, Brazil's): only those that change in a year are lit,
                 not the whole part, and a part can be the country's in part (Mato Grosso's side of a captaincy's line). A tap on
                 land that wasn't the country's then, or not yet a state, says what it was (js/timelines.js, groundCard); with
                 GAINS {key: how land was gained} and that key as a sub-part's fourth value (the US's purchases), also how it
                 was gained, and with BECAME ("A state from") the year it became one
  land:   PIECES  from tlkit.piece(...) (base=1: the country's own land, whose taps go to the map's part under it),
                 today() (a line: today's border), WHO / WHOSE ("Russia", "Russia's"), INTRO; and optionally PARTS, UNITS,
                 PAIRS (or SUBS, SELF, LIT) as for parts, to show the map's parts forming as well (Mexico's states), with UNFORMED the legend's
                 name for a part not yet formed ("Not yet a state"); WAS (year, name, its possessive) for a country
                 that changed its name: the old one, before that year, in the cards and the legend (Siam until 1939);
                 OTHERS for a country that never held land beyond its map (the US): the legend's name for land not its own then
                 RINGS {part: year} for small parts that weren't a place of their own before then (Canberra): no ring until it
                 A piece's "as" ("Run by Greece") words its card for land run but not made part of the country,
                 until its "as_to" year if it became part of the country later (Arica: held by Chile 1880, Chile's 1929);
                 the card lists each span it was held under what it was then ("A vassal state of Siam: 1867–1904").
                 An "as" that starts with "Claimed" ("Claimed by Bolivia": the Chaco) is land it never held: hatched, with
                 "Claimed" in the legend, and "The claim" in place of "Gained from" on its card. "as_from": the "as" holds only from
                 that year (Trøndelag: Sweden's 1658–1660, in union with it 1814–1905).
                 A piece with "sea" (its card's "Land from": "1852, pumped dry by steam engines") is land that was water
                 in its held years (the Haarlemmermeer and the Zuiderzee polders): drawn as the sea, with a coast, then.
                 A piece with "annexed" (a year) was annexed without most countries' recognition: hatched from then
                 (Crimea, 2014), until its "annexed_to" year if the annexation ended (East Timor, 1976–1999).
                 TINTS {key: (its words in the legend, colour)}: a second colour for pieces with "tint": key, land that wasn't
                 the country's own ("Also ruled by its king": Norway on Denmark's timeline), until the piece's "as_to" year.
                 BOX ((west, south), (east, north)): for land beyond the country's own map, the view the map may zoom
                 out to, and does once you leave today (Bolivia's lost coast, the Puna, Acre and the Chaco).
  story:  HOLDERS {key: {"n": name, "col": "#hex", "flags": [(year, file)], "base": key, "light": True}}
          PIECES  (optional) tlkit.piece(...) with held [(from, to, holder)]; isl=1 for a piece of small islands (drawn
                  with no outline, which would hide them); land="..." for its card's "This land" in words, when the
                  piece is cut for one moment only and its own years would mislead (Sinai east of a ceasefire line)
          POL     (optional) [(Cliopatria polity number, holder, from, to)]: draw that state's own shape for the holder
          STOPS   [{"y": year, "t": caption, "v": (lon, lat, span) the camera (tlkit.view fits a box above the
                  caption), "m": [(kind, lon, lat, label)] markers}]. A year may have a fraction (1945.6, August 1945)
                  so that two moments in one year can differ: the time machine shows the whole year, and the story's
                  states and flags follow the fraction (holders' "from"/"to" and flag years may have fractions too)
          ISO     (optional) {ISO3 or "T-...": [(from, to, holder), ...]}: today's countries, whole, from the one file every such story
                  shares (data/story-world.json, tools/build_story_world.py)
          ROUTES  (optional) {key: route(...)} (tools/worldstory.py): lines that ships or people travel, moment by moment
          a holder with "soft": True is an area with no real border (a faith, a plague): it thins out at its edge
          FRONTS  (optional) [(from, to, [(lon, lat), ...]), ...]: the front lines (tools/warstory.py); WAR its id in data/wars.json; OFF_FRONT
                  the names of the battles shown that weren't at a front
          CONTEXT False to leave the world's other states out (default: drawn faint behind)
          ISLANDS (optional) {(lon, lat) or (west, south, east, north): piece id, a list, or None}: whose an island is that
                  wasn't with the nearest coast; STRIPS True to clear strips of others' coasts (tools/storycoast.py, which
                  runs every story's pieces out past the coast: the app cuts them to the land it has drawn)
          ND      (optional, 2) the grid of its shapes, 10^-ND degrees: 3 for land seen as close up as the Gaza Strip
          Each moment's few words for the folded caption are in tools/timelines/_briefs.py, or in the file's own BRIEFS (one a line).

Run: python tools/build_timelines.py [id ...]      (no ids: all)
"""
import concurrent.futures
import functools
import importlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import geopack  # noqa: E402
import isles  # noqa: E402
import sources  # noqa: E402
import shapely.geometry  # noqa: E402
import story_months  # noqa: E402
import storycoast  # noqa: E402
import tlkit  # noqa: E402
import warstory  # noqa: E402
from timelines._briefs import BRIEFS  # noqa: E402

OUT = ROOT / "data" / "timelines"
MODS = ROOT / "tools" / "timelines"
MARKERS = {"battle", "capital", "city", "whiteflag", "radiation", "treaty", "crown", "ship", "label", "flag", "star", "wall"}


@functools.cache
def world():
    return geopack.load(ROOT / "data" / "story-world.json")["features"]


def world_ids():
    return {f["id"] for f in world()}


def stop_list(m):
    out = []
    for s in m.STOPS:
        if isinstance(s, dict):
            out.append(s)
        else:
            out.append({"y": s[0], "t": s[1], **(s[2] if len(s) > 2 else {})})
    return out


def check(m, d):
    """Mistakes a timeline file mustn't have (the app's tests check the same on every file)."""
    errs = []
    ys = [s["y"] for s in d["stops"]]
    if ys != sorted(ys):
        errs.append("stops out of order")
    if any(y < d["min"] or y > d["max"] for y in ys):
        errs.append("a stop outside MIN..MAX")
    if d.get("parts") or d.get("subs"):
        P = tlkit.map_parts(d["map"])
        for pid, ch in d["parts"].items():
            if pid not in P:
                errs.append(f"no part {pid} on the map {d['map']}")
            if [c[0] for c in ch] != sorted(c[0] for c in ch):
                errs.append(f"{pid}: changes out of order")
            for y, u in ch:
                if u and u not in ("@", "#sea") and u.lstrip("~") not in d.get("units", {}):
                    errs.append(f"{pid}: unknown unit {u}")
        for sid, s in d.get("subs", {}).items():
            if s["p"] not in P:
                errs.append(f"sub {sid}: no part {s['p']} on the map {d['map']}")
            ch = s["ch"]
            if [c[0] for c in ch] != sorted(c[0] for c in ch):
                errs.append(f"sub {sid}: changes out of order")
            for y, u in ch:
                if u and u not in ("@", "#sea") and u.lstrip("~") not in d.get("units", {}):
                    errs.append(f"sub {sid}: unknown unit {u}")
        if d.get("subs"):
            have = {s["p"] for s in d["subs"].values()}
            mine = {p for p in P if not p.startswith("T-")}
            if have != mine:
                errs.append(f"sub-parts cover {sorted(have)}, the map's parts are {sorted(mine)}")
            for p, u in d.get("self", {}).items():
                if u not in d.get("units", {}):
                    errs.append(f"self {p}: unknown unit {u}")
        if d.get("stops") and not d.get("count"):
            years = sorted({c[0] for ch in d["parts"].values() for c in ch} | {c[0] for s in d.get("subs", {}).values() for c in s["ch"]})
            missing = [y for y in years if y not in ys and d["min"] <= y <= d["max"]]
            if missing:
                errs.append(f"no caption for the change years {missing}")
    if d["kind"] in ("land", "story"):
        H = d.get("holders", {})
        for f in d.get("pieces", {}).get("features", []):
            for h in f["properties"]["held"]:
                if len(h) > 2 and h[2] not in H:
                    errs.append(f"piece {f['id']}: unknown holder {h[2]}")
            if "tint" in f["properties"] and not (f["properties"]["tint"] in d.get("tints", {}) and f["properties"].get("as")):
                errs.append(f"piece {f['id']}: a tint needs an entry in TINTS, and an 'as' for its card")
        for a3, held in d.get("iso", {}).items():
            if a3 not in world_ids():
                errs.append(f"no country {a3} in data/story-world.json")
            for h in held:
                if h[2] not in H:
                    errs.append(f"{a3}: unknown holder {h[2]}")
            if [h[0] for h in held] != sorted(h[0] for h in held):
                errs.append(f"{a3}: years out of order")
        for k, r in d.get("routes", {}).items():
            if not any(any(s["y"] >= a for s in d["stops"]) for a, _ in r["at"]):
                errs.append(f"route {k} is never travelled")
        for p in d.get("pol", []):
            if p[1] not in H:
                errs.append(f"polity {p[0]}: unknown holder {p[1]}")
        # (a war story: a battle it shows is within about 120 km of that moment's front line, or named in OFF_FRONT)
        off, F = getattr(m, "OFF_FRONT", ()), d.get("fronts")
        for s in d["stops"] if F else []:
            now = [shapely.LineString(p) for a, b, p in F if a <= s["y"] < b]
            for mk in s.get("m", []):
                far = min((g.distance(shapely.Point(mk[1], mk[2])) for g in now), default=99)
                if mk[0] == "battle" and mk[3] not in off and far > 1.2:
                    errs.append(f"{s['y']}: {mk[3]} is {far:.1f} degrees from the front")
        for s in d["stops"]:
            for mk in s.get("m", []):
                if mk[0] not in MARKERS:
                    errs.append(f"{s['y']}: unknown marker {mk[0]}")
    if errs:
        raise SystemExit(f"{d['id']}: " + "; ".join(errs))


def build(tid):
    m = importlib.import_module(f"timelines.{tid}")
    d = {"id": tid, "title": m.TITLE, "kind": m.KIND, "map": m.MAP, "group": getattr(m, "GROUP", "country"),
         "subjects": list(getattr(m, "SUBJECTS", [])), "min": m.MIN, "max": m.MAX, "stops": stop_list(m),
         "credit": getattr(m, "CREDIT", "")}
    for k in ("INTRO", "WHO", "WHOSE", "WAS", "NOTE", "SPEED", "TWO_LINE", "PREV", "NEXT", "UNFORMED", "BOX", "OTHERS", "GAINS", "BECAME", "RINGS"):
        if hasattr(m, k):
            d[k.lower()] = getattr(m, k)
    if hasattr(m, "TINTS"):
        d["tints"] = {k: {"n": n, "col": c} for k, (n, c) in m.TINTS.items()}
    if m.KIND == "parts" or hasattr(m, "PARTS"):  # (a land timeline can show its map's parts forming too: Mexico's)
        d["parts"] = {k: [list(c) for c in v] for k, v in m.PARTS.items()}
        d["units"] = getattr(m, "UNITS", {})
        if hasattr(m, "COUNT"):
            d["count"] = list(m.COUNT)
        if getattr(m, "PAIRS", False):
            d["pairs"] = tlkit.shared_borders(tlkit.map_parts(m.MAP))
        if hasattr(m, "LINES"):
            d["lines"] = [[a, b, g] for a, b, g in (m.LINES() if callable(m.LINES) else m.LINES)]
        if hasattr(m, "SUBS"):
            d["subs"] = {sid: {"p": p, "n": n, "ch": [list(c) for c in ch], **({"g": g[0]} if g else {})} for sid, (p, n, ch, *g) in m.SUBS.items()}
            d["self"] = dict(m.SELF)
            S, near = m.sub_shapes(), {k: v for k, v in tlkit.map_parts(m.MAP).items() if k.startswith("T-")}
            d["subpairs"] = tlkit.near_borders({**S, **near})  # (with the countries next door: their borders stay on)
            if getattr(m, "LIT", False):
                d["subshapes"] = tlkit.past_coast(S, near.values())
    if m.KIND != "parts":
        d["holders"] = getattr(m, "HOLDERS", {})
        pieces = m.pieces() if hasattr(m, "pieces") else getattr(m, "PIECES", [])
        if m.KIND == "story":
            ISLANDS = dict(getattr(m, "ISLANDS", None) or {})
            if pieces and hasattr(m, "ISLES"):
                pieces, more = isles.split(pieces, m.ISLES, [s["y"] for s in d["stops"]], d["holders"])
                ISLANDS = {**more, **ISLANDS}
            pieces = storycoast.reach(pieces, ISLANDS, getattr(m, "STRIPS", False), parts=True, nd=getattr(m, "ND", 2))[0] if pieces else []
            pieces = storycoast.apart(pieces, d["stops"], [{**f, "properties": {"held": m.ISO[f["id"]]}} for f in world() if f["id"] in m.ISO] if hasattr(m, "ISO") else ())
            for s, b in zip(d["stops"], (m.BRIEFS.strip().split("\n") if hasattr(m, "BRIEFS") else BRIEFS.get(tid, [])), strict=True):
                s["b"] = b
        if pieces:
            d["pieces"] = {"type": "FeatureCollection", "features": pieces}
        if hasattr(m, "ISO"):
            d["iso"] = {k: [list(h) for h in v] for k, v in m.ISO.items()}
        if hasattr(m, "ROUTES"):
            d["routes"] = m.ROUTES
        if hasattr(m, "FRONTS"):
            if hasattr(m, "war"):
                m.war().drawn = [(f["properties"]["held"], shapely.geometry.shape(f["geometry"])) for f in pieces]
            d["fronts"] = m.FRONTS() if callable(m.FRONTS) else m.FRONTS
        if hasattr(m, "WAR"):
            d["war"] = m.WAR
        if hasattr(m, "POL"):
            d["pol"] = [list(p) for p in m.POL]
        if hasattr(m, "today"):
            d["today"] = m.today()
        if hasattr(m, "LEGEND"):
            d["legend"] = m.LEGEND
        if getattr(m, "CONTEXT", True) is False:
            d["context"] = False
    if d["kind"] == "story":
        story_months.put(tid, d["stops"])
    check(m, d)
    if getattr(m, "NO_LINES", False):  # (a war story whose colours show the front by themselves)
        d.pop("fronts", None)
    if d.get("fronts"):
        d["fronts"] = warstory.pack(d["fronts"])
    return d


def write(d):
    OUT.mkdir(exist_ok=True)
    tid = d["id"]
    text = geopack.dumps(d, ensure_ascii=False, separators=(",", ":"))
    (OUT / f"{tid}.json").write_text(text, encoding="utf8")
    sources.record(f"data/timelines/{tid}.json", source_keys(d))
    print(f"wrote data/timelines/{tid}.json: {len(text) // 1024} KB, {len(d['stops'])} stops", flush=True)


def source_keys(d):
    """tools/sources.py's keys for a timeline: the shapes its CREDIT names, and the facts and dates, which are the app's own
    (the flags, data/flags/hist/, are recorded by tools/fetch_hist_flags.py)"""
    named = {"Natural Earth": "naturalearth", "world map": "naturalearth", "Cliopatria": "cliopatria", "geoBoundaries": "geoboundaries", "LINZ": "linz"}
    return ["own"] + [k for w, k in named.items() if w in (d.get("credit") or "")]


def write_index():
    items = []
    for p in sorted(OUT.glob("*.json")):
        if p.name == "index.json":
            continue
        d = json.loads(p.read_text(encoding="utf8"))
        items.append({"id": d["id"], "title": d["title"], "kind": d["kind"], "map": d["map"], "group": d["group"],
                      **({"war": d["war"]} if d.get("war") else {}), "subjects": d["subjects"], "min": d["min"], "max": d["max"], "stops": len(d["stops"]),
                      "kb": round(p.stat().st_size / 1024)})
    order = {"world": 0, "empire": 1, "country": 2, "war": 3}
    items.sort(key=lambda i: (order.get(i["group"], 9), i["title"]))
    (OUT / "index.json").write_text(json.dumps({"items": items}, ensure_ascii=False, separators=(",", ":")), encoding="utf8")
    print(f"wrote data/timelines/index.json: {len(items)} timelines and stories")


def write_fronts():
    """tools/war_fronts.geojson: every war story's front lines, one feature per war and date"""
    out = []
    for p in sorted(OUT.glob("*.json")):
        d = json.loads(p.read_text(encoding="utf8")) if p.name != "index.json" else {}
        by = {}
        for a, b, line in warstory.unpack(d.get("fronts", [])):
            by.setdefault((a, b), []).append(line)
        out += [{"type": "Feature", "properties": {"story": d["id"], "war": d.get("war"), "from": a, "to": b}, "geometry": {"type": "MultiLineString", "coordinates": L}} for (a, b), L in sorted(by.items())]
    if out:
        (ROOT / "tools" / "war_fronts.geojson").write_text('{"type":"FeatureCollection","features":[\n' + ",\n".join(json.dumps(f, separators=(",", ":")) for f in out) + "\n]}\n", encoding="utf8")


def main(ids):
    if not ids:
        ids = sorted(p.stem for p in MODS.glob("*.py") if not p.stem.startswith("_"))
    ids = sorted(ids, key=lambda i: -(OUT / f"{i}.json").stat().st_size if (OUT / f"{i}.json").exists() else 0)  # (the slowest first)
    with concurrent.futures.ProcessPoolExecutor(min(6, len(ids))) as pool:  # (a story takes up to a minute)
        jobs, bad = {pool.submit(build, i): i for i in ids}, []
        for f in concurrent.futures.as_completed(jobs):  # (one with a mistake doesn't stop the others)
            try:
                write(f.result())
            except Exception as e:
                bad.append(jobs[f])
                print(f"NOT BUILT: {jobs[f]}: {e!r}", flush=True)
    write_index()
    write_fronts()
    if bad:
        raise SystemExit(f"not built: {' '.join(sorted(bad))}")


if __name__ == "__main__":
    main(sys.argv[1:])
