"""The Akkadian Empire, about 2334–2154 BC (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's Akkadian Empire (state 55), without its bit of Oman (a raid, and doubtful), and the Gutians (521). The first two moments, one city and
then Sumer, are cut from it by hand. Dates: the middle chronology; all of them could be a century out.

Facts: English Wikipedia, in my own words: "Akkadian Empire", "Sargon of Akkad", "Enheduanna", "Naram-Sin of Akkad", "4.2-kiloyear event".
"""
import functools

import shapely

import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Akkadian Empire, about 2334–2154 BC"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["akkad"]
MIN, MAX = -2334, -2110
CREDIT = _CREDIT
NOTE = "Borders and dates are approximate: dates this old could be a century out."

HOLDERS = {
    "akkad": {"n": "Akkadian Empire", "short": "Akkad", "col": colour(55), "years": "about 2334–2154 BC", "cap": "Akkad (never found)",
              "note": "It joined the cities of Sumer with the Akkadian speakers to the north. Later kings looked back to it for 2,000 years."},
    "gutian": {"n": "Gutians", "short": "Gutians", "col": "#8a5fa8", "years": "about 2154–2112 BC", "note": "A people from the Zagros Mountains, in today's Iran."},
    "ur": {"n": "Kingdom of Ur (Third Dynasty)", "short": "Ur", "col": "#4d6fb5", "years": "about 2112–2004 BC", "cap": "Ur"},
}


@functools.cache
def pieces():
    a, big = states((55, -2280)), states((55, -2240))
    city = tlkit.polygonal(a.intersection(shapely.Point(44.4, 33.0).buffer(0.95)))
    sumer = tlkit.polygonal(a.intersection(shapely.LineString([(44.3, 33.2), (46.5, 30.5), (49.0, 30.0)]).buffer(1.3)))
    big = tlkit.polygonal(big.intersection(tlkit.box(34.5, 27.5, 52.0, 40.0)))
    return cells([(-2334, {"akkad": city}), (-2320, {"akkad": sumer}), (-2295, {"akkad": a}), (-2250, {"akkad": big}), (-2190, {"akkad": states((55, -2150))}),
                  (-2154, {"gutian": states((521, -2050))}), (-2112, {"ur": sumer})], HOLDERS, tol=0.04)


V = tlkit.view
V_ALL = V(34, 27, 53, 39.5)
V_IRQ = V(39, 28.5, 50, 37.5)
AKK, UR = (44.3, 33.1), (46.1, 30.96)
STOPS = [
    stop(-2334, "Legend says Sargon was found as a baby in a basket on a river. In about 2334 BC he becomes king. The site of his capital, Akkad, is lost.", V_IRQ,
         [("capital", *AKK, "Akkad (somewhere here)")]),
    stop(-2320, "Sargon defeats the king of Uruk, and rules all the cities of Sumer. Many call this the first empire in the world.", V_IRQ,
         [("capital", *AKK, "Akkad"), ("battle", 45.64, 31.32, "Uruk")]),
    stop(-2295, "His armies march up the Euphrates into Syria. He boasts that 5,400 men eat at his table every day.", V_ALL, [("capital", *AKK, "Akkad")]),
    stop(-2285, "His daughter, Enheduanna, is high priestess of the moon god at Ur. Hymns said to be hers make her the first author known by name.", V_IRQ,
         [("star", *UR, "Ur"), ("capital", *AKK, "Akkad")]),
    stop(-2250, "Sargon's grandson, Naram-Sin, takes the empire to its largest. He crushes a great revolt, and has himself worshipped as a god.", V_ALL,
         [("crown", *AKK, "Akkad")]),
    stop(-2190, "The empire breaks up under later kings. A long drought may have emptied farms and towns in the north.", V_ALL, [("capital", *AKK, "Akkad")]),
    stop(-2154, "In about 2154 BC it is gone. The Gutians, from the mountains, rule part of its land for some decades.", V_ALL,
         [("battle", *AKK, "Akkad")]),
    stop(-2112, "A new kingdom rises at Ur in about 2112 BC. The Akkadian language lives on, written on clay, for 2,000 years.", V_IRQ, [("capital", *UR, "Ur")]),
]
