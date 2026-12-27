"""The Middle Ages' lands that several stories share: Cliopatria's shapes with what they get wrong put right (jobs/OVERNIGHT6.md). Each takes a year and gives the
land held then; the dates are when a place changed hands.

    crusader(y)   the crusader states on the mainland, 1098–1291 (Edessa, Antioch, Tripoli and Jerusalem; states 227, 1082, 246, 749). The coast comes a town at a time: Jaffa in
                  1099, Acre in 1104, Beirut and Sidon in 1110, Tyre in 1124, Ascalon and Gaza in 1153. After 1187 only Tyre, Tripoli and Antioch are left (and Kerak and Montreal
                  until 1189); the coast from Tyre to Jaffa again by 1192, Beirut and Sidon from 1197, Jerusalem and Bethlehem by treaty from 1229 to 1244, Latakia from 1260 to 1287
    fatimid(y)    the Fatimids (state 404), to 1171: with Damascus and the ports of Lebanon until the Turks came in the 1070s, Ascalon and Gaza until 1153, and the coast as far as
                  Byblos, which they won back in 1089, until the crusaders took it; without Tripoli in Libya once Tunisia broke away about 1048 (the Banu Khazrun ruled it, then
                  the Normans from 1146)
    zengid(y)     Zengi's family (state 1579), 1127–1234: Damascus only from 1154 to 1174 (it was the Burids' before), Aleppo until 1183, and Mosul to the end; not Azerbaijan or Armenia,
                  which Cliopatria gives them after 1200
    ayyubid(y)    Saladin and his family (state 94), 1171–1260: Syria too until 1260, which Cliopatria gives to the Mamluks from 1241; not Mosul, which they never took
    mamluk(y)     the Mamluks (state 912), 1250–1294: Egypt only until they beat the Mongols in 1260
    umayyad(y)    the caliphate (state 1491), 661–750: in the west Tripoli, then Kairouan from 670 to 683 and from 694, Carthage in 698, the Aurès in 703 and Morocco by 709; in the
                  east Bukhara from 709 and Samarkand from 712, which Cliopatria leaves out, and Tbilisi from 736
    almoravid(y)  the Almoravids (state 60), and almohad(y) the Almohads (state 59), 1139–1157: the Almohads only in the High Atlas and the Sous before they took Tlemcen in 1144; in
                  Spain Granada stayed the Almoravids' until 1155, and Almería was Castile's from October 1147 to 1157 (in christian(y))
    byzantium(y)  Byzantium (state 154), 1326–1366: without what others held in Greece, which Cliopatria gives it: central Greece and Athens, the Latin lords' part of the Morea,
                  Epirus, the coast round Durrës, and in 1346–1351 what Stefan Dušan had taken. And 1085–1110: before the First Crusade nothing in Asia but the Sea of Marmara's shore,
                  Sinope and Trebizond (Theodore Gabras's), where Cliopatria adds Kayseri, Malatya, Adana and Edessa; and never Malatya after it. And 1375–1423: Thessaloniki
                  was the Ottomans' from 1387 to 1403
    morea(y)      what the emperor's brothers held in the Morea after 1453, as the sultan's vassals: all but Venice's ports, and from August 1458 to May 1460 only the south
    ottoman(y)    the Ottomans (state 1030), to 1462: Gallipoli only from 1354, and Anatolia as they took it: Ankara in 1361, Kütahya about 1381, the emirates of the west coast in 1390,
                  Hamid, Antalya and Kastamonu in 1391, Konya in 1397, Sivas, Kayseri and Samsun in 1398; Timur gave most of it back in 1402. Cliopatria gives them Sivas and Kayseri
                  from 1344 (Eretna's, then Kadi Burhan al-Din's), and never Ankara. With Thessaloniki from 1387 to 1403, and without the Morea before 1460
    timur(y)      Timur's empire (state 1466), 1370–1406, without the arms Cliopatria draws along his raids: to Astrakhan (1395), Ankara, Damascus and Delhi (1398-1402). He left Syria and
                  Anatolia again, but Khizr Khan ruled the Punjab for him from 1398, and the lords of Erzincan and Diyarbakır held their lands from him
    christian(y)  the Christian kingdoms and counties of Spain and Portugal, 1054–1300, every one that has a shape in Cliopatria that year

Facts: English Wikipedia, in my own words: "Kingdom of Jerusalem", "Siege of Ascalon", "Acre, Israel", "Jaffa", "Sidon", "Beirut", "Lordship of Sidon", "Siege of Tyre (1124)", "County of Tripoli", "Tartus",
"Latakia", "Oultrejordain", "Montreal (castle)", "County of Edessa", "Principality of Antioch", "Fatimid Caliphate", "Burid dynasty", "Nur al-Din Zengi", "Saladin", "Badr al-Din Lu'lu'",
"Baybars", "Fall of Tripoli (1289)", "Siege of Acre (1291)"; "Muslim conquest of the Maghreb", "Hassan ibn al-Nu'man", "Dihya", "Qutayba ibn Muslim"; "Serbian Empire"; "Bayezid I", "Eretnids" (Ankara, 1361), "Kadi Burhan al-Din", "Germiyanids", "Hamidids", "Candar dynasty",
"Antalya", "Samsun" (for good only in 1420), "Karamanids", "Battle of Ankara", "Ottoman Interregnum"; "Banu Khazrun"; "First Crusade", "Theodore Gabras", "Gabriel of Melitene", "Thoros of
Edessa", "Danishmendids"; "Thessaloniki", "Treaty of Gallipoli", "Demetrios Palaiologos", "Patras"; "Abd al-Mu'min", "Almohad Caliphate", "Siege of Almería (1147)", "Taifa of Málaga"; "Emirate of Tbilisi"; "Timur", "Timurid Empire", "Sayyid dynasty", "Siege of Damascus (1400)", "Mutahharten", "Aq Qoyunlu".
"""
import functools
import math

