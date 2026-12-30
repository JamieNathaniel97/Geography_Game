"""The top of many Wikipedia pages at once (their wikitext before the first heading, box included), fifty to a request: for the checks that compare a table written
by hand with Wikipedia (tools/check_rulers.py, tools/check_year_facts.py, tools/fetch_event_dates.py). Kept in FOLDER, so that a second run asks for nothing.
"""
import json
import time
import urllib.error
import urllib.parse
import urllib.request


def ask(**q):
    data = urllib.parse.urlencode(dict(q, format="json", formatversion=2)).encode()
    for _ in range(8):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request("https://en.wikipedia.org/w/api.php", data=data, headers={"User-Agent": "map-facts-checker/1.0"}), timeout=60))
        except urllib.error.HTTPError as e:
            if e.code != 429:
                raise
            time.sleep(int(e.headers.get("Retry-After") or 20))
    raise SystemExit("Wikipedia is busy; try again later")


def leads(titles, folder, whole=False):
    """{title: wikitext}; "" for a page that isn't there. whole: the page to its end."""
    folder.mkdir(parents=True, exist_ok=True)
    f = folder / ("pages.json" if whole else "leads.json")
    kept = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    want, n = [t for t in dict.fromkeys(titles) if t not in kept], 20 if whole else 50
    for i in range(0, len(want), n):
        part = want[i:i + n]
        r = ask(action="query", prop="revisions", rvprop="content", rvslots="main", titles="|".join(part), redirects=1, **({} if whole else {"rvsection": 0}))["query"]
        to = {x["from"]: x["to"] for k in ("normalized", "redirects") for x in r.get(k, [])}
        text = {p["title"]: p["revisions"][0]["slots"]["main"]["content"] for p in r["pages"] if p.get("revisions")}
        for t in part:
            u = t
            for _ in range(3):
                u = to.get(u, u)
            kept[t] = text.get(u, "")
        f.write_text(json.dumps(kept, ensure_ascii=False), encoding="utf-8")
        time.sleep(3)
    return {t: kept[t] for t in titles}
