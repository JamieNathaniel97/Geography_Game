"""How Myanmar's borders changed (Timelines.md priority 3, kind B: "1824–1948: the three Anglo-Burmese wars; part of British
India; 1937; independence 1948"), on Myanmar's own map: the kingdom of Burma at its widest, with Assam and Manipur (1824);
what Britain took from it in the wars of 1824–1826 (Arakan and Tenasserim), 1852 (Lower Burma) and 1885 (the rest, with the
Shan States); the Karenni states (tributary from 1892), the Chin hills (1896), the far north (from 1914) and the Wa hills
(1941); separation from India (1937); Japan and Thailand (1942–1945); independence (1948); the swap of villages with China
(1960); and the country's last sixty years in a few captions.

Colours: the land of Burma's kings, and of independent Burma, in the map's history colour; what Britain ruled (TINTS
"britain") and what Japan and Thailand held in the Second World War ("war") in two others.

Shapes: Myanmar's own map, cut along today's townships (geoBoundaries), the River Salween (Natural Earth) and, for Lower
Burma's edge of 1852, the line at 19°29' N north of Myede. Assam is today's state (Natural Earth) without its hills and the
Barak valley in the south (Cachar, never held) and the west below Goalpara (British Bengal's). The two areas given to China
in 1960 are the map's own China, cut by hand to about their areas (153 and 189 square kilometres).

Judgement calls (in the review): the far north, which Burma's kings had claimed with Mogaung's Shan state, is drawn as
theirs until 1886 and as Britain's only from 1914, when it set up a post at Putao (parts of it were left alone until the
1930s or later: sources differ on the years); the Shan States, whose princes came under Britain one by one between 1886 and
1890, as Britain's from 1886. Not drawn: the lands on the Mekong given up to France in 1896 (Keng Cheng), the Shan States
now in China, and what the front of 1942–1945 did in Arakan and, from late 1943, in the Chin hills.

Facts from English Wikipedia, in my own words, all read 2026-12-26: "First Anglo-Burmese War", "Treaty of Yandabo", "Second
Anglo-Burmese War" (annexation of the south announced in December 1852; no treaty), "Third Anglo-Burmese War" (7–29 November
1885; uprisings for another decade), "British rule in Burma" (a province of British India from 1 January 1886; a separate
colony from 1 April 1937), "Burmese invasions of Assam" (held 1821–1825), "Manipur (princely state)", "Kabaw Valley" (given
back on 9 January 1834), "Mandalay" (founded 1857), "Karenni States", "Chin Hills", "Kachin Hills" (the regulation of 1895
that left the north alone), "Hkamti Long", "Fort Hertz", "Wa States", "China–Myanmar border", "Namwan Assigned Tract",
"Kengtung State", "Japanese occupation of Burma", "State of Burma", "Aung San", "1962 Burmese coup d'état", "8888 Uprising",
"Names of Myanmar", "2015 Myanmar general election", "Rohingya genocide" (over 700,000 fled to Bangladesh in 2017; the
International Court of Justice's judgment of 19 November 2026, checked against UN News and Human Rights Watch), "2021 Myanmar
coup d'état" and "Flag of Myanmar".
"""
import functools

import shapely
from shapely.geometry import box

import tlkit

TITLE = "How Myanmar's borders changed"
KIND = "land"
MAP = "mm"
GROUP = "country"
SUBJECTS = ["MMR"]
MIN, MAX = 1824, 2024
INTRO = "Drag back through Myanmar's history"
WHO, WHOSE = "Myanmar", "Myanmar's"
WAS = (1989, "Burma", "Burma's")
NOTE = "Approximate: drawn along today's townships, and by hand. The hills were ruled only loosely, by kings and by Britain."
SPEED = 1100
TWO_LINE = True
BOX = ((90.3, 9.4), (101.4, 28.7))  # (to Assam in the west)
CREDIT = "Borders: the map's own, Natural Earth and geoBoundaries; some by hand; approximate. Flags: Wikimedia Commons."
HOLDERS = {}
TINTS = {"britain": ("Ruled by Britain", "#8a5cc7"), "war": ("Held by Japan or Thailand", "#3f8f86")}

