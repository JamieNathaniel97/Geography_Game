"""The Age of Exploration, 1405–1780 (Timelines.md, "C. World stories", 5): a story on the time machine's map: ships' routes only, no borders.

Routes: drawn by hand through the places each voyage called at, by the shortest way over the sea between them; approximate. Zheng He's seven voyages are
drawn as two: the first (to Calicut) and the later ones' reach (Hormuz, Aden, East Africa). Cook's three are drawn without their many turns.

Facts: English Wikipedia, in my own words: "Ming treasure voyages" (about 27,800 people on the first), "Zheng He", "Bartolomeu Dias", "Christopher
Columbus", "John Cabot", "Vasco da Gama", "Magellan expedition" (about 270 left, 18 came home on the Victoria), "Abel Tasman", "James Cook" and his
"First", "Second" and "Third voyage".
"""
import tlkit
from worldstory import route, stop

TITLE = "The Age of Exploration, 1405–1780"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "world", []
MIN, MAX = 1405, 1780
CREDIT = "Coast: the app's world map (Natural Earth). Routes drawn by hand; approximate."
NOTE = "The ships' routes are approximate."

HOLDERS = {}
RED, GOLD, BLUE, GREEN, PURPLE, ORANGE = "#d8453e", "#e0a526", "#3f7fd1", "#3f9e63", "#8e62c4", "#e07a34"

# Places the ships pass (lon, lat)
LISBON, CANARIES, VERDE = (-9.6, 38.6), (-16.2, 28.6), (-24.0, 15.2)
CALICUT, HORMUZ = (75.6, 11.2), (57.0, 26.4)

