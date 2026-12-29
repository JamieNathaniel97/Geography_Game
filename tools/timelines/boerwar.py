"""The Second Boer War, 1899–1902 (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines.

Shapes: the South Africa story's, for 1899. The front lines, and the country where Boer commandos still fought in 1901, are by hand, approximate.

Facts: English Wikipedia, in my own words, read 2026-12-29: "Second Boer War" (11 October 1899 to 31 May 1902), "Black Week" (10 to 17 December 1899), "Siege of Ladysmith", "Siege of Kimberley", "Siege of Mafeking", "Battle of Paardeberg" (4,000 Boers surrendered), "Second Boer War concentration camps" (more than 100,000 Boers and more than
100,000 Black Africans held; 18,000 to 26,000 or more Boers died, most of them children; at least 14,000 Black Africans by the records, probably over 20,000), "Treaty of Vereeniging", "Union of South Africa" (1910).
"""
import functools

import shapely

import tlkit
from warstory import War, arrow, both, c, cut, soft, spans, spot, stop, told, zone

TITLE = "The Boer War, 1899–1902"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "boer-second"
MIN, MAX = 1899, 1903
CREDIT = "Borders: the app's world map (Natural Earth), Cliopatria (CC BY 4.0) and by hand; front lines by hand, approximate. Flags: Wikimedia Commons."
NOTE = "Borders and front lines are approximate."
OFF_FRONT = set()

W = War(a={"n": "The British Empire", "by": "the British", "short": "British Empire", "col": "#c0564c", "note": "The Cape Colony, Natal and Bechuanaland, with soldiers from Britain, Canada, Australia, New Zealand and India. Tens of thousands of Black Africans worked for its army, and many carried arms."},
        b={"n": "The Boer republics", "by": "the Boers", "short": "Boer republics", "col": "#d19a4a", "note": "The South African Republic (the Transvaal) and the Orange Free State. The Boers were white farmers whose forebears came mostly from the Netherlands."},
        others={"g": {"n": "German South West Africa", "col": "#7d7f8c"}, "s": {"n": "Swaziland", "col": "#8a7fb8"}})
HOLDERS = W.HOLDERS
P = shapely.Polygon

NAT99 = [(29.0, -28.8), (29.45, -28.78), (29.85, -28.72), (30.25, -28.65), (30.45, -28.4), (30.5, -28.0), (30.4, -27.5)]
CAPE99 = [(25.55, -24.6), (25.2, -25.2), (25.1, -25.9), (24.8, -26.8), (24.3, -27.6), (23.9, -28.3), (24.1, -28.9), (24.6, -29.02), (24.7, -29.5), (24.7, -30.2), (24.95, -30.75), (25.6, -30.95), (26.1, -31.25), (26.6, -31.25), (27.0, -30.95), (27.5, -30.6), (27.3, -30.2)]
MAR00 = [(24.4, -28.0), (24.9, -28.4), (25.6, -28.75), (26.3, -28.9), (26.65, -29.1), (26.75, -29.5), (27.0, -30.0), (27.5, -30.5)]
JUN00 = [(25.3, -25.4), (26.2, -25.8), (27.3, -25.8), (28.1, -25.5), (28.5, -25.7), (28.45, -26.4), (28.0, -27.0), (27.7, -27.6), (27.6, -28.3), (27.2, -29.0), (27.3, -29.6)]


@functools.cache
def war():
    Y = 1899.8
    br, bo = told("southafrica", Y, "britain"), told("southafrica", Y, "ofs", "zar")
    W.home("a", br)
    W.home("b", bo, None, 1902.415)
    W.home("a", bo, 1902.415)
    W.other("g", told("southafrica", Y, "germany"))
    W.other("s", told("southafrica", Y, "swazi"))
    U = tlkit.union
    natal = zone(NAT99, (29.0, -27.0), smooth=1)
    cape = zone(CAPE99, (29.0, -30.0), (29.0, -24.6))
    pockets = U(spot(24.77, -28.74, 0.22, 0.85), spot(25.64, -25.86, 0.17, 0.85), spot(29.78, -28.55, 0.12, 0.85))
    W.take("b", cut(both(br, U(natal, both(cape, tlkit.box(23, -32, 27.6, -24)))), pockets), 1899.82, 1900.14)
    maf = zone([(25.55, -24.6), (25.2, -25.2), (25.15, -25.9), (25.0, -26.5), (25.2, -26.9)], (26.5, -26.9), (26.5, -24.6))
    W.take("b", cut(both(br, U(maf, both(natal, tlkit.box(29, -28.35, 31, -27)))), pockets), 1900.14, 1900.4)
    W.take("a", both(bo, zone(MAR00, (27.5, -32), (23, -32), (23, -28.0))), 1900.14, 1900.4)
    W.take("a", both(bo, zone(JUN00, (27.6, -31), (23, -31), (23, -25.4))), 1900.4, 1900.8)
    guer = [spot(26.2, -26.0, 0.8, 0.8), spot(29.6, -23.9, 1.1, 0.7), spot(30.1, -26.3, 0.8, 0.9), spot(28.4, -27.7, 0.7, 0.8), spot(25.6, -29.8, 0.5, 0.8)]
    W.take("a", cut(bo, *guer), 1900.8, 1902.415)
    W.take("b", both(br, U(spot(25.3, -31.4, 0.6, 0.7), spot(22.5, -30.6, 0.7, 0.7))), 1901.0, 1902.415)
    return W


