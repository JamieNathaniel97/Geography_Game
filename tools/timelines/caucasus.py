"""The Caucasus, 1917–2023 (Timelines.md priority 3, "Caucasus", kind C, 1918–2023, dispute rules for Karabakh): a story on the time machine's world map: Russia's army leaves (1917); the five-week federation (April 1918) and the three republics (May 1918); Baku (September 1918); Armenia
at its largest (1919); the Red Army in Baku (1920), Armenia (1920) and Georgia (1921), and Turkey's war of 1920; the Treaty of Kars (1921); one Soviet republic (1922–1936) with a self-governing Karabakh (1923); three again (1936); Karabakh's vote and Sumgait (1988); independence and the
wars over South Ossetia, Abkhazia and Karabakh (1991–1994); the wars of 2008, 2020 and 2023.

Shapes: today's three countries (the app's world map), their provinces and Turkey's (Natural Earth), the Russian Empire's border with the Ottomans of 1878–1914 (Cliopatria), and the app's own shapes for Abkhazia, South Ossetia and what was left to Karabakh's Armenians after 2020. Put together or by hand, approximate: the front
of late 1917; Baku's own governments (the districts of the old Baku province); Armenia by the Treaty of Batum of 4 June 1918 (today's Gegharkunik, Kotayk, Yerevan and Tavush: about 11,000 km², the figure Wikipedia gives); Armenia in 1919 (Kars without Ardahan's north, which Georgia held); northern Lori, a neutral zone in 1919–1920;
Soviet Karabakh (4,540 km² here, 4,388 in the statistics); the land held by Armenian forces in 1994–2020 (about 11,900 km² with Karabakh); the Georgian-held parts of South Ossetia (Akhalgori) and Abkhazia (upper Kodori) until August 2008. Not shown: the Republic of Aras (Nakhchivan, winter 1918–1919), the South-West Caucasian Republic
(Kars, winter 1918–1919), Zangezur's rebels against the Soviets (1920–1921), the self-governing republics of Ajaria (since 1921) and Nakhchivan (since 1921–1924), the parts of Karabakh that Azerbaijan held in 1994–2020 (and in December 1991 still Shusha, Khojaly and more: the region is shown whole), and the villages and strips along the border held by one side or the other.
What the source gets wrong is put right in tools/olderlands.py.

Disputes (the app's rules, data/disputes.json D-00, D-04, D-76): Abkhazia and South Ossetia are hatched and named as self-declared, backed by Russia, claimed by Georgia; Karabakh and the districts round it are hatched and named as part of Azerbaijan. None of the three gets a flag (as with Somaliland).

Facts from English Wikipedia, in my own words, read 2026-12-26: "Transcaucasian Democratic Federative Republic" (22 April to 28 May 1918), "Democratic Republic of Georgia" (under Germany's protection until November 1918), "First Republic of Armenia" (4,000 square miles by the Treaty of Batum, then 400 more; Kars and Nakhchivan in spring 1919, "tripling in size"; control
lost there that summer), "Azerbaijan Democratic Republic", "March Days" (estimates for the Muslims killed from 700 to 12,000; 3,000 by Baku's own leader and Armenian sources, 12,000 by Azerbaijani ones), "September Days" (10,000 to 30,000 Armenians), "Battle of Baku", "Armenian–Azerbaijani war (1918–1920)", "Armeno-Georgian War" (December 1918),
"Soviet invasion of Azerbaijan" (27–28 April 1920; Lenin on Baku's oil), "Turkish–Armenian War" (24 September to 2 December 1920; around 60,000 Armenians killed), "Red Army invasion of Georgia" (Tbilisi taken on 25 February 1921), "Treaty of Kars" (13 October 1921), "Transcaucasian Socialist Federative Soviet Republic", "Nagorno-Karabakh Autonomous
Oblast" (7 July 1923; 89% Armenian in 1926), "Georgian Soviet Socialist Republic" (30,000 to 60,000 shot in the Great Purge, by some scholars' count), "Sumgait pogrom" (officially 32 dead), "First Nagorno-Karabakh War" (up to 724,000 Azerbaijanis and 300,000 or more Armenians displaced), "1991–1992 South Ossetia War", "War in Abkhazia (1992–1993)" (250,000
Georgians displaced), "Russo-Georgian War" (7–12 August 2008; recognition on 26 August), "Second Nagorno-Karabakh War" (3,825 Armenian and 2,906 Azerbaijani soldiers dead), "2023 Azerbaijani offensive in Nagorno-Karabakh" and "Flight of Nagorno-Karabakh Armenians" (over 100,000).
"""
import functools

