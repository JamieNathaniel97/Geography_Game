"""The First World War, 1914–1918 (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines.

Shapes: Cliopatria's states of 1914. The front lines are by hand, from the towns each ran by on its date (approximate, within some 20 km), after English Wikipedia's articles on the battles below. Small
gains (the Isonzo, the Somme, Passchendaele) are too thin for this map. Not shown: the war in Africa and the Pacific, Persia, Libya's Senussi, Arabia south of Aqaba, and the Allies' troops in north Russia.

Facts: English Wikipedia, in my own words, read 2026-12-29: "World War I" (15 to 22 million deaths), "First Battle of the Marne" (within 40 km of Paris), "Battle of Tannenberg", "Race to the Sea", "Siege of Przemyśl", "Gallipoli
campaign", "Armenian genocide" (around a million killed on death marches; 800,000 to 1.2 million deported), "Great Retreat (Russia)", "Serbian campaign", "Battle of Verdun" (714,000 casualties), "Battle of the Somme" (19,240 British dead
on 1 July 1916), "Brusilov offensive", "Romania in World War I" (in on 27 August 1916; armistice 9 December 1917), "Mesopotamian campaign", "Battle of Passchendaele", "Battle of Caporetto" (over 100 km), "Battle of Jerusalem", "Treaty of
Brest-Litovsk" (3 March 1918; a third of the empire's people), "German spring offensive" (56 km from Paris on 3 June), "Hundred Days Offensive", "Macedonian front" (Bulgaria's armistice, 29 September 1918), "Battle of Megiddo (1918)" (Damascus,
1 October), "Armistice of Mudros" (30 October), "Battle of Vittorio Veneto" (armistice in force on 4 November), "Armistice of 11 November 1918".
"""
import functools

import tlkit
from warstory import War, both, c, clio, cut, route, spans, stop, zone

TITLE = "The First World War, 1914–1918"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "ww1"
MIN, MAX = 1914, 1919
CREDIT = "Borders: Cliopatria (CC BY 4.0) and the app's world map; front lines by hand, approximate. Flags: Wikimedia Commons."
NOTE = "The front lines are approximate."
OFF_FRONT = {"Sarajevo", "Gallipoli"}  # (the shots that set the war off; a landing on the coast)

W = War(
    a={"n": "The Allies", "by": "the Allies", "short": "Allies", "col": "#4d7fd0", "note": "France, Britain, Russia, Serbia and Belgium from 1914; Italy from 1915; Romania and Portugal from 1916; the United States and Greece from 1917; and Japan, whose war was in Asia."},
    b={"n": "The Central Powers", "by": "the Central Powers", "short": "Central Powers", "col": "#cf6a4a", "note": "Germany and Austria-Hungary from 1914, the Ottoman Empire from the end of October 1914 and Bulgaria from October 1915."},
    others={"out": {"n": "Out of the war", "short": "Out of the war", "col": "#8b8f98", "note": "Russia stopped fighting in December 1917, and so did Romania, which had lost its ally; Bulgaria, the Ottomans and Austria-Hungary in the autumn of 1918."}})
HOLDERS = W.HOLDERS

# ----- the western front, from the North Sea or the Dutch border to Switzerland; the land behind it (to the east) -----
_E = [(9.0, 47.4), (9.0, 53.0)]
_SOUTH = [(5.4, 49.3), (5.6, 49.15), (5.65, 48.95), (5.55, 48.87), (5.9, 48.9), (6.2, 48.87), (6.55, 48.65), (6.85, 48.4), (7.0, 48.1), (7.05, 47.8), (7.15, 47.4)]
MARNE = [(5.1, 51.6), (5.05, 51.0), (4.48, 51.0), (4.1, 51.0), (3.9, 50.85), (3.39, 50.6), (3.05, 50.36), (2.75, 50.27), (2.25, 49.95), (2.1, 49.6), (2.45, 49.28), (2.65, 49.15), (2.95, 48.99), (3.08, 48.83), (3.5, 48.72), (3.99, 48.72), (4.58, 48.7), (4.99, 48.82), (5.05, 49.0),
         (5.1, 49.2), (5.35, 49.3), (5.6, 49.2), (5.75, 49.0), (6.05, 48.93), (6.3, 48.75), (6.4, 48.58), (6.7, 48.42), (6.95, 48.25), (7.0, 48.0), (7.1, 47.8), (7.15, 47.4)]
