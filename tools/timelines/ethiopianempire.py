"""The Ethiopian Empire, 1270–1974 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's Ethiopian Empire (state 402); Ethiopia and Eritrea from the world map from 1936, and Italian Somaliland's provinces, as in Ethiopia's story.
What the source gets wrong is put right in tools/colonies.py.

Facts: English Wikipedia, in my own words: "Ethiopian Empire", "Menelik II", "Second Italo-Ethiopian War", "Haile Selassie", and the sources of Ethiopia's story
(tools/timelines/ethiopia.py) for 1889 on.
"""
import functools

import tlkit
from colonies import held
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop
from timelines import ethiopia as _eth

TITLE = "The Ethiopian Empire, 1270–1974"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["ethiopia"]
MIN, MAX = 1270, 1975
CREDIT = _CREDIT + " Flags: Wikimedia Commons."
NOTE = "Borders are approximate."

HOLDERS = {
    "ethiopia": {"n": "Ethiopian Empire", "short": "Ethiopia", "col": colour(402), "flags": [(1897.8, "et-1897"), (1914, "et-1914")], "years": "1270–1974",
                 "cap": "Moving camps; Gondar from 1636; Addis Ababa from 1886", "note": "Its emperors, mostly Christians, claimed to descend from King Solomon and the Queen of Sheba."},
    "italy": {"n": "Under Italian rule", "short": "Italian rule", "col": "#3e6fb0", "years": "Eritrea 1890–1941, Ethiopia 1936–1941", "cap": "Asmara, Addis Ababa",
              "note": "Ethiopian resistance fighters never stopped fighting the occupation."},
    "eritrea": {"n": "Eritrea, joined to Ethiopia", "short": "Eritrea", "col": colour(402), "light": True, "years": "1952–1974 here", "cap": "Asmara",
                "note": "A federation from 1952, by decision of the United Nations. Haile Selassie ended it in 1962, and Eritreans fought for independence until 1991."},
}


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "dahlak", "italy": "italy", "ethiopia": "eritrea"}


@functools.cache
def pieces():
    e = lambda y: {"ethiopia": states((402, y))}
    eth, eri = tlkit.country("ETH"), tlkit.country("ERI")
    som = tlkit.admin1("SOM", _eth.SOMALIA)
    inner = lambda y: {"ethiopia": tlkit.polygonal(states((402, y)).intersection(eth)), "italy": eri}
    return cells([
        (1270, e(1280)), (1330, e(1340)), (1531.5, e(1545)), (1543, e(1600)), (1769, e(1800)), (1868, e(1885)), (1896.2, {**inner(1896), "italy": held("italy", 1896.2)}), (1908, {"ethiopia": eth, "italy": held("italy", 1908.9)}),
        (1936.4, {"italy": tlkit.union(eth, eri, som)}), (1941.4, {"ethiopia": eth}), (1952.7, {"ethiopia": eth, "eritrea": eri}),
    ], HOLDERS, tol=0.03)


V = tlkit.view
V_ALL = V(32.8, 3.0, 48.2, 18.4)
V_OLD = V(33.6, 6.0, 45.6, 17.6)
ADDIS = (38.75, 9.04)
STOPS = [
    stop(1270.5, "Yekuno Amlak takes the throne in 1270. His family claims descent from King Solomon and the Queen of Sheba.", V_OLD,
         [("city", 39.04, 12.03, "Lalibela"), ("city", 38.72, 14.13, "Axum")]),
    stop(1330, "Amda Seyon (1314–1344) conquers lands to the south and east. Christian Ethiopia now rules many Muslim peoples too.", V_OLD, [("city", 39.04, 12.03, "Lalibela")]),
    stop(1531.5, "Ahmad ibn Ibrahim, of the Muslim state of Adal, conquers most of the empire from 1529. Churches and their treasures are burnt.", V_ALL,
         [("city", 42.12, 9.31, "Harar"), ("battle", 38.72, 14.13, "Axum")]),
    stop(1543.2, "Portugal sends 400 soldiers to help. With the survivors, Emperor Galawdewos defeats and kills Ahmad in 1543.", V_ALL, [("battle", 37.6, 12.3, "Wayna Daga")]),
    stop(1640, "Emperor Fasilides makes Gondar his capital in 1636, and builds castles there. He sends the Catholic missionaries home.", V_OLD, [("capital", 37.47, 12.6, "Gondar")]),
    stop(1769.5, "From about 1769, for almost a century, warlords hold the real power: it is called the 'Era of the Princes'.", V_OLD, [("city", 37.47, 12.6, "Gondar")]),
    stop(1868.3, "Tewodros II had joined the empire together again from 1855. Defeated by a British army in 1868, he kills himself at Magdala.", V_OLD,
         [("battle", 39.28, 11.6, "Magdala")]),
    stop(1896.2, "Italy invades from its colony, Eritrea. In 1896 Emperor Menelik II's army beats it at Adwa, a victory remembered across Africa.", V_ALL,
         [battle("Battle of Adwa", "Adwa"), ("capital", *ADDIS, "Addis Ababa")]),
    stop(1908, "Menelik has also conquered wide lands to the south and east. Treaties fix the borders, and Ethiopia stays independent.", V_ALL, [("capital", *ADDIS, "Addis Ababa")]),
    stop(1936.4, "Fascist Italy attacks in 1935, using poison gas. It takes Addis Ababa in May 1936, and Emperor Haile Selassie flees.", V(32.8, -2.0, 51.6, 18.4),
         [("battle", *ADDIS, "Addis Ababa")]),
    stop(1941.4, "Ethiopian fighters and British troops defeat the Italians. Haile Selassie comes home on 5 May 1941, five years after the city fell.", V_ALL,
         [("capital", *ADDIS, "Addis Ababa")]),
    stop(1962.9, "Eritrea, joined to Ethiopia in 1952, is made an ordinary province in 1962. A long war for its independence has begun.", V_ALL,
         [("city", 38.94, 15.34, "Asmara"), ("capital", *ADDIS, "Addis Ababa")]),
    stop(1974.7, "After a famine that the government tried to hide, soldiers remove Haile Selassie on 12 September 1974. The empire ends.", V_ALL,
         [("capital", *ADDIS, "Addis Ababa")]),
]
