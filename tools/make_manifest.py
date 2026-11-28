"""Writes sw-manifest.json: a fingerprint (the start of its SHA-256) for every file the offline cache keeps (sw.js's SHELL
list and every flag). On an update the service worker copies each file whose cached copy still has its fingerprint into
the new cache, and downloads only the rest, so a release no longer means downloading the whole app again.

    python tools/make_manifest.py           (after changing any file the app caches; tests/run.py checks it's up to date)

When releasing: bump CACHE in sw.js and run this (in either order).
"""
import hashlib
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "sw-manifest.json"


def fingerprint(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def files():
    """The cached files: sw.js's SHELL list ("./" is index.html) and every flag (the install caches some of them, and the
    rest as they're viewed)."""
    sw = (ROOT / "sw.js").read_text(encoding="utf8")
    shell = re.findall(r'"([^"]+)"', re.search(r"const SHELL = \[(.*?)\];", sw, re.S).group(1))
    flags = sorted(p.relative_to(ROOT).as_posix() for p in (ROOT / "data" / "flags").rglob("*.webp"))
    return shell + flags


def manifest():
    out = {}
    for f in files():
        out[f] = fingerprint(ROOT / ("index.html" if f == "./" else f))
    return {"files": out}


def main():
    m = manifest()
    OUT.write_text(json.dumps(m, separators=(",", ":"), sort_keys=True) + "\n", encoding="utf8")
    print(f"{OUT.name}: {len(m['files'])} files")


if __name__ == "__main__":
    sys.exit(main())
