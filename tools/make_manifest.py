"""Writes sw-manifest.json: a fingerprint (the start of its SHA-256) for every file the offline cache can hold (sw.js's
SHELL list, and every other file the app fetches as it needs it). On an update the service worker copies each file whose
cached copy still has its fingerprint into the new cache, and downloads only the rest of the install, so a release no
longer means downloading the whole app again; the files kept as they were viewed (detail tiles, flags, portraits) are
kept when unchanged.

    python tools/make_manifest.py           (after changing any file the app caches; tests/run.py checks it's up to date)

When releasing: bump CACHE in sw.js and run this (in either order).

The fingerprints are of the files as the phone gets them from GitHub Pages: git stores text files with LF line endings
(a Windows checkout has CRLF), so a text file's CRLFs are made LF first. This is checked against git's own idea of the
file (git hash-object) when git is there.
"""
import hashlib
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "sw-manifest.json"
TEXT = {".js", ".json", ".css", ".html", ".webmanifest", ".svg", ".txt", ".md"}


def served(path):
    """The file's bytes as served (text files with LF line endings, as git stores them)."""
    b = path.read_bytes()
    return b.replace(b"\r\n", b"\n") if path.suffix in TEXT else b


def files():
    """The files the offline cache can hold: sw.js's SHELL list ("./" is index.html), which the install fetches, and every
    other file in data/ and fonts/, which the app fetches as it needs them (flags, detail tiles, portraits, Earth mode's
    notes...). Not the terrain tiles (data/relief/): they never change, and an update keeps them by name."""
    sw = (ROOT / "sw.js").read_text(encoding="utf8")
    shell = re.findall(r'"([^"]+)"', re.search(r"const SHELL = \[(.*?)\];", sw, re.S).group(1))
    listed = set(shell)
    more = sorted(f for d in ("data", "fonts") for f in (p.relative_to(ROOT).as_posix() for p in (ROOT / d).rglob("*") if p.is_file())
                  if not f.startswith("data/relief/") and f not in listed)
    return shell + more


def path_of(f):
    return ROOT / ("index.html" if f == "./" else f)


def manifest():
    return {"files": {f: hashlib.sha256(served(path_of(f))).hexdigest()[:16] for f in files()}}


def git_check(names):
    """The text files whose LF version isn't what git would store (none, unless git's line-ending settings change)."""
    text = [f for f in names if path_of(f).suffix in TEXT]
    try:
        r = subprocess.run(["git", "hash-object", "--stdin-paths"], cwd=ROOT, input="\n".join(str(path_of(f)) for f in text),
                           capture_output=True, text=True, check=True)
    except (OSError, subprocess.CalledProcessError):
        return []  # (no git: nothing to check against)
    blob = lambda b: hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()
    return [f for f, h in zip(text, r.stdout.split()) if blob(served(path_of(f))) != h]


def main():
    m = manifest()
    bad = git_check(list(m["files"]))
    if bad:
        sys.exit(f"these files' bytes as served aren't what git stores (line endings?): {', '.join(bad[:6])}")
    OUT.write_bytes((json.dumps(m, separators=(",", ":"), sort_keys=True) + "\n").encode("utf8"))
    print(f"{OUT.name}: {len(m['files'])} files")


if __name__ == "__main__":
    main()
