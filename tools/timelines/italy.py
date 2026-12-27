"""Italy, 1815–1954: the story (Timelines.md priority 2, kind C; shelved in 2026-11, built anyway as the queue says, and
flagged in the review). The Italian states after the Congress of Vienna (1815); 1848; Lombardy (1859); central Italy,
Savoy and Nice, and the Two Sicilies (1860); the Kingdom of Italy (1861); Venetia (1866); Rome (1870); Trentino, South
Tyrol, Trieste and Istria (1919); Fiume (1924); the republic (1946); the losses of 1947; Trieste (1954).

Shapes: the old states as unions of Natural Earth's Italian provinces (1:10m), Savoy and Nice from its French
départements (Nice: the Alpes-Maritimes east of the Var), and the lands on the Adriatic from its Slovenian
municipalities and Croatian counties (Istria with Cres and Lošinj; Fiume, Zara and Free Territory Zone B
cut with boxes). Approximate: the
old borders followed today's provinces only roughly (Lazio's south was Neapolitan; Massa went to Modena in 1829).

Facts from "Unification of Italy", "Congress of Vienna", "Second Italian War of Independence", "Expedition of the
Thousand", "Capture of Rome", "Treaty of Saint-Germain-en-Laye (1919)", "Treaty of Rapallo (1920)", "Free State of
Fiume", "Treaty of Rome (1924)", "1946 Italian institutional referendum", "Paris Peace Treaties, 1947", "Free
Territory of Trieste" and "London Memorandum (1954)" (English Wikipedia). Dates as fractions of a year where two
changes fall in one year (1860: March, central Italy; November, the south).
"""
import functools

import shapely

import tlkit

TITLE = "Italy, 1815–1954"
KIND = "story"
MAP = "world"
GROUP = "country"
SUBJECTS = ["ITA"]
MIN, MAX = 1815, 1954
CREDIT = "Borders: Natural Earth; approximate. Flags: Wikimedia Commons."
NOTE = "Borders are approximate."

GREEN, BLUE, GOLD, ORANGE, TEAL, SLATE, RED, PURPLE, VIOLET = (
    "#3e9c5f", "#4c7cc2", "#d4a52e", "#e07b39", "#3e9c8f", "#7f93b5", "#c0423a", "#7b52ab", "#8a7fd0")
HOLDERS = {
    "sardinia": {"n": "Kingdom of Sardinia", "col": BLUE, "flags": [(1848, "sardinia-1848"), (1851, "it-1861")], "years": "to 1861", "cap": "Turin",
                 "note": "Ruled by the House of Savoy from Turin: Piedmont, Savoy, Nice, Liguria (Genoa, from 1815) and the island of Sardinia. It led the unification."},
    "austria": {"n": "Austrian Empire", "col": GOLD, "flags": [(1815, "habsburg")], "years": "1804–1867", "cap": "Vienna",
                "note": "Lombardy and Venetia were its Kingdom of Lombardy–Venetia, governed from Milan and Venice."},
    "austriahu": {"n": "Austria-Hungary", "col": GOLD, "flags": [(1867, "habsburg")], "years": "1867–1918", "cap": "Vienna",
                  "note": "Its Italian-speaking lands included Trentino, Trieste, Istria and Fiume (Hungary's port)."},
    "parma": {"n": "Duchy of Parma", "col": TEAL, "light": True, "years": "1815–1859", "cap": "Parma"},
    "modena": {"n": "Duchy of Modena", "col": TEAL, "years": "1815–1859", "cap": "Modena"},
    "tuscany": {"n": "Grand Duchy of Tuscany", "col": ORANGE, "years": "1569–1859", "cap": "Florence"},
    "papal": {"n": "Papal States", "col": "#e8c547", "flags": [(1825, "papal-1825")], "years": "to 1870", "cap": "Rome",
              "note": "Ruled by the Pope. A French garrison protected Rome from 1849 to 1870."},
    "twosicilies": {"n": "Kingdom of the Two Sicilies", "col": SLATE, "flags": [(1816, "two-sicilies-1816")], "years": "1816–1861", "cap": "Naples"},
    "italy": {"n": "Kingdom of Italy", "col": GREEN, "flags": [(1861, "it-1861")], "years": "1861–1946",
              "cap": "Turin, then Florence (1865) and Rome (1871)",
              "note": "Ruled by the House of Savoy. Mussolini's Fascists governed it from 1922 to 1943."},
    "republic": {"n": "Italian Republic", "short": "Italy", "col": GREEN, "flags": [(1946, "it")], "years": "from 1946", "cap": "Rome"},
    "france": {"n": "France", "col": VIOLET, "flags": [(1860, "fr")], "years": "Savoy and Nice from 1860",
               "note": "Sardinia gave Savoy and Nice to France (the Treaty of Turin, March 1860), its price for France's help against Austria."},
    "fiumefs": {"n": "Fiume, disputed", "col": PURPLE, "light": True, "years": "1918–1924",
                "note": "Claimed by Italy and Yugoslavia: seized by the poet Gabriele D'Annunzio (1919–1920), then the Free State of Fiume (1920–1924)."},
    "ftt": {"n": "Free Territory of Trieste", "col": PURPLE, "years": "1947–1954",
            "note": "Under the United Nations: Zone A, with Trieste, run by Britain and the US; Zone B by Yugoslavia. Divided between Italy and Yugoslavia in 1954."},
    "yugoslavia": {"n": "Yugoslavia", "col": RED, "flags": [(1946, "yu-1946")], "years": "from 1947 here", "cap": "Belgrade"},
}

