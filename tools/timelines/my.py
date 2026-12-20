"""How Malaysia formed (Timelines.md priority 2: "Federation of Malaya 1948/1957; Malaysia 1963 (Sabah, Sarawak,
Singapore); Singapore leaves 1965"), on Malaysia's own map: the Malayan Union (1946) of the nine Malay states, Penang
and Malacca; the Federation of Malaya (1948) and the Emergency (1948–1960); independence (1957); Malaysia (1963), with
Singapore, Sabah and Sarawak, Brunei staying out; Singapore's departure (1965); the end of Indonesia's confrontation
(1966); the riots of 13 May 1969; and the federal territories carved out of Selangor and Sabah (Kuala Lumpur 1974,
Labuan 1984, Putrajaya 2001).

Shapes: Malaysia's own land is the map's states, as the parts forming (PARTS: North Borneo, with Labuan, and Sarawak
British crown colonies until 1963; Kuala Lumpur and Putrajaya part of Selangor, and Labuan of Sabah, until they became
federal territories: only they change then, Selangor and Sabah drawn whole throughout). Singapore, a piece in the
history colour, is the map's own Singapore. The map draws East Malaysia moved closer to the peninsula, in its own frame,
as it always does. Drawn with today's borders.

Sabah has been claimed by the Philippines since 1962 (the app's disputes list: "dormant"); it is drawn as Malaysia's
from 1963, as the app's map draws it, and no caption takes a side.

Facts from English Wikipedia (in the scratchpad's wiki/, in my own words): "Malayan Union" (1 April 1946), "Federation
of Malaya" (1948; independence 31 August 1957), "North Borneo" and "Crown Colony of Sarawak" (crown colonies 1946–1963),
"Formation of Malaysia" (16 September 1963; Brunei's refusal; Singapore's separation on 9 August 1965), "Proclamation
of Singapore", "Malayan Emergency" (16 June 1948 – 31 July 1960; 11,107 killed in all by its infobox),
"Indonesia–Malaysia confrontation" (20 January 1963 – 11 August 1966), "13 May incident" (196 dead by official
sources; from nearly 600 to over a thousand by others), "Federal Territories (Malaysia)" (Kuala Lumpur 1 February 1974,
Labuan 16 April 1984, Putrajaya 1 February 2001), "Flag of Malaysia" (the 11-stripe flag of 26 May 1950, the 14-stripe
flag of 16 September 1963) and "Flag of Singapore" (3 December 1959).
"""
import shapely

import tlkit

TITLE = "How Malaysia formed"
KIND = "land"
MAP = "my"
GROUP = "country"
SUBJECTS = ["MYS", "SGP"]
MIN, MAX = 1946, 2024
INTRO = "Drag back through Malaysia's history"
WHO, WHOSE = "Malaysia", "Malaysia's"
NOTE = "Drawn with today's borders."
SPEED = 1100
TWO_LINE = True
CREDIT = "Borders: Natural Earth. Flags: Wikimedia Commons (public domain)."
HOLDERS = {}

# ----- the states forming (each part's unit from that year: "@" itself, a key of UNITS, "~KEY" another's then) -----
UNITS = {
    "SEL": "Selangor",
    "SAB": "Sabah",
    "NBO": "North Borneo, a British crown colony (with Labuan)",
    "SAR": "Sarawak, a British crown colony",
}
_ALL = [(1946, "@")]
PARTS = {
    # the nine Malay states, and the Straits Settlements of Penang and Malacca: the Malayan Union of 1946
    "MY-01": _ALL, "MY-02": _ALL, "MY-03": _ALL, "MY-05": _ALL, "MY-06": _ALL, "MY-08": _ALL, "MY-09": _ALL,
    "MY-10": _ALL, "MY-11": _ALL, "MY-04": _ALL, "MY-07": _ALL,
    "MY-14": [(1946, "SEL"), (1974, "@")],  # Kuala Lumpur, carved out of Selangor
    "MY-16": [(1946, "SEL"), (2001, "@")],  # Putrajaya, likewise
    "MY-12": [(1946, "~NBO"), (1963, "@")],  # Sabah (North Borneo until 1963)
    "MY-15": [(1946, "~NBO"), (1963, "SAB"), (1984, "@")],  # Labuan, carved out of Sabah
    "MY-13": [(1946, "~SAR"), (1963, "@")],  # Sarawak
}
PAIRS = True


def _map():
    return tlkit.map_parts("my")


def pieces():
    m = _map()
    return [
        tlkit.piece("sg", "Singapore", m["T-SGP"], [(1963, 1965)], tol=0.002, nd=3,
                    # ("as" the card's own words, for "No longer part of Malaysia" once it left, not "Malaysia's")
                    **{"as": "Part of Malaysia", "from": "Britain: a self-governing colony from 1959, which joined Malaysia on 16 September 1963; "
                               "it separated on 9 August 1965 and became an independent republic"}),
    ]


def today():
    """Today's border of Malaysia (the map's own outline, East Malaysia in its frame), drawn dashed to compare with."""
    m = _map()
    g = tlkit.union(*(v for k, v in m.items() if k.startswith("MY-"))).simplify(0.01)
    lines = [list(r.coords) for p in getattr(g, "geoms", [g]) for r in [p.exterior] if p.area > 0.01]
    return tlkit.rounded(shapely.MultiLineString(lines), 3)


F = lambda *fl: {"f": [list(x) for x in fl]}
STOPS = [
    (1946, "Britain unites the Malay states, Penang and Malacca as the Malayan Union", F(("uk", "Britain"))),
    (1948, "The Federation of Malaya replaces the Union. The Emergency, a communist guerrilla war, begins"),
    (1957, "Malaya becomes independent (31 August 1957)", F(("malaya", "the Federation of Malaya"))),
    (1960, "The Emergency ends after 12 years: about 11,000 killed"),
    (1963, "Malaya joins Singapore, Sabah and Sarawak as Malaysia; Brunei stays out", F(("my", "Malaysia"))),
    (1965, "Singapore separates from Malaysia (9 August 1965) and becomes independent", F(("sg", "Singapore"))),
    (1966, "Indonesia ends its armed confrontation of Malaysia, begun in 1963"),
    (1969, "Riots after an election: 196 dead by the official count, 600 to over 1,000 by others"),
    (1974, "Kuala Lumpur becomes a federal territory, separate from Selangor"),
    (1984, "Labuan becomes a federal territory, separate from Sabah"),
    (2001, "Putrajaya, the new seat of government, becomes a federal territory"),
]
