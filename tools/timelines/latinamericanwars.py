"""The wars of independence of Latin America, 1808–1826 (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines, year by year.

Shapes: the Spanish and Portuguese empires as in the Americas story, cut along today's borders of the countries that came of them; where a part of a country changed hands by itself, by hand. Approximate: neither side held all the land inside its lines, and much of it was Native peoples' own.

Facts: English Wikipedia, in my own words, read 2026-12-29: "Spanish American wars of independence", "Mexican War of Independence" (16 September 1810 to 27 September 1821), "Pablo Morillo" (60 ships and 10,000 men, 1815), "Argentine Declaration of Independence" (9 July 1816), "Crossing of the Andes" (21 days, January and February 1817), "Battle of Chacabuco", "Battle of Maipú",
"Battle of Boyacá" (7 August 1819), "Battle of Carabobo" (24 June 1821), "Battle of Pichincha" (24 May 1822), "Independence of Brazil" (7 September 1822), "Battle of Ayacucho" (9 December 1824), "Haitian Revolution".
"""
import functools

import shapely

import tlkit
from warstory import War, arrow, both, c, cut, ship, soft, spans, stop, told

TITLE = "Latin America's wars of independence, 1808–1826"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "latin-american-independence"
MIN, MAX = 1808, 1827
CREDIT = "Borders: the app's world map (Natural Earth), Cliopatria (CC BY 4.0) and by hand; approximate. Flags: Wikimedia Commons."
NOTE = "Borders and front lines are approximate."
OFF_FRONT = {"Ayacucho", "Cartagena", "Chacabuco", "Carabobo", "Pichincha", "Boyacá"}

W = War(a={"n": "Independent, or risen against Spain or Portugal", "by": "the independence armies", "short": "Independent, or risen", "col": "#4c9a6a", "taken": False, "note": "“Patriots”, they called themselves: most of their leaders were creoles, born in America of Spanish families. Their soldiers were plainsmen, townspeople, Native people and freed slaves."},
        b={"n": "Spanish Empire", "short": "Spanish", "col": "#d9b15c", "taken": False, "note": "Most of the royalists, who fought for the king, were Americans too."},
        others={"p": {"n": "Portuguese Empire", "short": "Portuguese", "col": "#c0564c", "note": "In 1808 Portugal's royal family fled from Napoleon to Rio de Janeiro, and ruled its empire from there."},
                "u": {"n": "Free since before 1808", "col": "#4a78c8", "note": "The United States broke away from Britain in 1776. Haiti's enslaved people rose in 1791, beat three empires, and made it a free country in 1804."}})
HOLDERS = W.HOLDERS
P = shapely.Polygon
HID = P([(-104.6, 20.0), (-104.0, 21.5), (-102.0, 22.6), (-100.4, 22.2), (-99.6, 20.6), (-99.8, 19.4), (-101.5, 18.9), (-103.4, 19.2)])
GUERR = P([(-101.4, 17.2), (-101.2, 18.3), (-99.9, 18.6), (-98.8, 18.1), (-97.6, 17.5), (-97.9, 16.2), (-99.6, 16.4)])
CHI17 = P([(-76, -26), (-68, -26), (-68, -36.0), (-71.2, -36.5), (-74.5, -37.0)])
GUAY = P([(-81.8, -3.5), (-79.7, -3.4), (-79.1, -2.2), (-79.3, -1.0), (-79.3, 0.4), (-80.0, 1.2), (-81.8, 0.5)])
PASTO = P([(-79.6, 1.0), (-78.4, 2.1), (-77.2, 2.4), (-76.5, 1.7), (-76.3, 0.2), (-79.6, 0.2)])
AMAZON = P([(-74.6, 1.4), (-77.0, -2), (-77.4, -6), (-75, -10), (-70, -13), (-66, -14), (-58, -14), (-58, 2.4), (-67, 2.4)])
LLANOS = P([(-71.6, 7.2), (-69.4, 7.6), (-67.2, 8.0), (-65.0, 8.3), (-62.5, 9.0), (-60.6, 9.2), (-59.5, 6.5), (-59.0, 0.8), (-66.6, 0.4), (-67.5, 5.8), (-69.6, 5.6), (-72.2, 5.0)])
COL19 = P([(-76.3, 3.0), (-76.7, 5.5), (-75.7, 7.8), (-74.0, 8.6), (-72.3, 7.8), (-71.6, 7.2), (-72.2, 5.0), (-69.6, 5.6), (-66.8, 6.2), (-66.8, 0.5), (-70, -4.5), (-74.5, 0.0)])
PERU21 = P([(-81.6, -3.2), (-78.3, -3.0), (-77.2, -6.2), (-76.3, -9.0), (-75.6, -11.2), (-76.0, -13.2), (-76.6, -14.2), (-79, -13), (-82, -6)])


