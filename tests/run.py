"""Gaia Quest's tests: the real app in headless Chrome, driven by the suites in tests/suites/, plus a few file checks.

  python tests/run.py                 the quick set (about 2 minutes): files, smoke, menu, learn, fixes, back, earth, pangea, history, lakes, airports, hc, landmarks, timemachine, wars, timelines, stories, globe, spin, coast, align, terrain, sw, perf
  python tests/run.py --full          also every country map (tests/suites/maps.js, one page per map: about 30 minutes)
  python tests/run.py earth menu      just those suites
  python tests/run.py --maps at,es    just those country maps
  python tests/run.py --stories egypt just those stories (the time machine's: data/timelines/, kind "story"); "timing": the
                                      drawing times of them all
  python tests/run.py --timelines cl  just those timelines (data/timelines/, kinds "parts" and "land")
  python tests/run.py --online        also the live earthquake feed (needs the internet)
  options: -v (show every check and note), --jobs N (pages at once, default 3), --update-baseline, --chrome PATH,
           --keep-going (a suite's fail doesn't stop the run; it never does: every suite runs, the summary lists fails)

How it works: a small web server serves the repo; /__test__<suite>.html is index.html with tests/harness.js and the
suite added, so the suite drives the app itself. Each page opens in its own headless Chrome (a fresh profile, 390x844,
a phone's size). Suites report passes, fails and metrics to /_t. Metrics are compared with tests/baseline.json: a
number may not drop below its baseline (accuracy, counts), and text must match. --update-baseline saves the current
ones (do that only after checking a change is meant). Exit code 0 if everything passed.
"""
import argparse
import http.server
import hashlib
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import make_manifest  # noqa: E402 (the offline cache's fingerprints, and how text files are served)
TESTS = ROOT / "tests"
BASELINE = TESTS / "baseline.json"
DEMOS = ["learning", "find", "name", "capitals", "flags", "us", "uk", "people", "battles", "wrecks", "landmarks", "airports", "lakes", "hc",
         "timemachine", "earth", "pangea"]  # the tutorial demos (js/tutorial.js, js/tutorials.js): python tests/run.py demos
QUICK = ["smoke", "menu", "learn", "fixes", "back", "earth", "pangea", "history", "histreview", "lakes", "wfeat_taps", "features", "earthmore", "airports", "hc", "landmarks", "timemachine", "tmgames", "tmquiz", "tmquiz2", "tmquiz3", "wars", "whatshappening", "timelines", "stories", "storylist", "globe", "spin", "coast", "align", "terrain", "credits", "centred", "circles", "evenland", "levels", "sw", "perf", "uxport"]
ALONE = {"perf"}  # suites run on their own after the others (timings)
STORY_PAGES = 8  # the stories suite takes minutes in one page: this many pages share its stories
TIMING_PAGES = 4  # and this many their timings, one after the other (each has the suite's time limit)
TIMINGS = [(f"stories:timing{k if k > 1 else ''}", "stories", {"timing": "1", "part": f"{k}/{TIMING_PAGES}"}) for k in range(1, TIMING_PAGES + 1)]
TIMELINE_PAGES = 5  # (and the timelines suite's)
TIMEOUT = {"smoke": 150, "menu": 200, "learn": 150, "fixes": 200, "back": 150, "earth": 300, "pangea": 150, "globe": 300, "spin": 90, "coast": 150, "align": 400, "terrain": 250, "sw": 200, "history": 150, "lakes": 300, "features": 300, "earthmore": 150, "airports": 150, "hc": 300, "landmarks": 300, "demos": 200, "timemachine": 200, "tmgames": 200, "tmquiz": 240, "tmquiz2": 240, "tmquiz3": 240, "wars": 200, "whatshappening": 200, "timelines": 400, "stories": 900, "storylist": 200, "perf": 300, "maps": 600, "quakes": 60, "uxport": 200}
CHROMES = [os.environ.get("CHROME", ""), r"C:\Program Files\Google\Chrome\Application\chrome.exe",
           r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
           "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/usr/bin/google-chrome", "/usr/bin/chromium"]