import olderlands
import tlkit
from timelines import mongolia, ussr
from worldstory import cells, route, states, stop

TITLE = "The Caucasus, 1917–2023"
KIND, MAP, GROUP = "story", "world", "country"
SUBJECTS = ["GEO", "ARM", "AZE"]
MIN, MAX = 1917, 2024
CREDIT = "Borders: the app's world map, Natural Earth and Cliopatria (CC BY 4.0); approximate. Flags: Wikimedia Commons."
NOTE = "Borders in 1917–1921, and the front lines since 1991, are approximate."

GEO, ARM, AZE, ONE = "#8a5fc0", "#d4a52e", "#3f8fd0", "#c060b0"
RUS, OTT, RED, TEAL, BROWN, GREY, BRIT = "#e0705f", "#3f9f5f", "#c0423a", "#2fa79a", "#a8673c", "#8b8f98", "#c8506e"
IN = {"hatch": True, "inner": True}
BACK = {"light": True}
ABK = "It broke away in a war of 1992–93. Russia and a handful of other countries recognise it; Georgia claims it."
OSS = "It broke away in 1991–92. Russia recognised it after the war of 2008; most countries see it as part of Georgia."
HOLDERS = {
    "civ": {"n": "The rest of the old Russian Empire, in revolution and civil war", "short": "Russia", "col": RUS, **BACK, "years": "1917–1922"},
    "tra": {"n": "The lands south of the Caucasus, Russian since the 1800s", "short": "Russia's Caucasus", "col": ONE, "years": "until April 1918", "cap": "Tbilisi", "note": "From November 1917 its own parties ran it, as the Bolsheviks in Petrograd had no say here."},
    "rocc": {"n": "Ottoman land held by Russia's army", "short": "Held by Russia's army", "col": RUS, **IN, "years": "1916 – early 1918"},
    "ott": {"n": "The Ottoman Empire", "short": "Ottoman Empire", "col": OTT, **BACK, "years": "until 1922", "cap": "Constantinople"},
    "tdfr": {"n": "The Transcaucasian federation: Georgians, Armenians and Azerbaijanis in one country", "short": "Transcaucasian federation", "col": ONE, "flags": [(MIN, "tdfr")], "years": "22 April – 28 May 1918", "cap": "Tbilisi"},
    "bak": {"n": "Baku, under its own councils", "short": "Baku's councils", "col": RED, "years": "April – September 1918", "cap": "Baku", "note": "Bolsheviks ran it until the end of July 1918, then their rivals, who called in British troops."},
    "geo": {"n": "Georgia", "col": GEO, "flags": [(MIN, "ge-1990")], "years": "1918–1921", "cap": "Tbilisi", "note": "Independent from 26 May 1918."},
    "arm": {"n": "Armenia", "col": ARM, "flags": [(MIN, "am-1918")], "years": "1918–1920", "cap": "Yerevan", "note": "Independent from 28 May 1918."},
    "aze": {"n": "Azerbaijan", "col": AZE, "flags": [(MIN, None), (1918.47, "az-1918"), (1918.86, "az")], "years": "1918–1920", "cap": "Ganja, then Baku from September 1918", "note": "Independent from 28 May 1918."},
    "coun": {"n": "Mountain lands run by their own Armenian councils, claimed by both Armenia and Azerbaijan", "short": "Armenian councils", "col": ARM, **IN, "years": "1918–1919"},
    "bat": {"n": "Batumi and its lands, held by Britain", "short": "Batumi (Britain)", "col": BRIT, **IN, "years": "December 1918 – July 1920", "cap": "Batumi"},
    "lori": {"n": "Northern Lori, a neutral zone between Georgia and Armenia", "short": "Lori, neutral zone", "col": GREY, **IN, "years": "1919–1920", "note": "The two fought over it in December 1918, until Britain and France stepped in."},
    "saze": {"n": "Azerbaijan, a Soviet republic", "short": "Azerbaijan", "col": AZE, "flags": [(MIN, None), (1952.77, "az-1952")], "years": "from April 1920 to 1991", "cap": "Baku", "note": "Part of a bigger Soviet republic in 1922–1936."},
    "sarm": {"n": "Armenia, a Soviet republic", "short": "Armenia", "col": ARM, "flags": [(MIN, None), (1952.96, "am-1952")], "years": "from December 1920 to 1991", "cap": "Yerevan", "note": "Part of a bigger Soviet republic in 1922–1936."},
    "sgeo": {"n": "Georgia, a Soviet republic", "short": "Georgia", "col": GEO, "flags": [(MIN, None), (1951.28, "ge-1951")], "years": "from February 1921 to 1991", "cap": "Tbilisi", "note": "Part of a bigger Soviet republic in 1922–1936."},
    "tur": {"n": "Turkey", "col": OTT, **BACK, "years": "since 1920", "cap": "Ankara"},
    "tocc": {"n": "Held by Turkey's army", "col": OTT, **IN, "years": "November 1920 – April 1921"},
    "tsf": {"n": "The Transcaucasian republic: Georgia, Armenia and Azerbaijan in one Soviet republic", "short": "Transcaucasian republic", "col": ONE, "years": "1922–1936", "cap": "Tbilisi"},
    "abk0": {"n": "Abkhazia, self-governing inside Georgia", "short": "Abkhazia", "col": TEAL, **IN, "years": "1921–1992", "cap": "Sukhumi"},
    "oss0": {"n": "South Ossetia, self-governing inside Georgia", "short": "South Ossetia", "col": RED, **IN, "years": "1922–1990", "cap": "Tskhinvali"},
    "kar0": {"n": "Nagorno-Karabakh, self-governing inside Azerbaijan", "short": "Nagorno-Karabakh", "col": BROWN, **IN, "years": "1923–1991", "cap": "Stepanakert", "note": "Nagorno means mountainous in Russian. Most of its people were Armenians, who call it Artsakh."},
    "su": {"n": "The rest of the Soviet Union", "short": "Soviet Union", "col": RUS, **BACK, "years": "1922–1991", "cap": "Moscow"},
    "geo2": {"n": "Georgia", "col": GEO, "flags": [(MIN, "ge-1990"), (2004.04, "ge")], "years": "independent since 9 April 1991", "cap": "Tbilisi"},
    "arm2": {"n": "Armenia", "col": ARM, "flags": [(MIN, "am")], "years": "independent since September 1991", "cap": "Yerevan"},
    "aze2": {"n": "Azerbaijan", "col": AZE, "flags": [(MIN, "az")], "years": "independent since 1991", "cap": "Baku"},
    "abk": {"n": "Abkhazia (self-declared, backed by Russia), claimed by Georgia", "short": "Abkhazia", "col": TEAL, **IN, "years": "since 1992–93", "cap": "Sukhumi", "note": ABK},
    "oss": {"n": "South Ossetia (self-declared, backed by Russia), claimed by Georgia", "short": "South Ossetia", "col": RED, **IN, "years": "since 1991", "cap": "Tskhinvali", "note": OSS},
    "kar": {"n": "Nagorno-Karabakh, part of Azerbaijan, held by its own self-declared Armenian republic", "short": "Nagorno-Karabakh", "col": BROWN, **IN, "years": "1991–2023", "cap": "Stepanakert", "note": "It called itself the Republic of Artsakh. No country in the United Nations recognised it, not even Armenia."},
    "occ": {"n": "Other parts of Azerbaijan held by Armenian forces", "short": "Held by Armenian forces", "col": ARM, **IN, "years": "1992–2020"},
    "rf": {"n": "Russia", "col": RUS, **BACK, "years": "since 1991", "cap": "Moscow"},
}

