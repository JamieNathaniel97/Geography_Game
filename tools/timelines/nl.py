"""How the Netherlands took shape (Timelines.md: "the United Kingdom of the Netherlands, Belgium 1830/1839, Luxembourg
1890; land reclaimed (Wieringermeer 1930, Noordoostpolder 1942, Flevoland 1957–68, the province 1986)"), on the
Netherlands' own map: the kingdom of 1815 with the southern provinces (today's Belgium) and the Dutch king's Luxembourg;
Belgium's revolt (1830) and the Treaty of London (1839), which split Limburg and Luxembourg; Holland split in two
(1840); Luxembourg's own grand duke (1890); the German border land run by the Netherlands 1949–1963; and the land
won from the water: the Haarlemmermeer (1852), the Zuiderzee's polders (1930, 1942, 1957, 1968) and Flevoland, the
twelfth province (1986).

Shapes: the Netherlands' own land is the map's provinces, as the parts forming (PARTS: Holland one province until
1840; Limburg held by Belgium 1830–1839, all but Maastricht; Flevoland under water until 1942, then the new polders
run by the state, a province from 1986). Over the map, in the history colour: today's Belgium, cut into its provinces
of Limburg and Luxembourg and the rest, less the East Cantons (Eupen-Malmedy: Prussian 1815–1920, drawn by hand), from
the map's own Belgium and the be map's provinces; the map's Luxembourg; and Elten and the Selfkant, cut by hand from
the map's Germany. The drained lakes and polders are "sea" pieces (drawn as water in the years they were water): the
Haarlemmermeer and the Wieringermeer drawn by hand, inside North Holland; the Noordoostpolder and the two halves of the
Flevopolder from the map's Flevoland, split along the Knardijk (approximate). Approximate: drawn with today's borders.
Not drawn: Urk and Schokland, islands until the Noordoostpolder surrounded them (too small at this scale); smaller
reclamations (the Zuidplaspolder, the Maasvlakte); Neutral Moresnet (1816–1920); the smaller border strips of 1949
(Suderwick and others near Arnhem and Dinxperlo); and the Dutch colonies (the Dutch Empire is a story of its own).

Facts from English Wikipedia (in the scratchpad's wiki/, in my own words): "United Kingdom of the Netherlands",
"Belgian Revolution", "Treaty of London (1839)", "Third Partition of Luxembourg", "Duchy of Limburg (1839–1867)",
"Provinces of the Netherlands", "Luxembourg Crisis", "Adolphe, Grand Duke of Luxembourg", "Wilhelmina of the
Netherlands", "Haarlemmermeer" (dry by 1 July 1852, 170 km² of land), "Zuiderzee Works" (its table: the polders'
closures, drainings and sizes; the Noordoostpolder in Overijssel until 1986), "Wieringermeer" (drained 1930; flooded
17 April 1945, dry again by the end of 1945), "Afsluitdijk", "Flevoland", "Overijssel" (the Noordoostpolder part of it
1962–1986), "German invasion of the Netherlands", "Rotterdam Blitz" (711 killed on 14 May by a 2022 official list;
about 900 by earlier counts), "The Holocaust in the Netherlands" (102,000 Jews murdered, three-quarters of the
140,000–150,000 there in 1939), "Dutch famine of 1944–1945" (about 20,000 deaths; the infobox 22,000), "Dutch
annexation of German territory after the Second World War" (69 km² on 23 April 1949, almost 10,000 people; returned
on 1 August 1963 for 280 million marks, but for the Duivelsberg), "North Sea flood of 1953" (1,836 dead in the
Netherlands), "Delta Works" (1954–1997).
"""
import shapely
from shapely.geometry import LineString, Polygon
from shapely.ops import split

import tlkit

TITLE = "How the Netherlands took shape"
KIND = "land"
MAP = "nl"
GROUP = "country"
SUBJECTS = ["NLD"]
MIN, MAX = 1815, 2024
INTRO = "Drag back through the Netherlands' history"
WHO, WHOSE = "the Netherlands", "the Netherlands'"
NOTE = "Approximate: drawn with today's borders, and today's coast but for the drained lakes and polders."
SPEED = 1100
TWO_LINE = True
CREDIT = "Borders: Natural Earth; approximate. Flags: Wikimedia Commons (public domain)."
HOLDERS = {}
# the view the map may zoom out to: Belgium and Luxembourg, ruled from The Hague until 1830 and 1890
BOX = ((2.4, 49.3), (7.4, 53.7))