ROUTES = {
    "zheng1": route([(121.9, 31.4), (122.6, 29.5), (119.9, 25.6), (113.5, 18.5), (109.8, 13.6), (108.0, 6.0), (108.5, -3.0), (112.6, -6.6), (106.6, -4.2), (105.4, -2.0), (104.6, 0.9),
                     (103.6, 1.1), (101.9, 2.2), (99.5, 4.4), (97.0, 5.6), (94.8, 6.2), (81.0, 5.6), (79.4, 6.6), (77.2, 7.6), CALICUT], [(1405, 1), (1407, 20)], RED, "Zheng He, 1405–1433"),
    "zheng2": route([CALICUT, (66.0, 20.0), (60.2, 23.6), HORMUZ, (60.2, 23.0), (59.4, 20.0), (52.5, 14.2), (45.2, 12.2), (51.6, 12.6), (51.9, 10.5), (46.0, 1.8), (40.6, -3.3)],
                    [(1413, 1), (1433, 12)], RED, "Zheng He, 1405–1433"),
    "dias": route([LISBON, CANARIES, (-18.6, 14.5), (-14.0, 8.0), (-8.0, 3.4), (3.0, 1.0), (8.0, -3.0), (12.0, -13.0), (13.4, -24.0), (12.0, -31.0), (14.0, -37.0), (20.0, -36.5), (22.4, -34.4), (27.0, -34.0)],
                  [(1487.6, 1), (1488.2, 14)], GREEN, "Dias, 1487–1488"),
    "columbus": route([(-7.0, 36.9), (-17.6, 28.0), (-45.0, 28.0), (-65.0, 25.5), (-74.2, 24.0), (-75.6, 21.4), (-73.4, 20.2)], [(1492.6, 1), (1492.9, 7)], GOLD, "Columbus, 1492"),
    "cabot": route([(-5.6, 50.9), (-10.8, 51.2), (-30.0, 53.0), (-52.6, 48.9)], [(1497.35, 1), (1497.5, 4)], PURPLE, "Cabot, 1497"),
    "gama": route([LISBON, CANARIES, VERDE, (-20.0, 4.0), (-24.0, -12.0), (-16.0, -29.0), (14.0, -34.6), (18.0, -36.2), (25.5, -35.4), (32.4, -30.0), (36.0, -24.6), (41.4, -15.0), (40.6, -3.4), (52.0, 3.0), CALICUT],
                  [(1497.5, 1), (1498.4, 15)], GREEN, "Da Gama, 1497–1499"),
    "magellan1": route([(-6.8, 36.6), CANARIES, (-19.0, 14.0), (-17.0, 6.0), (-34.0, -7.0), (-38.0, -18.0), (-42.6, -23.4), (-53.0, -35.2), (-61.0, -41.0), (-67.0, -49.4), (-67.6, -52.4)],
                       [(1519.7, 1), (1520.8, 11)], ORANGE, "Magellan and Elcano, 1519–1522"),
    "magellan2": route([(-67.6, -52.4), (-70.9, -53.6), (-74.8, -52.6), (-76.5, -45.0), (-80.0, -32.0), (-110.0, -20.0), (-139.0, -14.6), (-160.0, -4.0), (178.0, 9.0), (144.6, 13.2), (126.4, 11.0), (124.6, 10.2)],
                       [(1520.8, 1), (1521.25, 12)], ORANGE, "Magellan and Elcano, 1519–1522"),
    "elcano": route([(124.6, 10.2), (122.2, 8.4), (119.0, 6.8), (120.0, 5.0), (125.0, 2.6), (126.9, 0.7), (126.0, -4.0), (125.6, -8.0), (127.5, -8.9), (124.0, -10.4), (100.0, -28.0), (77.6, -37.6), (40.0, -39.0), (19.0, -36.0), (9.0, -25.0),
                     (-12.0, 2.0), (-20.0, 9.0), (-23.0, 15.0), (-29.0, 32.0), (-20.0, 39.0), (-9.6, 36.6), (-6.8, 36.6)], [(1521.4, 1), (1522.68, 22)], ORANGE, "Magellan and Elcano, 1519–1522"),
    "tasman": route([(106.4, -5.6), (104.6, -6.4), (75.0, -16.0), (57.9, -20.0), (62.0, -40.0), (95.0, -48.0), (140.0, -45.5), (146.4, -44.4), (149.0, -43.0), (170.4, -42.6), (172.2, -40.3), (172.8, -34.0),
                     (-175.4, -21.4), (178.0, -16.0), (165.0, -4.6), (152.0, -2.6), (140.0, -1.2), (131.0, 0.6), (128.6, -2.2), (124.0, -6.0), (107.0, -5.6)], [(1642.6, 1), (1643.45, 21)], PURPLE, "Tasman, 1642–1643"),
    "cook1": route([(-4.2, 50.0), (-10.0, 44.0), (-17.4, 32.6), (-26.0, 14.0), (-32.0, -10.0), (-42.6, -23.6), (-62.0, -52.0), (-65.0, -55.2), (-68.0, -57.2), (-90.0, -52.0), (-120.0, -35.0), (-149.4, -17.4), (-151.0, -40.0), (178.6, -38.7),
                    (179.0, -37.2), (172.4, -34.0), (173.0, -39.6), (172.0, -40.2), (165.0, -40.0), (151.6, -34.2), (154.2, -26.0), (146.2, -17.0), (143.4, -11.4), (141.6, -10.6), (130.0, -9.6), (118.0, -9.8), (105.0, -7.6), (105.6, -5.8)],
                   [(1768.65, 1), (1769.3, 12), (1770.0, 18), (1770.8, 28)], BLUE, "Cook, 1768–1779"),
    "cook2": route([(18.0, -34.4), (20.0, -50.0), (39.6, -66.6), (48.0, -62.0), (90.0, -60.0), (140.0, -58.0), (166.0, -46.4), (174.6, -41.4), (-150.0, -45.0), (-149.6, -18.2), (-174.6, -21.4), (174.6, -41.6), (-160.0, -62.0), (-135.0, -67.4), (-106.9, -71.1),
                    (-100.0, -45.0), (-109.6, -27.4), (-139.4, -9.6), (-149.6, -17.2), (168.0, -19.0), (165.4, -21.6), (174.8, -41.8), (-120.0, -55.0), (-68.0, -57.0), (-37.0, -55.0), (0.0, -58.0), (18.0, -34.8)],
                   [(1772.9, 1), (1773.05, 3), (1774.1, 15), (1775.2, 27)], BLUE, "Cook, 1768–1779", dash=True),
    "cook3": route([(18.0, -34.8), (69.0, -49.8), (147.6, -44.0), (150.0, -44.6), (171.0, -40.0), (174.6, -40.8), (-159.0, -22.0), (-149.6, -17.8), (-157.4, 2.0), (-159.8, 21.6), (-125.4, 44.6), (-127.2, 49.4), (-137.0, 57.0), (-150.0, 58.2), (-165.6, 53.6),
                    (-170.0, 58.0), (-168.8, 65.8), (-163.0, 70.2), (-168.9, 65.8), (-168.0, 54.6), (-160.0, 23.0), (-157.0, 18.8), (-156.1, 19.4)], [(1776.9, 1), (1778.05, 10), (1779.1, 23)], BLUE, "Cook, 1768–1779"),
}


