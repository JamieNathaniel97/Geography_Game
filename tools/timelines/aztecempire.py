"""The Aztec Empire, 1428–1521 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's. From the 1480s it paints over Tlaxcala, which the Aztecs never conquered: today's state of Tlaxcala, about the
same land, is taken out here.

Facts: English Wikipedia, in my own words: "Aztec Empire" (Tenochtitlan 1325; the war of 1427–1428; the Triple Alliance; tribute; local
rulers kept; the wars with the Purépecha; Ahuitzotl's Oaxaca Valley and Soconusco), "Itzcoatl", "Moctezuma I" (Oaxaca, the Gulf coast; the
famine after 1450), "Ahuitzotl" (1486–1502; the Templo Mayor, 1487), "Moctezuma II" (the empire at its largest), "Spanish conquest of the Aztec
Empire" (8 November 1519; La Noche Triste, 30 June 1520), "Fall of Tenochtitlan" (smallpox; 13 August 1521; mostly Tlaxcaltec allies).
"""
import shapely

import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Aztec Empire, 1428–1521"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["aztec"]
MIN, MAX = 1428, 1521.7
CREDIT = _CREDIT
NOTE = "Borders are approximate. The empire left most conquered cities their own rulers, as long as they paid tribute."

HOLDERS = {
    "aztec": {"n": "Aztec Empire (the Triple Alliance)", "short": "Aztec Empire", "col": colour(96), "years": "1428–1521", "cap": "Tenochtitlan",
              "note": "An alliance of three cities, Tenochtitlan, Texcoco and Tlacopan, led by the Mexica of Tenochtitlan."},
    "tlaxcala": {"n": "Tlaxcala", "short": "Tlaxcala", "col": "#3e6fb0", "years": "until 1521 (then Spain's ally)", "cap": "Tlaxcala",
                 "note": "The Aztecs' great enemy, surrounded by their empire but never conquered. It joined the Spanish in 1519."},
    "spain": {"n": "Spain and its allies", "short": "Spain", "col": "#c9a227", "years": "in Mexico from 1519", "cap": "Mexico City",
              "note": "Spain built Mexico City on the ruins of Tenochtitlan, as the capital of New Spain."},
}


def pieces():
    tlax = tlkit.admin1("MEX", ["Tlaxcala"], grow=0)
    valley = shapely.Point(-99.13, 19.45).buffer(0.25)  # (the Valley of Mexico: Cliopatria's first shape starts just east of the city)
    isles = tlkit.union(*map(tlkit.country, ("CUB", "DOM", "HTI", "JAM", "T-630")))  # (Spain's since 1493–1511; Cortés sailed from Cuba)
    a = lambda y: {"tlaxcala": tlax, "aztec": tlkit.union(states((96, y)), valley)}
    return cells([(1428, a(1430)), (1445, a(1445)), (1458, a(1455)), (1473, a(1475)), (1487, a(1487)), (1502, a(1497)), (1519, {**a(1520), "spain": isles}),
                  (1521.6, {"spain": tlkit.union(tlax, isles, states((1357, 1522)))})], HOLDERS, tol=0.02, tiny=0.01)


V = tlkit.view
V_VALLEY = V(-101, 17.4, -96.4, 21.2)
V_ALL = V(-103.5, 14, -91, 23)
TEN, TLAX = (-99.13, 19.43), (-98.24, 19.32)
STOPS = [
    stop(1428.5, "The Mexica built Tenochtitlan on a lake island in 1325. In 1428, with Texcoco and Tlacopan, they defeat Azcapotzalco, the "
                 "power that ruled the valley.", V_VALLEY, [("capital", *TEN, "Tenochtitlan")]),
    stop(1445, "Under Moctezuma I the three allies push south towards Oaxaca. Conquered cities keep their rulers, but pay tribute.", V_ALL,
         [("capital", *TEN, "Tenochtitlan")]),
    stop(1458, "After a terrible famine in the 1450s they reach the Gulf coast, a source of cocoa, rubber and feathers.", V_ALL,
         [("capital", *TEN, "Tenochtitlan")]),
    stop(1473, "In the west the Purépecha stop them, and nearby Tlaxcala stays free. The two sides fight 'flower wars', partly to take prisoners "
               "for sacrifice.", V_ALL, [("capital", *TEN, "")]),
    stop(1487, "Ahuitzotl enlarges the Great Temple of Tenochtitlan (1487), and opens it with human sacrifices.", V_ALL,
         [("star", *TEN, "Great Temple")]),
    stop(1502, "His armies reach the Pacific and far-off Soconusco, near today's Guatemala. In 1502 Moctezuma II takes the throne.", V_ALL,
         [("capital", *TEN, "Tenochtitlan"), ("city", -92.6, 15.0, "Soconusco")]),
    stop(1519.86, "Hernán Cortés lands with a few hundred Spaniards. Tlaxcala joins him, and on 8 November 1519 he enters Tenochtitlan.", V_ALL,
         [("ship", -96.13, 19.4, "Veracruz"), ("capital", *TEN, "")]),
    stop(1520.5, "The city rises and drives the Spanish out (30 June 1520). Moctezuma dies. Then smallpox, new to the Americas, kills huge numbers of "
                 "people.", V_VALLEY, [("battle", *TEN, "Tenochtitlan")]),
    stop(1521.62, "Cortés returns with an army made up mostly of Tlaxcalans. After a siege Tenochtitlan falls on 13 August 1521.", V_ALL,
         [battle("Fall of Tenochtitlan", "Tenochtitlan")]),
]
