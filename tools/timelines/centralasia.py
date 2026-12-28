"""Central Asia, 1916–1992 (Timelines.md priority 3, "Central Asia", kind C, 1924–1936): a story on the time machine's world map: the revolt of 1916 against Russia; the Kokand government (1917–1918); Bukhara and Khiva taken by the Red Army (1920); the Basmachi (1922); the national delimitation
(1924); Orenburg and the Kazakhs' name (1925); Tajikistan (1929); the Kazakh famine (1930–1933); five full republics (1936); the peoples Stalin exiled here (1937–1944); atom bombs and Baikonur (1949–1961); the Aral Sea; five independent countries (1991) and Tajikistan's civil war.

Shapes: today's five countries (the app's world map) and their provinces (Natural Earth), put together into the units of the time; Russia's Orenburg region for the Kazakh republic's first capital; the rest of Russia and the Soviet Union as in Mongolia's story. By hand, approximate: the Amu Darya as the border between Khiva
and Russia's land from 1873, Khiva's west (the edge of the Ustyurt plateau), the desert north of Bukhara (about 41° north), and the line between Bukhara's western Pamirs and Russia's east. The Turkestan republic is the five provinces of the old governor-generalship (Transcaspia, Samarkand, Semirechye, Syr Darya, Fergana),
by today's provinces. The Kyzylkum desert round Tamdy was the Karakalpaks' until 2 August 1943. Not shown: the north shore of the Kara-Bogaz-Gol (Kazakh until 1932), Bostanliq near Tashkent (Kazakh until 1956), the Hungry Steppe (lent to and fro in 1956–1971), and the many small trades in the Fergana Valley.
What the source gets wrong is put right in tools/olderlands.py and tools/wartime.py.

Facts from Wikipedia, in my own words, read 2026-12-26: "Central Asian revolt of 1916" (100,000 to 500,000 dead, directly and indirectly; hundreds of thousands fled to China), "Turkestan Autonomy" (27 November 1917 to 22 February 1918; over 10,000 killed when Kokand fell), "Alash Autonomy", "Khorezm People's Soviet Republic" (February 1920),
"Bukharan People's Soviet Republic" (September 1920), "Turkestan Autonomous Soviet Socialist Republic" (30 April 1918 to 27 October 1924; the Russian article for its provinces), "Basmachi movement" (Enver Pasha killed on 4 August 1922), "National delimitation in the Soviet Union", "Kazakh Autonomous Socialist Soviet Republic" (26 August
1920; renamed in June 1925; the Russian article: Orenburg given up on 6 April 1925), "Kara-Kirghiz Autonomous Oblast", "Karakalpak Autonomous Soviet Socialist Republic" (in the Kazakh republic until 1930, in Russia until 1936, then Uzbekistan; the Russian article for Tamdy), "Tajik Soviet Socialist Republic" (5 December 1929), "Kazakh famine of
1930–1933" (1.3 to 2.3 million dead; 38 to 42% of all Kazakhs), "Deportation of Koreans in the Soviet Union" (nearly 172,000), "Semipalatinsk Test Site" (29 August 1949; 456 or 468 tests until 1989), "Baikonur Cosmodrome", "Aral Sea" (a tenth of its size by 2007), "Kazakhstan" (16 December 1991, the last Soviet republic to
declare independence) and "Tajikistani Civil War" (1992–1997; 20,000 to 150,000 dead).
"""
import functools

import shapely

import olderlands
import tlkit
import wartime
from timelines import mongolia
from worldstory import cells, route, stop

TITLE = "Central Asia, 1916–1992"
KIND, MAP, GROUP = "story", "world", "country"
SUBJECTS = ["KAZ", "UZB", "TKM", "KGZ", "TJK"]
MIN, MAX = 1916, 1993
CREDIT = "Borders: the app's world map, Natural Earth and Cliopatria (CC BY 4.0); approximate. Flags: Wikimedia Commons."
NOTE = "Borders before 1924 are approximate."

