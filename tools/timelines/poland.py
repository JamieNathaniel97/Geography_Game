"""Poland, 966–1945: the story (Timelines.md priority 2, kind C). Mieszko I (966); the first king (1025); the duchies
(1138); the kingdom reunited (1320); Jadwiga and Jogaila (1386); Grunwald (1410); Royal Prussia (1466); the Union of
Lublin (1569); the Commonwealth at its largest (1619); the three partitions (1772, 1793, 1795); the Duchy of Warsaw
(1807); the Congress of Vienna (1815); rebirth (1918) and the borders of 1921–1922; the division of 1939; and the
borders moved west (1945).

Shapes: Cliopatria's (Seshat Global History Databank, CC BY 4.0) for each moment's year: the Kingdom of Poland, its
duchies, Lithuania, the Teutonic Order, the Duchy of Prussia, the Commonwealth, the Duchy of Warsaw, Kraków and Danzig;
the Second Republic from tools/interwar.py. From 1772 the Commonwealth's land of 1771 is split among that year's holders, again from
Cliopatria's shapes of Russia, Prussia and Austria (so each partition shows who took what). Cliopatria's rows: the
Commonwealth's 1772 and 1792 rows are after the first and second partitions, the Duchy of Warsaw's 1809–1810 row is
its 1807 extent, and Royal Prussia is the Order's land of 1458 less its land of 1470. 1939: the Second Republic split
into the land Nazi Germany annexed (the Germany story's mask), the General Government it occupied, the Soviet Union's
share (its 1940 shape) and the Vilnius region (given to Lithuania in October 1939). 1945: today's Poland, the land
lost in the east and Kaliningrad.

Facts from "History of Poland", "Partitions of Poland", "Duchy of Warsaw", "Congress Poland", "Second Polish Republic",
"Invasion of Poland" and "Territorial changes of Poland immediately after World War II" (English Wikipedia).
"""
import functools

import interwar
import tlkit
from timelines import germany

TITLE = "Poland, 966–1945"
KIND = "story"
MAP = "world"
GROUP = "country"
SUBJECTS = ["POL"]
MIN, MAX = 966, 1945
CREDIT = "Borders: Cliopatria (Seshat, CC BY 4.0) and Natural Earth; approximate. Flags: Wikimedia Commons."
NOTE = "Borders are approximate."

RED, LRED, TEAL, GREY, BLUE, GREEN, GOLD, SLATE, PURPLE, BRICK = (
    "#d6455a", "#e07a88", "#3e9c8f", "#5f6672", "#4c7cc2", "#5b8f4e", "#d4a52e", "#7f93b5", "#7b52ab", "#8c3b1f")
