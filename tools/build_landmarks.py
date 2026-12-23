"""Builds data/landmarks.json for the landmarks games (World_features_games.md, F7): every landmark in
tools/landmarks_extra.py with its position, country, kind, the year it was built (where Wikidata has one) and a short
description, plus a photo with a free licence where there is one.

Run from the repo root:  python tools/build_landmarks.py [--images] [--commercial] [--add]
       python tools/build_landmarks.py --photos
  --photos  only the photos: every landmark's, at IMG_WIDTH, from the file named in its record (or in
            landmarks_more.PHOTO), kept in tools/downloads/landmarks960; run again to carry on. Once all are there,
            they become data/landmarks/<id>.avif and the records get their credits. Nothing else in the records changes.
  --add     keeps every landmark already in data/landmarks.json as it is, and only looks up the new ones
  --images  also downloads a 960 px photo per landmark into data/landmarks/<id>.avif, only when the photo's
            licence is free (public domain, CC0, CC BY, CC BY-SA: checked file by file with the Commons API); the
            record keeps the credit and licence for the card.
Sources: English Wikipedia (positions, page photo, short description) and Wikidata (CC0: built year), both through
their ordinary APIs (the Wikidata Query Service was rate-limiting this evening); countries from the position, with
Natural Earth's countries.
"""
import hashlib
import io
import json
import os
import pathlib
import re
import sys
import time
import urllib.parse
import urllib.request
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import landmarks_extra as X  # noqa: E402
import landmarks_more as M  # noqa: E402
import sources  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
DL = ROOT / "tools" / "downloads"
if not (DL / "ne10").exists():
    DL = ROOT.parent / "Geography_Game" / "tools" / "downloads"
OUT = ROOT / "data" / "landmarks.json"
IMG_DIR = ROOT / "data" / "landmarks"
IMG_WIDTH = 960  # (480 until 2026-12-22: the photos can be zoomed in now. 960 is one of Commons' own thumbnail sizes)
AVIF_QUALITY = 50  # (about 40% smaller than WebP at 72, and no different by eye: compared 2026-12-22)
UA = {"User-Agent": "GaiaQuestBuild/1.0 (offline geography quiz; data build script)"}
# Natural Earth splits these off; the game puts them under the country (Baikonur, Somaliland)
ISO_FIX = {"KAB": "KAZ", "SOL": "SOM", "PSX": "PSE", "KOS": "XKX"}  # (the last two: the game's own codes)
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
    n_old = len(entries)  # (the first list: tools/landmarks_extra.py; the rest: tools/landmarks_more.py)
    entries += [(t, k, []) for t, k in M.rows(M.EASY) + M.rows(M.HARD)]
    hard = M.HARD_OLD | {t for t, _ in M.rows(M.HARD)}
    level = {t: "obscure" if t in hard else "famous" for t, _, _ in entries}
    kept = []
    if "--add" in sys.argv:
        kept = json.loads(OUT.read_text(encoding="utf8"))[:n_old]
        assert len(kept) == n_old, "the first list has changed: build without --add"
        for rec, (t, _, _) in zip(kept, entries):
            rec["level"] = level[t]
        entries = entries[n_old:]
    big, natural = {**X.BIG, **M.BIG}, X.NATURAL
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
            return ISO_FIX.get(hit.iloc[0]["ADM0_A3"], hit.iloc[0]["ADM0_A3"])
        d = adm.distance(pt)
        a3 = adm.iloc[d.idxmin()]["ADM0_A3"] if d.min() < 0.5 else None
        return ISO_FIX.get(a3, a3)

    out, missing, used = [], [], {rec["id"] for rec in kept}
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
        rec = {"id": lid, "name": re.sub(r"\s*\(.*\)$", "", p["title"]), "title": p["title"], "wd": q,
               "kind": "natural" if title in natural else kind, "sets": sets + ["famous"], "level": level[title], "ll": ll, "iso": country_of(ll),
               "desc": p.get("description") or "", "built": claim_year(ent, "P571") or claim_year(ent, "P580"),
               "image": p.get("pageimage") or claim_str(ent, "P18")}
        if title in big:  # a big area: a tap within r km counts as spot on
            rec["r"] = big[title]
        if title in X.DISPUTED:  # shown as "Israel*" with the note
            rec["iso"], rec["disputed"] = X.DISPUTED[title]
        rec["ll"], rec["desc"] = M.LL.get(title, rec["ll"]), M.DESC.get(title, rec["desc"])
        rec["iso"], rec["name"] = M.ISO.get(title, rec["iso"]), M.NAME.get(title, rec["name"])
        out.append(rec)
    if images:
        fetch_images(out)
        for r in out:
            print("  no photo:", r["name"]) if not r["img"] else None
    else:
        for r in out:
            r.pop("image", None)
    if kept and not images:  # (photos already fetched: keep their credits)
        old = {r["id"]: r.get("img") for r in json.loads(OUT.read_text(encoding="utf8"))}
        for r in out:
            r["img"] = old.get(r["id"])
    out = kept + out
    for rec in out:
        if rec["name"] in M.ISOS:
            rec["isos"] = M.ISOS[rec["name"]]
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


def source_of(f):
    """Where a Commons file's 960 px copy is kept (git-ignored), so pictures can be made again without downloading."""
    return DL / "landmarks960" / (hashlib.md5(f.encode("utf8")).hexdigest()[:20] + ".img")


def encode(job):
    from PIL import Image
    src, out = job
    im = Image.open(src).convert("RGB")
    im.thumbnail((IMG_WIDTH, IMG_WIDTH))
    im.save(out, "AVIF", quality=AVIF_QUALITY, speed=4)


