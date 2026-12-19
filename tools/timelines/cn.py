"""China's provinces since 1949 (Timelines.md priority 2, kind A; the story, kind C, is china.py), 1949–1999, on China's
own map in Learning mode.

The People's Republic's founding (1949), with Jiangsu and Anhui each split into two regions along the Yangtze, Sichuan
into four, the Northeast into Liaodong and Liaoxi, and Heilongjiang and Songjiang; Hainan taken from the Republic of
China (1950); Tibet (the Battle of Chamdo, 1950, the Seventeen Point Agreement, 1951, the 1959 uprising and the Tibet
Autonomous Region, 1965); the provinces restored and merged (1952, 1954, 1955); the autonomous regions (Xinjiang 1955,
Guangxi and Ningxia 1958); Tianjin part of Hebei (1958–1967); Inner Mongolia cut up (1969–1979, a caption); Hainan
province (1988); Chongqing (1997); Hong Kong (1997) and Macau (1999).

Drawn with today's 33 parts (Taiwan isn't on China's map: it has its own): each part is shown in the unit that held
most of it then. Not drawn (captions only): the short-lived provinces whose land is now split between today's parts
(Pingyuan and Chahar to 1952, Suiyuan to 1954, Rehe and Xikang to 1955), Inner Mongolia's growth (1949–1956) and its
cutting up (1969–1979), the big cities run by the central government in 1949–1954 (Chongqing, Nanjing, Wuhan,
Shenyang and others), and Songjiang's south, which went to Jilin in 1954. The Yangtze, which split Jiangsu and Anhui
in 1949–1952, is drawn as a line (Natural Earth).

Dispute rules (Timelines.md): Taiwan isn't drawn. Tibet is "the Tibet Area, governed by the Dalai Lama's government
until 1959" (the Tibet Area: the People's Republic's own name for it), neither "part of" nor "not part of" the People's
Republic, and the captions say what happened without taking a side; the 1959 uprising has no toll (the figures given
are disputed: "1959 Tibetan uprising").

Facts from "History of the administrative divisions of China (1949–present)", "Provinces of China", "Pingyuan
Province", "Chahar Province", "Suiyuan", "Rehe Province", "Xikang Province", "Songjiang Province", "Liaodong Province",
"Liaoxi Province", "Ningxia", "Hainan", "Chongqing", "Tianjin", "Guangxi", "Xinjiang", "Inner Mongolia", "Tibet
Autonomous Region", "Battle of Chamdo", "Seventeen Point Agreement" and "1959 Tibetan uprising" (English Wikipedia),
all read 2026-12-19.
"""
import functools

import shapely
from shapely.geometry import LineString

import tlkit

TITLE = "China's provinces since 1949"
KIND = "parts"
MAP = "cn"
GROUP = "country"
SUBJECTS = ["CHN"]
MIN, MAX = 1949, 1999
WHO = "the People's Republic"
TWO_LINE = True
SPEED = 1100

