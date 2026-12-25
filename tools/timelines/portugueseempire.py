"""The Portuguese Empire, 1415–1999 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Portugal from the world map; Cliopatria's Portuguese Empire (state 35, with 1077 and 1076) for the rest, with Ceuta, Macau, Goa and the other small
ports as dots; Angola, Mozambique, Guinea-Bissau and East Timor from the world map from 1905.

Facts: English Wikipedia, in my own words: "Portuguese Empire", "Vasco da Gama", "Capture of Malacca (1511)", "Independence of Brazil", "Portuguese Colonial War",
"Carnation Revolution", "Atlantic slave trade"; Portugal's and Brazil's ships carried the most people, about 5.8 million, by the
estimates of slavevoyages.org (5,848,266 of the 12.5 million taken aboard).
"""
import functools

import shapely

import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Portuguese Empire, 1415–1999"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["portugal"]
MIN, MAX = 1415, 2000
CREDIT = _CREDIT
NOTE = "Borders are approximate. Small ports are drawn larger than they were."

HOLDERS = {
    "portugal": {"n": "Portuguese Empire", "short": "Portugal", "col": colour(35), "years": "1415–1999", "cap": "Lisbon (Rio de Janeiro, 1808–1821)",
                 "note": "At first a chain of forts and ports on the way to Asia. In Africa, Portugal ruled mostly the coasts until the late 1800s."},
    "claim": {"n": "Portugal's by treaty", "short": "By treaty", "col": colour(35), "light": True, "hatch": True, "years": "from 1750",
              "note": "Most of the interior was still in the hands of its Indigenous peoples."},
    "spain": {"n": "Portugal, under Spain's king", "short": "Under Spain's king", "col": colour(35), "light": True, "years": "1580–1640", "cap": "Lisbon",
              "note": "Philip II of Spain became king of Portugal too. The two empires stayed separate."},
}


@functools.cache
def pieces():
    C = tlkit.country
    dots = lambda *a: tlkit.union(*[shapely.Point(x, y).buffer(r) for x, y, r in a])
    home = C("PRT")
    ceuta, goa, macau, malacca, hormuz = (-5.3, 35.7, 0.4), (74.0, 15.4, 0.45), (113.55, 22.4, 0.4), (102.4, 2.4, 0.4), (56.4, 27.2, 0.35)
    forts = dots(goa, malacca, (40.6, -15.0, 0.5), (76.3, 10.0, 0.35), (34.9, -19.8, 0.4))
    p = lambda y: states((35, y))
    # (Brazil, with French Guiana, which Portugal held from 1809 to 1817; Cliopatria's goes on into Peru in 1815)
    brazil = lambda y: tlkit.polygonal(p(y).intersection(tlkit.union(C("BRA"), tlkit.box(-54.6, 2, -51.6, 5.9))))
    inland = tlkit.polygonal(p(1815).intersection(C("BRA")))
    late = tlkit.union(home, C("AGO"), C("MOZ"), C("GNB"), C("CPV"), C("STP"), C("TLS"), dots(macau))
    one = lambda *g: {"portugal": tlkit.union(*g)}
    return cells([
        (1415.6, one(home, dots(ceuta))), (1498.4, one(home, dots(ceuta), C("CPV"), C("STP"))),
        (1511.6, one(home, dots(ceuta, hormuz), forts, C("CPV"), C("STP"))), (1557, one(home, p(1560), dots(ceuta, hormuz, macau), forts, C("CPV"), C("STP"))),
        (1580.7, {"spain": tlkit.union(home, p(1590), brazil(1660), dots(ceuta, hormuz, macau), forts, C("CPV"), C("STP"))}),
        (1661, one(home, p(1660), dots(goa, macau, (40.6, -15.0, 0.5)), C("CPV"), C("STP"))), (1750, {"portugal": tlkit.union(home, tlkit.polygonal(p(1750).difference(inland)), brazil(1660), dots(goa, macau), C("CPV"), C("STP")), "claim": inland}),
        (1808, one(home, tlkit.polygonal(p(1815).difference(tlkit.box(-85, -40, -30, 15))), brazil(1815), dots(goa, macau), C("CPV"), C("STP"))), (1822.7, one(home, p(1830), dots(goa, macau), C("CPV"), C("STP"))), (1905, one(late, dots(goa))),
        (1961.97, one(late)), (1975.95, one(home, dots(macau))), (1999.97, one(home)),
    ], HOLDERS, tol=0.05, tiny=0.02)


