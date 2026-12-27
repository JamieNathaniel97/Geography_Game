"""China's dynasties and the Mongol Empire for the stories on the world map: Cliopatria's shapes with what they get wrong put right (jobs/OVERNIGHT6.md).

    qin()        the Qin at its largest (state 1154, 210 BC), with Jiangxi and its commandery of Guilin (214 BC), which Cliopatria leaves out
    han(y)       the Han (state 531): with Jiangxi, the plain of Hohhot and the land east of the Liao from the start; the Ordos and Baotou from 127 BC, and the Gansu corridor from
                 121 BC, both of which Cliopatria leaves out for much of the time; without Fujian (Minyue's) before 110 BC. y = -119 gives it before it took the far south in 111 BC
    xin()        Wang Mang's Xin in AD 9 (state 1554), with the same lands
    tang(y)      the Tang (state 1444): without Korea but in 660-676; with the country round Lingwu and Yinchuan, which it never lost, the valley of Xining until 763, Hami (630-781),
                 Turfan (640-792) and Beiting (657-790), the coast road to Manchuria until 755 (not 696-717), and Sichuan, which Cliopatria drops in 830-859
    tibet(y)     the Tibetan Empire (state 1464) with what it took of the Tang's west, a piece at a time: the land round Lanzhou by 763, Wuwei in 764, the corridor as far as Guazhou
                 by 776, Hami in 781, Dunhuang in 786, and the Tarim and Beiting by about 790
    lingwu()     the country round Lingwu and Yinchuan, which the Tanguts took from the Song in 1002
    fengzhou()   the plains of Hohhot and Baotou, the Liao's and then the Jin's (their Fengzhou), which Cliopatria gives to the Western Xia
    ming(y)      the Ming (state 937): without Vietnam before 1407 and after 1427, or anything south of the Yalu; with the garrisons that Cliopatria drops
                 from about 1450, though the Ming kept them to the end (Ningxia, Xining, and the Gansu corridor as far as Jiayuguan), and with Shanxi until
                 early 1644; Shaanxi's north and the coast road beyond the Great Wall to 1643 and 1642. y = 1368 gives what the first Ming emperor held at the end of that year:
                 Shaanxi (1369), Sichuan (1371), Guizhou, the north-west, the north-east and Yunnan came later
    liaodong()   the Ming's land east of the Liao river, which the Manchus took in 1618–1621 (Shenyang and Liaoyang in May 1621)
    tarim()      today's Xinjiang south of the Tian Shan, whose towns Tang garrisons held, cut off, until about 790
    xia(y)       the Western Xia (state 1543), 1038-1227: whole to the end (Cliopatria takes its heartland away in 1216), with Dunhuang (theirs from 1036), without Hohhot and Baotou
    mongol(y)    the Mongol Empire (state 943) without Arabia, which it never reached; with the plain of Hohhot from 1211, without the Western Xia before 1227, or the Eastern Xia
                 before 1233; y = 1234 and 1235: with the Jin's last land, but not yet the Volga; from 1240 without Novgorod, Pskov, Polotsk and Minsk, which its armies never
                 took, or (before 1274) Smolensk, or the northern forests, or Bulgaria; its raids of 1241 into Poland and Hungary only in y = 1241
    rus(y)       the principalities of Rus' that paid the Mongols tribute, with their own princes: Galicia and Volhynia, Kyiv, Chernihiv, Turov, Vladimir, Ryazan and Tver (and
                 Smolensk from 1274); from 1362, when Lithuania took Kyiv, only those of the north-east
    manchu(y)    the Later Jin, then Qing (state 852), before 1644: without Ningxia and Shaanxi, or (before 1642) the coast road from Jinzhou to the Great Wall, all the Ming's
    korea()      Korea, which the Tang entered only in 660
    xining(), hami(), hexi()   the valley of Xining, the oasis of Hami and the Gansu corridor

Facts: English Wikipedia, in my own words: "Nine Garrisons of the Ming dynasty", "Jiayu Pass", "Fourth Era of Northern Domination" (Vietnam, 1407–1428), "Battle of Shen-Liao" (May 1621),
"Shun dynasty", "Mongol invasion of Volga Bulgaria" (1236); "Four Garrisons of Anxi", "Protectorate General to Pacify the West", "Beiting Protectorate", "Hexi Corridor", "Guiyi Circuit",
"Yunzhong Commandery", "Wuyuan Commandery", "Shuofang Commandery", "Minyue", "Nanyue", "Guilin Commandery", "Han dynasty in Inner Asia"; "Wanbu Huayanjing Pagoda" (Fengzhou), "Western Xia", "Mongol conquest of the Jin dynasty" (1211: the Ongut on the steppe's edge let the Mongols through); "Mongol conquest of Western Xia" (1227), "Eastern Xia" (1215–1233), "Novgorod Republic",
"Ming Yuzhen" (his state in Sichuan fell in 1371), "Köke Temür", "Battle of Song-Jin" (1641–1642: Jinzhou), "Battle of Ningyuan", "Xining", "Kumul Khanate" (Hami, 1696–1697).
"""
import functools

