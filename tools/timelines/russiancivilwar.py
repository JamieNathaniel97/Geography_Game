"""The Russian Civil War, 1917–1922 (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines.

Shapes: Cliopatria's Russian Empire of 1914, less the countries that got away from it, with their borders of today or, for Poland, of 1921 (Cliopatria). The lines are by hand, from the towns each side held on a date (approximate, often within some 50 to 100 km): this
was a war of railways and moving armies, with wide empty stretches between them. Left out, because they'd be too many for the map: Ukraine's own governments of 1917 to 1920, Makhno's anarchists and the peasants' "Green" armies, Bukhara and Khiva, and the Far
Eastern Republic (1920–1922), which Moscow ran and which is shown as the Reds'.

Facts: English Wikipedia, in my own words, read 2026-12-29: "Russian Civil War" (7 to 12 million casualties, mostly civilians; about five million dead in the famine of 1921–1922; one to two million people left), "October Revolution", "Russian Constituent Assembly", "Treaty of Brest-Litovsk",
"Czechoslovak Legion", "Execution of the Romanov family", "Allied intervention in the Russian Civil War", "Red Terror", "Alexander Kolchak", "Anton Denikin" (within 350 km of Moscow), "Orel–Kursk operation", "Pogroms during the Russian Civil War" (35,000 to 250,000 dead), "Polish–Soviet
War", "Evacuation of the Crimea" (145,693 people), "Kronstadt rebellion", "Tambov Rebellion".
"""
import functools

import tlkit
from warstory import War, both, c, clio, cut, route, spans, spot, stop, zone

TITLE = "The Russian Civil War, 1917–1922"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "russian-civil"
MIN, MAX = 1917, 1923
CREDIT = "Borders: Cliopatria (CC BY 4.0) and the app's world map; front lines by hand, approximate. Flags: Wikimedia Commons."
NOTE = "The front lines are approximate."
OFF_FRONT = {"Petrograd", "Kronstadt", "Kyiv", "Sevastopol"}  # (risings in the cities; an evacuation by sea)

W = War(
    a={"n": "The Reds (the Bolsheviks)", "by": "the Reds", "short": "Reds", "col": "#c4454d", "taken": False, "note": "The Bolshevik, later Communist, party led by Lenin, and its Red Army, built up by Trotsky."},
    b={"n": "The Whites", "by": "the Whites", "short": "Whites", "col": "#5f8fcf", "taken": False, "note": "The Bolsheviks' enemies, from monarchists to democrats, under generals who never joined up: Kolchak in Siberia, Denikin and then Wrangel in the south, Yudenich near Petrograd, and Miller in the north. Britain, France, Japan and the United States sent them arms and some troops."},
    p={"n": "Poland", "by": "Poland", "short": "Poland", "col": "#b07cc0", "note": "Independent again from November 1918."},
    others={"g": {"n": "Held by Germany and its allies", "short": "Germany and its allies", "col": "#8d8a72", "hatch": True, "note": "Under the peace of Brest-Litovsk, until Germany's defeat in November 1918. In Ukraine, Germany and Austria-Hungary kept a government of their choice."},
            "n": {"n": "New countries", "short": "New countries", "col": "#d1a94e", "note": "Finland, Estonia, Latvia and Lithuania became independent and stayed so until 1940. Georgia, Armenia and Azerbaijan were independent from 1918 until the Red Army came in 1920 and 1921."}})
HOLDERS = W.HOLDERS

