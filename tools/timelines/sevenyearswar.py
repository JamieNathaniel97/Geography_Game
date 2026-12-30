"""The Seven Years' War, 1754–1763, in Europe, North America and India (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines in Europe, year by year.

Shapes: the states of 1754 to 1763 from Cliopatria. In Europe, the land the armies held is by hand, approximate. In North America, most of what France and Britain claimed was the home of Native nations, and is shown as that. In India only Bengal and the trading ports changed hands.

Facts: English Wikipedia, in my own words, read 2026-12-29: "Seven Years' War" (Jumonville Glen, 28 May 1754; Saxony, 29 August 1756; Rossbach, 5 November and Leuthen, 5 December 1757; Quiberon Bay, 20 November 1759; Berlin, October 1760), "Expulsion of the Acadians" (about 11,500 deported, some 5,000 dead), "Battle of Plassey" (23 June 1757),
"Battle of Kunersdorf" (12 August 1759), "Battle of the Plains of Abraham" (13 September 1759), "Siege of Pondicherry (1760–1761)", "Miracle of the House of Brandenburg", "Battle of Havana (1762)", "Battle of Manila (1762)", "Treaty of Paris (1763)" (10 February), "Treaty of Hubertusburg" (15 February), "Royal Proclamation of 1763".
"""
import functools


import tlkit
from empirestory import states
from warstory import War, blob, arrow, both, c, clio, cut, ship, soft, spans, spot, stop, zone

TITLE = "The Seven Years' War, 1754–1763"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "seven-years"
MIN, MAX = 1754, 1764
CREDIT = "Borders: Cliopatria (CC BY 4.0) and the app's world map; front lines by hand, approximate. Flags: Wikimedia Commons."
NOTE = "Borders and front lines are approximate."
OFF_FRONT = {"Fort Necessity", "Plassey", "Quebec", "Quiberon Bay", "Pondicherry", "Havana", "Rossbach", "Manila"}

W = War(b={"n": "Britain, Prussia and their allies", "by": "Britain, Prussia and their allies", "short": "Britain and Prussia", "col": "#4a78c8", "note": "With Hanover, whose ruler was also Britain's king, and, from 1762, Portugal."},
        f={"n": "France, Austria, Russia and their allies", "by": "France, Austria, Russia and their allies", "short": "France, Austria, Russia", "col": "#c0564c", "note": "With Sweden and Saxony, and Spain from 1762. Russia changed sides in 1762."},
        others={"h": {"n": "Smaller German states, most of them against Prussia", "short": "Smaller German states", "col": "#a58a86"},
                "n": {"n": "Native nations", "col": "#b59a5a", "note": "The Haudenosaunee, Shawnee, Lenape, Odawa, Mi'kmaq, Cherokee and many more. Most sided with France, which had fewer settlers and wanted furs, not farms."},
                "i": {"n": "Indian states", "col": "#7f9c6a", "note": "As the Mughal Empire fell apart, its governors, such as the Nawab of Bengal, became kings of their own."},
                "z": {"n": "Russia, once it has made peace", "short": "Russia, at peace", "col": "#8aa0b8"}})
HOLDERS = W.HOLDERS
P = blob
NATIVE = P([(-91.5, 30.5), (-90.8, 34.5), (-89.0, 37.0), (-91.2, 40.5), (-90.8, 43.0), (-92.5, 45.5), (-91.5, 47.5), (-84.5, 48.0), (-80, 48.5), (-74, 49.0), (-68, 50.5), (-64.0, 50.4), (-64.0, 48.8), (-64.2, 47.0), (-65.5, 45.2), (-67.5, 44.0), (-70.5, 43.2), (-73, 43.0), (-76, 40.8), (-79.5, 36), (-83, 31)])
BOH57 = P([(12.8, 50.6), (13.6, 50.2), (14.3, 50.0), (15.2, 50.0), (15.8, 50.3), (16.3, 50.7), (14, 51.2)])
EAST = P([(19.0, 55.6), (19.2, 53.2), (22.0, 53.0), (23.5, 55.8)])
SIL = P([(15.9, 50.6), (16.3, 50.95), (16.9, 50.75), (17.3, 50.2), (17.0, 49.8), (16, 50)])
RUS59 = P([(14.45, 52.6), (14.4, 52.2), (15.3, 51.7), (15.9, 52.0), (16.2, 53.0), (15.2, 52.95)])
WEST = P([(5.7, 51.2), (6.6, 51.95), (8.0, 52.1), (9.0, 51.6), (9.2, 50.6), (8.4, 49.9), (6.5, 50.6)])
DRE = P([(13.3, 50.4), (13.4, 51.05), (13.8, 51.25), (14.4, 51.2), (15.1, 51.1), (14.9, 50.7)])
SIL61 = P([(15.6, 50.6), (16.0, 51.0), (16.7, 51.05), (17.0, 50.5), (17.5, 50.0), (17.0, 49.5), (15.5, 50)])
POM61 = P([(15.4, 54.6), (15.3, 53.8), (16.0, 53.3), (18, 53.5), (18.5, 55)])
BER60 = P([(12.9, 52.75), (12.9, 52.3), (13.6, 52.1), (14.6, 52.0), (16.0, 52.0), (16.2, 53.0), (14.5, 52.95), (13.6, 52.75)])

