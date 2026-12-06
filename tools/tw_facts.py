"""Taiwan's 22 local divisions (Taiwan_plan.md): the config for tools/build_country.py and the Learning card facts. The 6
special municipalities, 13 counties and 3 provincial cities, as Taiwan governs them (the app already draws Taiwan as a
country with its "China and Taiwan" dispute card, kept neutral, and grey on China's map). Kinmen and Lienchiang (Matsu),
just off China's coast, have ovals at their real places inside a window that shows the Fujian coast (decided 2026-12-04);
Penghu has an island oval. The Pratas and Spratly islands Taiwan holds: left off, a line on Kaohsiung's card.
Card fact fields: see tools/at_facts.py; Taiwan's own three: market (night market or snack), indigenous (indigenous people),
mountain (mountain, gorge or island). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/tw/wiki/); facts not found are left out.
Shapes: geoBoundaries TWN ADM1 (OpenStreetMap-derived, ODbL: credited).
Names: English with Wade-Giles and Hanyu Pinyin spellings (Taichung / Taizhong, Keelung / Jilong...); Traditional Chinese on
the cards in its own font (fonts/gq-chinese-tc.woff, from Noto Sans TC: the shared Chinese subset draws mainland forms).
Populations: the household registers, April 2026 (Changhua's May; via Wikidata); they add up to 23,261,591, 953 short of
the national register's total for April (TOTAL_TOL). Areas: the divisions' table in "List of administrative divisions of
Taiwan". No games 5 and 6 (20 of the 22 flags on Commons: Hsinchu City's and Lienchiang's missing).
"""

A3, A2 = "TWN", "TW"
WINDOW = (116.0, 20.5, 124.5, 27.5)   # Taiwan, Penghu, Kinmen and Matsu with the Fujian coast, with room for a tall phone screen
DETAIL = (118.1, 21.8, 122.1, 26.4)   # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Household registers, April 2026 (via Wikidata)", "2026", 23262544
TOTAL_TOL = 953
FLAGS = "flags"
SHAPES = dict(file="geoboundaries/TWN_ADM1.geojson", name="shapeISO", groups={c: [f"TW-{c}"] for c in
              ["NWT", "TPE", "TAO", "TXG", "TNN", "KHH", "ILA", "HSQ", "MIA", "CHA", "NAN", "YUN", "CYQ", "PIF", "TTT", "HUA", "PEN", "KEE", "HSZ", "CYI", "KIN", "LIE"]})
ISLES = [("KIN", (118.35, 24.45), 0.28, 0.2), ("LIE", (120.2, 26.2), 0.4, 0.3), ("PEN", (119.58, 23.55), 0.3, 0.32)]
CAP_LL = {"Banqiao": [121.459, 25.014], "Taipei": [121.565, 25.033], "Taoyuan": [121.301, 24.993], "Taichung": [120.647, 24.162], "Tainan": [120.213, 22.999],
          "Kaohsiung": [120.301, 22.627], "Yilan": [121.753, 24.757], "Zhubei": [121.004, 24.839], "Miaoli": [120.821, 24.560], "Changhua": [120.542, 24.081],
          "Nantou": [120.684, 23.916], "Douliu": [120.544, 23.709], "Taibao": [120.333, 23.459], "Pingtung": [120.488, 22.674], "Taitung": [121.144, 22.756],
          "Hualien": [121.601, 23.977], "Magong": [119.567, 23.567], "Keelung": [121.742, 25.128], "Hsinchu": [120.969, 24.804], "Chiayi": [120.449, 23.480],
          "Jincheng": [118.317, 24.433], "Nangan": [119.933, 26.150]}

_ZH = {"NWT": "新北市", "TPE": "臺北市", "TAO": "桃園市", "TXG": "臺中市", "TNN": "臺南市", "KHH": "高雄市", "ILA": "宜蘭縣", "HSQ": "新竹縣", "MIA": "苗栗縣", "CHA": "彰化縣",
       "NAN": "南投縣", "YUN": "雲林縣", "CYQ": "嘉義縣", "PIF": "屏東縣", "TTT": "臺東縣", "HUA": "花蓮縣", "PEN": "澎湖縣", "KEE": "基隆市", "HSZ": "新竹市", "CYI": "嘉義市",
       "KIN": "金門縣", "LIE": "連江縣"}
SM, CO, PC = "Special municipality", "County", "Provincial city"


def P(name, kind, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, kind=kind, **kw)


