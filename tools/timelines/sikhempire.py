"""The Sikh Empire, 1799–1849 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Sikh Empire (state 1325; its shape of 1800 stands for 1799), Durrani Empire, Emirate of Afghanistan and British East India
Company. What the source gets wrong is put right in tools/colonies.py.

Facts: English Wikipedia, in my own words: "Sikh Empire" (1799–1849), "Ranjit Singh" (died on 27 June 1839), "Second Anglo-Sikh War" (1848–1849). Most
of its people were Muslims; the border with Britain, along the Sutlej, dates from a treaty of 1809.
"""
import functools

import shapely

import tlkit
from colonies import A
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop
from timelines.durraniempire import PESHAWAR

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
    # (Ladakh was its own until 1834, and Peshawar the Afghans'; Baluchistan was never the company's; Kashmir's prince, from 1846, was under it)
    ladakh, peshawar = tlkit.union(A("IND", "Ladakh"), A("PAK", "Northern_Areas")), PESHAWAR()
    madras = tlkit.union(shapely.Point(80.2, 13.05).buffer(0.5), shapely.Point(72.95, 19.05).buffer(0.25))  # (and Bombay, its own since 1668)
    cis = tlkit.polygonal(s(1822, 143).intersection(tlkit.box(74.3, 28.9, 77.6, 31.3)))  # (the chiefs south of the Sutlej, under its protection from 1809)
    kashmir = tlkit.union(tlkit.polygonal(s(1842, 1325).intersection(tlkit.union(A("IND", "Jammu_and_Kashmir+Ladakh"), A("PAK", "Azad_Kashmir+Northern_Areas")))))
    BAL = tlkit.union(A("PAK", "Baluchistan"), tlkit.box(61, 24.5, 66.6, 25.7))  # (with its coast as the coarse land has it)
    s19, LKA = cut(s(1822, 1325), peshawar), tlkit.country("LKA").buffer(0.2)  # (Ceylon was the Crown's from 1802, not the Company's)
    return cells([
        (1799, {"sikh": s(1802, 1325), "afghan": cut(s(1802, 335), s(1802, 1325), ladakh), "company": tlkit.union(cut(s(1802, 143), s(1802, 1325)), madras)}),
        (1809, {"sikh": s(1810, 1325), "afghan": cut(s(1810, 335), s(1810, 1325), ladakh), "company": cut(tlkit.union(s(1810, 143), madras, cis), LKA, s(1810, 1325), s(1810, 335))}),
        (1819, {"sikh": s19, "afghan": tlkit.union(cut(s(1822, 335), s19, ladakh), peshawar), "company": cut(s(1822, 143), LKA, s19, s(1822, 335))}),
        (1834, {"sikh": s(1835, 1325), "afghan": cut(s(1835, 376), s(1835, 1325)), "company": cut(s(1835, 143), LKA, s(1835, 1325), s(1835, 376))}),
        (1839, {"sikh": s(1842, 1325), "afghan": cut(s(1842, 334), s(1842, 1325)), "company": cut(s(1842, 143), LKA, s(1842, 1325), s(1842, 334))}),
        # (Britain's: the land between the Beas and the Sutlej, and over Kashmir's new prince, which Cliopatria leaves blank)
        (1846, {"sikh": s(1847, 1325), "afghan": cut(s(1847, 376), s(1847, 1325)), "company": cut(tlkit.union(s(1847, 143), s(1842, 1325)), LKA, s(1847, 1325), s(1847, 376), BAL)}),
        (1849, {"company": cut(tlkit.union(s(1850, 143), kashmir), LKA, s(1850, 376), BAL), "afghan": s(1850, 376)}),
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