KAZ, UZB, TKM, KGZ, TJK, KAR = "#3f8fd0", "#d4a52e", "#3f9f5f", "#c0423a", "#8a5fc0", "#2fa79a"
RUS, BROWN, PINK = "#e0705f", "#a8673c", "#c060b0"
IN = {"hatch": True, "inner": True}
HOLDERS = {
    "rus": {"n": "The Russian Empire", "short": "Russia", "col": RUS, "light": True, "years": "until 1917", "cap": "St Petersburg", "note": "It took the Kazakh steppe bit by bit from the 1730s, and the towns further south from 1865 to 1885."},
    "bukh": {"n": "The Emirate of Bukhara", "short": "Bukhara", "col": KAR, "flags": [(MIN, "bukhara")], "years": "1785–1920", "cap": "Bukhara", "note": "It kept its emir, under Russia's protection, from 1868."},
    "khiva": {"n": "The Khanate of Khiva", "short": "Khiva", "col": PINK, "flags": [(MIN, "khiva")], "years": "1511–1920", "cap": "Khiva", "note": "It kept its khan, under Russia's protection, from 1873."},
    "civ": {"n": "Russia, in revolution and civil war", "short": "Russia", "col": RUS, "light": True, "years": "1917–1922"},
    "tash": {"n": "Held by the Soviet in Tashkent", "short": "Tashkent's Soviet", "col": BROWN, "years": "from November 1917", "cap": "Tashkent", "note": "A soviet is a council. Its members were Russian workers and soldiers."},
    "kok": {"n": "The Turkestan Autonomy, a Muslim government in Kokand", "short": "Kokand's government", "col": TKM, "flags": [(MIN, "kokand-1917")], "years": "November 1917 – February 1918", "cap": "Kokand", "note": "It claimed all of Russian Turkestan, but held little more than Kokand and its valley."},
    "alash": {"n": "The Kazakhs' own government, Alash Orda, amid Russia's civil war", "short": "Alash Orda", "col": KAZ, **IN, "flags": [(MIN, "alash")], "years": "December 1917 – 1920", "note": "It claimed the Kazakh steppe, but Russian armies, first White and then Red, held most of it."},
    "tur": {"n": "The Turkestan republic, inside Soviet Russia", "short": "Turkestan", "col": BROWN, "flags": [(MIN, "turkestan-assr")], "years": "1918–1924", "cap": "Tashkent", "note": "Many peoples lived in it: Uzbeks, Kazakhs, Kyrgyz, Tajiks, Turkmens and others."},
    "bpsr": {"n": "The People's Republic of Bukhara", "short": "Bukhara", "col": KAR, "flags": [(MIN, "bukhara-psr")], "years": "1920–1924", "cap": "Bukhara", "note": "Free in name, but tied to Soviet Russia by treaty."},
    "kpsr": {"n": "The People's Republic of Khorezm", "short": "Khorezm", "col": PINK, "flags": [(MIN, "khorezm-psr")], "years": "1920–1924", "cap": "Khiva", "note": "Free in name, but tied to Soviet Russia by treaty."},
    "kir": {"n": "The Kazakhs' republic, self-governing inside Russia", "short": "Kazakhs, inside Russia", "col": KAZ, **IN, "flags": [(MIN, "kz-1920")], "years": "1920–1936", "cap": "Orenburg, Kyzylorda from 1925, then Alma-Ata", "note": "Until 1925 it was called the Kirghiz republic: Russians mixed up the names of the two peoples."},
    "uzb": {"n": "Uzbekistan, a full Soviet republic", "short": "Uzbekistan", "col": UZB, "flags": [(MIN, None), (1925.3, "uz-1925"), (1936.93, None), (1952.6, "uz-1952")], "years": "1924–1991", "cap": "Samarkand, then Tashkent from 1930"},
    "taj0": {"n": "The Tajiks' republic, self-governing inside Uzbekistan", "short": "Tajiks, inside Uzbekistan", "col": TJK, **IN, "years": "1924–1929", "cap": "Dushanbe", "note": "Dushanbe had been a village of 3,000 people."},
    "tkm": {"n": "Turkmenistan, a full Soviet republic", "short": "Turkmenistan", "col": TKM, "flags": [(MIN, None), (1926.8, "tm-1926"), (1936.93, None), (1974.1, "tm-1974")], "years": "1924–1991", "cap": "Ashgabat"},
    "kgz0": {"n": "The Kyrgyz region, self-governing inside Russia", "short": "Kyrgyz, inside Russia", "col": KGZ, **IN, "years": "1924–1936", "cap": "Frunze (now Bishkek)", "note": "A region from 1924, and a self-governing republic from 1926."},
    "kar": {"n": "The Karakalpaks' region, self-governing", "short": "Karakalpaks", "col": KAR, **IN, "years": "since 1924", "cap": "Turtkul, then Nukus from 1939", "note": "Inside the Kazakhs' republic until 1930, then Russia itself, and Uzbekistan since 1936."},
    "tjk": {"n": "Tajikistan, a full Soviet republic", "short": "Tajikistan", "col": TJK, "flags": [(MIN, "tj-1929"), (1936.93, None), (1953.2, "tj-1953")], "years": "1929–1991", "cap": "Stalinabad (Dushanbe)"},
    "kaz": {"n": "Kazakhstan, a full Soviet republic", "short": "Kazakhstan", "col": KAZ, "flags": [(MIN, "kz-1937"), (1953.1, "kz-1953")], "years": "1936–1991", "cap": "Alma-Ata"},
    "kgz": {"n": "Kyrgyzstan, a full Soviet republic", "short": "Kyrgyzstan", "col": KGZ, "flags": [(MIN, "kg-1936"), (1952.98, "kg-1952")], "years": "1936–1991", "cap": "Frunze (now Bishkek)"},
    "su": {"n": "The rest of the Soviet Union", "short": "Soviet Union", "col": RUS, "light": True, "years": "1922–1991", "cap": "Moscow"},
    "kaz2": {"n": "Kazakhstan", "col": KAZ, "flags": [(MIN, None), (1992.43, "kz")], "years": "independent since 16 December 1991", "cap": "Alma-Ata; since 1997 Astana"},
    "uzb2": {"n": "Uzbekistan", "col": UZB, "flags": [(MIN, "uz")], "years": "independent since 1991", "cap": "Tashkent"},
    "tkm2": {"n": "Turkmenistan", "col": TKM, "flags": [(MIN, None), (1992.13, "tm-1992")], "years": "independent since 1991", "cap": "Ashgabat"},
    "kgz2": {"n": "Kyrgyzstan", "col": KGZ, "flags": [(MIN, None), (1992.17, "kg-1992")], "years": "independent since 1991", "cap": "Bishkek"},
    "tjk2": {"n": "Tajikistan", "col": TJK, "flags": [(MIN, None), (1992.9, "tj")], "years": "independent since 1991", "cap": "Dushanbe"},
    "rf": {"n": "Russia", "col": RUS, "light": True, "years": "since 1991", "cap": "Moscow"},
}

