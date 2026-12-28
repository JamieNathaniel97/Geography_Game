"""Mongolia, 1911–1992 (Timelines.md priority 3, "Mongolia", kind C, 1911–1945): a story on the time machine's world map: the north of the Qing Empire (1911); independence under the Bogd Khan (1911); Khovd and Barga (1912); the ride into Inner Mongolia (1913);
self-rule inside China by the Treaty of Kyakhta (1915); China's army (1919); Baron Ungern (1921); the Red Army and the revolution (1921); Tuva's republic (1921) and its end (1944); the People's Republic (1924); the rising of 1932; the purges (1937–1939); Khalkhin Gol
(1939); the vote of 1945; the United Nations (1961); and the peaceful revolution of 1990.

Shapes: today's Mongolia (the app's world map); China's regions as in China's story (timelines/china.py: Natural Earth's provinces, and Cliopatria for Manchuria); Russia in 1911 as in the time machine (tools/olderlands.py); the Soviet Union from today's countries, less what its western neighbours held
(tools/interwar.py); Japan's lands, Manchukuo and occupied China as in Japan's story. The Khovd region is today's provinces of Khovd, Uvs and Bayan-Ölgii. By hand, approximate: Barga (the land of Hailar, west of the Greater Khingan range). China's borders on this map are how things were
held, by the app's rules (Tibet 1912–1951 as its own holder, Taiwan with the app's own words). Small border trades of 1932 (with Tuva), 1940 (Khalkhin Gol) and 1962 (with China) aren't shown.

Facts from English Wikipedia, in my own words, read 2026-12-26: "Mongolian Revolution of 1911" (debts to Chinese traders; the plan to settle Chinese farmers; the Bogd Khan enthroned on 29 December 1911), "Khovd (city)" and "Mongolian Revolution of 1911" (Khovd stormed in August 1912), "History of Mongolia" and "Hulunbuir" (Barga in
1912; put under Beijing on 6 November 1915), "Bogd Khanate" (the cavalry sent into Inner Mongolia on 2 February 1913; recognised only by Tibet), "Treaty of Kyakhta (1915)" (7 June 1915), "Tuva" (Russia's protectorate from 17 April 1914; Chinese troops from 19 February 1920) and "Tuvan People's
Republic" (14 August 1921 to October 1944; recognised only by the Soviet Union and Mongolia), "Occupation of Mongolia" (4,000 soldiers in October 1919, 10,000 more after them; the king made to kneel in February 1920), "Roman von Ungern-Sternberg" (Urga taken 2 to 5 February 1921; 43 to 50 Jews murdered; shot on 15
September 1921), "Mongolian Revolution of 1921" (Urga entered on 6 July), "Bogd Khan" (died 20 May 1924; no more reincarnations allowed), "Mongolian People's Republic" (26 November 1924; the second communist state), "1932 armed uprising (Mongolia)" (over 1,500 dead), "Stalinist repressions in Mongolia" (20,000 to
35,000 shot, 3 to 5% of the people; about 18,000 of them monks; over 700 monasteries destroyed), "Battles of Khalkhin Gol" (11 May to 16 September 1939), "1945 Mongolian independence referendum" (20 October 1945: 100% yes by the official count), "Mongolia" (China's veto of 1955; the United Nations in 1961) and "1990
Mongolian Revolution" (the leaders resign on 9 March 1990; free elections on 29 July; the constitution of 12 February 1992).
"""
import functools

import shapely

import interwar
import olderlands
import tlkit
from timelines import china, japan
from timelines.balticstates import USSR
from worldstory import cells, route, states, stop

TITLE = "Mongolia, 1911–1992"
KIND, MAP, GROUP = "story", "world", "country"
SUBJECTS = ["MNG"]
MIN, MAX = 1911, 1993
CREDIT = "Borders: the app's world map, Natural Earth and Cliopatria (CC BY 4.0); approximate. Flags: Wikimedia Commons."
NOTE = "Borders are approximate."