def pieces():
    return []


V = tlkit.view
V_IND = V(38, -12, 124, 38)
V_ATL = V(-85, -5, 5, 55)
V_AFR = V(-32, -42, 80, 42)
V_PAC = V(118, -52, 200, 20)
STOPS = [
    stop(1407, "Ming China sends Admiral Zheng He west in 1405, with a huge fleet and nearly 28,000 people. They follow old sea routes to India.", V_IND,
         [("city", 118.8, 32.06, "Nanjing"), ("city", 75.78, 11.25, "Calicut")]),
    stop(1433, "On seven voyages, until 1433, his fleets trade, collect tribute and sometimes fight. They reach Arabia and East Africa. Then the voyages stop.", V_IND,
         [("city", 56.46, 27.1, "Hormuz"), ("city", 40.12, -3.22, "Malindi")]),
    stop(1488.3, "Portugal looks for its own way to Asia's spices. In 1488 Bartolomeu Dias sails round the southern tip of Africa.", V_AFR,
         [("city", -9.14, 38.72, "Lisbon"), ("label", 18.5, -34.36, "Cape of Good Hope")]),
    stop(1492.95, "In 1492 Columbus sails west from Spain to find Asia, and lands on an island of the Taíno people in the Bahamas. Conquest and disease follow.", V_ATL,
         [("flag", -74.5, 24.05, "Guanahani")]),
    stop(1497.55, "In 1497 John Cabot, an Italian sailing for England, reaches North America. Vikings had been there 500 years before.", V_ATL,
         [("flag", -53.1, 48.7, "Newfoundland")]),
    stop(1498.45, "Vasco da Gama reaches India by sea in May 1498, with a pilot he took on in Malindi. Europe now has a sea route to Asia.", V_AFR,
         [("city", 40.12, -3.22, "Malindi"), ("flag", 75.78, 11.25, "Calicut")]),
    stop(1520.85, "In 1519 Magellan leaves Spain with five ships and about 270 men. A year later he finds a way past South America.", V(-85, -58, 5, 40),
         [("city", -6.35, 36.78, "Sanlúcar"), ("label", -70.9, -53.5, "Strait of Magellan")]),
    stop(1521.32, "They cross the Pacific, far wider than they thought. In April 1521 Magellan is killed on Mactan, fighting Lapulapu's people.", V(120, -40, 215, 35),
         [("battle", 124.0, 10.3, "Mactan")]),
    stop(1522.7, "Juan Sebastián Elcano brings one ship home in 1522, with 18 men. It's the first voyage right round the world.", V(-30, -42, 130, 42),
         [("flag", -6.35, 36.78, "Sanlúcar")]),
    stop(1643.5, "Abel Tasman, a Dutchman, reaches Tasmania and New Zealand in 1642. A clash with Māori leaves four of his men dead.", V_PAC,
         [("label", 146.8, -42.0, "Tasmania"), ("battle", 172.8, -40.75, "Golden Bay")]),
    stop(1770.9, "James Cook maps New Zealand and Australia's east coast, 1768–1771. He claims it for Britain. Its people have lived there for tens of thousands of years.", V(116, -54, 222, 14),
         [("flag", 151.2, -34.0, "Botany Bay"), ("city", -149.5, -17.6, "Tahiti")]),
    stop(1775.3, "On his second voyage his ships are the first known to cross the Antarctic Circle. There is no great, warm southern continent.", V(120, -75, 240, 10),
         [("label", -106.9, -71.1, "Farthest south")]),
    stop(1779.2, "In 1778–1779 Cook reaches Hawaii and looks for a way past Alaska. He is killed in a fight in Hawaii in February 1779.", V(165, -15, 240, 68),
         [("battle", -155.9, 19.48, "Kealakekua Bay")]),
    stop(1780, "These voyages joined the world's oceans into one map. For many of the people the ships met, they also brought conquest, slavery and disease.", V_AFR),
]
