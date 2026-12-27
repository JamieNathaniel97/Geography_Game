"""The Durrani Empire, 1747–1823 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Durrani Empire (state 335; a part of its shape of 1757 stands for the first years), Mughal Empire, Maratha Empire, Sikh Empire
and Emirate of Afghanistan. What the source gets wrong is put right in tools/colonies.py.

Facts: English Wikipedia, in my own words: "Durrani Empire" (founded in 1747; the last king in Kabul fell in 1823), "Ahmad Shah Durrani" (Delhi sacked
in 1757; Panipat, 1761), "Ranjit Singh" (Lahore, 1799; the Koh-i-Noor), "Sikh Empire".
"""
import functools

import shapely

import tlkit
from colonies import A
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Durrani Empire, 1747–1823"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["durrani"]
MIN, MAX = 1747, 1830
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "durrani": {"n": "Durrani Empire", "short": "Durrani Empire", "col": colour(335), "years": "1747–1823", "cap": "Kandahar, then Kabul",
        "note": "The start of today's Afghanistan. Ahmad Shah called himself \"pearl of pearls\": durr-i durran."},
    "mughal": {"n": "Mughal Empire", "short": "Mughals", "col": "#c0504a", "years": "1526–1857", "cap": "Delhi"},
    "maratha": {"n": "Maratha Empire", "short": "Marathas", "col": colour(913), "years": "1674–1818", "cap": "Pune"},
    "sikh": {"n": "Sikh Empire", "short": "Sikhs", "col": colour(1325), "years": "1799–1849", "cap": "Lahore"},
    "emirate": {"n": "Emirate of Afghanistan", "short": "Afghan emirate", "col": colour(335), "light": True, "years": "from 1826", "cap": "Kabul",
        "note": "Under Dost Mohammad and his family."},
}


# (never the Durranis': Ladakh, Baltistan and Gilgit, the Sikhs' only from 1834, and the Rajputs' land, which Cliopatria gives them in the 1760s)
NORTH = lambda: tlkit.union(A("IND", "Ladakh"), A("PAK", "Northern_Areas"))
# (Peshawar and the valley round it: held by a brother of Dost Mohammad, who paid the Sikhs tribute, until they took it in 1834)
PESHAWAR = lambda: tlkit.polygonal(A("PAK", "K.P.+F.A.T.A.").intersection(tlkit.box(70.5, 33.3, 72.2, 34.9)))


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    # the first years: the country from Kandahar to Kabul, a rough part of the shape of 1757 (Cliopatria's own is a spot near Kabul)
    START = tlkit.polygonal(s(1758, 335).intersection(shapely.Polygon([(61.8, 31), (62.6, 32.8), (65, 34.1), (67.6, 35.1), (69.6, 35.3), (71, 34.6), (70.2, 33.2), (69.2, 31.8), (67, 30.3), (64.5, 29.7), (62.6, 30)])))
    # (the Punjab, Kashmir and Sind, given up by the Mughal emperor in 1752 and 1757)
    d57 = cut(tlkit.union(s(1758, 335), A("PAK", "Punjab+Sind+F.C.T.+K.P.+F.A.T.A.+Azad_Kashmir"), A("IND", "Punjab+Chandigarh+Jammu_and_Kashmir")), NORTH())
    return cells([
        (1747, {"durrani": START, "mughal": cut(s(1750, 951), START), "maratha": cut(s(1750, 913), s(1750, 951), START)}),
        (1757, {"durrani": d57, "maratha": cut(s(1758, 913), d57), "mughal": cut(s(1758, 951), d57, s(1758, 913))}),
        (1761, {"durrani": cut(s(1764, 335), NORTH(), A("IND", "Rajasthan")), "maratha": cut(s(1764, 913), s(1764, 335))}),
        (1772, {"durrani": cut(s(1780, 335), NORTH()), "maratha": cut(s(1780, 913), s(1780, 335))}),
        (1799, {"durrani": cut(s(1802, 335), s(1802, 1325), NORTH()), "sikh": s(1802, 1325), "maratha": cut(s(1802, 913), s(1802, 335))}),
        (1819, {"durrani": tlkit.union(cut(s(1821, 335), NORTH(), A("PAK", "Punjab"), s(1822, 1325)), PESHAWAR()), "sikh": cut(s(1822, 1325), PESHAWAR())}),
        (1826, {"emirate": tlkit.union(cut(s(1830, 376), s(1830, 1325), NORTH()), PESHAWAR()), "sikh": cut(s(1830, 1325), PESHAWAR())}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(57, 22.5, 81, 40)
STOPS = [
    stop(1747, "Nader Shah of Persia is murdered in 1747. One of his Afghan officers, Ahmad, about 25, is chosen as king at Kandahar.", V_ALL,
         [("capital", 65.71, 31.61, "Kandahar")]),
    stop(1757, "He invades India again and again for its wealth. In 1757 his army robs Delhi, and kills thousands in the towns near it.", V_ALL,
         [("battle", 77.21, 28.61, "Delhi")]),
    stop(1761, "At Panipat, in 1761, he beats the Marathas in one of the biggest battles of the century, then goes home.", V_ALL,
         [battle("Third Battle of Panipat", "Panipat")]),
    stop(1772, "Ahmad Shah dies in 1772. His son Timur moves the capital to Kabul, and leaves more than 20 sons, who fight for the throne.", V_ALL,
         [("capital", 69.17, 34.53, "Kabul")]),
    stop(1799, "The Punjab slips away. In 1799 Ranjit Singh, a Sikh leader, takes Lahore.", V_ALL,
         [("battle", 74.34, 31.55, "Lahore")]),
    stop(1819, "Brothers blind and depose each other. The Sikhs take Kashmir in 1819, and the great diamond Koh-i-Noor before that.", V_ALL,
         [("battle", 74.8, 34.08, "Srinagar")]),
    stop(1826, "Kabul's last Durrani king falls in 1823. In 1826 Dost Mohammad, of a rival family, takes the city. Roughly today's borders come after two wars with Britain.", V_ALL,
         [("capital", 69.17, 34.53, "Kabul")]),
]
