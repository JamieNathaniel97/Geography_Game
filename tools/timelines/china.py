"""China, 1644–1999: the story (jobs/OVERNIGHT6.md T2, "China": the Qing conquest; Nerchinsk; Tibet, Xinjiang and the
greatest extent; the Opium Wars, the Taiping and the lands lost to Russia; Taiwan to Japan; the leases; the Boxers; the
1911 revolution; the warlords and the Nationalists; Manchukuo, the Long March and the war with Japan; the civil war; the
People's Republic and Taiwan; Hainan and Tibet; the famine; the Cultural Revolution; the reforms; Tiananmen; Hong Kong
and Macau).

Shapes: today's provinces (Natural Earth's 1:10m admin 1, cut to the world map's China) put together into the regions the
story needs: China proper (the Ming's and the Qing's eighteen provinces), Manchuria (with Rehe and the east of Inner
Mongolia, as Manchukuo had them), Inner Mongolia, Xinjiang (with the Ili valley a box of its own), Qinghai, Tibet
(Xizang), Hainan; Taiwan and Mongolia from the world map; Hong Kong (Hong Kong Island, Kowloon and the New Territories) and
Macau from Natural Earth's 1:10m districts; Tuva from Russia's provinces. The lands the Qing lost to Russia are
Cliopatria's Qing (CC BY 4.0) as it was in 1842 (in Russia: north of the Amur and east of the Ussuri, split along the
lower Amur) and in 1800 (in Kazakhstan and Kyrgyzstan: the land near Lake Balkhash). Moments drawn from Cliopatria too:
the Shun in 1644, the Taiping in 1853, the land Japan occupied in 1938 (as Japan's story draws it, timelines.japan),
Manchukuo (the same), the Communists' land in 1948 and the East Turkestan Republic in 1946. All approximate; each
moment's regions split China proper, Inner Mongolia or Xinjiang only while it lasts, so that each holder's land is drawn
once (two layers on top of each other mix their colours). What the source gets wrong is put right in tools/chinalands.py.

Disputed land follows the app's world map (de facto control): Aksai Chin is drawn with China, Arunachal Pradesh with
India. Taiwan's holder is "Taiwan (the Republic of China)" from 1949, with the app's dispute wording
(data/disputes.json); Tibet 1912–1951 is drawn as its own holder, worded as Wikipedia's "Tibet (1912–1951)" does
(self-governing, its independence recognised by no major power, claimed by China throughout).

Facts checked against Wikipedia, 2026-12-19 ("Transition from Ming to Qing": Beijing fell to Li Zicheng on 24 April 1644,
the Chongzhen Emperor hanged himself, Wu Sangui went over to the Qing, who entered Beijing on 6 June; "Southern Ming":
the Yongli emperor, sheltered in Burma, captured and executed by Wu Sangui in 1662; "Siege of Fort Zeelandia": the Dutch
surrendered on 1 February 1662; "Kingdom of Tungning": south-west Taiwan and Penghu, 1661–1683; "Treaty of Nerchinsk":
27 August 1689, the first formal treaty China signed with a Western power; "Chinese expedition to Tibet (1720)" and
"Tibet under Qing rule": the 7th Dalai Lama installed in 1720, a Qing garrison, ambans from 1727; "Dzungar genocide":
70–80% of the Dzungars, around 420,000 to 480,000 people, other estimates 600,000 to 800,000, killed by war and disease
in 1755–1758; "Treaty of Nanking", 29 August 1842; "Taiping Rebellion": estimates of the dead from 20–30 million to about
70 million; "Treaty of Aigun" (1858), "Convention of Peking" (October–November 1860; Kowloon, the Ussuri land);
"Treaty of Tarbagatai": 7 October 1864; "Yettishar" (1865–1877) and "Dungan Revolt (1862–1877)"; "Treaty of Saint
Petersburg (1881)": most of Ili returned, Russia left in March 1883; "Treaty of Shimonoseki", 17 April 1895;
"Convention for the Extension of Hong Kong Territory", 1 July 1898; "Boxer Rebellion": Beijing taken on 14 August 1900;
"1911 Revolution"; "Bogd Khanate of Mongolia": independent from December 1911, occupied by the Republic 1919–1921;
"Flag of Mongolia"; "Tibet (1912–1951)"; "Flag of Tibet" (1916); "Flag of the Republic of China": the national flag on
the mainland from 28 October 1928; "Northern Expedition"; "Mukden incident"; "Manchukuo"; "Long March": about 100,000
set out in October 1934, about 8,000 reached Yan'an in October 1935; "Nanjing Massacre": estimates from 40,000 to over
300,000 (as in Japan's story); "Sino-Soviet Treaty of Friendship and Alliance" and "Mongolian People's Republic" (the
vote of October 1945, recognised by China in January 1946); "Chinese Civil War"; "Proclamation of the People's Republic
of China", 1 October 1949; "Retreat of the government of the Republic of China to Taiwan", December 1949; "Hainan" (May
1950); "Battle of Chamdo" (October 1950) and "Seventeen Point Agreement" (23 May 1951); "1959 Tibetan uprising"; "Great
Chinese Famine": estimates from 3.5 to 55 million, most between 15 and 46 million; "Cultural Revolution": estimates of
the dead from hundreds of thousands to millions; "Reform and opening up"; "1989 Tiananmen Square protests and
massacre": estimates of the dead from several hundred to the low thousands; "Transfer of sovereignty over Hong Kong",
1 July 1997; "Transfer of sovereignty over Macau", 20 December 1999 (drawn from the start of 1999: the story's last
moment can't pass its last year).
"""
import functools

import shapely

import tlkit
import chinalands
from timelines import japan

