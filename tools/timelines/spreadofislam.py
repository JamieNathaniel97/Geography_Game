"""The spread of Islam, 622–1500 (Timelines.md, "C. World stories", 6): a story on the time machine's map.

The list asks for 622–750, which the Umayyads' story covers too. So this one tells what that one doesn't: how the caliphate's rule came first and the faith more
slowly, and how it spread later by trade and teaching, to about 1500.

Shapes: the caliphate from Cliopatria (Rashidun, and Umayyad as tools/medieval.py puts it right); Medina and Arabia in 622–632 and the later spread are drawn by hand, very roughly, with soft edges.

Facts: English Wikipedia, in my own words: "Muhammad", "Hijrah", "Rashidun Caliphate", "Muslim conquest of Egypt", "Muslim conquest of Persia", "Siege of Jerusalem (636–637)",
"Umayyad conquest of Hispania", "Umayyad conquest of Sindh", "Battle of Talas", "Spread of Islam", "Mansa Musa".
"""
import functools

import medieval
import tlkit
from worldstory import battle, cells, discs, states, stop

TITLE = "The spread of Islam, 622–1500"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "world", []
MIN, MAX = 622, 1500
CREDIT = "Borders: Cliopatria (CC BY 4.0). Later spread drawn by hand; very approximate."
NOTE = "Who ruled is approximate; where people became Muslims, very approximate."

HOLDERS = {
    "caliphate": {"n": "Land ruled by Muslims, to 750", "short": "Ruled by the caliphs", "col": "#3f9e63", "years": "622–750",
                  "note": "Muhammad's Arabia, then the caliphate. For a long time most people in it were Christians, Zoroastrians, Jews and others."},
    "faith": {"n": "Where most people became Muslims later, roughly", "short": "Later, by trade and teaching", "col": "#e0c04a", "soft": True, "years": "750–1500",
              "note": "By merchants, teachers and Sufis, and in some places by conquest. Very approximate."},
    "byzantine": {"n": "Byzantine Empire", "short": "Byzantines", "col": "#8e62b8", "cap": "Constantinople"},
    "sasanian": {"n": "Sasanian Persia", "short": "Persia", "col": "#c07a3a", "years": "until 651", "cap": "Ctesiphon"},
}


@functools.cache
def _c(*a3):
    return tlkit.union(*[tlkit.country(x) for x in a3])


def _near(*spots):
    """Land round places: (lon, lat, how many degrees round it), ..."""
    return tlkit.union(*[discs([(x, y)], r) for x, y, r in spots])


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "balearics plazas", "byz": "byzantine",
         "own": {"ceuta": [(697, 709, "byzantine"), (709, 1415.64, "caliphate")], "melilla": [(709, 1497.71, "caliphate")]}}  # (Portugal's and Spain's from then)


# (Sumatra's west and east islands, the Mentawais, Bangka and Belitung: not yet)
ISLANDS = {(98.5, -3.4, 100.5, -0.8): None, (105.0, -3.5, 108.5, -1.4): None}


