"""The Holy Roman Empire, 962–1806 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's Holy Roman Empire (state 542) to 1250 and its group of the empire's states (22) for 1356 and 1400, without the Teutonic
Order, which wasn't part of the empire. After that Cliopatria leaves out the Habsburgs' and other big members' lands, so the empire of 1500 to 1806 is put
together from today's countries and provinces. Northern Italy, where the emperors kept only a loose claim, is left out from 1500.
What the source gets wrong is put right in tools/olderlands.py.

Facts: English Wikipedia, in my own words: "Holy Roman Empire", "Otto I", "Frederick I, Holy Roman Emperor", "Golden Bull of 1356", "Thirty Years' War"
(4.5 to 8 million dead), "Peace of Westphalia" (1648), "Dissolution of the Holy Roman Empire" (6 August 1806).
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop
from olderlands import austria, tyrol

TITLE = "The Holy Roman Empire, 962–1806"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["hre"]
MIN, MAX = 962, 1807
CREDIT = _CREDIT
NOTE = "Borders are approximate; those after 1500 are drawn from today's provinces."

HOLDERS = {
    "hre": {"n": "Holy Roman Empire", "short": "Holy Roman Empire", "col": colour(542), "years": "962–1806", "cap": "No fixed capital",
            "note": "Hundreds of kingdoms, duchies, bishops' lands and free cities under an elected emperor. Most of its people spoke German."},
    "rhine": {"n": "Confederation of the Rhine", "short": "Napoleon's allies", "col": "#c98f3f", "years": "1806–1813",
              "note": "German states allied to Napoleon's France. Drawn from today's German states, roughly as in July 1806."},
    "austria": {"n": "Austrian Empire", "short": "Austrian Empire", "col": colour(90), "years": "1804–1867", "cap": "Vienna",
                "note": "Emperor Francis II had also made himself emperor of Austria in 1804."},
}


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "rugen dalmatia", "pomerania": "hre", "sweden": [("hre", 1648.8, 1806.6)]}  # (Rügen, with Swedish Pomerania, stayed in the Empire)


@functools.cache
def pieces():
    A, C = tlkit.admin1, tlkit.country
    less = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q).buffer(0.02)))
    order = states((1452, 1356))
    old = lambda y: less(states((22, y)), order, tlkit.box(17.6, 52.5, 30, 62), A("BEL", ["West Flanders"]))
    rhine = tlkit.union(A("DEU", ["Rheinland-Pfalz", "Saarland"]), tlkit.box(5.8, 50.3, 6.8, 51.7))
    core = tlkit.union(C("DEU"), less(C("AUT"), A("AUT", ["Burgenland"])), C("CZE"), C("SVN"), A("POL", ["Lower Silesian", "Opole", "Lubusz", "West Pomeranian"]),
                       A("ITA", ["Bozen", "Trento", "Gorizia", "Trieste"]))
    low = tlkit.union(less(C("BEL"), A("BEL", ["West Flanders"])), C("LUX"))
    alsace, lorraine = A("FRA", ["Bas-Rhin", "Haute-Rhin"]), A("FRA", ["Moselle", "Meurthe-et-Moselle", "Vosges"])
    comte = A("FRA", ["Doubs", "Jura", "Haute-Saône"])
    savoy = tlkit.union(A("FRA", ["Savoie", "Haute-Savoie"]), A("ITA", ["Aoste", "Turin", "Biella", "Vercelli", "Cuneo"]))
    early = tlkit.union(core, low, C("NLD"), C("CHE"), alsace, lorraine, comte, savoy)
    one = lambda g: {"hre": g}
    genoa = A("ITA", ["Genova", "Savona", "Imperia", "La Spezia"])
    return cells([
        (962, one(states((542, 962)))), (1077, one(tlkit.union(tlkit.polygonal(states((542, 1050)).difference(tlkit.box(8.3, 41.2, 9.8, 43.1))), genoa))), (1176, one(tlkit.union(states((542, 1155)), genoa))),
        (1250, one(tlkit.union(states((542, 1250), (698, 1255)), genoa))), (1356, one(tlkit.union(old(1356), genoa))),
        (1521, one(early)), (1648.8, one(tlkit.union(core, low, lorraine, comte, savoy))), (1756, one(tlkit.union(core, low, lorraine, savoy))),
        (1801, one(less(core, rhine))), (1806.6, {"rhine": tlkit.union(A("DEU", ["Bayern", "Baden-Württemberg"]), less(states((495, 1806), (315, 1806), (500, 1806), (1111, 1806)), rhine), tyrol()), "austria": austria(1806)}),
    ], HOLDERS, tol=0.03)


V = tlkit.view
V_ALL = V(0, 40, 22, 56)
ROME, VIENNA = (12.5, 41.9), (16.37, 48.21)
STOPS = [
    stop(962.1, "Otto I, king of the Germans, is crowned emperor by the pope in Rome in 962. He claims to follow Charlemagne and the Caesars.", V_ALL,
         [("city", *ROME, "Rome"), ("city", 11.63, 52.13, "Magdeburg")]),
    stop(1077, "Emperors and popes fight over who chooses bishops. In 1077 Henry IV waits for days in the snow at Canossa for the pope's pardon.", V_ALL,
         [("city", 10.46, 44.58, "Canossa")]),
    stop(1176.4, "Frederick I, called Barbarossa ('red beard'), tries to control Italy's rich cities. They beat him at Legnano in 1176.", V_ALL,
         [("battle", 8.92, 45.6, "Legnano")]),
    stop(1250.9, "Frederick II dies in 1250. For over 20 years no king is accepted by all, and the princes and cities grow stronger.", V_ALL,
         [("city", 8.68, 50.11, "Frankfurt")]),
    stop(1356.9, "The Golden Bull of 1356 fixes who elects the emperor: three archbishops and four princes.", V_ALL,
         [("city", 11.08, 49.45, "Nuremberg"), ("city", 14.42, 50.09, "Prague")]),
    stop(1521.3, "Martin Luther refuses to take back his attack on the Church, before Emperor Charles V at Worms in 1521. Germany splits by religion.", V_ALL,
         [("city", 8.36, 49.63, "Worms"), ("city", 12.65, 51.87, "Wittenberg")]),
    stop(1620.9, "The Thirty Years' War (1618–1648) starts in Prague, between Catholics and Protestants. It kills 4.5 to 8 million people.", V_ALL,
         [battle("Battle of White Mountain", "White Mountain")]),
    stop(1648.8, "The Peace of Westphalia (1648) gives the states more freedom. The Dutch and the Swiss are out for good.", V_ALL,
         [("treaty", 7.63, 51.96, "Münster"), ("capital", *VIENNA, "Vienna")]),
    stop(1756.6, "Austria and Prussia, both members, fight each other. Voltaire writes that it is neither holy, nor Roman, nor an empire.", V_ALL,
         [("capital", *VIENNA, "Vienna"), ("capital", 13.4, 52.52, "Berlin")]),
    stop(1801.2, "France's armies win all the land west of the Rhine. The empire gives it up in 1801.", V_ALL, [("treaty", 6.55, 48.59, "Lunéville")]),
    stop(1806.6, "Napoleon makes many of the German states his allies. Emperor Francis II lays down the crown on 6 August 1806, and the empire ends.", V_ALL,
         [("capital", *VIENNA, "Vienna")]),
]
