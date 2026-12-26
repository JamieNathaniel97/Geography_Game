"""The Sikh Empire, 1799–1849 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Sikh Empire (state 1325; its shape of 1800 stands for 1799), Durrani Empire, Emirate of Afghanistan and British East India
Company.

Facts: English Wikipedia, in my own words: "Sikh Empire" (1799–1849), "Ranjit Singh" (died on 27 June 1839), "Second Anglo-Sikh War" (1848–1849). Most
of its people were Muslims; the border with Britain, along the Sutlej, dates from a treaty of 1809.
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Sikh Empire, 1799–1849"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["sikh"]
MIN, MAX = 1799, 1850
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "sikh": {"n": "Sikh Empire", "short": "Sikh Empire", "col": colour(1325), "years": "1799–1849", "cap": "Lahore",
        "note": "Sikhs led it, but most of its people were Muslims, and many Hindus."},
    "afghan": {"n": "Afghans", "short": "Afghans", "col": colour(335), "cap": "Kabul"},
    "company": {"n": "British East India Company", "short": "Britain's company", "col": colour(143), "years": "1757–1858", "cap": "Calcutta"},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    return cells([
        (1799, {"sikh": s(1802, 1325), "afghan": cut(s(1802, 335), s(1802, 1325)), "company": cut(s(1802, 143), s(1802, 1325))}),
        (1809, {"sikh": s(1810, 1325), "afghan": cut(s(1810, 335), s(1810, 1325)), "company": cut(s(1810, 143), s(1810, 1325), s(1810, 335))}),
        (1819, {"sikh": s(1822, 1325), "afghan": cut(s(1822, 335), s(1822, 1325)), "company": cut(s(1822, 143), s(1822, 1325), s(1822, 335))}),
        (1834, {"sikh": s(1835, 1325), "afghan": cut(s(1835, 376), s(1835, 1325)), "company": cut(s(1835, 143), s(1835, 1325), s(1835, 376))}),
        (1839, {"sikh": s(1842, 1325), "afghan": cut(s(1842, 334), s(1842, 1325)), "company": cut(s(1842, 143), s(1842, 1325), s(1842, 334))}),
        # (Britain's: the land between the Beas and the Sutlej, and over Kashmir's new prince, which Cliopatria leaves blank)
        (1846, {"sikh": s(1847, 1325), "afghan": cut(s(1847, 376), s(1847, 1325)), "company": cut(tlkit.union(s(1847, 143), s(1842, 1325)), s(1847, 1325), s(1847, 376))}),
        (1849, {"company": cut(s(1850, 143), s(1850, 376)), "afghan": s(1850, 376)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(65, 26, 82, 37.5)
STOPS = [
    stop(1799, "In 1799 Ranjit Singh, aged 18 and blind in one eye, takes Lahore. Two years later he's maharaja of the Punjab.", V_ALL,
         [("capital", 74.34, 31.55, "Lahore")]),
    stop(1809, "He signs a treaty with Britain in 1809: the river Sutlej is the border. He covers the holiest Sikh temple with gold.", V_ALL,
         [("star", 74.88, 31.62, "Golden Temple")]),
    stop(1819, "He takes Multan in 1818 and Kashmir in 1819. Officers from Napoleon's old army train his soldiers.", V_ALL,
         [("battle", 71.47, 30.2, "Multan"), ("battle", 74.8, 34.08, "Srinagar")]),
    stop(1834, "In 1834 his general Hari Singh Nalwa takes Peshawar, near the Khyber Pass. It was once the Afghan kings' winter capital.", V_ALL,
         [("battle", 71.58, 34.01, "Peshawar")]),
    stop(1839, "Ranjit Singh dies in 1839. By late 1843 the next three rulers are dead too, and a boy of five is maharaja.", V_ALL,
         [("capital", 74.34, 31.55, "Lahore")]),
    stop(1846, "Britain wins a first war in 1846. It takes land, and sells Kashmir to a prince of Jammu. India and Pakistan both claim Kashmir today.", V_ALL,
         [("battle", 75.0, 31.1, "Sobraon"), ("city", 74.86, 32.73, "Jammu")]),
    stop(1849, "After a second war Britain takes the rest in 1849. The maharaja, Duleep Singh, is ten. He has to sign away his land and the Koh-i-Noor.", V_ALL,
         [("battle", 74.1, 32.6, "Gujrat"), ("city", 74.34, 31.55, "Lahore")]),
]