PARTS = {
    "TPE": P("Taipei", SM, "Taipei", 2429429, 272, "Taipei City", "Taibei", capAlt=["Taibei"]),
    "NWT": P("New Taipei", SM, "Banqiao", 4041149, 2053, "New Taipei City", "Xinbei", capAlt=["Banqiao District", "Panchiao"]),
    "TAO": P("Taoyuan", SM, "Taoyuan", 2356795, 1221, "Taoyuan City"),
    "TXG": P("Taichung", SM, "Taichung", 2868452, 2215, "Taichung City", "Taizhong", capAlt=["Xitun District"]),
    "TNN": P("Tainan", SM, "Tainan", 1849762, 2192, "Tainan City"),
    "KHH": P("Kaohsiung", SM, "Kaohsiung", 2713032, 2952, "Kaohsiung City", "Gaoxiong"),
    "KEE": P("Keelung", PC, "Keelung", 359102, 133, "Keelung City", "Jilong"),
    "HSZ": P("Hsinchu City", PC, "Hsinchu", 455871, 104, "Xinzhu City", notTypo=["Hsinchu County"]),
    "CYI": P("Chiayi City", PC, "Chiayi", 261626, 60, "Jiayi City", notTypo=["Chiayi County"]),
    "HSQ": P("Hsinchu County", CO, "Zhubei", 597286, 1428, "Xinzhu County", capAlt=["Jhubei"], notTypo=["Hsinchu City"]),
    "MIA": P("Miaoli County", CO, "Miaoli", 530213, 1820, "Miaoli"),
    "CHA": P("Changhua County", CO, "Changhua", 1204630, 1074, "Changhua", "Zhanghua", popYear="2026 (May)"),
    "NAN": P("Nantou County", CO, "Nantou", 467424, 4106, "Nantou"),
    "YUN": P("Yunlin County", CO, "Douliu", 648459, 1291, "Yunlin", capAlt=["Douliou"]),
    "CYQ": P("Chiayi County", CO, "Taibao", 471253, 1904, "Jiayi County", notTypo=["Chiayi City"]),
    "PIF": P("Pingtung County", CO, "Pingtung", 780101, 2776, "Pingtung"),
    "ILA": P("Yilan County", CO, "Yilan", 448763, 2144, "Yilan", "Ilan"),
    "HUA": P("Hualien County", CO, "Hualien", 311615, 4629, "Hualien"),
    "TTT": P("Taitung County", CO, "Taitung", 208068, 3515, "Taitung"),
    "PEN": P("Penghu County", CO, "Magong", 106662, 127, "Penghu", "Pescadores", capAlt=["Makung"]),
    "KIN": P("Kinmen County", CO, "Jincheng", 138253, 152, "Kinmen", "Quemoy", "Jinmen", capAlt=["Jincheng Township"]),
    "LIE": P("Lienchiang County", CO, "Nangan", 13646, 29, "Lienchiang", "Matsu", "Matsu Islands", "Lianjiang County", capAlt=["Nangan Township"]),
}