BREST = [(28.6, 60.0), (28.1, 59.3), (27.6, 58.7), (28.0, 57.9), (28.6, 57.3), (28.4, 56.4), (28.9, 55.6), (29.9, 55.1), (30.4, 54.5), (30.4, 53.8), (30.9, 53.0), (31.3, 52.4), (32.2, 52.3), (34.0, 52.1), (34.8, 51.4), (36.2, 50.7), (37.6, 50.3), (39.0, 49.9), (40.2, 49.6), (40.0, 48.5), (39.6, 47.6), (39.9, 47.0)]
_BW = [(38.0, 46.0), (36.7, 45.2), (36.0, 44.0), (28.0, 44.0), (17.0, 45.0), (17.0, 60.0)]
# what the Reds held: a ring of towns, from the west round by the south, the east and the north
AUG18 = [(28.0, 61.5), (28.3, 59.3), (28.2, 57.9), (28.6, 56.4), (30.4, 54.4), (31.0, 52.8), (34.0, 52.1), (36.2, 50.8), (38.5, 50.4), (40.8, 50.9), (43.0, 50.3), (44.0, 48.8), (45.6, 47.6), (46.6, 45.8), (48.6, 45.6), (48.2, 47.5), (46.8, 49.8), (47.6, 51.4), (47.2, 52.8), (46.9, 54.0), (47.6, 55.2),
         (48.6, 56.0), (50.6, 56.6), (53.0, 56.4), (56.2, 56.6), (59.0, 57.6), (60.6, 59.0), (60.5, 61.5), (57.0, 63.0), (52.0, 63.0), (47.0, 62.6), (42.5, 62.0), (39.5, 62.7), (36.0, 63.4), (33.5, 65.0), (30.5, 66.0)]
FEB19 = [(28.0, 61.5), (28.2, 59.3), (26.8, 58.0), (24.6, 57.4), (22.4, 56.9), (22.6, 55.8), (24.0, 55.0), (24.0, 54.0), (24.8, 52.9), (25.4, 51.9), (26.2, 50.9), (28.2, 50.0), (29.0, 49.2), (32.0, 48.5), (34.8, 48.3), (37.0, 48.4), (38.6, 49.0), (40.6, 49.8), (42.6, 49.4), (44.0, 48.5), (45.6, 47.6), (46.6, 45.8),
         (48.6, 45.6), (49.0, 47.8), (49.6, 50.0), (51.8, 50.9), (54.8, 51.3), (56.6, 52.4), (57.6, 54.2), (56.9, 55.6), (55.6, 56.4), (54.0, 57.6), (53.6, 59.6), (52.0, 61.8), (47.0, 62.0), (42.5, 61.6), (39.5, 62.2), (35.5, 63.0), (32.5, 63.8), (30.0, 65.0)]
APR19 = [(28.0, 61.5), (28.2, 59.3), (27.4, 57.8), (25.2, 57.2), (23.4, 56.9), (22.9, 55.9), (24.6, 55.4), (26.0, 54.7), (25.6, 53.6), (25.6, 52.4), (26.2, 51.4), (26.0, 50.4), (26.5, 49.3), (28.4, 48.2), (29.9, 46.6), (31.0, 46.3), (34.0, 45.0), (35.6, 45.0), (36.6, 47.0), (37.8, 48.0), (39.6, 48.6), (41.8, 47.7), (43.6, 46.9),
         (45.6, 46.0), (48.6, 45.6), (49.0, 47.8), (49.4, 50.0), (51.6, 50.8), (54.4, 51.0), (55.4, 51.6), (54.0, 52.6), (52.2, 53.3), (51.2, 54.2), (50.9, 55.2), (51.6, 56.4), (52.6, 57.6), (52.8, 59.4), (51.4, 61.4), (47.0, 62.0), (42.5, 61.6), (39.5, 62.2), (35.5, 63.0), (32.5, 63.8), (30.0, 65.0)]
OCT19 = [(28.0, 61.5), (28.0, 59.6), (30.0, 59.65), (30.1, 59.3), (28.6, 58.6), (28.2, 57.4), (27.6, 56.2), (27.6, 55.6), (28.8, 55.0), (28.8, 53.6), (28.2, 52.0), (28.0, 50.8), (29.4, 50.4), (30.8, 51.3), (32.6, 52.0), (34.6, 52.5), (36.0, 53.2), (37.4, 52.8), (38.8, 52.1), (40.6, 51.7), (42.6, 51.0), (44.6, 50.7), (45.8, 49.3),
         (46.4, 47.4), (46.6, 45.6), (49.0, 45.8), (49.4, 47.6), (50.6, 49.0), (53.0, 50.0), (57.0, 50.0), (62.0, 51.0), (65.2, 52.6), (65.8, 55.0), (67.4, 56.6), (68.0, 58.4), (66.0, 61.0), (60.0, 63.0), (52.0, 63.2), (47.0, 62.6), (42.5, 62.0), (39.5, 62.7), (35.5, 63.4), (33.0, 64.6), (30.0, 65.8)]