GREEN, GOLD, RED, VIOLET, BLUE = "#3f9f5f", "#d4a52e", "#e0705f", "#8a5fc0", "#4d6fc4"
HOLDERS = {
    "qing": {"n": "The Qing Empire, which rules China", "short": "Qing Empire", "col": GOLD, "flags": [(MIN, "qing-1889")], "years": "1636–1912", "cap": "Beijing", "note": "Its emperors were Manchus, from the north-east. They had ruled most of Mongolia since 1691."},
    "mon": {"n": "Mongolia", "col": GREEN, "flags": [(1911.99, "mn-1911"), (1924.9, "mn-1924"), (1940.58, None), (1945.52, "mn-1945"), (1992.12, "mn")], "years": "since December 1911", "cap": "Urga, called Ulaanbaatar since 1924",
            "note": "A kingdom under the Bogd Khan until 1924. Then a communist People's Republic, tied closely to the Soviet Union, until 1992."},
    "barga": {"n": "Barga, which has thrown out China's officials and wants to join Mongolia", "short": "Barga", "col": GREEN, "hatch": True, "inner": True, "years": "1912–1915", "cap": "Hailar", "note": "Its people are Mongols too. In 1915 Russia and China put it back under Beijing."},
    "auto": {"n": "Mongolia, self-ruled but officially part of China", "short": "Mongolia, self-ruled", "col": GREEN, "hatch": True, "inner": True, "flags": [(MIN, "mn-1911")], "years": "1915–1919", "cap": "Urga", "note": "It kept its king and its own army, but could make no treaties about its borders or its politics."},
    "chocc": {"n": "Held by China's army", "col": GOLD, "hatch": True, "inner": True, "years": "1919–1921", "note": "Mongolia from late 1919 and Tuva from February 1920, until early 1921."},
    "ungern": {"n": "Mongolia, its king put back by Baron Ungern's army", "short": "Held by Baron Ungern", "col": "#8a8f98", "hatch": True, "inner": True, "years": "February – July 1921", "cap": "Urga", "note": "The baron's few thousand men were Russians, Buryats and Mongols who fought against the Reds in Russia's civil war."},
    "uri": {"n": "Tuva, which has broken away from China too", "short": "Tuva", "col": VIOLET, "years": "1912–1914", "note": "Then called Uriankhai. Its people speak a Turkic language, and many are Buddhists, as in Mongolia."},
    "tuvp": {"n": "Tuva, under Russia's protection", "short": "Tuva, under Russia", "col": VIOLET, "hatch": True, "inner": True, "years": "from April 1914", "note": "Russian settlers had been moving in for years."},
    "tuva": {"n": "Tuva, a republic under Soviet protection", "short": "Tuva", "col": VIOLET, "flags": [(MIN, "tuva-1921"), (1926.9, None)], "years": "1921–1944", "cap": "Kyzyl", "note": "Only the Soviet Union (1924) and Mongolia (1926) ever recognised it."},
    "china": {"n": "China", "col": GOLD, "years": "a republic since 1912", "note": "In the 1910s and 1920s generals ruled much of it."},
    "prc": {"n": "The People's Republic of China", "short": "China", "col": GOLD, "years": "since 1949", "cap": "Beijing", "note": "It recognised Mongolia in October 1949, in its first days."},
    "taiwan": {"n": "Taiwan (the Republic of China)", "short": "Taiwan", "col": "#3aa0b0", "years": "since 1949", "cap": "Taipei", "note": "China's government until 1949, and in China's seat at the United Nations until 1971. The People's Republic of China claims Taiwan."},
    "tibet": {"n": "Tibet, ruled by the Dalai Lamas", "short": "Tibet", "col": "#a65468", "light": True, "years": "1912–1951", "cap": "Lhasa", "note": "Run as an independent state. China claimed it throughout, and no major power recognised its independence."},
    "rus": {"n": "The Russian Empire", "short": "Russia", "col": RED, "light": True, "years": "until 1917", "cap": "St Petersburg"},
    "civ": {"n": "Russia, in revolution and civil war", "short": "Russia", "col": RED, "light": True, "years": "1917–1922"},
    "su": {"n": "Soviet Russia, and from December 1922 the Soviet Union", "short": "Soviet Union", "col": RED, "light": True, "years": "until 1991", "cap": "Moscow"},
    "rf": {"n": "Russia", "col": RED, "light": True, "years": "since 1991", "cap": "Moscow"},
    "suocc": {"n": "Held by the Soviet army", "col": RED, "hatch": True, "inner": True, "years": "August 1945 – 1946", "note": "It invaded Japanese-held Manchuria on 9 August 1945, and left in May 1946."},
    "jp": {"n": "Japan and its colonies", "short": "Japan", "col": BLUE, "light": True, "cap": "Tokyo"},
    "jocc": {"n": "Held by Japan: Manchuria, and later much of China", "short": "Held by Japan", "col": BLUE, "hatch": True, "inner": True, "years": "1931–1945", "note": "Japan took Manchuria in 1931, and set up a state there under its own control: Manchukuo."},
}

