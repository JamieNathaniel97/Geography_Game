"""The settling of the Pacific, 3000 BC to AD 1300 (Timelines.md, "C. World stories", 17): a story on the time machine's map.

Routes: drawn by hand between the island groups in the order they are thought to have been settled; the ways and the dates are approximate and debated.

Facts: English Wikipedia, in my own words: "Polynesia", "Polynesians", "Lapita culture", "Polynesian navigation", "Hōkūleʻa", "Rapa Nui people", "Māori history", "Moriori".
"""
import tlkit
from worldstory import route, stop

TITLE = "The settling of the Pacific"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "world", []
MIN, MAX = -3000, 1977
CREDIT = "Routes drawn by hand; approximate."
NOTE = "Approximate: the dates and ways are still debated."

HOLDERS = {}
OLD, LAPITA, EAST = "#e0a526", "#e8743b", "#4fb3e8"


def _r(pts, at, col, name, **k):
    return route(pts, at, col, name, kind="arrow", sea=True, slim=True, **k)


# (the long voyages in East Polynesia went on till about 1300, and a little after: to=1350; Hōkūleʻa set off from Honolua Bay, Maui)
ROUTES = {
    "taiwan": _r([(121.2, 22.4), (121.4, 18.9), (125.6, 12.0), (126.2, 6.0)], [(-3000, 1), (-2000, 4)], OLD, "From Taiwan, 3000–1500 BC"),
    "west": _r([(126.2, 6.0), (122.0, 2.6), (118.4, -2.0), (113.0, -5.6)], [(-2000, 1), (-1500, 4)], OLD, "From Taiwan, 3000–1500 BC"),
    "newguinea": _r([(126.2, 6.0), (130.0, 1.0), (140.0, -1.4), (150.2, -3.4)], [(-2000, 1), (-1500, 4)], OLD, "From Taiwan, 3000–1500 BC"),
    "marianas": _r([(125.6, 12.0), (144.9, 13.6)], [(-1700, 1), (-1500, 2)], OLD, "From Taiwan, 3000–1500 BC"),
    "lapita": _r([(150.2, -3.4), (155.0, -8.0), (163.0, -11.0), (167.6, -15.8), (177.0, -17.4), (-175.0, -21.0), (-172.2, -13.9)], [(-1500, 1), (-1100, 4), (-900, 7)], LAPITA, "The Lapita people, 1500–900 BC"),
    "newcaledonia": _r([(167.6, -15.8), (165.6, -21.0)], [(-1100, 1), (-1000, 2)], LAPITA, "The Lapita people, 1500–900 BC"),
    "tahiti": _r([(-172.2, -13.9), (-159.8, -21.0), (-149.5, -17.4)], [(1000, 1), (1100, 3)], EAST, "East Polynesia, AD 1000–1300", to=1350),
    "marquesas": _r([(-149.5, -17.4), (-140.1, -8.9)], [(1100, 1), (1150, 2)], EAST, "East Polynesia, AD 1000–1300", to=1350),
    "hawaii": _r([(-140.1, -8.9), (-155.0, 19.0)], [(1150, 1), (1220, 2)], EAST, "East Polynesia, AD 1000–1300", to=1350),
    "rapanui": _r([(-149.5, -17.4), (-134.9, -23.1), (-109.4, -27.1)], [(1150, 1), (1210, 3)], EAST, "East Polynesia, AD 1000–1300", to=1350),
    "aotearoa": _r([(-149.5, -17.4), (-159.8, -21.4), (175.8, -36.6)], [(1250, 1), (1290, 3)], EAST, "East Polynesia, AD 1000–1300"),
    "chatham": _r([(177.0, -40.0), (-176.6, -43.8)], [(1400, 1), (1500, 2)], EAST, "East Polynesia, AD 1000–1300"),
    "hokulea": _r([(-156.67, 21.05), (-149.5, -17.2)], [(1976.3, 1), (1976.42, 2)], "#ffffff", "Hōkūleʻa, 1976", dot=True),
}


def pieces():
    return []


V = tlkit.view
V_W = V(108, -26, 160, 30)
V_LAP = V(142, -32, 196, 6)
V_ALL = V(140, -48, 255, 28)
STOPS = [
    stop(-2900, "About 5,000 years ago, farmers and sailors from Taiwan begin to settle the islands to the south. Their descendants will cross half the globe.", V_W, [("label", 121.0, 23.7, "Taiwan")]),
    stop(-1500, "By about 1500 BC they've reached Indonesia and the seas round New Guinea, where people have already lived for tens of thousands of years.", V_W, [("label", 144.0, -6.0, "New Guinea")]),
    stop(-900, "The Lapita people, known by their patterned pots, sail out of sight of land. By about 900 BC they've reached Fiji, Tonga and Samoa.", V_LAP,
         [("city", 178.0, -17.8, "Fiji"), ("city", -175.20, -21.2, "Tonga"), ("city", -172.00, -13.8, "Samoa")]),
    stop(900, "Then the long voyages stop for well over a thousand years. In Tonga and Samoa, Polynesian languages and ways of life take shape.", V_LAP, [("city", -175.20, -21.2, "Tonga"), ("city", -172.00, -13.8, "Samoa")]),
    stop(1150, "From about AD 1000 people sail east again, in big double canoes, to the Cook Islands, Tahiti and the Marquesas.", V_ALL, [("city", -149.50, -17.6, "Tahiti"), ("city", -140.10, -8.9, "Marquesas")]),
    stop(1230, "They find Hawaii and tiny Rapa Nui (Easter Island), thousands of kilometres away. They steer by stars, swells, winds and birds.", V_ALL,
         [("city", -155.50, 19.6, "Hawaii"), ("star", -109.40, -27.1, "Rapa Nui")]),
    stop(1300, "In about 1300 they reach Aotearoa, New Zealand, the last big land on Earth to be settled. These are the ancestors of the Māori.", V_ALL, [("star", 174.8, -38.5, "Aotearoa")]),
    stop(1500, "They probably met South Americans too: sweet potatoes, from there, grew on Pacific islands before Europeans came. From New Zealand, people settle the Chatham Islands.", V_ALL, [("city", -176.60, -43.9, "Chatham Islands")]),
    stop(1976.5, "In 1976 the canoe Hōkūleʻa sails from Hawaii to Tahiti with no instruments, and shows how it was done.", V_ALL, [("city", -149.50, -17.6, "Tahiti"), ("city", -157.90, 21.3, "Honolulu")]),
]
