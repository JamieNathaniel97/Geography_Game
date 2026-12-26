"""How New Zealand's regions formed (Timelines.md priority 3, "New Zealand", kind A: "colony; provinces 1853–76; abolition 1876"), 1840–1992, on New Zealand's own map in Learning mode.

The old provinces followed straight lines and rivers (the 39th parallel, "a right line" from Pipiriki to the mouth of the Pātea) and not today's regions, so the regions are cut along the provinces' own limits (SUBS, as the
Philippines' regions are), and each region's card says which of its ends was in which province.

The limits, word for word in the government's gazettes (out of copyright; read 2026-12-26 at gazette.howison.co.nz): New Ulster and New Munster, "a line commencing at the centre of the mouth of the river Patea ... and running thence due East"
(New Ulster Gazette, 14 March 1848, p. 33); the six provinces (New Munster Gazette, 28 February 1853, pp. 41–42; Stewart Island and Ruapuke were left out of Otago); Hawke's Bay (New Zealand Gazette 1858, no. 28, p. 137); Marlborough
(1859, no. 32, p. 231); Southland (1861, no. 18, p. 93: from the Mataura to the Waiau, less than today's region). Westland was the part of Canterbury west of the divide, and Canterbury's border with Otago is the one settled in 1861 (Wikipedia, "Otago Province").
Where they name a river it is Natural Earth's; places on the way (Eyre Peak, Tophouse, Barefell Pass, Harper Pass...) are where the New Zealand Gazetteer (Land Information New Zealand) puts them. Two points were vague: where the 39th parallel cut
"the Ngahuihuinga or Tupua" and where the Taumatamahoe path met the Whanganui. The lines there are the ones that today's land districts still follow (they fit the gazetteer's places best at 175.2° east and at Pipiriki).
Checked against the provincial districts' areas (they add up to the New Zealand Official Year-book 1906's 44,468 square miles for the North Island and 59,190 for the others): within 6% for all but Taranaki (9,800 km² here; 8,570 in the old book, whose inland border had hardly been
surveyed).

Facts and dates from English Wikipedia, in my own words, read 2026-12-26: "Provinces of New Zealand" (in force 17 January 1853; Stewart Island to Southland on 10 November 1863; abolished 1 November 1876), the articles on each province, "Colony of New Zealand" (part of New South Wales until
3 May 1841), "Treaty of Waitangi", "Chatham Islands" (added in 1842; in no province: they aren't among the islands "adjacent" to any), "New Zealand Wars" (about 12,000 km² of Waikato land confiscated in 1865), "Women's suffrage in New Zealand", "Dominion of New Zealand",
"Counties of New Zealand" (63 in 1876), "1989 New Zealand local government reforms" (14 regions), "Tasman District" (three regions out of Nelson–Marlborough in 1992).
"""
import functools

import tlkit

TITLE = "How New Zealand's regions formed"
KIND = "parts"
MAP = "nz"
GROUP = "country"
SUBJECTS = ["NZL"]
MIN, MAX = 1840, 1992
WHO = "New Zealand"
TWO_LINE = True
UNFORMED = "Not yet in the colony"

# (each region today, for its card: SELF)
_REGIONS = {"NTL": "Northland", "AUK": "Auckland", "WKO": "Waikato", "BOP": "Bay of Plenty", "GIS": "Gisborne", "HKB": "Hawke's Bay", "TKI": "Taranaki", "MWT": "Manawatū-Whanganui", "WGN": "Wellington",
            "TAS": "Tasman", "NSN": "Nelson", "MBH": "Marlborough", "WTC": "West Coast", "CAN": "Canterbury", "OTA": "Otago", "STL": "Southland", "CIT": "Chatham Islands"}
UNITS = {
    "NSW": "New South Wales, as all of New Zealand was at first",
    "NZ": "the Colony of New Zealand",
    "NU": "New Ulster",
    "NM": "New Munster",
    "AU": "Auckland Province",
    "NP": "New Plymouth Province",
    "TA": "Taranaki Province",
    "WE": "Wellington Province",
    "HB": "Hawke's Bay Province",
    "NE": "Nelson Province",
    "MA": "Marlborough Province",
    "CA": "Canterbury Province",
    "CW": "the County of Westland",
    "WL": "Westland Province",
    "OT": "Otago Province",
    "SL": "Southland Province",
    "NO": "no province",
    "CO": "New Zealand, with counties in place of the provinces",
    "NB": "the Nelson-Marlborough Region",
    **{f"R-{k}": f"the {n} Region" if k != "CIT" else "the Chatham Islands Territory" for k, n in _REGIONS.items()},
}
SELF = {f"NZ-{k}": f"R-{k}" for k in _REGIONS}
PARTS = {}
LIT = True  # (light the pieces that change, not whole regions: Hawke's Bay in 1858 was only a part of two)