BARGA = shapely.Polygon([(115.0, 47.4), (115.0, 50.6), (119.0, 50.6), (119.2, 51.4), (120.2, 52.4), (120.7, 53.5), (121.5, 53.5), (121.55, 52.3), (121.95, 51.2), (122.0, 50.3), (121.75, 49.5), (121.3, 48.7), (120.85, 48.0), (120.3, 47.4), (119.75, 46.95), (119.0, 47.0)])


@functools.cache
def lands():
    c, cut = tlkit.country, lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    C, J = china.lands(), japan.lands()
    mn = c("MNG")
    out = {k: C[k] for k in ("tuva", "tibet", "taiwan", "kwantung", "kinmen")}
    out["mn"] = mn
    out["khovd"] = tlkit.polygonal(tlkit.admin1("MNG", ["Hovd", "Uvs", "Bayan-Ölgiy"]).intersection(mn))
    out["barga"] = tlkit.polygonal(tlkit.union(C["manchuria"], C["innermongolia"]).intersection(BARGA))
    out["manchuria"] = C["manchuria"]
    out["china"] = tlkit.union(*[C[k] for k in ("proper", "manchuria", "innermongolia", "hainan", "xining", "qinghai", "xinjiang", "hami", "ili")])
    out["jp"] = tlkit.union(*J.values())
    out["jp19"] = cut(out["jp"], J["mandate"])
    # the Soviet Union, from today's countries less what its neighbours held then (as in Ukraine's story)
    ru = c("RUS")
    all_su = tlkit.union(*[c(k) for k in USSR], *[c(k) for k in ("EST", "LVA", "LTU")])
    far = tlkit.union(J["karafuto"], J["kurils_s"], J["kurils_n"])
    kal = tlkit.admin1("RUS", ["Kaliningrad"])
    baltic = tlkit.union(*[c(k) for k in ("EST", "LVA", "LTU")])
    rom, fin, ruth = states((799, 1930)), states((1194, 1939)), tlkit.admin1("UKR", ["Transcarpathia"])
    out["su23"] = cut(all_su, out["tuva"], far, kal, baltic, interwar.poland(), rom, fin, ruth)
    out["su44"] = cut(all_su, far, kal, ruth)
    out["su45"] = all_su
    out["ru"] = ru
    return out


# (Macau, Portugal's, was never occupied; Matsu, off Fuzhou, goes with Kinmen: Taiwan's since 1949)
ISLANDS = {(113.5, 22.05, 113.62, 22.25): None, (119.8, 25.9, 120.6, 26.5): (118.35, 24.45)}