from shapely import LineString, Polygon

import tlkit

ARABIA = ("SAU", "KWT", "QAT", "ARE", "BHR", "OMN", "YEM")
C = lambda *a: tlkit.union(*map(tlkit.country, a))
CHN = lambda *n: tlkit.admin1("CHN", list(n))


def _cut(g, *q):
    return tlkit.polygonal(g.difference(tlkit.union(*q)))


def _in(g, *q):
    return tlkit.polygonal(g.intersection(tlkit.union(*q)))


@functools.cache
def korea():
    return C("KOR", "PRK")


@functools.cache
def liaodong():
    return _in(C("CHN"), Polygon([(123.75, 43.0), (123.0, 42.15), (122.6, 41.6), (122.3, 41.1), (121.95, 40.75), (120.9, 39.5), (120.9, 38.6), (122.5, 38.9), (124.3, 39.8), (125.8, 40.9), (125.8, 42.4), (124.6, 43.0)]))


YUNZHONG = Polygon([(110.6, 40.0), (110.6, 41.1), (112.8, 41.3), (113.0, 40.3), (111.6, 39.5)])  # Hohhot and Togtoh
HETAO = Polygon([(106.0, 37.3), (106.0, 39.2), (106.5, 40.7), (107.3, 41.2), (108.8, 41.2), (110.7, 41.1), (110.7, 40.0), (111.7, 39.5), (111.0, 38.4), (109.9, 37.3)])  # the bend of the Yellow River, with Baotou


@functools.cache
def _hexi():
    """the Gansu corridor, from Dunhuang to Wuwei"""
    return _in(CHN("Gansu"), Polygon([(92, 39), (92, 42.9), (100, 42.9), (104.5, 39.5), (104.5, 37.0), (102.6, 37.0), (99, 38.2), (97, 39.0)]))


def _hexi_left(y):
    """what the Tang still had of it: all until 764, then west of Zhangye, Jiuquan and Guazhou, until Dunhuang fell in 786"""
    x = 105 if y < 764 else 102.0 if y < 766 else 97.0 if y < 776 else 95.4 if y < 786 else None
    return _in(_hexi(), tlkit.box(90, 36, x, 43)) if x else Polygon()


def hexi():
    return _hexi()


@functools.cache
def xining():
    return _in(CHN("Qinghai"), Polygon([(100.9, 36.0), (100.9, 37.2), (102.0, 37.6), (103.3, 36.9), (103.3, 35.6), (102.0, 35.6)]))


def hami():
    return _west()["hami"]


SHANHAIGUAN = Polygon([(119.3, 39.6), (119.3, 40.25), (119.95, 40.25), (119.95, 39.6)])  # (the Ming's until May 1644)
COAST_ROAD = Polygon([(119.85, 39.6), (119.9, 40.6), (120.3, 41.0), (120.9, 41.35), (121.5, 41.3), (121.9, 41.0), (121.7, 40.6), (120.6, 39.5)])  # from the Great Wall's end at Shanhaiguan to Ningyuan and Jinzhou


@functools.cache
def _borders():
    near = _in(C("CHN"), YUNZHONG)
    return near, _in(C("CHN"), HETAO), CHN("Jiangxi")


@functools.cache
def qin():
    return tlkit.union(tlkit.polity(1154, -210), liaodong(), CHN("Jiangxi", "Guangxi", "Guangdong"))


@functools.cache
def han(y):
    near, bend, jiangxi = _borders()
    g = tlkit.polity(531, -200 if y < -127 else -110 if y < -110 else y)
    if y < -110:  # (Minyue and Nanyue)
        g = tlkit.union(_cut(g, tlkit.union(CHN("Fujian", "Guangdong", "Guangxi", "Hainan"), C("VNM")).buffer(0.3)), _in(g, CHN("Zhejiang", "Hunan")))
    if y > 150:
        return g
    return tlkit.union(g, jiangxi, liaodong(), near, *([bend] if y >= -127 else []), *([_hexi()] if y >= -121 else []))