# ----- the provinces forming (each part's unit from that year: "@" itself, a key of UNITS, "#sea" under water) -----
UNITS = {
    "HOL": "Holland, one province until 1840",
    "BEL": "Belgium, which held all of Limburg but the fortress of Maastricht",
    "IJP": "the new IJsselmeer polders, run by the state (the Noordoostpolder was part of Overijssel 1962–1986)",
}
_ALL = [(1815, "@")]
PARTS = {
    "NL-GR": _ALL, "NL-FR": _ALL, "NL-DR": _ALL, "NL-OV": _ALL, "NL-GE": _ALL, "NL-UT": _ALL, "NL-ZE": _ALL,
    "NL-NB": _ALL,
    "NL-LI": [(1815, "@"), (1830, "~BEL"), (1839, "@")],
    "NL-NH": [(1815, "HOL"), (1840, "@")],
    "NL-ZH": [(1815, "HOL"), (1840, "@")],
    "NL-FL": [(1815, "#sea"), (1942, "IJP"), (1986, "@")],
}
PAIRS = True

# ----- shapes drawn by hand (approximate) -----
# the East Cantons (Eupen, Malmedy and Sankt Vith): Prussian from 1815 until 1920, so never Dutch; their west edge runs
# between Welkenraedt, Baelen, Jalhay, Stavelot and Vielsalm (left out) and Kelmis, Eupen, Malmedy and Sankt Vith (in)
EAST_CANTONS = [(6.02, 50.755), (5.98, 50.73), (5.99, 50.70), (6.0, 50.665), (5.99, 50.62), (6.0, 50.58), (6.03, 50.52),
                (6.0, 50.48), (5.98, 50.43), (6.0, 50.38), (6.01, 50.33), (6.03, 50.27), (6.05, 50.22), (6.07, 50.17),
                (6.11, 50.14), (6.13, 50.125), (6.6, 50.1), (6.6, 50.85)]
# the Selfkant (run as Tudderen 1949–1963, 41 km²): Germany's westernmost tip, between Sittard and Susteren
SELFKANT = [(5.85, 50.99), (5.97, 50.99), (5.975, 51.04), (6.0, 51.08), (5.85, 51.08)]
# Elten (20 km²): north of the Rhine, between the Dutch border and Emmerich
ELTEN = [(6.08, 51.858), (6.105, 51.856), (6.20, 51.836), (6.20, 51.92), (6.08, 51.92)]
# the Haarlemmermeer: the lake between Haarlem, Amsterdam and Leiden (cut to North Holland)
HAARLEMMERMEER = [(4.61, 52.35), (4.66, 52.375), (4.75, 52.375), (4.80, 52.34), (4.79, 52.30), (4.74, 52.26),
                  (4.67, 52.215), (4.56, 52.21), (4.57, 52.27), (4.60, 52.31)]
# the Wieringermeer: between the old island of Wieringen, the Amstelmeer and Medemblik (cut to North Holland's coast)
WIERINGERMEER = [(4.92, 52.87), (4.96, 52.885), (5.0, 52.895), (5.04, 52.91), (5.16, 52.91), (5.16, 52.775),
                 (5.10, 52.765), (5.0, 52.765), (4.95, 52.79), (4.92, 52.82)]
# the Knardijk, the dike between East Flevoland (north-east, 1957) and South Flevoland (south-west, 1968): from the
# Markermeer south of Lelystad to the Wolderwijd near Harderwijk
KNARDIJK = [(5.38, 52.52), (5.42, 52.48), (5.59, 52.34), (5.64, 52.30)]


def _map():
    return tlkit.map_parts("nl")


