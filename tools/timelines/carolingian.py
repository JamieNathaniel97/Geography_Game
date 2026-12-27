"""The Carolingian Empire, 732–888 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's group of the Carolingians' kingdoms (state 6), with its West Franks (1530), East Franks (353) and Lotharingia (881, here the whole
Middle Kingdom, with Italy) from 850 for the division of 843.

Facts: English Wikipedia, in my own words: "Carolingian Empire", "Battle of Tours", "Charlemagne" (king 768; emperor 25 December 800; died 814 in
Aachen), "Siege of Pavia (773–774)", "Saxon Wars" (Verden, 782: 4,500), "Treaty of Verdun" (843), "Charles the Fat" (deposed 887, died 888).
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Carolingian Empire, 732–888"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["carolingian"]
MIN, MAX = 732, 889
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "frank": {"n": "Kingdom of the Franks (an empire from 800)", "short": "Franks", "col": colour(6), "years": "751–888 under the Carolingians", "cap": "Aachen, from the 790s",
              "note": "The Franks were a Germanic people who had conquered Roman Gaul. The family is named after Charles Martel (Carolus in Latin)."},
    "west": {"n": "West Francia", "short": "West Francia", "col": "#3e6fb0", "years": "from 843", "note": "It grew into France."},
    "middle": {"n": "Middle Francia", "short": "Middle Francia", "col": "#c9a227", "years": "843–855", "note": "Lothair, the eldest brother, had this strip, the title of emperor, Aachen and Rome."},
    "east": {"n": "East Francia", "short": "East Francia", "col": "#a8343a", "years": "from 843", "note": "It grew into Germany."},
    "italy": {"n": "Kingdom of Italy", "short": "Italy", "col": "#4f8a4c", "years": "from 888", "cap": "Pavia", "note": "Berengar of Friuli became its king in 888."},
    "burgundy": {"n": "Burgundy and Provence", "short": "Burgundy", "col": "#d08a2e", "years": "from 879 and 888", "note": "Two kingdoms that split off, later joined into one."},
}


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "balearics adriatic", "own": {"mallorca": [(799, 843, "frank")], "ibiza": [(799, 843, "frank")]}}  # (they asked for Charlemagne's protection in 799: "Balearic Islands")


@functools.cache
def pieces():
    s = lambda *a: tlkit.polygonal(states(*a).intersection(tlkit.box(-12, 35, 32, 60)))  # (Cliopatria has a scrap of Iceland in it)
    f = lambda y: {"frank": s((6, y))}
    return cells([
        (732, f(740)), (751, f(752)), (774, {"frank": tlkit.union(states((6, 774)), tlkit.polygonal(states((6, 780)).intersection(tlkit.box(6, 41, 15, 47))))}),
        (785, f(790)), (800, f(800)), (814, f(814)), (843.6, {"west": states((1530, 850)), "middle": states((881, 850)), "east": states((353, 850))}),
        (885.9, f(885)), (888.1, {"west": s((1530, 888), (73, 888)), "east": s((353, 888)), "italy": states((834, 888)), "burgundy": states((1505, 888), (882, 888))}),
    ], HOLDERS, tol=0.03)


V = tlkit.view
V_ALL = V(-6, 38, 20, 56)
AACHEN, ROME = (6.08, 50.78), (12.5, 41.9)
STOPS = [
    stop(732.8, "Charles Martel, the Frankish king's chief minister, beats an army from Muslim Spain at Tours in 732. His family gains power.", V_ALL,
         [battle("Battle of Tours", "Tours")]),
    stop(751.9, "His son Pepin the Short pushes the king aside in 751 and takes the crown, with the pope's approval.", V_ALL, [("city", 3.32, 49.38, "Soissons")]),
    stop(774.5, "Pepin's son Charlemagne ('Charles the Great') conquers the Lombards of Italy in 774.", V_ALL, [("battle", 9.16, 45.19, "Pavia")]),
    stop(785, "He fights the Saxons for over 30 years to make them Christians, and is said to have had 4,500 killed at Verden in 782.", V_ALL,
         [("battle", 9.23, 52.92, "Verden")]),
    stop(800.99, "The pope crowns Charlemagne emperor in Rome on Christmas Day 800: the first in the west for over 300 years.", V_ALL,
         [("city", *ROME, "Rome"), ("capital", *AACHEN, "Aachen")]),
    stop(814.1, "Charlemagne dies in 814. He had opened schools, and his scribes' clear handwriting is the model for our small letters.", V_ALL, [("capital", *AACHEN, "Aachen")]),
    stop(843.6, "His three grandsons fight over the empire, and divide it at Verdun in 843.", V_ALL, [("treaty", 5.38, 49.16, "Verdun")]),
    stop(885.9, "Charles the Fat inherits all three parts by 884. Vikings besiege Paris in 885, and he pays them to leave.", V_ALL, [("battle", 2.35, 48.86, "Paris")]),
    stop(888.1, "He is overthrown in 887, and dies in 888. The empire breaks up for good, into the beginnings of France, Germany and Italy.", V_ALL,
         [("city", 8.43, 49.99, "Trebur")]),
]