@functools.cache
def xin():
    return tlkit.union(tlkit.polity(1554, 9), *_borders(), liaodong(), _hexi())


@functools.cache
def _west():
    xj = CHN("Xinjiang")
    return {"hami": tlkit.union(_in(xj, Polygon([(91.0, 41.0), (91.0, 44.2), (93.5, 44.8), (97.0, 43.2), (97.0, 40.5), (93.5, 40.6)]))),
            "turfan": _in(xj, Polygon([(87.0, 41.8), (87.4, 43.5), (91.0, 43.5), (91.0, 41.6), (89.0, 41.4)])),
            "beiting": _in(xj, Polygon([(85.2, 43.8), (86.0, 44.5), (87.6, 45.0), (89.6, 45.0), (91.0, 44.5), (91.0, 43.5), (87.4, 43.5)])),
            "lopnor": _in(tlkit.union(xj, CHN("Gansu")), Polygon([(90.5, 38.6), (90.5, 41.7), (94.0, 41.2), (93.5, 39.4), (92.3, 38.7)])),
            "xining": _in(CHN("Qinghai", "Gansu"), Polygon([(100.9, 35.6), (100.9, 37.2), (102.0, 37.8), (103.6, 37.4), (104.0, 35.5), (103.9, 33.3), (102.6, 32.8), (101.5, 33.4), (101.1, 34.6)])),
            "lingwu": _in(tlkit.union(CHN("Ningxia"), CHN("Inner Mongol")), Polygon([(104.9, 37.1), (105.0, 38.0), (105.8, 39.3), (106.8, 39.9), (107.6, 39.0), (107.6, 37.1)])),
            "liaoxi": _in(CHN("Liaoning"), Polygon([(119.0, 40.2), (119.0, 42.0), (121.0, 42.1), (121.9, 41.6), (121.9, 40.6), (120.5, 39.8)])),
            "longyou": _in(CHN("Gansu", "Ningxia"), Polygon([(99, 32), (101.5, 36.0), (102.6, 37.0), (105.0, 37.0), (106.4, 36.8), (106.7, 35.4), (106.2, 34.6), (105.6, 33.6), (104.6, 32.0)]))}


@functools.cache
def tang(y):
    W, g = _west(), tlkit.polity(1444, y)
    if not 660 <= y <= 676:
        g = _cut(g, korea())
    if y > 676:  # (it had left what lay east of Liaodong)
        g = _cut(g, tlkit.box(125.2, 39.0, 136, 52))
    on = {"lingwu": y >= 623, "xining": 623 <= y < 763, "hami": 630 <= y < 781, "turfan": 640 <= y < 792, "beiting": 657 <= y < 790, "lopnor": 657 <= y < 670 or 692 <= y < 786, "liaoxi": 626 <= y < 696 or 717 <= y < 756}
    g = tlkit.union(g, *[W[k] for k, v in on.items() if v])
    if 780 <= y < 860:
        g = tlkit.union(g, _in(tlkit.polity(1444, 880), CHN("Sichuan", "Chongqing")))
    off = [W["xining"]] * (y >= 763) + [W["longyou"]] * (763 <= y < 849) + [_hexi()] * (786 <= y < 849) + [W["hami"]] * (781 <= y < 850) + [W["beiting"], tarim()] * (y >= 790) + [W["turfan"]] * (y >= 792)
    if 763 <= y < 790:  # (the west held out on its own, cut off)
        g, off = tlkit.union(g, _hexi_left(y), tarim()), off + [_cut(_hexi(), _hexi_left(y))]
    return _cut(g, *off) if off else g


@functools.cache
def tibet(y):
    W, g = _west(), tlkit.polity(1464, y)
    if y < 763:
        return _cut(g, W["xining"], W["longyou"], _hexi())
    g = _cut(tlkit.union(g, W["xining"], W["longyou"], _hexi()), CHN("Xinjiang"), W["lingwu"], _hexi_left(y), C("KGZ", "KAZ", "UZB", "TJK"))
    return tlkit.union(g, tarim(), W["hami"], W["lopnor"]) if y >= 790 else g


def lingwu():
    return _west()["lingwu"]


@functools.cache
def fengzhou():
    return _in(C("CHN"), Polygon([(107.6, 40.9), (109.3, 40.5), (110.4, 40.35), (111.1, 39.9), (111.5, 39.4), (113.2, 39.6), (113.6, 42.6), (107.6, 42.6)]))


