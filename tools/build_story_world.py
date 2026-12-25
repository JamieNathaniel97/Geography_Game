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

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import geopack  # noqa: E402
import sources  # noqa: E402
import storycoast  # noqa: E402
import tlkit  # noqa: E402

SKIP = {"T-010", "T-Siachen Glacier", "T-Ashmore", "T-Indian Ocean Ter.", "T-334", "T-260"}  # (Antarctica, and land with nobody living there)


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
        out.append({"type": "Feature", "id": iso, "properties": {"n": n, "held": [[0, None, "x"]]}, "geometry": tlkit.rounded(shapely.orient_polygons(g, exterior_cw=True), nd)})
    return out


if __name__ == "__main__":
    feats = storycoast.reach(features())[0]
    for f in feats:
        del f["properties"]["held"]
    p = ROOT / "data" / "story-world.json"
    p.write_text(geopack.dumps({"type": "FeatureCollection", "features": feats}, ensure_ascii=False, separators=(",", ":")), encoding="utf8")
    sources.record("data/story-world.json", ["naturalearth"])
    print(f"wrote {p.name}: {len(feats)} countries and territories, {p.stat().st_size // 1024} KB")