P = shapely.Polygon
AMU = [(61.5, 40.95), (61.2, 41.15), (60.95, 41.45), (60.6, 41.75), (60.25, 42.05), (59.9, 42.22), (59.55, 42.42), (59.4, 42.65), (59.3, 43.0), (59.25, 43.5), (59.1, 44.2)]
KHIVA_KK = P(AMU + [(58.2, 44.4), (57.9, 43.6), (57.6, 42.9), (57.3, 42.3), (57.2, 41.2), (60.0, 40.6)])  # (its land in today's Karakalpakstan: west of the Amu Darya, up to the Ustyurt plateau)
TAMDY = P([(61.0, 41.35), (62.3, 41.15), (63.4, 41.2), (64.4, 41.12), (65.4, 40.98), (66.3, 40.92), (67.2, 40.9), (67.2, 44.0), (61.0, 44.0)])  # (the desert north of Bukhara)
PAMIR_E = P([(73.05, 36.5), (72.95, 37.5), (73.1, 38.1), (72.65, 38.5), (72.3, 38.8), (72.2, 39.8), (76, 39.8), (76, 36.5)])


@functools.cache
def lands():
    c = tlkit.country
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    five = {k: c(k) for k in SUBJECTS}
    A = lambda k, *n: tlkit.polygonal(tlkit.admin1(k, list(n)).intersection(five[k]))
    M = mongolia.lands()
    out = dict(five)
    out["all"] = tlkit.union(*five.values())
    # (with the land round Baikonur, which Russia rents today: Natural Earth has it as a unit of its own)
    out["kz_south"] = tlkit.union(A("KAZ", "Qyzylorda", "South Kazakhstan", "Zhambyl", "Almaty", "Almaty City"), tlkit.polygonal(five["KAZ"].intersection(tlkit.box(62.0, 45.2, 64.8, 46.6))))
    out["kz_north"] = cut(five["KAZ"], out["kz_south"])
    kk = A("UZB", "Karakalpakstan")
    tamdy = tlkit.polygonal(A("UZB", "Navoi").intersection(TAMDY))
    khiva_kk = tlkit.polygonal(kk.intersection(KHIVA_KK))
    out["kk"], out["tamdy"] = kk, tamdy
    out["khiva"] = tlkit.union(khiva_kk, A("UZB", "Khorezm"), A("TKM", "Tashauz"))
    pam = A("TJK", "Gorno-Badakhshan")
    east = tlkit.polygonal(pam.intersection(PAMIR_E))
    sughd = A("TJK", "Leninabad")
    out["bukhara"] = tlkit.union(cut(A("UZB", "Navoi"), tamdy), A("UZB", "Bukhoro", "Kashkadarya", "Surkhandarya"), A("TKM", "Chardzhou"), cut(five["TJK"], sughd, east))
    out["sughd"] = sughd
    out["fergana"] = A("UZB", "Ferghana", "Andijon", "Namangan")
    out["orenburg"] = tlkit.polygonal(tlkit.admin1("RUS", ["Orenburg"]).intersection(c("RUS")))
    out["tur"] = cut(tlkit.union(out["kz_south"], five["KGZ"], five["UZB"], five["TKM"], five["TJK"]), out["khiva"], out["bukhara"])
    out["su23"], out["su45"], out["ru"] = cut(M["su23"], out["all"]), cut(M["su45"], out["all"]), M["ru"]
    out["su43"], out["su44"] = (cut(wartime.soviet(y), out["all"], M["tuva"]) for y in (1943, 1944))  # (without the land the Germans held, nor yet Tuva, Königsberg, southern Sakhalin and the Kurils)
    out["r16"] = cut(tlkit.union(olderlands.russia(1911), out["all"]), out["khiva"], out["bukhara"], M["mn"], M["tuva"], M["china"])
    return out


