"""The Spanish Empire, 1492–1976 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's Spanish Empire (state 38) with Spain itself from the world map, and its Portuguese Empire (35) for 1580–1640. Spain's huge claims in
North America, most of them held by Native peoples in fact, are today's US states west of the Mississippi up to the 42nd parallel and Louisiana, in a lighter
shade: approximate.

Flags (Wikimedia Commons, already in the app): Spain's of 1785 and of 1945.

Facts: English Wikipedia, in my own words: "Spanish Empire" (1492–1976; Tordesillas 1494; silver; the Philippines from 1565; Portugal 1580–1640; 13.7 million km2
in the late 18th century; Cuba, Puerto Rico, the Philippines and Guam lost in 1898), "Voyages of Christopher Columbus" (12 October 1492), "Fall of Tenochtitlan",
"Spanish conquest of the Inca Empire", "Spanish American wars of independence" (juntas 1810; Ayacucho, 9 December 1824), "Treaty of Paris (1898)", "Western Sahara".
"""
import functools

import shapely

import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Spanish Empire, 1492–1976"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["spain"]
MIN, MAX = 1492, 1976.2
CREDIT = _CREDIT + " Flags: Wikimedia Commons."
NOTE = "Borders are approximate. Spain claimed far more land than it controlled."

_F = [(1785, "es-1785"), (1945, "es-1945")]
HOLDERS = {
    "spain": {"n": "Spanish Empire", "short": "Spanish Empire", "col": colour(38), "flags": _F, "years": "1492–1976", "cap": "Madrid from 1561",
              "note": "Spain and its colonies, ruled through viceroys in Mexico City, Lima and later Bogotá and Buenos Aires.",
              "flagNote": "The red and yellow flag was chosen in 1785, for Spain's warships."},
    "claim": {"n": "Claimed by Spain", "short": "Claimed", "col": colour(38), "light": True, "hatch": True, "years": "to 1821",
              "note": "Land Spain claimed in North America. Apart from missions, forts and a few towns, Native peoples such as the Comanche, Apache and Osage held it."},
    "portugal": {"n": "Portugal and its empire, under Spain's king", "short": "Portugal", "col": "#4f8a4c", "years": "1580–1640", "cap": "Lisbon",
                 "note": "Philip II of Spain also became King of Portugal. The two empires kept their own governments, until Portugal broke away in 1640."},
}


@functools.cache
def pieces():
    home = tlkit.country("ESP")
    s = lambda y: tlkit.union(home, states((38, y)))
    por = tlkit.union(tlkit.country("PRT"), states((35, 1590)))
    west = tlkit.polygonal(tlkit.admin1("USA", ["Texas", "New Mexico", "Arizona", "California", "Nevada", "Utah", "Colorado", "Oklahoma", "Kansas", "Nebraska", "Louisiana", "Arkansas",
                                               "Missouri", "Iowa", "South Dakota", "Wyoming"], grow=0).difference(tlkit.box(-125, 42, -111, 50)))
    west2 = tlkit.admin1("USA", ["Texas", "New Mexico", "Arizona", "California", "Nevada", "Utah"], grow=0)
    one = lambda g: {"spain": g}
    africa = tlkit.union(tlkit.polygonal(states((38, 1930)).intersection(tlkit.box(-18, 20, -8, 28))), tlkit.country("GNQ"))
    north = tlkit.polygonal(tlkit.country("MAR").intersection(tlkit.box(-6.2, 34.75, -2.9, 36)))
    return cells([
        (1492, one(home)), (1493.5, one(tlkit.union(home, shapely.Point(-70.7, 19.3).buffer(0.8)))), (1521.7, one(s(1522))), (1545, one(s(1545))), (1571.5, one(s(1575))),
        (1580.7, {"spain": tlkit.polygonal(s(1590).difference(por)), "portugal": por}), (1650, one(s(1650))), (1790, {"spain": s(1790), "claim": west}),
        (1810.7, {"spain": s(1805), "claim": west2}), (1814, {"spain": s(1812), "claim": west2}), (1826, one(s(1830))), (1898.95, one(tlkit.union(home, africa))),
        (1912.9, one(tlkit.union(home, africa, north))), (1976.2, one(home)),
    ], HOLDERS, tol=0.05, tiny=0.03)