# the dates (fractions of a year: the time machine shows the whole year)
L59, C60, S60, K61, V66, R70 = 1859.5, 1860.2, 1860.85, 1861.2, 1866.8, 1870.72
WW1, FIU, REP, T47, T54 = 1918.85, 1924.2, 1946.42, 1947.7, 1954  # (1954: the London Memorandum, October)

ITALY = lambda a: [(a, K61, "sardinia")] if a < K61 else []
UNITED = [(K61, REP, "italy"), (REP, None, "republic")]
AUSTRIA = [(1815, 1867, "austria"), (1867, WW1, "austriahu")]
ADRIATIC = AUSTRIA + [(WW1, REP, "italy"), (REP, T47, "republic")]


@functools.cache
def shapes():
    a = tlkit._admin1()
    it = a[a["adm0_a3"] == "ITA"]
    prov = lambda *names: tlkit.admin1("ITA", list(names), grow=0)
    region = lambda *rs: tlkit.admin1("ITA", [n for n, r in zip(it["name"], it["region"]) if r in rs], grow=0)
    tidyup = lambda g: tlkit.polygonal(g.buffer(0.01).buffer(-0.01))  # (closes the gaps between municipalities)
    box = tlkit.box
    am = tlkit.admin1("FRA", ["Alpes-Maritimes"], grow=0)
    slo = lambda names: tidyup(tlkit.admin1("SVN", names, grow=0))
    istria = tlkit.admin1("HRV", ["Istarska"], grow=0)
    zone_b_hr = istria.intersection(box(13.4, 45.32, 13.95, 45.6))
    pg = tlkit.admin1("HRV", ["Primorsko-Goranska"], grow=0)
    return {
        "piedmont": region("Piemonte", "Valle d'Aosta", "Liguria", "Sardegna"),
        "savoy": tlkit.admin1("FRA", ["Savoie", "Haute-Savoie"], grow=0),
        "nice": am.intersection(box(7.18, 43.4, 8.0, 44.4)),
        "lombardy": region("Lombardia").difference(prov("Mantova")),
        "venetia": tlkit.union(region("Veneto"), prov("Mantova", "Udine", "Pordenone")),
        "parma": prov("Parma", "Piacenza"),
        "modena": prov("Modena", "Reggio Emilia", "Massa-Carrara"),
        "tuscany": region("Toscana").difference(prov("Massa-Carrara")),
        "romagna": prov("Bologna", "Ferrara", "Ravenna", "Forlì-Cesena", "Rimini"),
        "marche": region("Marche", "Umbria"),
        "lazio": region("Lazio"),
        "south": region("Campania", "Abruzzo", "Molise", "Apulia", "Basilicata", "Calabria", "Sicily"),
        "trentino": region("Trentino-Alto Adige"),
        "gorizia": prov("Gorizia"),
        "trieste": prov("Trieste"),
        "littoral": slo(["Bovec", "Kobarid", "Tolmin", "Kanal", "Brda", "Nova Goriška", "Šempeter-Vrtojba", "Miren-Kostanjevica",
                         "Ajdovščina", "Vipava", "Idrija", "Cerkno", "Komen", "Sežana", "Divaca", "Hrpelje-Kozina", "Postojna",
                         "Pivka", "Ilirska Bistrica"]),
        "zoneb": tlkit.union(slo(["Koper", "Izola", "Piran"]), zone_b_hr),
        # Istria with the Liburnian coast (Abbazia) and the islands of Cherso and Lussino (Cres, Lošinj; not Krk, Veglia,
        # which went to Yugoslavia in 1920)
        "istria": tlkit.union(istria.difference(zone_b_hr), pg.intersection(shapely.Polygon(
            [(14.1, 44.4), (14.62, 44.4), (14.62, 44.86), (14.47, 44.95), (14.41, 45.09), (14.36, 45.25), (14.36, 45.45), (14.1, 45.45)]))),
        "fiume": pg.intersection(box(14.36, 45.3, 14.445, 45.4)),  # (west of the Rječina; Sušak, east of it, went to Yugoslavia)
        # (Zara's province also had the island of Lagosta, Lastovo, which the 1:50m land the map draws doesn't have)
        "zara": tlkit.admin1("HRV", ["Zadarska"], grow=0).intersection(box(15.17, 44.07, 15.32, 44.17)),
    }


