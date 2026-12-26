"""The Kingdom of Kush, 1000 BC to AD 350 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Kingdom of Kush (state 759; it includes Egypt around 700 BC), Neo-Assyrian Empire, Assyrian Egypt, Roman Empire and Kingdom of
Axum.

Facts: English Wikipedia, in my own words: "Kingdom of Kush" (Napata, then Meroë; Napata sacked by Psamtik II, about 593 BC; Amanirenas against Rome;
Meroë taken by Aksum), "Piye", "Taharqa", "Twenty-fifth Dynasty of Egypt" (744–656 BC), "Meroë", "Nubian pyramids" (about 255, more than Egypt has).
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Kingdom of Kush, 1000 BC to AD 350"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["kush"]
MIN, MAX = -1000, 360
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "kush": {"n": "Kingdom of Kush", "short": "Kush", "col": colour(759), "years": "about 1000 BC to AD 350", "cap": "Napata, then Meroë",
        "note": "A kingdom of the Nile in today's Sudan, south of Egypt. Its own writing can be read aloud, but isn't yet understood."},
    "assyria": {"n": "Assyria, and Egypt under it", "short": "Assyria", "col": colour(978), "years": "671–about 655 BC", "cap": "Nineveh"},
    "rome": {"n": "Roman Empire", "short": "Rome", "col": colour(1254), "cap": "Rome"},
    "aksum": {"n": "Kingdom of Aksum", "short": "Aksum", "col": colour(691), "cap": "Aksum"},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    within = lambda g, *b: tlkit.polygonal(g.intersection(tlkit.box(*b)))
    return cells([
        (-1000, {"kush": s(-1000, 759)}),
        (-730, {"kush": s(-700, 759)}),
        (-671, {"kush": s(-675, 759), "assyria": tlkit.union(s(-650, 978), s(-650, 84))}),
        (-590, {"kush": s(-600, 759)}),
        (-25, {"kush": s(-25, 759), "rome": within(s(-20, 1254), 24, 20, 40, 34)}),
        (350, {"kush": s(300, 759), "aksum": s(350, 691)}),
        (355, {"aksum": s(350, 691)}),
    ], HOLDERS)


V = tlkit.view
V_K = V(27, 14, 40, 25)
V_ALL = V(24, 14, 42, 33)
STOPS = [
    stop(-1000, "After about 1000 BC Egypt no longer rules Nubia, to its south. Kings rise at Napata, below a mountain sacred to the god Amun.", V_K,
         [("capital", 31.83, 18.53, "Napata")]),
    stop(-730, "In about 730 BC King Piye sails down the Nile and conquers Egypt. For some 70 years kings of Kush are its pharaohs.", V_ALL,
         [("capital", 31.83, 18.53, "Napata"), ("battle", 31.25, 29.85, "Memphis")]),
    stop(-690, "Taharqa builds temples from Nubia to the Delta. The Kushites build pyramids again, long after the Egyptians stopped.", V_ALL,
         [("city", 32.66, 25.72, "Thebes")]),
    stop(-671, "Assyria invades with iron weapons. It takes Memphis in 671 BC, and sacks Thebes in about 663. Kush goes back to the south.", V_ALL,
         [("battle", 31.25, 29.85, "Memphis")]),
    stop(-590, "An Egyptian army sacks Napata in about 593 BC. Later the kings live at Meroë, further south, rich in iron and gold.", V_K,
         [("battle", 31.83, 18.53, "Napata"), ("capital", 33.75, 16.94, "Meroë")]),
    stop(-300, "Kings and queens are buried at Meroë under small, steep pyramids. Kush built more pyramids than Egypt did.", V_K,
         [("capital", 33.75, 16.94, "Meroë")]),
    stop(-24, "When Rome takes Egypt, Queen Amanirenas attacks it. Rome sacks Napata, but in the end makes peace on good terms for Kush.", V_ALL,
         [("battle", 31.83, 18.53, "Napata")]),
    stop(350, "Trade moves to the Red Sea, and Kush grows weaker. In about 350 the army of Aksum, from today's Ethiopia, reaches Meroë.", V_ALL,
         [("battle", 33.75, 16.94, "Meroë"), ("capital", 38.72, 14.13, "Aksum")]),
]
