"""Rome against Carthage, 264–146 BC: the three Punic Wars (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines, year by year.

Shapes: Rome, Carthage and Numidia from Cliopatria (264, 218, 200 and 149 BC); the lands that Hannibal and the Romans held in each other's countries by hand, approximate.

Facts: English Wikipedia, in my own words, read 2026-12-29: "First Punic War" (264 to 241 BC), "Battle of Mylae" (260 BC), "Corvus (boarding device)", "Battle of the Aegates" (241 BC), "Hannibal's crossing of the Alps" (218 BC; 37 elephants), "Battle of Cannae" (2 August 216 BC), "Siege of Syracuse (213–212 BC)", "Siege of Capua (211 BC)",
"Battle of Ilipa" (206 BC), "Battle of Zama" (202 BC), "Third Punic War", "Siege of Carthage (Third Punic War)" (50,000 prisoners sold). Nearly all that's known comes from Rome's side, above all from Polybius. That Rome sowed Carthage's fields with salt is a modern legend.
"""
import functools

import shapely

import tlkit
from warstory import War, blob, arrow, both, c, clio, cut, ship, soft, spans, spot, stop

TITLE = "Rome against Carthage, 264–146 BC"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "second-punic"
MIN, MAX = -264, -145
CREDIT = "Borders: Cliopatria (CC BY 4.0) and the app's world map; front lines by hand, approximate."
NOTE = "Borders, front lines and Hannibal's way over the Alps are approximate."
OFF_FRONT = {"Mylae", "Aegates Islands", "Ilipa", "Syracuse", "Carthage", "Zama", "Cannae"}

W = War(r={"n": "Rome and its allies", "by": "Rome", "col": "#c0564c", "note": "A republic: two consuls, chosen each year, led its armies. Its allies in Italy gave it half its soldiers, and it could always call up more."},
        c={"n": "Carthage", "by": "Carthage", "col": "#8a63b8", "note": "A rich trading city, founded by Phoenicians from Tyre, in today's Lebanon. The Romans called them Poeni: so these are the Punic Wars."},
        others={"s": {"n": "Syracuse", "col": "#5fa38c", "note": "The richest Greek city of Sicily. Rome's friend from 263 BC, until it changed sides in 214 BC."},
                "n": {"n": "Numidia, on Rome's side", "short": "Numidia, on Rome's side", "col": "#cfa24a", "note": "The land of the Numidians, famous horsemen, under King Masinissa. Their descendants are the Imazighen, or Berbers."}})
HOLDERS = W.HOLDERS
P = blob
SIC61 = P([(13.0, 37.0), (13.2, 37.55), (13.9, 37.75), (14.2, 38.2), (15.9, 38.6), (15.9, 37.5), (15.1, 37.3), (15.0, 36.9), (14.9, 36.3), (14.1, 36.4)])
HAN216 = P([(14.0, 41.35), (15.0, 41.6), (16.1, 41.9), (17.0, 41.3), (18.9, 40.3), (18.5, 39.5), (17.5, 38.5), (16.3, 37.6), (15.4, 38.3), (15.0, 39.8), (14.7, 40.2), (14.75, 40.65), (14.35, 41.0)])
HAN211 = P([(15.6, 40.0), (16.2, 40.7), (16.9, 40.75), (17.7, 40.7), (17.6, 39.9), (17.6, 38.5), (16.3, 37.6), (15.4, 38.2), (15.6, 39.0)])
NEARROME = P([(9.98, 37.45), (9.97, 37.2), (9.93, 37.05), (10.0, 36.92), (10.15, 36.9), (10.3, 36.98), (10.45, 37.1), (10.45, 37.4)])  # (round Utica; not over the lagoon of Bizerte)