import shapely

import tlkit

U, C, box = tlkit.union, tlkit.country, tlkit.box
NONE = shapely.Polygon()


def P(no, y):
    """Cliopatria's shape of a state in the year y falls in"""
    return tlkit.polity(no, math.floor(y))


def cut(g, *q):
    return tlkit.polygonal(g.difference(U(*q)))


def cap(g, *q):
    return tlkit.polygonal(g.intersection(U(*q)))


def town(x, y, r=0.14):
    return shapely.Point(x, y).buffer(r, quad_segs=6)


# the coast's towns, each with the land round it (out to sea, so that no sliver of shore is left behind)
SINAI = shapely.Polygon([(32, 29.5), (32, 31.9), (34.0, 31.6), (34.27, 31.22), (34.9, 29.5)])  # (the crusaders never held it for long)
ASCALON = shapely.Polygon([(33.4, 31.0), (34.27, 31.22), (34.55, 31.3), (34.75, 31.55), (34.75, 31.82), (34.3, 32.0), (33.4, 32.0)])  # with Gaza
ACRE = shapely.Polygon([(34.3, 32.3), (35.05, 32.3), (35.12, 32.7), (35.25, 32.8), (35.25, 33.08), (34.6, 33.12)])  # with Caesarea and Haifa
TYRE = shapely.Polygon([(34.6, 33.12), (35.25, 33.08), (35.45, 33.12), (35.45, 33.42), (34.8, 33.44)])
SIDON = shapely.Polygon([(34.8, 33.44), (35.45, 33.42), (35.75, 33.55), (35.95, 34.05), (35.4, 34.22), (34.9, 34.2)])  # with Beirut and Byblos
CASTLES = shapely.Polygon([(35.5, 31.4), (35.8, 31.45), (36.0, 31.1), (35.9, 30.6), (35.8, 30.25), (35.45, 30.2), (35.3, 30.6), (35.45, 31.0)])  # Kerak and Montreal, besieged until 1189
BURIDS = shapely.Polygon([(35, 34.5), (36.2, 34.5), (36.8, 34.25), (37.4, 34.3), (38.0, 34.8), (38.8, 34.7), (39.8, 34.3), (40.8, 34.5), (42.5, 34.6), (42.5, 31), (35, 31)])  # Damascus and the desert
CORRIDOR = shapely.Polygon([(34.85, 31.95), (35.05, 31.62), (35.3, 31.62), (35.33, 31.86), (35.05, 32.05)])  # Jerusalem and Bethlehem, and the road to the coast


@functools.cache
def levant():
    """the land from the Sinai to Antioch"""
    return U(C("ISR"), C("PSE"), C("LBN"), cap(C("SYR"), box(35, 32, 37, 36.5)))


