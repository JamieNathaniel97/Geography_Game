"""Hawaii, 1795–1959: the Hawaiian Kingdom (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5) and, at the user's wish
(2026-12-28), how it became a US state: a story on the time machine's map.

Shapes: the islands from the world map (Cliopatria has no shape for the kingdom).

Facts: English Wikipedia, in my own words: "Hawaiian Kingdom" (1795–1893; missionaries from 1820; the constitution forced on the king in 1887),
"Kamehameha I" (Kaua‘i joined by agreement in 1810), "Overthrow of the Hawaiian Kingdom" (17 January 1893; the US Congress's apology of 1993). Native
Hawaiians fell from perhaps 300,000 or more in 1778 to about 40,000 in 1896. "Territory of Hawaii" and "Hawaiian Organic Act" (30 April 1900 to 21 August 1959; citizens of the republic became US
citizens; the president chose the governor; martial law 1941–1944), "Attack on Pearl Harbor" (7 December 1941; 2,403 Americans killed, 68 of them
civilians), "Hawaii Admission Act" (27 June 1959: 94.3% yes, of those who answered the question), "Hawaiian sovereignty movement" (independence
wasn't on the ballot).
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, cells, states, stop

TITLE = "Hawaii, 1795–1959"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["hawaii"]
MIN, MAX = 1795, 1960
CREDIT = "Islands: the app's world map."
NOTE = ""

HOLDERS = {
    "hawaii": {"n": "Hawaiian Kingdom", "short": "Hawaiian Kingdom", "col": "#d9985a", "years": "1795–1893", "cap": "Lahaina, then Honolulu"},
    "kauai": {"n": "Kaua‘i and Ni‘ihau", "short": "Kaua‘i", "col": "#6f9fd8", "years": "to 1810",
        "note": "Under a king of their own, Kaumuali‘i."},
    "britain": {"n": "Held by a British captain", "short": "Britain", "col": "#c98aa8", "years": "February to July 1843"},
    "republic": {"n": "Republic of Hawaii", "short": "Republic", "col": "#b9a27a", "years": "1894–1898", "cap": "Honolulu",
        "note": "Run by the sugar planters and businessmen who had overthrown the queen."},
    "usa": {"n": "United States", "short": "United States", "col": "#6fa37a", "years": "1898–1900", "cap": "Washington, D.C."},
    "terr": {"n": "Territory of Hawaii (United States)", "short": "US territory", "col": "#8fb7a0", "years": "1900–1959", "cap": "Honolulu",
        "note": "Its people were US citizens and elected their own lawmakers, but couldn't vote for president. The president chose their governor."},
    "state": {"n": "Hawaii, a US state", "short": "US state", "col": "#4f8f5f", "years": "since 21 August 1959", "cap": "Honolulu",
        "note": "Independence wasn't a choice on the ballot of 1959. Today some Native Hawaiians want a nation of their own again: within the US, or independent."},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    within = lambda g, *b: tlkit.polygonal(g.intersection(tlkit.box(*b)))
    ALL = within(tlkit.country("USA"), -161, 18, -154, 23)
    KAUAI = within(ALL, -161, 21.7, -159, 23)
    EAST = cut(ALL, tlkit.box(-161, 21.7, -159, 23))
    return cells([
        (1795, {"hawaii": EAST, "kauai": KAUAI}),
        (1810, {"hawaii": ALL}),
        (1843, {"britain": ALL}),
        (1844, {"hawaii": ALL}),
        (1893, {"republic": ALL}),
        (1898, {"usa": ALL}),
        (1900.33, {"terr": ALL}),
        (1959.64, {"state": ALL}),
    ], HOLDERS, tol=0.01, tiny=0.001, clip="50")


V = tlkit.view
V_ALL = V(-160.8, 18.6, -154.5, 22.6)
STOPS = [
    stop(1795, "Kamehameha, a chief of the largest island, has cannon and two British advisers. In 1795 he wins O‘ahu, at the cliffs of Nu‘uanu.", V_ALL,
         [("battle", -157.8, 21.37, "Nu‘uanu")]),
    stop(1810, "Kaua‘i joins by agreement in 1810. For the first time the islands have one king.", V_ALL,
         [("capital", -157.86, 21.31, "Honolulu"), ("city", -159.5, 22.0, "Kaua‘i")]),
    stop(1820, "Missionaries from America arrive in 1820. Soon most Hawaiians can read. But diseases from the ships kill most of the people.", V_ALL,
         [("city", -156.68, 20.87, "Lahaina")]),
    stop(1843, "In 1843 a British captain takes the islands without orders. Britain gives them back in five months, and accepts them as a free country.", V_ALL,
         [("capital", -157.86, 21.31, "Honolulu")]),
    stop(1887, "Sugar makes American planters rich. In 1887 armed men force the king to sign away most of his power, and many voters' rights.", V_ALL,
         [("star", -157.86, 21.31, "Honolulu")]),
    stop(1893, "Queen Lili‘uokalani wants to win the power back. In January 1893 businessmen overthrow her, with US marines on shore.", V_ALL,
         [("star", -157.86, 21.31, "‘Iolani Palace")]),
    stop(1898, "The United States takes the islands in 1898, though over half of the Native Hawaiian adults had signed against it. In 1993 Congress said sorry.", V_ALL,
         [("star", -157.86, 21.31, "Honolulu")]),
    stop(1941.93, "From 1900 Hawaii is a US territory, whose people can't vote for president. On 7 December 1941 Japan attacks Pearl Harbor and kills 2,403 Americans. The US joins the Second World War.", V_ALL,
         [("battle", -157.95, 21.35, "Pearl Harbor")]),
    stop(1959.7, "In June 1959, 94% vote to become a state; the only other choice is to stay a territory. On 21 August Hawaii is the 50th state. Some Native Hawaiians still dispute the vote.", V_ALL,
         [("star", -157.86, 21.31, "Honolulu")]),
]
