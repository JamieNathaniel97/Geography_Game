"""The wars that made Germany, 1864–1871 (Empires_and_wars.md, "Featured war stories": German unification; jobs/OVERNIGHT6.md T7): the wars with Denmark, Austria and France, a story on the time machine's world map, with front lines.

Shapes: the Germany story's Prussia, German states and Austria; France, Denmark and Alsace-Lorraine from Cliopatria. The front lines in Bohemia, Jutland and France are by hand, from the towns each side held at each date (approximate).

Facts: English Wikipedia, in my own words, read 2026-12-29: "Second Schleswig War" (February to October 1864; Dybbøl, 18 April), "Austro-Prussian War", "Battle of Königgrätz" (3 July 1866; the largest battle since Leipzig, 1813), "North German Confederation", "Ems Dispatch", "Franco-Prussian War", "Battle of Sedan" (Napoleon III and over 100,000 men taken),
"Siege of Paris (1870–1871)" (19 September to 28 January), "Proclamation of the German Empire" (18 January 1871), "Paris Commune" (some 10,000 to 15,000, perhaps 20,000, killed), "Treaty of Frankfurt (1871)" (Alsace and part of Lorraine; 5 billion francs).
"""
import functools

import shapely

import tlkit
from warstory import War, arrow, both, c, clio, cut, spans, spot, stop, told, zone

TITLE = "The Wars that Made Germany, 1864–1871"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "franco-prussian"
MIN, MAX = 1863, 1872
CREDIT = "Borders: Cliopatria (CC BY 4.0) and by hand; front lines by hand, approximate. Flags: Wikimedia Commons."
NOTE = "Borders and front lines are approximate."
OFF_FRONT = {"Paris"}

W = War(
    a={"n": "Prussia and its German allies, then Germany", "by": "Prussia and its allies", "short": "Prussia, then Germany", "col": "#4c6a9c", "note": "Led by King Wilhelm I, his minister Otto von Bismarck and his general Helmuth von Moltke. The south German states fought against Prussia in 1866 and beside it in 1870."},
    u={"n": "Austrian Empire", "by": "Austria", "short": "Austria", "col": "#d9b15c", "taken": False, "note": "Prussia's ally against Denmark in 1864, its enemy in 1866, and out of it in 1870."},
    f={"n": "France", "col": "#7d5fa8", "taken": False, "note": "The empire of Napoleon III; from 4 September 1870 a republic."},
    d={"n": "Denmark", "col": "#c0564c", "taken": False, "note": "Its king also ruled the duchies of Schleswig, Holstein and Lauenburg, where most people spoke German, except in the north."},
    others={"s": {"n": "Other German states", "col": "#8fb7a8", "note": "Members of the German Confederation, a loose league of 39 states and free cities when it began, in 1815. In 1866 most of the larger ones, Bavaria, Saxony, Hanover, Württemberg and Baden among them, took Austria's side."}})
HOLDERS = W.HOLDERS

DEC70 = [(3.7, 50.2), (2.9, 49.95), (2.2, 49.95), (1.4, 49.75), (0.95, 49.4), (0.95, 48.9), (0.9, 48.3), (1.0, 47.85), (1.35, 47.6), (2.2, 47.6), (3.0, 47.65), (3.9, 47.55), (4.7, 47.2), (5.3, 47.15), (5.9, 47.4), (6.4, 47.55), (6.75, 47.5), (7.2, 47.4)]
JAN71 = [(3.6, 50.15), (3.0, 49.98), (2.3, 50.08), (1.5, 50.05), (1.0, 49.98), (0.35, 49.6), (0.3, 49.0), (0.0, 48.5), (-0.1, 48.1), (0.15, 47.7), (0.6, 47.35), (1.4, 47.45), (2.4, 47.6), (3.4, 47.55), (4.3, 47.45), (4.9, 47.1), (5.5, 46.9), (6.0, 46.8), (6.7, 46.75)]
SEP70 = [(4.9, 50.1), (4.75, 49.6), (4.7, 49.2), (4.9, 48.8), (5.6, 48.55), (6.4, 48.4), (7.0, 48.2), (7.4, 48.0), (7.9, 47.9)]
OCC71 = [(4.3, 50.2), (4.2, 49.8), (3.95, 49.4), (3.5, 48.9), (4.0, 48.6), (4.6, 48.35), (4.8, 47.75), (5.6, 47.65), (6.3, 47.85), (6.9, 47.55), (7.3, 47.35)]
BACK_E = [(9.5, 47.0), (9.5, 51.0)]


