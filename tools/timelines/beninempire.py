"""The Kingdom of Benin, about 1200–1897 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria has no Kingdom of Benin. They're drawn from today's Nigerian states (Natural Earth): Edo, and the parts of Delta, Ondo, Ekiti and
Lagos that Benin ruled or took tribute from at its height. A guess, and said to be one.

Facts: English Wikipedia, in my own words: "Kingdom of Benin", "Ewuare", "Benin Moat", "Benin Expedition of 1897" (the party of January, the city taken on
18 February, the palace burnt on the 21st), "Benin Bronzes" (returns).
"""
import functools

import shapely

import tlkit
from empirestory import CREDIT as _CREDIT, cells, stop

TITLE = "The Kingdom of Benin, about 1200–1897"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["benin"]
MIN, MAX = 1200, 2024
CREDIT = _CREDIT
NOTE = "Nobody drew Benin's borders at the time: the shapes are a guess."

HOLDERS = {
    "benin": {"n": "Kingdom of Benin", "short": "Benin", "col": "#b5562f", "years": "about 1200–1897", "cap": "Benin City (Edo)",
              "note": "The kingdom of the Edo people, in today's Nigeria. The country called Benin, further west, took its name from the bay in 1975."},
    "britain": {"n": "British protectorate, then colony (Nigeria)", "short": "Britain", "col": "#b0506f", "years": "1897–1960"},
    "nigeria": {"n": "Edo State, Nigeria", "short": "Edo State", "col": "#4f8a4c", "years": "today"},
}


@functools.cache
def pieces():
    S = lambda *n: tlkit.admin1("NGA", list(n), grow=0.03)
    near = lambda g, r: tlkit.polygonal(g.intersection(shapely.Point(5.62, 6.34).buffer(r)))
    edo, delta, ondo = S("Edo"), S("Delta"), S("Ondo")
    city = tlkit.polygonal(shapely.Point(5.62, 6.34).buffer(0.3))
    early = near(tlkit.union(edo, delta, ondo), 0.7)
    middle = near(tlkit.union(edo, delta, ondo), 1.15)
    height = tlkit.union(middle, delta, ondo, S("Ekiti", "Lagos"), tlkit.polygonal(S("Ogun").intersection(tlkit.box(2.7, 6.3, 4.7, 6.75))))
    return cells([(1200, {"benin": city}), (1450, {"benin": early}), (1500, {"benin": middle}), (1600, {"benin": height}), (1700, {"benin": middle}),
                  (1850, {"benin": early}), (1897.14, {"britain": early}), (1960, {"nigeria": edo})], HOLDERS, tol=0.02, tiny=0.01)


V = tlkit.view
V_ALL = V(2.2, 4.0, 8.2, 8.8)
BEN = (5.62, 6.34)
STOPS = [
    stop(1200, "In the rainforest, kings called obas rule Benin. Over centuries its people dig banks and ditches thousands of kilometres long.", V_ALL,
         [("capital", *BEN, "Benin City")]),
    stop(1450, "Oba Ewuare, king from about 1440, gives his capital wide streets and strong walls, and conquers towns all around.", V_ALL,
         [("crown", *BEN, "Benin City")]),
    stop(1500, "The Portuguese arrive in about 1485. Benin sells them pepper, ivory, cloth and captives, for brass and other goods.", V_ALL,
         [("ship", 4.4, 5.6, "Portuguese ships"), ("capital", *BEN, "Benin City")]),
    stop(1550, "From brass, Benin's artists cast plaques for the oba's palace: kings, warriors, and Portuguese traders. We call them the Benin Bronzes.", V_ALL,
         [("star", *BEN, "Benin City")]),
    stop(1604, "At its height, Benin's power stretches along the coast past Lagos. In 1603–1604, 10,000 of its warriors take a town near there.", V_ALL,
         [("battle", 3.4, 6.55, "Lagos"), ("capital", *BEN, "Benin City")]),
    stop(1700, "A long civil war weakens the obas in the late 1600s. In the 1700s, Benin sells more and more captives to European slave ships.", V_ALL,
         [("capital", *BEN, "Benin City"), ("ship", 4.4, 5.6, "Slave ships")]),
    stop(1897.05, "Britain wants to control the trade. In January 1897 a British party sets out though the oba has not agreed to a visit. Nearly all are killed or captured.", V_ALL,
         [("battle", 5.45, 6.1, "January 1897"), ("capital", *BEN, "Benin City")]),
    stop(1897.15, "In February British troops capture the city. The palace is burnt, thousands of artworks are taken, and the oba is sent into exile.", V_ALL,
         [("battle", *BEN, "18 February 1897")]),
    stop(1914.6, "His son, Eweka II, becomes oba in 1914, under British rule. There is still an oba in Benin City today.", V_ALL, [("crown", *BEN, "Benin City")]),
    stop(2022.6, "Most Benin Bronzes are in museums far away. Some are going home: in 2022 Germany agreed to give back over 1,100.", V_ALL, [("star", *BEN, "Benin City")]),
]