def refresh_photos():
    """Every landmark's photo again: downloads what isn't in tools/downloads/landmarks960 yet (run again to carry on),
    then, once all are there, makes data/landmarks/<id>.avif from them and writes the credits in the records."""
    (DL / "landmarks960").mkdir(parents=True, exist_ok=True)
    recs = json.loads(OUT.read_text(encoding="utf8"))
    want = {}  # id -> file name on Commons
    for r in recs:
        f = M.PHOTO.get(r["name"], (r.get("img") or {}).get("file"))
        if f:
            want[r["id"]] = f
    infos = file_infos(sorted(set(want.values())))
    credits, failed, t0 = {}, [], time.time()
    for n, (lid, f) in enumerate(want.items()):
        info = infos.get(f)
        lic = info and info.get("extmetadata", {}).get("LicenseShortName", {}).get("value", "")
        if not info or not lic.lower().startswith(FREE):
            failed.append((lid, f, "not there, or not free"))
            continue
        artist = re.sub(r"<[^>]+>", "", info["extmetadata"].get("Artist", {}).get("value", "")).strip()
        credits[lid] = {"credit": artist[:120] or "Wikimedia Commons", "licence": lic, "file": f}
        src = source_of(f)
        if src.exists():
            continue
        for i in range(6):
            try:
                with urllib.request.urlopen(urllib.request.Request(info["thumburl"], headers=UA), timeout=60) as resp:
                    data = resp.read()
                part = src.with_suffix(".part")
                part.write_bytes(data)
                part.replace(src)  # (never a half-written picture under its real name)
                break
            except urllib.error.HTTPError as e:
                time.sleep(min(int(e.headers.get("Retry-After") or 30), 120) if e.code == 429 else 5 * (i + 1))
            except Exception:
                time.sleep(5 * (i + 1))
        else:
            failed.append((lid, f, "download failed"))
        time.sleep(1.5)
        if n % 20 == 0:
            print(f"{n} of {len(want)}, {int(time.time() - t0)} s", flush=True)
    for x in failed:
        print("  ! ", *x)
    if failed:
        print(len(failed), "missing: nothing in data/ changed. Run again, or give other files in landmarks_more.PHOTO")
        return
    with ProcessPoolExecutor(max_workers=max(1, (os.cpu_count() or 4) // 2)) as pool:
        list(pool.map(encode, [(source_of(want[lid]), IMG_DIR / f"{lid}.avif") for lid in credits]))
    for old in IMG_DIR.iterdir():
        if old.suffix == ".webp" or old.stem not in credits:
            old.unlink()
    for r in recs:
        r["img"] = credits.get(r["id"])
    OUT.write_text(json.dumps(recs, ensure_ascii=False, indent=0) + "\n", encoding="utf8", newline="\n")
    print(f"done: {len(credits)} photos, {sum(p.stat().st_size for p in IMG_DIR.glob('*.avif')) // 1024} KB")


def file_infos(names):
    """Commons' address, licence and author for each file name (50 a request)."""
    infos = {}
    for i in range(0, len(names), 50):
        q = get("https://commons.wikimedia.org/w/api.php", {"action": "query", "titles": "|".join("File:" + n for n in names[i:i + 50]),
                "prop": "imageinfo", "iiprop": "url|extmetadata", "iiurlwidth": IMG_WIDTH})["query"]
        back = {x["to"]: x["from"] for x in q.get("normalized", [])}
        for pg in q["pages"]:
            if "imageinfo" in pg:
                infos[back.get(pg["title"], pg["title"]).split(":", 1)[1]] = pg["imageinfo"][0]
        time.sleep(1)
    return infos


def fetch_images(recs):
    from PIL import Image
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    kept = skipped = 0
    names = sorted({urllib.parse.unquote(r["image"]).replace("_", " ") for r in recs if r.get("image")})
    infos = file_infos(names)
    for r in recs:
        f = r.pop("image", None)
        r["img"] = None
        if not f:
            continue
        name = urllib.parse.unquote(f).replace("_", " ")
        try:
            info = infos.get(name)
            if not info:
                skipped += 1
                continue
            meta = info.get("extmetadata", {})
            lic = meta.get("LicenseShortName", {}).get("value", "")
            if not lic.lower().startswith(FREE):
                skipped += 1
                continue
            artist = re.sub(r"<[^>]+>", "", meta.get("Artist", {}).get("value", "")).strip()
            out = IMG_DIR / f"{r['id']}.avif"
            if not out.exists():
                with urllib.request.urlopen(urllib.request.Request(info["thumburl"], headers=UA), timeout=60) as resp:
                    im = Image.open(io.BytesIO(resp.read())).convert("RGB")
                im.thumbnail((IMG_WIDTH, IMG_WIDTH))
                im.save(out, "AVIF", quality=AVIF_QUALITY, speed=4)
                time.sleep(2.5)  # Commons answers bursts with 429s: paced (as fetch_country_data.py)
            r["img"] = {"credit": artist[:120] or "Wikimedia Commons", "licence": lic, "file": name}
            kept += 1
        except Exception as e:
            print("  picture failed for", r["name"], e)
    total = sum(p.stat().st_size for p in IMG_DIR.glob("*.avif"))
    print(f"pictures: {kept} free ones in data/landmarks/ ({total // 1024} KB), {skipped} skipped (no free picture)")


if __name__ == "__main__":
    if "--photos" in sys.argv:
        refresh_photos()
    else:
        main()
