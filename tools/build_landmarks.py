"""Builds data/landmarks.json for the landmarks games (World_features_games.md, F7): every landmark in
tools/landmarks_extra.py with its position, country, kind, the year it was built (where Wikidata has one) and a short
description, plus a photo with a free licence where there is one.

Run from the repo root:  python tools/build_landmarks.py [--images] [--commercial]
  --images  also downloads a 480 px WebP photo per landmark into data/landmarks/<id>.webp, only when the photo's
            licence is free (public domain, CC0, CC BY, CC BY-SA: checked file by file with the Commons API); the
            record keeps the credit and licence for the card.
Sources: English Wikipedia (positions, page photo, short description) and Wikidata (CC0: built year), both through
their ordinary APIs (the Wikidata Query Service was rate-limiting this evening); countries from the position, with
Natural Earth's countries.
"""
import io
import json
import pathlib
import re
import sys
import time
import urllib.parse
import urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import landmarks_extra as X  # noqa: E402
import sources  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
DL = ROOT / "tools" / "downloads"
if not (DL / "ne10").exists():
    DL = ROOT.parent / "Geography_Game" / "tools" / "downloads"
OUT = ROOT / "data" / "landmarks.json"
IMG_DIR = ROOT / "data" / "landmarks"
IMG_WIDTH = 480
UA = {"User-Agent": "GaiaQuestBuild/1.0 (offline geography quiz; data build script)"}
FREE = ("public domain", "pd", "cc0", "cc by", "cc-by", "cc by-sa", "cc-by-sa")


def get(url, params, tries=4):
    u = url + "?" + urllib.parse.urlencode({**params, "format": "json", "formatversion": 2})
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            wait = int(e.headers.get("Retry-After", "30")) if e.code == 429 else 10 * (i + 1)
            print("  HTTP", e.code, "waiting", wait, flush=True)
            time.sleep(min(wait, 300))
        except Exception as e:
            print("  error", e, flush=True)
            time.sleep(10 * (i + 1))
    raise RuntimeError("request failed: " + u[:120])


def slug(t):
    s = re.sub(r"\(.*?\)", "", t).lower()
    s = re.sub(r"[^a-z0-9]+", "-", s.encode("ascii", "ignore").decode()).strip("-")
    return s[:40]