@functools.cache
def war():
    U = tlkit.union
    sp, po, us = told("americas", 1810, "spain"), told("americas", 1812, "portugal"), told("americas", 1804.5, "free")
    every = U(both(sp, tlkit.box(-126, -56, -34, 50)), po)
    sp = cut(tlkit.polygonal(every.buffer(0.15, join_style="mitre").buffer(-0.15, join_style="mitre")), po, us)  # (the hairlines between the pieces closed)
    C = lambda *k: both(sp, c(*k).buffer(0.12))
    ar = told("americas", 1817, "free")
    ar = tlkit.union(both(ar, tlkit.box(-75, -50, -53, -21)), both(sp, c("ARG").buffer(0.15)).intersection(tlkit.box(-58.5, -34, -53, -25)))
    mex, cen, col, ven, ecu, per, bol, par, uru, pan = both(sp, tlkit.box(-126, 14.3, -86.5, 50)), C("GTM", "SLV", "HND", "NIC", "CRI"), C("COL"), C("VEN"), C("ECU"), C("PER"), C("BOL"), C("PRY"), C("URY"), C("PAN")
    florida = both(sp, c("USA"), ).intersection(tlkit.box(-92, 24, -79, 32))
    mex, col = cut(mex, cen, florida.buffer(0.1)), cut(col, pan)
    chi, desert = cut(both(sp, tlkit.box(-76, -44, -68, -27)), ar), both(sp, tlkit.box(-72.5, -28, -66, -17))
    W.home("b", sp)
    W.other("p", po, None, 1822.68)
    W.home("a", po, 1822.68)
    W.other("u", us)
    W.other("u", florida, 1821.54)
    W.other("u", C("DOM"), 1822.1)
    for g, a, b in ((ven, 1810.3, 1812.6), (col, 1810.55, 1816.4), (ar, 1810.4, None), (chi, 1810.71, 1814.77), (both(mex, HID), 1810.7, 1811.1), (both(mex, GUERR), 1811.1, 1821.7), (par, 1811.37, None),
                    (both(chi, CHI17), 1817.11, 1818.27), (cut(chi, tlkit.box(-76, -44, -72.4, -41.3)), 1818.27, None), (both(U(ven, col), LLANOS), 1817.5, None), (both(U(col, ven), COL19), 1819.59, None),
                    (cut(U(ven, col), PASTO), 1821.48, None), (both(per, PERU21), 1821.55, 1824.93), (U(mex, cen), 1821.7, None), (pan, 1821.9, None), (both(ecu, GUAY), 1820.8, None), (uru, 1811.4, 1817.06), (U(ecu, col, ven), 1822.39, None),
                    (U(per, bol, desert), 1824.93, None), (chi, 1826.05, None), (cut(sp, c("CUB", "DOM", "T-630").buffer(0.2)), 1826.05, None)):
        W.take("a", g, a, b)
    W.other("p", uru, 1817.06, 1822.68)
    W.home("a", uru, 1822.68)
    return W