@functools.cache
def war():
    U = tlkit.union
    sic = both(c("ITA"), tlkit.box(11.8, 36.5, 15.65, 38.32))
    syr = both(sic, P([(14.6, 36.4), (14.75, 37.15), (15.0, 37.4), (15.5, 37.45), (15.6, 36.4)]))
    ROUND = P([(11.7, 36.3), (15.3, 36.3), (15.6, 37.9), (15.62, 38.22), (15.75, 38.35), (15.2, 38.7), (11.7, 38.6)])  # (Sicily and the sea round it)
    r64 = cut(both(clio(-264, 1256), tlkit.box(6, 37, 19, 46)), ROUND)
    c64 = cut(clio(-264, 166), ROUND)
    W.home("r", r64, None, -240.9)
    W.home("c", U(c64, sic), None, -240.9)
    W.other("s", syr, None, -211.5)
    W.take("r", both(cut(sic, syr), spot(15.5, 38.15, 0.25, 0.8)), -263.7, -261.5)
    W.take("r", both(cut(sic, syr), SIC61), -261.5, -240.9)
    W.home("r", U(r64, cut(sic, syr)), -240.9, -230)
    W.home("c", c64, -240.9, -230)
    r18 = cut(both(clio(-218, 1256), tlkit.box(6, 36, 19, 47)), ROUND)
    W.home("r", U(cut(r18, syr), cut(sic, syr)), -230, -211.5)
    W.home("r", U(r18, sic), -211.5, -150)
    c18 = cut(clio(-218, 166), tlkit.box(3.5, 43.9, 5.8, 45.6))  # (without a patch on Hannibal's road)
    IBERIA = P([(-10, 35.95), (-4.5, 35.95), (-1, 36.9), (4, 37.5), (4, 44), (-10, 44)])
    spain = both(c18, IBERIA)
    W.home("c", c18, -230, -206.5)
    W.home("c", cut(c18, spain), -206.5, -202.5)
    W.home("r", U(both(clio(-200, 1256), IBERIA), spain), -206.5, -150)
    it = both(c("ITA"), tlkit.box(12, 37.8, 19, 44))
    W.take("c", both(cut(it, sic), soft(HAN216, 0.15)), -215.7, -211.9)
    W.take("c", both(cut(it, sic), soft(HAN211, 0.15)), -211.9, -203)
    num = cut(clio(-149, 784), clio(-149, 166))
    W.home("c", clio(-149, 166), -202.5, -146.2)
    W.other("n", num, -202.5)
    W.take("r", both(c("TUN"), soft(NEARROME, 0.05)), -202.5, -201)
    W.take("r", both(c("TUN"), NEARROME), -149.5, -146.2)
    W.home("r", U(cut(both(clio(-149, 1256), P([(-10, 35.95), (-4.5, 35.95), (-1, 36.9), (8, 37.6), (11.5, 36.0), (20, 36), (20, 47), (-10, 47)])), ROUND), sic), -150)
    W.home("r", clio(-149, 166), -146.2)
    return W


