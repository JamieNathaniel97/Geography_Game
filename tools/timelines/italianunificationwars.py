"""The wars that made Italy, 1859–1870 (Empires_and_wars.md, "Featured war stories": Italian unification; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines.

Shapes: the Italy story's states. The lines of 24 June 1859, and Garibaldi's of 1860, are by hand, approximate.

Facts: English Wikipedia, in my own words, read 2026-12-29: "Second Italian War of Independence", "Battle of Magenta" (4 June 1859), "Battle of Solferino" (24 June 1859; about 300,000 soldiers), "Henry Dunant", "Treaty of Turin (1860)", "Expedition of the Thousand" (Marsala, 11 May 1860), "Battle of the Volturno" (1 October 1860), "Battle of Castelfidardo",
"Proclamation of the Kingdom of Italy" (17 March 1861), "Third Italian War of Independence" (Custoza, 24 June 1866), "Capture of Rome" (20 September 1870), "Roman question".
"""
import functools

import shapely

import tlkit
from warstory import War, arrow, both, c, cut, ship, spans, stop, told, zone

TITLE = "The Wars that Made Italy, 1859–1870"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "italian-unification"
MIN, MAX = 1858, 1871
CREDIT = "Borders: Natural Earth and by hand; front lines by hand, approximate. Flags: Wikimedia Commons."
NOTE = "Borders and front lines are approximate."
OFF_FRONT = {"Marsala", "Calatafimi", "Castelfidardo", "Custoza", "Rome"}

W = War(
    a={"n": "Kingdom of Sardinia, then Italy", "by": "Sardinia and Garibaldi", "short": "Sardinia, then Italy", "col": "#4f9a6a", "note": "Ruled from Turin by King Victor Emmanuel II and his minister, Count Cavour. From March 1861 it was the Kingdom of Italy."},
    b={"n": "Austrian Empire", "by": "Austria", "short": "Austria", "col": "#d9b15c", "note": "It ruled Lombardy and Venetia, and its relatives and friends ruled most of the rest."},
    n={"n": "Kingdom of the Two Sicilies", "by": "the Two Sicilies", "short": "Two Sicilies", "col": "#8a7fb8", "note": "Southern Italy and Sicily, ruled from Naples by the Bourbon kings."},
    others={"p": {"n": "Papal States", "col": "#c98f5a", "note": "Ruled by Pope Pius IX, with a French garrison in Rome until 1870."},
            "d": {"n": "Tuscany, Modena and Parma", "col": "#8fb7a8", "note": "Three duchies, whose rulers fled in 1859. In March 1860 their people voted to join Sardinia."},
            "f": {"n": "France", "col": "#7d8fc0", "note": "It got Savoy and Nice in 1860, in return for its help."}})
HOLDERS = W.HOLDERS


@functools.cache
def war():
    I = lambda y, *k: told("italy", y, *k)
    for t0, t1 in ((None, 1859.55), (1859.55, 1860.23), (1860.23, 1860.82), (1860.82, 1866.79), (1866.79, 1870.72), (1870.72, None)):
        y = {None: 1859.0}.get(t0, (t0 or 0) + 0.05)
        W.home("a", I(y, "sardinia", "italy"), t0, t1)
        W.home("b", I(y, "austria", "austriahu"), t0, t1)
        for k, h in (("p", "papal"), ("d", ("parma", "modena", "tuscany")), ("n", "twosicilies"), ("f", "france")):
            g = I(y, *((h,) if isinstance(h, str) else h))
            if not g.is_empty:
                W.home(k, g, t0, t1)
    lomb = both(I(1859.0, "austria"), zone([(10.6, 46.5), (10.75, 45.9), (10.66, 45.55), (10.6, 45.42), (10.62, 45.28), (10.7, 45.1), (10.9, 44.9)], (8.4, 44.8), (8.4, 46.8)))
    W.take("a", lomb, 1859.45, 1859.55)
    so = I(1859.0, "twosicilies")
    W.take("a", both(so, zone([(13.3, 38.4), (13.75, 38.05), (13.6, 37.6), (13.1, 37.3)], (12.0, 37.2), (12.0, 38.4))), 1860.36, 1860.5)
    W.take("a", both(so, zone([(13.9, 41.02), (14.1, 41.1), (14.35, 41.13), (14.6, 41.22), (14.9, 41.5), (15.2, 41.9), (15.4, 42.2)], (19, 42.2), (19, 36), (12, 36), (12, 39), (13.6, 40.6))), 1860.66, 1860.82)
    W.take("a", both(I(1860.5, "papal"), I(1861.2, "italy")), 1860.72, 1860.82)
    return W