ISLANDS = {(3.3, 51.3, 4.3, 51.95): None, (8.0, 43.4, 10.25, 44.6): None}  # (Zeeland, of the Dutch Republic, and the coast of the Republic of Genoa: neither in the war)


@functools.cache
def war():
    U = tlkit.union
    E = tlkit.box(-11, 35.5, 45, 66)
    pru, han, gb = both(clio(1756, 797), E), clio(1756, 370), both(clio(1754, 732), E)
    fr, au, ru, se, sax = both(clio(1754, 725), E), clio(1756, 524), both(clio(1756, 1260), E), both(clio(1756, 814), E), both(clio(1756, 1070), tlkit.box(9.5, 50, 15.35, 52.15))  # (Saxony shared its ruler with Poland, and its number)
    au = cut(au, both(c("NLD"), tlkit.box(3.2, 51.1, 4.4, 52)))  # (the Dutch side of the Scheldt)
    sp = both(clio(1754, 812), E)
    sp = cut(sp, cut(tlkit.box(8.5, 43.8, 10.2, 44.6), states((812, 1754))))  # (Parma, without the coast of Genoa)
    hre = cut(both(clio(1756, 543, 291, 308), E), fr)
    col54, col63 = both(clio(1754, 142), tlkit.box(-90, 24, -50, 56)), both(clio(1763, 142), tlkit.box(-90, 24, -50, 56))
    nf = both(clio(1754, 985, 725), tlkit.box(-92, 28, -55, 51))
    nat = cut(both(U(c("USA"), c("CAN")), NATIVE), col54, nf)
    spam, cuba = both(clio(1754, 1357), tlkit.box(-88, 24, -79, 32)), c("CUB")
    ind = both(clio(1756, 972, 971, 913, 569, 164, 776, 1454, 951), tlkit.box(66, 7, 96, 32))
    ben = clio(1756, 972)
    luz = both(c("PHL"), tlkit.box(119, 13, 123, 19))
    W.other("n", nat)
    W.other("i", ind)
    W.home("b", U(pru, han, gb, col54))
    W.home("f", U(fr, au, se, sax, nf))
    W.other("h", hre)
    W.home("f", ru, None, 1762.33)
    W.other("z", ru, 1762.33)
    W.home("b", both(U(c("PRT")), E), 1762.3)
    W.home("f", U(sp, spam, cuba, both(c("PHL"), tlkit.box(116, 4.5, 127, 21))), 1762.0)
    W.home("b", cut(both(col63, tlkit.box(-90, 24, -50, 52)), nat), 1763.11)
    aca = both(clio(1754, 142), tlkit.box(-67, 43, -59, 46.2))
    # India: the ports are small circles, Bengal the Company's in all but name from 1757
    land = tlkit.land()
    W.other("i", both(land, spot(88.35, 22.57, 0.02)), None)
    for x, y in ((80.27, 13.08), (72.85, 19.0)):
        W.home("b", both(land, spot(x, y, 0.45, 0.9)))
    W.home("b", both(land, spot(88.4, 22.55, 0.45, 0.9)), None, 1756.47)
    W.home("f", both(land, spot(79.8, 11.93, 0.45, 0.9)), None, 1761.04)
    W.home("f", both(land, spot(88.35, 22.87, 0.2, 0.9)), None, 1757.2)
    W.take("b", ben, 1757.48)
    W.take("b", both(land, spot(79.8, 11.93, 0.45, 0.9)), 1761.04)
    # Europe
    W.take("b", sax, 1756.68, 1763.13)
    W.take("b", both(au, soft(BOH57, 0.08)), 1757.3, 1757.47)
    W.take("f", both(U(pru, han, hre), soft(WEST, 0.1)), 1757.3, 1763.1)
    W.take("f", both(pru, EAST), 1758.05, 1762.35)
    W.take("f", both(pru, RUS59), 1759.55, 1759.8)
    W.take("f", both(U(sax, pru), DRE), 1759.68, 1762.9)
    W.take("f", both(pru, BER60), 1760.75, 1760.8)
    W.take("f", both(pru, SIL), 1760.4, 1761.75)
    W.take("f", both(pru, SIL61), 1761.75, 1762.75)
    W.take("f", both(pru, POM61), 1761.95, 1762.35)
    # overseas
    W.take("b", both(nf, tlkit.box(-61.6, 45.5, -59.5, 47.2)), 1758.57, 1763.11)
    W.take("b", both(nf, tlkit.box(-72.0, 46.0, -70.0, 47.6)), 1759.7, 1760.69)
    W.take("b", cut(nf, tlkit.box(-92, 28, -86, 34)), 1760.69, 1763.11)
    W.take("b", both(cuba, spot(-82.3, 23.0, 0.9, 0.6)), 1762.62, 1763.11)
    W.take("b", both(luz, spot(121.0, 14.6, 0.7, 0.8)), 1762.76, 1763.11)
    return W


