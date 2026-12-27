"""Today's countries and territories, once, for the world stories that colour whole countries (independence days, votes for women,
NATO...): data/story-world.json. A story names them by code in its ISO table (tools/build_timelines.py), so its own file holds only
years. They're run out past the coast as every story's pieces are (tools/storycoast.py); js/timelines.js cuts them to the land it draws.

    {"type": "FeatureCollection", "features": [{"id": ISO3 or "T-...", "properties": {"n", "lab", "dots"}, "geometry"}]}

Run: python tools/build_story_world.py      (a few minutes; only after the world map's own shapes change)
"""
import json
import pathlib
import sys

import shapely
from shapely.geometry import shape

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import geopack  # noqa: E402
import sources  # noqa: E402
import storycoast  # noqa: E402
import tlkit  # noqa: E402

# bits of a country on another's mainland that the 1:50m map draws as part of it (and storycoast.reach() gives to the land round them)
ISLANDS = {(-5.31, 35.89): "ESP", (-2.94, 35.29): "ESP", (-5.35, 36.13): None, (-123.06, 48.99): "USA", (113.54, 22.2): "T-446"}  # (Ceuta, Melilla, Gibraltar, Point Roberts, Macao)
SKIP = {"T-010", "T-Siachen Glacier", "T-Ashmore", "T-Indian Ocean Ter.", "T-334", "T-260"}  # (Antarctica, and land with nobody living there)


def cut_out(feats):
    """The features, each without the places on its coast that ISLANDS gives to somebody else."""
    P10, _ = storycoast.ne10()
    for w, v in ISLANDS.items():
        near = shapely.Point(w)
        place = shapely.buffer(min(P10, key=lambda p: (p.distance(near) > 0.05, p.area)), 0.005, quad_segs=1)  # (the smallest one there)
        for f in feats:
            g = shape(f["geometry"])
            if f["id"] != v and g.intersects(place):
                f["geometry"] = tlkit.rounded(shapely.orient_polygons(tlkit.polygonal(shapely.make_valid(g).difference(place)), exterior_cw=True), 3)
    return feats


def features():
    names = {c["id"]: (c["iso"], c["name"]) for c in json.loads((ROOT / "data" / "countries.json").read_text(encoding="utf8"))}
    W = tlkit._world()
    keys = [k for k in W if k not in SKIP]
    big = [k for k in keys if W[k].area > 0.3]  # (simplified together, so that neighbours keep one border)
    small = [k for k in keys if k not in big]
    G = dict(zip(big, shapely.coverage_simplify(shapely.set_precision([W[k] for k in big], 0.001), 0.06)))
    G.update({k: W[k].simplify(0.01) for k in small})
    G["798"] = shapely.union_all([shapely.Point(p).buffer(0.05, quad_segs=2) for p in [(179.2, -8.52), (178.68, -7.48), (176.31, -6.29)]])  # (Tuvalu: too small for the world map)
    out = []
    for k, g in G.items():
        iso, n = names.get(k, (k, k))
        nd = 2 if g.area > 0.3 else 3
        g = tlkit.polygonal(shapely.set_precision(tlkit.polygonal(g), 10 ** -nd))
        if g.is_empty:
            print("empty:", k, n)
            continue
        out.append({"type": "Feature", "id": iso, "properties": {"n": n, "held": [[0, None, iso]]}, "geometry": tlkit.rounded(shapely.orient_polygons(g, exterior_cw=True), nd)})
    return out


def far(feats, least=20):
    """The islands of over `least` km2 that are too far from the rest of their country for reach() to give them to it: Aldabra, Rodrigues, Tristan da Cunha, Robinson Crusoe's."""
    P10, C10 = storycoast.ne10()
    G = [tlkit.polygonal(shape(f["geometry"])) for f in feats]
    tree, whose, more = shapely.STRtree(G), {}, {}
    for p, c in zip(P10, C10):  # (which feature has each of Natural Earth's countries: the one with the most of its land)
        for j in tree.query(p.representative_point(), predicate="intersects"):
            whose.setdefault(c, {}).setdefault(int(j), 0)
            whose[c][int(j)] += p.area
    for p, c in zip(P10, C10):
        if c in whose and storycoast.km2(p) >= least and not len(tree.query(p, predicate="intersects")):
            more.setdefault(max(whose[c], key=whose[c].get), []).append(shapely.simplify(shapely.buffer(p, 0.06, quad_segs=1), 0.03))  # (out to sea, as reach() does)
    for j, L in more.items():
        feats[j]["geometry"] = tlkit.rounded(shapely.orient_polygons(tlkit.union(G[j], *L), exterior_cw=True), 2)
    return feats, sum(map(len, more.values()))


if __name__ == "__main__":
    feats, n = far(storycoast.reach(cut_out(features()), ISLANDS)[0])
    feats = cut_out(feats)  # (and again: running a country out to sea fills its bays)
    for f in feats:
        del f["properties"]["held"]
    p = ROOT / "data" / "story-world.json"
    p.write_text(geopack.dumps({"type": "FeatureCollection", "features": feats}, ensure_ascii=False, separators=(",", ":")), encoding="utf8")
    sources.record("data/story-world.json", ["naturalearth"])
    print(f"wrote {p.name}: {len(feats)} countries and territories, {p.stat().st_size // 1024} KB; {n} far islands")