def _ch(then, *changes, last=((1989, "@"),)):
    """a piece's units: New South Wales, the colony, New Ulster or New Munster (then), its province or provinces, the counties, and its region"""
    return [(1840, "NSW"), (1841, "NZ"), (1848, then), *changes, (1876, "CO"), *last]


_TOP = ((1989, "NB"), (1992, "@"))  # (the north of the South Island: one region for three years)
_AU, _WE = (1853, "AU"), (1853, "WE")
_NP = ((1853, "NP"), (1859, "TA"))  # (renamed)
_NE, _CA, _OT = (1853, "NE"), (1853, "CA"), (1853, "OT")
_HB = (_WE, (1858, "HB"))
_WC = (_CA, (1868, "CW"), (1873, "WL"))
# {piece: (region, its name on the region's card, its units)}
SUBS = {
    "NTL": ("NZ-NTL", "Northland", _ch("NU", _AU)),
    "AUK": ("NZ-AUK", "Auckland", _ch("NU", _AU)),
    "BOP": ("NZ-BOP", "Bay of Plenty", _ch("NU", _AU)),
    "GIS": ("NZ-GIS", "Gisborne", _ch("NU", _AU)),
    "WKO": ("NZ-WKO", "most of it", _ch("NU", _AU)),
    "WKO-NP": ("NZ-WKO", "the land south of the Mōkau River", _ch("NU", *_NP)),
    "WKO-WE": ("NZ-WKO", "the far south (Tūrangi)", _ch("NU", _WE)),
    "HKB": ("NZ-HKB", "the middle (Napier)", _ch("NU", *_HB)),
    "HKB-S": ("NZ-HKB", "the south", _ch("NM", *_HB)),
    "HKB-AU": ("NZ-HKB", "the north (Wairoa)", _ch("NU", _AU)),
    "HKB-WE": ("NZ-HKB", "the north-west hills", _ch("NU", _WE)),
    "TKI": ("NZ-TKI", "most of it", _ch("NU", *_NP)),
    "TKI-WE": ("NZ-TKI", "the south-east", _ch("NU", _WE)),
    "TKI-WS": ("NZ-TKI", "the south-east coast", _ch("NM", _WE)),
    "MWT": ("NZ-MWT", "the south (Palmerston North)", _ch("NM", _WE)),
    "MWT-M": ("NZ-MWT", "the middle (Ruapehu)", _ch("NU", _WE)),
    "MWT-AU": ("NZ-MWT", "the north (Taumarunui)", _ch("NU", _AU)),
    "MWT-NP": ("NZ-MWT", "the north-west", _ch("NU", *_NP)),
    "MWT-HB": ("NZ-MWT", "the east (Dannevirke)", _ch("NM", *_HB)),
    "WGN": ("NZ-WGN", "Wellington", _ch("NM", _WE)),
    "TAS": ("NZ-TAS", "Tasman", _ch("NM", _NE, last=_TOP)),
    "NSN": ("NZ-NSN", "Nelson", _ch("NM", _NE, last=_TOP)),
    "MBH": ("NZ-MBH", "most of it", _ch("NM", _NE, (1859, "MA"), last=_TOP)),
    "MBH-N": ("NZ-MBH", "the D'Urville Island coast", _ch("NM", _NE, last=_TOP)),
    "MBH-S": ("NZ-MBH", "the upper Wairau valley", _ch("NM", _NE, last=_TOP)),
    "WTC": ("NZ-WTC", "the south (Hokitika)", _ch("NM", *_WC)),
    "WTC-N": ("NZ-WTC", "the north (Westport)", _ch("NM", _NE)),
    "WTC-O": ("NZ-WTC", "the far south-west corner", _ch("NM", _OT)),
    "CAN": ("NZ-CAN", "most of it", _ch("NM", _CA)),
    "CAN-K": ("NZ-CAN", "the north-east (Kaikōura)", _ch("NM", _NE, (1859, "MA"))),
    "CAN-N": ("NZ-CAN", "the north (Hanmer Springs)", _ch("NM", _NE)),
    "CAN-O": ("NZ-CAN", "the land south of the Waitaki", _ch("NM", _OT)),
    "OTA": ("NZ-OTA", "most of it", _ch("NM", _OT)),
    "OTA-C": ("NZ-OTA", "the north-west mountains", _ch("NM", _CA)),
    "STL": ("NZ-STL", "the Invercargill plain", _ch("NM", _OT, (1861, "SL"), (1870, "OT"))),
    "STL-W": ("NZ-STL", "the west (Fiordland)", _ch("NM", _OT)),
    "STL-E": ("NZ-STL", "the land east of the Mataura", _ch("NM", _OT)),
    "STL-S": ("NZ-STL", "Stewart Island", _ch("NM", (1853, "NO"), (1863, "SL"), (1870, "OT"))),
    "CIT": ("NZ-CIT", "Chatham Islands", [(1842, "NZ"), (1848, "NM"), (1853, "NO"), (1876, "CO"), (1989, "@")]),
}