# Lower Burma's edge from 1852: "Myede", 19°29' N
MYEDE = 19.485
SOUTH_EAST = "Chaungzon, Kyaikmaraw, Mawlamyine, Mudon, Thanbyuzayat, Ye"  # (Mon State's side of the Salween's mouth)
THAYET = "Thayet, Aunglan, Mindon, Kamma"
FAR_NORTH = "Sumprabum, Tanai, Injangyang, Tsawlaw, Nanyun, Lahe, Lay Shi"
PUTAO = "Puta-O, Machanbaw, Nawngmun, Khaunglanhpu"
WA = "Hopang, Mongmao, Pangwaun, Narphan"
# Kengtung, and the part of Möngpan east of the Salween: Thailand's from 1942 to 1945
KENGTUNG = "Kengtung, Mongkhet, Mongla, Mongyang, Matman, Monghpyak, Mongyawng, Tachileik, Monghsat, Mongping, Mongton"
# the bulge of China's border west of the Gaoligong hills (Hpimaw, Gawlam and Kangfang), and Panghung and Panglao
HPIMAW = shapely.Polygon([(98.45, 25.93), (98.655, 25.93), (98.66, 26.0), (98.64, 26.06), (98.64, 26.16), (98.45, 26.2)])
PANGLAO = shapely.Polygon([(98.8, 23.15), (98.95, 23.16), (99.02, 23.225), (99.11, 23.27), (99.105, 23.305), (99.0, 23.265), (98.94, 23.28), (98.8, 23.29)])
# Assam as its kings had it: the Brahmaputra's valley, from the old border post near Goalpara
ASSAM = shapely.Polygon([(90.65, 25.6), (92.2, 25.9), (92.7, 25.75), (93.3, 25.85), (93.9, 25.9), (96.3, 26.6), (96.3, 28.3), (90.65, 28.0)])


@functools.cache
def _parts():
    return tlkit.map_parts("mm")


@functools.cache
def lands():
    P = _parts()
    own = tlkit.union(*[g for k, g in P.items() if k.startswith("MM-")])
    own = own.difference(box(93.2, 13.9, 93.8, 15.0))  # (the Coco Islands: specks, and Britain's from another date)
    S = lambda names: tlkit.districts("mm", "ADM3", names)
    sal = tlkit.river10("Salween", 96.5, 15.5, 99.6, 25.5)
    down = [p for p in sal if p[1] < 20.2]
    east = shapely.Polygon([*down, (97.55, 16.45), (97.3, 16.0), (97.3, 9.0), (100.5, 9.0), (100.5, 20.2)]).buffer(0)  # (east of the Salween)
    south = tlkit.union(P["MM-02"], P["MM-06"], P["MM-07"], P["MM-15"], P["MM-13"], S(THAYET).intersection(box(94, 18, 96, MYEDE)))
    groups = {
        "arakan": tlkit.union(P["MM-16"], S("Paletwa")),
        "tenasserim": tlkit.union(P["MM-05"], S(SOUTH_EAST), P["MM-13"].intersection(east)),
        "pegu": south,
        "kabaw": S("Tamu"),
        "chin": P["MM-14"],
        "karennieast": P["MM-12"].intersection(east),
        "karenni": P["MM-12"],
        "putao": S(PUTAO),
        "north": S(FAR_NORTH),
        "wa": S(WA),
        "kengtung": S(KENGTUNG),
        "shan": P["MM-17"],
        "upper": tlkit.union(P["MM-01"], P["MM-03"], P["MM-04"], P["MM-11"], P["MM-18"]),
    }
    out = tlkit.split(own, groups, reach=0.1)
    out.pop(None)
    out = dict(zip(out, [tlkit.polygonal(g) for g in shapely.coverage_simplify([tlkit.polygonal(g) for g in out.values()], 0.006)]))  # (shared borders stay shared: no seams)
    out["thai"] = tlkit.union(out["kengtung"], out["karennieast"])
    out["japan"] = tlkit.union(*[out[k] for k in ("arakan", "tenasserim", "pegu", "kabaw", "karenni", "north", "wa", "shan", "upper")])
    ind = P["T-IND"]
    out["manipur"] = ind.intersection(tlkit.admin1("IND", ["Manipur"], grow=0.03))
    out["assam"] = ind.intersection(tlkit.admin1("IND", ["Assam"], grow=0)).intersection(ASSAM)
    out["hpimaw"], out["panglao"] = P["T-CHN"].intersection(HPIMAW), P["T-CHN"].intersection(PANGLAO)
    return {k: tlkit.polygonal(g) for k, g in out.items()}


