"""Records the tutorial demos (Tutorial_clips.md) into review_clips/ for the user to review: one WebM + MP4 + poster
per demo (dark theme, the Learning clip's size), and review_clips/index.html, a page that plays them all with their
storyboards. review_clips/ is git-ignored and not part of the app or its offline cache.

    python tools/record_tutorials.py              every demo (about 10 minutes)
    python tools/record_tutorials.py find lakes   just these

Needs Google Chrome and ffmpeg (as tools/record_clip.py does). It starts its own local web server (tests/run.py's, on
port 8797) and stops it at the end.
"""
import html
import pathlib
import re
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "review_clips"
PORT = 8797
sys.path.insert(0, str(ROOT / "tests"))
import run as testrun  # noqa: E402  (the demo list, and the server)


def storyboards():
    """{demo: (game, what happens)} from Tutorial_clips.md's table."""
    out = {}
    for line in (ROOT / "Tutorial_clips.md").read_text(encoding="utf8").splitlines():
        m = re.match(r"\| `([\w-]+)` \| (.+?) \| (.+?) \|$", line)
        if m:
            out[m.group(1)] = (m.group(2), m.group(3))
    return out


def main():
    names = sys.argv[1:] or testrun.DEMOS
    OUT.mkdir(exist_ok=True)
    srv = subprocess.Popen([sys.executable, str(ROOT / "tests" / "run.py"), "--serve", "--port", str(PORT)],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.5)
    done = []
    try:
        for n in names:
            print(f"{n} ...", flush=True)
            r = subprocess.run([sys.executable, str(ROOT / "tools" / "record_clip.py"), "--url", f"http://localhost:{PORT}/index.html?demo={n}",
                                "--size", "510x550", "--scale", "2", "--dark", "--start-when", "window.__demoStart",
                                "--stop-when", "window.__demoDone", "--seconds", "75", "--out", str(OUT / n)])
            if r.returncode == 0:
                done.append(n)
            else:
                print(f"  ! {n} didn't record")
    finally:
        srv.terminate()
    sb = storyboards()
    have = [n for n in testrun.DEMOS if (OUT / f"{n}.webm").exists()]
    cards = "\n".join(f"""<section><h2>{html.escape(sb.get(n, (n, ''))[0])} <small>({n})</small></h2>
<video src="{n}.webm" poster="{n}.jpg" controls loop muted playsinline></video><p>{html.escape(sb.get(n, ('', ''))[1])}</p></section>""" for n in have)
    (OUT / "index.html").write_text(f"""<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Gaia Quest tutorial clips (for review)</title>
<style>body{{font:16px/1.45 system-ui,sans-serif;margin:24px auto;max-width:1100px;padding:0 16px;background:#111;color:#eee}}
main{{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:24px}} video{{width:100%;border-radius:10px;background:#000}}
h2{{font-size:18px;margin:0 0 8px}} small{{color:#999;font-weight:400}} p{{color:#bbb;font-size:14px}}</style>
<h1>Gaia Quest tutorial clips <small>for review, not in the app</small></h1><main>{cards}</main>""", encoding="utf8")
    print(f"{len(done)} recorded; {len(have)} on {OUT / 'index.html'}")


if __name__ == "__main__":
    main()
