"""The Sokoto Caliphate, 1804–1903 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Sokoto Caliphate (state 1338; its shape of 1805 stands for 1804) and Bornu Empire.

Facts: English Wikipedia, in my own words: "Sokoto Caliphate" (founded in 1804; more than 30 emirates; between 1 and 2.5 million slaves in 1900, by
one estimate; ended in 1903), "Usman dan Fodio", "Fulani War". The sultan of Sokoto is still a leader of Nigeria's Muslims.
"""
import functools

import shapely

import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Sokoto Caliphate, 1804–1903"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["sokoto"]
MIN, MAX = 1804, 1904
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "sokoto": {"n": "Sokoto Caliphate", "short": "Sokoto", "col": colour(1338), "years": "1804–1903", "cap": "Sokoto (and Gwandu)",
        "note": "Emirs ruled its more than 30 states. The Fulani led it. Most people were Hausa."},
    "bornu": {"n": "Bornu", "short": "Bornu", "col": colour(133), "years": "about 1390–1893", "cap": "Kukawa"},
    "europe": {"n": "Britain, France and Germany", "short": "Colonial rule", "col": "#8fa7c9", "years": "from 1897–1903"},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    return cells([
        (1804, {"sokoto": tlkit.polygonal(s(1807, 1338).intersection(shapely.Point(5.1, 13.1).buffer(1.1))), "bornu": s(1800, 133)}),
        (1808, {"sokoto": s(1812, 1338), "bornu": cut(s(1812, 133), s(1812, 1338))}),
        (1836, {"sokoto": s(1840, 1338), "bornu": cut(s(1840, 133), s(1840, 1338))}),
        (1903, {"europe": s(1900, 1338)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(-1, 5.5, 17, 16)
STOPS = [
    stop(1804, "Usman dan Fodio, a Muslim teacher, says that the Hausa kings are unjust. In 1804 they try to stop him, and he calls a holy war.", V_ALL,
         [("star", 4.6, 13.4, "Gudu")]),
    stop(1808, "By 1808 the Hausa kingdoms have fallen. His son builds a new capital, Sokoto.", V_ALL,
         [("battle", 6.2, 13.4, "Alkalawa"), ("capital", 5.24, 13.06, "Sokoto")]),
    stop(1820, "Dan Fodio and his family write hundreds of books. His daughter Nana Asma'u, a poet, trains women to teach other women.", V_ALL,
         [("capital", 5.24, 13.06, "Sokoto")]),
    stop(1836, "Now it has more than 30 emirates, and it's one of Africa's largest states. Kano's cloth is sold all over the Sahara.", V_ALL,
         [("city", 8.52, 12.0, "Kano"), ("city", 12.48, 9.2, "Yola")]),
    stop(1880, "Enslaved people grow much of its food and cotton. By 1900 they may number more than a million.", V_ALL,
         [("city", 8.52, 12.0, "Kano"), ("city", 7.7, 11.08, "Zaria")]),
    stop(1903, "British troops with machine guns take Kano and Sokoto in 1903. The sultan is killed. His family still leads Nigeria's Muslims today.", V_ALL,
         [("battle", 8.52, 12.0, "Kano"), ("battle", 5.24, 13.06, "Sokoto")]),
]