P = functools.partial(tlkit.piece, clip="110")  # (the time machine's 1:110m land: enough for the mainland)
P50 = functools.partial(tlkit.piece, clip="50")  # (islands the 1:110m land draws coarsely)
PX = functools.partial(tlkit.piece, clip=False, tol=0.0015, nd=3, isl=1)  # (Hong Kong and Macau, shown close up)

TITLE = "China, 1644–1999"
KIND = "story"
MAP = "world"
GROUP = "country"
SUBJECTS = ["CHN"]
KINMEN = tlkit.box(118.0, 24.2, 118.6, 24.7)  # (islands off Fujian that stayed the Republic of China's; never ceded to Japan)
# Zhoushan fell to the People's Republic only in May 1950 (tools/storycoast.py would go by the nearest coast)
ISLANDS = {(121.8, 29.5, 123.3, 31.0): ["ming44", "proper", "qing53", "free38", "occ39", "occ44", "roc48", "roc49"], (118.0, 24.2, 118.6, 24.7): "kinmen",
           (119.8, 25.9, 120.6, 26.5): "kinmen"}
MIN, MAX = 1644, 1999
CREDIT = "Borders: Cliopatria (CC BY 4.0) and Natural Earth; approximate. Flags: Wikimedia Commons."
NOTE = "Borders are approximate."

GOLD, BLUE, RED, TEAL, ORANGE = "#d4a52e", "#4c7cc2", "#c0423a", "#3e9c8f", "#e07b39"
SLATE, PURPLE, BROWN, SAGE, GREEN, PLUM = "#7f93b5", "#8e5ea2", "#a8673c", "#8fa77a", "#6c9a4a", "#a65468"

