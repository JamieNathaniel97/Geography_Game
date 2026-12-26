"""The Maratha Empire, 1674–1818 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Maratha Empire (state 913; its first shape, of 1677, stands for 1674, with Shivaji's hills round Raigad added by hand), Mughal
Empire, Durrani Empire, British East India Company and Hyderabad State.

Facts: English Wikipedia, in my own words: "Maratha Empire", "Shivaji" (crowned in 1674), "Third Battle of Panipat" (14 January 1761; one historian
counts at least 100,000 Maratha dead, soldiers and others), "Third Anglo-Maratha War" (1817–1818).
"""
import functools

import shapely

import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Maratha Empire, 1674–1818"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["maratha"]
MIN, MAX = 1674, 1819
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "maratha": {"n": "Maratha Empire", "short": "Marathas", "col": colour(913), "years": "1674–1818", "cap": "Raigad, Satara, then Pune",
        "note": "Later a union of great families, such as Scindia and Holkar, led by a chief minister, the Peshwa."},
    "mughal": {"n": "Mughal Empire", "short": "Mughals", "col": "#c0504a", "years": "1526–1857", "cap": "Delhi"},
    "durrani": {"n": "Durrani Empire", "short": "Afghans", "col": colour(335), "years": "1747–1823", "cap": "Kandahar, then Kabul"},
    "company": {"n": "British East India Company", "short": "Britain's company", "col": colour(143), "years": "1757–1858", "cap": "Calcutta"},
    "nizam": {"n": "Hyderabad", "short": "Hyderabad", "col": "#b9a27a", "years": "1724–1948", "cap": "Hyderabad",
        "note": "Ruled by the Nizam, once a Mughal governor."},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    # Shivaji's own country, the hills and coast round Raigad and Satara, which Cliopatria leaves to the Mughals: drawn by hand, roughly
    SHIVAJI = shapely.Polygon([(72.5, 20.3), (73.4, 20.4), (74.1, 19.9), (74.2, 19.1), (74.7, 18.4), (74.8, 17.4), (74.55, 16.7), (74.7, 16.2), (74.45, 15.65), (74.1, 15.75), (73.6, 15.8), (72.5, 17)])
    return cells([
        (1674, {"maratha": tlkit.union(s(1680, 913), SHIVAJI), "mughal": cut(s(1680, 951), s(1680, 913), SHIVAJI)}),
        (1707, {"maratha": tlkit.union(s(1719, 913), SHIVAJI), "mughal": cut(s(1707, 951), s(1719, 913), SHIVAJI)}),
        (1737, {"maratha": s(1739, 913), "mughal": cut(s(1739, 951), s(1739, 913)), "nizam": cut(s(1739, 569), s(1739, 913))}),
        (1758, {"maratha": s(1759, 913), "mughal": cut(s(1759, 951), s(1759, 913), s(1759, 335)), "nizam": cut(s(1759, 569), s(1759, 913)), "durrani": cut(s(1759, 335), s(1759, 913))}),
        (1761, {"maratha": s(1764, 913), "nizam": cut(s(1764, 569), s(1764, 913)), "durrani": cut(s(1764, 335), s(1764, 913)), "company": cut(s(1764, 143), s(1764, 913))}),
        (1785, {"maratha": s(1785, 913), "nizam": cut(s(1785, 569), s(1785, 913)), "company": cut(s(1785, 143), s(1785, 913)), "durrani": cut(s(1785, 335), s(1785, 913))}),
        (1803, {"maratha": s(1806, 913), "nizam": cut(s(1785, 569), s(1806, 913)), "company": cut(s(1806, 143), s(1806, 913), s(1785, 569))}),
        (1818, {"company": cut(s(1820, 143), s(1785, 569)), "nizam": s(1785, 569)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(66, 7, 93, 36)
V_W = V(70, 13, 84, 25)
STOPS = [
    stop(1674, "From forts in the hills Shivaji fights the sultans and the Mughals. In 1674 he has himself crowned king.", V_W,
         [("capital", 73.45, 18.23, "Raigad")]),
    stop(1707, "The Mughal emperor Aurangzeb spends 25 years fighting the Marathas. In 1707 he dies, worn out, and his empire starts to crumble.", V_ALL,
         [("battle", 75.24, 19.95, "Aurangabad")]),
    stop(1737, "Peshwa Baji Rao's fast horsemen reach the gates of Delhi in 1737. Villages far away have to pay a quarter of their taxes.", V_ALL,
         [("capital", 73.86, 18.52, "Pune"), ("battle", 77.21, 28.61, "Delhi")]),
    stop(1758, "In 1758 their horsemen reach Attock, on the Indus. They're the strongest power in India.", V_ALL,
         [("city", 72.24, 33.77, "Attock"), ("capital", 73.86, 18.52, "Pune")]),
    stop(1761, "An Afghan army destroys theirs at Panipat, in 1761. Perhaps 100,000 Marathas die, many of them not soldiers.", V_ALL,
         [battle("Third Battle of Panipat", "Panipat")]),
    stop(1785, "They recover within ten years. Mahadji Scindia takes Delhi, and protects, and controls, the Mughal emperor.", V_ALL,
         [("city", 78.17, 26.22, "Gwalior"), ("city", 77.21, 28.61, "Delhi")]),
    stop(1803, "The families quarrel, and Britain's company steps in. It wins at Assaye, and takes Delhi, in 1803.", V_ALL,
         [battle("Battle of Assaye", "Assaye"), ("battle", 77.21, 28.61, "Delhi")]),
    stop(1818, "A last war ends in 1818. The Peshwa gives up his throne, and Britain rules most of India.", V_ALL,
         [("battle", 73.86, 18.52, "Pune")]),
]