@functools.cache
def ming(y):
    g = _cut(tlkit.polity(937, 1380 if y < 1375 else y), korea())
    if y < 1375:
        far = tlkit.admin1("CHN", ["Gansu", "Qinghai", "Inner Mongol", "Liaoning", "Jilin", "Heilongjiang", "Xinjiang", "Yunnan", "Ningxia", "Xizang", "Shaanxi", "Sichuan", "Chongqing", "Guizhou"], grow=0.1)
        return _cut(g, far, C("MNG", "RUS"))
    if not 1407 <= y <= 1427:
        g = _cut(g, C("VNM"))
    corridor = _in(CHN("Gansu"), tlkit.box(98.0, 32.5, 109, 41))
    late = ([CHN("Shaanxi")] if 1600 <= y < 1643.9 else []) + ([_in(C("CHN"), COAST_ROAD)] if y < 1642 else [])
    late.append(_in(C("CHN"), SHANHAIGUAN))
    return tlkit.union(g, CHN("Ningxia", "Shanxi"), xining(), corridor, *late)


@functools.cache
def manchu(y):
    return _cut(tlkit.polity(852, y), CHN("Ningxia", "Shaanxi"), SHANHAIGUAN, *([COAST_ROAD] if y < 1642 else []))


@functools.cache
def tarim():
    return _in(CHN("Xinjiang"), Polygon([(73, 36), (73, 41.0), (76.5, 41.0), (80, 42.2), (84, 42.6), (87.5, 42.7), (91, 42.9), (91, 35), (78, 34)]))


@functools.cache
def _arabia():
    """with a margin of sea, so that no strip of its coast is left"""
    return C(*ARABIA).buffer(0.25).difference(C("IRQ", "IRN", "JOR").buffer(0.02))


@functools.cache
def xia(y):
    g = _cut(tlkit.polity(1543, 1200 if y > 1205 else y), fengzhou())
    return tlkit.union(g, _hexi()) if y >= 1036 else g


@functools.cache
def free_rus(y):
    """The lands of Rus' that the Mongols never took: Novgorod (Tver, sacked in 1238, wasn't its own), Pskov, Polotsk and Minsk; and Smolensk, until it began to pay tribute"""
    novgorod = tlkit.union(_cut(tlkit.polity(1017, 1240), tlkit.box(35.0, 55.5, 38.0, 57.4)), _in(tlkit.polity(1017, 1180), tlkit.box(29.5, 55.8, 31.6, 57.0)))  # (with Velikiye Luki)
    return _cut(tlkit.union(novgorod, tlkit.polity(1138, 1290), tlkit.polity(1110, 1245), tlkit.polity(1101, 1245), *([tlkit.polity(1117, 1240)] if y < 1274 else [])), tlkit.polity(497, 1240))


@functools.cache
def rus(y):
    P = lambda n: tlkit.polity(n, 1238)
    nizhny = LineString([(42.4, 56.35), (43.9, 56.4)]).buffer(0.45)  # (Nizhny Novgorod, founded in 1221, and Gorodets)
    east = [P(1113), P(1114), nizhny, _in(tlkit.polity(1017, 1240), tlkit.box(35.0, 55.5, 38.0, 57.4))]
    return tlkit.union(*east, *([P(1086), P(1088), P(1095), P(1108), P(1123)] if y < 1362 else []), *([P(1117)] if 1274 <= y < 1362 else []))


@functools.cache
def mongol(y):
    if y in (1234, 1235):
        return _cut(tlkit.union(tlkit.polity(943, 1230), _in(tlkit.polity(943, 1245), tlkit.box(100, 25, 125, 50))), _arabia())
    g = _cut(tlkit.polity(943, y), _arabia())
    if 1211 <= y < 1227:
        g = tlkit.union(g, fengzhou())
    g = _cut(g, xia(y)) if y < 1227 else tlkit.union(g, _hexi())
    if 1227 <= y < 1233:  # (Manchuria and the land east of it as before: the Eastern Xia)
        east = tlkit.box(118, 38, 142, 56)
        g = tlkit.union(_cut(g, east), _in(tlkit.polity(943, 1225), east))
    elif y >= 1240:  # (Europe by the Golden Horde's shape of 1300)
        west = tlkit.union(tlkit.box(22.6, 45.9, 80, 72), tlkit.box(14, 41, 28.3, 46), *([tlkit.box(14, 45.5, 22.6, 55)] if int(y) != 1241 else []))
        g = _cut(tlkit.union(_cut(g, west), _in(tlkit.polity(486, 1300), west), rus(y)), free_rus(y), tlkit.polity(497, 1240))  # (nor Lithuania)
    return g