ISLANDS = {(16.6, 42.6, 17.1, 42.84): "zara"}  # (Lagosta, today's Lastovo, was in Zara's province)


def pieces():
    G = shapes()
    P = functools.partial(tlkit.piece, clip="50", tol=0.012)
    return [
        P("piedmont", "Piedmont, Liguria and Sardinia", G["piedmont"], [(1815, K61, "sardinia")] + UNITED),
        P("savoy", "Savoy", G["savoy"], [(1815, C60, "sardinia"), (C60, None, "france")]),
        P("nice", "Nice", G["nice"], [(1815, C60, "sardinia"), (C60, None, "france")]),
        P("lombardy", "Lombardy", G["lombardy"], [(1815, L59, "austria"), (L59, K61, "sardinia")] + UNITED),
        P("venetia", "Venetia (with Mantua and Friuli)", G["venetia"], [(1815, V66, "austria"), (V66, REP, "italy"), (REP, None, "republic")]),
        P("parma", "Parma and Piacenza", G["parma"], [(1815, C60, "parma"), (C60, K61, "sardinia")] + UNITED),
        P("modena", "Modena, Reggio and Massa", G["modena"], [(1815, C60, "modena"), (C60, K61, "sardinia")] + UNITED),
        P("tuscany", "Tuscany", G["tuscany"], [(1815, C60, "tuscany"), (C60, K61, "sardinia")] + UNITED),
        P("romagna", "Bologna and the Romagna", G["romagna"], [(1815, C60, "papal"), (C60, K61, "sardinia")] + UNITED),
        P("marche", "The Marche and Umbria", G["marche"], [(1815, S60, "papal"), (S60, K61, "sardinia")] + UNITED),
        P("lazio", "Rome and Lazio", G["lazio"], [(1815, R70, "papal"), (R70, REP, "italy"), (REP, None, "republic")]),
        P("south", "Naples and Sicily", G["south"], [(1815, S60, "twosicilies"), (S60, K61, "sardinia")] + UNITED),
        P("trentino", "Trentino and South Tyrol", G["trentino"], AUSTRIA + [(WW1, REP, "italy"), (REP, None, "republic")]),
        P("gorizia", "Gorizia", G["gorizia"], AUSTRIA + [(WW1, REP, "italy"), (REP, None, "republic")]),
        P("trieste", "Trieste", G["trieste"], ADRIATIC + [(T47, T54, "ftt"), (T54, None, "republic")]),
        P("littoral", "The Slovene Littoral", G["littoral"], ADRIATIC + [(T47, None, "yugoslavia")]),
        P("zoneb", "Koper and north-west Istria (Zone B)", G["zoneb"], ADRIATIC + [(T47, T54, "ftt"), (T54, None, "yugoslavia")]),
        P("istria", "Istria, Cherso and Lussino", G["istria"], ADRIATIC + [(T47, None, "yugoslavia")]),
        P("fiume", "Fiume (Rijeka)", G["fiume"], [(1815, 1867, "austria"), (1867, WW1, "austriahu"), (WW1, FIU, "fiumefs"),
                                                   (FIU, REP, "italy"), (REP, T47, "republic"), (T47, None, "yugoslavia")], tol=0.005),
        P("zara", "Zara (Zadar)", G["zara"], ADRIATIC + [(T47, None, "yugoslavia")], tol=0.004),
    ]