@functools.cache
def crusader(y):
    if y < 1098.2 or y >= 1291.4:
        return NONE
    out = []
    if 1099.5 <= y < 1187.75:
        j = cut(P(749, 1100 if y < 1110.3 else 1115 if y < 1118 else 1152), SINAI)
        out.append(cut(j, *[t for t, year in ((ACRE, 1104.4), (SIDON, 1110.4), (TYRE, 1124.5), (ASCALON, 1153.64)) if y < year]))
    elif 1187.75 <= y:
        coast = P(749, 1195)
        if y < 1191.5:
            out.append(U(cap(coast, TYRE), town(35.2, 33.27)))
        elif y < 1268.2:
            out.append(coast if y >= 1197.8 else cap(coast, box(33, 30, 37, 33.43)))
        else:
            out += [cut(P(749, 1274), box(33, 34.3, 37, 36)), town(35.37, 33.56)]  # Acre, Tyre and Beirut, and the Templars' Sidon
        if y < 1189.2:
            out.append(CASTLES)
        if 1229.15 <= y < 1244.6:
            out.append(CORRIDOR)
    if y >= 1102.1:  # the county of Tripoli: Tartus first, and to the end
        out.append(town(35.89, 34.89) if y < 1109.5 else P(246, 1152) if y < 1187.75 else P(246, 1195) if y < 1271.3 else U(P(246, 1274), town(35.89, 34.89)) if y < 1289.3 else town(35.89, 34.89))
    if y >= 1098.45 and y < 1268.4:
        out.append(P(1082, 1100 if y < 1110 else 1152 if y < 1149.6 else 1172 if y < 1188.5 else 1195))
    if 1260 <= y < 1287.3:
        out.append(town(35.8, 35.52))  # Latakia, won back
    if y < 1150.6:
        out.append(P(227, 1100 if y < 1111 else 1115 if y < 1126 else 1130) if y < 1144.97 else P(227, 1150))
    return cap(U(*out), box(30, 29, 42, 39))


@functools.cache
def fatimid(y):
    if y >= 1171.7:
        return NONE
    out = [P(404, y)]
    if 1028 <= y < 1073.5:  # (Cliopatria drops Damascus and the ports of Lebanon too early)
        damascus = shapely.Polygon([(35.4, 32.2), (36.9, 32.2), (37.3, 33.0), (37.4, 33.8), (37.0, 34.35), (36.3, 34.6), (35.4, 34.8)])
        out.append(cap(P(404, 1020), U(C("ISR"), C("PSE"), C("LBN"), C("JOR"), damascus).buffer(0.05)))
    if 1073.5 <= y < 1153.64:
        out += [ASCALON, SINAI]
    if 1089 <= y:
        out += [t for t, year in ((ACRE, 1104.4), (SIDON, 1110.4), (TYRE, 1124.5)) if y < year]
    if 1098.6 <= y < 1099.5:  # (Jerusalem, for its last year)
        out.append(P(749, 1100))
    g = U(*out)
    return cut(g, cap(U(C("LBY"), C("TUN")).buffer(0.3), box(7, 24, 18.8, 38))) if y >= 1048.5 else g


@functools.cache
def zengid(y):
    if y < 1127 or y >= 1234:
        return NONE
    here = U(C("IRQ"), C("SYR"), C("TUR")).buffer(0.05)
    if y < 1154.3:  # (Homs came with Aleppo; Damascus and the south were the Burids')
        return cut(cap(P(1579, 1147), here), BURIDS, *([crusader(1130)] if y < 1144.97 else []))
    if y < 1174.9:
        return cap(P(1579, 1172), here)
    return cap(P(1579, 1180 if y < 1183.45 else 1190), here)


@functools.cache
def ayyubid(y):
    if y < 1171.7 or y >= 1260.1:
        return NONE
    if y < 1174.8:
        return tlkit.inside(P(94, 1180), "EGY")
    if y < 1183.45:
        return cut(U(P(94, 1180), cap(P(1579, 1172), box(35, 29, 42, 35.4))), P(1579, 1180))
    south = P(94, 1207) if y < 1229.5 else P(94, 1238) if y < 1250.4 else NONE  # (Yemen went its own way in 1229; Egypt in 1250)
    syria = tlkit.inside(P(94, 1207), "SYR", "LBN", "ISR", "PSE", "JOR", "TUR", "IRQ")
    return cut(U(south, syria, levant(), ACRE, TYRE, SIDON, ASCALON), zengid(min(y, 1200)))