V = tlkit.view
V_ATL = V(-60, -36, 20, 46)
V_ASIA = V(-14, -36, 130, 46)
V_ALL = V(-62, -36, 130, 46)
V_AFR = V(-20, -30, 60, 44)
LIS = (-9.14, 38.72)
STOPS = [
    stop(1415.6, "Portugal takes the port of Ceuta from Morocco in 1415. Prince Henry then sends ships down Africa's coast, looking for gold.", V_AFR,
         [("battle", -5.31, 35.89, "Ceuta"), ("capital", *LIS, "Lisbon")]),
    stop(1498.4, "Vasco da Gama sails around Africa and reaches India in 1498: the first sea route from Europe.", V_ASIA,
         [("ship", 75.78, 11.26, "Calicut"), ("ship", 18.47, -34.36, "Cape of Good Hope"), ("capital", *LIS, "Lisbon")]),
    stop(1511.6, "Portugal wants to control the spice trade. It wins at Diu (1509), and takes Goa (1510) and Malacca (1511) by force.", V_ASIA,
         [battle("Battle of Diu", "Diu"), ("battle", 73.83, 15.49, "Goa"), ("battle", 102.25, 2.2, "Malacca")]),
    stop(1557.5, "Its ships had reached Brazil in 1500 and Japan in 1543. From 1557 they trade from Macau, in China.", V_ALL,
         [("ship", -39.06, -16.44, "Porto Seguro"), ("ship", 113.55, 22.2, "Macau"), ("ship", 129.87, 32.75, "Nagasaki")]),
    stop(1600, "Spain's king rules Portugal too, from 1580 to 1640. Brazil becomes the world's top sugar grower, with the work of enslaved Africans.", V_ATL,
         [("city", -34.9, -8.05, "Recife"), ("city", 13.23, -8.84, "Luanda"), ("capital", *LIS, "Lisbon")]),
    stop(1661.5, "The Dutch take Malacca and Ceylon, but lose Brazil by 1654. Portuguese and Brazilian ships carry more enslaved people than any others: about 5.8 million.",
         V_ALL, [("battle", 102.25, 2.2, "Malacca"), ("battle", -34.9, -8.05, "Recife")]),
    stop(1750, "Gold is found in Brazil in the 1690s, and settlers push far inland. A treaty with Spain in 1750 gives Brazil much of its shape.", V_ATL,
         [("city", -43.5, -20.39, "Ouro Preto"), ("capital", *LIS, "Lisbon")]),
    stop(1808.2, "Napoleon's army invades. The royal family sails to Rio de Janeiro, which is the empire's capital from 1808 to 1821.", V_ATL,
         [("capital", -43.17, -22.91, "Rio de Janeiro"), ("city", *LIS, "Lisbon")]),
    stop(1822.7, "The king's own son, Pedro, declares Brazil independent in 1822. Portugal loses its largest and richest colony.", V_ATL,
         [("star", -46.63, -23.55, "7 September 1822")]),
    stop(1905, "In the 'Scramble for Africa' Portugal conquers inland Angola and Mozambique. Many Africans are made to work by force.", V_AFR,
         [("city", 13.23, -8.84, "Luanda"), ("city", 32.58, -25.97, "Lourenço Marques")]),
    stop(1961.97, "India takes Goa in December 1961. In Angola, and then Guinea and Mozambique, wars for independence begin.", V_ASIA,
         [("battle", 73.83, 15.49, "Goa"), ("battle", 13.23, -8.84, "Angola"), ("battle", -15.6, 11.86, "Guinea-Bissau")]),
    stop(1975.95, "Soldiers tired of the wars end Portugal's dictatorship in 1974. Five African countries are free by 1975. Indonesia invades East Timor.", V_ASIA,
         [("star", *LIS, "Carnation Revolution"), ("battle", 125.57, -8.55, "East Timor")]),
    stop(1999.97, "Macau goes back to China on 20 December 1999, and the empire ends. Over 200 million people speak Portuguese as their first language.", V_ALL,
         [("city", 113.55, 22.2, "Macau"), ("capital", *LIS, "Lisbon")]),
]
