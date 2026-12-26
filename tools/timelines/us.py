"""How the United States grew (Timelines.md priority 3, "USA": extended "with B: the Louisiana Purchase, Florida, Texas, the
Oregon Treaty, the Mexican Cession, Gadsden, Alaska 1867, Hawaii 1898"), 1783–1959, on the US's own map in Learning mode.

Until 2026-12-26 this was a "parts" timeline that lit each state in the year it joined, over one sand colour. Now each state
is cut where the old borders ran (SUBS, as New Zealand's and Brazil's are): land is dark grey until it was the US's, sand
until it was a state, and lit when either changed. The years states joined are still their cards' (data/states.json): for the
first 13, the year each accepted the constitution. It starts in 1783, with the treaty that ended the War of Independence.

Shapes: the map's states, cut along the borders in tools/usalands.py (hand-drawn from the treaties' words and the
watersheds, and Natural Earth's rivers). Their areas are close to the official ones (US Geological Survey): the Louisiana
Purchase 823,900 square miles (827,200), the Red River's basin 47,200 (46,250), Oregon 286,900 (285,600), the Mexican Cession
522,900 (529,000), Texas with its claims 384,700 (388,700). The Gadsden Purchase is drawn from 32°22' north, the line Mexico
kept to, as on Mexico's timeline (36,900; the official 29,640 counts from the line the US had claimed, half a degree south).
The lines of disputes: Spain's claim up to the Yazoo's mouth, 32°28' north (until 1795); Britain's to the north of Maine, from
Mars Hill along the watershed of the Saint John (until 1842; the US kept about 18,000 km², as drawn); the Nueces River.

Dates: the table in "Territorial evolution of the United States" (English Wikipedia), checked against its articles on each
treaty, purchase and state, read 2026-12-26. A treaty counts from the year it was signed (Gadsden 1853, as on Mexico's
timeline; Oregon shared from 1818), but Florida from the year Spain handed it over (1821).

Not drawn: the states' own claims in the west (given up 1784–1802), the territories and their borders, Vermont's and Franklin's
quarrels, the strip by the Sabine that Spain claimed (until 1821), the corner of Montana by the St Mary River (Britain's until
1818), the Arrowhead of Minnesota (disputed until 1842), the San Juan Islands (until 1872), Nevada's growth in 1866 and
1867, and all the land beyond this map: Puerto Rico, Guam, the Philippines, Samoa, the Virgin Islands and the Marianas, the
land given up north of 49° in 1818, and the north of the Oregon Country.
"""
import functools

import shapely
from shapely.geometry import Polygon, box

import tlkit
import usalands

TITLE = "How the United States grew"
KIND = "land"
MAP = "us"
GROUP = "country"
SUBJECTS = ["USA"]
MIN, MAX = 1783, 2024
INTRO = "Drag back through US history"
WHO, WHOSE = "the US", "the US's"
NOTE = "Approximate: drawn with today's state borders. Whatever the treaties said, much of the land was still its Native peoples'."
SPEED = 1100
TWO_LINE = True
UNFORMED, OTHERS = "Not yet a state", "Not yet US land"
BECAME = "A state from"
LIT = True
HOLDERS = {}
PARTS = {}
CREDIT = "Dates: Wikipedia. Rivers: Natural Earth. Flags: Wikimedia Commons."

