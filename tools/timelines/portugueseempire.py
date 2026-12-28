"""The Portuguese Empire, 1415–1999 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Portugal from the world map; Cliopatria's Portuguese Empire (state 35) for the coasts of Brazil and Angola, with today's Brazilian states for what was settled by 1750 and
1808 (the rest hatched: Portugal's by treaty) and today's Sri Lankan districts for its lowlands there (Cliopatria has nearly all of the island, whose kingdom of Kandy was
never Portugal's); the ports as dots; from 1905 today's countries (tools/colonies.py).

Facts: English Wikipedia, in my own words: "Portuguese Empire", "Vasco da Gama", "Capture of Malacca (1511)", "Independence of Brazil", "Portuguese Colonial War",
"Carnation Revolution", "Atlantic slave trade"; Portugal's and Brazil's ships carried the most people, about 5.8 million, by the
estimates of slavevoyages.org (5,848,266 of the 12.5 million taken aboard).
"""
import functools

import shapely

import tlkit
from colonies import A, held, land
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


def _dots(*a):
    return tlkit.union(*[shapely.Point(x, y).buffer(r) for x, y, r in a])


CEUTA, GOA, MACAU, MALACCA, HORMUZ = (-5.3, 35.7, 0.4), (74.0, 15.4, 0.45), (113.55, 22.4, 0.4), (102.4, 2.4, 0.4), (56.4, 27.2, 0.35)
ELMINA, MOZAMBIQUE, SOFALA, COCHIN, DIU, BASSEIN, MUSCAT = (-1.35, 5.2, 0.3), (40.6, -15.0, 0.5), (34.9, -19.8, 0.4), (76.3, 10.0, 0.35), (71.0, 20.8, 0.3), (72.9, 19.5, 0.35), (58.4, 23.5, 0.35)
MOMBASA, CACHEU, LIFAU, DAMAN = (39.6, -4.0, 0.35), (-16.0, 12.2, 0.35), (124.3, -9.2, 0.35), (72.9, 20.4, 0.25)


@functools.cache
def coast(y):
    """Brazil's coast (Cliopatria's; not what it has further inland)"""
    return tlkit.polygonal(states((35, y)).intersection(tlkit.country("BRA")))


@functools.cache
def under_spain():
    """Portugal and its empire about 1590–1600, when Spain's king ruled it"""
    west_africa = tlkit.polygonal(states((35, 1590)).intersection(tlkit.box(-20, -20, 20, 20)))
    ceylon = A("LKA", "Kŏḷamba+Gampaha+Kaḷutara+Gālla+Mātara+Puttalama")  # (the lowlands of Kotte)
    return tlkit.union(tlkit.country("PRT"), tlkit.country("BHR"), coast(1590), coast(1660), west_africa, ceylon, land("@zambezi CPV STP"),
                       _dots(CEUTA, GOA, MACAU, MALACCA, HORMUZ, ELMINA, MOZAMBIQUE, SOFALA, COCHIN, DIU, DAMAN, BASSEIN, MUSCAT, MOMBASA, CACHEU, LIFAU, (13.3, -8.85, 0.5)))  # (the last is Luanda, founded in 1576)


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "bijagos bioko", "portugal": [("portugal", None, 1580.6), ("spain", 1580.6, 1640.9), ("portugal", 1640.9, None)]}


ISLANDS = {(112.9, 21.7, 113.4, 22.0): None}  # (China's, beside Macau's dot)