RUNDIR = TESTS / ".runs"  # each page's messages, one JSON line each (git-ignored); the server writes, the runner reads


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(ROOT), **k)

    def log_message(self, fmt, *a):
        if os.environ.get("GQ_TEST_LOG"):
            with open(os.environ["GQ_TEST_LOG"], "a", encoding="utf8") as f:
                f.write((fmt % a) + "\n")

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_GET(self):
        url = urllib.parse.urlparse(self.path)
        if url.path == "/_t":
            q = urllib.parse.parse_qs(url.query)
            run = re.sub(r"[^A-Za-z0-9_.-]", "_", q.get("run", ["unknown"])[0])
            with open(RUNDIR / (run + ".jsonl"), "a", encoding="utf8") as f:
                f.write(json.dumps([q.get("k", [""])[0], q.get("m", [""])[0]]) + "\n")
            self.send_response(204); self.end_headers(); return
        if url.path == "/sw.js" and "test" in urllib.parse.parse_qs(url.query):
            # (tests/suites/sw.js: the service worker as another version, under its own CACHE name)
            v = re.sub(r"[^a-z0-9]", "", urllib.parse.parse_qs(url.query)["test"][0])
            data = re.sub(r'const CACHE = "[^"]+";', f'const CACHE = "gaia-quest-test-{v}";', (ROOT / "sw.js").read_text(encoding="utf8")).encode("utf8")
            self.send_response(200); self.send_header("Content-Type", "text/javascript; charset=utf-8")
            self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data); return
        m = re.fullmatch(r"/__test__([a-z0-9_-]+)\.html", url.path)
        if m:
            suite = TESTS / "suites" / (m.group(1) + ".js")
            if not suite.exists():
                self.send_error(404); return
            page = (ROOT / "index.html").read_text(encoding="utf8")
            if m.group(1) == "quakes":  # (a page of its own: the module, not the app)
                page = '<!doctype html><meta charset="utf-8"><body></body>'
            tags = f'<script src="tests/harness.js"></script><script src="tests/suites/{m.group(1)}.js"></script>'
            page = page.replace("</body>", tags + "</body>")
            # errors from the very start (a script that doesn't parse runs before the harness): kept for the harness
            early = "<script>window.__gqErrors=[];addEventListener('error',e=>__gqErrors.push(e.message+' @ '+(e.filename||'').split('/').pop()+':'+e.lineno));</script>"
            page = page.replace("<head>", "<head>" + early, 1) if "<head>" in page else early + page
            data = page.encode("utf8")
            self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data); return
        # text files as GitHub Pages serves them: with LF line endings, as git stores them (a Windows checkout has CRLF,
        # and the offline cache's fingerprints are of the served bytes: tools/make_manifest.py)
        f = pathlib.Path(self.translate_path(self.path))
        if f.is_dir():
            f = f / "index.html"
        if f.is_file() and f.suffix in make_manifest.TEXT:
            data = make_manifest.served(f)
            self.send_response(200); self.send_header("Content-Type", self.guess_type(str(f)))
            self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data); return
        super().do_GET()


def find_chrome(arg):
    for c in [arg] + CHROMES:
        if c and pathlib.Path(c).exists():
            return c
    sys.exit("Chrome not found: pass --chrome PATH or set CHROME")


def messages(run):
    f = RUNDIR / (run + ".jsonl")
    if not f.exists():
        return []
    return [tuple(json.loads(l)) for l in f.read_text(encoding="utf8").splitlines() if l.strip()]


# no graphics card by default (Chrome still gives the page WebGL 2 in software, as a rule); --gl asks for SwiftShader outright, to
# test js/glraster.js (slower: not for the timings)
GPU_FLAGS = ["--disable-gpu"]