V = tlkit.view
V_ATL = V(-85, 5, 5, 48)
V_AM = V(-120, -40, -34, 40)
V_NEAR = V(-102, -28, -58, 24)
V_CAR = V(-100, 6, -58, 30)
V_ALL = V(-122, -42, 6, 48)
V_PHI = V(94, 0, 136, 26)
V_AFR = V(-20, 0, 14, 45)
MADRID, MEXICO, LIMA = (-3.7, 40.42), (-99.13, 19.43), (-77.04, -12.05)
STOPS = [
    stop(1492.8, "Columbus, sailing west for Spain to reach Asia, lands in the Bahamas on 12 October 1492.", V_ATL,
         [("ship", -74.5, 24.0, "12 October"), ("capital", -4.03, 39.86, "Toledo")]),
    stop(1494.45, "In the Treaty of Tordesillas (1494) Spain and Portugal divide the world outside Europe between them. Nobody asks the people who live there.", V_ATL,
         [("treaty", -5.0, 41.5, "Tordesillas"), ("city", -69.9, 18.47, "Santo Domingo")]),
    stop(1521.7, "Hernán Cortés and thousands of Native allies destroy the Aztec Empire (1521).", V_CAR, [battle("Fall of Tenochtitlan", "Tenochtitlan")]),
    stop(1545, "Pizarro has conquered the Incas. At Potosí, in 1545, the Spanish find a mountain of silver, dug out largely by forced labour.", V_NEAR,
         [("star", -65.75, -19.59, "Potosí"), ("capital", *LIMA, "Lima")]),
    stop(1571.5, "Spain colonises the Philippines from 1565. Silver sails from Mexico to Manila, and Chinese silk comes back.", V_PHI,
         [("ship", 120.97, 14.59, "Manila")]),
    stop(1580.7, "Philip II becomes King of Portugal too (1580), and rules both empires: the sun never sets on his lands.", V_ALL,
         [("capital", *MADRID, "Madrid")]),
    stop(1650, "Portugal has broken away (1640). War and epidemics, above all of smallpox, have killed most of the Americas' first peoples.", V_AM,
         [("capital", *MEXICO, "Mexico City"), ("capital", *LIMA, "Lima")]),
    stop(1790, "The empire at its largest: 13.7 million km², from California to Chile. Much of the north is Spanish only on the map.", V_AM,
         [("capital", *MEXICO, "Mexico City"), ("capital", *LIMA, "Lima"), ("capital", -58.38, -34.6, "Buenos Aires")]),
    stop(1810.7, "Napoleon has seized Spain and its king. From 1810 people across Spanish America set up governments of their own.", V_AM,
         [("star", -100.93, 21.16, "Dolores"), ("star", -66.9, 10.5, "Caracas"), ("star", -58.38, -34.6, "Buenos Aires")]),
    stop(1826, "Simón Bolívar, José de San Martín and others win a long war. After Ayacucho (1824), Spain has only Cuba and Puerto Rico left in the Americas.", V_AM,
         [battle("Battle of Ayacucho", "Ayacucho")]),
    stop(1898.95, "Cubans fight for freedom, and in 1898 the United States joins in. Spain loses Cuba, Puerto Rico, Guam and the Philippines.", V_ALL,
         [("city", -82.36, 23.13, "Havana")]),
    stop(1912.9, "What is left is in Africa: Spanish Sahara, Equatorial Guinea and, from 1912, a strip of northern Morocco.", V_AFR,
         [("capital", *MADRID, "Madrid")]),
    stop(1976.2, "Spain leaves the Sahara by early 1976, and its future is still disputed. More than 500 million people now speak Spanish as their first language.", V_AFR,
         [("capital", *MADRID, "Madrid")]),
]
