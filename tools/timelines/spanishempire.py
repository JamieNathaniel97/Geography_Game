"""The Spanish Empire, 1492–1976 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's Spanish Empire (state 38) with Spain itself from the world map (without Navarre until 1512), and the Portuguese story's empire for 1580–1640. In 1545
Cliopatria has the lands of Charles V's brother too (Austria, Bohemia, Hungary) and not the Netherlands, so Europe is its Spain of 1575 then. Spain's huge claims in
North America, most of them held by Native peoples in fact, are today's US states west of the Mississippi up to the 42nd parallel and Louisiana, in a lighter
shade: approximate, with its towns and missions there (St Louis, New Mexico, Texas, California's coast) as its own. Its last colonies are from tools/colonies.py.

Flags (Wikimedia Commons, already in the app): Spain's of 1785 and of 1945.

Facts: English Wikipedia, in my own words: "Spanish Empire" (1492–1976; Tordesillas 1494; silver; the Philippines from 1565; Portugal 1580–1640; 13.7 million km2
in the late 18th century; Cuba, Puerto Rico, the Philippines and Guam lost in 1898), "Voyages of Christopher Columbus" (12 October 1492), "Fall of Tenochtitlan",
"Spanish conquest of the Inca Empire", "Spanish American wars of independence" (juntas 1810; Ayacucho, 9 December 1824), "Treaty of Paris (1898)", "Western Sahara".
"""
import functools

import shapely

import tlkit
from colonies import A, held
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop
from timelines.portugueseempire import under_spain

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


# Ceuta (Portugal's until 1640) and Melilla, apart from the land round them: tools/isles.py
ISLES = {"sets": "plazas", "spain": "spain", "union": "portugal"}


# (Sibutu, off Borneo, and Tobago: claimed, and never settled by Spain; China's islands beside Macau's dot; and Tangier, left out of Spain's Morocco)
ISLANDS = {(10.05, 42.65, 10.5, 42.9): (10.25, 42.78), (119.2, 4.5, 119.7, 5.1): None, (-60.9, 11.1, -60.4, 11.4): None, (112.9, 21.7, 113.4, 22.0): None, (-6.0, 35.6, -5.65, 35.85): None}


