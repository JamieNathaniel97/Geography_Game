"""How Canada grew (Timelines.md priority 2, kind A): the provinces and territories forming and joining, 1867–1999, on
Canada's own map in Learning mode.

Confederation (1867) joined Ontario, Quebec, Nova Scotia and New Brunswick. Britain's Hudson's Bay lands became the
North-West Territories in 1870, with Manitoba as a small square; then British Columbia (1871), Prince Edward Island
(1873), Yukon (1898), Alberta and Saskatchewan (1905), Newfoundland (1949) and Nunavut (1999). Ontario, Quebec and
Manitoba were smaller at first: their old northern borders are drawn as lines (approximate, by hand), to 1889 or 1898,
and 1912, when they reached their borders of today.

Facts from "Territorial evolution of Canada" (English Wikipedia, 2026-12-19): the 1867 border along the height of land
north of the Great Lakes and the St. Lawrence, Manitoba's 1870 square (96°–99° W, 49°–50°30′ N), its 1881 growth (to
about 52°50′ N), Ontario's 1889 border (the Lake of the Woods and the Albany River), Quebec's 1898 border (the Eastmain
River) and the 1912 extensions.
"""
import shapely
from shapely.geometry import LineString

import tlkit

TITLE = "How Canada grew"
KIND = "parts"
MAP = "ca"
GROUP = "country"
SUBJECTS = ["CAN"]
MIN, MAX = 1867, 1999
WHO = "Canada"
TWO_LINE = True

HBC = [(1867, "~HBC"), (1870, "NWT")]
PARTS = {
    "ON": [(1867, "@")], "QC": [(1867, "@")], "NS": [(1867, "@")], "NB": [(1867, "@")],
    "MB": [(1867, "~HBC"), (1870, "@")],
    "BC": [(1867, "~BCC"), (1871, "@")],
    "PE": [(1867, "~PEC"), (1873, "@")],
    "YT": HBC + [(1898, "@")],
    "AB": HBC + [(1905, "@")], "SK": HBC + [(1905, "@")],
    "NT": HBC + [(1999, "@")], "NU": HBC + [(1999, "@")],  # (the Arctic islands were Britain's until 1880)
    "NL": [(1867, "~NFC"), (1949, "@")],
}
UNITS = {
    "HBC": "Britain's: Rupert's Land (the Hudson's Bay Company's) and the North-Western Territory",
    "BCC": "the British colony of British Columbia",
    "PEC": "the British colony of Prince Edward Island",
    "NFC": "Newfoundland, a British colony (a dominion from 1907)",
    "NWT": "the North-West Territories",
}

# ----- the old borders inside today's provinces (approximate) -----
# 1867: the height of land between the Great Lakes and St. Lawrence and Hudson Bay, from the Pigeon River east
HEIGHT_ON = [(-89.6, 48.05), (-89.6, 48.8), (-89.0, 49.6), (-88.3, 50.2), (-87.3, 50.0), (-86.2, 49.6), (-85.3, 49.2),
             (-84.3, 48.6), (-83.2, 48.0), (-82.0, 47.8), (-80.8, 47.9), (-79.4, 48.0)]
HEIGHT_QC = [(-79.6, 48.0), (-78.5, 48.1), (-77.5, 48.0), (-76.5, 48.3), (-75.5, 48.6), (-74.8, 49.3), (-74.0, 49.8),
             (-73.0, 50.2), (-72.0, 50.5), (-71.0, 50.9), (-70.0, 51.3), (-69.0, 51.8), (-68.0, 52.3), (-67.0, 52.6),
             (-66.0, 52.4), (-65.0, 52.1), (-63.0, 52.0), (-57.0, 52.0)]
# 1870–1881: Manitoba's square
MB_1870 = [(-99.0, 48.9), (-99.0, 50.5), (-96.0, 50.5), (-96.0, 48.9)]
# 1881–1912: Manitoba's northern border
MB_1881 = [(-102.2, 52.83), (-95.0, 52.83)]
# 1889–1912: Ontario's: the English River and Lac Seul, Lake St. Joseph and the Albany River, to James Bay
ALBANY = [(-95.3, 50.05), (-94.0, 50.1), (-93.0, 50.15), (-92.2, 50.3), (-91.2, 50.65), (-90.4, 51.05), (-89.2, 51.2),
          (-88.0, 51.35), (-86.7, 51.6), (-85.5, 51.45), (-84.4, 51.55), (-83.3, 51.9), (-82.4, 52.1), (-81.5, 52.25)]
# 1898–1912: Quebec's: the Eastmain River from James Bay to its source, then east
EASTMAIN = [(-79.0, 52.25), (-77.5, 52.2), (-76.5, 52.25), (-75.5, 52.3), (-74.5, 52.2), (-73.3, 52.4), (-72.3, 52.6),
            (-71.0, 52.8), (-69.5, 52.9), (-68.0, 52.9), (-66.5, 52.9)]


def LINES():
    P = tlkit.map_parts("ca")
    inside = lambda pts, *ids: tlkit.rounded(LineString(pts).intersection(tlkit.union(*(P[i] for i in ids)).buffer(-0.01)), 3)
    return [
        (1867, 1889, inside(HEIGHT_ON, "ON")),
        (1867, 1898, inside(HEIGHT_QC, "QC")),
        (1870, 1881, inside(MB_1870, "MB")),
        (1881, 1912, inside(MB_1881, "MB")),
        (1889, 1912, inside(ALBANY, "ON")),
        (1898, 1912, inside(EASTMAIN, "QC")),
    ]


PAIRS = True  # (the map's file has no border pairs of its own)
STOPS = [
    (1867, "Confederation: Ontario, Quebec, Nova Scotia and New Brunswick, smaller than today"),
    (1870, "Britain's Hudson's Bay lands join as the North-West Territories; Manitoba is a small square"),
    (1871, "British Columbia joins"),
    (1873, "Prince Edward Island joins"),
    (1880, "Britain hands Canada the Arctic islands"),
    (1881, "Manitoba grows west, north and east"),
    (1889, "Ontario reaches west to the Lake of the Woods and north to the Albany River"),
    (1898, "The Klondike Gold Rush: Yukon becomes a territory; Quebec grows north"),
    (1905, "Alberta and Saskatchewan become provinces"),
    (1912, "Manitoba, Ontario and Quebec reach north to their borders of today"),
    (1927, "London's Privy Council draws Labrador's border, in Newfoundland's favour"),
    (1949, "Newfoundland, with Labrador, joins as the tenth province"),
    (1999, "Nunavut is made from the eastern Northwest Territories"),
]
CREDIT = "Dates: \"Territorial evolution of Canada\" (Wikipedia). The old borders inside provinces are approximate."
NOTE = "Approximate: drawn with today's borders."
PREV, NEXT = "Previous change", "Next change"
