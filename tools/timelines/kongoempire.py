"""The Kingdom of Kongo, about 1390–1914 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's Kongo (state 757: one outline for 1440 to 1669); its middle, around the capital, for 1390, and Luanda's strip, are drawn by hand.
From 1885 Portugal's, France's and Leopold's colonies are whole (tools/colonies.py).

Facts: English Wikipedia, in my own words: "Kingdom of Kongo", "Afonso I of Kongo" (the letters of 1526), "Battle of Mbwila" (29 October 1665), "Beatriz Kimpa Vita".
"""
import functools

import shapely

import tlkit
from colonies import held
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Kingdom of Kongo, about 1390–1914"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["kongo"]
MIN, MAX = 1390, 1915
CREDIT = _CREDIT
NOTE = "Kongo's borders are approximate, and changed more than the map shows."

HOLDERS = {
    "kongo": {"n": "Kingdom of Kongo", "short": "Kongo", "col": colour(757), "years": "about 1390–1914", "cap": "Mbanza Kongo (São Salvador)",
              "note": "A kingdom of the Kongo people, Christian from 1491. The Congo River and two countries are named after it."},
    "portugal": {"n": "Portuguese Angola", "short": "Portugal", "col": "#3d8a5a", "years": "1576–1975", "cap": "Luanda"},
    "belgium": {"n": "Congo Free State (King Leopold II), then Belgian Congo", "short": "Belgian Congo", "col": "#b9973a", "years": "1885–1960"},
    "france": {"n": "French Congo", "short": "France", "col": "#4d6fb5", "years": "1880s–1960"},
}


@functools.cache
def pieces():
    k = states((757, 1550))
    core = tlkit.polygonal(k.intersection(shapely.Point(14.3, -6.2).buffer(1.1)))
    luanda = tlkit.polygonal(shapely.LineString([(13.2, -9.0), (14.6, -9.4)]).buffer(0.4).intersection(tlkit.country("AGO")).difference(k))
    parts = lambda y: {h: tlkit.polygonal(held(h, y).intersection(tlkit.union(*map(tlkit.country, c)))) for h, c in (("portugal", ("AGO",)), ("belgium", ("COD",)), ("france", ("COG", "GAB")))}
    return cells([(1390, {"kongo": core}), (1483, {"kongo": k}), (1576, {"kongo": k, "portugal": luanda}), (1885.15, parts(1885.2)), (1891.4, parts(1905)), (1911.9, parts(1914.5))], HOLDERS, tol=0.03)


V = tlkit.view
V_ALL = V(10.5, -10.5, 19, -2.5)
MBA, LUA = (14.25, -6.27), (13.23, -8.84)
STOPS = [
    stop(1390, "Two peoples south of the Congo River are joined by a marriage. In about 1390 Kongo begins, with its capital at Mbanza Kongo.", V_ALL,
         [("capital", *MBA, "Mbanza Kongo")]),
    stop(1483.5, "Portuguese ships reach the mouth of the Congo in 1483. They find a strong kingdom, with a capital as large as a Portuguese town.", V_ALL,
         [("ship", 10.9, -6.2, "Portuguese ships"), ("capital", *MBA, "Mbanza Kongo")]),
    stop(1491.5, "The king is baptised in 1491, and takes a Portuguese name, João. Under his son Afonso, Kongo becomes a Christian kingdom.", V_ALL,
         [("crown", *MBA, "Mbanza Kongo")]),
    stop(1526.5, "Kongo sells captives to the Portuguese. But in 1526 King Afonso writes to Portugal that traders are seizing even free people.", V_ALL,
         [("capital", *MBA, "Mbanza Kongo"), ("ship", 12.3, -6.05, "Slave ships")]),
    stop(1576.5, "Warriors called the Jaga drive the king out in 1568. Portuguese soldiers help him back. In 1576 Portugal founds Luanda, to the south.", V_ALL,
         [("capital", *MBA, "Mbanza Kongo"), ("city", *LUA, "Luanda")]),
    stop(1665.9, "Kongo goes to war with Portuguese Angola. At Mbwila, on 29 October 1665, King António is killed, and his army is beaten.", V_ALL,
         [("battle", 15.7, -8.0, "Mbwila"), ("city", *LUA, "Luanda")]),
    stop(1678.5, "Rival families fight over the throne for decades. The capital is destroyed in 1678. Many captives are sold into slavery in the Americas.", V_ALL,
         [("battle", *MBA, "Mbanza Kongo")]),
    stop(1706.6, "Kimpa Vita, a young prophet, says Jesus came from Kongo, and calls for an end to the wars. In 1706 she is burnt as a heretic.", V_ALL,
         [("star", *MBA, "Mbanza Kongo")]),
    stop(1885.2, "In Berlin, European powers share out central Africa. Kongo's lands go to Portugal, France, and Leopold II, king of the Belgians.", V_ALL,
         [("city", *MBA, "Mbanza Kongo")]),
    stop(1914.5, "After a revolt, Portugal ends the title of king in 1914. Millions of Kongo people live in Angola and the two Congos today.", V_ALL,
         [("city", *MBA, "Mbanza Kongo")]),
]