V = tlkit.view
V_ALL, V_SIC, V_WEST, V_IT, V_ITS, V_SP, V_AF = V(-6.0, 32.0, 19.0, 46.0), V(11.0, 36.0, 17.0, 40.6), V(-6.0, 36.0, 14.0, 47.0), V(7.0, 38.0, 18.8, 46.0), V(10.8, 36.4, 18.6, 42.6), V(-9.0, 35.8, 4.0, 43.0), V(7.6, 34.6, 18.0, 41.0)
B = "battle"
ROM, CAR, SYR = ("capital", 12.48, 41.89, "Rome"), ("capital", 10.32, 36.85, "Carthage"), ("city", 15.29, 37.06, "Syracuse")
STOPS = [
    stop(-263.6, "Rome is master of Italy. Carthage, a rich trading city in Africa, rules the western sea. In 264 BC both send men to Messina, in Sicily. It's the start of a war of 23 years.", V_ALL,
         [ROM, CAR, ("city", 15.55, 38.19, "Messina")]),
    stop(-259.5, "Rome needs a fleet. It copies a wrecked ship of Carthage's, it's said, and adds a bridge with a spike, to board the enemy. In 260 BC, at Mylae, it wins its first great sea battle.", V_SIC,
         [(B, 15.24, 38.28, "Mylae"), SYR]),
    stop(-240.8, "Both lose hundreds of ships, most of Rome's in storms. In 241 BC, off the Aegates Islands, Rome destroys Carthage's last fleet. Carthage has to leave Sicily, and pay.", V(9.4, 36.0, 18.4, 42.4),
         [(B, 12.2, 37.98, "Aegates Islands"), ROM, CAR]),
    stop(-217.6, "Carthage builds a new empire, in Spain. In 218 BC its general there, Hannibal, not yet 30, sets off for Italy by land: over the Alps, through snow, with an army and 37 elephants.", V_WEST,
         [("city", -0.98, 37.6, "New Carthage"), ROM]),
    stop(-215.4, "In 216 BC, at Cannae, he lets the Romans push in his centre, and closes the ring round them. Some 50,000 of them die in a day, or more. Much of the south goes over to him.", V_IT,
         [(B, 16.13, 41.31, "Cannae"), ROM]),
    stop(-210.5, "Rome raises new armies, and stops fighting him in the open. It takes Syracuse in 212 BC, and Capua in 211. Hannibal rides up to the walls of Rome itself, and has to turn back.", V_ITS,
         [ROM, ("city", 14.21, 41.1, "Capua"), (B, 15.29, 37.06, "Syracuse")]),
    stop(-205.5, "Rome's Publius Scipio, in his twenties, goes for Spain, with its silver, instead. He takes New Carthage in 209 BC, and wins at Ilipa in 206. Now Spain's coast is Rome's.", V_SP,
         [(B, -5.98, 37.52, "Ilipa"), ("city", -0.98, 37.6, "New Carthage")]),
    stop(-201.8, "Then he lands in Africa, and Hannibal is called home. In 202 BC, at Zama, with Numidia's horsemen to help, Scipio beats him. Carthage loses its fleet, and may not go to war unasked.", V_AF,
         [(B, 9.4, 36.2, "Zama"), CAR]),
    stop(-148.7, "Carthage gets rich again, by trade. When it fights Numidia, which keeps taking its land, Rome has its excuse. In 149 BC an army lands, and tells the people to give up their city.", V_AF,
         [CAR, ("city", 10.06, 37.06, "Utica")]),
    stop(-145.7, "They hold out for three years. In 146 BC the Romans get in, fight from house to house for six days, and burn it all down. 50,000 people are sold as slaves. Rome rules the western sea.", V_ALL,
         [(B, 10.32, 36.85, "Carthage"), ROM]),
]
BRIEFS = """
Two powers meet in Sicily
A fleet from nothing
Carthage loses Sicily
Elephants over the Alps
Cannae
Rome won't give in
Scipio in Spain
Zama
An excuse for a war
Carthage destroyed
"""
MOMENTS = [s["y"] for s in STOPS]
PUR, RED = "#dccbf0", "#ffc4b8"
ROUTES = {
    "han": arrow(PUR, (-0.98, 37.6), (-0.8, 38.2), (-0.55, 38.95), (-0.45, 39.5), (-0.1, 40.02), (0.45, 40.75), (1.2, 41.17), (1.95, 41.47), (2.75, 41.97), (2.87, 42.5), (2.95, 43.15), (3.6, 43.55), (4.4, 43.85), (4.78, 44.2), (4.9, 44.95), (5.7, 45.2), (6.35, 45.3), (6.95, 45.17), (7.6, 45.08), land=(), at=-217.6), "can": arrow(PUR, (9.7, 45.0), (10.3, 44.65), (10.75, 44.1), (11.2, 43.8), (11.85, 43.4), (12.15, 43.1), (12.75, 42.8), (13.6, 42.85), (14.1, 42.35), (14.85, 41.8), (15.4, 41.5), (15.95, 41.38), land=(), at=-215.4),
    "rom": arrow(PUR, (15.6, 40.4), (15.0, 40.85), (14.3, 41.1), (13.85, 41.45), (13.2, 41.72), (12.68, 41.88), land=(), at=-210.5), "sci": arrow(RED, (1.2, 41.15), (0.45, 40.75), (-0.1, 40.02), (-0.45, 39.5), (-0.8, 38.4), (-1.1, 37.8), (-2.0, 37.85), (-3.2, 38.0), (-4.75, 37.88), (-5.75, 37.6), land=(), at=-205.5),
    "afr": ship(RED, (12.4, 37.8), (11.4, 37.5), (10.4, 37.2), at=-201.8), "hom": ship(PUR, (17.2, 38.9), (16.4, 36.9), (13.0, 35.9), (10.9, 35.75), at=-201.8), "thi": ship(RED, (12.4, 37.8), (11.4, 37.5), (10.4, 37.2), at=-148.7),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.02, tiny=0.01)


def FRONTS():
    return war().fronts(spans([y for y in MOMENTS if y < -146], -146.2), pairs=("rc",), least=0.3, slim=0.01, within=lambda t: tlkit.box(11.9, 36, 15.7, 38.5) if t < -241 else tlkit.box(13, 37.8, 19, 42.5) if t < -206 else tlkit.box(9, 35, 11.5, 37.5) if t > -203 else shapely.Polygon())