TRENCH = [(2.72, 51.2), (2.85, 51.04), (2.87, 50.95), (2.98, 50.88), (2.94, 50.79), (2.9, 50.7), (2.82, 50.6), (2.77, 50.45), (2.82, 50.3), (2.75, 50.1), (2.72, 49.85), (2.8, 49.7), (2.98, 49.56), (3.3, 49.42), (3.75, 49.38), (4.1, 49.28), (4.7, 49.2), (5.1, 49.25)] + _SOUTH
VERDUN = TRENCH[:-len(_SOUTH)] + [(5.25, 49.24), (5.38, 49.23), (5.47, 49.18)] + _SOUTH[1:]
HINDENBURG = [(2.72, 51.2), (2.85, 51.04), (2.9, 50.95), (3.02, 50.9), (2.99, 50.79), (2.95, 50.7), (2.85, 50.6), (2.85, 50.45), (2.95, 50.27), (3.15, 50.1), (3.22, 49.85), (3.33, 49.65), (3.45, 49.45), (3.8, 49.43), (4.1, 49.3), (4.7, 49.22), (5.1, 49.27)] + _SOUTH
SPRING18 = [(2.72, 51.2), (2.85, 51.04), (2.87, 50.93), (2.88, 50.83), (2.78, 50.77), (2.63, 50.74), (2.55, 50.64), (2.68, 50.55), (2.82, 50.5), (2.83, 50.3), (2.68, 50.12), (2.62, 49.98), (2.52, 49.87), (2.44, 49.76), (2.5, 49.62), (2.8, 49.55), (3.0, 49.5), (3.1, 49.35), (3.13, 49.2),
            (3.25, 49.07), (3.42, 49.03), (3.65, 49.05), (3.88, 49.08), (3.95, 49.2), (4.05, 49.29), (4.3, 49.2), (4.7, 49.2), (5.1, 49.25)] + _SOUTH
OCT18 = [(2.72, 51.2), (2.9, 51.02), (3.1, 50.93), (3.08, 50.8), (2.95, 50.68), (2.88, 50.55), (2.95, 50.4), (3.12, 50.28), (3.25, 50.15), (3.3, 49.95), (3.35, 49.8), (3.42, 49.62), (3.55, 49.47), (3.85, 49.4), (4.15, 49.34), (4.6, 49.28), (5.0, 49.3), (5.4, 49.3), (5.65, 49.15),
         (5.8, 49.02), (6.02, 48.95), (6.2, 48.87), (6.55, 48.65), (6.85, 48.4), (7.0, 48.1), (7.05, 47.8), (7.15, 47.4)]
NOV18 = [(3.8, 51.4), (3.78, 51.1), (3.75, 50.85), (3.82, 50.65), (3.97, 50.48), (4.12, 50.3), (4.2, 50.05), (4.5, 49.9), (4.72, 49.78), (4.96, 49.7), (5.2, 49.52), (5.45, 49.38), (5.68, 49.18), (5.82, 49.03), (6.02, 48.95), (6.2, 48.87), (6.55, 48.65), (6.85, 48.4), (7.0, 48.1),
         (7.05, 47.8), (7.15, 47.4)]
west = lambda line: zone(line, *_E, (line[0][0], 53.0))

# ----- the eastern front, north to south; the land west of it -----
_W = [(27.5, 47.0), (15.0, 45.0), (15.0, 57.5)]
AUG14 = [(21.0, 55.6), (21.1, 54.95), (21.05, 54.6), (21.1, 54.3), (21.2, 53.95), (20.95, 53.7), (20.5, 53.65), (20.1, 53.6), (19.9, 53.3), (19.7, 53.0), (18.9, 52.9), (18.5, 52.4), (18.0, 52.1), (18.4, 51.5), (18.9, 50.9), (19.6, 50.3), (20.6, 50.35), (21.5, 50.6), (22.6, 50.95),
         (23.3, 50.85), (23.8, 50.6), (24.1, 50.2), (24.6, 49.7), (24.9, 49.2), (25.4, 48.8), (26.0, 48.5), (26.6, 48.25)]
WINTER15 = [(20.9, 55.7), (21.4, 55.25), (22.3, 55.05), (22.4, 54.6), (22.0, 54.25), (22.1, 53.9), (21.9, 53.6), (21.0, 53.35), (20.3, 53.1), (19.8, 52.65), (20.0, 52.35), (20.2, 52.1), (20.1, 51.8), (20.1, 51.45), (20.5, 51.1), (20.55, 50.6), (20.85, 50.25), (20.9, 49.9), (21.1, 49.65), (21.7, 49.4),
            (22.4, 49.2), (22.95, 49.0), (23.6, 48.75), (24.3, 48.45), (24.9, 48.1), (25.1, 47.75), (25.5, 47.6)]