# ----- how the land was gained (on the card of land that wasn't yet a state) -----
GAINS = {
    "br": "from Britain, by the treaty of 1783 that ended the War of Independence",
    "vt": "it joined in 1791, the first after the original 13. New York, which had claimed it, was paid 30,000 dollars",
    "spl": "from France, in 1803: the Louisiana Purchase, for 15 million dollars. Spain had held it until three weeks before",
    "red": "from Britain, by the treaty of 1818 that made 49° north the border",
    "wf": "from Spain. The US said that France had sold it this land with Louisiana, and took Baton Rouge in 1810 and Mobile in 1813",
    "fl": "from Spain, by a treaty signed in 1819 and in force from 1821",
    "tx": "the Republic of Texas joined in December 1845",
    "txc": "from Mexico, by the treaty of 1848. Texas had claimed it too, and sold its claim to the US in 1850, for 10 million dollars",
    "ore": "by the Oregon Treaty with Britain, in 1846",
    "mx": "from Mexico, by the treaty of 1848 that ended their war; the US paid 15 million dollars",
    "gad": "from Mexico, for 10 million dollars: the Gadsden Purchase, signed in December 1853. The US wanted it for a railway",
    "ak": "from Russia, in 1867, for 7.2 million dollars",
    "hi": "in 1898. Its queen had been overthrown in 1893, with help from US marines; the US apologised for that in 1993",
}
_NAMES = {"AL": "Alabama", "AK": "Alaska", "AZ": "Arizona", "AR": "Arkansas", "CA": "California", "CO": "Colorado", "CT": "Connecticut",
          "DE": "Delaware", "FL": "Florida", "GA": "Georgia", "HI": "Hawaii", "ID": "Idaho", "IL": "Illinois", "IN": "Indiana", "IA": "Iowa",
          "KS": "Kansas", "KY": "Kentucky", "LA": "Louisiana", "ME": "Maine", "MD": "Maryland", "MA": "Massachusetts", "MI": "Michigan",
          "MN": "Minnesota", "MS": "Mississippi", "MO": "Missouri", "MT": "Montana", "NE": "Nebraska", "NV": "Nevada",
          "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico", "NY": "New York", "NC": "North Carolina", "ND": "North Dakota",
          "OH": "Ohio", "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania", "RI": "Rhode Island", "SC": "South Carolina",
          "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas", "UT": "Utah", "VT": "Vermont", "VA": "Virginia", "WA": "Washington",
          "WV": "West Virginia", "WI": "Wisconsin", "WY": "Wyoming"}
UNITS = {
    **_NAMES,
    "VTR": "the Vermont Republic, which ran itself, though New York claimed it",
    "SPL": "Louisiana, Spain's then (France's again from 1800, on paper)",
    "SPF": "West Florida, Spain's",
    "SPE": "East and West Florida, Spain's",
    "BR": "Rupert's Land, Britain's",
    "NSP": "New Spain, much of it only on paper",
    "MX": "Mexico",
    "TXR": "the Republic of Texas",
    "NWC": "land that Britain and Spain claimed, and later Russia and the US",
    "ORE": "the Oregon Country, shared by Britain and the US",
    "RU": "Russian America",
    "HK": "the Hawaiian islands: one kingdom from 1810, and a republic from 1894",
}
SELF = {k: k for k in _NAMES}


def _first(k, y):
    return [(1783, k), (y, k)]