P = tlkit.shapely.Polygon
FRONT17 = P([(38.85, 41.4), (38.85, 40.95), (38.95, 40.5), (39.0, 39.9), (39.05, 39.55), (39.6, 39.35), (40.4, 39.25), (41.2, 39.1), (41.9, 38.95), (42.4, 38.65), (43.0, 38.3), (43.6, 38.1), (44.4, 38.05), (45.2, 39.0), (45.2, 41.8), (41.0, 41.8)])
LORI_N = P([(43.8, 40.93), (44.5, 40.92), (45.2, 40.95), (45.2, 41.5), (43.8, 41.5)])  # (Alaverdi, Tashir and Stepanavan: Georgia's in 1918, a neutral zone in 1919–1920)
ARD_N = P([(42.0, 40.95), (42.6, 40.97), (43.1, 40.98), (43.6, 41.0), (43.6, 41.8), (42.0, 41.8)])  # (Ardahan and Posof, Georgia's in 1919–1921)
TALISH = P([(46.55, 40.3), (46.87, 40.3), (46.87, 40.43), (46.55, 40.48)])
AGDAM_W = P([(46.5, 39.6), (47.15, 39.6), (47.17, 39.95), (47.1, 40.07), (47.02, 40.2), (46.5, 40.3)])
FUZULI_W = P([(46.9, 39.2), (47.31, 39.36), (47.28, 39.5), (47.22, 39.62), (47.18, 39.8), (46.9, 39.8)])
KODORI = P([(41.55, 43.3), (41.62, 43.05), (41.8, 42.97), (42.02, 42.93), (42.3, 42.95), (42.3, 43.3)])
BAKU = ("Bakı", "Abşeron", "Sumqayıt", "Xizı", "Siyəzən", "Dəvəçi", "Quba", "Xaçmaz", "Qusar", "Şamaxı", "Qobustan", "Hajigabul", "Shirvan", "Salyan", "Neftçala", "Biləsuvar", "Cəlilabad", "Masallı", "Lerik", "Yardımlı", "Astara")