@functools.cache
def lands():
    """{unit: shape}: the old provinces' limits (reaching out to sea, where it doesn't matter), from the gazettes' words"""
    from shapely.geometry import LineString, Point, Polygon, box
    river = tlkit.river10

    def upto(line, p):  # (a river from its first point to the place nearest p)
        ln = LineString(line)
        d = ln.project(Point(p))
        q = ln.interpolate(d)
        return [c for c in line if ln.project(Point(c)) < d] + [(q.x, q.y)]

    def after(line, p):
        return upto(line[::-1], p)[::-1]
    mokau = river("Mokau", 174, -39, 176, -38)  # (mouth to source)
    whanganui = river("Whanganui", 174.5, -40.1, 176, -38.8)  # (source to mouth, as the next four)
    hurunui = river("Hurunui", 171.5, -43.2, 173.6, -42.5)
    waitaki = river("Waitaki", 170, -45.1, 171.4, -44.4)
    mataura = river("Mataura", 168.4, -46.8, 169.2, -45.2)
    waiau = river("Waiau", 167.4, -46.4, 168, -45.3)
    grey = river("Grey", 171, -42.7, 172.3, -42.1)  # (mouth to source)
    cut39, pipiriki, patea = (175.16, -39.0), (175.043, -39.47), (174.487, -39.777)
    out = {
        "NM": box(166, -48, 179.9, patea[1]),
        "AU": Polygon([(172.5, -38.71), *mokau, (175.45, -38.42), cut39, (179.8, -39.0), (179.8, -33.5), (172.0, -33.5)]),
        "NP": Polygon([(172.5, -38.71), *mokau, (175.45, -38.42), cut39, *after(upto(whanganui, pipiriki), cut39), patea, (174.4, -39.95), (172.5, -39.95)]),
        # from the Waimata, by the Puketoi Range, the Manawatū and its gorge, the crest of the Ruahines to 39°30' and a straight line to 39° south, 176°30' east
        "HB": Polygon([(178.0, -40.62), (176.50, -40.553), (176.40, -40.50), (176.11, -40.47), (175.91, -40.385), (175.86, -40.35), (175.80, -40.318), (175.85, -40.27), (175.9185, -40.1735), (176.0, -40.09), (176.0875, -40.007),
                       (176.12, -39.93), (176.12, -39.80), (176.15, -39.65), (176.19, -39.5), (176.5, -39.0), (179.8, -39.0), (179.8, -40.62)]),
        # down the Hurunui from Harper Pass; from there straight to the outlet of Lake Brunner, and by the Arnold and the Grey to the sea
        "NE": Polygon([(170, -42.44), *upto(grey, (171.363, -42.44)), (171.42, -42.50), (171.475, -42.573), (171.882, -42.728), *hurunui, (175.5, -42.95), (175.5, -40.2), (170, -40.2)]),
        # up the Conway; the Acheron and the Guide to Barefell Pass; Tophouse; Wards Pass; the watershed; the Pelorus, Saddle Hill, Mount McLaren and Tennyson Inlet
        "MA": Polygon([(175.6, -42.75), (173.6, -42.65), (173.475, -42.616), (173.38, -42.55), (173.29, -42.485), (173.24, -42.41), (172.955, -42.395), (173.03, -42.32), (173.11, -42.26), (173.139, -42.228), (173.161, -42.169),
                       (172.901, -41.763), (173.113, -41.609), (173.06, -41.55), (173.20, -41.50), (173.30, -41.45), (173.36, -41.41), (173.42, -41.36), (173.455, -41.305), (173.455, -41.275), (173.51, -41.225), (173.60, -41.15),
                       (173.695, -41.118), (173.729, -41.082), (173.76, -41.075), (173.85, -41.03), (173.96, -40.985), (174.05, -40.945), (174.06, -40.86), (174.2, -40.7), (175.6, -40.7)]),
        # the Awarua, Mount Aspiring, Lake Ōhau, and by the Ōhau and the Waitaki to the sea
        "OT": Polygon([(167, -44.30), (168.06, -44.301), (168.127, -44.301), (168.728, -44.384), (169.83, -44.16), (169.851, -44.236), (169.935, -44.285), (170.112, -44.294), (170.193, -44.343), (170.186, -44.546), *waitaki, (173, -45.0),
                       (173, -48), (165, -48), (165, -44.30)]),
        # up the Mataura to Eyre Peak, to where the Windley joins the Ōreti, west to the Waiau and down it
        "SL": Polygon([(168.80, -46.62), *mataura[::-1], (168.46, -45.324), (168.19, -45.548), (167.646, -45.548), *after(waiau, (167.646, -45.56)), (167.70, -46.30), (168.0, -46.55), (168.5, -46.66)]),
    }
    return {k: g.buffer(0) for k, g in out.items()}