V = tlkit.view
V_IT, V_N, V_S = V(6.4, 36.4, 18.8, 47.2), V(6.6, 43.6, 13.2, 47.0), V(11.4, 36.4, 18.8, 44.0)
B = "battle"
TUR, ROM, NAP, VEN = ("capital", 7.69, 45.07, "Turin"), ("capital", 12.5, 41.9, "Rome"), ("capital", 14.27, 40.85, "Naples"), ("city", 12.33, 45.44, "Venice")
STOPS = [
    stop(1859.1, "Italy is seven states, and Austria rules the north-east. Count Cavour, the minister of little Sardinia, wants a united Italy. He makes a secret deal with France, and waits for a war.", V_IT,
         [TUR, ROM, NAP, VEN, ("flag", 9.1, 40.1, "sardinia-1848"), ("flag", 16.3, 40.6, "two-sicilies-1816")]),
    stop(1859.48, "In April 1859 Austria attacks. France's army comes by train. On 24 June, at Solferino, some 300,000 men fight. A Swiss, Henry Dunant, sees the wounded left to die, and starts the Red Cross.", V_N,
         [(B, 10.57, 45.37, "Solferino"), ("city", 8.88, 45.46, "Magenta"), TUR, ("city", 9.19, 45.46, "Milan")]),
    stop(1860.25, "Austria gives up Lombardy. In Tuscany, Modena, Parma and Bologna the people chase out their rulers, and vote to join Sardinia. France is paid with Savoy and Nice.", V_N,
         [TUR, ("city", 11.26, 43.77, "Florence"), ("city", 9.19, 45.46, "Milan"), ("city", 7.27, 43.71, "Nice")]),
    stop(1860.4, "On 11 May 1860 Giuseppe Garibaldi lands at Marsala, in Sicily, with about 1,000 volunteers in red shirts. The island rises to join him, and in three weeks he has Palermo.", V(11.4, 36.2, 17.4, 41.4),
         [(B, 12.44, 37.8, "Marsala"), ("city", 13.36, 38.12, "Palermo"), NAP]),
    stop(1860.76, "In September he takes Naples, without a fight; on 1 October he holds the king's army at the river Volturno. Sardinia's army comes south through the Pope's lands to meet him.", V_S,
         [(B, 14.2, 41.12, "Volturno"), (B, 13.55, 43.46, "Castelfidardo"), NAP, ROM]),
    stop(1861.25, "The south votes to join too. On 17 March 1861 there's a Kingdom of Italy, under Sardinia's king. But Venice is still Austria's, and Rome the Pope's.", V_IT,
         [TUR, ROM, VEN, ("flag", 15.9, 40.7, "it-1861")]),
    stop(1866.8, "In 1866 Italy joins Prussia in its war against Austria. It loses on land at Custoza, and at sea at Lissa. But Prussia wins, and Italy is given Venice.", V(8.6, 42.0, 17.0, 47.2),
         [(B, 10.79, 45.38, "Custoza"), (B, 16.1, 43.17, "Lissa"), VEN]),
    stop(1870.73, "In 1870 France's soldiers leave Rome, to fight Prussia. On 20 September Italy's army breaks through the city wall. Rome is the capital, and Italy, for the most part, is one.", V_IT,
         [(B, 12.5, 41.9, "Rome"), ("city", 11.26, 43.77, "Florence"), VEN]),
]
OFF_FRONT |= {"Lissa"}
BRIEFS = """
Seven states
Solferino
The north joins up
Garibaldi's Thousand
Naples
A Kingdom of Italy
Venice
Rome
"""
MOMENTS = [s["y"] for s in STOPS]
GREEN, BLUE, GOLD = "#c4f2d2", "#c3d3f2", "#ffe3a3"
ROUTES = {
    "fr": arrow(BLUE, (7.1, 45.15), (8.2, 45.2), (9.4, 45.4), (10.4, 45.4), at=1859.48, name="The French and Sardinians"),
    "mil": ship(GREEN, (11.6, 40.6), (11.9, 38.9), (12.33, 37.86), at=1860.4, name="Garibaldi"), "pal": arrow(GREEN, (12.6, 37.85), (13.0, 37.95), (13.28, 38.07), at=1860.4),
    "nap": arrow(GREEN, (15.7, 38.1), (16.2, 39.4), (15.2, 40.5), (14.4, 40.85), at=1860.76, name="Garibaldi"), "sar": arrow(GREEN, (12.4, 43.35), (13.4, 42.9), (14.1, 42.2), (14.2, 41.5), at=1860.76),
    "ro": arrow(GREEN, (12.5, 42.9), (12.55, 42.5), (12.52, 42.05), at=1870.73),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.01, tiny=0.01)


def FRONTS():
    k = dict(least=0.3, slim=0.01, tol=0.01)
    return war().fronts([(1859.48, 1859.55)], within=tlkit.box(9.5, 44.9, 11.4, 46.4), **k) + war().fronts([(1860.4, 1860.5), (1860.76, 1860.82)], pairs=("an",), within=tlkit.union(tlkit.box(12.5, 36.9, 14.4, 38.4), tlkit.box(13.5, 40.8, 16.5, 42.4)), **k)