@functools.cache
def lands():
    c, U, box = tlkit.country, tlkit.union, tlkit.box
    cut = lambda g, *q: tlkit.polygonal(g.difference(U(*q)))
    both = lambda g, q: tlkit.polygonal(g.intersection(q))
    geo, arm, aze, tr = c("GEO"), c("ARM"), c("AZE"), c("TUR")
    A = lambda k, *n: both(tlkit.admin1(k, list(n)), c(k))
    D, M = ussr._disputes(), mongolia.lands()
    out = {"geo": geo, "arm": arm, "aze": aze, "tr": tr}
    # ---- Turkey's north-east, Russian in 1878–1918, and the front of 1917
    old = both(olderlands.russia(1911), tr)
    artvin = both(old, U(A("TUR", "Artvin"), box(40.5, 41.2, 41.9, 41.8)))
    ardn = cut(both(both(old, U(A("TUR", "Ardahan"), box(42.4, 41.3, 43.6, 41.8))), ARD_N), artvin)
    out.update(old=old, artvin=artvin, ardn=ardn, kars=cut(old, artvin, ardn), rocc=cut(both(tr, FRONT17), old))
    # ---- Georgia, Armenia, Azerbaijan
    out["ajaria"], out["samtskhe"] = A("GEO", "Ajaria"), A("GEO", "Samtskhe-Javakheti")
    lori = A("ARM", "Lori")
    out["lorin"] = both(lori, LORI_N)
    out["arm18"] = A("ARM", "Gegharkunik", "Kotayk", "Erevan", "Tavush")
    out["syunik"], out["shirak"] = A("ARM", "Syunik"), A("ARM", "Shirak")
    out["nakh"] = both(aze, box(44.5, 38.6, 46.25, 39.9))  # (the part of Azerbaijan beyond Armenia)
    out["baku"] = U(A("AZE", *BAKU), both(A("AZE", "Lankaran"), box(48.2, 38.3, 50, 39.2)))
    # ---- Karabakh: the Soviet region (Natural Earth's districts of today, and the app's shape for its north), and the land Armenian forces held
    raw = lambda *n: tlkit.polygonal(tlkit.admin1("AZE", list(n), grow=0))
    nk4 = D["Nagorno-Karabakh"]
    nk = U(raw("Xocalı", "Stepanakert", "Şuşa", "Xocavənd"), both(nk4, raw("Tərtər", "Kəlbəcər", "Ağdam")), both(raw("Tərtər"), TALISH))
    west = both(raw("Şuşa"), box(46.3, 39.4, 46.585, 39.8))  # (Natural Earth draws Shusha's district 8 km too far west, over the town of Lachin)
    nk = cut(nk, west)
    lachin = lambda g: both(g, box(45.5, 39.0, 47.0, 40.2))  # (Natural Earth calls Lachin "Lankaran" too)
    names = [n for n in dict.fromkeys(tlkit.admin1_names("AZE")) if n not in ("Kəlbəcər", "Qubadli", "Zəngilan", "Cəbrayıl", "Lankaran", "Ağdam", "Füzuli")]
    held = U(A("AZE", "Kəlbəcər", "Qubadli", "Zəngilan", "Cəbrayıl"), lachin(A("AZE", "Lankaran")), both(raw("Ağdam"), AGDAM_W), both(A("AZE", "Füzuli"), FUZULI_W))
    # (after November 2020: the app's shape, less the town of Shusha, which Azerbaijan had taken)
    out["nk"], out["nk4"] = nk, cut(both(nk4, aze), P([(46.725, 39.6), (46.725, 39.745), (46.735, 39.772), (46.765, 39.772), (46.785, 39.75), (46.80, 39.715), (46.80, 39.6)]))
    out["occ"] = U(cut(held, nk, raw(*names), cut(raw("Ağdam"), AGDAM_W), cut(raw("Füzuli"), FUZULI_W)), west)
    out["zangilan"] = both(out["occ"], A("AZE", "Zəngilan"))
    # ---- Abkhazia and South Ossetia, and the parts that stayed in Georgian hands until 2008
    out["abk"], out["oss"] = both(D["Abkhazia"], geo), both(D["South Ossetia"], geo)
    out["kodori"], out["akhal"] = both(out["abk"], KODORI), both(out["oss"], box(44.24, 41.8, 44.8, 42.6))
    # ---- the rest
    three = U(geo, arm, aze)
    out["ott17"] = cut(U(states((1030, 1917)), tr), three)
    for k in ("su23", "su45", "ru"):
        out[k] = cut(M[k], three)
    return out


