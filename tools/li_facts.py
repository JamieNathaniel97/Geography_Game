"""Liechtenstein's 11 municipalities (Liechtenstein_plan.md): the config for tools/build_country.py and the Learning card facts.
The two old lordships are the region filter (card fact `region`): the Oberland (Vaduz, 6 municipalities) and the Unterland
(the old lordship of Schellenberg, 5). Several municipalities have exclaves in the mountains: drawn.
Card fact fields: see tools/at_facts.py; Liechtenstein's own three: castle, region (Oberland or Unterland), industry
(industry or finance). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/li/wiki/);
facts not found are left out.
Shapes: Natural Earth's 11 (public domain; geoBoundaries' LIE ADM1 agrees).
Names: German (the only official language), with the plain spellings.
Populations: the Office of Statistics (Amt für Statistik), 31 December 2025 (preliminary; via citypopulation.de); they add up
to 41,237, the national total. Areas: measured from the shapes. Games 5 and 6 use the 11 municipal coats of arms (all on Commons).
"""

A3, A2 = "LIE", "LI"
WINDOW = (9.36, 46.98, 9.72, 47.31)   # Liechtenstein and its neighbours, with room for a tall phone screen
DETAIL = (9.45, 47.03, 9.64, 47.28)   # where the high-resolution data was downloaded (the Rhine: landlocked)
POP_SOURCE, POP_YEAR, TOTAL = "Office of Statistics, 31 December 2025 (preliminary)", "2025", 41237
FLAGS, EMBLEMS = "coats", True
LANDLOCKED = True
CAP_LL = {"Balzers": [9.500, 47.066], "Eschen": [9.522, 47.211], "Gamprin": [9.508, 47.220], "Mauren": [9.544, 47.218], "Planken": [9.545, 47.185],
          "Ruggell": [9.525, 47.238], "Schaan": [9.508, 47.165], "Schellenberg": [9.547, 47.231], "Triesen": [9.528, 47.107], "Triesenberg": [9.543, 47.118],
          "Vaduz": [9.521, 47.141]}

K = "Municipality"
OB, UB = "Oberland", "Unterland"


def P(name, pop, area, region, **kw):
    return dict(name=name, names=[f"{name} Municipality", f"Gemeinde {name}"], capital=name, capAlt=[], pop=pop, area=area, **{"kind": K, **kw}), region


_P = {
    "07": P("Schaan", 6297, 24.9, OB),
    "11": P("Vaduz", 6109, 14.2, OB, kind="Capital (municipality)"),
    "09": P("Triesen", 5786, 25.6, OB),
    "01": P("Balzers", 4836, 18.7, OB),
    "02": P("Eschen", 4781, 7.6, UB),
    "04": P("Mauren", 4668, 3.5, UB),
    "10": P("Triesenberg", 2743, 21.1, OB),
    "06": P("Ruggell", 2566, 5.9, UB),
    "03": P("Gamprin", 1772, 7.1, UB),
    "08": P("Schellenberg", 1180, 2.6, UB),
    "05": P("Planken", 499, 5.9, OB),
}
PARTS = {c: v[0] for c, v in _P.items()}

FACTS = {
    "11": dict(demonym="Liechtensteiner", dialect="Alemannic German; Standard German is official", dish="Käsknöpfle (cheese dumplings)", drink="Wine from the Prince's Hofkellerei",
               club="FC Vaduz, which plays in the Swiss league", landmark="The Kunstmuseum and the Liechtenstein National Museum",
               castle="Vaduz Castle, the Prince's home above the town", known="Vaduz, the capital", industry="LGT, the Prince's bank, and the financial centre",
               historic="The Princes of Liechtenstein bought Vaduz in 1712; independent since 1806"),
    "01": dict(known="Balzers, the southernmost municipality", castle="Gutenberg Castle on its rock above Balzers"),
    "07": dict(known="Schaan, the largest municipality", industry="Hilti, the construction-tools company", company="Hilti"),
    "09": dict(known="Triesen on the Rhine plain", industry="Ivoclar, maker of dental products"),
    "10": dict(known="Triesenberg and the Walser villages above the Rhine", historic="Settled by the Walsers in the 13th century", landmark="Malbun, the ski resort"),
    "02": dict(known="Eschen and Nendeln in the Unterland", industry="The Nendeln industrial area"),
    "04": dict(known="Mauren, home of many of the country's ski stars", industry="Small firms and farming"),
    "06": dict(known="Ruggell, the northernmost and lowest municipality", landmark="The Ruggeller Riet nature reserve"),
    "03": dict(known="Gamprin and Bendern, where the Unterland swore allegiance in 1699", historic="The Bendern church hill"),
    "08": dict(known="Schellenberg, the smallest municipality", castle="The ruins of the Upper and Lower Schellenberg castles"),
    "05": dict(known="Planken, the least populated municipality, on the Three Sisters"),
}
for _c, _f in FACTS.items():
    _f["local"] = PARTS[_c]["name"]
    _f["region"] = _P[_c][1]
    _f["lang"] = "German"
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
