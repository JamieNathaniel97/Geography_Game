"""Majapahit, 1293–1527 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Majapahit (state 900; its first shape, of 1294, stands for 1293), Sultanate of Malacca and Demak Sultanate. The islands named in
a court poem of 1365 may have paid tribute or only traded.

Facts: English Wikipedia, in my own words: "Majapahit" (founded in 1293, after the Mongol landing; the end dated from 1478 to 1527), "Gajah Mada" (the
Palapa oath), "Hayam Wuruk" (king 1350–1389).
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "Majapahit, 1293–1527"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["majapahit"]
MIN, MAX = 1293, 1528
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "majapahit": {"n": "Majapahit", "short": "Majapahit", "col": colour(900), "years": "1293–1527", "cap": "Trowulan, in eastern Java",
        "note": "A Hindu and Buddhist empire. The word is the name of a bitter fruit."},
    "malacca": {"n": "Sultanate of Malacca", "short": "Malacca", "col": colour(1388), "years": "about 1400–1511", "cap": "Malacca",
        "note": "A rich Muslim port on the strait between Malaya and Sumatra."},
    "demak": {"n": "Sultanate of Demak", "short": "Demak", "col": colour(271), "years": "about 1475–1554", "cap": "Demak",
        "note": "The first Muslim state on Java."},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    # Java alone at first: the source gives it Sumatra from the start, but the vow of 1336 names Palembang among the places still to win, and Bali was taken in 1343
    JAVA = tlkit.polygonal(s(1296, 900).intersection(tlkit.box(107, -9.5, 116, -5.4)))
    return cells([
        (1293, {"majapahit": JAVA}),
        (1365, {"majapahit": s(1365, 900)}),
        (1405, {"majapahit": s(1410, 900)}),
        (1470, {"majapahit": s(1478, 900), "malacca": s(1478, 1388), "demak": s(1478, 271)}),
        (1527, {"demak": s(1530, 271)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(94, -11.5, 134, 9)
V_J = V(104, -10, 119, -1)
STOPS = [
    stop(1293, "Kublai Khan sends 1,000 ships to punish Java in 1293. Prince Wijaya uses his soldiers to beat a rival, then drives them out.", V_J,
         [("capital", 112.38, -7.56, "Majapahit")]),
    stop(1336, "Chief minister Gajah Mada swears that he won't enjoy spices until the islands are one. The next 20 years are full of conquests.", V_ALL,
         [("capital", 112.38, -7.56, "Majapahit")]),
    stop(1365, "A court poem of 1365 lists some 100 places that look up to King Hayam Wuruk. Some only sent gifts, or traded.", V_ALL,
         [("capital", 112.38, -7.56, "Majapahit"), ("city", 104.75, -2.99, "Palembang")]),
    stop(1405, "Princes fight for the throne from 1404 to 1406. A Chinese fleet under Zheng He comes by, and islands go their own way.", V_ALL,
         [("capital", 112.38, -7.56, "Majapahit"), ("city", 110.4, -6.97, "Semarang")]),
    stop(1470, "Trade moves to Malacca. The ports of Java's north coast become Muslim, and stop obeying.", V_ALL,
         [("city", 102.25, 2.19, "Malacca"), ("city", 110.64, -6.89, "Demak")]),
    stop(1527, "In about 1527 Demak conquers what's left. Hindu nobles are said to have fled to Bali, which is still mostly Hindu.", V_J,
         [("battle", 112.0, -7.82, "Kediri"), ("star", 115.2, -8.5, "Bali")]),
]