TURKESTAN = zone([(57.0, 41.0), (59.0, 44.4), (63.0, 46.0), (68.0, 45.7), (73.0, 45.4), (78.0, 45.3), (82.0, 45.0)], (82, 34), (57.0, 34))
POLES = {"feb": [(27.8, 55.9), (27.7, 54.9), (28.6, 53.9), (28.6, 52.4), (27.8, 51.4), (27.6, 50.4), (27.2, 49.4), (26.7, 48.4)],
         "may": [(27.8, 55.9), (28.6, 55.2), (29.2, 54.2), (29.6, 53.0), (30.4, 52.0), (30.9, 50.9), (30.8, 50.0), (29.6, 49.2), (28.4, 48.1)],
         "aug": [(19.0, 53.6), (19.6, 53.0), (20.4, 52.6), (21.1, 52.3), (21.7, 51.9), (22.7, 51.4), (23.7, 50.8), (24.3, 50.2), (24.9, 49.6), (25.2, 48.9), (26.0, 48.3)]}


@functools.cache
def lands():
    L = {"ru": clio(1914, 1260), "fi": c("FIN"), "ee": c("EST"), "lv": c("LVA"), "lt": c("LTU"), "pl": clio(1922, 1301), "cau": c("GEO", "ARM", "AZE")}
    # (Cliopatria's coast is a little further out than the world map's: the threads between them go with the country beside them)
    L["fi"] = tlkit.union(L["fi"], both(L["ru"], zone([(19.0, 59.7), (27.4, 60.1), (28.0, 60.6), (29.6, 61.4), (31.2, 62.6), (30.0, 64.0), (29.8, 66.0), (29.0, 68.0), (28.6, 70.2)], (19.0, 70.2), smooth=0)))
    L["ru"] = cut(L["ru"], L["fi"])
    beside = both(L["ru"], tlkit.box(20, 53.8, 28.3, 59.95))
    for k in ("ee", "lv", "lt"):
        L[k] = cut(tlkit.union(L[k], both(beside, L[k].buffer(0.3))), c("RUS", "BLR", "POL"), *[c(q) for q in ("EST", "LVA", "LTU") if q[:2] != {"ee": "ES", "lv": "LV", "lt": "LT"}[k]])
    L["ro"] = both(clio(1925, 799).buffer(0.05), L["ru"])
    L["polish"] = both(L["pl"], tlkit.box(14, 49, 29, 56))
    L["kars"] = both(L["ru"], c("TUR"))
    return L