AUTUMN15 = [(22.8, 57.86), (23.5, 57.2), (23.6, 56.9), (24.2, 56.7), (25.2, 56.6), (25.9, 56.4), (26.35, 55.95), (26.4, 55.5), (26.7, 55.0), (26.45, 54.5), (26.2, 54.0), (26.0, 53.4), (26.1, 52.9), (26.25, 52.3), (26.1, 51.9), (25.85, 51.4), (25.75, 50.9), (25.55, 50.4), (25.45, 49.9), (25.4, 49.4), (25.4, 49.0),
            (25.75, 48.7), (26.25, 48.4), (26.65, 48.2)]
BRUSILOV = AUTUMN15[:14] + [(26.0, 52.0), (25.4, 51.7), (25.05, 51.3), (24.8, 50.9), (24.9, 50.5), (25.0, 50.1), (25.05, 49.7), (24.95, 49.4), (24.7, 49.1), (24.5, 48.8), (24.45, 48.5), (24.65, 48.1), (24.95, 47.75), (25.2, 47.5), (25.4, 47.2)]
ROMANIA = BRUSILOV[:-1] + [(25.6, 47.1), (26.0, 46.6), (26.3, 46.2), (26.75, 45.95), (27.15, 45.75), (27.6, 45.6), (28.0, 45.4), (28.6, 45.3), (30.0, 45.2)]
DEC17 = [(24.3, 58.9), (23.4, 58.6), (24.3, 57.4), (25.0, 57.05), (25.4, 56.75), (25.9, 56.4), (26.35, 55.95), (26.4, 55.5), (26.7, 55.0), (26.45, 54.5), (26.2, 54.0), (26.0, 53.4), (26.1, 52.9), (26.25, 52.3), (26.1, 51.9), (25.4, 51.7), (25.05, 51.3), (24.9, 50.9), (25.2, 50.5), (25.7, 49.9), (26.2, 49.5),
         (26.2, 49.0), (26.35, 48.6), (26.4, 48.3), (26.0, 47.9), (25.6, 47.4)] + ROMANIA[-9:]
BREST = [(28.6, 60.0), (28.1, 59.3), (27.6, 58.7), (28.0, 57.9), (28.6, 57.3), (28.4, 56.4), (28.9, 55.6), (29.9, 55.1), (30.4, 54.5), (30.4, 53.8), (30.9, 53.0), (31.3, 52.4), (32.2, 52.3), (34.0, 52.1), (34.8, 51.4), (36.2, 50.7), (37.6, 50.3), (39.0, 49.9), (40.2, 49.6), (40.0, 48.5), (39.6, 47.6), (39.9, 47.0),
         (38.0, 46.0), (36.7, 45.2), (36.0, 44.0), (28.0, 44.0)]
east = lambda line, back=_W: zone(line, *back)
_RW = [(30.0, 42.5), (20.0, 42.5), (15.0, 45.0), (15.0, 57.5)]


@functools.cache
def lands():
    y = 1914
    L = {"de": clio(y, 472), "ah": clio(y, 89), "ot": clio(y, 1030), "bg": clio(y, 702), "ru": clio(y, 1260), "sr": clio(y, 806), "mn": clio(y, 773), "ro": clio(y, 799), "gr": clio(y, 733), "al": clio(y, 57)}
    L["de"] = both(L["de"], tlkit.box(5, 46, 24, 56.2))
    # (the borders of 1914 that are still borders of provinces today: Alsace and Lorraine's, and Trentino's)
    els = tlkit.admin1("FRA", ["Bas-Rhin", "Haute-Rhin", "Moselle"])
    L["de"] = tlkit.union(cut(L["de"], c("FRA")), both(els, c("FRA")))
    tr = both(tlkit.admin1("ITA", ["Trento", "Bozen"]), c("ITA"))
    L["ah"] = tlkit.union(cut(L["ah"], both(c("ITA"), tlkit.box(9, 45, 12.5, 48))), tr)
    L["fr"] = cut(c("FRA"), L["de"])
    L["fr"] = both(L["fr"], tlkit.box(-6, 41, 10, 52))
    L["ot"] = cut(L["ot"], tlkit.box(38.5, 10, 60, 21.5))
    L["uk"] = tlkit.union(c("GBR", "IRL", "CYP"))
    L["it"] = cut(both(c("ITA"), tlkit.box(6, 35, 19, 47.2)), L["ah"])
    L["egypt"] = cut(c("EGY"), L["ot"])
    L["maghreb"] = c("DZA", "TUN", "MAR")
    L["libya"] = c("LBY")
    return L