V = tlkit.view
V_IT = V(5.6, 36.6, 18.6, 47.2)  # the peninsula, Savoy and Nice, and Istria
V_NE = V(11.0, 43.9, 16.2, 47.0)  # Trieste, Istria, Fiume and Zara
S = lambda y, t, v, m=(), **k: {"y": y, "t": t, "v": list(v), "m": [list(x) for x in m], **k}
TURIN, MILAN, FLORENCE, ROME, NAPLES = (7.69, 45.07), (9.19, 45.46), (11.26, 43.77), (12.5, 41.9), (14.27, 40.85)
VENICE, TRIESTE, FIUME, ZARA = (12.33, 45.44), (13.77, 45.65), (14.42, 45.33), (15.23, 44.12)
STOPS = [
    S(1815, "After Napoleon, the Congress of Vienna restores Italy's states; Austria rules Lombardy and Venetia.", V_IT,
      [("capital", *TURIN, "Turin"), ("city", *MILAN, "Milan"), ("city", *ROME, "Rome"), ("city", *NAPLES, "Naples")]),
    S(1848, "Revolutions across Italy. Sardinia goes to war with Austria, and loses.", V_IT,
      [("battle", 10.81, 45.38, "Custoza")]),
    S(L59, "With France's help, Sardinia defeats Austria and wins Lombardy.", V_IT,
      [("battle", 8.88, 45.47, "Magenta"), ("battle", 10.57, 45.37, "Solferino")]),
    S(C60, "Tuscany, Parma, Modena and the Romagna vote to join Sardinia; Savoy and Nice go to France.", V_IT,
      [("city", *FLORENCE, "Florence"), ("treaty", *TURIN, "Treaty of Turin")]),
    S(S60, "Garibaldi's Thousand conquer the Two Sicilies; Sardinia takes the Marche and Umbria.", V_IT,
      [("ship", 12.44, 37.8, "Marsala"), ("battle", 14.25, 41.08, "Volturno"), ("battle", 13.55, 43.46, "Castelfidardo")]),
    S(K61, "The Kingdom of Italy is proclaimed, with Victor Emmanuel II as its king.", V_IT,
      [("crown", *TURIN, "Turin")]),
    S(V66, "Allied with Prussia against Austria, Italy wins Venetia.", V_IT,
      [("battle", 10.81, 45.38, "Custoza"), ("city", *VENICE, "Venice")]),
    S(R70, "Italian troops take Rome and the Papal States end. Rome becomes the capital in 1871.", V_IT,
      [("capital", *ROME, "Rome")]),
    S(1919.7, "After the First World War, Italy gains Trentino, South Tyrol, Trieste and Istria.", V_IT,
      [("city", *TRIESTE, "Trieste"), ("label", 11.3, 46.45, "South Tyrol")]),
    S(FIU, "Under Mussolini, in power since 1922, Italy annexes Fiume.", V_NE,
      [("city", *FIUME, "Fiume"), ("label", 15.62, 44.13, "Zara")]),  # (a label beside it: a dot would hide the small enclave)
    S(REP, "Italians vote to make Italy a republic.", V_IT,
      [("capital", *ROME, "Rome")]),
    S(T47, "The peace treaty: Istria, Fiume and Zara go to Yugoslavia; Trieste becomes a free territory.", V_NE,
      [("city", *TRIESTE, "Trieste"), ("city", *FIUME, "Rijeka")]),
    S(T54, "Trieste returns to Italy; the rest of the free territory goes to Yugoslavia.", V_NE,
      [("city", *TRIESTE, "Trieste")]),
]