UNITS = {
    "CHUAN": "Sichuan, split into four regions (east, west, south and north)",
    "SBN": "Jiangsu, split into two regions along the Yangtze (Subei and Sunan)",
    "WBN": "Anhui, split into two regions along the Yangtze (Wanbei and Wannan)",
    "LDX": "Liaodong and Liaoxi provinces (divided between them)",
    "HSJ": "Heilongjiang and Songjiang provinces (divided between them)",
    "SC": "Sichuan, with Chongqing",
    "HE": "Hebei, with Tianjin",
    "GS": "Gansu, with Ningxia",
    "GD": "Guangdong, with Hainan",
    "TIB": "the Tibet Area, governed by the Dalai Lama's government until 1959",
    "ROC": "the Republic of China",
    "UK": "British Hong Kong",
    "PT": "Portuguese Macau",
}
_1949 = [(1949, "@")]
PARTS = {
    "CN-BJ": _1949, "CN-SH": _1949, "CN-SX": _1949, "CN-SD": _1949, "CN-HA": _1949, "CN-SN": _1949, "CN-QH": _1949,
    "CN-ZJ": _1949, "CN-FJ": _1949, "CN-JX": _1949, "CN-HB": _1949, "CN-HN": _1949, "CN-GZ": _1949, "CN-YN": _1949,
    "CN-JL": _1949, "CN-NM": _1949, "CN-XJ": _1949, "CN-GX": _1949,
    "CN-HE": [(1949, "@"), (1958, "HE"), (1967, "@")],
    "CN-TJ": [(1949, "@"), (1958, "HE"), (1967, "@")],
    "CN-GS": [(1949, "@"), (1954, "GS"), (1958, "@")],
    "CN-NX": [(1949, "@"), (1954, "GS"), (1958, "@")],
    "CN-SC": [(1949, "CHUAN"), (1952, "SC"), (1997, "@")],
    "CN-CQ": [(1949, "CHUAN"), (1952, "SC"), (1997, "@")],
    "CN-JS": [(1949, "SBN"), (1952, "@")],
    "CN-AH": [(1949, "WBN"), (1952, "@")],
    "CN-LN": [(1949, "LDX"), (1954, "@")],
    "CN-HL": [(1949, "HSJ"), (1954, "@")],
    "CN-GD": [(1949, "GD"), (1988, "@")],
    "CN-HI": [(1949, "~ROC"), (1950, "GD"), (1988, "@")],
    "CN-XZ": [(1949, "TIB"), (1965, "@")],
    "CN-HK": [(1949, "~UK"), (1997, "@")],
    "CN-MO": [(1949, "~PT"), (1999, "@")],
}


@functools.cache
def _yangtze():
    import geopandas as gpd
    shp = next((tlkit.ROOT / "tools" / "downloads" / "features" / "ne_10m_rivers_lake_centerlines").glob("*.shp"))
    r = gpd.read_file(shp)
    return shapely.line_merge(shapely.unary_union(list(r[r["name"] == "Yangtze"].geometry)))


def LINES():
    P = tlkit.map_parts("cn")
    inside = lambda pid: tlkit.rounded(_yangtze().intersection(P[pid].buffer(-0.01)), 3)
    return [(1949, 1952, inside("CN-JS")), (1949, 1952, inside("CN-AH"))]


PAIRS = True  # (the map's file has no border pairs of its own)
STOPS = [
    (1949, "The People's Republic is founded; some provinces are split into regions"),
    (1950, "The army takes Hainan, and defeats Tibet's army at Chamdo"),
    (1951, "After Chamdo, Tibet's delegates sign an agreement accepting Chinese rule"),
    (1952, "Jiangsu, Anhui and Sichuan are reunited; Pingyuan and Chahar are dissolved"),
    (1954, "Liaoning is formed; Songjiang, Suiyuan and Ningxia merge into neighbours"),
    (1955, "Xinjiang becomes an autonomous region; Rehe and Xikang are dissolved"),
    (1958, "Guangxi and Ningxia become autonomous regions; Tianjin joins Hebei"),
    (1959, "An uprising in Tibet is crushed; the Dalai Lama flees to India"),
    (1965, "The Tibet Autonomous Region is set up"),
    (1967, "Tianjin is again a city under the central government"),
    (1969, "Parts of Inner Mongolia are given to its neighbours, until 1979"),
    (1988, "Hainan Island becomes a province, split from Guangdong"),
    (1997, "Chongqing becomes a city under the central government; Britain returns Hong Kong"),
    (1999, "Portugal returns Macau"),
]
CREDIT = "Dates: Wikipedia (\"History of the administrative divisions of China (1949–present)\" and others). Drawn with today's provinces; the Yangtze: Natural Earth."
NOTE = "Approximate: drawn with today's borders. Provinces now split between today's (Chahar, Suiyuan, Rehe, Xikang, Pingyuan) aren't drawn."
PREV, NEXT = "Previous change", "Next change"