@functools.cache
def war():
    L = lands()
    U = tlkit.union
    ring = lambda k: tlkit.polygonal(zone(k + [k[0]]))
    W.home("a", L["kars"], None, 1918.2)
    W.home("a", L["ro"], None, 1918.27)  # (Bessarabia, Romania's from April 1918)
    W.home("a", cut(L["ru"], L["kars"], L["ro"]))
    W.home("n", L["fi"], 1917.93)
    W.home("n", L["cau"], 1918.4, 1920.32)
    W.home("n", c("GEO", "ARM"), 1920.32, 1921.15)
    baltic = U(L["ee"], L["lv"], L["lt"])
    W.home("n", baltic, 1918.87)
    W.home("p", L["pl"], 1918.87)
    # 1917: Russia as it stood, Germany's lines in the west
    dec17 = zone([(24.3, 58.9), (23.4, 58.6), (24.3, 57.4), (25.0, 57.05), (25.9, 56.4), (26.4, 55.5), (26.7, 55.0), (26.2, 54.0), (26.1, 52.9), (26.25, 52.3), (25.4, 51.7), (24.9, 50.9), (25.7, 49.9), (26.2, 49.0), (26.4, 48.3)], (20, 47), (15, 50), (15, 58))
    W.take("g", both(L["ru"], dec17), None, 1918.13)
    W.take("g", both(cut(L["ru"], L["ro"]), zone(BREST, *_BW)), 1918.13, 1918.87)
    # the Whites have what the Reds don't
    rest = lambda k: cut(L["ru"], ring(k), L["fi"], L["polish"], L["ro"], L["kars"], TURKESTAN)
    don18 = both(L["ru"], tlkit.box(38.5, 44, 45, 50.6))
    W.take("b", both(don18, zone([(40.0, 47.1), (41.5, 46.6), (43.5, 47.4), (43.6, 48.8), (42.6, 49.8), (40.6, 50.3), (40.0, 48.9)], (39.6, 47.8))), 1918.35, 1918.55)
    for k, a, b in ((AUG18, 1918.55, 1918.9), (FEB19, 1918.9, 1919.22), (APR19, 1919.22, 1919.6), (OCT19, 1919.6, 1919.92)):
        r = rest(k)
        west = zone(BREST, *_BW)
        W.take("b", cut(r, west, baltic, L["cau"], tlkit.box(20, 50.2, 38.2, 61.4)) if a < 1918.87 else cut(r, baltic, L["pl"], L["cau"]), a, b)
    for k, a, b in ((FEB19, 1918.9, 1919.22), (APR19, 1919.22, 1919.6)):
        W.take("a", both(U(baltic, L["pl"]), ring(k)), a, b)
    crimea = both(L["ru"], tlkit.box(32.2, 44.2, 36.7, 46.15))
    crimea = cut(crimea, tlkit.box(31, 45.95, 33.4, 46.5))
    kuban = both(L["ru"], zone([(38.6, 47.3), (39.8, 47.15), (41.5, 46.9), (43.4, 46.2), (45.0, 45.6), (47.2, 44.9)], (48.0, 41.5), (39.5, 42.5), (36.0, 44.6)))
    east20 = both(L["ru"], zone([(104.5, 50.0), (105.6, 51.8), (107.0, 53.5), (112.0, 56.0), (122.0, 57.0), (136.0, 57.0)], (145.0, 57.0), (145.0, 42.0), (128.0, 41.0), (104.5, 47.0)))
    W.take("b", U(crimea, cut(kuban, L["cau"]), east20), 1919.92, 1920.25)
    taurida = both(L["ru"], zone([(32.0, 46.55), (33.0, 46.75), (34.0, 47.3), (35.0, 47.75), (36.0, 47.5), (37.0, 47.2), (37.6, 46.9)], (36.5, 45.9), (36.7, 44.2), (32.0, 44.2)))
    chita = both(L["ru"], zone([(107.0, 49.5), (108.5, 52.0), (113.0, 53.8), (120.0, 54.0)], (121.0, 50.0), (116.0, 48.0)))
    vlad = both(L["ru"], zone([(130.2, 42.2), (130.8, 44.6), (132.4, 46.0), (134.6, 47.6), (137.0, 47.2)], (137.0, 45.0), (133.0, 41.5)))
    W.take("b", U(taurida, chita, vlad), 1920.25, 1920.82)
    W.take("b", U(crimea, vlad), 1920.82, 1920.875)
    W.take("b", vlad, 1920.875, 1922.815)
    # Poland and the Reds
    polish = L["polish"]
    for k, a, b in (("feb", 1919.6, 1920.3), ("may", 1920.3, 1920.44)):
        z = zone(POLES[k], (15, 47), (15, 57))
        W.take("p", both(cut(L["ru"], baltic, L["ro"]), z), a, b)
        W.take("b" if a < 1919.9 else "a", cut(polish, z), a, b)
    W.take("a", cut(polish, zone(POLES["aug"], (15, 47), (15, 57))), 1920.44, 1920.7)
    return W