@functools.cache
def pieces():
    C = tlkit.country
    dots = _dots
    home, isles, BRA = C("PRT"), tlkit.union(C("CPV"), C("STP")), C("BRA")
    africa = lambda y: tlkit.polygonal(states((35, y)).intersection(tlkit.box(-20, -20, 20, 20)))
    # (lived in and ruled by 1750: the coast and the gold fields of Minas Gerais, Goiás and Cuiabá; by 1808 the south and the lower Amazon too)
    settled = tlkit.union(coast(1660), A("BRA", "Minas_Gerais+Bahia+São_Paulo+Rio_de_Janeiro+Espírito_Santo+Pernambuco+Paraíba+Rio_Grande_do_Norte+Ceará+Alagoas+Sergipe"),
                          dots((-48.0, -1.5, 0.8), (-44.3, -2.8, 0.7), (-50.1, -15.9, 0.8), (-56.1, -15.6, 0.8), (-60.0, -3.1, 0.5)), tlkit.polygonal(BRA.intersection(tlkit.box(-52.6, -32.6, -48, -24.8)).difference(tlkit.box(-53, -29, -50, -24))))
    later = tlkit.union(settled, A("BRA", "Goiás+Distrito_Federal+Rio_Grande_do_Sul+Santa_Catarina+Paraná+Maranhão+Piauí"), tlkit.polygonal(BRA.intersection(tlkit.box(-56, -3.2, -46, 0.3))))
    acre = A("BRA", "Acre")  # (Bolivia's until 1903)
    goa = land("@goa")
    one = lambda *g: {"portugal": tlkit.union(*g)}
    return cells([
        (1415.6, one(tlkit.polygonal(home.difference(tlkit.box(-32, 30, -15, 41))), dots(CEUTA))),  # (Madeira was settled from about 1420, and the Azores from the 1430s)
        (1498.4, one(home, dots(CEUTA, ELMINA), isles)),
        (1511.6, one(home, dots(CEUTA, HORMUZ, GOA, MALACCA, MOZAMBIQUE, COCHIN, SOFALA, ELMINA), isles)),
        (1549.5, one(home, coast(1560), dots(CEUTA, HORMUZ, GOA, MALACCA, MOZAMBIQUE, COCHIN, SOFALA, ELMINA, (-38.5, -12.9, 0.5), (-46.4, -23.9, 0.4), (-35.0, -8.1, 0.5)), isles)),
        (1557, one(home, coast(1560), africa(1560), dots(CEUTA, HORMUZ, MACAU, GOA, MALACCA, MOZAMBIQUE, COCHIN, SOFALA, ELMINA, DIU, BASSEIN, MUSCAT, (79.95, 6.9, 0.3), (-38.5, -12.9, 0.5), (-46.4, -23.9, 0.4), (-35.0, -8.1, 0.5)), C("BHR"), isles)),  # (Bahrain: 1521–1602, through the king of Hormuz)
        (1580.7, {"spain": under_spain()}),
        (1661, one(home, coast(1660), africa(1660), land("@zambezi"), goa, dots(GOA, MACAU, MOZAMBIQUE, SOFALA, DIU, DAMAN, BASSEIN, COCHIN, MOMBASA, CACHEU, LIFAU), isles)),
        (1750, {"portugal": tlkit.union(home, settled, africa(1750), land("@zambezi"), goa, dots(GOA, MACAU, MOZAMBIQUE, SOFALA, DIU, DAMAN, CACHEU), C("TLS"), isles), "claim": tlkit.polygonal(BRA.difference(acre))}),
        (1808, {"portugal": tlkit.union(home, later, africa(1815), land("@zambezi"), goa, dots(GOA, MACAU, MOZAMBIQUE, SOFALA, DIU, DAMAN, CACHEU), C("TLS"), isles), "claim": tlkit.polygonal(BRA.difference(acre))}),
        (1822.7, one(home, africa(1830), land("@zambezi"), goa, dots(GOA, MACAU, MOZAMBIQUE, SOFALA, DIU, DAMAN, CACHEU), C("TLS"), isles)),
        (1905, one(home, held("portugal", 1905), dots(GOA, MACAU, DIU, DAMAN))), (1961.97, one(home, held("portugal", 1961.98), dots(MACAU))),
        (1975.95, one(home, dots(MACAU))), (1999.97, one(home)),
    ], HOLDERS, tol=0.05, tiny=0.02, clip="110+")


V = tlkit.view
V_ATL = V(-60, -36, 20, 46)
V_ASIA = V(-14, -36, 130, 46)
V_ALL = V(-62, -36, 130, 46)
V_AFR = V(-20, -30, 60, 44)
LIS = (-9.14, 38.72)
STOPS = [
    stop(1415.6, "Portugal takes the port of Ceuta from Morocco in 1415. Prince Henry then sends ships down Africa's coast, looking for gold.", V(-22, 12, 6, 46),
         [("battle", -5.31, 35.89, "Ceuta"), ("capital", *LIS, "Lisbon")]),
    stop(1498.4, "Vasco da Gama sails around Africa and reaches India in 1498: the first sea route from Europe.", V_ASIA,
         [("ship", 75.78, 11.26, "Calicut"), ("ship", 18.47, -34.36, "Cape of Good Hope"), ("capital", *LIS, "Lisbon")]),
    stop(1511.6, "Portugal wants to control the spice trade. It wins at Diu (1509), and takes Goa (1510) and Malacca (1511) by force.", V_ASIA,
         [battle("Battle of Diu", "Diu"), ("battle", 73.83, 15.49, "Goa"), ("battle", 102.25, 2.2, "Malacca")]),
    stop(1549.5, "Its ships had reached Brazil in 1500, on the way to India. In 1549 Portugal founds a capital there, Salvador.", V_ATL,
         [("ship", -39.06, -16.44, "Porto Seguro"), ("city", -38.5, -12.97, "Salvador")]),
    stop(1557.5, "In 1543 Portuguese ships reach Japan. From 1557 they trade from Macau, in China.", V(68, -4, 144, 42),
         [("ship", 131.0, 30.4, "Tanegashima"), ("ship", 113.55, 22.2, "Macau"), ("city", 73.83, 15.49, "Goa")]),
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