BASE = ("arakan", "tenasserim", "pegu", "kabaw", "chin", "karennieast", "karenni", "putao", "north", "wa", "kengtung", "shan", "upper")
WAR = (1942, 1945)


def _held(*spans, war=True):
    """These years, without the ones when Japan or Thailand held it."""
    out = []
    for a, b in spans:
        if war and a < WAR[0] and (b is None or b > WAR[1]):
            out += [(a, WAR[0]), (WAR[1], b)]
        else:
            out.append((a, b))
    return out


def pieces():
    L = lands()

    def P(pid, name, held, fr, uk, **k):
        base = {"base": 1} if pid in BASE else {}
        props = {"as": "Ruled by Britain", "as_from": uk, "as_to": 1948, "tint": "britain"} if uk else {}
        return tlkit.piece(pid, name, L[pid], held, clip=False, tol=0 if base else 0.006, **base, **{"from": fr, **props, **k})

    held = lambda what: {"as": what, "tint": "war", "gone": 1}
    return [
        P("arakan", "Arakan (Rakhine)", _held((MIN, None)), "the kingdom of Arakan, conquered by Burma's king in 1785; given up to Britain in 1826", 1826, gone=1),
        P("tenasserim", "Tenasserim (Tanintharyi) and Moulmein", _held((MIN, None)), "Siam, in the wars of the 1760s; given up to Britain in 1826", 1826, gone=1),
        P("pegu", "Lower Burma: Rangoon, Pegu and the delta", _held((MIN, None)), "the Mon kingdom of Pegu, conquered in the 1750s; taken by Britain in the war of 1852", 1852, gone=1),
        P("upper", "Upper Burma: Mandalay and the dry plains", _held((MIN, None)), "the old kingdom of Ava, which fell in 1752: the heart of Burma, until Britain took it in November 1885 and made it part of British India", 1886, gone=1),
        P("kabaw", "The Kabaw Valley", _held((MIN, 1826), (1834, None)), "Manipur, whose raja gave it up in 1813; Manipur took it back in the war, and Britain had it returned to Burma in 1834", 1886),
        P("shan", "The Shan States west of the Salween", _held((MIN, None)), "Shan princes who paid tribute to Burma's kings, and came under Britain between 1886 and 1890", 1886, gone=1),
        P("kengtung", "Kengtung and Möngpan, east of the Salween", _held((MIN, None)), "Shan princes who paid tribute to Burma's kings, and came under Britain between 1886 and 1890", 1886, gone=1),
        P("wa", "The Wa hills", _held((1941, None)), "the Wa, whose villages neither Burma, China nor Britain ruled; Britain and China agreed on a border through them in 1941", 1941, gone=1),
        P("karenni", "The Karenni states (Kayah)", _held((1892, None)), "the Karenni princes: Britain and Burma agreed in 1875 that their states belonged to neither. They came under Britain in 1892, and joined Burma in 1948", 1892, gone=1),
        P("karennieast", "The Karenni states, east of the Salween", _held((1892, None)), "the Karenni princes: Britain and Burma agreed in 1875 that their states belonged to neither. They came under Britain in 1892, and joined Burma in 1948", 1892, gone=1),
        P("chin", "The Chin hills", [(1896, None)], "the Chin, independent until Britain's campaigns of 1888 to 1896", 1896),
        P("putao", "Putao, in the far north", [(MIN, 1886), (1914, None)], "the Shan princes of Hkamti, whom Burma's kings had claimed; Britain set up a post there in 1914", 1914, gone=1),
        P("north", "The Hukawng Valley and the hills of the north", _held((MIN, 1886), (1914, None)), "Kachin and Naga chiefs, whom Burma's kings had claimed; Britain moved in bit by bit after 1914, and left some of the hills alone", 1914, gone=1),
        P("manipur", "Manipur", [(MIN, 1826)], "the raja of Manipur, driven out by Burma in 1819; free again by the treaty of 1826, under Britain's protection", None),
        P("assam", "Assam", [(MIN, 1826)], "the Ahom kings: Burma's army invaded in 1817 and ruled from 1821; given up to Britain in 1826", None),
        P("hpimaw", "Hpimaw, Gawlam and Kangfang", [(1910, 1960)], "China, which claimed it: Britain sent troops in from 1910, and Burma gave it to China in 1960", 1910),
        P("panglao", "Panghung and Panglao", [(1941, 1960)], "the Wa: left to Burma by the border agreed in 1941, and given to China in 1960, in exchange for the Namwan tract", 1941),
        # (last, over the land that Britain had lost then)
        P("thai", "Kengtung, and the hills east of the Salween", [WAR], "British Burma: the Thai army took it with Japan's agreement in 1942, and left in 1945", None, **held("Held by Thailand")),
        P("japan", "Burma under Japan", [WAR], "Britain, whose army Japan drove out in the first half of 1942. A \"State of Burma\" was set up under Japan in August 1943", None, **held("Occupied by Japan")),
    ]


