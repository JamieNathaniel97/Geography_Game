"""Joseon Korea, 1392–1910 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Joseon and Korean Empire (states 629, 836; its first shape, of 1395, stands for 1392), Ming, Later Jin and Qing Dynasties, and
Japan. What the source gets wrong is put right in tools/chinalands.py.

Facts: English Wikipedia, in my own words: "Joseon" (1392–1897), "Sejong the Great" (the alphabet, finished in 1443 and published in 1446), "Japanese
invasions of Korea (1592–1598)", the Korean Empire (1897) and Japan's annexation of 1910.
"""
import functools

import chinalands
import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop
from timelines import japan

TITLE = "Joseon Korea, 1392–1910"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["joseon"]
MIN, MAX = 1392, 1911
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "joseon": {"n": "Joseon, then the Korean Empire", "short": "Korea", "col": colour(629), "years": "1392–1910", "cap": "Seoul (Hanyang)",
        "note": "One family, the Yi, for 518 years."},
    "ming": {"n": "Ming China", "short": "Ming China", "col": colour(937), "years": "1368–1644", "cap": "Beijing"},
    "qing": {"n": "The Manchus, later Qing China", "short": "Manchus, Qing", "col": colour(1155), "years": "from 1616", "cap": "Shenyang, then Beijing"},
    "japan": {"n": "Japan", "short": "Japan", "col": colour(391), "cap": "Kyoto, then Edo (Tokyo)"},
}


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "amami okinawa", "japan": "japan"}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    KWANTUNG = japan.lands()["kwantung"]  # (Port Arthur and Dalian: leased to Russia only in 1898, to Japan in 1905)
    TIANJIN = tlkit.box(116, 38, 118.5, 40.2)  # (Cliopatria has the foreign garrisons there as Japan's own land)
    return cells([
        (1392, {"joseon": s(1396, 629), "ming": cut(chinalands.ming(1396), s(1396, 629))}),
        (1446, {"joseon": s(1446, 629), "ming": cut(chinalands.ming(1446), s(1446, 629))}),
        (1592, {"joseon": s(1590, 629), "ming": cut(chinalands.ming(1598), s(1590, 629)), "japan": s(1641, 1468)}),
        (1637, {"joseon": s(1641, 629), "ming": cut(chinalands.ming(1641), s(1641, 629), chinalands.manchu(1641)), "japan": s(1641, 1468), "qing": cut(chinalands.manchu(1641), s(1641, 629))}),
        (1800, {"joseon": s(1800, 629), "qing": cut(s(1800, 1155), s(1800, 629)), "japan": s(1800, 1468)}),
        (1876, {"joseon": s(1876, 629), "qing": cut(tlkit.union(s(1876, 1155), chinalands.hexi(), chinalands.hami()), s(1876, 629)), "japan": s(1878, 391)}),
        (1897, {"joseon": s(1900, 836), "qing": cut(tlkit.union(s(1897, 1155), KWANTUNG), s(1900, 836)), "japan": cut(s(1900, 391), TIANJIN)}),
        (1910, {"japan": cut(s(1911, 391), TIANJIN), "qing": tlkit.union(cut(s(1911, 1155), s(1911, 391)), tlkit.polygonal(TIANJIN.intersection(tlkit.country("CHN"))))}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(116, 30, 142, 45)
V_K = V(122, 32.5, 133, 43.5)
STOPS = [
    stop(1392, "General Yi Seong-gye takes the throne in 1392. He calls his country Joseon, and builds a new capital, today's Seoul.", V_ALL,
         [("capital", 126.98, 37.57, "Hanyang (Seoul)")]),
    stop(1446, "King Sejong has an alphabet made that anyone can learn in days. It's published in 1446, and Koreans still use it: Hangul.", V_K,
         [("capital", 126.98, 37.57, "Hanyang")]),
    stop(1592, "Japan invades in 1592, and takes Seoul in 20 days. Admiral Yi Sun-sin beats its fleets, and China sends help.", V_ALL,
         [battle("Battle of Myeongnyang", "Myeongnyang"), ("capital", 126.98, 37.57, "Seoul")]),
    stop(1637, "In 1637 the Manchus make the king kneel to their emperor. Korea then keeps to itself: Europeans call it the hermit kingdom.", V_ALL,
         [("battle", 127.18, 37.48, "Namhansanseong")]),
    stop(1800, "Scholars pass hard exams to become officials. At one time about a third of the people are slaves. The state frees its own in 1801.", V_K,
         [("capital", 126.98, 37.57, "Seoul")]),
    stop(1876, "Japan sends warships, and in 1876 forces Korea to open its ports. China, Japan and Russia all want to control it.", V_ALL,
         [("city", 126.48, 37.75, "Ganghwa")]),
    stop(1897, "Japanese agents murder Queen Min in 1895. In 1897 King Gojong calls himself emperor, to show that Korea is free.", V_ALL,
         [("capital", 126.98, 37.57, "Seoul")]),
    stop(1910, "Japan beats China and Russia, and takes Korea over in 1910. It rules until 1945.", V_ALL,
         [("city", 126.98, 37.57, "Seoul")]),
]