@functools.cache
def pieces():
    L = lands()
    U, cut = tlkit.union, lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    kz, uz, tm, kg, tj = (L[k] for k in SUBJECTS)
    bu, kh, tur, fer, kn, ore, sug = (L[k] for k in ("bukhara", "khiva", "tur", "fergana", "kz_north", "orenburg", "sughd"))
    kar = U(L["kk"], L["tamdy"])
    uz24 = cut(uz, kar)
    r = lambda *own: cut(L["su23"], *own)
    late = {"kar": L["kk"], "kaz": kz, "uzb": cut(uz, L["kk"]), "tkm": tm, "kgz": kg, "tjk": tj}
    return cells([
        (1916.0, {"bukh": bu, "khiva": kh, "rus": L["r16"]}),
        (1917.92, {"bukh": bu, "khiva": kh, "kok": fer, "tash": tur, "alash": kn, "civ": L["su23"]}),
        (1918.15, {"bukh": bu, "khiva": kh, "tash": tur, "alash": kn, "civ": L["su23"]}),
        (1918.33, {"bukh": bu, "khiva": kh, "tur": tur, "alash": kn, "civ": L["su23"]}),
        (1920.09, {"bukh": bu, "kpsr": kh, "tur": tur, "civ": U(L["su23"], kn)}),
        (1920.67, {"bpsr": bu, "kpsr": kh, "tur": tur, "kir": U(kn, ore), "civ": r(ore)}),
        (1922.98, {"bpsr": bu, "kpsr": kh, "tur": tur, "kir": U(kn, ore), "su": r(ore)}),
        (1924.82, {"kar": kar, "uzb": U(uz24, sug), "taj0": tj, "tkm": tm, "kgz0": kg, "kir": U(kz, ore), "su": r(ore)}),
        (1925.26, {"kar": kar, "uzb": U(uz24, sug), "taj0": tj, "tkm": tm, "kgz0": kg, "kir": kz, "su": r()}),
        (1929.93, {"kar": kar, "uzb": uz24, "tjk": tj, "tkm": tm, "kgz0": kg, "kir": kz, "su": r()}),
        (1936.93, {"kar": kar, "uzb": uz24, "tjk": tj, "tkm": tm, "kgz": kg, "kaz": kz, "su": r()}),
        (1943.59, {**late, "su": L["su43"]}),
        (1944.4, {**late, "su": L["su44"]}),
        (1945.67, {**late, "su": L["su45"]}),
        (1991.96, {"kar": L["kk"], "kaz2": kz, "uzb2": cut(uz, L["kk"]), "tkm2": tm, "kgz2": kg, "tjk2": tj, "rf": L["ru"]}),
    ], HOLDERS, tol=0.03, tiny=0.02, clip="50")