@functools.cache
def mamluk(y):
    if y < 1250.4:
        return NONE
    egypt = tlkit.inside(P(912, 1255), "EGY", "LBY", "SDN", "SAU")
    return egypt if y < 1260.7 else U(P(912, 1274), levant(), ACRE, TYRE, SIDON, ASCALON) if y < 1291.4 else P(912, max(y, 1294))


AURES = ["Annaba", "Batna", "Biskra", "Bordj Bou Arréridj", "Constantine", "El Tarf", "Guelma", "Jijel", "Khenchela", "Mila", "Oum el Bouaghi", "Skikda", "Souk Ahras", "Sétif", "Tébessa"]


@functools.cache
def umayyad(y):
    """without the raiders' strips that Cliopatria draws in Anatolia and Gaul"""
    g = P(1491, 670 if y < 674 else 680 if y < 692 else y)  # (Cliopatria leaves out Egypt and more in the civil war of 683–692)
    west = box(-20, 18, 19.8, 38)
    if y < 709:
        g = cut(g, west)
        coast = cap(P(1491, 680), west)  # Tripoli and Kairouan
        tunisia = U(C("TUN"), C("LBY")).buffer(0.05)
        if y < 698.6:
            g = U(g, coast if 670 <= y < 683.8 or y >= 694 else cut(coast, box(-20, 18, 11.6, 38)))
        elif y < 703.8:
            g = U(g, coast, cap(P(1491, 707), tunisia))
        else:
            g = U(g, coast, cap(P(1491, 707), tunisia, tlkit.admin1("DZA", AURES)))
    if y >= 736:  # (Tbilisi and the east; Marwan only marched through the west)
        east = tlkit.admin1("GEO", ["Tbilisi", "Kvemo Kartli", "Mtskheta-Mtianeti", "Shida Kartli", "Kakheti"])
        g = U(cut(g, C("GEO")), cap(P(1491, 745), east))
    beyond = cap(P(43, 760), shapely.Polygon([(62.3, 38.0), (64.6, 37.2), (66.6, 36.5), (69.0, 36.8), (71.2, 37.8), (71.0, 40.3), (67.5, 41.2), (63.0, 41.2), (61.6, 40.6)]))  # Sogdia, across the Oxus
    if y >= 712.8:
        g = U(g, beyond)
    elif y >= 709.5:
        g = U(g, cap(beyond, shapely.Polygon([(61.6, 37.0), (64.8, 37.0), (65.6, 38.4), (65.9, 39.3), (65.3, 40.4), (63.6, 41.0), (61.6, 41.0)])))
    return cut(g, box(22, 35.8, 35, 42), box(-2, 43.6, 9, 50))


@functools.cache
def byzantium(y):
    g, A = P(154, y), lambda *n: tlkit.admin1("TUR", list(n))
    if 1085 <= y < 1097.45:
        return U(cut(g, box(30.7, 35.85, 45, 42.5).difference(A("Sinop").buffer(0.2))), A("Giresun", "Trabzon", "Rize"))
    if 1097.45 <= y < 1111:
        return cut(g, box(36.35, 37.35, 40, 39.7))
    if 1387.3 <= y < 1403.1:
        return cut(g, THESSALONIKI)
    if 1403.1 <= y < 1423.7:
        return U(g, cap(P(154, 1410), THESSALONIKI))
    if y < 1326 or y >= 1375:
        return g
    g = cut(P(154, 1352 if 1345.5 <= y < 1352 else y), box(18, 34, 25.6, 39.55), cap(C("ALB").buffer(0.1), box(18, 40.95, 21.5, 43)),
            cap(C("TUR"), box(26.3, 38.8, 27.3, 39.7)).buffer(0.1))  # (the last: the mainland beside Lesbos, which its coarse shape runs into)
    return U(g, cap(P(154, 1390), box(21, 36, 23.7, 38.2)))  # (and the Byzantine south-east of the Morea)


THESSALONIKI = box(22.3, 39.8, 24.6, 41.4)  # with Chalcidice


@functools.cache
def morea(y):
    g = cut(cap(P(154, 1435), box(21.0, 36.2, 23.6, 38.35)), P(1238, 1455), town(22.78, 37.6, 0.2))  # (Nafplio and Argos were Venice's)
    return cut(g, box(20, 37.75, 24, 39)) if y >= 1458.6 else g