HOLDERS = {
    "qing": {"n": "Qing dynasty", "col": GOLD, "flags": [(1862, "qing-1862"), (1889, "qing-1889")], "years": "1636–1912 (in Beijing from 1644)",
             "cap": "Beijing", "note": "A dynasty of the Manchus, a people of the north-east, who ruled China from Beijing for 268 years. It had no national flag until 1862."},
    "roc": {"n": "Republic of China", "col": BLUE, "flags": [(1912, "roc-1912"), (1928.82, "roc")], "years": "1912–1949 on the mainland",
            "cap": "Beijing, then Nanjing from 1928 (Chongqing in the war with Japan)",
            "note": "Rival warlords split the country from 1916 until the Nationalists (Kuomintang) reunited it in 1928. After losing the civil war to the Communists, its government moved to Taiwan in 1949."},
    "prc": {"n": "People's Republic of China", "col": RED, "flags": [(1949.75, "prc")], "years": "since 1949", "cap": "Beijing",
            "note": "Proclaimed by Mao Zedong, the Communist Party's leader, on 1 October 1949."},
    "taiwan": {"n": "Taiwan (the Republic of China)", "short": "Taiwan", "col": BLUE, "flags": [(1949.95, "roc")], "years": "since 1949", "cap": "Taipei",
               "note": "Governed separately since the Chinese Civil War ended in 1949; recognised by only about a dozen countries, but self-governing and democratic. The People's Republic of China claims it."},
    "ming": {"n": "Southern Ming", "col": TEAL, "years": "1644–1662", "cap": "Nanjing, then the courts of rival Ming princes",
             "note": "Princes of the Ming dynasty who fought on against the Qing from the south. The last, the Yongli emperor, fled to Burma, where he was captured; he was executed in 1662."},
    "shun": {"n": "Shun dynasty", "col": BROWN, "years": "1644–1645", "cap": "Xi'an",
             "note": "The rebel leader Li Zicheng proclaimed his Shun dynasty in 1644 and took Beijing in April. The Qing drove him out within weeks, and he died in 1645."},
    "tungning": {"n": "Kingdom of Tungning", "col": TEAL, "years": "1661–1683", "cap": "Tainan",
                 "note": "Set up by the Ming loyalist Koxinga (Zheng Chenggong), who drove the Dutch from Taiwan in 1662. It ruled the south-west of the island and the Penghu Islands until the Qing took them in 1683."},
    "khalkha": {"n": "Khalkha Mongols", "col": SAGE, "light": True, "years": "until 1691",
                "note": "The khans of the northern (Outer) Mongols. Attacked by the Dzungars in 1688, they submitted to the Qing Kangxi Emperor at Dolon Nor in 1691."},
    "qingtibet": {"n": "Tibet under the Qing", "short": "Tibet (Qing)", "col": GOLD, "light": True, "years": "1720–1912", "cap": "Lhasa",
                  "note": "From 1720 a Qing garrison, and from 1727 Qing officials (ambans), stayed in Lhasa, while Tibet's own government ran most of its affairs. How much power the Qing had there changed over time, and is still argued about."},
    "taiping": {"n": "Taiping Heavenly Kingdom", "short": "Taiping", "col": PURPLE, "years": "1851–1864", "cap": "Nanjing (renamed Tianjing)",
                "note": "A rebel state led by Hong Xiuquan, who said he was the younger brother of Jesus. The war against it was the deadliest civil war in history: estimates of the dead run from 20 million to about 70 million, from fighting, hunger and disease."},
    "revolt": {"n": "Rebel states in Xinjiang", "short": "Rebels", "col": GREEN, "years": "1864–1877", "cap": "Kashgar (Yaqub Beg's)",
               "note": "In 1864 revolts by Hui (Dungan) and Uyghur Muslims drove the Qing from Xinjiang. Yaqub Beg, a commander from Kokand, built a state, Yettishar, around Kashgar from 1865; a sultanate ruled the Ili valley until Russia occupied it in 1871. A Qing army under Zuo Zongtang retook Xinjiang in 1876–1877."},
    "mongolia": {"n": "Mongolia", "col": TEAL, "flags": [(1911.99, "mn-1911"), (1924.9, "mn-1924"), (1940.58, None), (1945.52, "mn-1945")],
                 "years": "independent from December 1911", "cap": "Urga (Ulaanbaatar)",
                 "note": "Declared independence from the Qing in December 1911, ruled by the Bogd Khan. Chinese troops occupied it from 1919 to 1921. With Soviet backing it became the Mongolian People's Republic in 1924; China recognised its independence in January 1946, after a vote."},
    "tibet": {"n": "Tibet", "col": PLUM, "flags": [(1916, "tibet")], "years": "1912–1951", "cap": "Lhasa",
              "note": "Governed by the 13th Dalai Lama's government after Chinese troops were expelled in 1912–1913, and run as an independent state; China claimed it throughout, and no major power recognised its independence."},
    "cpc": {"n": "Held by the Communists", "short": "Communists", "col": RED, "light": True, "years": "1927–1949",
            "note": "The Communist Party's armies, led by Mao Zedong. In 1948 they won Manchuria and much of the north in huge battles; by the end of 1949 they held the whole mainland."},
    "manchukuo": {"n": "Manchukuo", "col": GOLD, "flags": [(1932, "manchukuo")], "years": "1932–1945", "cap": "Hsinking (Changchun)",
                  "note": "A puppet state of Japan, run by its Kwantung Army, with Puyi, China's last emperor, as its figurehead. It took in Rehe in 1933."},
    "jcolony": {"n": "Japan's colonies", "short": "Japan", "col": ORANGE, "flags": [(1870, "jp-1870")], "years": "1895–1945",
                "note": "Taiwan (from 1895) and the Kwantung Leased Territory, around Port Arthur and Dalian (from 1905)."},
    "jocc": {"n": "Occupied by Japan", "short": "Occupied", "col": ORANGE, "light": True, "hatch": True, "flags": [(1937, "jp-army")], "years": "1937–1945",
             "note": "Japan ran much of occupied China through puppet governments, such as Wang Jingwei's in Nanjing (1940–1945). It occupied Hainan in 1939 and Hong Kong from December 1941.",
             "flagNote": "The Imperial Japanese Army's rising-sun flag is shown for historical accuracy."},
    "etr": {"n": "East Turkestan Republic", "short": "East Turkestan", "col": GREEN, "years": "1944–1949", "cap": "Ghulja (Yining)",
            "note": "A state set up with Soviet backing by rebels in three districts of northern Xinjiang (Ili, Tarbagatai and Altai). It became part of the People's Republic in 1949."},
    "russia": {"n": "Russian Empire", "col": SAGE, "light": True, "flags": [(1858, "ru-1858"), (1896, "ru")], "years": "land taken from the Qing, 1858–1898",
               "note": "Russia took the land north of the Amur (Treaty of Aigun, 1858), east of the Ussuri (Convention of Peking, 1860) and near Lake Balkhash (Treaty of Tarbagatai, 1864). It held the Ili valley from 1871 to 1883, and leased Port Arthur and Dalian from 1898 until Japan took them in 1905."},
    "rocc": {"n": "Occupied by Russia", "short": "Russian-occupied", "col": SAGE, "light": True, "hatch": True, "flags": [(1896, "ru")], "years": "1900–1905",
             "note": "Russia sent its army into Manchuria during the Boxer uprising in 1900, and stayed; its defeat by Japan in 1905 ended the occupation."},
    "socc": {"n": "Soviet forces", "col": SAGE, "light": True, "hatch": True, "flags": [(1945, "su-1936")], "years": "1945–1955",
             "note": "The Soviet army invaded Manchuria in August 1945 and left in May 1946, taking much of its industry. Soviet forces kept a naval base at Port Arthur until 1955."},
    "britain": {"n": "British Hong Kong", "short": "Hong Kong", "col": SLATE, "flags": [(1842, "uk")], "years": "1841–1997",
                "note": "Hong Kong Island was ceded to Britain in 1842 and the Kowloon peninsula in 1860; the New Territories were leased for 99 years in 1898. Japan occupied Hong Kong from December 1941 to August 1945."},
    "portugal": {"n": "Portuguese Macau", "short": "Macau", "col": GREEN, "flags": [(1830, "pt-1830"), (1911.46, "pt")], "years": "1557–1999",
                 "note": "Portuguese traders settled at Macau from 1557, paying rent to China; a treaty of 1887 recognised Portugal's rule there."},
}

# the moments' dates as fractions of a year (the time machine shows the whole year: a moment can fall within one)
BEIJING44, SHUN_END, CONQUEST, ZEELANDIA, PENGHU = 1644.43, 1645.4, 1662.45, 1662.08, 1683.7
DOLON_NOR, HAMI, LHASA, KOKONOR, TUVA, DZUNGARS = 1691.35, 1696.8, 1720.75, 1724.3, 1757.6, 1759.5
NANKING, TAIPING, AIGUN, KOWLOON, PEKING, TAIPING_END = 1842.66, 1853.2, 1858.4, 1860.81, 1860.87, 1864.55
XJ_REVOLT, TARBAGATAI, ILI_REVOLT, ILI_RUSSIA, XJ_BACK, ILI_BACK = 1864.5, 1864.77, 1866.2, 1871.5, 1877.95, 1883.2
SHIMONOSEKI, LEASES, NEW_TERRITORIES, BOXERS, PORTSMOUTH = 1895.3, 1898.22, 1898.5, 1900.75, 1905.68
REPUBLIC, MONGOLIA, MN_OCCUPIED, MN_FREE, MANCHUKUO = 1912.12, 1911.99, 1919.87, 1921.1, 1932.17
WAR, HAINAN_JP, HK_JP, HK_FREE, SURRENDER, SOVIET, TAIWAN45 = 1937.5, 1939.1, 1941.98, 1945.66, 1945.67, 1945.61, 1945.81
ETR, MN_RECOGNISED, SOVIET_OUT, CIVIL_WAR, XJ_PRC, QH_PRC = 1944.87, 1946.01, 1946.35, 1948.0, 1949.73, 1949.68
PRC, TAIWAN49, MAINLAND, HAINAN, TIBET51, PORT_ARTHUR = 1949.75, 1949.95, 1950.0, 1950.35, 1951.39, 1955.4
HONG_KONG, MACAU = 1997.5, 1999.0