HOLDERS = {
    "poland": {"n": "Poland", "col": RED, "years": "a duchy from about 960, a kingdom from 1025",
               "cap": "Gniezno, then Kraków (from 1038)",
               "note": "Ruled by the Piast dynasty, and from 1386 by the Jagiellons."},
    "duchies": {"n": "Duchies of Poland", "col": RED, "light": True, "years": "1138–1320",
                "note": "Bolesław III's will divided Poland among his sons, under a senior prince in Kraków; it split further over two centuries."},
    "lithuania": {"n": "Grand Duchy of Lithuania", "col": TEAL, "years": "to 1569 (sharing Poland's king from 1386)", "cap": "Vilnius",
                  "note": "Europe's last pagan state until 1387; by 1400 it stretched to the Black Sea."},
    "teutonic": {"n": "Teutonic Order", "col": GREY, "flags": [(1226, "teutonic")], "years": "in Prussia 1226–1525",
                 "cap": "Marienburg (Malbork), from 1309",
                 "note": "German crusading knights, invited to fight the pagan Prussians in 1226. From 1466 their state was a fief of the Polish crown."},
    "dprussia": {"n": "Duchy of Prussia", "col": BLUE, "light": True, "years": "1525–1701", "cap": "Königsberg",
                 "note": "The Order's last Grand Master made its land a duchy in 1525, a fief of the Polish crown until 1657."},
    "commonwealth": {"n": "Polish–Lithuanian Commonwealth", "col": RED, "years": "1569–1795", "cap": "Kraków, then Warsaw (1596)",
                     "note": "One state of two nations, with an elected king and a parliament of nobles (the Sejm)."},
    "russia": {"n": "Russian Empire", "col": GREEN, "years": "1721–1917", "cap": "Saint Petersburg"},
    "prussia": {"n": "Kingdom of Prussia", "col": BLUE, "flags": [(1750, "prussia-1750"), (1803, "prussia-1803")], "years": "1701–1918",
                "cap": "Berlin"},
    "austria": {"n": "Austria", "col": GOLD, "flags": [(1772, "habsburg")], "years": "the Habsburg Monarchy; the Austrian Empire from 1804",
                "cap": "Vienna", "note": "Its share of the partitions was Galicia."},
    "warsaw": {"n": "Duchy of Warsaw", "col": RED, "light": True, "years": "1807–1815", "cap": "Warsaw",
               "note": "Made by Napoleon from Prussia's shares of the partitions, ruled by the King of Saxony, and enlarged in 1809 with land taken from Austria."},
    "danzig": {"n": "Free City of Danzig", "col": SLATE, "flags": [(1920, "danzig")], "years": "1807–1814 and 1920–1939",
               "note": "A city-state twice: under Napoleon, and under the League of Nations, in a customs union with Poland."},
    "congress": {"n": "Kingdom of Poland (Congress Poland)", "col": RED, "light": True, "years": "1815–1915", "cap": "Warsaw",
                 "note": "Ruled by Russia's tsar as its king. After the risings of 1830 and 1863 it lost its self-government."},
    "krakow": {"n": "Free City of Kraków", "col": SLATE, "years": "1815–1846", "note": "Annexed by Austria after a rising in 1846."},
    "posen": {"n": "Grand Duchy of Posen", "col": BLUE, "light": True, "years": "1815–1848",
              "note": "Prussia's share of the Duchy of Warsaw, with some self-rule until 1848."},
    "republic": {"n": "Republic of Poland", "col": RED, "flags": [(1919, "pl-1919"), (1928, "pl-1928")], "years": "1918–1939", "cap": "Warsaw",
                 "note": "The Second Polish Republic."},
    "nazi": {"n": "Nazi Germany", "col": PURPLE, "flags": [(1935, "de-1935")], "years": "1933–1945", "cap": "Berlin",
             "flagNote": "Flag shown for historical accuracy.",
             "note": "Annexed western Poland in 1939 (Danzig–West Prussia, the Wartheland and Upper Silesia, with Auschwitz)."},
    "naziocc": {"n": "Occupied by Nazi Germany", "col": PURPLE, "light": True, "hatch": True, "flags": [(1935, "de-1935")],
                "years": "1939–1945", "flagNote": "Flag shown for historical accuracy.",
                "note": "The General Government, run as a colony. The death camps of Treblinka, Sobibór, Bełżec and Majdanek were built here."},
    "ussr": {"n": "Soviet Union", "col": BRICK, "flags": [(1936, "su-1936")], "years": "1922–1991", "cap": "Moscow"},
    "lithuania2": {"n": "Lithuania", "col": TEAL, "flags": [(1918, "lt-1918")], "years": "1918–1940", "cap": "Kaunas",
                   "note": "Given the Vilnius region by the Soviet Union in October 1939; annexed by the Soviet Union in 1940."},
    "poland45": {"n": "Poland", "col": RED, "flags": [(1945, "pl-1928")], "years": "from 1945", "cap": "Warsaw",
                 "note": "A communist state under Soviet control until 1989 (the Polish People's Republic from 1952)."},
}

# the moments (fractions of a year where the month matters)
M = [966, 1025, 1138, 1320, 1386, 1410.54, 1466.8, 1569.5, 1619, 1772.6, 1793.1, 1795.8, 1807.5, 1815.4, 1918.86, 1922.5,
     1939.78, 1945]
