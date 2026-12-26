"""Downloads the historical flags in tools/hist_flags.py from Wikimedia Commons: data/flags/hist/<key>.webp (320 px wide)
and data/flags/hist/credits.json (each file's Commons page, author and licence, for the cards' credit lines).

Commons is asked for each file's licence first (the API's extmetadata); a file whose licence isn't free (public domain,
CC0, CC BY, CC BY-SA or attribution-only) is refused and reported. Renders are fetched as 500 px PNGs (a standard
thumbnail width), paced at one every 2.5 s, waiting as long as a 429's Retry-After says (rule 7).

Run: python tools/fetch_hist_flags.py [key ...]      (no keys: every flag not downloaded yet)
"""
import html
import io
import json
import pathlib
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from hist_flags import FLAGS  # noqa: E402
import sources  # noqa: E402

OUT = ROOT / "data" / "flags" / "hist"
CREDITS = OUT / "credits.json"
UA = {"User-Agent": "map-data-fetcher/1.0"}  # (a plain name: nothing about who runs it)
FREE = re.compile(r"^(public domain|pd\b|cc0|cc[ -]by(-sa)?[ -]?\d|cc[ -]by(-sa)?$|attribution$|attribution[ -]only|copyrighted free use)", re.I)
WIDTH = 320


def get(url, tries=4):
    for a in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                raise
            if e.code == 429:
                wait = min(int(e.headers.get("Retry-After") or 600), 900) + 5
                print(f"   Commons asks to wait {wait} s")
                time.sleep(wait)
            else:
                time.sleep(10 * (a + 1))
        except Exception:
            time.sleep(10 * (a + 1))
    raise RuntimeError("failed: " + url)


def info(files):
    """{file: {"url": its 500 px render, "page", "licence", "artist"}} from the Commons API."""
    out = {}
    for i in range(0, len(files), 40):
        q = urllib.parse.urlencode({"action": "query", "prop": "imageinfo", "iiprop": "url|user|extmetadata", "iiurlwidth": 500,
                                    "iiextmetadatafilter": "LicenseShortName|Artist|LicenseUrl", "redirects": 1, "format": "json",
                                    "titles": "|".join("File:" + f for f in files[i:i + 40])})
        d = json.loads(get("https://commons.wikimedia.org/w/api.php?" + q))["query"]
        back = {}
        for n in d.get("normalized", []) + d.get("redirects", []):
            back[n["to"]] = back.get(n["from"], n["from"])
        for p in d["pages"].values():
            name = back.get(p["title"], p["title"])[5:]
            if "missing" in p or "imageinfo" not in p:
                out[name] = None
                continue
            ii = p["imageinfo"][0]
            em = ii.get("extmetadata", {})
            val = lambda k: (em.get(k) or {}).get("value", "")
            # (the Artist field's HTML as text, its entities decoded and without the "valid SVG" and "made with
            # Inkscape" badges some authors add to it)
            artist = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", val("Artist")))).strip()
            artist = re.sub(r"(\s+i)?\s+(The source code of this SVG is valid|This [\w-]* ?vector image was created "
                            r"with)\b.*$", "", artist).strip()
            if not artist and val("LicenseShortName") not in ("Public domain", "CC0"):  # (no author named: who uploaded it)
                artist = f"{ii['user']} (uploader)"
            out[name] = {"url": ii.get("thumburl") or ii["url"], "page": ii["descriptionurl"], "licence": val("LicenseShortName"),
                         "licence_url": val("LicenseUrl"), "artist": artist[:160], "file": p["title"][5:]}
        time.sleep(1)
    return out


def main(keys):
    OUT.mkdir(parents=True, exist_ok=True)
    credits = json.loads(CREDITS.read_text(encoding="utf8")) if CREDITS.exists() else {}
    unknown = [k for k in keys if k not in FLAGS]
    if unknown:
        raise SystemExit(f"not in tools/hist_flags.py: {unknown}")
    todo = keys or [k for k in FLAGS if not (OUT / f"{k}.webp").exists() or k not in credits]
    if not todo:
        print("hist flags: all downloaded")
    meta = info(sorted({FLAGS[k][0] for k in todo})) if todo else {}
    refused = []
    for k in todo:
        fname, what = FLAGS[k]
        m = meta.get(fname)
        if not m:
            print(f"   {k}: {fname} is not on Commons")
            refused.append(k)
            continue
        if not FREE.search(m["licence"].strip()):
            print(f"   {k}: {fname}: licence {m['licence']!r} is not free; not downloaded")
            refused.append(k)
            continue
        if m["file"].replace("_", " ") != fname.replace("_", " "):  # (a redirect can lead to another flag: "Flag of Kingdom of
            # Sardinia (1848).svg" leads to the 1816–1848 civil ensign)
            print(f"   {k}: {fname} redirects to {m['file']}: check that it is the flag meant")
        png = get(m["url"])
        im = Image.open(io.BytesIO(png)).convert("RGBA")
        if im.width > WIDTH:
            im = im.resize((WIDTH, round(im.height * WIDTH / im.width)), Image.LANCZOS)
        if im.getextrema()[3][0] == 255:
            im = im.convert("RGB")
        dest = OUT / f"{k}.webp"
        im.save(dest, "WEBP", quality=88, method=6)
        credits[k] = {"file": m["file"], "page": m["page"], "licence": m["licence"], "licence_url": m["licence_url"],
                      "artist": m["artist"], "what": what}
        sources.record(dest, ["commons"])
        print(f"   {k}: {im.width}x{im.height}, {dest.stat().st_size} bytes ({m['licence']})")
        time.sleep(2.5)
    for k in list(credits):  # (refresh what each one is, from the list)
        if k in FLAGS:
            credits[k]["what"] = FLAGS[k][1]
    CREDITS.write_text(json.dumps(dict(sorted(credits.items())), ensure_ascii=False, indent=1) + "\n", encoding="utf8", newline="\n")
    sources.record(CREDITS, ["commons"])
    print(f"hist flags: {len(credits)} in {CREDITS.relative_to(ROOT)}" + (f"; refused or missing: {refused}" if refused else ""))
    return 1 if refused else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
