"""The Oyo Empire, about 1300–1835 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Oyo Empire (state 1032, from 1609); for the years before, a spot round Old Oyo; Sokoto Caliphate.

Facts: English Wikipedia, in my own words: "Oyo Empire" (founded in about 1300 by a rough count; cavalry; Dahomey a tributary in the 1700s; Gaha; Old
Oyo destroyed in 1835). The date Nupe drove the kings out, about 1535, is traditional.
"""
import functools

import shapely

import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Oyo Empire, about 1300–1835"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["oyo"]
MIN, MAX = 1300, 1837
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "oyo": {"n": "Oyo Empire", "short": "Oyo", "col": colour(1032), "years": "about 1300–1835", "cap": "Old Oyo (Oyo-Ile)",
        "note": "A Yoruba kingdom, in today's Nigeria and Benin."},
    "sokoto": {"n": "Sokoto Caliphate", "short": "Sokoto", "col": colour(1338), "years": "1804–1903", "cap": "Sokoto"},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    return cells([
        (1300, {"oyo": shapely.Point(4.3, 8.9).buffer(0.4)}),
        (1610, {"oyo": s(1675, 1032)}),
        (1730, {"oyo": s(1755, 1032)}),
        (1780, {"oyo": s(1780, 1032)}),
        (1817, {"oyo": s(1822, 1032), "sokoto": cut(s(1822, 1338), s(1822, 1032))}),
        (1835, {"sokoto": s(1836, 1338)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(-1, 5, 9.5, 12)
STOPS = [
    stop(1300, "Yoruba tradition says that a prince of the holy city of Ife founds Oyo, perhaps in about 1300.", V_ALL,
         [("capital", 4.3, 8.97, "Old Oyo"), ("star", 4.56, 7.48, "Ife")]),
    stop(1535, "Horsemen from Nupe, across the Niger, drive the kings of Oyo out for decades. They come home with horsemen of their own.", V_ALL,
         [("battle", 4.3, 8.97, "Old Oyo")]),
    stop(1610, "Oyo buys horses from the north, and its cavalry wins the open country to the south-west. The horses can't live long in the forest.", V_ALL,
         [("capital", 4.3, 8.97, "Old Oyo")]),
    stop(1730, "In the 1720s and 1730s it forces the kingdom of Dahomey to pay every year. It sells war captives to European slave ships.", V_ALL,
         [("battle", 1.99, 7.19, "Abomey"), ("city", 2.6, 6.45, "Porto-Novo")]),
    stop(1754, "A council can tell a bad king to die, by sending him parrot's eggs. From 1754 its leader, Gaha, gets rid of four kings that way.", V_ALL,
         [("capital", 4.3, 8.97, "Old Oyo")]),
    stop(1817, "In about 1817 a general at Ilorin rebels, with Muslim help. Dahomey breaks free as well.", V_ALL,
         [("battle", 4.55, 8.5, "Ilorin"), ("city", 1.99, 7.19, "Abomey")]),
    stop(1835, "Old Oyo is left empty in about 1835. Yoruba captives had taken their gods across the ocean: people in Cuba and Brazil still honour them.", V_ALL,
         [("star", 4.3, 8.97, "Old Oyo"), ("city", 3.93, 7.85, "New Oyo")]),
]