@functools.cache
def pieces():
    L = lands()
    U, cut = tlkit.union, lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    g, a, z, tr, old, nk = (L[k] for k in ("geo", "arm", "aze", "tr", "old", "nk"))
    civ, nakh, lo, aj = L["su23"], L["nakh"], L["lorin"], L["ajaria"]
    osm18 = {"ott": U(L["ott17"], L["samtskhe"], aj, cut(a, L["arm18"], lo, L["syunik"]), nakh)}
    tr20 = cut(tr, tlkit.admin1("TUR", ["Hatay"]))  # (part of French Syria until 1939)
    first = {"coun": U(nk, L["syunik"]), "geo": U(cut(g, L["samtskhe"], aj), lo), "arm": L["arm18"], "civ": civ, **osm18}
    big_g, big_a = U(cut(g, aj), L["ardn"]), U(cut(a, lo), L["kars"], nakh)
    soviet = {"abk0": L["abk"], "oss0": L["oss"], "kar0": nk}
    free = {"arm2": a, "tur": tr, "rf": L["ru"]}
    oss92, abk93 = cut(L["oss"], L["akhal"]), cut(L["abk"], L["kodori"])
    return cells([
        (1917.0, {"rocc": L["rocc"], "tra": U(g, a, z, old), "ott": L["ott17"], "civ": civ}),
        (1918.31, {"bak": L["baku"], "ott": U(L["ott17"], aj), "tdfr": U(g, a, z), "civ": civ}),
        (1918.4, {"bak": L["baku"], **first, "aze": z}),
        (1918.7, {**first, "aze": z}),
        (1919.28, {"coun": nk, "bat": U(aj, L["artvin"]), "lori": lo, "geo": big_g, "arm": big_a, "aze": z, "ott": tr, "civ": civ}),
        (1919.64, {"bat": U(aj, L["artvin"]), "lori": lo, "geo": big_g, "arm": cut(big_a, nakh), "aze": z, "ott": tr, "civ": civ}),
        (1920.32, {"bat": U(aj, L["artvin"]), "lori": lo, "geo": big_g, "arm": cut(big_a, nakh), "saze": z, "tur": tr20, "civ": civ}),
        (1920.52, {"lori": lo, "geo": U(big_g, aj, L["artvin"]), "arm": cut(big_a, nakh), "saze": z, "tur": tr20, "civ": civ}),
        (1920.86, {"tocc": L["shirak"], "geo": U(big_g, aj, L["artvin"], lo), "sarm": a, "saze": z, "tur": tr20, "civ": civ}),
        (1921.31, {"sgeo": g, "sarm": a, "saze": z, "tur": tr20, "civ": civ}),
        (1922.2, {"tsf": U(g, a, z), "tur": tr20, "civ": civ}),
        (1923.52, {**soviet, "tsf": U(g, a, z), "tur": tr20, "su": civ}),
        (1936.93, {**soviet, "sgeo": g, "sarm": a, "saze": z, "tur": tr20, "su": civ}),
        (1945.6, {**soviet, "sgeo": g, "sarm": a, "saze": z, "tur": tr, "su": L["su45"]}),
        (1991.67, {"abk0": L["abk"], "oss": oss92, "kar": nk, "geo2": g, "aze2": z, **free}),
        (1993.67, {"abk0": L["abk"], "oss": oss92, "kar": nk, "occ": cut(L["occ"], L["zangilan"]), "geo2": g, "aze2": z, **free}),
        (1993.74, {"abk": abk93, "oss": oss92, "kar": nk, "occ": cut(L["occ"], L["zangilan"]), "geo2": g, "aze2": z, **free}),
        (1993.83, {"abk": abk93, "oss": oss92, "kar": nk, "occ": L["occ"], "geo2": g, "aze2": z, **free}),
        (2008.62, {"abk": L["abk"], "oss": L["oss"], "kar": nk, "occ": L["occ"], "geo2": g, "aze2": z, **free}),
        (2020.86, {"abk": L["abk"], "oss": L["oss"], "kar": L["nk4"], "geo2": g, "aze2": z, **free}),
        (2023.72, {"abk": L["abk"], "oss": L["oss"], "geo2": g, "aze2": z, **free}),
    ], HOLDERS, tol=0.01, tiny=0.012, clip="50")