PRD = (112.5, 21.4, 115.0, 23.4)  # the Pearl River Delta, shown close up (Hong Kong, Macau): its coast from the 1:50m land
CHINA_NAMES = ["Anhui", "Beijing", "Chongqing", "Fujian", "Gansu", "Guangdong", "Guangxi", "Guizhou", "Hebei", "Henan", "Hubei", "Hunan",
               "Jiangsu", "Jiangxi", "Ningxia", "Shaanxi", "Shandong", "Shanghai", "Shanxi", "Sichuan", "Tianjin", "Yunnan", "Zhejiang"]


@functools.cache
def foreign():
    """China's neighbours on the world map (provinces grown out to sea mustn't grow into them)."""
    return tlkit.union([tlkit.country(a) for a in ("RUS", "MNG", "KAZ", "KGZ", "TJK", "AFG", "PAK", "IND", "NPL", "BTN", "MMR", "LAO",
                                                   "VNM", "PRK", "TWN")])


def adm(*names):
    return tlkit.admin1("CHN", list(names)).difference(foreign())


@functools.cache
def lands():
    box, RUS = tlkit.box, tlkit.country("RUS")
    # Hong Kong and Macau: Natural Earth's 1:10m districts (Hong Kong Island is four of them; Kowloon, as ceded in 1860,
    # the peninsula south of Boundary Street)
    hk = tlkit.admin1("HKG", tlkit.admin1_names("HKG"), grow=0)
    island = tlkit.admin1("HKG", ["Central and Western", "Eastern", "Southern", "Wan Chai"], grow=0)
    kowloon = hk.intersection(box(114.14, 22.29, 114.19, 22.327)).difference(island.buffer(0.001))
    mo = tlkit.admin1("MAC", ["Macau"], grow=0)
    kwantung = japan.lands()["kwantung"]
    mk = japan.manchukuo()
    mk = max(getattr(mk, "geoms", [mk]), key=lambda g: g.area)  # (Cliopatria's crumbs in Shandong and by Tianjin left out)
    manchuria = tlkit.union(adm("Liaoning", "Jilin", "Heilongjiang"), mk).difference(kwantung.buffer(0.01))
    proper = adm(*CHINA_NAMES).difference(manchuria).difference(tlkit.union(hk, mo).buffer(0.003))
    xj = adm("Xinjiang")
    # the Ili valley, around Ghulja (Yining): between the Borohoro range to the north and the Tian Shan to the south, up to
    # the Künes and Tekes rivers' sources (a hand-drawn line along the ridges)
    ili = xj.intersection(shapely.Polygon([(79.8, 45.1), (81.0, 44.75), (82.0, 44.5), (83.0, 44.15), (84.0, 43.85), (84.9, 43.55), (84.7, 43.05),
                                           (83.6, 42.8), (82.5, 42.55), (81.2, 42.3), (79.8, 42.2)]))
    tuva = tlkit.admin1("RUS", ["Tuva"]).intersection(RUS)
    # the land the Qing lost to Russia: Cliopatria's Qing in 1842 (in Russia) and in 1800 (Kazakhstan and Kyrgyzstan)
    outer = tlkit.polity(1155, 1842).intersection(tlkit.admin1("RUS", ["Amur", "Yevrey", "Khabarovsk", "Primor'ye"]).intersection(RUS))
    # (the Ussuri land: east of the Ussuri and south-east of the lower Amur, from Khabarovsk to the sea)
    ussuri_side = shapely.Polygon(_lower_amur() + [(142.0, 53.05), (143.0, 53.0), (143.0, 42.0), (130.0, 42.0), (130.0, 44.5), (134.6, 47.4)])
    ussuri = outer.intersection(ussuri_side.union(tlkit.admin1("RUS", ["Primor'ye"])))
    q1800 = tlkit.polity(1155, 1800)
    balkhash = q1800.intersection(tlkit.union(tlkit.country("KAZ"), tlkit.country("KGZ")))
    tibet = adm("Xizang")
    xining, hami = tlkit.polygonal(chinalands.xining().difference(proper)), chinalands.hami()  # (the Ming's to the end; the Qing's from 1696, long before the rest of Xinjiang)
    # (bits of the world map's China that Natural Earth's provinces leave out, on Tibet's border with India: Tibet's)
    rest = tlkit.country("CHN").difference(tlkit.union(proper, manchuria, kwantung, adm("Inner Mongol"), adm("Hainan"), tibet, adm("Qinghai"), xj, hk, mo).buffer(0.005))
    tibet = tlkit.union(tibet, rest.intersection(box(78.0, 26.0, 100.0, 37.0)))
    return {
        "proper": proper, "manchuria": manchuria, "kwantung": kwantung, "innermongolia": adm("Inner Mongol").difference(manchuria),
        "hainan": adm("Hainan"), "taiwan": tlkit.country("TWN").difference(KINMEN), "kinmen": tlkit.country("TWN").intersection(KINMEN), "tibet": tibet, "xining": xining, "qinghai": adm("Qinghai").difference(xining.buffer(0.005)),
        "xinjiang": xj.difference(tlkit.union(ili, hami).buffer(0.005)), "hami": hami, "ili": ili, "mongolia": tlkit.country("MNG"), "tuva": tuva,
        "amur": outer.difference(ussuri.buffer(0.005)), "ussuri": ussuri, "balkhash": balkhash,
        "hk-island": island, "kowloon": kowloon, "newterr": hk.difference(tlkit.union(island, kowloon).buffer(0.002)),
        "macau": mo,
    }


