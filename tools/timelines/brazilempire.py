"""The Empire of Brazil, 1808–1889 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Empire of Brazil (state 388; its shape of 1823 less Uruguay stands for the colony of 1808), Paraguay and Argentina; Uruguay from
the world map.

Facts: English Wikipedia, in my own words: "Empire of Brazil" (7 September 1822; Pedro I left on 7 April 1831; overthrown on 15 November 1889), "Pedro
II of Brazil", "Slavery in Brazil" (about 5.5 million Africans; ended on 13 May 1888), "Paraguayan War" (Paraguay's losses are debated).
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, cells, states, stop

TITLE = "The Empire of Brazil, 1808–1889"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["brazil-empire"]
MIN, MAX = 1808, 1891
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "portugal": {"n": "Portuguese Brazil", "short": "Portugal", "col": "#7fae6a", "years": "1500–1822", "cap": "Salvador, then Rio de Janeiro"},
    "brazil": {"n": "Empire of Brazil", "short": "Brazil", "col": "#3fa36a", "years": "1822–1889", "cap": "Rio de Janeiro"},
    "paraguay": {"n": "Paraguay", "short": "Paraguay", "col": "#c8606e", "years": "from 1811", "cap": "Asunción"},
    "argentina": {"n": "Argentina", "short": "Argentina", "col": "#7fb2dd", "cap": "Buenos Aires"},
    "uruguay": {"n": "Uruguay", "short": "Uruguay", "col": "#a579c4", "years": "from 1828", "cap": "Montevideo"},
    "republic": {"n": "Republic of Brazil", "short": "Brazil", "col": "#d9a441", "years": "from 1889", "cap": "Rio de Janeiro"},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    URY = tlkit.country('URY')
    # (today's borders, without Acre, which was Bolivia's until 1903; Cliopatria leaves out Corumbá and the south of Mato Grosso)
    BRA = cut(tlkit.country('BRA'), tlkit.admin1('BRA', ['Acre']))
    war = s(1866, 1046)
    return cells([
        (1808, {"portugal": BRA}),
        (1822.7, {"brazil": tlkit.union(BRA, URY)}),
        (1831, {"brazil": BRA, "uruguay": URY}),
        (1850, {"brazil": BRA, "uruguay": URY}),
        (1865, {"brazil": cut(BRA, war), "uruguay": URY, "paraguay": war, "argentina": cut(s(1866, 77), URY, war)}),
        (1888.4, {"brazil": BRA, "uruguay": URY}),
        (1889.9, {"republic": BRA, "uruguay": URY}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(-75, -36, -33, 6)
V_S = V(-66, -37, -40, -14)
STOPS = [
    stop(1808, "Napoleon invades Portugal, and its royal family flees to Rio in 1808. For 13 years a colony is the centre of the empire.", V_ALL,
         [("capital", -43.2, -22.9, "Rio de Janeiro")]),
    stop(1822.7, "The king goes home, but his son Pedro stays. On 7 September 1822 he declares Brazil free, and becomes its emperor.", V_ALL,
         [("star", -46.61, -23.59, "Ipiranga"), ("capital", -43.2, -22.9, "Rio de Janeiro")]),
    stop(1831, "Uruguay breaks away in 1828. In 1831 Pedro I leaves for Europe. His son, Pedro II, is five.", V_ALL,
         [("city", -56.19, -34.9, "Montevideo")]),
    stop(1850, "Coffee, grown by slaves, makes the empire rich. In all, almost five million Africans are brought to Brazil, until the trade is stopped in 1850.", V_ALL,
         [("city", -43.2, -22.9, "Rio de Janeiro"), ("city", -38.5, -12.97, "Salvador")]),
    stop(1865, "Paraguay fights Brazil, Argentina and Uruguay from 1864 to 1870. It loses much of its land, and most of its men.", V_S,
         [("capital", -57.58, -25.26, "Asunción")]),
    stop(1888.4, "On 13 May 1888 Princess Isabel signs the law that ends slavery. Brazil is the last country in the Americas to do so.", V_ALL,
         [("star", -43.2, -22.9, "Rio de Janeiro")]),
    stop(1889.9, "The landowners are angry, and so is the army. In November 1889 it sends the old emperor away. Brazil is a republic.", V_ALL,
         [("capital", -43.2, -22.9, "Rio de Janeiro")]),
]