V = tlkit.view
V_ALL = V(39.6, 38.2, 50.6, 43.9)
V_17 = V(38.3, 37.6, 50.6, 44.2)
V_ARM = V(41.0, 38.7, 47.6, 42.4)
V_GEO = V(39.8, 41.0, 46.8, 43.8)
V_KAR = V(44.4, 38.4, 48.6, 41.0)
TBILISI, YEREVAN, BAKU_C, GANJA, KARS, BATUMI = (44.79, 41.72), (44.51, 40.18), (49.87, 40.41), (46.36, 40.68), (43.1, 40.6), (41.64, 41.64)
STEPANAKERT, SHUSHA, SUKHUMI, TSKHINVALI, GYUMRI, NAKHCHIVAN = (46.75, 39.82), (46.75, 39.76), (41.02, 43.0), (43.97, 42.23), (43.85, 40.79), (45.41, 39.21)
THREE = [("capital", *TBILISI, "Tbilisi"), ("capital", *YEREVAN, "Yerevan"), ("capital", *BAKU_C, "Baku")]
ROUTES = {
    "home": route([(41.27, 39.91), (42.3, 40.2), (43.1, 40.6), (44.0, 41.2), (44.79, 41.72), (44.75, 42.3), (44.65, 42.8), (44.3, 43.5), (43.6, 44.2)], [(1917.85, 1), (1917.95, 9)], "#ffd9c9", "Russia's soldiers go home, 1917–1918", kind="arrow", slim=True, sea=False),
    "islam": route([(43.85, 40.79), (44.5, 40.85), (45.4, 40.95), (46.36, 40.68), (47.7, 40.6), (48.7, 40.55), (49.5, 40.42)], [(1918.52, 1), (1918.7, 7)], "#8fe0a8", "The Ottoman army's march to Baku, 1918", kind="arrow", slim=True, sea=False),
    "red20": route([(48.0, 42.4), (48.6, 41.6), (49.2, 40.95), (49.7, 40.45)], [(1920.3, 1), (1920.33, 4)], "#ff8a7a", "The Red Army, 1920", kind="arrow", slim=True, sea=False),
    "turk": route([(42.2, 40.2), (42.6, 40.33), (43.1, 40.6), (43.5, 40.65), (43.82, 40.77)], [(1920.75, 1), (1920.85, 5)], "#8fe0a8", "Turkey's army, 1920", kind="arrow", slim=True, sea=False),
    "red21": route([(45.6, 41.2), (45.1, 41.5), (44.79, 41.72), (44.1, 41.98), (43.4, 42.05), (42.7, 42.25), (42.0, 41.95), (41.7, 41.68)], [(1921.12, 1), (1921.15, 3), (1921.21, 8)], "#ff8a7a", "The Red Army, 1921", kind="arrow", slim=True, sea=False),
    "flee": route([(46.75, 39.82), (46.6, 39.68), (46.4, 39.58), (46.1, 39.52), (45.7, 39.6)], [(2023.735, 1), (2023.75, 5)], "#ffd27a", "Armenians flee, September 2023", kind="arrow", slim=True, sea=False),
}
STOPS = [
    stop(1917.96, "Russia has ruled the Caucasus for about a century, and its army stands deep inside the Ottoman Empire. Then revolution breaks out at home, and the soldiers leave.", V_17,
         [("city", *TBILISI, "Tbilisi"), ("city", *KARS, "Kars"), ("city", 41.27, 39.91, "Erzurum")]),
    stop(1918.34, "In April 1918 Georgians, Armenians and Azerbaijanis declare one shared country. It lasts five weeks. The Ottomans are already taking back Kars and Batumi.", V_ALL,
         [("capital", *TBILISI, "Tbilisi"), ("battle", *KARS, "Kars"), ("battle", *BATUMI, "Batumi"), ("city", *BAKU_C, "Baku")]),
    stop(1918.5, "In May 1918 it splits into three. Georgia gets Germany's protection. Armenia, crowded with survivors of the Armenian genocide, is left with a small patch.", V_ALL,
         [("capital", *TBILISI, "Tbilisi"), ("capital", *YEREVAN, "Yerevan"), ("capital", *GANJA, "Ganja")]),
    stop(1918.72, "In spring 1918 Bolsheviks and Armenian fighters kill 3,000 to 12,000 Muslims in Baku, the oil city. In September Ottoman and Azerbaijani troops kill 10,000 to 30,000 Armenians.", V(39.6, 38.2, 52.4, 43.9),
         [("battle", *BAKU_C, "Baku"), ("city", *GANJA, "Ganja")]),
    stop(1919.5, "The Ottomans lose the World War and go home. Armenia spreads to Kars and Nakhchivan, and triples in size. But it fights Georgia over Lori, and Azerbaijan over Karabakh.", V_ALL,
         [*THREE, ("city", *KARS, "Kars"), ("city", *NAKHCHIVAN, "Nakhchivan")]),
    stop(1920.6, "Soviet Russia needs Baku's oil. In April 1920 its Red Army marches in, and Azerbaijan becomes a Soviet republic. By August Nakhchivan and Karabakh are in Soviet hands too.", V_ALL,
         [*THREE, ("city", *SHUSHA, "Shusha"), ("city", *NAKHCHIVAN, "Nakhchivan")]),
    stop(1920.93, "In autumn 1920 Turkey's army takes Kars and pushes on. About 60,000 Armenians are killed. In December what's left of Armenia becomes a Soviet republic.", V_ARM,
         [("battle", *KARS, "Kars"), ("battle", *GYUMRI, "Gyumri"), ("capital", *YEREVAN, "Yerevan"), ("capital", *TBILISI, "Tbilisi")]),
    stop(1921.8, "Early in 1921 the Red Army takes Georgia. In October the Treaty of Kars fixes the border with Turkey that still stands: Kars is Turkish, and Batumi is Georgian.", V_ALL,
         [("battle", *TBILISI, "Tbilisi"), ("treaty", *KARS, "Kars"), ("city", *BATUMI, "Batumi")]),
    stop(1923.6, "The Soviets join the three into one republic. Inside it some peoples get lands of their own. In 1923 mountainous Karabakh, mostly Armenian, is put in Azerbaijan.", V_ALL,
         [("capital", *TBILISI, "Tbilisi"), ("city", *STEPANAKERT, "Stepanakert")]),
    stop(1936.95, "In 1936 the republic is split in three again. Stalin, who rules the Soviet Union, is from Gori in Georgia. That spares no one: thousands of Georgians die in his Great Terror.", V_ALL,
         [*THREE, ("city", 44.11, 41.98, "Gori")]),
    stop(1988.2, "In February 1988 Karabakh's council votes to join Armenia. Days later mobs hunt Armenians in Sumgait: officially, 32 people die. On both sides people flee.", V_ALL,
         [("city", *STEPANAKERT, "Stepanakert"), ("city", 49.67, 40.59, "Sumgait"), ("capital", *YEREVAN, "Yerevan")]),
    stop(1991.98, "In 1991 the Soviet Union ends, and the three are independent again. But South Ossetia wants to leave Georgia, and Karabakh Azerbaijan. Both are at war.", V_ALL,
         [*THREE, ("battle", *TSKHINVALI, "Tskhinvali"), ("battle", *STEPANAKERT, "Stepanakert")]),
    stop(1993.76, "In 1992 war breaks out in Abkhazia too. Its fighters, helped by Russian troops and volunteers, take Sukhumi in September 1993. About 250,000 Georgians are driven out.", V_GEO,
         [("battle", *SUKHUMI, "Sukhumi"), ("capital", *TBILISI, "Tbilisi"), ("city", *TSKHINVALI, "Tskhinvali")]),
    stop(1994.4, "A ceasefire in May 1994 leaves Armenian forces with Karabakh and much of the land round it. Up to 724,000 Azerbaijanis and at least 300,000 Armenians have lost their homes.", V_KAR,
         [("city", *STEPANAKERT, "Stepanakert"), ("city", 46.93, 39.99, "Agdam"), ("city", 46.55, 39.64, "Lachin"), ("city", *GANJA, "Ganja")]),
    stop(2008.65, "In August 2008, after days of shelling, Georgia sends its army into South Ossetia. Russia drives it out in five days, and recognises both breakaway lands. Few others do.", V_GEO,
         [("battle", *TSKHINVALI, "Tskhinvali"), ("city", 44.11, 41.98, "Gori"), ("capital", *TBILISI, "Tbilisi"), ("city", *SUKHUMI, "Sukhumi")]),
    stop(2020.93, "In autumn 2020 Azerbaijan wins back the lands round Karabakh, and the town of Shusha, in 44 days. About 7,000 soldiers die. Russian peacekeepers guard what's left.", V_KAR,
         [("battle", *SHUSHA, "Shusha"), ("city", 46.93, 39.99, "Agdam"), ("city", *GANJA, "Ganja")]),
    stop(2023.75, "In September 2023 Azerbaijan takes the rest of Karabakh in a day. Over 100,000 Armenians, nearly everyone there, flee to Armenia. Their republic is dissolved.", V_KAR,
         [("city", *STEPANAKERT, "Stepanakert (Khankendi)"), ("city", 46.34, 39.51, "Goris"), ("city", *GANJA, "Ganja")]),
]