def run_page(chrome, port, suite, query, timeout):
    """One suite in its own headless Chrome; returns the messages it sent."""
    run = f"{suite}-{query.get('d', '')}-{time.time_ns()}"
    q = urllib.parse.urlencode({**query, "run": run})
    prof = tempfile.mkdtemp(prefix="gqtest_")
    p = subprocess.Popen([chrome, "--headless=new", f"--user-data-dir={prof}", "--window-size=390,844", "--hide-scrollbars",
                          "--no-first-run", "--no-default-browser-check", *GPU_FLAGS,
                          f"http://127.0.0.1:{port}/__test__{suite}.html?{q}"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    t0 = time.time()
    try:
        while time.time() - t0 < timeout:
            time.sleep(0.5)
            msgs = messages(run)
            if any(k == "done" for k, _ in msgs):
                break
        else:
            msgs = messages(run)
            msgs.append(("fail", f"timed out after {timeout} s (the suite didn't finish)"))
    finally:
        p.kill()
        if os.name == "nt":  # headless Chrome leaves helper processes; end the ones using this profile
            subprocess.run(["powershell", "-NoProfile", "-Command",
                            f"Get-CimInstance Win32_Process -Filter \"Name='chrome.exe'\" | Where-Object {{ $_.CommandLine -like '*{pathlib.Path(prof).name}*' }} | "
                            "ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }"], capture_output=True)
        time.sleep(0.5)
        shutil.rmtree(prof, ignore_errors=True)
    return msgs


def file_checks():
    """Checks that need no browser: the offline cache's file list, the page's scripts and styles."""
    out = []
    sw = (ROOT / "sw.js").read_text(encoding="utf8")
    shell = re.search(r"const SHELL = \[(.*?)\];", sw, re.S).group(1)
    files = [f for f in re.findall(r'"([^"]+)"', shell) if f != "./"]
    missing = [f for f in files if not (ROOT / f).exists()]
    out.append(("pass" if not missing else "fail", f"sw.js: all {len(files)} files in the offline cache exist" + (f" (missing: {', '.join(missing)})" if missing else "")))
    out.append(("pass" if re.search(r'const CACHE = "gaia-quest-v\d+";', sw) else "fail", "sw.js: CACHE is gaia-quest-v<number>"))
    page = (ROOT / "index.html").read_text(encoding="utf8")
    refs = re.findall(r'<script src="([^"]+)"', page) + re.findall(r'<link[^>]+href="([^"#]+\.css)"', page)
    bad = [r for r in refs if not r.startswith("http") and not (ROOT / r).exists()]
    out.append(("pass" if not bad else "fail", f"index.html: its {len(refs)} scripts and styles exist" + (f" (missing: {', '.join(bad)})" if bad else "")))
    js = [f for f in re.findall(r'<script src="(js/[^"]+)"', page)]
    uncached = [f for f in js if f not in files]
    out.append(("pass" if not uncached else "fail", "sw.js: every script the page loads is in the offline cache" + (f" (not cached: {', '.join(uncached)})" if uncached else "")))
    # the files' fingerprints (an update downloads only the files whose fingerprint changed): stale ones would leave
    # phones with old copies
    want = make_manifest.manifest()["files"]
    try:
        have = json.loads((ROOT / "sw-manifest.json").read_text(encoding="utf8"))["files"]
    except (OSError, ValueError, KeyError):
        have = {}
    stale = sorted(f for f in set(want) | set(have) if want.get(f) != have.get(f))
    out.append(("pass" if not stale else "fail", f"sw-manifest.json: the fingerprints of all {len(want)} cached files are up to date" +
                (f" ({len(stale)} not, e.g. {', '.join(stale[:4])}: run python tools/make_manifest.py)" if stale else "")))
    # the disputed areas fitted to each country map's own lines (tools/fit_disputes.py): each file made from the map (and
    # its detail tiles) as they are now, else the outlines may no longer meet the map's borders
    stale = []
    for f in sorted((ROOT / "data" / "disputes").glob("*.json")):
        src = ROOT / "data" / f"{f.stem}-states.json"
        try:
            fc = json.loads(src.read_text(encoding="utf8"))
            paths = [src] + [ROOT / fc["detail"]["dir"] / f"{t[0]}.json" for t in fc["detail"]["tiles"]] if fc.get("detail") else [src]
            h = hashlib.sha256()
            for q in paths:
                h.update(q.read_bytes())
            if json.loads(f.read_text(encoding="utf8"))["src"] != h.hexdigest()[:16]:
                stale.append(f.stem)
        except (OSError, ValueError, KeyError):
            stale.append(f.stem)
    out.append(("pass" if not stale else "fail", "data/disputes: every country map's fitted disputes are up to date" +
                (f" ({', '.join(stale[:6])} not: run python tools/fit_disputes.py {' '.join(stale[:6])})" if stale else "")))
    # data sources (tools/sources.py): every source tagged and credited; no data file made from a reference-only source
    import sources
    probs = sources.check()
    if not (sources.usable("cshapes", False) and not sources.usable("cshapes", True) and not sources.usable("cow", False)
            and sources.usable("cliopatria", True)):
        probs.append("usable(): the --commercial switch doesn't filter as it should")
    out.append(("pass" if not probs else "fail", f"tools/sources.py: {len(sources.SOURCES)} sources tagged and credited, data/sources.json consistent" +
                (f" ({'; '.join(probs[:4])})" if probs else "")))
    # the credits page (tools/build_credits.py) says what the sources, the maps and Earth mode say now
    import build_credits
    ok = (ROOT / "credits.html").exists() and (ROOT / "credits.html").read_text(encoding="utf8") == build_credits.page()
    n_maps = len(build_credits.maps())
    out.append(("pass" if ok and n_maps > 60 else "fail", f"credits.html is up to date ({n_maps} country maps)" + ("" if ok else ": run python tools/build_credits.py")))
    # every empire has one story (OVERNIGHT6.md, T3 and T5; Napoleon's, Austria-Hungary's and the Soviet Union's are listed with
    # the world's and the countries' stories), and every story marked "empire" belongs to one
    empires = {e["id"] for e in json.loads((ROOT / "data" / "empires.json").read_text(encoding="utf8"))}
    items = [t for t in json.loads((ROOT / "data" / "timelines" / "index.json").read_text(encoding="utf8"))["items"] if t["kind"] == "story"]
    told = [x for t in items if t["group"] == "empire" for x in t["subjects"]]
    told += [x for t in items if t["group"] != "empire" for x in t["subjects"] if x in empires and x not in told]
    bad = sorted((empires - set(told)) | (set(told) - empires) | {x for x in told if told.count(x) > 1})
    out.append(("pass" if not bad else "fail", f"data/timelines: each of the {len(empires)} empires has one story" + (f" (not: {', '.join(bad)})" if bad else "")))
    # a commercial build (--commercial) holds nothing non-commercial: checked on what's recorded as built that way
    rec = json.loads((ROOT / "data" / "sources.json").read_text(encoding="utf8")) if (ROOT / "data" / "sources.json").exists() else {}
    leaks = [f for f, r in rec.items() if r.get("commercial") and any(sources.SOURCES.get(k, ("", "", "nc"))[2] != "free" for k in r["sources"])]
    out.append(("pass" if not leaks else "fail", "data/sources.json: files built with --commercial use only free sources" + (f" ({', '.join(leaks)})" if leaks else "")))
    return out


def compare(metrics, base, label):
    """Metrics against the baseline: numbers mustn't drop, text must match. Returns (kind, message) list."""
    out = []
    for name, value in metrics:
        key = f"{label} · {name}"
        if key not in base:
            out.append(("info", f"new metric {key} = {value!r} (not in the baseline yet: --update-baseline saves it)"))
            continue
        want = base[key]
        if isinstance(want, (int, float)) and isinstance(value, (int, float)) and name.endswith("(ms)"):
            # a timing: lower is better; up to 30% slower, and a millisecond, passes: timings vary from run to run (the
            # small ones, under 3 ms, by up to half a millisecond; the larger ones by under 10%)
            ok = value <= want * 1.3 + 1
            out.append(("pass" if ok else "fail", f"{key}: {value} ms (baseline {want} ms{'' if ok else ': slower'})"))
        elif isinstance(want, (int, float)) and isinstance(value, (int, float)):
            ok = value >= want - 1e-9
            out.append(("pass" if ok else "fail", f"{key}: {value} (baseline {want})"))
        else:
            out.append(("pass" if value == want else "fail", f"{key}: {value!r}" + ("" if value == want else f" (baseline {want!r})")))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("suites", nargs="*")
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--maps")
    ap.add_argument("--stories")
    ap.add_argument("--timelines")
    ap.add_argument("--online", action="store_true")
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--update-baseline", action="store_true")
    ap.add_argument("--chrome", default="")
    ap.add_argument("--port", type=int, default=8790)
    ap.add_argument("-v", action="store_true")
    ap.add_argument("--gl", action="store_true", help="WebGL 2 in software, to test the graphics-card drawing (js/glraster.js)")
    ap.add_argument("--serve", action="store_true", help=argparse.SUPPRESS)  # (the server process the runner starts)
    a = ap.parse_args()
    if a.gl:
        GPU_FLAGS[:] = ["--use-angle=swiftshader", "--enable-unsafe-swiftshader"]
    RUNDIR.mkdir(exist_ok=True)
    if a.serve:
        http.server.ThreadingHTTPServer(("127.0.0.1", a.port), Handler).serve_forever()
        return
    # (a suite that doesn't exist would only time out; the file checks always run, with no suite named)
    unknown = [s for s in a.suites if not (TESTS / "suites" / (s + ".js")).exists()]
    if unknown:
        sys.exit(f"no such suite: {', '.join(unknown)} (the suites: {', '.join(sorted(p.stem for p in (TESTS / 'suites').glob('*.js')))})")
    chrome = find_chrome(a.chrome)
    for old in RUNDIR.glob("*.jsonl"):  # (not those of another run that is still going, in its own window: its messages would be lost)
        try:
            if time.time() - old.stat().st_mtime > 3 * 3600:
                old.unlink()
        except FileNotFoundError:  # (the other run has just cleared it)
            pass
    # the web server runs as its own process (in a thread of this one, Chrome's big data requests stalled)
    srv = subprocess.Popen([sys.executable, __file__, "--serve", "--port", str(a.port)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.5)

    jobs = []  # (label, suite, query)
    names = a.suites or ([] if a.maps or a.stories or a.timelines else QUICK)
    if a.stories:
        for s in a.stories.split(","):  # (a page each)
            jobs += TIMINGS if s == "timing" else [(f"stories:{s}", "stories", {"only": s})]
    if a.timelines:
        jobs += [(f"timelines:{i}", "timelines", {"only": i}) for i in a.timelines.split(",")]  # (a page each)
    alone = lambda j: j[1] in ALONE or "timing" in j[2]
    if a.online and "quakes" not in names:
        names.append("quakes")
    for s in names:
        if s == "demos":  # (one page per tutorial demo: Tutorial_clips.md)
            jobs += [(f"demos:{d}", "demos", {"demo": d}) for d in DEMOS]
        elif s == "stories":  # (shared among several pages, side by side; its timings on more pages, each alone: see the suite)
            jobs += [(f"stories:{k}" if k > 1 else "stories", s, {"part": f"{k}/{STORY_PAGES}"}) for k in range(1, STORY_PAGES + 1)]
            jobs += TIMINGS
        elif s == "timelines":
            jobs += [(f"timelines:{k}" if k > 1 else "timelines", s, {"part": f"{k}/{TIMELINE_PAGES}"}) for k in range(1, TIMELINE_PAGES + 1)]
        elif s == "landmarks":  # (two pages, so they run side by side: every Easy landmark and the other checks; every Hard one)
            jobs += [("landmarks", s, {}), ("landmarks:hard", s, {"level": "hard"})]
        elif s != "maps":
            jobs.append((s, s, {}))
    if a.full or a.maps or "maps" in names:
        # every country map: the app lists them (GG.debug.datasets) in a tiny first run
        msgs = run_page(chrome, a.port, "list", {}, 90)
        listed = [json.loads(m) for k, m in msgs if k == "metric"]
        maps = listed[0][1] if listed else []
        if a.maps:
            want = set(a.maps.split(","))
            maps = [d for d in maps if d[0] in want]
        jobs += [(f"maps:{d}", "maps", {"d": d, "r": r}) for d, r in maps]

    base = json.loads(BASELINE.read_text(encoding="utf8")) if BASELINE.exists() else {}
    results, new_base = [], dict(base)
    t0 = time.time()
    print(f"Gaia Quest tests: {len(jobs)} page(s), {a.jobs} at a time\n")
    files = file_checks()
    results.append(("files", files))
    report("files", files, a.v)

    def one(job):
        label, suite, query = job
        msgs = run_page(chrome, a.port, suite, query, TIMEOUT.get(suite, 300))
        # a page that fails is tried once more (a busy test machine can drop a request); a pass on the second try is
        # reported, so a test that keeps needing it can be looked at
        first = [m for k, m in msgs if k == "fail"]
        if first:
            again = run_page(chrome, a.port, suite, query, TIMEOUT.get(suite, 300))
            if not any(k == "fail" for k, _ in again):
                msgs = again + [("info", "FLAKY: passed on the second try; the first failed: " + " | ".join(first)[:300])]
        metrics = [json.loads(m) for k, m in msgs if k == "metric"]
        msgs = [(k, m) for k, m in msgs if k in ("pass", "fail", "info")] + compare(metrics, base, label)
        for name, value in metrics:
            new_base[f"{label} · {name}"] = value
        return label, msgs

    with ThreadPoolExecutor(max_workers=max(1, a.jobs)) as pool:
        for label, msgs in pool.map(one, [j for j in jobs if not alone(j)]):
            results.append((label, msgs))
            report(label, msgs, a.v)
    for job in [j for j in jobs if alone(j)]:
        label, msgs = one(job)
        results.append((label, msgs))
        report(label, msgs, a.v)

    fails = [(l, m) for l, ms in results for k, m in ms if k == "fail"]
    passes = sum(1 for _, ms in results for k, _ in ms if k == "pass")
    print(f"\n{passes} passed, {len(fails)} failed, in {time.time() - t0:.0f} s")
    for l, m in fails:
        print(f"  FAIL  {l}: {m}")
    if a.update_baseline:
        BASELINE.write_text(json.dumps(dict(sorted(new_base.items())), ensure_ascii=False, indent=1), encoding="utf8")
        print(f"baseline saved: {BASELINE.relative_to(ROOT)} ({len(new_base)} metrics)")
    srv.kill()
    sys.exit(1 if fails else 0)


def report(label, msgs, verbose):
    p = sum(1 for k, _ in msgs if k == "pass"); f = [m for k, m in msgs if k == "fail"]
    print(f"{'FAIL' if f else 'ok  '}  {label}: {p} passed" + (f", {len(f)} failed" if f else ""))
    for k, m in msgs:
        if verbose or k == "fail":
            print(f"        {k:5} {m}")
    sys.stdout.flush()


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True, errors="replace")
    main()
