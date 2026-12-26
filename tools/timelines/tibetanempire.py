"""The Tibetan Empire, 618–842 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Tibetan Empire (state 1464; its first shape, of 623, stands for 618), Tang Dynasty and Tibetans (1465, the lands after 842).

Facts: English Wikipedia, in my own words: "Tibetan Empire", "Songtsen Gampo", "Trisong Detsen" (Chang'an, 763; Samye monastery), "Langdarma". The
treaty with China of 821–823 is carved on a pillar in Lhasa. The king killed in 842 is remembered as an enemy of Buddhism, which some historians
doubt.
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Tibetan Empire, 618–842"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["tibet"]
MIN, MAX = 618, 850
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "tibet": {"n": "Tibetan Empire", "short": "Tibetan Empire", "col": colour(1464), "years": "618–842", "cap": "Lhasa"},
    "tang": {"n": "China: the Tang dynasty", "short": "Tang China", "col": colour(1444), "years": "618–907", "cap": "Chang'an"},
    "after": {"n": "Tibetan lands under local rulers", "short": "Local rulers", "col": colour(1464), "light": True, "years": "after 842"},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    return cells([
        (618, {"tibet": s(624, 1464)}),
        (640, {"tibet": s(640, 1464), "tang": cut(s(640, 1444), s(640, 1464))}),
        (670, {"tibet": s(676, 1464), "tang": cut(s(676, 1444), s(676, 1464))}),
        (763, {"tibet": s(763, 1464), "tang": cut(s(763, 1444), s(763, 1464))}),
        (795, {"tibet": s(796, 1464), "tang": cut(s(796, 1444), s(796, 1464))}),
        (842, {"after": s(852, 1465), "tang": cut(s(852, 1444), s(852, 1465))}),
    ], HOLDERS)


V = tlkit.view
V_T = V(77, 25, 106, 41)
V_ALL = V(70, 20, 118, 46)
STOPS = [
    stop(618, "King Songtsen Gampo unites the valleys and high plains of Tibet, from about 618.", V_T,
         [("capital", 91.12, 29.65, "Lhasa")]),
    stop(640, "He makes Lhasa his capital. By tradition, he has Tibetan written down for the first time, and marries princesses from China and Nepal.", V_ALL,
         [("capital", 91.12, 29.65, "Lhasa"), ("city", 108.95, 34.27, "Chang'an")]),
    stop(670, "In 670 Tibet takes China's towns along the Silk Roads. The two fight over them for more than a century.", V_ALL,
         [("city", 82.95, 41.72, "Kucha")]),
    stop(763, "China is weak after a great revolt. In 763 Tibetan soldiers take its capital, Chang'an, for about two weeks.", V_ALL,
         [("battle", 108.95, 34.27, "Chang'an")]),
    stop(779, "King Trisong Detsen makes Buddhism the religion of the state. In the 770s he builds Tibet's first monastery, Samye.", V_T,
         [("star", 91.5, 29.33, "Samye")]),
    stop(822, "In 821 and 822 Tibet and China swear to keep the peace. The words are carved on a stone pillar, which still stands in Lhasa.", V_ALL,
         [("capital", 91.12, 29.65, "Lhasa")]),
    stop(842, "In 842 the king is murdered, by a Buddhist monk in the best-known version. His heirs fight, and the empire breaks into small states.", V_ALL,
         [("capital", 91.12, 29.65, "Lhasa")]),
]