@functools.cache
def war():
    U = tlkit.union
    pr63, pr67 = told("germany", 1863.5, "prussia"), told("germany", 1866.0, "prussia")
    st63, st66 = told("germany", 1863.5, "confed", "zoll"), told("germany", 1866.0, "confed", "zoll")
    ngc, south, reich = told("germany", 1867.5, "ngc"), told("germany", 1870.5, "south"), told("germany", 1871.0, "reich")
    au, fr58 = clio(1865, 90), clio(1867, 1298)
    fr71 = cut(fr58, reich)
    dk64, dk63 = clio(1865, 275), both(clio(1858, 275), tlkit.box(7, 53, 16, 58))
    duchies = cut(both(U(dk63, clio(1865, 470)), tlkit.box(7.5, 53.2, 11.5, 55.6)), dk64, told("germany", 1863.5, "prussia"))
    W.home("u", au, None, 1866.7)
    W.home("u", cut(au, clio(1867, 746), tlkit.box(7, 52.5, 13, 56)), 1866.7)  # (Venetia goes to Italy)
    W.home("f", fr58, None, 1871.35)
    W.home("f", fr71, 1871.35)
    W.home("d", U(both(dk64, tlkit.box(7, 53, 16, 58)), cut(dk63, st63)), None, 1864.8)
    W.home("d", both(dk64, tlkit.box(7, 53, 16, 58)), 1864.8)
    W.home("s", cut(st63, c("LUX")), None, 1866.6)
    W.home("s", south, 1866.6, 1870.55)
    W.home("a", pr63, None, 1864.8)
    W.home("a", U(pr63, both(pr67, tlkit.box(7.5, 53.4, 11.4, 55.6))), 1864.8, 1866.6)
    W.home("a", cut(ngc, c("LUX")), 1866.6, 1870.55)
    W.home("a", U(cut(ngc, c("LUX")), south), 1870.55, 1871.05)
    W.home("a", U(cut(ngc, c("LUX")), south), 1871.05, 1871.35)
    W.home("a", reich, 1871.35)
    # 1864: Schleswig, then Jutland
    jut = both(dk63, zone([(7.8, 55.05), (9.0, 55.0), (9.6, 54.93), (9.75, 54.93), (9.85, 54.75)], (10.6, 54.2), (11.3, 53.3), (6.5, 53.3), (6.5, 55.05)))
    W.take("a", jut, 1864.12, 1864.36)
    W.take("a", both(dk63, cut(tlkit.box(7.5, 53.2, 10.75, 56.95), tlkit.box(9.78, 54.8, 10.6, 55.1), tlkit.box(9.72, 55.1, 10.9, 55.75))), 1864.36, 1864.8)
    # 1866: north Germany, and Bohemia
    W.take("a", both(st63, U(cut(pr67, pr63), clio(1865, 803)).buffer(0.02)), 1866.46, 1866.6)  # (Hanover, Hesse-Kassel, Nassau and Saxony)
    boh = zone([(12.9, 50.2), (13.6, 50.6), (14.2, 50.55), (14.7, 50.42), (15.2, 50.32), (15.6, 50.22), (15.9, 50.2), (16.3, 50.3), (16.6, 50.2)], (17.2, 51.3), (12.0, 51.3))
    W.take("a", both(au, boh), 1866.48, 1866.6)
    # 1870–71: France
    paris, belf = spot(2.35, 48.87, 0.3, 0.65), spot(6.86, 47.64, 0.1, 0.7)
    metz, stras = spot(6.17, 49.12, 0.2, 0.65), spot(7.75, 48.58, 0.12, 0.65)
    W.take("a", cut(both(fr58, zone(SEP70, *BACK_E)), metz, stras), 1870.6, 1870.75)
    W.take("a", cut(both(fr58, zone(DEC70, *BACK_E)), paris, belf), 1870.75, 1871.03)
    W.take("a", cut(both(fr58, zone(JAN71, *BACK_E)), paris, belf), 1871.03, 1871.35)
    W.take("a", both(fr71, zone(OCC71, *BACK_E)), 1871.35)
    return W


