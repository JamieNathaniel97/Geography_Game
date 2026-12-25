"""The United Kingdom and Ireland, 1536–1999: the story (Timelines.md priority 2, kind C + A). England absorbs Wales
(1536–1543); Henry VIII King of Ireland (1542); the Union of the Crowns (1603); Great Britain (1707); the United Kingdom
of Great Britain and Ireland (1801); the Irish Free State and Northern Ireland (1922); Éire (1937); the Republic of
Ireland (1949); devolution (1999, as a caption: Timelines.md's "A" part).

Shapes: England, Wales, Scotland, Northern Ireland and Ireland from the app's own map of the UK's nations
(data/uk-nations.json), cut to the world map's 1:50m land. The Isle of Man and the Channel Islands, Crown
dependencies outside the UK, aren't drawn.

Facts from "Laws in Wales Acts 1535 and 1542", "Crown of Ireland Act 1542", "Union of the Crowns", "Acts of Union
1707", "Acts of Union 1800", "Irish Free State", "Constitution of Ireland", "Republic of Ireland Act 1948" and
"Devolution in the United Kingdom" (English Wikipedia): the Republic of Ireland Act came into force on 18 April 1949;
the Scottish Parliament, the Senedd (then the National Assembly for Wales) and the Northern Ireland Assembly first met
in 1999 (after the 1998 Good Friday Agreement for Northern Ireland). England's rule in Ireland in 1536–1603 is noted on
its card: little beyond the Pale around Dublin until the Tudor conquest.
"""
import functools

from shapely.geometry import shape

import tlkit

TITLE = "The United Kingdom and Ireland, 1536–1999"
KIND = "story"
MAP = "world"
GROUP = "country"
SUBJECTS = ["GBR", "IRL"]
MIN, MAX = 1536, 1999
CREDIT = "Borders: Natural Earth; approximate. Flags: Wikimedia Commons."
NOTE = "Borders are approximate."

RED, BLUE, ORANGE, PURPLE, GREEN = "#c0423a", "#4c7cc2", "#e07b39", "#7b52ab", "#3e9c5f"
HOLDERS = {
    "england": {"inner": True, "n": "Kingdom of England", "col": RED, "flags": [(1536, "england")], "years": "to 1707", "cap": "London",
                "note": "With Wales, joined to England by the Laws in Wales Acts (passed in 1536 and 1543)."},
    "scotland": {"n": "Kingdom of Scotland", "col": BLUE, "flags": [(1536, "scotland")], "years": "to 1707", "cap": "Edinburgh",
                 "note": "From 1603 it shared its king with England and Ireland, but kept its own parliament and laws."},
    "lordship": {"n": "Lordship of Ireland", "col": ORANGE, "light": True, "years": "1177–1542",
                 "note": "Claimed by England's kings, who held little beyond the Pale around Dublin; Gaelic lords ruled most of the island."},
    "kingdomIE": {"n": "Kingdom of Ireland", "col": ORANGE, "years": "1542–1800", "cap": "Dublin",
                  "note": "Ruled by England's king (Britain's from 1707), with its own parliament in Dublin. The Tudor conquest of the whole island was completed in 1603."},
    "gb": {"inner": True, "n": "Kingdom of Great Britain", "col": PURPLE, "flags": [(1707, "gb-1707")], "years": "1707–1800", "cap": "London",
           "note": "England (with Wales) and Scotland, joined by the Acts of Union: one parliament at Westminster."},
    "uk1": {"inner": ["england", "wales", "scotland"], "n": "United Kingdom of Great Britain and Ireland", "short": "United Kingdom", "col": PURPLE, "flags": [(1801, "uk")],
            "years": "1801–1922", "cap": "London",
            "note": "Great Britain and Ireland, joined by the Acts of Union 1800; Ireland's parliament was closed."},
    "uk2": {"inner": True, "n": "United Kingdom", "col": PURPLE, "flags": [(1801, "uk")], "years": "from 1922", "cap": "London",
            "note": "The United Kingdom of Great Britain and Northern Ireland (its name from 1927)."},
    "ifs": {"n": "Irish Free State", "col": GREEN, "flags": [(1922, "ie")], "years": "1922–1937", "cap": "Dublin",
            "note": "A dominion of the British Commonwealth, after the war of independence (1919–1921) and the Anglo-Irish Treaty; a civil war followed (1922–1923)."},
    "eire": {"n": "Ireland (Éire)", "short": "Ireland", "col": GREEN, "flags": [(1922, "ie")], "years": "1937–1949", "cap": "Dublin",
             "note": "Its 1937 constitution named the state Éire, Ireland in English."},
    "roi": {"n": "Republic of Ireland", "short": "Ireland", "col": GREEN, "flags": [(1922, "ie")], "years": "from 1949", "cap": "Dublin",
            "note": "Declared a republic, outside the Commonwealth, on 18 April 1949. Its official name is Ireland."},
}