def _lower_amur():
    """The Amur from Khabarovsk to its mouth (Natural Earth's rivers), west to east."""
    import geopandas as gpd
    shp = next((tlkit.ROOT / "tools" / "downloads" / "features" / "ne_10m_rivers_lake_centerlines").glob("*.shp"))
    r = gpd.read_file(shp)
    line = shapely.line_merge(shapely.unary_union(list(r[r["name"] == "Amur"].geometry)).intersection(tlkit.box(134.9, 48.3, 142.0, 53.6)))
    cs = list(line.coords) if line.geom_type == "LineString" else None
    if cs is None:  # (two pieces that meet: join them end to start)
        a, b = sorted(line.geoms, key=lambda l: min(x for x, y in l.coords))
        ca, cb = list(a.coords), list(b.coords)
        if ca[0][0] > ca[-1][0]:
            ca.reverse()
        if abs(cb[0][1] - ca[-1][1]) + abs(cb[0][0] - ca[-1][0]) > abs(cb[-1][1] - ca[-1][1]) + abs(cb[-1][0] - ca[-1][0]):
            cb.reverse()
        cs = ca + cb[1:]
    if cs[0][0] > cs[-1][0]:
        cs.reverse()
    return [(round(x, 3), round(y, 3)) for x, y in cs]


def prd_coast(g, tol=0.03):
    """A shape cut to the time machine's 1:110m land, but around the Pearl River Delta, which the 1:110m land fills in,
    to the provinces' own 1:10m coast, as the map draws the land there close up (the moments there are)."""
    b = tlkit.box(*PRD)
    far = tlkit.polygonal(g.difference(b).intersection(tlkit.land110())).simplify(tol, preserve_topology=True)
    coast = tlkit.admin1("CHN", ["Guangdong"], grow=0)
    near = tlkit.polygonal(g.intersection(b).intersection(coast)).simplify(0.002, preserve_topology=True)
    return tlkit.union(far, near)


@functools.cache
def moments():
    """The regions of China proper, Inner Mongolia and Xinjiang as one moment split them (each for that moment only)."""
    L = lands()
    proper, im = L["proper"], L["innermongolia"]
    bj = adm("Beijing", "Tianjin", "Hebei").intersection(proper)
    shun = tlkit.polity(1320, 1644).intersection(proper).difference(bj.buffer(0.005))
    taiping = tlkit.polity(1439, 1853).intersection(proper)
    occ, occ39, occ44 = (tlkit.polygonal(japan.front(y).intersection(tlkit.union(proper, im))) for y in (1937.95, 1941.4, 1944.9))
    c48 = tlkit.polity(208, 1948)
    cpc48 = c48.intersection(tlkit.union(proper, im))
    xj_all = tlkit.union(L["xinjiang"], L["ili"])
    etr = tlkit.polity(355, 1946).intersection(xj_all)
    roc49 = adm("Guangdong", "Guangxi", "Guizhou", "Yunnan", "Sichuan", "Chongqing").intersection(proper)
    gap = lambda a, b: a.difference(b.buffer(0.005))
    return {
        "bj44": bj, "shun44": shun, "ming44": gap(gap(proper, bj), shun),
        "taiping": taiping, "qing53": gap(proper, taiping),
        "occ38": occ, "free38": gap(proper, occ), "im38": gap(im, tlkit.union(occ, occ39, occ44)),
        "occ39": occ39, "free39": gap(proper, occ39), "occ44": occ44, "free44": gap(proper, occ44),
        "cpc48": cpc48, "roc48": gap(proper, c48), "im48": gap(im, c48),
        "etr": etr, "xj45": gap(xj_all, etr),
        "roc49": roc49, "prc49": gap(proper, roc49),
    }