# (the land's changes before it was a state)
_BR = [(1783, None)]
_SPL = [(1783, "~SPL"), (1803, None)]
_MX = [(1783, "~NSP"), (1821, "~MX"), (1848, None)]
_ORE = [(1783, "~NWC"), (1818, "~ORE"), (1846, None)]
_GAD = [(1783, "~NSP"), (1821, "~MX"), (1853, None)]
_RED = [(1783, "~BR"), (1818, None)]
# {piece: (state, its name on the card, its units, how it was gained)}
SUBS = {
    # the first 13 (and the land that was part of them), by the year each accepted the constitution
    **{k: (k, _NAMES[k], _first(k, y)) for y, ks in {1787: "DE PA NJ", 1788: "GA CT MA MD SC NH VA NY", 1789: "NC", 1790: "RI"}.items() for k in ks.split()},
    "ME": ("ME", "Maine", [*_first("MA", 1788), (1820, "ME")]),
    "KY": ("KY", "Kentucky", [*_first("VA", 1788), (1792, "KY")]),
    "WV": ("WV", "West Virginia", [*_first("VA", 1788), (1863, "WV")]),
    "TN": ("TN", "Tennessee", [*_first("NC", 1789), (1790, None), (1796, "TN")], "br"),
    "VT": ("VT", "Vermont", [(1783, "~VTR"), (1791, "VT")], "vt"),
    # the rest of the United States of 1783
    **{k: (k, _NAMES[k], [*_BR, (y, k)], "br") for k, y in {"OH": 1803, "IN": 1816, "IL": 1818, "MI": 1837, "WI": 1848}.items()},
    "MS": ("MS", "all but the coast (Jackson)", [*_BR, (1817, "MS")], "br"),
    "AL": ("AL", "all but the coast (Montgomery)", [*_BR, (1819, "AL")], "br"),
    "MN": ("MN", "the east (St Paul)", [*_BR, (1858, "MN")], "br"),
    # the Louisiana Purchase
    **{k: (k, _NAMES[k], [*_SPL, (y, k)], "spl") for k, y in {"AR": 1836, "IA": 1846, "NE": 1867}.items()},
    "LA": ("LA", "all but the east (New Orleans)", [*_SPL, (1812, "LA")], "spl"),
    "MO": ("MO", "all but the north-west", [*_SPL, (1821, "MO")], "spl"),
    "MO-P": ("MO", "the north-west (St Joseph)", [*_SPL, (1837, "MO")], "spl"),
    "KS": ("KS", "all but the south-west (Topeka)", [*_SPL, (1861, "KS")], "spl"),
    "CO": ("CO", "the north-east (Denver)", [*_SPL, (1876, "CO")], "spl"),
    "MN-W": ("MN", "the south-west (Rochester)", [*_SPL, (1858, "MN")], "spl"),
    "ND": ("ND", "the south and west (Bismarck)", [*_SPL, (1889, "ND")], "spl"),
    "SD": ("SD", "all but the north-east corner", [*_SPL, (1889, "SD")], "spl"),
    "MT": ("MT", "the middle and east (Helena)", [*_SPL, (1889, "MT")], "spl"),
    "WY": ("WY", "the north and east (Cheyenne)", [*_SPL, (1890, "WY")], "spl"),
    "OK": ("OK", "all but the Panhandle", [*_SPL, (1907, "OK")], "spl"),
    # the Red River's basin, from Britain
    "MN-R": ("MN", "the north-west (Moorhead)", [*_RED, (1858, "MN")], "red"),
    "ND-R": ("ND", "the north and east (Fargo)", [*_RED, (1889, "ND")], "red"),
    "SD-R": ("SD", "the north-east corner", [*_RED, (1889, "SD")], "red"),
    # the Floridas
    "LA-E": ("LA", "the east (Baton Rouge)", [(1783, "~SPF"), (1810, None), (1812, "LA")], "wf"),
    "MS-S": ("MS", "the coast (Biloxi)", [(1783, "~SPF"), (1813, None), (1817, "MS")], "wf"),
    "AL-S": ("AL", "the coast (Mobile)", [(1783, "~SPF"), (1813, None), (1819, "AL")], "wf"),
    "FL": ("FL", "Florida", [(1783, "~SPE"), (1821, None), (1845, "FL")], "fl"),
    # Texas, and what it claimed
    "TX": ("TX", "Texas", [(1783, "~NSP"), (1821, "~MX"), (1836, "~TXR"), (1845, "TX")], "tx"),
    "KS-T": ("KS", "the south-west (Liberal)", [*_MX, (1861, "KS")], "txc"),
    "CO-T": ("CO", "the middle (Trinidad)", [*_MX, (1876, "CO")], "txc"),
    "WY-T": ("WY", "the south (Saratoga)", [*_MX, (1890, "WY")], "txc"),
    "OK-T": ("OK", "the Panhandle (Guymon)", [*_MX, (1907, "OK")], "txc"),
    "NM-E": ("NM", "the east (Santa Fe)", [*_MX, (1912, "NM")], "txc"),
    # the Oregon Country
    **{k: (k, _NAMES[k], [*_ORE, (y, k)], "ore") for k, y in {"OR": 1859, "WA": 1889, "ID": 1890}.items()},
    "MT-W": ("MT", "the west (Missoula)", [*_ORE, (1889, "MT")], "ore"),
    "WY-W": ("WY", "the west (Jackson)", [*_ORE, (1890, "WY")], "ore"),
    # the Mexican Cession, and the Gadsden Purchase
    **{k: (k, _NAMES[k], [*_MX, (y, k)], "mx") for k, y in {"CA": 1850, "NV": 1864, "UT": 1896}.items()},
    "CO-W": ("CO", "the west (Grand Junction)", [*_MX, (1876, "CO")], "mx"),
    "WY-S": ("WY", "the south-west (Rock Springs)", [*_MX, (1890, "WY")], "mx"),
    "NM": ("NM", "the west (Gallup)", [*_MX, (1912, "NM")], "mx"),
    "AZ": ("AZ", "all but the south (Phoenix)", [*_MX, (1912, "AZ")], "mx"),
    "NM-G": ("NM", "the south-west (Deming)", [*_GAD, (1912, "NM")], "gad"),
    "AZ-G": ("AZ", "the south (Tucson)", [*_GAD, (1912, "AZ")], "gad"),
    "AK": ("AK", "Alaska", [(1783, "~RU"), (1867, None), (1959, "AK")], "ak"),
    "HI": ("HI", "Hawaii", [(1783, "~HK"), (1898, None), (1959, "HI")], "hi"),
}
# {state: [(piece, the areas of tools/usalands.py it is in), ...]}, in order: what's left is the piece named after the state
CUTS = {
    "MN": [("MN", "mn_east"), ("MN-R", "red"), ("MN-W", None)], "ND": [("ND-R", "red")], "SD": [("SD-R", "red")],
    "LA": [("LA-E", "wflorida")], "MS": [("MS-S", "wflorida")], "AL": [("AL-S", "wflorida")],
    "KS": [("KS-T", "spain")], "OK": [("OK-T", "spain")], "MT": [("MT-W", "oregon montana")],
    "WY": [("WY-W", "oregon"), ("WY-T", "spain claim"), ("WY-S", "spain")], "CO": [("CO-T", "spain claim"), ("CO-W", "spain")],
    "NM": [("NM-G", "gila"), ("NM-E", "claim")], "AZ": [("AZ-G", "gila")], "MO": [("MO-P", "platte")],
}
# Britain's claim in Maine: from Mars Hill, west along the watershed between the Saint John's rivers and the Penobscot's
_MARS_HILL = [(-67.6, 46.52), (-68.0, 46.5), (-68.3, 46.38), (-68.65, 46.36), (-68.95, 46.3), (-69.15, 46.36), (-69.4, 46.2), (-69.7, 46.1), (-69.95, 45.93), (-70.4, 45.85), (-71.2, 46.6), (-69, 48), (-67, 48)]
# the Nueces River: Mexico said that Texas ended there
_NUECES = [(-97.0, 27.75), (-97.4, 27.84), (-97.75, 27.95), (-98.1, 28.2), (-98.5, 28.45), (-98.9, 28.42), (-99.25, 28.3), (-99.5, 28.45), (-99.75, 28.75), (-99.83, 29.2), (-100.0, 29.6), (-100.2, 29.95),
           (-100.45, 30.0), (-101.4, 29.77), (-101.4, 29.0), (-100, 26), (-97, 25)]


