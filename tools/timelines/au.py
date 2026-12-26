"""How Australia's states formed (Timelines.md priority 3, "Australia": "(exists) add the territories (ACT 1911, NT changes)"), 1788 to today, on Australia's own map in Learning mode.

First made with only the years on the states' cards (data/au-parts.json), each state filling in as it was founded. Now (2026-12-26) the land is in the colony that held it: New South Wales once had two thirds of the map, and
Queensland, Victoria, Tasmania, South Australia and the Northern Territory were all cut out of it. So the states are cut along the colonies' old borders (SUBS, as the Philippines', New Zealand's, Brazil's and the US's are), which is
exact here: all of the old borders that aren't state borders today were straight lines (135°, 132°, 138° and 141° east; 26° and 20° south).

Facts and dates from English Wikipedia, in my own words, read 2026-12-26: "Territorial evolution of Australia" and the articles on each colony and territory:
  New South Wales, east of 135° (proclaimed 7 February 1788), stretched west to 129° on 16 July 1825. Van Diemen's Land, proclaimed a colony on 3 December 1825 (settled from 1803); Tasmania from 1 January 1856.
  The rest: claimed on 2 May 1829 by Captain Fremantle as the Swan River Colony, officially Western Australia from 6 February 1832. (New South Wales kept a small outpost there, at today's Albany, from 1826 to 1831: not drawn.)
  South Australia, between 132° and 141° and south of 26°: 1836 (landing and proclamation on 28 December). The strip from 129° to 132°: 10 October 1861.
  North Australia, all of New South Wales north of 26°: letters patent of 17 February 1846. They were cancelled on 11 December 1846 (Wikipedia "North Australia (territory)", archontology.org; so too, by a search
  engine's summary, the Queensland government's page on its borders, which I couldn't open; "Territorial evolution of Australia" has 28 December 1847), and the news reached the settlers at Port Curtis in April 1847: so shown for 1846 only.
  Victoria 1 July 1851. Queensland 6 June 1859, up to 141° east; the land from there to 138° on 13 March 1862; the islands within 60 (nautical) miles of its coast in 1872 and the other Torres Strait Islands in 1879
  (on this map, Prince of Wales, Horn, Moa and Badu in the first step; Boigu and Saibai in the second). New South Wales's own grant had stopped at Cape York, 10°37' south.
  The Northern Territory to South Australia 6 July 1863; to the federal government 1 January 1911; split at 20° south from 1 February (or 1 March) 1927 to 12 June 1931; self-government 1 July 1978.
  Federation 1 January 1901. The Federal Capital Territory 1 January 1911 (the Australian Capital Territory since 1938); Parliament in Canberra 9 May 1927; self-government 1989 (elections on 4 March, first sitting on 11 May), when Jervis Bay,
  New South Wales's until 4 September 1915, became a territory of its own.
  New Guinea: British New Guinea "under the authority of the Commonwealth of Australia" 18 March 1902, the Territory of Papua from 1 September 1906; German New Guinea surrendered on 17 September 1914, a League of Nations mandate from 1921 and a
  UN trust territory from 1946; run together from 1949; Papua New Guinea independent 16 September 1975. The line between the two is the Anglo-German one of 1885, word for word in the New Zealand Gazette (6 August 1885, p. 941): along 8° south to
  147° east, straight to 6° south, 144° east, and on to 5° south, 141° east.

Not drawn: New Zealand (run from Sydney 1840-41: on its own timeline), Norfolk Island, Nauru, Antarctica, the islands in the Indian Ocean and the Coral Sea (off this map, or too small for it); Japan's hold on much of New Guinea in 1942-45 (on the card);
the surveyors' mistake of 3 km in South Australia's eastern border.
"""
import functools

import tlkit

TITLE = "How Australia's states formed"
KIND = "land"
MAP = "au"
GROUP = "country"
SUBJECTS = ["AUS"]
MIN, MAX = 1788, 2024
INTRO = "Drag back through Australia's history"
WHO, WHOSE = "Australia", "Australia's"
NOTE = "These borders were drawn on paper, without asking the peoples who already lived there."
SPEED = 1100
TWO_LINE = True
UNFORMED = "Not yet claimed by Britain"
LIT = True
HOLDERS = {}
PARTS = {}
CREDIT = "Dates: Wikipedia. Flags: Wikimedia Commons."

