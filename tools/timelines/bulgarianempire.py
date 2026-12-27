"""The Bulgarian Empires, 681–1396 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's First and Second Bulgarian Empires (states 415, 1295), Byzantine Empire (from 1350 as tools/medieval.py puts it right), Latin Empire and
Ottoman Empire.

Facts: English Wikipedia, in my own words: "First Bulgarian Empire" (681; Krum's victory in 811; Christian from 864; Cyrillic at Preslav), "Simeon I
of Bulgaria", "Battle of Kleidion" (1014; the number blinded, about 15,000, may be too high), "Second Bulgarian Empire" (1185–1396; Klokotnitsa,
1230).
"""
import functools

import medieval
import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Bulgarian Empires, 681–1396"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["bulgaria-empire"]
MIN, MAX = 681, 1397
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "bulgaria": {"n": "Bulgarian Empire", "short": "Bulgaria", "col": colour(415), "years": "681–1018 and 1185–1396", "cap": "Pliska, Preslav, Ohrid, Tarnovo",
        "note": "The Bulgars were horsemen from the steppe. They mixed with the Slavs who lived here, and took on their language."},
    "byzantium": {"n": "Byzantine Empire", "short": "Byzantium", "col": colour(154), "cap": "Constantinople"},
    "latin": {"n": "Latin Empire", "short": "Latin Empire", "col": colour(863), "years": "1204–1261", "cap": "Constantinople",
        "note": "Set up by crusaders who had taken Constantinople."},
    "ottoman": {"n": "Ottoman Empire", "short": "Ottomans", "col": colour(1030), "years": "1299–1922", "cap": "Bursa, then Edirne"},
}


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "aegean ionian adriatic malta", "byz": [("byzantium", None, 1204.35), ("byzantium", 1261.55, 1396)], "latin": "latin", "ottoman": "ottoman"}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    return cells([
        (681, {"bulgaria": s(684, 415), "byzantium": s(684, 154)}),
        (811, {"bulgaria": s(811, 415), "byzantium": s(811, 154)}),
        (864, {"bulgaria": s(870, 415), "byzantium": s(870, 154)}),
        (917, {"bulgaria": s(928, 415), "byzantium": s(928, 154)}),
        (1014, {"bulgaria": s(1012, 415), "byzantium": s(1012, 154)}),
        (1018, {"byzantium": s(1025, 154)}),
        (1186, {"bulgaria": s(1190, 1295), "byzantium": s(1190, 154)}),
        (1230, {"bulgaria": s(1238, 1295), "latin": s(1238, 863)}),
        (1350, {"bulgaria": s(1350, 1295), "byzantium": medieval.byzantium(1350), "ottoman": medieval.ottoman(1350)}),
        (1396, {"ottoman": medieval.ottoman(1396), "byzantium": medieval.byzantium(1396)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(16.5, 37, 31.5, 48.5)
STOPS = [
    stop(681, "The Bulgars cross the Danube, and beat Byzantium. In 681 it has to accept their new state, and pays them every year.", V_ALL,
         [("capital", 27.13, 43.39, "Pliska")]),
    stop(811, "The Byzantine emperor burns Pliska in 811. On his way home Khan Krum's army traps and kills him in a mountain pass.", V_ALL,
         [("battle", 26.57, 42.93, "Varbitsa Pass")]),
    stop(864, "Prince Boris becomes a Christian in 864. Soon scholars at Preslav create the Cyrillic alphabet, now used from Bulgaria to Siberia.", V_ALL,
         [("star", 26.81, 43.16, "Preslav")]),
    stop(917, "Simeon crushes a Byzantine army in 917, and calls himself emperor: tsar. Bulgaria now reaches from the Black Sea to the Adriatic.", V_ALL,
         [("battle", 27.63, 42.63, "Achelous"), ("capital", 26.81, 43.16, "Preslav")]),
    stop(1014, "The emperor Basil II beats Tsar Samuel in 1014. He is said to have had thousands of prisoners blinded and sent home.", V_ALL,
         [("battle", 23.0, 41.36, "Kleidion"), ("capital", 20.8, 41.12, "Ohrid")]),
    stop(1018, "By 1018 Byzantium rules all of Bulgaria. It does so for 167 years.", V_ALL,
         [("city", 20.8, 41.12, "Ohrid")]),
    stop(1186, "Two brothers, Asen and Peter, start a revolt over new taxes in 1185. A second empire begins, at Tarnovo.", V_ALL,
         [("capital", 25.63, 43.08, "Tarnovo")]),
    stop(1230, "Ivan Asen II wins at Klokotnitsa in 1230, and rules most of the Balkans.", V_ALL,
         [("battle", 25.5, 41.99, "Klokotnitsa")]),
    stop(1350, "Mongol raids, revolts and quarrels weaken it. Its rulers split what's left.", V_ALL,
         [("capital", 25.63, 43.08, "Tarnovo")]),
    stop(1396, "The Ottomans take Tarnovo in 1393 and the last strong town, Vidin, in 1396. They rule Bulgaria for almost 500 years.", V_ALL,
         [("battle", 25.63, 43.08, "Tarnovo"), ("battle", 22.88, 43.99, "Vidin")]),
]
