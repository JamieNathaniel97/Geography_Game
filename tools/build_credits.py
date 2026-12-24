"""credits.html: every source's credit, licence and link, and each country map's own credit line.

Made from tools/sources.py, js/app.js (NEW_MAPS and the Reservations layers), data/timelines/ (each timeline's and story's
line), data/flags/hist/credits.json and index.html (Earth mode's and Pangea's lines), so it can't fall behind them: the tests' file checks fail if it has. Run it after changing any of those.
"""
import html
import json
import pathlib
import re

import sources

ROOT = pathlib.Path(__file__).resolve().parent.parent


def link(text):
    return (html.escape(text, quote=False)
            .replace("OpenStreetMap contributors", '<a href="https://www.openstreetmap.org/copyright" rel="noopener">OpenStreetMap contributors</a>'))


def maps():
    """(country, credit) for every country map with a credit line of its own."""
    js = (ROOT / "js" / "app.js").read_text(encoding="utf8")
    heads = list(re.finditer(r'^    "?(\w+)"?: \{ a3: "\w+", name: "([^"]+)"', js, re.M))
    out = []
    for i, m in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else js.index("\n  };", m.start())
        c = re.search(r'\bcredit: "([^"]+)"', js[m.start():end])
        if c:
            out.append((m[2], c[1]))
    return sorted(out)


def layers():
    js = (ROOT / "js" / "app.js").read_text(encoding="utf8")
    body = js[js.index("  const RES = {"):]
    return re.findall(r'\bcredit: "([^"]+)"', body[:body.index("\n  };")])


def timelines():
    """[(titles, credit)] for the timelines and stories with a credit line: those with the same line together"""
    by = {}
    for i in json.loads((ROOT / "data" / "timelines" / "index.json").read_text(encoding="utf8"))["items"]:
        c = json.loads((ROOT / "data" / "timelines" / f"{i['id']}.json").read_text(encoding="utf8")).get("credit")
        if c:
            by.setdefault(c, []).append(i["title"])
    return sorted((sorted(v), k) for k, v in by.items())


def flags():
    """The historical flags whose licence asks for a credit (the rest are in the public domain): what, author, licence"""
    out = []
    for f in json.loads((ROOT / "data" / "flags" / "hist" / "credits.json").read_text(encoding="utf8")).values():
        if f["licence"] in ("Public domain", "CC0"):
            continue
        a = re.sub(r"^No machine-readable author provided\. (.+?) assumed.*", r"\1", re.sub(r"\s+([;,])", r"\1", " ".join(f["artist"].split()))).replace("( talk )", "").strip()
        lic = html.escape(f["licence"] if f["licence"] != "Attribution" else "free with credit")
        out.append((f["what"][0].upper() + f["what"][1:], f'<a href="{html.escape(f["page"])}" rel="noopener">{html.escape(f["file"].removesuffix(".svg"), quote=False)}</a>, '
                    f'{html.escape(a, quote=False) + ", " if a else ""}' + (f'<a href="{html.escape(f["licence_url"])}" rel="noopener">{lic}</a>' if f["licence_url"] else lic)))
    return sorted(out)


def page():
    recorded = {k for r in json.loads(sources.RECORD.read_text(encoding="utf8")).values() for k in r["sources"]}
    src = [v for k, v in sources.SOURCES.items() if v[2] == "free" or (v[2] == "nc" and k in recorded)]
    index = (ROOT / "index.html").read_text(encoding="utf8")
    earth = re.findall(r'<p class="(?:lpcredit|pgcredit)">(.*?)</p>', index, re.S)
    css = re.search(r"<style>.*?</style>", (ROOT / "terms.html").read_text(encoding="utf8"), re.S)[0]
    li = lambda rows: "<ul>\n" + "\n".join(f"<li>{r}</li>" for r in rows) + "\n</ul>"
    return f"""<!DOCTYPE html>
<html lang="en">
<!-- made by tools/build_credits.py: don't edit it here -->
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#17262b">
<title>Gaia Quest: credits</title>
{css}
</head>
<body>
<p><a href="./">‹ Back to Gaia Quest</a></p>
<h1>Credits</h1>
<p>Gaia Quest is made with data that others have shared. Many shapes have been simplified, joined or fitted to one another
for the app. See also the <a href="terms.html">terms of use</a>.</p>

<h2>Sources</h2>
{li(f'{link(c)}<br><small><a href="{html.escape(u)}" rel="noopener">{html.escape(n)}</a> · {html.escape(lic)}</small>' for n, lic, _, c, u, _ in src)}

<h2>Britain and Ireland</h2>
<p>Historic counties: <a href="https://www.county-borders.co.uk" rel="noopener">Historic County Borders Project</a>. Ceremonial
counties: contains OS data © Crown copyright and database right 2026, used under the
<a href="https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/" rel="noopener">Open Government Licence v3.0</a>.
Ireland: {link("© OpenStreetMap contributors (ODbL).")} Flags: UK Flag Registry.</p>

<h2>Country maps</h2>
<p>The other maps' shapes are public domain, or come from the sources above.</p>
{li(f"<b>{html.escape(n)}</b>: {link(c)}" for n, c in maps())}

<h2>Timelines and stories</h2>
{li(f"<b>{html.escape('; '.join(t), quote=False)}</b>: {link(c)}" for t, c in timelines())}
<p>The flags of the past are from Wikimedia Commons, shown as smaller pictures. Most are in the public domain; these ask for a credit:</p>
{li(f"<b>{html.escape(w, quote=False)}</b>: {c}" for w, c in flags())}

<h2>Reservations and Indigenous lands</h2>
{li(link(c) for c in layers())}

<h2>Earth mode</h2>
{chr(10).join(f"<p>{e}</p>" for e in earth)}

<h2>Licences</h2>
<p><a href="https://creativecommons.org/licenses/by/4.0/" rel="noopener">CC BY 4.0</a> ·
<a href="https://creativecommons.org/licenses/by/3.0/igo/" rel="noopener">CC BY 3.0 IGO</a> ·
<a href="https://creativecommons.org/licenses/by-sa/4.0/" rel="noopener">CC BY-SA 4.0</a> ·
<a href="https://opendatacommons.org/licenses/odbl/1-0/" rel="noopener">ODbL 1.0</a> ·
<a href="https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/" rel="noopener">OGL v3.0</a> ·
<a href="https://open.canada.ca/en/open-government-licence-canada" rel="noopener">OGL Canada</a></p>
</body>
</html>
"""


if __name__ == "__main__":
    (ROOT / "credits.html").write_text(page(), encoding="utf8", newline="\n")
    print(f"credits.html: {len(maps())} country maps, {len(layers())} layers, {sum(len(t) for t, _ in timelines())} timelines and stories, {len(flags())} flags")