@functools.cache
def pieces():
    ESP = tlkit.country("ESP")
    dot = lambda x, y, r=0.35: shapely.Point(x, y).buffer(r)
    within = lambda g, *b: tlkit.polygonal(g.intersection(tlkit.box(*b)))
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    # (Cliopatria gives it Portugal's posts in 1580–1640, Genoa in 1560, the upper Rio Negro, Rondônia and the Pantanal in 1790, where Portugal had forts, Rio Grande do Sul after 1801 and the Falklands after 1811)
    BRA, FLK = tlkit.country("BRA"), tlkit.country("T-238").buffer(0.3)
    GENOA = tlkit.admin1("ITA", ["Genova", "Savona", "Imperia", "La Spezia"])
    treaty = within(A("BRA", "Acre+Amazonas"), -74.2, -11.3, -62, -7)  # (Spain's by the treaty of 1777, though no one had measured it: Acre and the land west of the Madeira)
    # (the south of Mindanao and Sulu were their sultans' until 1848–1878: "Sultanate of Maguindanao", "Spanish–Moro conflict")
    MORO = A("PHL", "Lanao_del_Sur+Maguindanao+Cotabato+Sultan_Kudarat+South_Cotabato+Sarangani+General_Santos+Davao+Davao_del_Norte+Davao_del_Sur+Compostela_Valley+Bukidnon+Zamboanga_del_Sur+Zamboanga_Sibugay+Basilan+Sulu+Tawi-Tawi")
    MORO = tlkit.union(MORO, cut(MORO.buffer(0.15), cut(tlkit.country("PHL"), MORO)))  # (with its shore)
    europe = lambda y: cut(within(states((38, y)), -20, 34, 20, 60), tlkit.country("PRT"), GENOA, *([tlkit.country("FRA")] if y > 1659 else []))
    america = lambda y: cut(within(states((38, y)), -125, -60, -30, 45), cut(BRA, *([treaty] if y >= 1777 else []), *([A("BRA", "Rio_Grande_do_Sul")] if 1777 <= y < 1801 else [])))
    asia = lambda y: tlkit.union(cut(within(states((38, y)), 115, 4, 150, 21), MORO), within(states((38, y)), 5, -3, 12, 5) if y >= 1778 else shapely.Polygon())  # (with Fernando Po, from 1778)
    s = lambda y: tlkit.union(ESP, europe(y), america(y), asia(y))
    # (Navarre was a kingdom of its own until 1512; Sicily and Sardinia were the King of Aragon's)
    first = tlkit.union(cut(ESP, tlkit.admin1("ESP", ["Navarra"])), within(tlkit.country("ITA"), 7.9, 38.7, 10, 41.4), within(tlkit.country("ITA"), 12.3, 36.5, 15.65, 38.31))
    LA_PALMA, TENERIFE = tlkit.box(-18.1, 28.4, -17.65, 28.9), tlkit.box(-16.97, 27.95, -16.1, 28.62)  # (taken in 1492–1493 and 1494–1496)
    yucatan, florida, plata = A("MEX", "Yucatán+Campeche"), dot(-81.4, 29.85, 0.4), tlkit.union(dot(-58.7, -34.6, 0.8), dot(-60.7, -31.8, 0.7), dot(-64.2, -31.4, 0.8))
    por, aires = under_spain(), dot(-58.7, -34.6, 2.2)  # (Buenos Aires was given up in 1541, and founded again in 1580)
    west = tlkit.polygonal(tlkit.admin1("USA", ["Texas", "New Mexico", "Arizona", "California", "Nevada", "Utah", "Colorado", "Oklahoma", "Kansas", "Nebraska", "Louisiana", "Arkansas",
                                               "Missouri", "Iowa", "South Dakota", "Wyoming"], grow=0).difference(tlkit.box(-125, 42, -111, 50)))
    west2 = tlkit.admin1("USA", ["Texas", "New Mexico", "Arizona", "California", "Nevada", "Utah"], grow=0)
    # (the missions along California's coast, from San Diego to San Francisco; and New Mexico's valley)
    missions = tlkit.polygonal(tlkit.country("USA").intersection(shapely.Polygon([(-117.5, 32.3), (-116.7, 32.5), (-117.2, 33.9), (-118.4, 34.6), (-120.2, 35.0), (-121.2, 36.6), (-121.9, 37.9), (-123, 38), (-122, 35.5), (-120.5, 33.8)])))
    towns = tlkit.union(missions, dot(-106.0, 35.6, 0.7), dot(-106.5, 34.4, 0.6), dot(-98.5, 29.45, 0.6), dot(-94.65, 31.6, 0.4))
    DOM = tlkit.country("DOM")
    one = lambda *g: {"spain": tlkit.union(*g)}
    return cells([
        (1492, one(cut(first, LA_PALMA, TENERIFE))), (1493.5, one(cut(first, TENERIFE), dot(-70.7, 19.3, 0.8))), (1521.7, one(s(1522))),
        (1545, one(ESP, europe(1560), cut(america(1545), aires), yucatan)), (1571.5, one(ESP, europe(1570), cut(america(1575), aires), asia(1575), yucatan, florida)),
        (1580.7, {"portugal": por, "spain": tlkit.union(ESP, cut(tlkit.union(s(1590), yucatan, florida, plata), por.buffer(0.15)))}), (1650, one(s(1650), yucatan, florida, plata)),
        (1790, {"spain": tlkit.union(s(1790), towns, dot(-90.45, 38.65, 0.5), florida), "claim": west}), (1810.7, {"spain": tlkit.union(s(1805), DOM, towns, florida), "claim": west2}),
        (1814, {"spain": tlkit.union(cut(s(1812), FLK), DOM, towns, florida), "claim": west2}), (1826, one(cut(s(1830), FLK))),
        (1898.6, one(ESP, held("spain", 1898.96), asia(1830), MORO)), (1898.95, one(ESP, held("spain", 1898.96))), (1912.9, one(ESP, held("spain", 1913))), (1976.2, one(ESP)),
    ], HOLDERS, tol=0.05, tiny=0.03, clip="110+")


V = tlkit.view
V_ATL = V(-85, 5, 5, 48)
V_AM = V(-120, -40, -34, 40)
V_NEAR = V(-102, -28, -58, 24)
V_CAR = V(-100, 6, -58, 30)
V_ALL = V(-122, -42, 6, 48)
V_PHI = V(94, 0, 136, 26)
V_98 = V(112, 2, 148, 22)  # the Philippines and Guam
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
    stop(1898.6, "Cubans fight for freedom, and in 1898 the United States joins in. Spain loses Cuba and Puerto Rico.", V_CAR,
         [("city", -82.36, 23.13, "Havana"), ("city", -66.11, 18.47, "San Juan")]),
    stop(1898.95, "The war reaches the Pacific too. By the treaty of Paris, in December 1898, Spain gives up the Philippines and Guam.", V_98,
         [("city", 120.98, 14.6, "Manila"), ("city", 144.75, 13.47, "Guam")]),
    stop(1912.9, "What is left is in Africa: Spanish Sahara, Equatorial Guinea and, from 1912, a strip of northern Morocco.", V_AFR,
         [("capital", *MADRID, "Madrid")]),
    stop(1976.2, "Spain leaves the Sahara by early 1976, and its future is still disputed. More than 500 million people now speak Spanish as their first language.", V_AFR,
         [("capital", *MADRID, "Madrid")]),
]