def pieces():
    L, M = lands(), moments()
    # (before it was ceded or leased, each bit of Hong Kong and Macau held as China proper was: the Ming's until 1662)
    south = lambda until: [(MIN, CONQUEST, "ming"), (CONQUEST, until, "qing")]
    hk_after = [(HK_JP, HK_FREE, "jocc"), (HK_FREE, HONG_KONG, "britain"), (HONG_KONG, None, "prc")]
    return [
        # China proper: one piece between the moments that split it
        tlkit.piece("proper", "China proper", prd_coast(L["proper"]),
                    [(CONQUEST, TAIPING, "qing"), (TAIPING_END, REPUBLIC, "qing"), (REPUBLIC, WAR, "roc"), (SURRENDER, CIVIL_WAR, "roc"), (MAINLAND, None, "prc")],
                    clip=False, tol=0),
        P("bj44", "Beijing and the north", M["bj44"], [(MIN, CONQUEST, "qing")], tol=0.03),
        P("shun44", "The north-west", M["shun44"], [(MIN, SHUN_END, "shun"), (SHUN_END, CONQUEST, "qing")], tol=0.03),
        P("ming44", "The south and west", M["ming44"], [(MIN, CONQUEST, "ming")], tol=0.03),
        P("taiping", "The lower Yangtze", M["taiping"], [(TAIPING, TAIPING_END, "taiping")], tol=0.03),
        P("qing53", "China proper", M["qing53"], [(TAIPING, TAIPING_END, "qing")], tol=0.03),
        # (from October 1938 with Wuhan and Guangzhou; in 1944 Japan won the railways from the Yellow River to Vietnam)
        *[p for y, a, b in (("38", WAR, 1938.82), ("39", 1938.82, 1944.5), ("44", 1944.5, SURRENDER))
          for p in (P("occ" + y, "Occupied China", M["occ" + y], [(a, b, "jocc")], tol=0.03), P("free" + y, "Unoccupied China", M["free" + y], [(a, b, "roc")], tol=0.03))],
        P("im38", "Inner Mongolia", M["im38"], [(WAR, SURRENDER, "roc")], tol=0.03),
        P("cpc48", "Communist-held China", M["cpc48"], [(CIVIL_WAR, PRC, "cpc")], tol=0.03),
        P("roc48", "Nationalist-held China", M["roc48"], [(CIVIL_WAR, PRC, "roc")], tol=0.03),
        P("im48", "Inner Mongolia", M["im48"], [(CIVIL_WAR, PRC, "roc")], tol=0.03),
        P("roc49", "The south and south-west", M["roc49"], [(PRC, MAINLAND, "roc")], tol=0.03),
        P("prc49", "China proper", M["prc49"], [(PRC, MAINLAND, "prc")], tol=0.03),
        # the regions around it
        P("manchuria", "Manchuria", L["manchuria"],
          [(MIN, BOXERS, "qing"), (BOXERS, PORTSMOUTH, "rocc"), (PORTSMOUTH, REPUBLIC, "qing"), (REPUBLIC, MANCHUKUO, "roc"), (MANCHUKUO, SOVIET, "manchukuo"),
           (SOVIET, SOVIET_OUT, "socc"), (SOVIET_OUT, CIVIL_WAR, "roc"), (CIVIL_WAR, PRC, "cpc"), (PRC, None, "prc")], tol=0.03),
        P50("kwantung", "Port Arthur and Dalian (the Kwantung peninsula)", L["kwantung"],
            [(MIN, LEASES, "qing"), (LEASES, PORTSMOUTH, "russia"), (PORTSMOUTH, SOVIET, "jcolony"), (SOVIET, PORT_ARTHUR, "socc"), (PORT_ARTHUR, None, "prc")], tol=0.01),
        P("innermongolia", "Inner Mongolia", L["innermongolia"],
          [(MIN, REPUBLIC, "qing"), (REPUBLIC, WAR, "roc"), (SURRENDER, CIVIL_WAR, "roc"), (PRC, None, "prc")], tol=0.03),
        P("mongolia", "Mongolia (Outer Mongolia)", L["mongolia"],
          [(MIN, DOLON_NOR, "khalkha"), (DOLON_NOR, MONGOLIA, "qing"), (MONGOLIA, MN_OCCUPIED, "mongolia"), (MN_OCCUPIED, MN_FREE, "roc"),
           (MN_FREE, MN_RECOGNISED, "mongolia")], tol=0.03),
        P("tuva", "Tuva (Tannu Uriankhai)", L["tuva"], [(TUVA, MONGOLIA, "qing")], tol=0.03),
        P("amur", "The land north of the Amur", L["amur"], [(MIN, AIGUN, "qing"), (AIGUN, REPUBLIC, "russia")], tol=0.03),
        P("ussuri", "The land east of the Ussuri, with Vladivostok", L["ussuri"], [(MIN, PEKING, "qing"), (PEKING, REPUBLIC, "russia")], tol=0.03),
        P("balkhash", "The land south and east of Lake Balkhash", L["balkhash"], [(DZUNGARS, TARBAGATAI, "qing"), (TARBAGATAI, REPUBLIC, "russia")], tol=0.03,
          from_="Kazakh and Kyrgyz grazing lands, held loosely by the Qing after 1759; Russia moved in during the 1850s."),
        P("xinjiang", "Xinjiang", L["xinjiang"],
          [(DZUNGARS, XJ_REVOLT, "qing"), (XJ_REVOLT, XJ_BACK, "revolt"), (XJ_BACK, REPUBLIC, "qing"), (REPUBLIC, ETR, "roc"), (XJ_PRC, None, "prc")], tol=0.03,
          from_="The Dzungar Khanate in the north (Dzungaria); oasis towns in the south (the Tarim Basin), under Dzungar control from 1680."),
        P("ili", "The Ili valley", L["ili"],
          [(DZUNGARS, ILI_REVOLT, "qing"), (ILI_REVOLT, ILI_RUSSIA, "revolt"), (ILI_RUSSIA, ILI_BACK, "russia"), (ILI_BACK, REPUBLIC, "qing"), (REPUBLIC, ETR, "roc"),
           (XJ_PRC, None, "prc")], tol=0.02),
        P("etr", "Ili, Tarbagatai and Altai", M["etr"], [(ETR, XJ_PRC, "etr")], tol=0.03),
        P("xj45", "Xinjiang", M["xj45"], [(ETR, XJ_PRC, "roc")], tol=0.03),
        P("xining", "Xining", L["xining"], [(MIN, SHUN_END, "ming"), (SHUN_END, REPUBLIC, "qing"), (REPUBLIC, QH_PRC, "roc"), (QH_PRC, None, "prc")], tol=0.03),
        P("hami", "Hami", L["hami"], [(HAMI, REPUBLIC, "qing"), (REPUBLIC, XJ_PRC, "roc"), (XJ_PRC, None, "prc")], tol=0.03),
        P("qinghai", "Qinghai (Kokonor)", L["qinghai"], [(KOKONOR, REPUBLIC, "qing"), (REPUBLIC, QH_PRC, "roc"), (QH_PRC, None, "prc")], tol=0.03,
          from_="Kokonor, ruled by Khoshut Mongol princes."),
        P("tibet", "Tibet", L["tibet"], [(LHASA, REPUBLIC, "qingtibet"), (REPUBLIC, TIBET51, "tibet"), (TIBET51, None, "prc")], tol=0.03,
          from_="Ruled by the Dalai Lama's government, with Khoshut Mongol kings until 1717, when the Dzungars invaded."),
        P50("hainan", "Hainan", L["hainan"],
            [(MIN, CONQUEST, "ming"), (CONQUEST, REPUBLIC, "qing"), (REPUBLIC, HAINAN_JP, "roc"), (HAINAN_JP, SURRENDER, "jocc"), (SURRENDER, HAINAN, "roc"),
             (HAINAN, None, "prc")], tol=0.015),
        P50("taiwan", "Taiwan", L["taiwan"],
            [(ZEELANDIA, PENGHU, "tungning"), (PENGHU, SHIMONOSEKI, "qing"), (SHIMONOSEKI, TAIWAN45, "jcolony"), (TAIWAN45, TAIWAN49, "roc"),
             (TAIWAN49, None, "taiwan")], tol=0.015,
            from_="Dutch and, for a time, Spanish trading forts on the coast, and the lands of Taiwan's indigenous peoples."),
        PX("kinmen", "Kinmen (Quemoy) and Matsu", L["kinmen"],
           [(MIN, CONQUEST, "ming"), (CONQUEST, REPUBLIC, "qing"), (REPUBLIC, 1937.82, "roc"), (1937.82, SURRENDER, "jocc"), (SURRENDER, TAIWAN49, "roc"),
            (TAIWAN49, None, "taiwan")]),
        PX("hk-island", "Hong Kong Island", L["hk-island"], south(NANKING) + [(NANKING, HK_JP, "britain")] + hk_after),
        PX("kowloon", "Kowloon", L["kowloon"], south(KOWLOON) + [(KOWLOON, HK_JP, "britain")] + hk_after),
        PX("newterr", "The New Territories", L["newterr"], south(NEW_TERRITORIES) + [(NEW_TERRITORIES, HK_JP, "britain")] + hk_after),
        PX("macau", "Macau", L["macau"], [(MIN, MACAU, "portugal"), (MACAU, None, "prc")]),
    ]