def today():
    """Today's border of Myanmar, drawn dashed to compare with."""
    return tlkit.outline(tlkit.union(*[v for k, v in _parts().items() if k.startswith("MM-")]), 0.03, 0.01)


F = lambda *fl: {"f": [list(x) for x in fl]}
STOPS = [
    (1824, "Burma's kings hold Assam and Manipur too; war with Britain begins", F(("mm-konbaung", "Burma's kings, it is thought"), ("uk", "the United Kingdom"))),
    (1826, "Beaten, Burma gives up Assam, Manipur, Arakan and Tenasserim"),
    (1834, "Britain has the Kabaw Valley, taken by Manipur, given back to Burma"),
    (1852, "A second war: Britain takes Rangoon and the rest of the coast"),
    (1857, "King Mindon founds Mandalay, the kingdom's last capital"),
    (1875, "Burma and Britain agree that the Karenni states belong to neither"),
    (1885, "A third war: Britain takes Mandalay in two weeks, and exiles King Thibaw"),
    (1886, "All Burma becomes part of British India; rebels fight on for ten years"),
    (1892, "The Karenni princes accept Britain as their overlord"),
    (1896, "Britain ends its war in the Chin hills, and rules them"),
    (1910, "Britain sends troops into Hpimaw, a corner that China claims"),
    (1914, "A British post at Putao, in the far north, which Britain had left alone"),
    (1937, "Burma is separated from India, with a prime minister of its own", F(("mm-1939", "British Burma, 1939–1941 and 1945–1948"))),
    (1941, "Britain and China agree on a border through the Wa hills"),
    (1942, "Japan drives the British out; Thailand takes land east of the Salween"),
    (1943, "Japan calls Burma independent, but its army stays in charge", F(("mm-1943", "the State of Burma, under Japan"))),
    (1945, "Burma's own army turns on Japan, and the British come back"),
    (1947, "Aung San, who won the promise of independence, is murdered at 32"),
    (1948, "Independent on 4 January; within months, a civil war begins", F(("mm-1948", "Burma, 1948–1974"))),
    (1960, "A treaty with China: a few villages change hands"),
    (1962, "The army seizes power, and keeps it for almost fifty years"),
    (1988, "The army crushes huge protests for democracy; 350 to 10,000 people die", F(("mm-1974", "Burma, 1974–2010"))),
    (1989, "The army changes the country's name from Burma to Myanmar"),
    (2015, "Aung San Suu Kyi's party wins the first open election since 1990", F(("mm", "Myanmar, since 2010"))),
    (2017, "The army drives out 700,000 Rohingya; a UN court later rules it genocide"),
    (2021, "The army takes power again, and the war spreads across the country"),
]