GAINS = {
    "nsw": "in 1825, when New South Wales was stretched west to 129° east, to take in a new trading post on Melville Island",
    "wa": "in May 1829, when a British captain claimed all of Australia that wasn't in New South Wales",
    "near": "in 1872, when Queensland was given every island within 60 miles of its coast",
    "far": "in 1879, by Queensland. Some of these islands are only a few kilometres from New Guinea",
}
_STATES = {"NSW": "New South Wales", "VIC": "Victoria", "QLD": "Queensland", "SA": "South Australia", "WA": "Western Australia", "TAS": "Tasmania"}
UNITS = {
    **{k: f"the Colony of {n}" for k, n in _STATES.items()},
    "SA": "the Province of South Australia",
    "WA": "the Colony of Western Australia, at first called the Swan River Colony",
    "VDL": "Van Diemen's Land",
    "NAC": "North Australia, a colony planned for convicts and soon cancelled",
    **{f"S-{k}": f"the State of {n}" for k, n in _STATES.items()},
    "NTF": "the Northern Territory, run by the federal government",
    "NTN": "the Territory of North Australia",
    "NTC": "the Territory of Central Australia",
    "S-NT": "the Northern Territory, with its own government",
    "FCT": "the Federal Capital Territory (the Australian Capital Territory from 1938)",
    "S-ACT": "the Australian Capital Territory, with its own government",
    "JBF": "Jervis Bay, run with the capital's territory",
    "S-JBT": "the Jervis Bay Territory",
}
RINGS = {"AU-ACT": 1911, "AU-JBT": 1915}  # (the small parts' rings: none before there was a territory)
SELF = {f"AU-{k}": f"S-{k}" for k in (*_STATES, "NT", "ACT", "JBT")}

_N = ((1846, "NAC"), (1847, "NSW"))  # (north of 26° south)
_EAST, _WEST = (1788, "NSW"), ((1788, None), (1825, "NSW"))  # (of 135° east)


def _state(k, *then):
    return [*then, (1901, f"S-{k}")]


def _nt(first, half):
    return [*first, *_N, (1863, "SA"), (1901, "S-SA"), (1911, "NTF"), (1927, half), (1931, "NTF"), (1978, "S-NT")]


# {piece: (part, its name on the card, its units, how it was gained)}
SUBS = {
    "NSW": ("AU-NSW", "New South Wales", _state("NSW", _EAST)),
    "VIC": ("AU-VIC", "Victoria", _state("VIC", _EAST, (1851, "VIC"))),
    "TAS": ("AU-TAS", "Tasmania", _state("TAS", _EAST, (1825, "VDL"), (1856, "TAS"))),
    "QLD": ("AU-QLD", "the south (Brisbane)", _state("QLD", _EAST, (1859, "QLD"))),
    "QLD-N": ("AU-QLD", "the north (Townsville)", _state("QLD", _EAST, *_N, (1859, "QLD"))),
    "QLD-W": ("AU-QLD", "the north-west (Mount Isa)", _state("QLD", _EAST, *_N, (1862, "QLD"))),
    "QLD-I": ("AU-QLD", "the islands off Cape York", _state("QLD", (1788, None), (1872, "QLD")), "near"),
    "QLD-T": ("AU-QLD", "the islands off New Guinea", _state("QLD", (1788, None), (1879, "QLD")), "far"),
    "SA": ("AU-SA", "the east (Adelaide)", _state("SA", _EAST, (1836, "SA"))),
    "SA-M": ("AU-SA", "the middle (Coober Pedy)", _state("SA", *_WEST, (1836, "SA")), "nsw"),
    "SA-W": ("AU-SA", "the far west", _state("SA", *_WEST, (1861, "SA")), "nsw"),
    "WA": ("AU-WA", "Western Australia", _state("WA", (1788, None), (1829, "WA")), "wa"),
    "NT": ("AU-NT", "the north-west (Darwin)", _nt(_WEST, "NTN"), "nsw"),
    "NT-E": ("AU-NT", "the north-east (Arnhem Land)", _nt((_EAST,), "NTN")),
    "NT-S": ("AU-NT", "the south-west (Alice Springs)", _nt(_WEST, "NTC"), "nsw"),
    "NT-SE": ("AU-NT", "the south-east", _nt((_EAST,), "NTC")),
    "ACT": ("AU-ACT", "Australian Capital Territory", [_EAST, (1901, "S-NSW"), (1911, "FCT"), (1989, "S-ACT")]),
    "JBT": ("AU-JBT", "Jervis Bay Territory", [_EAST, (1901, "S-NSW"), (1915, "JBF"), (1989, "S-JBT")]),
}


@functools.cache
def _parts():
    return tlkit.map_parts(MAP)