def main():
    commercial = sources.commercial_flag()
    images = "--images" in sys.argv
    entries = [(t, k, ["ancient7"]) for t, k in X.ANCIENT7] + [(t, k, ["new7"]) for t, k in X.NEW7] + [(t, k, []) for t, k in X.FAMOUS]
    titles = [e[0] for e in entries]
    pages = {}
    for i in range(0, len(titles), 40):
        d = get("https://en.wikipedia.org/w/api.php", {"action": "query", "titles": "|".join(titles[i:i + 40]), "redirects": 1,
                "prop": "coordinates|pageprops|pageimages|description", "ppprop": "wikibase_item", "piprop": "name", "colimit": "max"})
        q = d["query"]
        back = {}
        for r in q.get("normalized", []) + q.get("redirects", []):
            back[r["to"]] = back.get(r["from"], r["from"])
        for p in q["pages"]:
            orig = back.get(p["title"], p["title"])
            while orig in back:
                orig = back[orig]
            pages[orig] = p
        time.sleep(1)
    # Wikidata: built year (P571 inception, else P580 start), and the image (P18) as a fallback photo
    qids = [p.get("pageprops", {}).get("wikibase_item") for p in pages.values()]
    qids = [q for q in qids if q]
    wd = {}
    for i in range(0, len(qids), 50):
        d = get("https://www.wikidata.org/w/api.php", {"action": "wbgetentities", "ids": "|".join(qids[i:i + 50]), "props": "claims"})
        wd.update(d.get("entities", {}))
        time.sleep(1)

    def claim_year(ent, prop):
        for c in ent.get("claims", {}).get(prop, []):
            v = c.get("mainsnak", {}).get("datavalue", {}).get("value", {})
            t = v.get("time") if isinstance(v, dict) else None
            if t:
                y = int(t.lstrip("+-").split("-")[0])
                return -y if t.startswith("-") else y
        return None

    def claim_str(ent, prop):
        for c in ent.get("claims", {}).get(prop, []):
            v = c.get("mainsnak", {}).get("datavalue", {}).get("value")
            if isinstance(v, str):
                return v
        return None

    # countries by position (Natural Earth admin-0), the nearest within 50 km for coastal and offshore places
    import geopandas as gpd
    from shapely.geometry import Point
    adm = gpd.read_file(DL / "ne10" / "ne_10m_admin_0_countries.geojson")[["ADM0_A3", "geometry"]]

    def country_of(ll):
        pt = Point(ll)
        hit = adm[adm.contains(pt)]
        if len(hit):
            return hit.iloc[0]["ADM0_A3"]
        d = adm.distance(pt)
        return adm.iloc[d.idxmin()]["ADM0_A3"] if d.min() < 0.5 else None

    out, missing, used = [], [], set()
    for title, kind, sets in entries:
        p = pages.get(title)
        if not p or p.get("missing"):
            missing.append(title + " (no page)")
            continue
        q = p.get("pageprops", {}).get("wikibase_item")
        ent = wd.get(q, {}) if q else {}
        if "coordinates" in p:
            co = p["coordinates"][0]
            ll = [round(co["lon"], 4), round(co["lat"], 4)]
        else:  # no position on the Wikipedia page: Wikidata's (P625)
            v = next((c["mainsnak"]["datavalue"]["value"] for c in ent.get("claims", {}).get("P625", []) if "datavalue" in c["mainsnak"]), None)
            if not v:
                missing.append(title + " (no coordinates)")
                continue
            ll = [round(v["longitude"], 4), round(v["latitude"], 4)]
        lid = slug(title)
        while lid in used:
            lid += "-2"
        used.add(lid)
        rec = {"id": lid, "name": re.sub(r"\s*\((statue|Victoria|Auckland)\)$", "", p["title"]), "title": p["title"], "wd": q,
               "kind": "natural" if title in X.NATURAL else kind, "sets": sets + ["famous"], "ll": ll, "iso": country_of(ll),
               "desc": p.get("description") or "", "built": claim_year(ent, "P571") or claim_year(ent, "P580"),
               "image": p.get("pageimage") or claim_str(ent, "P18")}
        if title in X.BIG:  # a big area: a tap within r km counts as spot on
            rec["r"] = X.BIG[title]
        if title in X.DISPUTED:  # shown as "Israel*" with the note
            rec["iso"], rec["disputed"] = X.DISPUTED[title]
        out.append(rec)
    if images:
        fetch_images(out)
    else:
        for r in out:
            r.pop("image", None)
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=0) + "\n", encoding="utf8", newline="\n")
    srcs = ["wikidata", "naturalearth"] + (["commons"] if images else [])
    sources.record(OUT, srcs, commercial)
    print(f"{len(out)} landmarks -> {OUT} ({OUT.stat().st_size // 1024} KB)")
    for k in sorted({r["kind"] for r in out}):
        print(f"  {k}: {sum(r['kind'] == k for r in out)}")
    print("  no country:", [r["name"] for r in out if not r["iso"]])
    print("  (built years come from Wikidata and are patchy: check them before a game shows them)")
    for m in missing:
        print("  ! missing:", m)


def fetch_images(recs):
    from PIL import Image
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    kept = skipped = 0
    for r in recs:
        f = r.pop("image", None)
        r["img"] = None
        if not f:
            continue
        name = urllib.parse.unquote(f).replace("_", " ")
        try:
            d = get("https://commons.wikimedia.org/w/api.php", {"action": "query", "titles": "File:" + name, "prop": "imageinfo",
                    "iiprop": "url|extmetadata", "iiurlwidth": IMG_WIDTH})
            pg = d["query"]["pages"][0]
            if "imageinfo" not in pg:
                skipped += 1
                continue
            info = pg["imageinfo"][0]
            meta = info.get("extmetadata", {})
            lic = meta.get("LicenseShortName", {}).get("value", "")
            if not lic.lower().startswith(FREE):
                skipped += 1
                continue
            artist = re.sub(r"<[^>]+>", "", meta.get("Artist", {}).get("value", "")).strip()
            out = IMG_DIR / f"{r['id']}.webp"
            if not out.exists():
                with urllib.request.urlopen(urllib.request.Request(info["thumburl"], headers=UA), timeout=60) as resp:
                    im = Image.open(io.BytesIO(resp.read())).convert("RGB")
                im.thumbnail((IMG_WIDTH, IMG_WIDTH))
                im.save(out, "WEBP", quality=68)
                time.sleep(2.5)  # Commons answers bursts with 429s: paced (as fetch_country_data.py)
            r["img"] = {"credit": artist[:120] or "Wikimedia Commons", "licence": lic, "file": name}
            kept += 1
        except Exception as e:
            print("  picture failed for", r["name"], e)
    total = sum(p.stat().st_size for p in IMG_DIR.glob("*.webp"))
    print(f"pictures: {kept} free ones in data/landmarks/ ({total // 1024} KB), {skipped} skipped (no free picture)")


if __name__ == "__main__":
    main()