NEXT = dict(zip(M, M[1:] + [None]))
TOL = 0.025


@functools.cache
def clio(no, year):
    return tlkit.polity(no, year)


RU, PR, AT_OLD, AT = 1260, 797, 524, 90  # (Cliopatria's Russian Empire, Kingdom of Prussia, Habsburg Monarchy, Austrian Empire)


def prussia(y):
    """Prussia's land in year y. Cliopatria's Kingdom of Prussia (797) is right to 1806, but its 1807–1808 row is a
    sliver and from 1815 it is only Neuchâtel; Prussia's land after 1815 is its "German Confederation" (470), as the
    Germany story found. 1807: its 1796 land (the Duchy of Warsaw, Danzig and Russia's Białystok are cut out first)."""
    return clio(PR, 1796) if 1806 < y < 1815 else clio(470, y) if y >= 1815 else clio(PR, y)


def split(area, parts):
    """area cut among parts [(holder, shape)], in order (a part loses what earlier parts took)."""
    out, taken = [], None
    for k, g in parts:
        piece = area.intersection(g)
        if taken is not None:
            piece = piece.difference(taken)
        piece = tlkit.polygonal(piece)
        if piece.is_empty or piece.area < 0.02:
            continue
        out.append((k, piece))
        taken = g if taken is None else tlkit.union(taken, g)
    # (what no part covers, where the source's borders of two years don't quite meet, goes to the neighbour it touches most)
    for q in getattr(tlkit.polygonal(area.difference(taken)), "geoms", []):
        n = max(range(len(out)), key=lambda i: q.buffer(0.02).intersection(out[i][1]).area)
        if q.area > 1e-4 and q.buffer(0.02).intersects(out[n][1]):
            out[n] = (out[n][0], tlkit.union(out[n][1], q))
    return out

# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "saaremaa hiiumaa", "order": [("teutonic", 1320, 1525)]}