GALLIPOLI = shapely.Polygon([(26.0, 39.95), (26.22, 40.02), (26.38, 40.15), (26.48, 40.22), (26.72, 40.36), (26.95, 40.52), (27.5, 40.75), (26.6, 40.75), (25.9, 40.4)])
WON = {1361.5: ["Ankara"], 1381: ["Kütahya"], 1390.8: ["Kütahya", "Afyonkarahisar", "Usak", "Manisa", "Izmir", "Aydin", "Denizli", "Mugla"], 1391.3: ["Isparta", "Burdur", "Antalya"],
       1391.9: ["Kastamonu", "Karabük", "Bartın", "Zinguldak", "Çankiri"], 1397.9: ["Konya", "Karaman", "Aksaray", "Nigde", "Nevsehir", "Kirsehir"],
       1398.8: ["Sivas", "Tokat", "Amasya", "Çorum", "Yozgat", "Kinkkale", "Kayseri", "Samsun"]}


@functools.cache
def ottoman(y):
    A, g = lambda *n: tlkit.admin1("TUR", list(n)), P(1030, y)
    if y < 1344 or y >= 1463:
        return g
    if y < 1354.2:
        g = cut(g, GALLIPOLI)
    if 1387.3 <= y < 1403.1:
        g = U(g, cap(P(154, 1390), THESSALONIKI))
    if y < 1402.58:
        return U(cap(g, box(10, 30, 32.3, 50)), *[A(*n) for year, n in WON.items() if y >= year])
    g = cut(g, A("Kayseri"))
    if 1403.1 <= y < 1423.7:
        g = cut(g, cap(P(154, 1410), THESSALONIKI))
    if 1451 <= y < 1460.4:
        g = cut(g, morea(y))
    return U(g, *([A("Ankara")] if y >= 1403.5 else []), *([A("Çankiri", "Çorum", "Samsun", "Kinkkale")] if y >= 1451 else []))


@functools.cache
def timur(y):
    A, g = lambda iso, *n: tlkit.admin1(iso, list(n)), P(1466, y)
    if 1395 <= y < 1402:
        g = cut(g, box(40, 42.2, 50, 60))
    if 1402 <= y < 1407:
        his = {"TUR": ("Agri", "Ardahan", "Artvin", "Batman", "Bayburt", "Bingöl", "Bitlis", "Diyarbakir", "Elazig", "Erzincan", "Erzurum", "Hakkari", "Iğdir", "Kars", "Mardin", "Mus",
                       "Sanliurfa", "Siirt", "Sirnak", "Tunceli", "Van"), "SYR": ("Ar Raqqah", "Dayr Az Zawr", "Hasaka (Al Haksa)")}
        g = cut(g, C("IND"), C("LBN"), C("JOR"), *[cut(C(iso).buffer(0.05), A(iso, *n)) for iso, n in his.items()])
    return U(g, cap(P(1466, 1404), C("PAK"))) if 1398.9 <= y < 1407 else g


HIGH_ATLAS = shapely.Polygon([(-11, 29.2), (-8.5, 29.2), (-5.6, 31.2), (-5.2, 32.6), (-6.6, 32.7), (-8.0, 31.75), (-11, 31.75)])  # with the Sous
ALMERIA = town(-2.46, 36.84, 0.3)


@functools.cache
def almohad(y):
    g = P(59, y)
    if y < 1144:
        return cap(g, HIGH_ATLAS)
    if y < 1157:
        g = cut(g, ALMERIA, *([tlkit.admin1("ESP", ["Granada"])] if y < 1155 else []))
    return g


@functools.cache
def almoravid(y):
    g = P(60, y)
    if 1139 <= y < 1144:
        return cut(U(g, P(59, y)), HIGH_ATLAS)
    return U(g, cut(tlkit.admin1("ESP", ["Granada"]), ALMERIA)) if 1147 <= y < 1155 else g


@functools.cache
def christian(y):
    g = tlkit.filled(U(*[g for n in (706, 762, 726, 253, 238, 793, 779, 240, 687, 219, 220, 236, 247, 213, 233, 252) if not (g := P(n, y)).is_empty]))
    return U(g, ALMERIA) if 1147.8 <= y < 1157 else g