# when each side's lands came in and went out
IT_IN, BG_IN, OT_IN, RO_IN, PT_IN, GR_IN = 1915.39, 1915.78, 1914.83, 1916.65, 1916.19, 1917.49
RU_OUT, BG_OUT, OT_OUT, AH_OUT = 1917.95, 1918.747, 1918.83, 1918.843
SER15 = 1915.9  # (Serbia overrun; its army through Albania's mountains to Corfu)


@functools.cache
def war():
    L = lands()
    for g in (L["fr"], L["uk"], c("BEL"), L["sr"], L["mn"], L["egypt"], L["maghreb"]):
        W.home("a", g)
    W.home("a", L["ru"], None, RU_OUT)
    W.home("out", L["ru"], RU_OUT)
    W.home("a", tlkit.union(L["it"], L["libya"]), IT_IN)
    W.home("a", c("PRT"), PT_IN)
    W.home("a", L["gr"], GR_IN)
    W.home("a", L["ro"], RO_IN, RU_OUT)
    W.home("out", L["ro"], RU_OUT)
    W.home("b", tlkit.union(L["de"]))
    W.home("b", L["ah"], None, AH_OUT)
    W.home("out", L["ah"], AH_OUT)
    W.home("b", L["ot"], OT_IN, OT_OUT)
    W.home("out", L["ot"], OT_OUT)
    W.home("b", L["bg"], BG_IN, BG_OUT)
    W.home("out", L["bg"], BG_OUT)
    # the west
    for line, a, b in ((MARNE, 1914.63, 1914.72), (TRENCH, 1914.72, 1916.3), (VERDUN, 1916.3, 1917.2), (HINDENBURG, 1917.2, 1918.25), (SPRING18, 1918.25, 1918.62), (OCT18, 1918.62, 1918.85), (NOV18, 1918.85, None)):
        W.take("b", both(west(line), tlkit.union(L["fr"], c("BEL"))), a, b)
    W.take("b", c("LUX"), 1914.6)
    W.home("a", c("LUX"))
    # (south Alsace, held by France from August 1914)
    W.take("a", tlkit.polygonal(both(L["de"], tlkit.box(6.8, 47.4, 7.08, 47.9))), 1914.63)
    # the east: Russia's land taken, and the land Russia took
    for line, a, b, back in ((AUG14, 1914.63, 1914.72, _W), (WINTER15, 1914.72, 1915.5, _W), (AUTUMN15, 1915.5, 1916.55, _W), (BRUSILOV, 1916.55, 1916.9, [(25.4, 45.5)] + _W[1:]), (ROMANIA, 1916.9, 1917.65, _RW), (DEC17, 1917.65, 1918.16, _RW), (BREST, 1918.16, None, _RW)):
        z = east(line, back)
        W.take("b", both(z, tlkit.union(L["ru"], L["ro"])), a, b)
        if a < 1917.9:
            W.take("a", both(cut(tlkit.union(L["de"], L["ah"]), z), tlkit.box(19.0, 46.9, 30, 57)), a, b)
    W.take("out", L["ro"], RU_OUT + 0.4)  # (peace in May 1918; only shown as the land the Central Powers held until then)
    # the Balkans: Serbia and Montenegro, and north Albania; the line north of Salonika, which the Allies held from October 1915
    salonika = zone([(19.2, 40.55), (20.0, 40.6), (20.75, 40.95), (21.3, 41.1), (21.9, 41.12), (22.4, 41.17), (22.8, 41.2), (23.3, 41.1), (23.7, 40.9), (23.9, 40.7)], (24.2, 40.0), (24.0, 34.5), (19.0, 38.0))
    north = zone([(19.2, 40.55), (20.0, 40.6), (20.75, 40.95), (21.3, 41.1), (21.9, 41.12), (22.4, 41.17), (22.8, 41.2), (23.3, 41.1), (23.7, 40.9), (23.9, 40.7)], (26.6, 40.7), (26.6, 46.0), (17.5, 46.0), (17.5, 40.5))
    W.home("n", L["al"], None, SER15)
    W.home("a", L["al"], SER15)
    W.home("a", both(L["gr"], tlkit.box(19.0, 40.2, 27, 42)), SER15, GR_IN)
    W.take("b", both(north, tlkit.union(L["sr"], L["mn"], L["al"], L["gr"])), SER15, BG_OUT)
    # (after the breakthrough: Serbia free to the Danube by 1 November)
    W.take("b", both(L["sr"], tlkit.box(18, 43.9, 23, 46)), BG_OUT, 1918.835)
    # Italy: a strip on the Isonzo; the Piave; and the last days
    isonzo = both(L["ah"], zone([(13.35, 46.6), (13.55, 46.35), (13.62, 46.1), (13.66, 45.93), (13.6, 45.75)], (13.0, 45.6), (13.0, 46.6)))
    W.take("a", isonzo, 1915.42, 1917.82)
    piave = zone([(11.3, 45.95), (11.5, 45.87), (11.8, 45.87), (12.05, 45.85), (12.3, 45.78), (12.6, 45.65), (12.8, 45.45)], (14.2, 45.4), (14.2, 47.2), (11.3, 47.2))
    W.take("b", both(piave, L["it"]), 1917.82, 1918.84)
    W.take("a", both(L["ah"], zone([(10.4, 46.6), (11.3, 46.75), (12.3, 46.7), (13.6, 46.55), (13.9, 46.1), (14.2, 45.6), (14.2, 45.2), (13.4, 44.8)], (13.0, 45.0), (10.0, 45.0))), 1918.84)
    # the Ottoman fronts: the Caucasus, Mesopotamia, Sinai and Palestine
    cauc16 = zone([(38.7, 41.3), (38.85, 40.6), (38.9, 40.0), (39.1, 39.6), (40.0, 39.3), (40.9, 39.0), (41.5, 38.8), (42.2, 38.4), (43.0, 38.0), (44.6, 37.6)], (46.0, 38.5), (46.0, 42.0), (38.7, 42.0))
    W.take("a", both(L["ot"], cauc16), 1916.1, 1918.16)
    W.take("b", both(L["ru"], zone([(41.4, 41.9), (42.3, 41.75), (43.3, 41.2), (43.9, 40.8), (44.0, 40.2), (44.6, 39.7)], (43.5, 39.0), (40.0, 41.0))), 1918.16)
    basra, kut, baghdad, mosul = (zone(l, (50, 34), (50, 28.5), (44, 28.5)) for l in ([(44.5, 30.8), (46.0, 31.1), (47.2, 31.3), (48.2, 31.2)], [(44.5, 32.2), (45.5, 32.7), (46.5, 33.0)],
                                  [(42.2, 33.4), (43.4, 33.8), (44.0, 34.3), (44.9, 34.4), (45.6, 34.6)], [(41.2, 34.0), (42.0, 35.0), (42.8, 36.3), (44.3, 36.3), (45.5, 35.6)]))
    for z, a, b in ((basra, 1915.0, 1916.0), (kut, 1916.0, 1917.19), (baghdad, 1917.19, 1918.8), (mosul, 1918.8, None)):
        W.take("a", both(L["ot"], z), a, b)
    W.take("b", both(L["egypt"], zone([(32.75, 31.3), (32.75, 30.4), (33.0, 29.6), (33.7, 28.7), (34.3, 27.6)], (35.2, 29.0), (34.8, 31.6))), 1915.05, 1916.98)
    W.take("a", both(L["ot"], zone([(34.2, 31.45), (34.45, 31.4), (34.5, 31.2), (34.4, 30.9)], (34.0, 31.0))), 1917.0, 1917.51)
    W.take("a", both(L["ot"], zone([(35.6, 27.4), (36.7, 26.5), (37.9, 25.3), (38.7, 24.0), (40.2, 22.8), (42.0, 21.6)], (39.0, 18.5), (34.0, 26.5))), 1916.55)  # (the Arab revolt: Mecca, Jidda and the coast)
    gaza, jeru, dam = (zone(l, (37.0, 28.0), (33.0, 28.0)) for l in ([(34.2, 31.45), (34.5, 31.35), (34.9, 31.2), (35.4, 30.6), (36.0, 30.2)], [(34.6, 32.2), (35.0, 32.05), (35.35, 31.95), (35.55, 31.8), (35.6, 31.0), (36.4, 30.7)],
                       [(35.6, 34.6), (36.2, 34.9), (37.0, 36.5), (38.0, 36.2), (38.5, 33.5)]))
    for z, a, b in ((gaza, 1917.51, 1917.93), (jeru, 1917.93, 1918.74), (dam, 1918.74, None)):
        W.take("a", both(L["ot"], z), a, b)
    return W


