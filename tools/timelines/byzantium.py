"""The Byzantine Empire, 395–1453 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's Eastern Roman Empire (state 362, to 632) and Byzantine Empire (154); after 1204 its Latin Empire, Nicaea, Epirus, Thessaly and
Trebizond, for 1261 Nicaea's land; its Ottoman Empire (1030). Those of 1096, 1099 and after 1308 as tools/medieval.py puts them right.

Facts: English Wikipedia, in my own words: "Byzantine Empire", "Justinian I" (Hagia Sophia 537; the plague of 541), "Battle of Yarmouk" (636), "Siege of
Constantinople (717–718)", "Basil II" (died 1025), "Battle of Manzikert" (1071), "Fourth Crusade" (1204), "Empire of Nicaea" (1261), "Fall of Constantinople", "Demetrios Palaiologos" (the last emperor's brothers kept the Morea until 1460).
"""
import functools

import medieval
import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Byzantine Empire, 395–1453"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["byzantium"]
MIN, MAX = 395, 1454
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "byz": {"n": "Byzantine (Eastern Roman) Empire", "short": "Byzantine Empire", "col": colour(154), "years": "395–1453", "cap": "Constantinople (today's Istanbul)",
            "note": "Its people called themselves Romans, and most spoke Greek. The name 'Byzantine' came later, from the city's old name."},
    "latin": {"n": "Latin Empire", "short": "Latin Empire", "col": "#3e6fb0", "years": "1204–1261", "cap": "Constantinople",
              "note": "Set up by crusaders from western Europe and by Venice."},
    "heirs": {"n": "Nicaea, Epirus, Trebizond and the Morea", "short": "Byzantine heirs", "col": colour(154), "light": True, "years": "from 1204",
              "note": "States of Byzantine nobles. The Morea, in southern Greece, lasted until 1460, and Trebizond, on the Black Sea, until 1461."},
    "ottoman": {"n": "Ottoman Empire", "short": "Ottomans", "col": colour(1030), "years": "about 1299–1922", "cap": "Edirne, then Constantinople from 1453",
                "note": "Muslim Turks from north-west Anatolia. They crossed into Europe in the 1350s."},
}


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "aegean ionian adriatic balearics malta", "byz": [("byz", None, 1204.35), ("byz", 1261.55, None)], "latin": "latin", "epirus": "heirs", "ottoman": "ottoman"}


@functools.cache
def pieces():
    e = lambda y: {"byz": states((362, y))}
    b = lambda y: {"byz": states((154, y))}
    o = lambda y: {"ottoman": medieval.ottoman(y)}
    heirs = lambda y, *nos: {"heirs": states(*[(n, y) for n in nos])}
    late = lambda y, *nos: {"byz": medieval.byzantium(y), **o(y), **heirs(y, *nos)}
    return cells([
        (395, e(476)), (537, e(540)), (555, e(555)), (620, e(620)), (642, b(641)), (717.7, b(720)), (1025, b(1025)), (1071.7, b(1081)), (1096, {"byz": medieval.byzantium(1096)}), (1099, {"byz": medieval.byzantium(1100)}),
        (1204.4, {"latin": states((863, 1206)), "heirs": states((995, 1206), (280, 1206), (394, 1206))}),
        (1261.6, {**b(1279), **heirs(1279, 280, 1456, 394)}), (1308, {**b(1310), **o(1310), **heirs(1310, 280, 1456, 394)}), (1331, late(1331, 280, 1456, 394)), (1355, late(1355, 394)), (1375, late(1378, 394)),
        (1390, late(1390, 394)), (1453.4, {"ottoman": medieval.ottoman(1453.4), "heirs": tlkit.union(medieval.morea(1453.4), states((394, 1453)))}),
    ], HOLDERS, tol=0.04)


V = tlkit.view
V_ALL = V(-6, 24, 46, 48)
V_E = V(12, 28, 48, 47)
CONST = (28.95, 41.01)
STOPS = [
    stop(395.5, "The Roman Empire is divided in 395. The west falls within a century, but the east, ruled from Constantinople, lives on.", V_ALL,
         [("capital", *CONST, "Constantinople")]),
    stop(537.9, "Emperor Justinian sets out to win back the west: North Africa, then Italy. In 537 he opens the great church of Hagia Sophia.", V_ALL,
         [("capital", *CONST, "Hagia Sophia"), ("city", 10.32, 36.85, "Carthage")]),
    stop(555, "The empire at its largest. But plague has struck in 541, killing perhaps a fifth of the people of Constantinople.", V_ALL, [("capital", *CONST, "Constantinople")]),
    stop(620, "Persia conquers Syria and Egypt. Emperor Heraclius strikes back, and wins it all again by 628.", V_E, [("city", 35.23, 31.78, "Jerusalem"), ("capital", *CONST, "Constantinople")]),
    stop(642, "Arab armies beat the exhausted empire at Yarmouk in 636. By 642 Syria and Egypt are lost for good.", V_ALL,
         [battle("Battle of Yarmouk", "Yarmouk"), ("battle", 29.9, 31.2, "Alexandria")]),
    stop(717.7, "Constantinople survives a year-long Arab siege (717–718), with strong walls and 'Greek fire', a burning weapon.", V_ALL,
         [battle("Siege of Constantinople", "Constantinople")]),
    stop(1025, "Under Basil II the empire is strong again: he conquers Bulgaria in 1018, and dies in 1025.", V_ALL, [("capital", *CONST, "Constantinople")]),
    stop(1071.7, "The Seljuk Turks win at Manzikert in 1071, and capture the emperor. In the civil wars that follow, Turks settle in Anatolia.", V_E,
         [battle("Battle of Manzikert", "Manzikert")]),
    stop(1096, "Emperor Alexios asks the pope for soldiers. What comes in 1096 is the First Crusade.", V_E, [("capital", *CONST, "Constantinople")]),
    stop(1204.4, "The Fourth Crusade turns on its Christian allies. In 1204 it loots Constantinople, and the empire breaks into pieces.", V_E,
         [("battle", *CONST, "Constantinople"), ("capital", 29.72, 40.43, "Nicaea")]),
    stop(1261.6, "The Byzantines of Nicaea win Constantinople back in 1261, but their empire is small and poor.", V_E, [("capital", *CONST, "Constantinople")]),
    stop(1390, "Civil wars and plague have weakened it further. By 1390 the Ottomans hold the land all around the city.", V_E, [("capital", *CONST, "Constantinople")]),
    stop(1453.4, "Sultan Mehmed II's cannon break the walls. The city falls on 29 May 1453, and the last emperor dies fighting. His brothers keep southern Greece until 1460.", V_E,
         [battle("Fall of Constantinople", "Constantinople")]),
]