FACTS = {
    "TPE": dict(demonym="Taipeier", dish="Beef noodle soup and xiaolongbao (Din Tai Fung began here)", drink="Bubble tea and oolong",
                festival="The Lantern Festival and New Year's Eve fireworks from Taipei 101", landmark="Taipei 101, the National Palace Museum and Chiang Kai-shek Memorial Hall",
                historic="Taipei, the capital since 1949", known="The capital: Taipei 101, the night markets and the National Palace Museum's treasures",
                market="Shilin and Raohe night markets", indigenous="Ketagalan (historic)",
                mountain="Yangmingshan National Park's volcanoes"),
    "NWT": dict(known="The most populous division, ringing Taipei, with Jiufen and Tamsui", landmark="Jiufen's old gold-mining streets and Tamsui's Fort San Domingo",
                market="Jiufen's taro balls", indigenous="Atayal at Wulai", mountain="The Pingxi sky lanterns' hills and Yehliu's rock formations", city="New Taipei"),
    "TAO": dict(known="Taiwan's main airport and factories", company="Taoyuan International Airport and its electronics plants", market="Zhongli's night market",
                indigenous="Atayal in Fuxing", mountain="Lalashan's giant trees"),
    "TXG": dict(known="The second-largest city, central Taiwan's hub, and bubble tea's birthplace", landmark="The National Taichung Theater and the Rainbow Village",
                market="Fengjia night market", drink="Bubble tea, said to be invented here in the 1980s", indigenous="Atayal in Heping", mountain="Lishan and the Central Mountain Range"),
    "TNN": dict(historic="Tainan, Taiwan's oldest city and capital until 1887; the Dutch Fort Zeelandia (1624)", landmark="Fort Zeelandia, Chihkan Tower and the Confucius Temple",
                known="The old capital: temples, snacks and Koxinga's history", market="Tainan's dan zai noodles and milkfish", indigenous="Siraya (historic)", mountain="The salt fields of Qigu"),
    "KHH": dict(known="The southern port city and heavy industry; the Pratas and Spratly islands Taiwan holds are part of it (not drawn)", landmark="Lotus Pond's pagodas and the Pier-2 Art Center",
                company="Port of Kaohsiung and China Steel", market="Liuhe and Ruifeng night markets", indigenous="Bunun and Rukai in the mountains", mountain="Shoushan and the Maolin valley"),
    "KEE": dict(known="The rainy northern port", market="Miaokou night market", mountain="Heping Island's sea-eroded rocks"),
    "HSZ": dict(known="'The windy city' and the Hsinchu Science Park, home of TSMC", company="TSMC, the world's largest chipmaker", market="Hsinchu's rice noodles and meatballs (gongwan)", mountain="The Nanliao coast"),
    "CYI": dict(known="Chiayi city, the gateway to Alishan", market="Chiayi turkey rice (jirou fan)", mountain="The Alishan Forest Railway starts here"),
    "HSQ": dict(known="Zhubei, Hakka towns and the science park's suburbs", market="Beipu's Hakka lei cha (pounded tea)", indigenous="Atayal and Saisiyat", mountain="Smangus's ancient trees"),
    "MIA": dict(known="Hakka hill towns and strawberries", market="Dahu's strawberries", indigenous="Saisiyat and Atayal", mountain="Shei-Pa National Park (part)"),
    "CHA": dict(known="Lukang's old town and the Great Buddha of Changhua", landmark="Lukang's Longshan Temple", market="Changhua's ba-wan (meatball dumplings)", mountain="The Changhua coast's mudflats"),
    "NAN": dict(high="Yushan (Jade Mountain, 3,952 m), Taiwan's highest, on its border", wonder="Sun Moon Lake", known="Sun Moon Lake, the only county without a coast, and tea",
                indigenous="Thao (at Sun Moon Lake) and Bunun", mountain="Yushan National Park and Hehuanshan", market="Dongding oolong tea"),
    "YUN": dict(known="Farming country and the Beigang Chaotian Temple", market="Douliu's peanuts", mountain="The Zhuoshui river's plain"),
    "CYQ": dict(wonder="Alishan's forests and sunrise", known="Alishan's tea, railway and sacred trees", indigenous="Tsou", mountain="Alishan", market="Alishan high-mountain tea"),
    "PIF": dict(wonder="Kenting National Park, Taiwan's southern tip", known="Kenting's beaches, Little Liuqiu island and the Paiwan villages", indigenous="Paiwan and Rukai",
                mountain="Kenting and Little Liuqiu's coral island", market="Donggang's bluefin tuna"),
    "ILA": dict(known="The Lanyang plain, hot springs and Turtle Island", market="Luodong night market", indigenous="Atayal", mountain="Turtle Island (Guishan) and Taipingshan"),
    "HUA": dict(wonder="Taroko Gorge's marble cliffs", known="Taroko, the largest county, and the Pacific coast", indigenous="Amis and Truku", mountain="Taroko Gorge", market="Hualien's mochi"),
    "TTT": dict(known="The quiet east coast, Green Island and Orchid Island", indigenous="Amis, Puyuma and the Tao of Orchid Island", mountain="Green Island and Orchid Island (Lanyu)",
                festival="The Taitung hot-air balloon festival", market="Chishang rice boxes"),
    "PEN": dict(known="The Penghu islands' basalt columns, wind and fireworks", landmark="The Twin Hearts stone weir and Magong's Matsu temple", mountain="The basalt columns of Penghu", market="Penghu's cactus ice and squid",
                festival="The Penghu International Fireworks Festival"),
    "KIN": dict(known="Islands 2 km from Xiamen, a Cold War front line, famous for kaoliang liquor and knives made from shells", landmark="The Juguang Tower and the Zhaishan tunnel",
                drink="Kinmen kaoliang liquor", mountain="Kinmen's granite tunnels", market="Kinmen's knives forged from old artillery shells"),
    "LIE": dict(known="The Matsu Islands off Fuzhou, their 'blue tears' glowing plankton and old military tunnels", landmark="The Beihai Tunnel and Qinbi's stone houses",
                drink="Matsu laojiu wine", mountain="The Matsu Islands' granite coast", market="Matsu's fish noodles"),
}
for _c, _f in FACTS.items():
    _f["local"] = _ZH[_c]
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