@functools.cache
def _parts():
    return tlkit.map_parts("us")


@functools.cache
def sub_shapes():
    # (the Platte Purchase: west of the Kansas river's mouth. In Montana the Divide is the border with Idaho, south of 45.69° N)
    A = usalands.areas() | {"platte": box(-96.0, 39.1, -94.6, 41), "montana": box(-117, 45.685, -110, 49.5)}
    out = {}
    for state in _NAMES:
        rest = _parts()[state]
        for pid, keys in CUTS.get(state, []):
            if keys is None:
                break
            cut = functools.reduce(lambda g, k: g.intersection(A[k]), keys.split(), rest)
            out[pid] = tlkit.polygonal(cut)
            rest = tlkit.polygonal(rest.difference(cut))
        out["MN-W" if state == "MN" else state] = rest
    if set(out) != set(SUBS):
        raise SystemExit(f"us: pieces and shapes differ: {sorted(set(out) ^ set(SUBS))}")
    return out


@functools.cache
def lands():
    """{piece: shape} of the land in dispute"""
    P, S = _parts(), sub_shapes()
    south = [P[k] for k in ("SC", "MS", "FL", "AL", "GA", "LA", "TX", "VA", "AR", "NC", "TN")]
    return {
        "yazoo": tlkit.polygonal(tlkit.union(S["MS"], S["AL"]).intersection(box(-92, 30.9, -84.9, 32 + 28 / 60))),
        "maine": tlkit.polygonal(P["ME"].intersection(Polygon(_MARS_HILL))),
        "oregon": tlkit.union(*[S[k] for k in ("OR", "WA", "ID", "MT-W", "WY-W")]),
        "nueces": tlkit.polygonal(P["TX"].intersection(Polygon(_NUECES))),
        "claim": tlkit.union(*[S[k] for k in ("NM-E", "CO-T", "WY-T", "KS-T", "OK-T")]),
        "south": tlkit.union(*south),
    }


def pieces():
    L = lands()

    def P(pid, name, held, fr, claim):
        return tlkit.piece(pid, name, L[pid], [held], clip=False, tol=0.006, gone=1, **{"from": fr, "as": claim})
    return [
        P("yazoo", "Between 31° north and the Yazoo's mouth", (1783, 1795),
          "Britain had moved West Florida's border up to here, and Spain, which got West Florida back in 1783, wanted all of it. Spain gave way in "
          "the treaty of October 1795", "Claimed by Spain too"),
        P("maine", "The north of Maine", (1783, 1842),
          "the treaty of 1783 was unclear about the border here. Woodcutters and militia of both sides nearly came to war in 1839. The treaty of "
          "August 1842 gave the US rather more than half of the land in dispute", "Claimed by Britain too"),
        P("oregon", "The Oregon Country", (1818, 1846),
          "open to both by the treaty of 1818. Its north, up to 54°40', is off this map. From the early 1840s thousands of Americans came on the "
          "Oregon Trail, and in June 1846 the two countries split it at 49° north", "Claimed by Britain too"),
        P("nueces", "Between the Nueces and the Rio Grande", (1845, 1848),
          "Mexico had never accepted that Texas was independent, and said that even Texas ended at the Nueces. American troops, sent to the Rio "
          "Grande in 1846, were attacked there, and the US declared war", "Claimed by Mexico too"),
        P("claim", "The rest of what Texas claimed", (1845, 1848),
          "Texas had claimed all the land up to the Rio Grande's east bank since 1836, but Mexico held it, with its old capital, Santa Fe. American "
          "troops took it in August 1846", "Claimed by the US"),
        P("south", "The Confederate States", (1861, 1865),
          "eleven southern states that left the Union between December 1860 and June 1861, above all to keep slavery. No country recognised them. "
          "West Virginia left Virginia to stay in the Union", "Claimed by the Confederacy"),
    ]