V = tlkit.view
V_CA = V(46.5, 34.5, 88.0, 56.0)
V_S = V(52.0, 34.5, 81.0, 47.0)
V_FERG = V(63.0, 36.2, 76.5, 43.6)
V_NW = V(46.5, 38.0, 81.0, 56.0)
TASHKENT, KOKAND, BUKHARA, KHIVA, SAMARKAND = (69.28, 41.31), (70.94, 40.53), (64.42, 39.77), (60.36, 41.38), (66.96, 39.65)
ALMATY, BISHKEK, DUSHANBE, ASHGABAT, KHUJAND = (76.93, 43.25), (74.59, 42.87), (68.78, 38.56), (58.38, 37.95), (69.62, 40.28)
ORENBURG, KYZYLORDA = (55.1, 51.77), (65.5, 44.85)
FIVE = [("capital", *TASHKENT, "Tashkent"), ("capital", *ALMATY, "Alma-Ata"), ("capital", *BISHKEK, "Frunze"), ("capital", *DUSHANBE, "Stalinabad"), ("capital", *ASHGABAT, "Ashgabat")]
ROUTES = {
    "flight": route([(77.6, 42.35), (78.4, 41.55), (79.3, 41.2), (80.2, 41.15)], [(1916.65, 1), (1916.69, 4)], "#ff8a3c", "Flight to China, 1916", kind="arrow", slim=True, sea=False),
}
STOPS = [
    stop(1916.7, "By 1916 Russia has ruled Central Asia for about fifty years. When it calls up men for war work, the region rises up. Its army hits back: 100,000 to 500,000 die, and many flee.", V_CA,
         [("battle", 67.83, 40.12, "Jizzakh"), ("battle", 77.0, 42.6, "Semirechye"), ("city", *TASHKENT, "Tashkent")]),
    stop(1918.13, "After Russia's revolution Tashkent's new rulers shut out Muslims, who form their own government in Kokand. In February 1918 Tashkent's troops storm it. Thousands die.", V_S,
         [("battle", *KOKAND, "Kokand"), ("capital", *TASHKENT, "Tashkent")]),
    stop(1920.7, "In 1920 the Red Army drives out Khiva's khan and Bukhara's emir, and sets up people's republics. The Kazakhs get a republic inside Soviet Russia.", V_CA,
         [("battle", *BUKHARA, "Bukhara"), ("battle", *KHIVA, "Khiva"), ("capital", *ORENBURG, "Orenburg"), ("capital", *TASHKENT, "Tashkent")]),
    stop(1922.62, "Many people fight on, in bands the Soviets call Basmachi, or bandits. Enver Pasha, once Turkey's war minister, joins them. He dies charging the Red Army in August 1922.", V_FERG,
         [("battle", 69.67, 38.31, "Baljuvon"), ("battle", 71.8, 40.6, "Fergana Valley"), ("city", *BUKHARA, "Bukhara")]),
    stop(1924.85, "In 1924 Moscow redraws the map to give each people a land of its own. Turkestan, Bukhara and Khorezm vanish. Uzbeks and Turkmens get full republics, and the others lesser ones.", V_CA,
         [("capital", *SAMARKAND, "Samarkand"), ("capital", *ASHGABAT, "Ashgabat")]),
    stop(1925.46, "In 1925 the Kazakhs' republic hands Orenburg back to Russia and moves its capital south. Until now Russians have wrongly called it Kirghiz. At last it's named after the Kazakhs.", V_NW,
         [("city", *ORENBURG, "Orenburg"), ("capital", *KYZYLORDA, "Kyzylorda")]),
    stop(1929.95, "In 1929 the Tajiks get a full republic too, with Khujand in the north. But the great cities of Samarkand and Bukhara, where many speak Tajik, stay with the Uzbeks.", V_FERG,
         [("capital", *DUSHANBE, "Dushanbe"), ("city", *KHUJAND, "Khujand"), ("capital", *SAMARKAND, "Samarkand"), ("city", *BUKHARA, "Bukhara")]),
    stop(1932.5, "Stalin's officials force Kazakh herders to settle on collective farms, and take their animals and grain. From 1930 to 1933 famine kills about 4 in every 10 Kazakhs.", V_CA,
         [("city", *ALMATY, "Alma-Ata")]),
    stop(1936.95, "In December 1936 the Kazakhs and the Kyrgyz get full republics as well, and the Karakalpaks' land joins Uzbekistan. The map now looks almost as it does today.", V_CA, FIVE),
    stop(1944.5, "Stalin uses the region as a place of exile. In 1937 he sends 172,000 Koreans here by train. In the war Germans, Chechens and Crimean Tatars follow. Many thousands die.", V_CA, FIVE[:2]),
    stop(1961.3, "The Soviets test their first atom bomb here in 1949, and over 450 more by 1989. In 1961 Yuri Gagarin, the first person in space, takes off from Baikonur.", V_CA,
         [("radiation", 77.8, 50.4, "Semipalatinsk test site"), ("star", 63.34, 45.92, "Baikonur")]),
    stop(1975.0, "From the 1960s the rivers that feed the Aral Sea are led away to water cotton fields. It was the world's fourth-largest lake. By 2007 only a tenth of it is left.", V_S,
         [("city", 59.02, 43.77, "Moynaq, once a port"), ("capital", *TASHKENT, "Tashkent")]),
    stop(1991.98, "In 1991 the Soviet Union falls apart, and the lines drawn in the 1920s and 1930s become the borders of five countries. Kazakhstan is the last Soviet republic to leave.", V_CA,
         [("capital", *TASHKENT, "Tashkent"), ("capital", *ALMATY, "Alma-Ata"), ("capital", *BISHKEK, "Bishkek"), ("capital", *DUSHANBE, "Dushanbe"), ("capital", *ASHGABAT, "Ashgabat")]),
    stop(1992.95, "The new countries raise their own flags. In Tajikistan rival regions go to war in 1992. By the time they make peace in 1997, 20,000 to 150,000 people are dead.", V_S,
         [("battle", *DUSHANBE, "Dushanbe"), ("capital", *TASHKENT, "Tashkent")]),
]