@functools.cache
def pieces():
    L = lands()
    U, cut = tlkit.union, lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    mn, tv, ti, kh, ba = L["mn"], L["tuva"], L["tibet"], L["khovd"], L["barga"]
    land, jp, mk = L["china"], L["jp"], japan.manchukuo()
    ch = U(land, L["kinmen"])
    r11 = cut(olderlands.russia(1911), mn, tv, ch)
    CN = tlkit.country("CHN")
    mk = tlkit.polygonal(U(mk.buffer(0.05), ba).intersection(CN))  # (up to the border, and with all of Barga)
    occ = lambda y: tlkit.polygonal(U(mk, japan.front(y).buffer(0.05)).intersection(CN))
    o38, o39, o44 = occ(1938.3), occ(1939.68), occ(1944.82)
    island = U(L["taiwan"], L["kinmen"])
    # (Tuva's Red Army: its capital taken in December 1920, all of it by March 1921)
    return cells([
        (1911.0, {"qing": U(ch, mn, tv, ti), "rus": r11, "jp": L["jp19"]}),
        (1911.92, {"mon": cut(mn, kh), "qing": U(ch, kh, tv, ti), "rus": r11, "jp": L["jp19"]}),
        (1912.115, {"mon": cut(mn, kh), "uri": tv, "tibet": ti, "china": U(ch, kh), "rus": r11, "jp": L["jp19"]}),
        (1912.6, {"mon": mn, "barga": ba, "uri": tv, "tibet": ti, "china": ch, "rus": r11, "jp": L["jp19"]}),
        (1914.29, {"mon": mn, "barga": ba, "tuvp": tv, "tibet": ti, "china": ch, "rus": r11, "jp": L["jp19"]}),
        (1915.43, {"auto": mn, "barga": ba, "tuvp": tv, "tibet": ti, "china": ch, "rus": r11, "jp": L["jp19"]}),
        (1915.85, {"auto": mn, "tuvp": tv, "tibet": ti, "china": ch, "rus": r11, "jp": L["jp19"]}),
        (1917.85, {"auto": mn, "tuvp": tv, "tibet": ti, "china": ch, "civ": L["su23"], "jp": L["jp19"]}),
        (1919.8, {"chocc": mn, "tuvp": tv, "tibet": ti, "china": ch, "civ": L["su23"], "jp": jp}),
        (1920.13, {"chocc": U(mn, tv), "tibet": ti, "china": ch, "civ": L["su23"], "jp": jp}),
        (1921.09, {"ungern": mn, "civ": U(L["su23"], tv), "tibet": ti, "china": ch, "jp": jp}),
        (1921.51, {"mon": mn, "su": U(L["su23"], tv), "tibet": ti, "china": ch, "jp": jp}),
        (1921.62, {"mon": mn, "tuva": tv, "su": L["su23"], "tibet": ti, "china": ch, "jp": jp}),
        (1931.9, {"mon": mn, "tuva": tv, "su": L["su23"], "tibet": ti, "jp": jp, "jocc": mk, "china": ch}),
        (1937.95, {"mon": mn, "tuva": tv, "su": L["su23"], "tibet": ti, "jp": jp, "jocc": U(o38, L["kinmen"]), "china": land}),
        (1939.2, {"mon": mn, "tuva": tv, "su": L["su23"], "tibet": ti, "jp": jp, "jocc": U(o39, L["kinmen"]), "china": land}),
        (1944.78, {"mon": mn, "su": U(L["su44"], tv), "tibet": ti, "jp": jp, "jocc": U(o44, L["kinmen"]), "china": land}),
        (1945.67, {"mon": mn, "su": L["su45"], "tibet": ti, "suocc": U(L["manchuria"], L["kwantung"]), "china": U(ch, island)}),
        (1949.95, {"mon": mn, "su": L["su45"], "taiwan": island, "prc": U(land, ti, L["kwantung"])}),
        (1991.98, {"mon": mn, "rf": L["ru"], "taiwan": island, "prc": U(land, ti, L["kwantung"])}),
    ], HOLDERS, tol=0.04, tiny=0.03, clip="50")