V = tlkit.view
V_ALL, V_EUR, V_W, V_S = V(22, 40, 140, 72), V(22, 42, 62, 66), V(18, 44, 48, 61), V(26, 43, 48, 57.5)
B = "battle"
MOS, PET = ("capital", 37.62, 55.75, "Moscow"), ("capital", 30.32, 59.94, "Petrograd")
STOPS = [
    stop(1917.86, "On 7 November 1917 Lenin's party, the Bolsheviks, takes power in Petrograd. It promises a tired Russia peace, land and bread. In January it shuts the elected parliament after one day.", V(20, 47, 56, 66),
         [(B, 30.32, 59.94, "Petrograd"), MOS]),
    stop(1918.2, "In March 1918 Lenin buys peace with Germany, at the price of a third of the old empire's people. At home officers, Cossacks and others take up arms against the Bolsheviks.", V_W,
         [("treaty", 23.69, 52.1, "Brest-Litovsk"), ("capital", 37.62, 55.75, "Moscow"), ("city", 30.52, 50.45, "Kyiv")]),
    stop(1918.6, "In May 1918 Czech soldiers on their way home seize the railway across Siberia, and the Reds' enemies, the Whites, gather there. In July the Bolsheviks shoot the last emperor and his family.", V(26, 44, 70, 66),
         [("city", 60.6, 56.84, "Yekaterinburg"), (B, 49.1, 55.8, "Kazan"), MOS]),
    stop(1919.1, "Germany has lost its war and goes home, and the Red Army comes after it. Both sides kill prisoners and those they suspect. The Reds call theirs the Red Terror: at least tens of thousands die in it.", V_EUR,
         [MOS, ("city", 30.52, 50.45, "Kyiv"), ("city", 24.11, 56.95, "Riga"), ("city", 40.5, 64.54, "Arkhangelsk")]),
    stop(1919.3, "Britain, France, the United States and Japan send the Whites arms, and some troops. In spring 1919 admiral Kolchak's army comes from Siberia nearly to the Volga, and is beaten back.", V(30, 45, 72, 65),
         [(B, 51.3, 54.6, "Bugulma"), ("city", 55.97, 54.74, "Ufa"), MOS, ("city", 73.37, 54.99, "Omsk")]),
    stop(1919.65, "In Ukraine armies come and go, and in 1,300 towns and villages they turn on the Jews. Ukrainian, White and other troops kill 35,000 to 250,000 people.", V(23.5, 45, 39.5, 53.5),
         [("city", 30.52, 50.45, "Kyiv"), ("city", 27.0, 49.42, "Proskuriv"), ("city", 30.1, 50.07, "Fastiv")]),
    stop(1919.79, "October 1919 is the Whites' best chance. Denikin's army, from the south, is 350 km from Moscow, and Yudenich's is at the edge of Petrograd. But they stand alone, and the Reds throw them back.", V(24, 43, 52, 62),
         [(B, 36.07, 52.97, "Orel"), (B, 30.0, 59.6, "Gatchina"), MOS, ("city", 40.5, 47.4, "Novocherkassk")]),
    stop(1920.12, "In a few months the White armies fall apart, in cold and typhus. In February 1920 the Reds shoot Kolchak at Irkutsk. In March what's left of Denikin's army sails for Crimea.", V(28, 41, 134, 66),
         [("city", 104.28, 52.29, "Irkutsk"), MOS, ("city", 73.37, 54.99, "Omsk")]),
    stop(1920.62, "Poland, a country again, has marched to Kyiv. The Red Army drives it back to the gates of Warsaw, and hopes to carry revolution to Germany. In August 1920 the Poles win there.", V_W,
         [(B, 21.4, 52.3, "Warsaw"), ("city", 30.52, 50.45, "Kyiv"), MOS]),
    stop(1920.85, "The last White army in the west holds Crimea. In November 1920 the Reds break in. 126 ships take off some 146,000 people. Of those who stay, thousands are shot.", V(25.5, 40.4, 42, 51.5),
         [("city", 33.52, 44.6, "Sevastopol"), (B, 33.7, 46.15, "Perekop"), ("city", 28.95, 41.01, "Constantinople")]),
    stop(1921.2, "Now peasants and workers rise against the Reds, who take their grain. In March 1921 the Red Army crushes the sailors of Kronstadt. In the famine that follows about 5 million people die.", V_EUR,
         [(B, 29.77, 60.0, "Kronstadt"), ("city", 41.45, 52.72, "Tambov"), ("city", 50.15, 53.2, "Samara")]),
    stop(1922.95, "In October 1922 the last Whites, and Japan's troops, leave Vladivostok. In December the Soviet Union is founded. The war has cost 7 to 12 million lives, most of them civilian.", V_ALL,
         [("city", 131.9, 43.12, "Vladivostok"), MOS, ("flag", 62, 60, "su-1924")]),
]
BRIEFS = """
The Bolsheviks take power
Peace with Germany, war at home
The Whites gather in Siberia
The Red Army goes west; terror
Kolchak nears the Volga
Murder of Ukraine's Jews
The Whites come close to Moscow
The White armies fall apart
Poland: the battle of Warsaw
The Whites leave Crimea
Kronstadt, and famine
The Reds have won; the Soviet Union
"""
MOMENTS = [s["y"] for s in STOPS]
AR = lambda col, *p, at, name=None: route(list(p), at, col, name, kind="arrow", slim=True, sea=False)
SEA = lambda col, *p, at, name=None: route(list(p), at, col, name, kind="arrow", slim=True, sea=True)
RED, BLUE, LILAC = "#ffb3b3", "#b4d3ff", "#e6c6f0"
ROUTES = {
    "kaz": AR(BLUE, (53.0, 53.2), (50.6, 54.0), (49.3, 55.4), at=1918.6), "yek": AR(BLUE, (65.0, 56.6), (63.0, 56.7), (61.0, 56.85), at=1918.6),
    "red19": AR(RED, (31.0, 57.2), (28.0, 57.1), (25.0, 57.0), at=1919.1), "red19b": AR(RED, (34.0, 52.0), (32.2, 51.2), (30.8, 50.6), at=1919.1),
    "kol": AR(BLUE, (58.5, 55.0), (55.0, 54.8), (51.8, 54.6), at=1919.3),
    "den": AR(BLUE, (38.4, 48.8), (37.0, 51.0), (36.2, 52.7), at=1919.79), "yud": AR(BLUE, (28.3, 59.1), (29.0, 59.3), (29.8, 59.55), at=1919.79),
    "sib": AR(RED, (68.0, 55.4), (84.0, 55.6), (102.6, 52.6), at=1920.12), "sou": AR(RED, (36.4, 52.6), (37.8, 50.0), (39.4, 47.7), at=1920.12),
    "pol": AR(RED, (30.0, 54.8), (26.0, 53.6), (21.8, 52.6), at=1920.62), "pol2": AR(RED, (30.4, 50.1), (27.6, 50.1), (25.2, 50.0), at=1920.62),
    "cri": AR(RED, (34.6, 47.6), (34.1, 46.8), (33.8, 46.3), at=1920.85), "eva": SEA(BLUE, (33.3, 44.4), (31.0, 43.0), (29.3, 41.5), at=1920.85),
    "vla": AR(RED, (134.8, 48.2), (133.0, 45.8), (132.1, 43.6), at=1922.95),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.03)


def FRONTS():
    t = spans([y for y in MOMENTS if 1918.5 < y < 1921], 1921.2)
    ru = cut(tlkit.box(20, 42, 145, 70), tlkit.box(56, 34, 82, 47))
    return war().fronts(t, pairs=("ab",), least=1.0, within=ru, tol=0.03) + war().fronts([q for q in t if 1919.6 < q[0] < 1920.7], pairs=("ap",), least=1.0, within=ru, tol=0.03)