@functools.cache
def nations():
    fc = tlkit.geopack.load(tlkit.ROOT / "data" / "uk-nations.json")
    out = {}
    for f in fc["features"]:
        g = tlkit.polygonal(shape(f["geometry"]))
        out[f["id"]] = tlkit.union(out[f["id"]], g) if f["id"] in out else g
    return out


BRITAIN = [(1707, 1801, "gb"), (1801, 1922, "uk1"), (1922, None, "uk2")]


def pieces():
    N = nations()
    P = functools.partial(tlkit.piece, clip="50", tol=0.015)
    return [
        P("england", "England", N["N-ENG"], [(1536, 1707, "england")] + BRITAIN),
        P("wales", "Wales", N["N-WAL"], [(1536, 1707, "england")] + BRITAIN),
        P("scotland", "Scotland", N["N-SCO"], [(1536, 1707, "scotland")] + BRITAIN),
        P("ni", "Northern Ireland", N["N-NIR"], [(1536, 1542, "lordship"), (1542, 1801, "kingdomIE"), (1801, 1922, "uk1"), (1922, None, "uk2")]),
        P("ireland", "Ireland (the 26 counties)", N["N-IRL"],
          [(1536, 1542, "lordship"), (1542, 1801, "kingdomIE"), (1801, 1922, "uk1"), (1922, 1937, "ifs"), (1937, 1949, "eire"), (1949, None, "roi")]),
    ]


V = tlkit.view
V_ISLES = V(-10.8, 49.8, 2.0, 60.9)
S = lambda y, t, v, m=(), **k: {"y": y, "t": t, "v": list(v), "m": [list(x) for x in m], **k}
LONDON, EDINBURGH, DUBLIN = (-0.13, 51.51), (-3.19, 55.95), (-6.26, 53.35)
CARDIFF, BELFAST = (-3.18, 51.48), (-5.93, 54.6)
STOPS = [
    S(1536, "England absorbs Wales by law, in the Laws in Wales Acts (passed in 1536 and 1543).", V_ISLES,
      [("capital", *LONDON, "London"), ("label", -3.75, 52.35, "Wales")]),
    S(1542, "Henry VIII of England makes himself King of Ireland.", V_ISLES,
      [("crown", *DUBLIN, "Dublin")]),
    S(1603, "The Union of the Crowns: Scotland's King James VI also becomes King of England and Ireland.", V_ISLES,
      [("crown", *LONDON, "James VI and I"), ("city", *EDINBURGH, "Edinburgh")]),
    S(1707, "The Acts of Union: England and Scotland become one kingdom, Great Britain.", V_ISLES,
      [("treaty", *LONDON, "Westminster"), ("city", *EDINBURGH, "Edinburgh")]),
    S(1801, "Great Britain and Ireland join as the United Kingdom; Ireland's parliament closes.", V_ISLES,
      [("capital", *LONDON, "London"), ("city", *DUBLIN, "Dublin")]),
    S(1922, "After a war of independence, the Irish Free State leaves the UK; Northern Ireland stays.", V_ISLES,
      [("capital", *DUBLIN, "Dublin"), ("city", *BELFAST, "Belfast")]),
    S(1937, "A new constitution: the Free State becomes Éire, Ireland in English.", V_ISLES,
      [("capital", *DUBLIN, "Dublin")]),
    S(1949, "Ireland becomes a republic and leaves the Commonwealth.", V_ISLES,
      [("capital", *DUBLIN, "Dublin")]),
    S(1999, "Devolution: Scotland, Wales and Northern Ireland get their own parliament or assemblies.", V_ISLES,
      [("city", *EDINBURGH, "Edinburgh"), ("city", *CARDIFF, "Cardiff"), ("city", *BELFAST, "Belfast")]),
]
