"""The Serbian Empire, 1331–1459 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Kingdom of Serbia, Serbian Empire, Moravian Serbia and Serbian Despots (states 806, 1311, 947, 1310), Byzantine, Second Bulgarian
and Ottoman Empires. Its first shape of the empire, of 1352, stands for 1346.

Facts: English Wikipedia, in my own words: "Serbian Empire" (crowned at Skopje on 16 April 1346; from the Danube to the Gulf of Corinth; ended in
1371), "Stefan Dušan" (king 1331–1355; Dušan's Code), "Battle of Kosovo" (15 June 1389, old calendar; both rulers killed). Smederevo fell in 1459.
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Serbian Empire, 1331–1459"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["serbian-empire"]
MIN, MAX = 1331, 1460
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "serbia": {"n": "Serbia", "short": "Serbia", "col": colour(806), "years": "kingdom from 1217, empire 1346–1371", "cap": "Skopje"},
    "lords": {"n": "Serbian lords and princes", "short": "Serbian lords", "col": colour(806), "light": True, "years": "after 1371", "cap": "Kruševac, later Belgrade and Smederevo",
        "note": "Local rulers, who one by one had to accept the sultan."},
    "byzantium": {"n": "Byzantine Empire", "short": "Byzantium", "col": colour(154), "cap": "Constantinople"},
    "bulgaria": {"n": "Bulgaria", "short": "Bulgaria", "col": colour(1295), "years": "1185–1396", "cap": "Tarnovo"},
    "ottoman": {"n": "Ottoman Empire", "short": "Ottomans", "col": colour(1030), "years": "1299–1922", "cap": "Bursa, then Edirne"},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    return cells([
        (1331, {"serbia": s(1331, 806), "byzantium": s(1331, 154), "ottoman": s(1331, 1030), "bulgaria": s(1346, 1295)}),
        (1346, {"serbia": s(1355, 1311), "byzantium": s(1355, 154), "ottoman": s(1355, 1030), "bulgaria": s(1355, 1295)}),
        (1371, {"lords": s(1378, 947), "ottoman": s(1378, 1030), "bulgaria": s(1378, 1295)}),
        (1389, {"lords": s(1390, 947), "ottoman": s(1390, 1030), "bulgaria": s(1390, 1295)}),
        (1402, {"lords": s(1405, 1310), "ottoman": s(1410, 1030)}),
        (1459, {"ottoman": s(1460, 1030)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(17, 36.5, 30, 46.5)
STOPS = [
    stop(1331, "In 1331 Stefan Dušan takes the throne from his own father. He's about 23, and very ambitious.", V_ALL,
         [("city", 21.43, 42.0, "Skopje")]),
    stop(1346, "Byzantium is busy with a civil war, and Dušan takes half its land. In 1346 he's crowned \"Emperor of the Serbs and Greeks\".", V_ALL,
         [("capital", 21.43, 42.0, "Skopje")]),
    stop(1349, "In 1349 he gives his empire one book of laws. It says that even the emperor's own orders have to follow the law.", V_ALL,
         [("capital", 21.43, 42.0, "Skopje")]),
    stop(1371, "Dušan dies in 1355, and his empire falls apart. In 1371 the Ottomans destroy a Serbian army by the river Maritsa.", V_ALL,
         [("battle", 26.2, 41.72, "Maritsa")]),
    stop(1389, "At Kosovo, in 1389, both the Serbian prince Lazar and the sultan are killed. Serbs still tell stories and sing songs about it.", V_ALL,
         [battle("Battle of Kosovo", "Kosovo")]),
    stop(1402, "When Timur beats the Ottomans in 1402, Serbia has another 50 years, between Hungary and the sultan.", V_ALL,
         [("capital", 20.46, 44.82, "Belgrade")]),
    stop(1459, "The Ottomans take the last capital, Smederevo, in 1459. Serbia is not free again until the 1800s.", V_ALL,
         [("battle", 20.93, 44.67, "Smederevo")]),
]