def pieces():
    P = lambda pid, name, g, m, k, **kw: tlkit.piece(pid, name, g, [(m, NEXT[m], k)], clip="110", tol=TOL, **kw)
    out = []
    # ---- Poland, its duchies and its neighbours, 966–1466
    out.append(P("p966", "Poland under Mieszko I", clio(790, 966), 966, "poland"))
    out.append(P("p1025", "Poland under Bolesław the Brave", clio(790, 1025), 1025, "poland"))
    out.append(P("duchies", "The duchies of Poland", clio(10, 1140), 1138, "duchies"))
    for m, y in ((1320, 1320), (1386, 1386), (1410.54, 1410)):
        p = clio(790, y)
        lt = clio(497, y).difference(p)
        te = clio(1452, y).difference(p).difference(lt)
        out += [P(f"p{y}", "Kingdom of Poland", p, m, "poland"), P(f"lt{y}", "Grand Duchy of Lithuania", lt, m, "lithuania"),
                P(f"te{y}", "The Teutonic Order's state", te, m, "teutonic")]
    royal = clio(1452, 1458).difference(clio(1452, 1470)).intersection(tlkit.box(14, 52.5, 23.5, 55.6))
    p = tlkit.union(clio(790, 1445), royal)
    out += [P("p1466", "Kingdom of Poland, with Royal Prussia", p, 1466.8, "poland"),
            P("lt1466", "Grand Duchy of Lithuania", clio(497, 1445).difference(p), 1466.8, "lithuania"),
            P("te1466", "The Teutonic Order's state (a Polish fief)", clio(1452, 1470).difference(p), 1466.8, "teutonic"),
            P("li1466", "Livonia: the Order's northern branch, and bishops", clio(876, 1467).difference(tlkit.union(p, clio(497, 1445))), 1466.8, "teutonic")]
    # ---- the Commonwealth
    dp = clio(321, 1572)
    # (with Livonia, which had put itself under Poland's king in 1561; Sweden had the north of Estonia, and Russia Tartu)
    c69 = tlkit.union(clio(1070, 1572), tlkit.country("LVA"), tlkit.admin1("EST", ["Pärnu"]))
    out += [P("c1569", "Polish–Lithuanian Commonwealth", c69.difference(dp), 1569.5, "commonwealth"),
            P("dp1569", "Duchy of Prussia (a Polish fief)", dp, 1569.5, "dprussia"),
            P("c1619", "Polish–Lithuanian Commonwealth", clio(1070, 1619).difference(dp), 1619, "commonwealth"),
            P("dp1619", "Duchy of Prussia (a Polish fief)", dp, 1619, "dprussia")]
    # ---- the partitions and after: the Commonwealth's land of 1771, split among each moment's holders
    old = clio(1070, 1771)
    at = lambda y: clio(AT_OLD if y <= 1805 else AT, y)
    sets = {
        1772.6: (1773, [("commonwealth", clio(1070, 1773))]),
        1793.1: (1794, [("commonwealth", clio(1070, 1793))]),
        1795.8: (1796, []),
        1807.5: (1808, [("warsaw", clio(331, 1809)), ("danzig", clio(433, 1810))]),
        1815.4: (1815, [("krakow", clio(436, 1815)), ("posen", clio(331, 1812).intersection(prussia(1815))),
                        ("congress", clio(331, 1812))]),
    }
    names = {"commonwealth": "Polish–Lithuanian Commonwealth", "warsaw": "Duchy of Warsaw", "danzig": "Free City of Danzig",
             "krakow": "Free City of Kraków", "posen": "Grand Duchy of Posen", "congress": "Kingdom of Poland (Congress Poland)",
             "russia": "Taken by Russia", "prussia": "Taken by Prussia", "austria": "Taken by Austria"}
    for m, (y, own) in sets.items():
        parts = own + [("russia", clio(RU, y)), ("prussia", prussia(y)), ("austria", at(y))]
        for k, g in split(old, parts):
            out.append(P(f"m{int(m)}{k}", names[k], g, m, k))
    # ---- 1918–1945
    # (November 1918: the former Congress Kingdom, Białystok and western Galicia; Poznań and Lwów were won later)
    pl, de14 = tlkit.country("POL"), clio(472, 1914).buffer(0.02)
    r18 = tlkit.polygonal(pl.difference(tlkit.union(de14, interwar.german_east(), interwar.danzig())).buffer(-0.03).buffer(0.03))
    r18 = max(getattr(r18, "geoms", [r18]), key=lambda g: g.area)
    out.append(P("r1919", "Republic of Poland", r18, 1918.86, "republic"))
    r22 = interwar.poland()
    dz = clio(433, 1925)
    out += [P("r1922", "Republic of Poland", r22.difference(dz), 1922.5, "republic"),
            P("dz1922", "Free City of Danzig", dz, 1922.5, "danzig")]
    pl38 = tlkit.union(interwar.poland(), dz)
    mask = germany.reich_mask()
    vilnius = interwar.vilnius().intersection(interwar.VILNA39)  # (what Lithuania got in October 1939)
    soviet = clio(1494, 1940).intersection(pl38).difference(vilnius)
    annexed = pl38.intersection(mask).difference(soviet)
    gg = pl38.difference(annexed).difference(soviet).difference(vilnius)
    out += [P("annexed1939", "Annexed by Nazi Germany", annexed, 1939.78, "nazi"),
            P("gg1939", "The General Government", gg, 1939.78, "naziocc", hatch=1),
            P("soviet1939", "Annexed by the Soviet Union", soviet, 1939.78, "ussr"),
            P("vilnius1939", "The Vilnius region", vilnius, 1939.78, "lithuania2")]
    out += [P("pl1945", "Poland", pl.intersection(pl38.buffer(0.02)), 1945, "poland45"),
            P("west1945", "German land given to Poland in 1945", pl.difference(pl38.buffer(0.02)), 1945, "poland45",
              from_="German until 1945. Its Germans fled or were expelled, and Poles from the lost east were resettled here."),
            P("east1945", "Poland's east, lost to the Soviet Union", pl38.difference(pl.buffer(0.02)), 1945, "ussr",
              from_="Polish 1921–1939; now in Lithuania, Belarus and Ukraine."),
            P("kaliningrad1945", "Northern East Prussia (Kaliningrad)", tlkit.admin1("RUS", ["Kaliningrad"], grow=0), 1945, "ussr",
              from_="German until 1945.")]
    return out