@functools.cache
def pieces():
    u = medieval.umayyad
    greek = tlkit.admin1("TUR", ["Edirne", "Kirklareli", "Tekirdag", "Istanbul", "Çanakkale", "Yalova", "Kocaeli", "Trabzon"])  # (still Byzantine, or Trebizond's, in 1324)
    byz = lambda y: tlkit.polygonal(states((154, y)).difference(tlkit.box(-20, 30, 0, 50)))
    before = lambda y: tlkit.polygonal(states((362, y)).difference(tlkit.box(-20, 30, 0, 50)))  # (the source's Eastern Roman Empire, until 632)
    arabia = tlkit.polygonal(_c("SAU", "YEM", "OMN", "ARE", "QAT", "BHR", "KWT"))
    first = states((1159, 634))
    r = lambda y: tlkit.polygonal(tlkit.union(arabia, states((1159, y))))
    old = u(740)
    more = lambda g: tlkit.polygonal(g.difference(old))
    y1000 = more(_near((-6, 17.5, 3), (0, 16.5, 3), (42, 9.5, 2.2), (45.3, 2.1, 1.6), (39.5, -5.5, 1.6), (67, 41, 5), (61, 42, 3), (73, 40.5, 3)))
    y1300 = tlkit.union(y1000, more(tlkit.union(tlkit.polygonal(_c("TUR").difference(greek)), _near((-7, 14.5, 4), (-1.5, 16.6, 2.2), (8, 13, 4), (14, 13, 3.5), (40.5, -3.5, 1.8), (39.8, -9, 1.5), (74, 31, 4.5), (48, 48, 4), (60, 46, 6), (75, 38.8, 3), (96, 5, 1.2), (31.5, 19, 1.9)))))
    y1500 = tlkit.union(y1300, more(tlkit.union(greek, _near((90, 23.8, 2.6), (101.5, 4, 2.2), (99, 2.5, 2.6), (103, -1, 2.4), (110.5, -7, 3.2), (82, 42, 4), (35, 14, 3), (114, 4.5, 1.2), (20, 42.5, 1.2), (69, 47, 6), (33, 16.5, 2.4)))))
    return cells([
        (622.7, {"caliphate": discs([(39.6, 24.5)], 1.2), "byzantine": before(623), "sasanian": states((1286, 623))}),  # (Persia held Syria and Egypt then, until 629; the source has Egypt from 623, historians from 621)
        (632.4, {"caliphate": arabia, "byzantine": byz(633), "sasanian": states((1286, 633))}),
        (642, {"caliphate": r(642), "byzantine": byz(645), "sasanian": tlkit.polygonal(_c("IRN", "TKM").difference(r(642)))}),
        (656, {"caliphate": tlkit.union(r(655), _c("IRN")), "byzantine": byz(656)}),
        (712.5, {"caliphate": tlkit.union(u(712.9), arabia), "byzantine": byz(712)}),
        (750, {"caliphate": tlkit.union(old, arabia)}),
        (1000, {"caliphate": tlkit.union(old, arabia), "faith": y1000}),
        (1324, {"caliphate": tlkit.union(old, arabia), "faith": y1300}),
        (1500, {"caliphate": tlkit.union(old, arabia), "faith": y1500}),
    ], HOLDERS, tol=0.06, tiny=0.4)


V = tlkit.view
V_ARA = V(25, 11, 65, 43)
V_ALL = V(-12, 8, 80, 46)
V_W = V(-18, -12, 62, 44)
STOPS = [
    stop(622.7, "In 622 Muhammad, whom Muslims see as God's last prophet, moves from Mecca to Medina with his followers. The Islamic calendar starts here.", V_ARA,
         [("city", 39.83, 21.42, "Mecca"), ("star", 39.61, 24.47, "Medina")]),
    stop(632.45, "When he dies in 632, most of Arabia follows him. To the north, two empires, Byzantium and Persia, are worn out by war with each other.", V_ARA,
         [("star", 39.61, 24.47, "Medina")]),
    stop(642.8, "The caliphs, who lead the Muslims after him, send armies out. They take Syria, Jerusalem and Egypt from Byzantium, and Iraq from Persia.", V_ARA,
         [battle("Battle of Yarmouk", "Yarmouk"), ("city", 31.25, 30.03, "Fustat (Cairo)")]),
    stop(656, "Persia's last Sasanian king is killed in 651. Christians, Jews and Zoroastrians may keep their faith, and pay a special tax.", V_ALL),
    stop(712.5, "Armies reach Spain and Sindh in 711. But rule comes first, faith slowly: most people in these lands are still not Muslims.", V_ALL,
         [("battle", -5.35, 36.14, "Gibraltar"), ("battle", 67.52, 24.75, "Debal")]),
    stop(751.6, "In 751 an Arab army beats a Chinese one far away in Central Asia, at Talas. The great conquests end about here.", V(25, 15, 95, 52), [("battle", 72.2, 42.5, "Talas")]),
    stop(1000, "Over the next centuries most people from Morocco to Iran become Muslims. Merchants carry Islam across the Sahara and down Africa's coast.", V_W,
         [("city", -8.0, 15.77, "Koumbi Saleh"), ("city", 44.4, 33.3, "Baghdad")]),
    stop(1324.5, "In 1324 Mansa Musa, king of Mali, goes to Mecca with a fortune in gold. Islam also grows in Turkey, on the steppe and in India.", V_W,
         [("city", -3.0, 16.77, "Timbuktu"), ("star", 39.83, 21.42, "Mecca")]),
    stop(1500, "By 1500 traders and teachers have brought Islam to Malaya, Sumatra and Java. Today Indonesia has more Muslims than any other country.", V(60, -12, 125, 42),
         [("city", 102.25, 2.19, "Malacca"), ("city", 95.32, 5.55, "Aceh")]),
]
