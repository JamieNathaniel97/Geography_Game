"""The Göktürks, 552–744 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Göktürk Khaganate (state 523), Eastern and Western Göktürks (357, 1533), Rouran Khaganate, Tang Dynasty and Uyghur Khaganate. It
has no shape for the second khaganate (682–744), so the Eastern Göktürks' land of 630 stands for it, lighter.
What the source gets wrong is put right in tools/chinalands.py.

Facts: English Wikipedia, in my own words: "First Turkic Khaganate" (Bumin, 552; "blacksmith slave"; envoys in Constantinople, 568; the split after
581), "Second Turkic Khaganate" (682–744), "Orkhon inscriptions" (the oldest texts in a Turkic language, with the Tonyukuk inscriptions).
"""
import functools

import chinalands
import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Göktürks, 552–744"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["gokturk"]
MIN, MAX = 552, 745
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "turk": {"n": "Göktürk Khaganate", "short": "Göktürks", "col": colour(523), "years": "552–744", "cap": "Ötüken, in the Orkhon valley",
        "note": "The first people known to have called themselves Turks. They began as herders in the mountains of Mongolia."},
    "east": {"n": "Eastern Göktürks", "short": "Eastern Göktürks", "col": colour(357), "years": "603–630"},
    "west": {"n": "Western Göktürks", "short": "Western Göktürks", "col": colour(1533), "years": "603–657", "cap": "Suyab"},
    "second": {"n": "Second Turkic Khaganate", "short": "Second khaganate", "col": colour(523), "light": True, "years": "682–744", "cap": "Ötüken"},
    "tang": {"n": "China: the Tang dynasty", "short": "Tang China", "col": "#c9a24a", "years": "618–907", "cap": "Chang'an"},
    "uyghur": {"n": "Uyghur Khaganate", "short": "Uyghurs", "col": colour(1510), "years": "744–840", "cap": "Ordu-Baliq"},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    return cells([
        (552, {"turk": s(556, 523)}),
        (560, {"turk": s(565, 523)}),
        (581, {"east": s(590, 357), "west": s(590, 1533)}),
        # (not the north of Mongolia, the Xueyantuo's until 646, nor Korea before 660)
        (630, {"tang": cut(chinalands.tang(632), tlkit.country("MNG")), "west": s(635, 1533)}),
        (657, {"tang": cut(chinalands.tang(663), chinalands.korea().buffer(0.15))}),
        (682, {"second": cut(s(631, 357), chinalands.fengzhou()), "tang": cut(chinalands.tang(685), cut(s(631, 357), chinalands.fengzhou()))}),
        (744, {"tang": chinalands.tang(745), "uyghur": s(752, 1510)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(42, 28, 126, 55)
V_E = V(80, 28, 124, 54)
V_W = V(26, 28, 118, 55)
STOPS = [
    stop(552, "The Rouran, lords of the steppe, call the Turks their \"blacksmith slaves\". In 552 Bumin leads them in revolt, and wins.", V_E,
         [("capital", 102.8, 47.4, "Orkhon valley")]),
    stop(560, "Bumin's brother Istämi goes west. With Persia, he destroys the Hephthalite empire, and reaches the edge of Europe.", V_ALL,
         [("city", 66.98, 39.65, "Samarkand")]),
    stop(568, "The Turks control the Silk Roads. In 568 their envoys reach Constantinople, looking for a direct way to sell silk.", V_W,
         [("star", 28.98, 41.01, "Constantinople")]),
    stop(581, "After the khagan dies in 581 his family fights over the throne. The empire splits into an eastern and a western half.", V_ALL,
         [("capital", 102.8, 47.4, "Orkhon valley"), ("capital", 75.2, 42.8, "Suyab")]),
    stop(630, "China's Tang dynasty beats the eastern Turks and captures their khagan in 630.", V_ALL,
         [("capital", 108.95, 34.27, "Chang'an")]),
    stop(657, "In 657 it beats the western Turks as well. For a few years it claims land as far as Persia.", V_ALL,
         [("battle", 75.2, 42.8, "Suyab")]),
    stop(682, "In 682 the eastern Turks win their freedom back, and found a second khaganate.", V_ALL,
         [("capital", 102.8, 47.4, "Orkhon valley")]),
    stop(735, "Stones by the Orkhon river praise their leaders, in the oldest long texts in any Turkic language. They warn against China's sweet words and soft silk.", V_E,
         [("star", 102.84, 47.56, "Orkhon stones")]),
    stop(744, "Their subjects rebel, and in 744 the Uyghurs take over. Turkic languages are spoken today from Turkey to Siberia.", V_ALL,
         [("capital", 102.66, 47.43, "Ordu-Baliq")]),
]