V = tlkit.view
V_AM, V_OH, V_AC, V_EU, V_DE, V_IN = V(-93, 27.5, -54, 51.5), V(-84.5, 35.5, -72.5, 46.0), V(-72.0, 41.4, -57.8, 51.0), V(-6, 43.5, 31, 59.5), V(8.0, 47.6, 22.0, 56.0), V(74.5, 7.8, 93.5, 28.6)
B = "battle"
BER, VIE, PAR, LON = ("capital", 13.4, 52.52, "Berlin"), ("capital", 16.37, 48.21, "Vienna"), ("capital", 2.35, 48.86, "Paris"), ("capital", -0.12, 51.51, "London")
DEL, CAL, MAD = ("city", 77.2, 28.6, "Delhi"), ("city", 88.36, 22.57, "Calcutta"), ("city", 80.27, 13.08, "Madras")
STOPS = [
    stop(1754.5, "It starts in the woods. France and Britain both want the Ohio valley, where Native nations live. In May 1754 men led by George Washington, aged 22, kill a French officer. In July he has to give up.", V_OH,
         [(B, -79.59, 39.81, "Fort Necessity"), ("city", -80.01, 40.44, "Fort Duquesne")]),
    stop(1755.75, "In Acadia the British don't trust the French farmers who live there. From 1755 they put about 11,500 of the 14,000 on ships, and send them away. Some 5,000 die.", V_AC,
         [("city", -64.3, 45.1, "Grand-Pré"), ("city", -59.99, 45.89, "Louisbourg")]),
    stop(1756.7, "In Europe Austria wants Silesia back, which Prussia took in 1740, and has France and Russia for friends. In August 1756 Prussia's king, Frederick II, strikes first, and takes Saxony.", V_EU,
         [BER, VIE, ("city", 13.74, 51.05, "Dresden"), ("flag", -1.6, 53.0, "gb-1707"), ("flag", 17.4, 53.9, "prussia-1750"), ("flag", 2.4, 46.9, "fr-1789"), ("flag", 20.0, 47.2, "habsburg")]),
    stop(1757.49, "In India two trading companies fight too. On 23 June 1757, at Plassey, Britain's, with 3,000 men, beats the 50,000 of the Nawab of Bengal: it has bribed his general. Bengal is now its own.", V_IN,
         [(B, 88.25, 23.8, "Plassey"), CAL, MAD]),
    stop(1757.94, "Late in 1757 Frederick beats a French and German army at Rossbach, and then Austria's, twice the size of his own, at Leuthen, in Silesia.", V_DE,
         [(B, 11.9, 51.26, "Rossbach"), (B, 16.75, 51.15, "Leuthen"), BER]),
    stop(1759.62, "But the Russians have East Prussia. On 12 August 1759, at Kunersdorf, they and the Austrians destroy half his army. He writes that all is lost. Then the two can't agree, and turn back.", V_DE,
         [(B, 14.6, 52.35, "Kunersdorf"), BER, ("city", 20.51, 54.71, "Königsberg")]),
    stop(1759.71, "On 13 September 1759 a British army climbs a cliff by night, and beats the French outside Quebec. Both generals, James Wolfe and the Marquis de Montcalm, are killed. Canada falls in 1760.", V_AC,
         [(B, -71.22, 46.8, "Quebec")]),
    stop(1759.89, "France means to land an army in Britain. On 20 November 1759, in a storm, in Quiberon Bay, Britain's ships chase its fleet onto the rocks. Britain rules the seas.", V(-10, 44.5, 6, 54.5),
         [(B, -3.0, 47.4, "Quiberon Bay"), LON, PAR]),
    stop(1760.77, "In October 1760 Russians and Austrians hold Berlin for a few days. Frederick wins battles, but he's running out of men and money.", V_DE,
         [(B, 13.4, 52.52, "Berlin"), ("city", 13.0, 51.56, "Torgau"), VIE]),
    stop(1761.05, "In India the French port of Pondicherry gives up in January 1761, after months of hunger. The British company has no rival from Europe left there.", V_IN,
         [(B, 79.83, 11.93, "Pondicherry"), MAD, CAL]),
    stop(1762.4, "Prussia is saved by a death. In January 1762 the Empress of Russia dies; the next tsar, Peter III, admires Frederick, and gives everything back.", V_EU,
         [BER, VIE, ("capital", 30.32, 59.0, "St Petersburg")]),
    stop(1762.63, "Spain joins France, and pays for it. In August 1762 Britain takes Havana, and in October Manila, half a world away. Yellow fever kills more of its soldiers than the fighting.", V(-93, 13, -69, 34),
         [(B, -82.36, 23.13, "Havana")]),
    stop(1763.2, "Peace comes in February 1763. France loses Canada, and Prussia keeps Silesia. About a million people are dead. Britain, the winner, is deep in debt, and wants its colonies to help pay.", V_AM,
         [("city", -71.22, 46.8, "Quebec"), ("city", -74.0, 40.71, "New York"), ("city", -90.07, 29.95, "New Orleans")]),
]
BRIEFS = """
Shots in the woods
The Acadians
Frederick strikes first
Plassey
Rossbach and Leuthen
Kunersdorf
Quebec
Quiberon Bay
Berlin for a few days
Pondicherry
A tsar who admires him
Havana and Manila
The Peace of Paris
"""
MOMENTS = [s["y"] for s in STOPS]
BLUE, RED, SAND = "#c3d3f2", "#ffc4b8", "#f7e2ad"
ROUTES = {
    "wa": arrow(BLUE, (-77.4, 38.9), (-78.6, 39.5), (-79.45, 39.78), at=1754.5), "ac": ship(SAND, (-65.2, 44.6), (-67.0, 43.2), (-69.4, 42.2), at=1755.75, name="Acadians sent away"),
    "sa": arrow(BLUE, (13.2, 52.3), (13.3, 51.8), (13.6, 51.2), at=1756.7), "pl": arrow(BLUE, (88.35, 22.7), (88.4, 23.2), (88.28, 23.68), at=1757.49), "le": arrow(BLUE, (12.2, 51.2), (14.3, 51.35), (16.6, 51.18), at=1757.94),
    "ku": arrow(RED, (17.6, 52.8), (16.0, 52.6), (14.75, 52.4), at=1759.62), "qu": ship(BLUE, (-63.6, 49.3), (-67.5, 49.0), (-70.95, 46.95), at=1759.71),
    "qb": ship(BLUE, (-8.4, 47.6), (-5.8, 47.1), (-3.25, 47.32), at=1759.89), "be": arrow(RED, (15.9, 52.75), (14.8, 52.7), (13.6, 52.55), at=1760.77), "be2": arrow(RED, (14.8, 51.2), (14.3, 51.8), (13.55, 52.42), at=1760.77),
    "ha": ship(BLUE, (-72.4, 21.6), (-77.0, 22.9), (-82.1, 23.35), at=1762.63),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.02, tiny=0.01)


def FRONTS():
    return war().fronts(spans([y for y in MOMENTS if 1756.6 < y < 1763], 1763.1), pairs=("bf",), least=0.4, slim=0.025, within=tlkit.box(5, 45, 24, 57))