V = tlkit.view
V_ALL, V_SA, V_N, V_MX, V_CH, V_PE = V(-122, -52, -36, 40), V(-83, -46, -44, 13), V(-81.5, -4.5, -58.5, 13.5), V(-113, 11.5, -86, 30.5), V(-76.4, -37.6, -62.4, -28.4), V(-83, -24, -58, 3)
B = "battle"
BUE, LIM, BOG, CAR, SAN, MEX = ("city", -58.38, -34.6, "Buenos Aires"), ("city", -77.04, -12.05, "Lima"), ("city", -74.07, 4.61, "Bogotá"), ("city", -66.9, 10.5, "Caracas"), ("city", -70.65, -33.45, "Santiago"), ("city", -99.13, 19.43, "Mexico City")
STOPS = [
    stop(1808.4, "In 1808 Napoleon takes Spain, and locks up its king. Its empire in America, from California to Chile, is 300 years old. Who should rule it now? In Haiti, people once enslaved already rule themselves.", V_ALL,
         [MEX, LIM, BUE, ("city", -72.34, 18.54, "Haiti")]),
    stop(1810.75, "In 1810 one city after another sends its Spanish governor away: Caracas, Buenos Aires, Bogotá, Santiago. In Mexico a priest, Miguel Hidalgo, calls the poor to rise.", V_ALL,
         [("city", -100.93, 21.16, "Dolores"), CAR, BOG, SAN, BUE]),
    stop(1816.52, "But Napoleon falls, the king is back, and he sends 60 ships and 10,000 men. By 1816 he has almost everything again. Only the far south is free; on 9 July it says so, at Tucumán.", V_ALL,
         [("city", -65.2, -26.83, "Tucumán"), (B, -75.5, 10.4, "Cartagena"), BUE]),
    stop(1817.13, "In January 1817 José de San Martín takes an army over the Andes, over passes some 4,000 m high, in 21 days. At Chacabuco it beats the Spanish, and Chile is soon free.", V_CH,
         [(B, -70.68, -32.98, "Chacabuco"), ("city", -68.85, -32.89, "Mendoza"), SAN]),
    stop(1819.62, "In the north Simón Bolívar does the same. In 1819 he leads his men from the flooded plains over the icy mountains, and wins at Boyacá, on 7 August. Bogotá is his.", V_N,
         [(B, -73.43, 5.45, "Boyacá"), BOG, CAR]),
    stop(1821.49, "On 24 June 1821, at Carabobo, Bolívar frees his own country, Venezuela. He dreams of one great state for the whole north: Colombia.", V_N,
         [(B, -68.15, 10.0, "Carabobo"), CAR, BOG]),
    stop(1821.58, "San Martín sails up the coast to Peru, the heart of Spain's power. On 28 July 1821 he declares it independent, in Lima. But the mountains are still the king's.", V(-84, -37, -60, 1),
         [LIM, ("city", -71.62, -33.05, "Valparaíso")]),
    stop(1821.75, "In Mexico, after eleven years of war, a general of the king's changes sides. On 27 September 1821 he rides into Mexico City. Central America leaves Spain too.", V_MX,
         [MEX, ("city", -90.52, 14.63, "Guatemala")]),
    stop(1822.42, "On 24 May 1822 Bolívar's best general, Antonio José de Sucre, wins high on the slopes of the volcano Pichincha, and frees Quito.", V(-84, -7.5, -69, 6.5),
         [(B, -78.5, -0.2, "Pichincha"), ("city", -79.9, -2.2, "Guayaquil")]),
    stop(1822.7, "Brazil's way is another one. On 7 September 1822 Pedro, the son of the king of Portugal, declares it independent. He becomes its emperor.", V(-74, -35, -34, 6),
         [("city", -46.61, -23.56, "Ipiranga"), ("capital", -43.2, -22.9, "Rio de Janeiro"), ("flag", -52.5, -10.0, "br-1822")]),
    stop(1824.945, "The last great battle is at Ayacucho, in the mountains of Peru, on 9 December 1824. Sucre beats a larger royal army, and takes the viceroy prisoner.", V_PE,
         [(B, -74.2, -13.05, "Ayacucho"), LIM, ("city", -65.26, -19.04, "Sucre")]),
    stop(1826.1, "By 1826 Spain has lost all but Cuba and Puerto Rico. Bolívar's Colombia breaks up by 1831. More than a million people stay enslaved, in Brazil until 1888; Native peoples lose more land.", V_ALL,
         [("city", -82.36, 23.13, "Havana"), BOG, LIM, BUE]),
]
BRIEFS = """
A king locked up
The year of risings
The king strikes back
Over the Andes
Boyacá
Carabobo
San Martín in Lima
Mexico
Pichincha
Brazil's emperor
Ayacucho
A new map
"""
MOMENTS = [s["y"] for s in STOPS]
GREEN, SAND = "#c5ecd0", "#f7e2ad"
ROUTES = {
    "mor": ship(SAND, (-52, 16.5), (-60, 13.5), (-68, 13.0), (-75.2, 10.9), at=1816.52),
    "and": arrow(GREEN, (-68.8, -32.75), (-69.9, -32.35), (-70.6, -32.85), at=1817.13), "boy": arrow(GREEN, (-68.4, 7.6), (-70.9, 6.6), (-72.6, 6.2), (-73.33, 5.55), at=1819.62),
    "car": arrow(GREEN, (-70.0, 8.2), (-69.0, 9.1), (-68.28, 9.85), at=1821.49), "lim": ship(GREEN, (-71.75, -33.0), (-76.2, -23.0), (-77.4, -12.6), at=1821.58),
    "pic": arrow(GREEN, (-79.75, -2.35), (-79.0, -2.0), (-78.6, -0.4), at=1822.42), "aya": arrow(GREEN, (-77.2, -9.8), (-75.6, -12.0), (-74.35, -12.95), at=1824.945),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.03, tiny=0.05)


def FRONTS():
    return war().fronts(spans([y for y in MOMENTS if 1810 < y < 1825], 1825), pairs=("ab",), least=0.8, tol=0.03, slim=0.06, within=lambda t: cut(tlkit.box(-106, -42, -58, 24), AMAZON, *([tlkit.box(-80, -14, -70, 3)] if t > 1822 else []), tlkit.box(-79, 6.6, -77.2, 9), tlkit.box(-72.5, -28.5, -67.3, -17), told("americas", 1812, "portugal").buffer(0.4)))