# the cameras: tlkit.view fits a box (w, s, e, n) above the caption
V = tlkit.view
V_CHINA = V(73.0, 17.0, 135.0, 54.0)  # today's China, with Mongolia
V_EAST = V(97.0, 18.0, 135.0, 50.0)  # China proper and Manchuria
V_PRD = V(113.0, 21.85, 114.55, 22.85, pad=1.5)  # the Pearl River Delta: Hong Kong and Macau
S = lambda y, t, v, m=(), **k: {"y": y, "t": t, "v": list(v), "m": [list(x) for x in m], **k}
BEIJING, NANJING, LHASA_XY, TAIPEI = (116.40, 39.90), (118.80, 32.06), (91.14, 29.65), (121.56, 25.04)
STOPS = [
    S(1644.45, "Rebels take Beijing and the last Ming emperor hangs himself. A Ming general lets the Manchu Qing army through the Great Wall, and the Qing seize the city.",
      V_EAST, [("wall", 119.75, 40.0, "Shanhai Pass"), ("capital", *BEIJING, ""), ("label", 116.4, 38.6, "Beijing")]),
    S(CONQUEST, "The Qing have conquered the Ming's lands: the last Ming emperor, who had fled to Burma, is captured and executed. On Taiwan, the Ming loyalist Koxinga drives out the Dutch.",
      V(96.0, 18.0, 125.0, 34.0), [("battle", 120.16, 23.0, "Fort Zeelandia")]),
    S(PENGHU, "The Qing navy defeats Tungning's fleet off the Penghu Islands, and Taiwan comes under Qing rule.",
      V(115.5, 21.0, 124.0, 27.0), [("battle", 119.57, 23.57, "Penghu")]),
    S(DOLON_NOR, "The Treaty of Nerchinsk (1689), China's first with a Western power, fixes the border with Russia. In 1691 the Khalkha Mongols, attacked by the Dzungars, submit to the Qing.",
      V(96.0, 38.0, 140.0, 57.0), [("treaty", 116.52, 51.98, "Nerchinsk"), ("city", 116.18, 42.20, "Dolon Nor")]),
    S(LHASA, "Qing armies drive the Dzungars out of Tibet and install a new Dalai Lama in Lhasa. A Qing garrison, and from 1727 Qing officials, stay there.",
      V(76.0, 25.0, 106.0, 40.0), [("city", *LHASA_XY, "Lhasa")]),
    S(DZUNGARS, "The Qing crush the Dzungar Khanate and conquer Xinjiang: an estimated 420,000 to 800,000 Dzungars die from war and disease. The Qing empire is at its largest.",
      V(66.0, 17.0, 142.0, 56.0), [("label", 86.0, 45.3, "Dzungaria"), ("city", 75.99, 39.47, "Kashgar")]),
    S(NANKING, "Britain wins the First Opium War, which began when China tried to stamp out the opium trade. China cedes Hong Kong Island and opens five ports to foreign trade.",
      V_PRD, [("label", 114.19, 22.15, "Hong Kong Island"), ("city", 113.26, 23.13, "Canton")]),
    S(TAIPING, "The Taiping, rebels whose leader says he is Jesus's younger brother, take Nanjing. Their war with the Qing kills an estimated 20 to 70 million people.",
      V(104.0, 22.0, 125.0, 37.0), [("capital", *NANJING, "Nanjing")]),
    S(1860.88, "British and French troops take Beijing and burn the emperor's Summer Palace. Russia takes the land north of the Amur (1858) and east of the Ussuri (1860), and Britain gets Kowloon.",
      V(106.0, 32.0, 145.0, 56.0), [("battle", 116.30, 40.01, "Summer Palace"), ("city", 131.89, 43.12, "Vladivostok")]),
    S(TARBAGATAI, "Qing armies retake Nanjing and crush the Taiping. In the west, revolts by Hui and Uyghur Muslims drive the Qing from Xinjiang, and Russia gains land near Lake Balkhash.",
      V(68.0, 24.0, 125.0, 52.0), [("battle", *NANJING, "Nanjing"), ("treaty", 82.98, 46.75, "Tarbagatai")]),
    S(1884.85, "Under Zuo Zongtang, the Qing retake Xinjiang (1877) and make it a province. Russia, which occupied the Ili valley in 1871, hands most of it back.",
      V(70.0, 33.0, 100.0, 50.0), [("city", 87.62, 43.83, "Urumqi"), ("city", 81.32, 43.92, "Ghulja")]),
    S(SHIMONOSEKI, "Japan defeats China in the First Sino-Japanese War and takes Taiwan; China accepts Korea's independence.",
      V(114.0, 20.0, 135.0, 42.0), [("battle", 122.12, 37.50, "Weihaiwei"), ("treaty", 130.94, 33.96, "Shimonoseki")]),
    S(NEW_TERRITORIES, "The powers scramble for leases on China's coast: Germany takes Qingdao, Russia Port Arthur, Britain Weihaiwei and Hong Kong's New Territories, and France Guangzhouwan.",
      V(106.0, 19.0, 126.0, 41.0), [("flag", 119.9, 35.7, "de-bwr"), ("flag", 121.7, 39.6, "ru"), ("flag", 122.4, 37.3, "uk"), ("flag", 114.17, 22.45, "uk"),
                                    ("flag", 110.36, 21.20, "fr")]),
    S(BOXERS, "The Boxers rise against foreigners and Christians and besiege Beijing's foreign legations. An eight-nation army takes the city, and Russia occupies Manchuria.",
      V(105.0, 30.0, 135.0, 54.0), [("battle", *BEIJING, "Beijing")]),
    S(REPUBLIC, "The 1911 revolution ends more than 2,000 years of rule by emperors: the boy emperor Puyi abdicates and China becomes a republic. Mongolia and Tibet break away.",
      V_CHINA, [("star", 114.31, 30.55, "Wuchang, 1911")]),
    S(1928.9, "After years of fighting between warlords, the Nationalists (Kuomintang) under Chiang Kai-shek reunite China, with Nanjing as its capital.",
      V_EAST, [("capital", *NANJING, "Nanjing")]),
    S(MANCHUKUO, "Japan's army seizes Manchuria and sets up a puppet state, Manchukuo, with Puyi, the last emperor, as its figurehead.",
      V(112.0, 36.0, 136.0, 54.0), [("battle", 123.43, 41.80, "Mukden"), ("capital", 125.32, 43.88, "Hsinking")]),
    S(1934.8, "Driven from their base in Jiangxi, about 100,000 Communist troops set out on the Long March. A year later, about 8,000 reach Yan'an, in the north.",
      V(100.0, 22.0, 120.0, 40.0), [("star", 116.03, 25.88, "Ruijin"), ("star", 109.49, 36.59, "Yan'an")]),
    S(1937.95, "Japan invades the rest of China. In Nanjing, its troops massacre civilians and prisoners: estimates of the dead run from 40,000 to over 300,000.",
      V(100.0, 20.0, 130.0, 46.0), [("label", *NANJING, "Nanjing"), ("capital", 106.55, 29.56, "Chongqing")]),
    S(TAIWAN45, "Japan surrenders, and Taiwan is handed to the Republic of China. Soviet troops hold Manchuria until 1946, and China accepts Mongolia's independence after a vote.",
      V_CHINA, [("whiteflag", *NANJING, "Nanjing, 9 Sep 1945"), ("city", *TAIPEI, "Taipei")]),
    S(1948.9, "In the civil war, the Communists under Mao Zedong win Manchuria and much of the north in huge battles.",
      V(100.0, 24.0, 135.0, 52.0), [("battle", 121.13, 41.10, "Jinzhou"), ("battle", 117.18, 34.26, "Xuzhou")]),
    S(PRC, "Mao Zedong proclaims the People's Republic of China in Beijing. By December, the Nationalist government has retreated to Taiwan.",
      V(95.0, 17.0, 128.0, 47.0), [("capital", *BEIJING, "Beijing"), ("capital", *TAIPEI, "Taipei")]),
    S(TIBET51, "The People's Liberation Army takes Hainan (1950) and defeats Tibet's army at Chamdo. In 1951 Tibet's delegates sign an agreement accepting Chinese rule.",
      V(84.0, 15.0, 116.0, 38.0), [("battle", 97.17, 31.14, "Chamdo"), ("city", *LHASA_XY, "Lhasa")]),
    S(1959.25, "An uprising in Tibet is crushed and the Dalai Lama flees to India. The Great Leap Forward brings famine: most estimates of the dead run from 15 to 46 million.",
      V_CHINA, [("city", *LHASA_XY, "Lhasa"), ("capital", *BEIJING, "Beijing")]),
    S(1966.4, "Mao launches the Cultural Revolution, a decade of upheaval: estimates of the dead range from hundreds of thousands to millions.",
      V_EAST, [("capital", *BEIJING, "Beijing")]),
    S(1978.95, "Deng Xiaoping's reforms begin to open China's economy to the world, starting with special economic zones such as Shenzhen (1980).",
      V(104.0, 18.0, 126.0, 42.0), [("star", 114.06, 22.54, "Shenzhen")]),
    S(1989.43, "Troops crush the pro-democracy protests centred on Beijing's Tiananmen Square. Estimates of the dead range from several hundred to the low thousands.",
      V(110.0, 34.0, 124.0, 44.0), [("label", 116.39, 39.90, "Tiananmen Square")]),
    S(HONG_KONG, "Britain hands Hong Kong back to China, which promises to keep its way of life for 50 years: \"one country, two systems\".",
      V_PRD, [("label", 114.17, 22.40, "Hong Kong")]),
    S(MACAU, "Portugal hands Macau back to China, under the same \"one country, two systems\" rule.",
      V_PRD, [("label", 113.55, 22.155, "Macau")]),
]
