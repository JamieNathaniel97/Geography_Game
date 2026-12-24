"""Makes a single-page preview of the app for publishing as a claude.ai artifact (for testing).

The page has the CSS and JS inlined and loads d3/topojson from a CDN; the data files are copied
next to it. The real app (index.html) is unchanged. Usage:

  python tools/make_preview.py <output folder>
"""
import base64
import json
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CDN = {
    "vendor/d3.min.js": "https://cdnjs.cloudflare.com/ajax/libs/d3/7.8.5/d3.min.js",
    "vendor/topojson-client.min.js": "https://cdn.jsdelivr.net/npm/topojson-client@3.1.0/dist/topojson-client.min.js",
    "vendor/d3-geo-projection.min.js": "https://cdn.jsdelivr.net/npm/d3-geo-projection@4.0.0/dist/d3-geo-projection.min.js",
}



def merge_detail(src, out_data, k=3):
    """Merges a detail level's tiles k×k into one file each, and rewrites the index in the preview's states file."""
    import json, math
    sys.path.insert(0, str(ROOT / "tools"))
    import geopack  # (the tiles' coordinates are packed: read them plain, write them packed again)
    code = src.name[:-len("-detail")]
    states = out_data / f"{code}-states.json"
    fc = json.loads(states.read_text(encoding="utf8"))
    d = fc["detail"]
    big = d["deg"] * k
    groups = {}
    for name, w, s_, e, n in d["tiles"]:
        key = (math.floor(w / big + 1e-9), math.floor(s_ / big + 1e-9))
        groups.setdefault(key, []).append(name)
    (out_data / src.name).mkdir(parents=True, exist_ok=True)

    def lines(g, acc):
        if not g:
            return
        t = g["type"]
        if t == "LineString":
            acc.append(g["coordinates"])
        elif t == "MultiLineString":
            acc.extend(g["coordinates"])
        elif t == "GeometryCollection":
            for x in g["geometries"]:
                lines(x, acc)
    tiles = []
    for (ix, iy), names in sorted(groups.items()):
        feats, coast, borders = [], [], []
        for nm in names:
            t = geopack.load(src / f"{nm}.json")
            feats += t["features"]
            lines(t.get("coast"), coast)
            lines(t.get("borders"), borders)
        name = f"{ix}_{iy}"
        tile = {"type": "FeatureCollection", "features": feats,
                "coast": {"type": "MultiLineString", "coordinates": coast},
                "borders": {"type": "MultiLineString", "coordinates": borders}}
        (out_data / src.name / f"{name}.json").write_text(geopack.dumps(tile), encoding="utf8")
        tiles.append([name, ix * big, iy * big, (ix + 1) * big, (iy + 1) * big])
    d["tiles"], d["deg"] = tiles, big
    states.write_text(json.dumps(fc, separators=(",", ":")), encoding="utf8")

