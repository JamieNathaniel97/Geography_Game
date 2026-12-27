"""New Kingdom Egypt, about 1550–1069 BC (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's New Kingdom (state 988), Hittites (540) and Mitanni (940). The Hyksos north and the divided Egypt of 1069 BC are cut from the New
Kingdom's own shape by hand (Cliopatria's for the 1550s are thin strips).

Facts: English Wikipedia, in my own words: "New Kingdom of Egypt", "Hatshepsut", "Thutmose III", "Battle of Megiddo (15th century BC)", "Akhenaten", "Ramesses II",
"Battle of Kadesh", "Late Bronze Age collapse".
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "New Kingdom Egypt, about 1550–1069 BC"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["egypt-nk"]
MIN, MAX = -1550, -1069
CREDIT = _CREDIT
NOTE = "Borders and dates are approximate. Most of the land shown is desert: people lived along the Nile."

HOLDERS = {
    "egypt": {"n": "New Kingdom Egypt", "short": "Egypt", "col": colour(988), "years": "about 1550–1069 BC", "cap": "Thebes, Amarna, then Pi-Ramesses",
              "note": "Egypt at its largest and richest: the time of the tombs in the Valley of the Kings."},
    "hyksos": {"n": "Hyksos kings", "short": "Hyksos", "col": "#8a5fa8", "years": "about 1650–1530 BC", "cap": "Avaris", "note": "Kings whose families came from western Asia."},
    "mitanni": {"n": "Mitanni", "short": "Mitanni", "col": "#4f8a4c", "years": "about 1550–1260 BC"},
    "hittite": {"n": "Hittite Empire", "short": "Hittites", "col": "#4d6fb5", "years": "about 1650–1180 BC", "cap": "Hattusa"},
    "priests": {"n": "High priests of Amun", "short": "Priests of Amun", "col": "#b9973a", "years": "from about 1069 BC", "cap": "Thebes"},
}


@functools.cache
def pieces():
    e = states((988, -1450))
    cut = lambda *b: tlkit.polygonal(states((988, -1450)).intersection(tlkit.box(*b)))
    home = cut(24.0, 22.0, 34.25, 32.0)
    late = lambda y: {"egypt": states((988, y))}
    return cells([(-1550, {"egypt": cut(24.0, 24.0, 36.0, 27.4), "hyksos": cut(28.5, 27.4, 34.8, 32.0)}), (-1530, {"egypt": home}),
                  (-1480, {"egypt": tlkit.union(home, cut(24.0, 10.0, 40.0, 22.1))}),
                  (-1457, {"egypt": e, "mitanni": states((940, -1450)), "hittite": states((540, -1450))}),
                  (-1345, {**late(-1350), "mitanni": states((940, -1350)), "hittite": states((540, -1350))}),
                  (-1274, {**late(-1200), "hittite": states((540, -1250))}), (-1178, late(-1200)), (-1150, late(-1100)),
                  (-1069, {"egypt": cut(24.0, 28.8, 34.25, 32.0), "priests": cut(24.0, 24.0, 36.0, 28.8)})], HOLDERS, tol=0.04)


V = tlkit.view
V_NILE = V(24, 16, 42, 33.5)
V_ALL = V(23, 16, 46, 41)
V_NORTH = V(26, 24, 45, 42)
THE, PIR = (32.64, 25.72), (31.83, 30.8)
STOPS = [
    stop(-1550, "The Hyksos, kings with roots in western Asia, rule the north of Egypt. In the south, the kings of Thebes fight to drive them out.", V_NILE,
         [("capital", *THE, "Thebes"), ("city", 31.82, 30.79, "Avaris")]),
    stop(-1530, "King Ahmose wins, and joins Egypt together again. The New Kingdom begins, and its armies push south into Nubia.", V_NILE,
         [("capital", *THE, "Thebes"), ("battle", 31.82, 30.79, "Avaris")]),
    stop(-1471, "Hatshepsut, a woman, rules as pharaoh for about 20 years. Her ships bring incense and living myrrh trees from the land of Punt.", V_NILE,
         [("crown", *THE, "Thebes"), ("ship", 37.6, 20.5, "To Punt")]),
    stop(-1457, "Thutmose III wins at Megiddo: the first battle recorded in detail. He goes on to reach the Euphrates. The empire is at its largest.", V_ALL,
         [("battle", 35.18, 32.58, "Megiddo"), ("capital", *THE, "Thebes")]),
    stop(-1345, "Pharaoh Akhenaten puts one god, the Aten (the sun's disc), above all, and builds a new capital. Under Tutankhamun the old gods return.", V_ALL,
         [("capital", 30.9, 27.65, "Amarna"), ("city", *THE, "Thebes")]),
    stop(-1274, "Ramesses II fights the Hittites at Kadesh, with about 5,000 chariots in all. He claims a great victory, but neither side wins.", V_NORTH,
         [battle("Battle of Kadesh", "Kadesh"), ("capital", *PIR, "Pi-Ramesses")]),
    stop(-1258, "Some 15 years later the two empires make peace. The treaty still survives. In Nubia, Ramesses cuts the temples of Abu Simbel into a cliff.", V_ALL,
         [("treaty", 34.62, 40.02, "Hattusa"), ("star", 31.63, 22.34, "Abu Simbel"), ("capital", *PIR, "Pi-Ramesses")]),
    stop(-1178, "Cities and empires fall around the eastern Mediterranean, the Hittites among them. Ramesses III beats raiders called the 'Sea Peoples'.", V_ALL,
         [("battle", 32.2, 31.3, "Sea Peoples"), ("capital", *PIR, "")]),
    stop(-1150, "Food runs short. The men who build the royal tombs stop work: the first strike on record. Egypt loses its lands in Asia.", V_ALL,
         [("star", 32.6, 25.73, "Tomb builders' village")]),
    stop(-1069, "In about 1069 BC the New Kingdom ends. Kings rule the north, and the priests of Amun rule the south. Nubia is lost.", V_NILE,
         [("capital", 31.88, 30.98, "Tanis"), ("capital", *THE, "Thebes")]),
]