@functools.cache
def sub_shapes():
    from shapely.geometry import box
    P = {k[3:]: g for k, g in _parts().items() if k.startswith("AU-")}
    cut = lambda k, w, s, e, n: tlkit.polygonal(P[k].intersection(box(w, s, e, n)))  # noqa: E731
    # (the Torres Strait's islands: north of 10.7° south, all but the mainland)
    strait = [g for g in P["QLD"].geoms if g.area < 1 and g.representative_point().y > -10.7]
    near, far = (tlkit.union(*[g for g in strait if (g.representative_point().y > -9.7) == f]) for f in (False, True))
    land = tlkit.polygonal(P["QLD"].difference(tlkit.union(near, far)))
    q = lambda w, s, e, n: tlkit.polygonal(land.intersection(box(w, s, e, n)))  # noqa: E731
    return {
        **{k: P[k] for k in ("NSW", "VIC", "TAS", "WA", "ACT", "JBT")},
        "QLD": q(137, -30, 155, -26), "QLD-N": q(141, -26, 155, -9), "QLD-W": q(137, -26, 141, -9), "QLD-I": near, "QLD-T": far,
        "SA": cut("SA", 135, -40, 142, -25), "SA-M": cut("SA", 132, -40, 135, -25), "SA-W": cut("SA", 128, -40, 132, -25),
        "NT": cut("NT", 128, -20, 135, -9), "NT-E": cut("NT", 135, -20, 139, -9), "NT-S": cut("NT", 128, -27, 135, -20), "NT-SE": cut("NT", 135, -27, 139, -20),
    }


@functools.cache
def lands():
    from shapely.geometry import Polygon
    png = _parts()["T-PNG"]
    german = Polygon([(140, 0), (160, 0), (160, -8), (147, -8), (144, -6), (141, -5), (140, -5)])
    return {"papua": tlkit.polygonal(png.difference(german)), "guinea": tlkit.polygonal(png.intersection(german))}


def pieces():
    L = lands()

    def P(pid, name, held, fr):
        return tlkit.piece(pid, name, L[pid], [held], clip=False, tol=0.01, **{"from": fr, "as": "Run by Australia"})
    return [
        P("papua", "The Territory of Papua", (1902, 1975),
          "Britain, whose colony of British New Guinea it had been. It was named Papua in 1906, and run together with New Guinea from 1949. The two "
          "became independent as one country on 16 September 1975"),
        P("guinea", "The Territory of New Guinea", (1914, 1975),
          "Germany, whose colony it had been since 1884: Australian troops took it in September 1914. Australia then ran it for the League of Nations, "
          "and from 1946 for the UN. Japan held much of it from 1942 to 1945"),
    ]


F = lambda *fl: {"f": [list(x) for x in fl]}  # noqa: E731
STOPS = [
    (1788, "The First Fleet lands, and Britain claims the east as New South Wales", F(("gb-1707", "Great Britain, 1707–1800"))),
    (1825, "New South Wales grows west. Van Diemen's Land (Tasmania) splits off", F(("uk", "the United Kingdom"))),
    (1829, "Britain claims the rest, as the Swan River Colony (Western Australia)"),
    (1836, "South Australia, a colony without convicts, splits from New South Wales"),
    (1846, "The north becomes North Australia, a new colony planned for convicts"),
    (1847, "North Australia is cancelled, and goes back to New South Wales"),
    (1851, "Victoria splits from New South Wales, in the year its gold rush begins"),
    (1856, "Van Diemen's Land is renamed Tasmania, to leave its convict past behind"),
    (1859, "Queensland splits from New South Wales"),
    (1861, "South Australia gains the strip of land next to Western Australia"),
    (1862, "Queensland moves its border west, to 138° east"),
    (1863, "The far north goes to South Australia, as its Northern Territory"),
    (1872, "Queensland gains the islands within 60 miles of its coast"),
    (1879, "Queensland annexes the rest of the Torres Strait Islands"),
    (1901, "Federation: the six colonies become the states of Australia", F(("au-1901", "Australia, 1901–1903"))),
    (1902, "Britain hands Australia its part of New Guinea, renamed Papua in 1906"),
    (1911, "The Northern Territory leaves South Australia, and the ACT is set up", F(("au", "Australia"))),
    (1914, "Australia takes German New Guinea in the First World War"),
    (1915, "Jervis Bay leaves New South Wales, to give the capital a seaport"),
    (1927, "Parliament moves to Canberra. The Northern Territory is split in two"),
    (1931, "The Northern Territory is put back together"),
    (1975, "Papua New Guinea becomes independent"),
    (1978, "The Northern Territory gets its own government"),
    (1989, "The ACT gets its own government. Jervis Bay is now a separate territory"),
]