def main(out):
    out = pathlib.Path(out)
    (out / "data").mkdir(parents=True, exist_ok=True)
    html = (ROOT / "index.html").read_text(encoding="utf8")
    head = re.search(r"<head>(.*?)</head>", html, re.S).group(1)
    body = re.search(r"<body>(.*?)</body>", html, re.S).group(1)
    title = re.search(r"<title>.*?</title>", head).group(0)
    css = (ROOT / "css" / "app.css").read_text(encoding="utf8").replace("../fonts/", "fonts/")

    def script(m):
        src = m.group(1)
        if src in CDN:
            return f'<script src="{CDN[src]}"></script>'
        return "<script>\n" + (ROOT / src).read_text(encoding="utf8") + "\n</script>"

    body = re.sub(r'<script src="([^"]+)"></script>', script, body)
    # flags go inside the page (the test artifact has a file limit; the real app uses data/flags/)
    # shrunk to 240 px wide here (320 until 2026-12-03, when the page passed 15 MB): the page may be at most 16 MB
    # (Mexico's coats of arms alone are 4 MB at full size)
    def small(p):
        from PIL import Image
        import io
        im = Image.open(p)
        if im.width > 240:
            im = im.resize((240, round(im.height * 240 / im.width)), Image.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, "WEBP", quality=82)
        return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()
    flags = {p.stem: small(p) for p in sorted((ROOT / "data" / "flags").glob("*.webp"))}
    for d in sorted(x for x in (ROOT / "data" / "flags").iterdir() if x.is_dir()):  # states, provinces, counties
        flags.update({f"{d.name}/" + p.stem: small(p) for p in sorted(d.glob("*.webp"))})
    # the History games' portraits too (data/people/: 245 files would nearly fill the artifact's 512)
    pdir = ROOT / "data" / "people"
    portraits = {p.stem: small(p) for p in sorted(pdir.glob("*.webp"))} if pdir.exists() else {}
    body = "<script>window.GG_FLAGS=" + json.dumps(flags) + ";window.GG_PORTRAITS=" + json.dumps(portraits) + ";</script>\n" + body
    page = "\n".join([title, '<meta name="claude:viewport-fit-sides" content="cover">',
                      "<style>\n" + css + "\nhtml,body{height:100%}\n</style>", body])
    (out / "geography-game.html").write_text(page, encoding="utf8")
    for f in ("world-50m.json", "world-110m.json", "countries.json", "relief.jpg", "us-states.json", "states.json", "lakes.json", "tribal-us.json",
              "ca-provinces.json", "provinces.json", "tribal-ca.json",
              "uk-historic.json", "uk-ceremonial.json", "counties-historic.json", "counties-ceremonial.json",
              "uk-nations.json", "uk-nations-info.json", "in-states.json", "in-parts.json", "cn-provinces.json", "cn-parts.json", "ru-regions.json", "ru-parts.json", "au-states.json", "au-parts.json", "tribal-au.json", "mx-states.json", "mx-parts.json", "tribal-mx.json", "br-states.json", "br-parts.json", "tribal-br.json", "de-states.json", "de-parts.json", "jp-states.json", "jp-parts.json", "fr-states.json", "fr-parts.json", "it-states.json", "it-parts.json", "es-states.json", "es-parts.json", "esp-states.json", "esp-parts.json", "ng-states.json", "ng-parts.json", "ar-states.json", "ar-parts.json", "at-states.json", "at-parts.json", "cz-states.json", "cz-parts.json", "pl-states.json", "pl-parts.json", "nl-states.json", "nl-parts.json", "be-states.json", "be-parts.json", "ber-states.json", "ber-parts.json", "se-states.json", "se-parts.json", "za-states.json", "za-parts.json", "nz-states.json", "nz-parts.json", "pt-states.json", "pt-parts.json", "co-states.json", "co-parts.json", "ch-states.json", "ch-parts.json", "cl-states.json", "cl-parts.json", "my-states.json", "my-parts.json", "kr-states.json", "kr-parts.json", "pe-states.json", "pe-parts.json", "eg-states.json", "eg-parts.json", "ee-states.json", "ee-parts.json", "lt-states.json", "lt-parts.json", "lv-states.json", "lv-parts.json", "is-states.json", "is-parts.json", "dk-states.json", "dk-parts.json", "fi-states.json", "fi-parts.json", "no-states.json", "no-parts.json", "hu-states.json", "hu-parts.json", "ro-states.json", "ro-parts.json", "gr-states.json", "gr-parts.json", "ua-states.json", "ua-parts.json", "tr-states.json", "tr-parts.json", "pk-states.json", "pk-parts.json", "th-states.json", "th-parts.json", "vn-states.json", "vn-parts.json", "ph-states.json", "ph-parts.json", "id-states.json", "id-parts.json", "sa-states.json", "sa-parts.json", "ir-states.json", "ir-parts.json", "et-states.json", "et-parts.json", "ke-states.json", "ke-parts.json", "ma-states.json", "ma-parts.json", "sk-states.json", "sk-parts.json", "si-states.json", "si-parts.json", "bg-states.json", "bg-parts.json", "hr-states.json", "hr-parts.json", "rs-states.json", "rs-parts.json", "uy-states.json", "uy-parts.json", "bo-states.json", "bo-parts.json", "cu-states.json", "cu-parts.json", "ec-states.json", "ec-parts.json", "ve-states.json", "ve-parts.json", "lk-states.json", "lk-parts.json", "bd-states.json", "bd-parts.json", "np-states.json", "np-parts.json", "uz-states.json", "uz-parts.json", "kz-states.json", "kz-parts.json", "tn-states.json", "tn-parts.json", "gh-states.json", "gh-parts.json", "tz-states.json", "tz-parts.json", "cd-states.json", "cd-parts.json", "dz-states.json", "dz-parts.json", "by-states.json", "by-parts.json", "mk-states.json", "mk-parts.json", "al-states.json", "al-parts.json", "md-states.json", "md-parts.json", "ba-states.json", "ba-parts.json", "am-states.json", "am-parts.json", "jo-states.json", "jo-parts.json", "ge-states.json", "ge-parts.json", "az-states.json", "az-parts.json", "iq-states.json", "iq-parts.json", "ae-states.json", "ae-parts.json", "om-states.json", "om-parts.json", "cr-states.json", "cr-parts.json", "hn-states.json", "hn-parts.json", "gt-states.json", "gt-parts.json", "do-states.json", "do-parts.json", "pa-states.json", "pa-parts.json", "mz-states.json", "mz-parts.json", "mn-states.json", "mn-parts.json", "ci-states.json", "ci-parts.json", "mm-states.json", "mm-parts.json", "ug-states.json", "ug-parts.json", "zm-states.json", "zm-parts.json", "sn-states.json", "sn-parts.json", "cm-states.json", "cm-parts.json", "mg-states.json", "mg-parts.json", "ao-states.json", "ao-parts.json", "kg-states.json", "kg-parts.json", "kh-states.json", "kh-parts.json", "la-states.json", "la-parts.json", "af-states.json", "af-parts.json", "tw-states.json", "tw-parts.json", "sv-states.json", "sv-parts.json", "ht-states.json", "ht-parts.json", "py-states.json", "py-parts.json", "ni-states.json", "ni-parts.json", "pg-states.json", "pg-parts.json", "na-states.json", "na-parts.json", "zw-states.json", "zw-parts.json", "rw-states.json", "rw-parts.json", "sd-states.json", "sd-parts.json", "ml-states.json", "ml-parts.json", "mr-states.json", "mr-parts.json", "ne-states.json", "ne-parts.json", "ly-states.json", "ly-parts.json", "td-states.json", "td-parts.json", "bf-states.json", "bf-parts.json", "tg-states.json", "tg-parts.json", "bj-states.json", "bj-parts.json", "lr-states.json", "lr-parts.json", "gm-states.json", "gm-parts.json", "gw-states.json", "gw-parts.json", "gn-states.json", "gn-parts.json", "sl-states.json", "sl-parts.json", "ga-states.json", "ga-parts.json", "gq-states.json", "gq-parts.json", "cg-states.json", "cg-parts.json", "cf-states.json", "cf-parts.json", "bi-states.json", "bi-parts.json", "dj-states.json", "dj-parts.json", "er-states.json", "er-parts.json", "mw-states.json", "mw-parts.json", "ss-states.json", "ss-parts.json", "so-states.json", "so-parts.json", "sz-states.json", "sz-parts.json", "ls-states.json", "ls-parts.json", "bw-states.json", "bw-parts.json", "st-states.json", "st-parts.json", "km-states.json", "km-parts.json", "cv-states.json", "cv-parts.json", "mu-states.json", "mu-parts.json", "sc-states.json", "sc-parts.json", "kw-states.json", "kw-parts.json", "lb-states.json", "lb-parts.json", "sy-states.json", "sy-parts.json", "ye-states.json", "ye-parts.json", "il-states.json", "il-parts.json", "ps-states.json", "ps-parts.json", "bt-states.json", "bt-parts.json", "tl-states.json", "tl-parts.json", "tj-states.json", "tj-parts.json", "tm-states.json", "tm-parts.json", "kp-states.json", "kp-parts.json", "lu-states.json", "lu-parts.json", "mt-states.json", "mt-parts.json", "me-states.json", "me-parts.json", "xk-states.json", "xk-parts.json", "cy-states.json", "cy-parts.json", "li-states.json", "li-parts.json", "ad-states.json", "ad-parts.json", "sm-states.json", "sm-parts.json", "bh-states.json", "bh-parts.json", "qa-states.json", "qa-parts.json", "bn-states.json", "bn-parts.json", "sg-states.json", "sg-parts.json", "mv-states.json", "mv-parts.json", "mc-states.json", "mc-parts.json", "va-states.json", "va-parts.json", "sr-states.json", "sr-parts.json", "gy-states.json", "gy-parts.json", "bz-states.json", "bz-parts.json", "jm-states.json", "jm-parts.json", "tt-states.json", "tt-parts.json", "bs-states.json", "bs-parts.json", "bb-states.json", "bb-parts.json", "gd-states.json", "gd-parts.json", "dm-states.json", "dm-parts.json", "lc-states.json", "lc-parts.json", "vc-states.json", "vc-parts.json", "kn-states.json", "kn-parts.json", "ag-states.json", "ag-parts.json", "ws-states.json", "ws-parts.json", "to-states.json", "to-parts.json", "vu-states.json", "vu-parts.json", "sb-states.json", "sb-parts.json", "fj-states.json", "fj-parts.json", "nr-states.json", "nr-parts.json", "tv-states.json", "tv-parts.json", "pw-states.json", "pw-parts.json", "fm-states.json", "fm-parts.json", "mh-states.json", "mh-parts.json", "ki-states.json", "ki-parts.json", "disputes.json", "airport-sets.json", "people.json", "battles.json", "wrecks.json"):
        shutil.copy(ROOT / "data" / f, out / "data" / f)
    (out / "data" / "timelines").mkdir(exist_ok=True)  # (the timelines kept offline; the app fetches the others when they're opened)
    for f in ("index", "us", "au", "br", "ru"):
        shutil.copy(ROOT / "data" / "timelines" / f"{f}.json", out / "data" / "timelines" / f"{f}.json")
    if (out / "data" / "relief").exists():
        shutil.rmtree(out / "data" / "relief")
    shutil.copytree(ROOT / "data" / "relief", out / "data" / "relief")
    # the finest relief level (16384 px, ~300 tiles) is left out of the preview: the artifact may hold only 512 files
    ri = json.loads((out / "data" / "relief" / "index.json").read_text(encoding="utf8"))
    # and the sharpest (43200 px, 5° tiles, ~1,500) only for a few places to try it: the Alps, the Himalayas, the Grand Canyon
    # and Rockies, Iceland ([west, south, east, north])
    SHOW = [(5, 44, 15, 48), (75, 26, 95, 36), (-115, 35, -105, 42), (-25, 63, -13, 67)]
    def shown(n):
        tx, ty = map(int, n.split("_")); w, nn = -180 + tx * 5, 90 - ty * 5
        return any(w < e and w + 5 > ww and nn > ss and nn - 5 < no for ww, ss, e, no in SHOW)
    keep = []
    for lv in ri["levels"]:
        if lv["w"] == 43200:
            lv["tiles"] = [n for n in lv["tiles"] if shown(n)]
            for f in (out / "data" / "relief" / "43200").glob("*.jpg"):
                if f.stem not in lv["tiles"]:
                    f.unlink()
            keep.append(lv)
        elif lv["w"] < 16384:
            keep.append(lv)
    ri["levels"] = keep
    (out / "data" / "relief" / "index.json").write_text(json.dumps(ri), encoding="utf8")
    shutil.rmtree(out / "data" / "relief" / "16384", ignore_errors=True)
    # country maps' detail levels (tools/detail.py): their tile folders
    # merged into 9° blocks here (the preview artifact may hold only 512 files; the repo keeps the 3° tiles)
    for d in (ROOT / "data").glob("*-detail"):
        if (out / "data" / d.name).exists():
            shutil.rmtree(out / "data" / d.name)
        merge_detail(d, out / "data")
    # Earth mode's layers (tools/build_earth.py): data/earth/ and its volcano summaries
    if (out / "data" / "earth").exists():
        shutil.rmtree(out / "data" / "earth")
    shutil.copytree(ROOT / "data" / "earth", out / "data" / "earth")
    (out / "media").mkdir(exist_ok=True)
    for f in (ROOT / "media").glob("Learning_mode_clip*"):
        shutil.copy(f, out / "media" / f.name)
    (out / "fonts").mkdir(exist_ok=True)
    for f in [*(ROOT / "fonts").glob("*.woff"), *(ROOT / "fonts").glob("*.woff2")]:  # (Barlow's are woff2)
        shutil.copy(f, out / "fonts" / f.name)
    print("preview written to", out)


if __name__ == "__main__":
    main(sys.argv[1])