F = lambda *fl: {"f": [list(x) for x in fl]}  # noqa: E731
_US = "the United States"
STOPS = [
    (1783, "Britain accepts US independence, and land to the Mississippi", F(("us-1777", _US))),
    (1787, "Delaware, Pennsylvania and New Jersey are first to accept the constitution"),
    (1788, "Eight more states accept it: enough to bring it into force"),
    (1789, "North Carolina follows. George Washington is the first president"),
    (1790, "Rhode Island is the last of the 13. North Carolina gives up Tennessee"),
    (1791, "Vermont, which has run itself since 1777, becomes the 14th state"),
    (1792, "Kentucky splits from Virginia as the 15th state"),
    (1795, "Spain gives up its claim north of 31°, and opens the Mississippi", F(("us-1795", _US))),
    (1796, "Tennessee is the 16th state"),
    (1803, "France sells Louisiana, doubling the US in size. Ohio is the 17th state"),
    (1810, "Settlers drive Spain from Baton Rouge, and the US annexes the land around it"),
    (1812, "Louisiana is the 18th state. War with Britain begins"),
    (1813, "In the war, US troops take Mobile from Spain, Britain's ally"),
    (1816, "Indiana is the 19th state"),
    (1817, "Mississippi is the 20th state"),
    (1818, "Britain agrees on 49° north, and to share Oregon. Illinois is the 21st state", F(("us-1818", _US))),
    (1819, "Alabama is the 22nd state"),
    (1820, "Maine splits from Massachusetts: a free state, to balance slave-owning Missouri"),
    (1821, "Spain hands over Florida. Missouri is the 24th state; Mexico is independent"),
    (1830, "A law to move Native peoples beyond the Mississippi: thousands die on the way"),
    (1836, "Texas breaks away from Mexico. Arkansas is the 25th state", F(("texas-1836", "the Republic of Texas"))),
    (1837, "Michigan is the 26th state. Missouri gains its north-west corner", F(("us-1837", _US))),
    (1842, "Britain and the US settle the border of Maine, which both had claimed"),
    (1845, "Florida is the 27th state, and Texas the 28th, though Mexico still claims it"),
    (1846, "Oregon is split with Britain at 49° north. War with Mexico. Iowa is the 29th"),
    (1848, "Mexico, beaten in war, loses its north, with California. Wisconsin is the 30th", F(("us-1848", _US))),
    (1850, "After a gold rush, California is the 31st state. Texas sells its claims"),
    (1853, "The Gadsden Purchase: Mexico sells the south of Arizona, for a railway"),
    (1858, "Minnesota is the 32nd state"),
    (1859, "Oregon is the 33rd state"),
    (1861, "Civil War: 11 southern states leave, to keep slavery. Kansas is the 34th", F(("us-1861", _US))),
    (1863, "West Virginia splits from Virginia, to stay in the Union: the 35th state"),
    (1864, "Nevada is the 36th state"),
    (1865, "The Union wins the war, and slavery is abolished"),
    (1867, "Russia sells Alaska. Nebraska is the 37th state", F(("us-1867", _US))),
    (1876, "Colorado is the 38th state, 100 years after independence was declared"),
    (1889, "Four new states in ten days: North and South Dakota, Montana, Washington"),
    (1890, "Idaho and Wyoming make 44"),
    (1896, "Utah is the 45th state", F(("us-1896", _US))),
    (1898, "The US annexes Hawaii, five years after helping to overthrow its queen"),
    (1907, "Oklahoma, much of it once promised to Native peoples, is the 46th state"),
    (1912, "New Mexico and Arizona complete the mainland's 48 states", F(("us-1912", _US))),
    (1959, "Alaska and Hawaii make 50", F(("us-1959", _US))),
]