V = tlkit.view
V_ALL, V_C, V_NAT = V(17.5, -35.0, 33.2, -21.8), V(23.2, -32.2, 31.4, -24.4), V(28.4, -30.2, 31.6, -27.0)
B = "battle"
PRE, BLO, JOH, CT = ("capital", 28.19, -25.75, "Pretoria"), ("capital", 26.21, -29.12, "Bloemfontein"), ("city", 28.05, -26.2, "Johannesburg"), ("city", 18.42, -33.92, "Cape Town")
STOPS = [
    stop(1899.78, "Two republics of white farmers, the Boers, sit on the world's richest gold, found in 1886. Britain wants to run all of southern Africa, and sends soldiers. In October 1899 the Boers attack first.", V_ALL,
         [PRE, BLO, JOH, CT, ("flag", 27.2, -23.6, "zar"), ("flag", 25.9, -27.6, "ofs")]),
    stop(1899.9, "The Boers shut in three British towns: Ladysmith, Kimberley and Mafeking. They're farmers on horses, but good shots, with new rifles from Germany.", V_C,
         [(B, 29.78, -28.55, "Ladysmith"), (B, 24.77, -28.74, "Kimberley"), (B, 25.64, -25.86, "Mafeking")]),
    stop(1899.96, "In one week of December, “Black Week”, the British attack at Stormberg, Magersfontein and Colenso, and lose all three battles.", V_C,
         [(B, 26.4, -31.25, "Stormberg"), (B, 24.7, -28.98, "Magersfontein"), (B, 29.82, -28.74, "Colenso")]),
    stop(1900.2, "Soldiers come from the whole empire, over 400,000 in the end. In February 1900 Kimberley and Ladysmith are freed, and 4,000 Boers give up at Paardeberg. In March Bloemfontein falls.", V_C,
         [(B, 25.1, -28.98, "Paardeberg"), BLO, ("city", 29.78, -28.55, "Ladysmith"), ("city", 24.77, -28.74, "Kimberley")]),
    stop(1900.45, "On 5 June 1900 the British march into Pretoria. They've taken both capitals, and say that both republics are now British.", V_C,
         [(B, 28.19, -25.75, "Pretoria"), JOH, BLO]),
    stop(1901.3, "But over 20,000 Boers fight on, in small bands on horseback. The British cut the land up with wire and forts, and burn the farms, so that nobody can feed them.", V_ALL,
         [PRE, BLO, CT]),
    stop(1901.8, "The people from the farms are put in camps. Of over 100,000 Boers some 28,000 die, most of them children, of hunger and disease. In camps for Black Africans at least 14,000 die.", V_C,
         [BLO, JOH, ("city", 29.78, -28.55, "Ladysmith")]),
    stop(1902.42, "On 31 May 1902 the Boers give up. In 1910 the four colonies become one country, South Africa, run by its white people. Its Black majority is left out.", V_ALL,
         [("treaty", 28.19, -25.75, "Pretoria"), CT, ("city", 31.03, -29.86, "Durban")]),
]
BRIEFS = """
Gold, and two republics
Three towns shut in
Black Week
The empire sends an army
Pretoria falls
Small bands on horseback
The camps
Peace, for some
"""
MOMENTS = [s["y"] for s in STOPS]
RED, SAND = "#ffc4b8", "#ffe0a8"
ROUTES = {
    "l": arrow(SAND, (30.1, -27.2), (29.95, -27.8), (29.82, -28.4), at=1899.9), "k": arrow(SAND, (26.0, -28.4), (25.5, -28.6), (24.98, -28.72), at=1899.9), "m": arrow(SAND, (26.6, -26.1), (26.2, -26.0), (25.82, -25.89), at=1899.9),
    "s": arrow(RED, (26.6, -31.9), (26.5, -31.6), (26.42, -31.35), at=1899.96), "g": arrow(RED, (24.4, -29.8), (24.5, -29.4), (24.65, -29.07), at=1899.96), "c": arrow(RED, (30.0, -29.3), (29.95, -29.05), (29.85, -28.82), at=1899.96),
    "r": arrow(RED, (24.6, -29.3), (25.1, -29.1), (26.1, -29.1), at=1900.2), "b": arrow(RED, (30.0, -29.2), (29.95, -28.85), (29.82, -28.62), at=1900.2),
    "p": arrow(RED, (26.4, -28.9), (27.2, -27.4), (28.1, -25.88), at=1900.45),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.012, tiny=0.01)


def FRONTS():
    return war().fronts(spans([y for y in MOMENTS if 1899.8 < y < 1900.5], 1900.7), least=0.3, tol=0.01, slim=0.02, within=tlkit.box(22.5, -32, 31.2, -24.8))