@functools.cache
def sub_shapes():
    from shapely.geometry import box
    own, S = tlkit.map_parts("nz"), lands()
    ulster = box(166, S["NM"].bounds[3], 179.9, -33)
    south_of = lambda y: box(160, -50, 180, y)  # noqa: E731
    stewart = tlkit.union(*[p for p in own["NZ-STL"].geoms if p.bounds[3] < -46.6])
    # {region: {piece: its shape, in the order they're cut}}; what's left is the piece named after the region
    cuts = {
        "WKO": {"WKO-NP": S["NP"].difference(S["AU"]), "WKO-WE": south_of(-39.0)},
        "HKB": {"HKB-AU": S["AU"], "HKB-S": S["NM"], "HKB-WE": ulster.difference(S["HB"])},
        "TKI": {"TKI-WS": S["NM"], "TKI-WE": ulster.difference(S["NP"]).difference(S["AU"])},
        "MWT": {"MWT-NP": S["NP"].difference(S["AU"]), "MWT-AU": S["AU"], "MWT-HB": S["HB"].intersection(S["NM"]), "MWT-M": ulster},
        "MBH": {"MBH-S": south_of(-41.5).difference(S["MA"]), "MBH-N": box(160, -41.5, 180, -40).difference(S["MA"])},
        "WTC": {"WTC-N": S["NE"], "WTC-O": S["OT"]},
        "CAN": {"CAN-K": S["MA"], "CAN-N": S["NE"], "CAN-O": S["OT"]},
        "OTA": {"OTA-C": box(160, -45.2, 180, -43).difference(S["OT"])},
        "STL": {"STL-S": stewart, "STL": S["SL"], "STL-E": box(168.55, -47, 170, -45.35)},
    }
    out = {}
    for k in _REGIONS:
        rest, got = own[f"NZ-{k}"], {}
        for pid, g in cuts.get(k, {}).items():
            bit = tlkit.polygonal(rest.intersection(g))
            # (specks along a border that today's follows only roughly stay with the rest)
            bit = tlkit.union(*[p for p in getattr(bit, "geoms", [bit]) if p.area > 0.004 or (pid in ("MBH-N", "STL-S") and p.area > 0)])
            got[pid] = bit
            rest = tlkit.polygonal(rest.difference(bit))
        got[k if k not in got else f"{k}-W"] = rest
        out.update(got)
    if set(out) != set(SUBS):
        raise SystemExit(f"nz: pieces and shapes differ: {sorted(set(out) ^ set(SUBS))}")
    return out


STOPS = [
    (1840, "Māori chiefs sign a treaty with Britain at Waitangi; its two texts differ"),
    (1841, "A British colony of its own, no longer run from New South Wales"),
    (1842, "The Chatham Islands are added to the colony"),
    (1848, "Two provinces, New Ulster and New Munster, on either side of a line at Pātea"),
    (1853, "Self-government, with six provinces, each with an elected council"),
    (1858, "Hawke's Bay splits from Wellington"),
    (1859, "Marlborough splits from Nelson. New Plymouth is renamed Taranaki"),
    (1861, "Southland splits from Otago. A gold rush begins in Otago"),
    (1863, "Stewart Island, until now in no province, joins Southland"),
    (1865, "After a war in the Waikato, the government seizes vast areas of Māori land"),
    (1868, "After a gold rush, the West Coast leaves Canterbury as the County of Westland"),
    (1870, "Southland, deep in debt, rejoins Otago"),
    (1873, "Westland becomes the last new province"),
    (1876, "The provinces are abolished: one parliament in Wellington, and 63 counties"),
    (1893, "The first self-governing country where all women can vote for parliament"),
    (1907, "New Zealand is no longer called a colony, but a dominion"),
    (1989, "Hundreds of local bodies give way to 14 regions, with their cities and districts"),
    (1992, "Nelson-Marlborough splits into three, which makes today's 16 regions"),
]
CREDIT = "Dates: Wikipedia. Old borders: New Zealand Gazette, 1848–1861; New Zealand Gazetteer (LINZ, CC BY 4.0); Natural Earth's rivers."
NOTE = "Approximate: borders drawn from written descriptions."
PREV, NEXT = "Previous change", "Next change"