V = tlkit.view
V_ALL, V_DE, V_FR = V(-4.8, 42.5, 24.0, 58.0), V(5.4, 46.2, 20.0, 55.8), V(-2.0, 45.8, 9.0, 51.6)
B = "battle"
BER, PAR, VIE = ("capital", 13.4, 52.52, "Berlin"), ("capital", 2.35, 48.86, "Paris"), ("capital", 16.37, 48.21, "Vienna")
STOPS = [
    stop(1863.9, "Germany is a loose league of states. The two strongest, Austria and Prussia, each want to lead it. Prussia's new minister, Otto von Bismarck, says that it'll be settled by “iron and blood”.", V_DE,
         [BER, VIE, ("flag", 18.6, 53.3, "prussia-1803"), ("flag", 14.8, 47.2, "habsburg")]),
    stop(1864.3, "In 1864 Prussia and Austria fight side by side, against Denmark. On 18 April Prussia storms the Danish forts at Dybbøl. Denmark loses Schleswig and Holstein.", V(7.0, 53.0, 13.2, 58.0),
         [(B, 9.76, 54.91, "Dybbøl"), ("capital", 12.57, 55.68, "Copenhagen")]),
    stop(1866.5, "In June 1866 Prussia turns on Austria. On 3 July, at Königgrätz, almost half a million men meet. Prussia has come by train, with rifles that fire much faster. It wins in a day.", V_DE,
         [(B, 15.75, 50.25, "Königgrätz"), BER, VIE]),
    stop(1867.3, "Austria has to leave Germany to Prussia, which swallows Hanover and other states whole, and leads all of the north. The four southern states stay out for now.", V_DE,
         [BER, VIE, ("city", 9.73, 52.37, "Hanover"), ("city", 11.58, 48.14, "Munich")]),
    stop(1870.67, "Bismarck shortens a telegram so that it sounds like an insult. France declares war. In six weeks it's beaten: at Sedan, on 2 September 1870, Emperor Napoleon III gives himself up.", V_FR,
         [(B, 4.94, 49.7, "Sedan"), ("city", 6.17, 49.12, "Metz"), PAR]),
    stop(1870.95, "France becomes a republic, and fights on. Paris is shut in for four months. Letters leave it by balloon, and people eat horses, cats and rats.", V_FR,
         [(B, 2.35, 48.86, "Paris"), ("city", 1.9, 47.9, "Orléans"), ("city", 5.04, 47.32, "Dijon")]),
    stop(1871.06, "On 18 January 1871, in the palace of the French kings at Versailles, the German princes proclaim Prussia's king emperor of a new Germany. Ten days later Paris gives up.", V_FR,
         [("treaty", 2.12, 48.8, "Versailles"), ("city", 0.2, 48.0, "Le Mans"), ("city", 6.86, 47.64, "Belfort")]),
    stop(1871.5, "Germany takes Alsace and part of Lorraine. In Paris the workers rise, and set up the Commune. In May 1871 France's own army crushes it, and kills 10,000 people or more.", V_FR,
         [PAR, ("city", 7.75, 48.58, "Strasbourg"), ("city", 6.17, 49.12, "Metz")]),
    stop(1871.9, "Germany is one country, the strongest in Europe, without Austria. France wants Alsace back. The next war between them, in 1914, will draw in the world.", V_ALL,
         [BER, PAR, VIE, ("flag", 10.6, 51.2, "de-bwr")]),
]
BRIEFS = """
Two rivals in one league
War with Denmark
War with Austria
Prussia leads the north
War with France
Paris under siege
An emperor at Versailles
Alsace, and the Commune
A new country in the middle
"""
MOMENTS = [s["y"] for s in STOPS]
BLUE, GOLD = "#c3d3f2", "#ffe3a3"
ROUTES = {
    "dy": arrow(BLUE, (9.6, 54.1), (9.45, 54.5), (9.66, 54.86), at=1864.3),
    "k1": arrow(BLUE, (14.4, 51.3), (14.8, 50.8), (15.55, 50.33), at=1866.5), "k2": arrow(BLUE, (16.7, 50.9), (16.4, 50.6), (15.95, 50.36), at=1866.5), "k3": arrow(GOLD, (16.9, 49.0), (16.4, 49.6), (15.85, 50.12), at=1866.5),
    "f1": arrow(BLUE, (7.6, 49.3), (6.6, 49.0), (5.3, 49.3), (5.0, 49.6), at=1870.67),
    "p1": arrow(BLUE, (4.6, 49.5), (3.6, 49.1), (2.72, 48.93), at=1870.95), "p2": arrow(BLUE, (5.8, 48.6), (3.8, 48.2), (2.1, 47.98), at=1870.95),
    "w": arrow(BLUE, (1.5, 48.2), (0.9, 48.15), (0.35, 48.03), at=1871.06),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.015, tiny=0.02)


def FRONTS():
    k = dict(least=0.4, slim=0.02, tol=0.012)
    return war().fronts([(1864.3, 1864.5)], pairs=("ad",), **k) + war().fronts([(1866.5, 1866.6)], pairs=("au",), within=tlkit.box(12.5, 49.6, 17.0, 51.0), **k) + war().fronts([(1870.67, 1870.75), (1870.95, 1871.03), (1871.06, 1871.35)], pairs=("af",), **k)