def pieces():
    m, be = _map(), tlkit.map_parts("be")
    bel = m["T-BEL"]
    # Belgium's provinces from the be map, fitted to the nl map's Belgium: each grown a little and cut back by the
    # others, so the three pieces fill the map's Belgium with no gaps along the border
    others = lambda keep: tlkit.union(*(g for k, g in be.items() if k.startswith("BE-") and k != keep))
    limburg = bel.intersection(be["BE-VLI"].buffer(0.03)).difference(others("BE-VLI"))
    lux_w = bel.intersection(be["BE-WLX"].buffer(0.03)).difference(others("BE-WLX"))
    south = bel.difference(limburg).difference(lux_w).difference(Polygon(EAST_CANTONS))
    deu = m["T-DEU"]
    nh, fl = m["NL-NH"], m["NL-FL"]
    polys = sorted(fl.geoms, key=lambda p: -p.area)  # (a list: each reading of .geoms makes new objects)
    flevo, nop = polys[0], tlkit.union(*polys[1:])
    halves = sorted(split(flevo, LineString(KNARDIJK)).geoms, key=lambda p: -p.centroid.y)  # (north-east first)
    east_f, south_f = halves[0], tlkit.union(*halves[1:])
    P = lambda *a, **k: tlkit.piece(*a, tol=0.005, nd=3, **k)
    king = "Ruled by the Dutch king"
    run = "Run by the Netherlands"
    return [
        P("south", "The southern provinces (today's Belgium)", south, [(1815, 1830)],
          **{"from": "France (whose empire had annexed them in 1795), by the Congress of Vienna in 1815; broke away as "
                     "Belgium in 1830, recognised by the Dutch in 1839"}),
        P("blimburg", "Belgian Limburg", limburg, [(1815, 1830)],
          **{"from": "France, in 1815, as part of the province of Limburg; held by Belgium from 1830, and Belgian by "
                     "the Treaty of London (1839)"}),
        P("bluxembourg", "Western Luxembourg (Belgium's province of Luxembourg)", lux_w, [(1815, 1830)], **{
            "as": king,
            "from": "the Congress of Vienna (1815), which gave the Grand Duchy of Luxembourg to the Dutch king; held "
                    "by Belgium from 1830, and Belgian by the Treaty of London (1839)"}),
        P("lux", "Luxembourg", m["T-LUX"], [(1815, 1830), (1839, 1890)], **{
            "as": king,
            "from": "the Congress of Vienna (1815), which made Luxembourg a grand duchy for the Dutch king; held by "
                    "Belgian rebels 1830–1839, all but its fortress capital; passed to another branch of the Nassau "
                    "family in 1890"}),
        P("elten", "Elten", deu.intersection(Polygon(ELTEN)), [(1949, 1963)], **{
            "as": run,
            "from": "Germany, occupied by the Allies, who let the Netherlands take it on 23 April 1949; returned to "
                    "West Germany on 1 August 1963"}),
        P("selfkant", "The Selfkant (Tudderen)", deu.intersection(Polygon(SELFKANT)), [(1949, 1963)], **{
            "as": run,
            "from": "Germany, occupied by the Allies, who let the Netherlands take it on 23 April 1949; returned to "
                    "West Germany on 1 August 1963"}),
        # the land won from the water (held: the years it was water)
        P("haarlemmermeer", "The Haarlemmermeer", nh.intersection(Polygon(HAARLEMMERMEER)), [(1815, 1852)],
          sea="1852, pumped dry by steam engines (170 km²)"),
        P("wieringermeer", "The Wieringermeer", nh.intersection(Polygon(WIERINGERMEER)), [(1815, 1930), (1945, 1946)],
          sea="1930 (200 km²); flooded by the Germans in April 1945, and dry again by the end of the year"),
        P("noordoostpolder", "The Noordoostpolder", nop, [(1815, 1942)], sea="1942 (480 km²)"),
        P("eflevoland", "East Flevoland", east_f, [(1815, 1957)], sea="1957 (540 km²)"),
        P("sflevoland", "South Flevoland", south_f, [(1815, 1968)], sea="1968 (430 km²)"),
    ]


def today():
    """Today's border of the Netherlands (the map's own outline), drawn dashed to compare with."""
    m = _map()
    g = tlkit.union(*(v for k, v in m.items() if k.startswith("NL-"))).simplify(0.005)
    lines = [list(r.coords) for p in getattr(g, "geoms", [g]) for r in [p.exterior] if p.area > 0.01]
    return tlkit.rounded(shapely.MultiLineString(lines), 3)


F = lambda *fl: {"f": [list(x) for x in fl]}
STOPS = [
    (1815, "The Congress of Vienna puts the Dutch, today's Belgium and Luxembourg under one king",
     F(("nl", "the Netherlands"))),
    (1830, "Belgium breaks away, taking all of Limburg but Maastricht and most of Luxembourg"),
    (1839, "The Dutch recognise Belgium; Limburg and Luxembourg are split between them",
     F(("be", "Belgium"))),
    (1840, "Holland, the biggest province, is split into North and South Holland"),
    (1852, "Steam engines pump the Haarlemmermeer dry: a lake becomes 170 km² of farmland"),
    (1867, "Luxembourg is made neutral, after the king tried to sell it to France"),
    (1890, "Wilhelmina is queen; Luxembourg, which only men inherit, gets its own ruler",
     F(("lu", "Luxembourg"))),
    (1918, "After floods in 1916, parliament votes to dam the Zuiderzee and drain parts of it"),
    (1930, "The Wieringermeer, the first Zuiderzee polder, falls dry: 200 km² of new land"),
    (1932, "The Afsluitdijk, a 32 km dam, turns the Zuiderzee into a lake, the IJsselmeer"),
    (1940, "Germany invades; after it bombs Rotterdam (700 to 900 killed), the Dutch surrender",
     F(("de-1935", "Nazi Germany"))),
    (1942, "The Noordoostpolder falls dry. The Nazis start deporting Jews: 102,000 will be murdered"),
    (1945, "Liberation, after a famine killing 20,000 to 22,000; the Germans flood the Wieringermeer"),
    (1949, "The Allies let the Dutch take 69 km² of Germany, mostly Elten and the Selfkant"),
    (1953, "A storm flood drowns 1,836 people, most in Zeeland; the Delta Works follow"),
    (1957, "East Flevoland falls dry (540 km²): the new town of Lelystad is built on it"),
    (1963, "The border land is returned to West Germany, which pays 280 million marks"),
    (1968, "South Flevoland falls dry (430 km²), where Almere is founded in 1976"),
    (1986, "The polders become Flevoland, the 12th province; a fifth polder is never built"),
]