V = tlkit.view
V_WIDE = V(76, 20, 134, 55)
V_MN = V(86.5, 40.5, 121.5, 54.0)
V_EAST = V(100, 40.5, 122.5, 51.5)
V_NW = V(86.5, 45.0, 104.0, 54.5)
V_KG = V(111.0, 44.6, 121.6, 51.2)
URGA, KHOVD = (106.92, 47.92), (91.64, 48.0)
ORANGE = "#ff8a3c"
ROUTES = {
    "south": route([(108.5, 45.3), (110.6, 43.6), (112.6, 42.3)], [(1913.06, 1), (1913.12, 3)], ORANGE, "Mongolia's cavalry, 1913", kind="arrow", slim=True, sea=False),
    "south2": route([(114.2, 45.4), (115.8, 44.3), (117.3, 43.4)], [(1913.06, 1), (1913.12, 3)], ORANGE, "Mongolia's cavalry, 1913", kind="arrow", slim=True, sea=False),
    "red": route([(106.45, 50.3), (106.3, 49.3), (106.75, 48.1)], [(1921.49, 1), (1921.512, 3)], "#c0423a", "The Red Army and the revolutionaries, 1921", kind="arrow", slim=True, dot=True, sea=False),
}
STOPS = [
    stop(1911.45, "In 1911 Mongolia is the north of the Qing Empire, which rules China. Its herders are deep in debt to Chinese traders, and Beijing plans to send Chinese farmers to settle there.", V_WIDE,
         [("capital", 116.39, 39.91, "Beijing"), ("city", *URGA, "Urga")]),
    stop(1911.995, "That autumn, revolution breaks out in China. In December Mongolia's princes declare independence, and a Buddhist leader born in Tibet becomes king: the Bogd Khan.", V_MN,
         [("crown", *URGA, "Urga (now Ulaanbaatar)")]),
    stop(1912.66, "The west has to be fought for: in August 1912 Mongol troops storm the fort at Khovd. In the east the people of Barga throw out China's officials, and want to join too.", V_MN,
         [("battle", *KHOVD, "Khovd"), ("battle", 119.76, 49.21, "Hailar"), ("capital", *URGA, "Urga")]),
    stop(1913.13, "In 1913 Mongolia's cavalry rides south to free the Mongols of Inner Mongolia. But Russia won't sell it weapons, and China keeps the land. Only Tibet recognises Mongolia.", V_EAST,
         [("capital", *URGA, "Urga"), ("label", 111.7, 41.0, "Inner Mongolia")]),
    stop(1915.9, "Russia and China settle it. By a treaty of 1915 Mongolia runs itself, but as part of China. Barga goes back to China, and Tuva is under Russia's protection.", V_MN,
         [("treaty", 106.45, 50.35, "Kyakhta"), ("capital", *URGA, "Urga")]),
    stop(1920.15, "Russia falls into civil war, and in October 1919 China's army takes Urga. It ends Mongolia's self-rule, and in February 1920 the king has to kneel before China's flag.", V_MN,
         [("battle", *URGA, "Urga")]),
    stop(1921.14, "In February 1921 Baron Ungern, a Russian fighting the Reds, drives China's army out of Urga. He puts the king back. His men loot, and murder dozens of the city's Jews.", V_MN,
         [("battle", *URGA, "Urga")]),
    stop(1921.52, "Mongol revolutionaries, led by Damdin Sükhbaatar, ask Soviet Russia for help. In July 1921 they enter Urga with the Red Army. The king stays, but no longer rules.", V_MN,
         [("star", *URGA, "Urga"), ("city", 106.45, 50.35, "Kyakhta")]),
    stop(1921.66, "In August 1921 Tuva becomes a republic of its own, under Soviet protection. Its people are Buddhist herders, like the Mongols. Only Mongolia and the Soviets ever recognise it.", V_NW,
         [("capital", 94.45, 51.72, "Kyzyl")]),
    stop(1924.92, "The king dies in May 1924, and no new one is allowed. In November Mongolia becomes the world's second communist state, and Urga becomes Ulaanbaatar, or Red Hero.", V_MN,
         [("capital", *URGA, "Ulaanbaatar")]),
    stop(1932.5, "From 1929 the state takes the monasteries' wealth, and makes herders pool their animals. In 1932 monks and herders rise up. Over 1,500 people die before it's crushed.", V_MN,
         [("battle", 101.95, 48.9, "Rashaant"), ("capital", *URGA, "Ulaanbaatar")]),
    stop(1938.3, "On Stalin's orders Mongolia's leader Choibalsan has 20,000 to 35,000 people shot, from 1937 to 1939. About 18,000 are monks. Over 700 monasteries are destroyed.", V_MN,
         [("city", *URGA, "Ulaanbaatar")]),
    stop(1939.68, "Japan now holds Manchuria, and disputes the border. In the summer of 1939 its army fights Soviet and Mongolian troops by the Khalkhin Gol river. They surround it in August, and win.", V_KG,
         [("battle", 118.6, 47.73, "Khalkhin Gol"), ("city", 119.76, 49.21, "Hailar")]),
    stop(1944.82, "In October 1944 the Soviet Union takes in Tuva. Tuva's parliament has asked for it, but its people don't get a vote. Tuva is a part of Russia today.", V_NW,
         [("city", 94.45, 51.72, "Kyzyl")]),
    stop(1945.83, "Stalin joins the war on Japan if Mongolia stays free of China. China agrees, if Mongolians vote for it. In October 1945 the official count is 100% for independence.", V_WIDE,
         [("star", *URGA, "Ulaanbaatar")]),
    stop(1961.85, "China's old government, now in Taiwan, takes that back. In 1955 it blocks Mongolia from the United Nations. In 1961, after a Soviet deal, Mongolia gets in.", V_WIDE,
         [("star", *URGA, "Ulaanbaatar"), ("city", 121.56, 25.04, "Taipei")]),
    stop(1992.15, "In the bitter winter of 1989–90 crowds call for democracy, and the leaders resign without a shot. Free elections follow. In 1992 the communist star leaves the flag.", V_MN,
         [("capital", *URGA, "Ulaanbaatar")]),
]