W.H["n"] = {"n": "Albania", "short": "Albania", "col": "#a9a48f", "light": True, "note": "Independent since 1912; armies of both sides crossed it, and from 1916 they held it."}

V = tlkit.view
V_EU, V_WEST, V_EAST, V_POL, V_BALK = V(-6, 36, 40, 60), V(0.5, 47.4, 8.2, 51.8), V(16.5, 45.5, 32, 58), V(17.5, 48.8, 25.5, 55.4), V(17.5, 39.6, 28.2, 46)
V_ME, V_LEV, V_IRAQ, V_IT = V(25.5, 29.5, 49.5, 42), V(31.5, 29.4, 39.0, 37.5), V(41.5, 29.4, 49, 37), V(10.2, 44.7, 14.6, 47.2)
B = "battle"
STOPS = [
    stop(1914.6, "On 28 June 1914 a Bosnian Serb shoots Austria-Hungary's heir in Sarajevo. Within six weeks two sets of allies are at war: Germany and Austria-Hungary, against Russia, France, Britain and Serbia.", V_EU,
         [(B, 18.41, 43.86, "Sarajevo"), ("flag", 13.4, 52.5, "de-bwr"), ("flag", 16.4, 48.2, "habsburg"), ("flag", 30.3, 58.6, "ru"), ("flag", 2.35, 48.0, "fr"), ("flag", -1.3, 52.6, "uk")]),
    stop(1914.65, "In August 1914 two Russian armies march into East Prussia. At Tannenberg the Germans surround one of them, and take 92,000 prisoners. Further south, Russia pushes Austria-Hungary back.", V_POL,
         [(B, 20.25, 53.5, "Tannenberg"), ("city", 24.03, 49.84, "Lviv"), ("city", 21.01, 52.23, "Warsaw")]),
    stop(1914.68, "Germany means to beat France first, and marches through neutral Belgium. By early September it's 40 km from Paris. On the river Marne the French and the British turn it back.", V_WEST,
         [(B, 3.4, 48.95, "Marne"), ("capital", 2.35, 48.86, "Paris"), ("capital", 4.35, 50.85, "Brussels")]),
    stop(1914.9, "Both armies dig in. By November 1914 their trenches run 700 km, from the North Sea to Switzerland. For over three years this line will hardly move.", V_WEST,
         [(B, 2.89, 50.85, "Ypres"), ("capital", 2.35, 48.86, "Paris")]),
    stop(1915.2, "In the east the front is twice as long, and it moves. In March 1915 the Russians starve out the fortress of Przemyśl, with 117,000 men, and reach the Carpathian mountains.", V_POL,
         [(B, 22.77, 49.78, "Przemyśl"), ("city", 21.01, 52.23, "Warsaw")]),
    stop(1915.32, "The Ottoman Empire has joined Germany. In April 1915 Allied troops land at Gallipoli, to open the way to Constantinople. After eight months they leave, having gained nothing.", V(21.5, 36.5, 32.5, 42.2),
         [(B, 26.3, 40.2, "Gallipoli"), ("capital", 28.97, 41.01, "Constantinople")]),
    stop(1915.38, "From April 1915 the Ottoman government drives its Armenians from their homes, and sends them on death marches to the Syrian desert. About a million are killed: the Armenian genocide.", V(29, 33.5, 45.5, 42),
         [("city", 41.28, 39.9, "Erzurum"), ("city", 43.35, 38.5, "Van"), ("city", 40.15, 35.33, "Deir ez-Zor")]),
    stop(1915.5, "In May 1915 Italy joins the Allies, who have promised it Austrian land. Its armies attack along the river Isonzo eleven times in two years. They gain little, and about 190,000 of their men die.", V_IT,
         [(B, 13.62, 45.94, "Gorizia"), ("city", 13.77, 45.65, "Trieste"), ("city", 12.33, 45.44, "Venice")]),
    stop(1915.73, "In May 1915 Germany and Austria-Hungary break through in the east. In five months the Russians fall back hundreds of kilometres, and lose Warsaw. Millions of people flee with them.", V_EAST,
         [("city", 21.01, 52.23, "Warsaw"), ("city", 24.11, 56.95, "Riga"), ("city", 27.56, 53.9, "Minsk")]),
    stop(1915.95, "In October 1915 Bulgaria joins Germany's side, and Serbia is attacked from three sides. What's left of its army crosses Albania's mountains in the snow, and is shipped to Corfu.", V_BALK,
         [("capital", 20.46, 44.8, "Belgrade"), ("city", 19.92, 39.62, "Corfu"), ("city", 22.94, 40.64, "Salonika")]),
    stop(1916.4, "In February 1916 Germany attacks Verdun, to bleed France's army. It lasts ten months. Some 700,000 men on both sides are killed, wounded or missing, and the line is almost where it was.", V(3.6, 48.4, 6.9, 50.0),
         [(B, 5.38, 49.16, "Verdun")]),
    stop(1916.5, "On 1 July 1916 the British attack on the river Somme. 19,240 of their men are killed that day, the worst in their army's history. By November the Allies have gained about 10 km.", V(1.2, 49.2, 4.4, 50.9),
         [(B, 2.7, 50.0, "Somme"), ("city", 2.3, 49.9, "Amiens")]),
    stop(1916.7, "In the summer of 1916 Russia's general Brusilov breaks Austria-Hungary's front, and takes hundreds of thousands of prisoners. But it costs Russia at least half a million men.", V(21, 46.5, 30, 53),
         [(B, 25.33, 50.75, "Lutsk"), ("city", 24.71, 48.92, "Stanislav")]),
    stop(1916.95, "Romania joins the Allies in August 1916, and marches into Hungary. By December Germany, Austria-Hungary and Bulgaria have taken two thirds of the country, with its oil and wheat.", V(20.5, 42.8, 30.5, 49),
         [("capital", 26.1, 44.43, "Bucharest"), ("city", 27.59, 47.16, "Iași")]),
    stop(1917.2, "In the Middle East, Arabs rise up against Ottoman rule in 1916, with British help. In March 1917 a British army, many of its men from India, takes Baghdad.", V_ME,
         [(B, 44.4, 33.31, "Baghdad"), ("city", 39.72, 41.0, "Trabzon")]),
    stop(1917.27, "German submarines sink ships bound for Britain, American ones too. On 6 April 1917 the United States joins the Allies. Its army will take a year to arrive.", V(-78, 24, 16, 60),
         [("capital", -77.04, 38.9, "Washington"), ("ship", -24, 49, "")]),
    stop(1917.8, "From July to November 1917 the British attack at Passchendaele, near Ypres, in deep mud. They gain about 8 km. Each side loses more than 200,000 men, killed, wounded or missing.", V(1.6, 50.0, 4.8, 51.7),
         [(B, 3.02, 50.9, "Passchendaele"), ("city", 2.89, 50.85, "Ypres")]),
    stop(1917.87, "In October 1917 Germans and Austrians break through at Caporetto. Italy's army falls back over 100 km to the river Piave, and there it holds.", V_IT,
         [(B, 12.4, 45.73, "Piave"), ("city", 13.58, 46.25, "Caporetto"), ("city", 12.33, 45.44, "Venice")]),
    stop(1917.94, "In the Middle East the British fight their way out of Egypt through Gaza. On 9 December 1917 the Ottomans give up Jerusalem.", V_LEV,
         [(B, 35.22, 31.78, "Jerusalem"), ("city", 34.45, 31.5, "Gaza"), ("city", 36.3, 33.51, "Damascus")]),
    stop(1918.18, "Russia has had two revolutions in 1917, and its new Communist rulers stop fighting. The peace signed at Brest-Litovsk in March 1918 takes away a third of the old empire's people.", V(17, 43.5, 42, 61.5),
         [("treaty", 23.69, 52.1, "Brest-Litovsk"), ("capital", 37.62, 55.75, "Moscow"), ("city", 30.52, 50.45, "Kyiv")]),
    stop(1918.45, "With Russia gone, Germany moves its troops west, to win before the Americans come. From March 1918 it breaks through in four places. By June it's 56 km from Paris.", V_WEST,
         [(B, 2.3, 49.9, "Amiens"), ("capital", 2.35, 48.86, "Paris"), ("city", 4.03, 49.25, "Reims")]),
    stop(1918.745, "The Germans are worn out, and 10,000 Americans land every day. From 8 August the Allies attack, over and over. By the end of September they break the Germans' strongest line.", V_WEST,
         [(B, 3.23, 50.17, "Cambrai"), ("city", 2.3, 49.9, "Amiens")]),
    stop(1918.77, "Germany's allies give up, one by one. In September 1918 French, Serbian, British and Greek troops break through north of Salonika. Bulgaria stops fighting on 29 September.", V_BALK,
         [("city", 22.94, 40.64, "Salonika"), ("capital", 23.32, 42.7, "Sofia"), ("capital", 20.46, 44.8, "Belgrade")]),
    stop(1918.835, "In September the British break the Ottoman front in Palestine. With Arab forces they take Damascus on 1 October. The Ottomans stop fighting on 30 October.", V_LEV,
         [("city", 36.3, 33.51, "Damascus"), ("city", 37.16, 36.2, "Aleppo"), ("city", 35.22, 31.78, "Jerusalem")]),
    stop(1918.845, "Italy attacks across the Piave, as Austria-Hungary falls apart: Czechs, Poles, Hungarians and South Slavs are setting up their own states. It stops fighting on 4 November.", V_IT,
         [("city", 12.3, 45.99, "Vittorio Veneto"), ("city", 13.77, 45.65, "Trieste"), ("city", 11.12, 46.07, "Trento")]),
    stop(1918.86, "Germany's sailors and workers rise up, and its emperor flees. At 11 a.m. on 11 November 1918 the guns fall silent. Germany's army is still on foreign land; the war is lost.", V_WEST,
         [("treaty", 2.9, 49.43, "Compiègne"), ("city", 3.95, 50.45, "Mons")]),
    stop(1918.95, "15 to 22 million people have died, soldiers and civilians. Four empires have fallen: Germany's, Austria-Hungary's, Russia's and the Ottomans'. The peace treaties will redraw the map.", V_EU,
         [("capital", 13.4, 52.52, "Berlin"), ("capital", 16.37, 48.21, "Vienna"), ("capital", 28.97, 41.01, "Constantinople"), ("capital", 30.32, 59.94, "Petrograd")]),
]
BRIEFS = """
Two sets of allies go to war
Tannenberg; Russia takes Lviv
The Marne: Paris is saved
Trenches from the sea to Switzerland
Russia reaches the Carpathians
Gallipoli
The Armenian genocide
Italy joins the Allies
Russia's great retreat
Serbia is overrun
Verdun
The Somme
The Brusilov offensive
Romania is overrun
Baghdad falls to Britain
The United States joins the war
Passchendaele
Caporetto: Italy falls back
Jerusalem falls to Britain
Russia makes peace
Germany's last great attack
The Allies push back
Bulgaria gives up
The Ottomans give up
Austria-Hungary falls apart
11 November 1918: the guns stop
Four empires have fallen
"""
MOMENTS = [s["y"] for s in STOPS]
AR = lambda col, *p, at, to=None, name=None, dot=False: route(list(p), at, col, name, kind="arrow", slim=True, to=to, dot=dot, sea=False)
RED, BLUE = "#ffb199", "#a9c8ff"
ROUTES = {
    "ru14": AR(BLUE, (23.0, 53.2), (21.6, 53.35), (20.6, 53.45), at=1914.65),
    "de14": AR(RED, (6.1, 50.8), (4.5, 50.6), (3.2, 49.9), (3.0, 49.15), at=1914.68),
    "ru15": AR(BLUE, (24.6, 50.3), (23.2, 49.7), (22.3, 49.35), at=1915.2),
    "gal": route([(24.6, 38.2), (25.2, 39.3), (26.1, 40.05)], 1915.32, BLUE, kind="arrow", slim=True, sea=True),
    "arm": AR("#ffd27a", (40.3, 39.4), (39.2, 38.0), (39.6, 35.9), at=1915.38, name="Death marches"),
    "it15": AR(BLUE, (12.7, 46.0), (13.1, 45.95), (13.45, 45.95), at=1915.5),
    "gor": AR(RED, (20.2, 50.0), (22.0, 51.0), (24.8, 52.4), at=1915.73),
    "serb": AR(BLUE, (21.0, 42.7), (20.2, 42.1), (19.7, 41.2), (19.9, 40.0), at=1915.95, name="Serbia's army"),
    "bru": AR(BLUE, (27.3, 50.6), (26.2, 50.5), (25.2, 50.2), at=1916.7),
    "rom": AR(RED, (23.9, 45.8), (24.6, 44.9), (25.7, 44.5), at=1916.95),
    "bagh": AR(BLUE, (47.8, 30.5), (46.2, 32.1), (44.7, 33.1), at=1917.2),
    "us": route([(-74.0, 40.5), (-40, 47), (-5.5, 48.3)], 1917.27, BLUE, kind="arrow", slim=True, dot=True, sea=True),
    "capo": AR(RED, (13.7, 46.3), (13.2, 46.05), (12.55, 45.85), at=1917.87),
    "pal": AR(BLUE, (32.4, 30.8), (34.0, 31.1), (34.95, 31.6), at=1917.94),
    "de18": AR(RED, (3.6, 50.2), (3.0, 49.95), (2.65, 49.85), at=1918.45),
    "de18b": AR(RED, (3.75, 49.65), (3.6, 49.35), (3.4, 49.1), at=1918.45),
    "al18": AR(BLUE, (2.35, 49.85), (2.8, 49.95), (3.25, 50.0), at=1918.745),
    "mac": AR(BLUE, (22.1, 40.9), (21.95, 41.8), (21.8, 42.9), at=1918.77),
    "dam": AR(BLUE, (35.0, 32.2), (35.8, 33.0), (36.6, 35.0), at=1918.835),
    "vv": AR(BLUE, (12.2, 45.6), (12.5, 46.0), (13.1, 46.15), at=1918.845),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS)


NO_LINES = True  # (on trial, 2026-12-31: the colours alone show the front)


def FRONTS():
    t = [y for y in MOMENTS if 1914.6 < y < 1918.9]
    aegean = tlkit.box(24.2, 34, 30, 41.6)  # (Greek islands and the Turkish coast face each other there: no front line)
    return war().fronts(spans(t, 1918.9), within=tlkit.box(-10, 20, 60, 70).difference(aegean))
