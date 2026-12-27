"""The Republic of Venice, 697–1797 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Republic of Venice (state 1238), Byzantine Empire and Ottoman Empire, and its Habsburg Monarchy for 1797.
What the source gets wrong is put right in tools/olderlands.py and tools/medieval.py.

Facts: English Wikipedia, in my own words: "Republic of Venice" (the first doge, by tradition in 697; ended in 1797), "Fourth Crusade" (1204), "Battle
of Lepanto" (1571), "Stato da Màr" (Crete lost in 1669), "Fall of the Republic of Venice".
"""
import functools

import medieval
import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop
from olderlands import habsburg

TITLE = "The Republic of Venice, 697–1797"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["venice"]
MIN, MAX = 697, 1798
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "venice": {"n": "Republic of Venice", "short": "Venice", "col": colour(1238), "years": "697–1797", "cap": "Venice",
        "note": "Ruled by a doge, chosen for life, and by councils of rich families."},
    "byzantium": {"n": "Byzantine Empire", "short": "Byzantium", "col": colour(154), "cap": "Constantinople"},
    "ottoman": {"n": "Ottoman Empire", "short": "Ottomans", "col": colour(1030), "years": "1299–1922", "cap": "Constantinople"},
    "austria": {"n": "Austria", "short": "Austria", "col": colour(524), "cap": "Vienna"},
}


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "aegean ionian adriatic lastovo mljet", "byz": [("byzantium", None, 1204.35)], "venice": "venice", "ottoman": "ottoman", "austria": "austria"}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    return cells([
        (697, {"venice": s(706, 1238), "byzantium": s(706, 154)}),
        (1000, {"venice": s(1005, 1238), "byzantium": s(1005, 154)}),
        (1204, {"venice": s(1212, 1238)}),
        (1380, {"venice": s(1387, 1238), "ottoman": medieval.ottoman(1380)}),
        (1489, {"venice": s(1495, 1238), "ottoman": s(1495, 1030)}),
        (1571, {"venice": s(1575, 1238), "ottoman": s(1575, 1030)}),
        (1669, {"venice": s(1675, 1238), "ottoman": s(1675, 1030)}),
        (1797, {"austria": habsburg(1798), "ottoman": s(1798, 1030)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(8, 33.5, 35.5, 47.5)
V_A = V(8.5, 39, 21.5, 47.5)
STOPS = [
    stop(697, "People flee from war to the islands of a lagoon. By tradition, they choose their first leader, or doge, in 697.", V_A,
         [("city", 12.34, 45.44, "The lagoon")]),
    stop(1000, "In about 1000 a Venetian fleet wins the coast of Dalmatia. Its ships bring silk and spices from Constantinople.", V_A,
         [("capital", 12.34, 45.44, "Venice"), ("city", 15.23, 44.12, "Zara (Zadar)")]),
    stop(1204, "Crusaders can't pay for the ships Venice built them. In 1204 they sack Christian Constantinople with it, and Venice takes Crete and other islands.", V_ALL,
         [("battle", 28.98, 41.01, "Constantinople"), ("city", 25.13, 35.34, "Candia")]),
    stop(1380, "In 1380 it beats its great rival, Genoa. By the early 1500s its shipyard, the Arsenal, can finish almost a ship a day.", V_ALL,
         [("battle", 12.28, 45.22, "Chioggia")]),
    stop(1489, "It rules rich land in Italy too, and Cyprus from 1489. But soon Portugal finds its own way to India's spices.", V_ALL,
         [("city", 33.36, 35.17, "Nicosia"), ("capital", 12.34, 45.44, "Venice")]),
    stop(1571, "The Ottomans take Cyprus in 1571. Venice and its allies destroy their fleet at Lepanto that year, but the island stays lost.", V_ALL,
         [battle("Battle of Lepanto", "Lepanto"), ("battle", 33.94, 35.12, "Famagusta")]),
    stop(1669, "Crete falls too, after a siege of 21 years. Venice lives more and more from art, music and the carnival.", V_ALL,
         [("battle", 25.13, 35.34, "Candia")]),
    stop(1797, "In 1797 Napoleon ends 1,100 years of freedom without a battle, and hands the city to Austria.", V_ALL,
         [("star", 12.34, 45.44, "Venice")]),
]