V = tlkit.view
V_PL = V(13.8, 48.6, 24.6, 55.2)     # Poland itself
V_CW = V(13.8, 45.8, 38.4, 59.6)     # the Commonwealth and Lithuania
V_MID = V(13.8, 47.4, 29.0, 56.6)    # the Second Republic, 1939, 1945
S = lambda y, t, v, m=(), **k: {"y": y, "t": t, "v": list(v), "m": [list(x) for x in m], **k}
GNIEZNO, KRAKOW, WARSAW, VILNIUS, GDANSK = (17.6, 52.54), (19.94, 50.06), (21.01, 52.23), (25.28, 54.69), (18.65, 54.35)
STOPS = [
    S(966, "Mieszko I, Poland's first known ruler, is baptised.", V_PL, [("capital", *GNIEZNO, "Gniezno")]),
    S(1025, "Bolesław the Brave is crowned Poland's first king.", V_PL, [("crown", *GNIEZNO, "Gniezno")]),
    S(1138, "Bolesław III's will splits Poland among his sons.", V_PL, [("city", *KRAKOW, "Kraków")]),
    S(1320, "Władysław I is crowned in Kraków: Poland is one kingdom again.", V_CW, [("crown", *KRAKOW, "Kraków")]),
    S(1386, "Queen Jadwiga marries Jogaila of Lithuania: one king for both.", V_CW,
      [("crown", *KRAKOW, "Kraków"), ("city", *VILNIUS, "Vilnius")]),
    S(1410.54, "Poland and Lithuania defeat the Teutonic Knights at Grunwald.", V_CW, [("battle", 20.12, 53.48, "Grunwald")]),
    S(1466.8, "After a thirteen-year war, Poland gains Gdańsk and Royal Prussia.", V_CW, [("treaty", 18.6, 53.01, "Peace of Thorn")]),
    S(1569.5, "The Union of Lublin: Poland and Lithuania become one Commonwealth.", V_CW, [("treaty", 22.57, 51.25, "Lublin")]),
    S(1619, "The Commonwealth at its largest, after its wars with Russia.", V_CW, [("capital", *WARSAW, "Warsaw")]),
    S(1772.6, "First Partition: Russia, Prussia and Austria take about 30% of its land.", V_CW),
    S(1793.1, "Second Partition, by Russia and Prussia.", V_CW),
    S(1795.8, "Third Partition: Poland disappears from the map for 123 years.", V_CW),
    S(1807.5, "Napoleon makes the Duchy of Warsaw from Prussia's shares.", V_CW, [("capital", *WARSAW, "Warsaw")]),
    S(1815.4, "The Congress of Vienna gives most of the duchy to Russia's tsar.", V_CW,
      [("capital", *WARSAW, "Warsaw"), ("city", *KRAKOW, "Kraków")]),
    S(1918.86, "Poland is reborn at the end of the First World War.", V_MID, [("capital", *WARSAW, "Warsaw")]),
    S(1922.5, "Wars and plebiscites set its borders; Lithuania disputes Vilnius.", V_MID,
      [("capital", *WARSAW, "Warsaw"), ("city", *VILNIUS, "Vilnius")]),
    S(1939.78, "Nazi Germany and the Soviet Union invade and divide Poland.", V_MID,
      [("battle", 18.65, 54.41, "Westerplatte"), ("capital", *WARSAW, "Warsaw")]),
    S(1945, "The Allies move Poland west: it loses the east and gains German land.", V_MID,
      [("capital", *WARSAW, "Warsaw"), ("city", 14.55, 53.43, "Szczecin"), ("city", 17.04, 51.11, "Wrocław")]),
]
