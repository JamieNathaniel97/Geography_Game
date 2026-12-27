"""Japan, 1868–1990: the story (Timelines.md priority 1, decided by the user 2026-11-18). The Meiji Restoration;
Hokkaidō, the Kurils and Ryukyu; Taiwan, Karafuto, Kwantung, Korea and the South Seas Mandate; Manchukuo and the war
in China; the greatest extent in 1942; the collapse, the atomic bombs (radiation symbols on Hiroshima and Nagasaki) and
the surrender (a white flag); the occupation; Okinawa and the Ogasawara Islands returned; the boom years as captions.

Shapes: Japan's own islands, Korea, Taiwan, Sakhalin and the Kurils from the world map (Natural Earth, 1:50m, with
Japan's prefectures from Natural Earth's 1:10m provinces); the Kwantung Leased Territory a box on the tip of the Liaodong
peninsula; Manchukuo, and the land Japan occupied 1937–1945, from Cliopatria's Empire of Japan (391) less Japan's own
lands and colonies, with the towns on China's front and coast as they fell (HELD and ADDED below, which the source gives
Japan all at once or leaves out: "Battle of Xuzhou", "Battle of Wuhan", "Battle of Nanchang", "Battle of Zaoyang–Yichang", "Operation Ichi-Go",
"Second Guangxi campaign", "Amoy Operation", "Swatow Operation", "Zhoushan", "Wenzhou", "Fuzhou", "Guangzhouwan", "Guadalcanal campaign", "Matsu Islands", "Kinmen", "Japanese occupation of Nauru"); French Indochina from Cliopatria (451). All approximate. Japan's islands are cut to the 1:50m land
(the 1:110m land the time machine draws has no Okinawa, Ogasawara, northern Kurils or Pacific islands).

Facts checked against Wikipedia, 2026-12-19: the bombings killed 150,000 to 246,000 people, most of them civilians
("Atomic bombings of Hiroshima and Nagasaki"); Nanjing: estimates from 40,000 to over 300,000 ("Nanjing Massacre": the
IMTFE more than 200,000, newer estimates 100,000–200,000, others 40,000 to over 340,000); the 1875 Treaty of Saint
Petersburg (Sakhalin for the Kurils); Ryukyu Domain 1872, Okinawa Prefecture 1879; Hokkaidō annexed and renamed 1869;
the Ogasawara Islands under the Home Ministry 1876, returned 1968; Amami returned 25 December 1953, Okinawa 15 May 1972;
the South Seas Mandate (seized October 1914, a League mandate after the war); Manchukuo 1932–1945, with Puyi; the bubble
economy 1986–1991 (the Nikkei at half its peak by August 1990). Kwantung: 3,500 km², leased 1905–1945.
"""
import functools

import shapely

import tlkit

P = functools.partial(tlkit.piece, clip="110")  # (continental land: the time machine's 1:110m land is enough)
P50 = functools.partial(tlkit.piece, clip="50")  # (islands: the 1:110m land doesn't have them)
# (isl=1 on a piece of small islands: drawn without an outline, which would hide them)

TITLE = "Japan, 1868–1990"
KIND = "story"
MAP = "world"
GROUP = "country"
SUBJECTS = ["JPN"]
# islands (tools/storycoast.py would go by the nearest coast, or leave them), with fronts()'s pieces: Kinmen and the Matsu
# Islands, occupied in 1937, and Xiamen, in May 1938; Zhoushan, June 1939; the Andamans and Nicobars, held to the end; Nauru, from late August 1942;
# Guam, New Georgia, Morotai and the Gilberts, lost by "front1944" or soon after
_FROM = lambda y: [f"front{a}" for a in (1937, 1938, 1942, 1944, 1945) if a >= y]
ISLANDS = {(113.5, 22.05, 113.62, 22.25): None, (118.0, 24.2, 118.2, 24.7): _FROM(1938), (118.2, 24.2, 118.6, 24.7): _FROM(1937), (119.8, 25.9, 120.6, 26.5): _FROM(1937), (121.8, 29.5, 123.3, 31.0): _FROM(1938),
           (92.0, 6.5, 94.5, 14.5): _FROM(1942), (166.8, -0.6, 167.0, -0.4): _FROM(1944), (144.5, 13.2, 145.0, 13.7): "front1942",
           (156.4, -9.0, 158.4, -7.6): "front1942", (128.1, 1.9, 128.8, 2.8): "front1942", (172.5, 0.5, 173.6, 3.4): "front1942"}
STRIPS = True  # (Cliopatria's occupied lands leave strips of coast: tools/storycoast.py)
MIN, MAX = 1868, 1990
CREDIT = "Borders: Cliopatria (CC BY 4.0) and Natural Earth; approximate. Flags: Wikimedia Commons."
NOTE = "Borders are approximate."

RED, GOLD, TEAL, ORANGE, BLUE, SLATE = "#c0423a", "#d4a52e", "#3e9c8f", "#e07b39", "#4c7cc2", "#7f93b5"
HOLDERS = {
    "japan": {"n": "Empire of Japan", "col": RED, "flags": [(1868, "jp-1870")], "years": "1868–1947", "cap": "Tokyo"},
    "ryukyu": {"n": "Ryukyu Kingdom", "col": TEAL, "light": True, "years": "1429–1879", "cap": "Shuri",
               "note": "A vassal of Japan's Satsuma domain from 1609, while it also paid tribute to China. Japan made it a domain in 1872 and abolished it in 1879."},
    "korea": {"n": "Korean Empire", "col": TEAL, "flags": [(1897, "korea-1899")], "years": "1897–1910", "cap": "Seoul",
              "note": "A Japanese protectorate from November 1905; annexed by Japan in August 1910."},
    "colony": {"n": "Japan's colonies", "short": "Colonies", "col": RED, "light": True, "flags": [(1868, "jp-1870")], "years": "1895–1945",
               "note": "Taiwan from 1895; southern Sakhalin (Karafuto) and the Kwantung Leased Territory from 1905; Korea from 1910; the South Seas Mandate (Germany's Pacific islands, seized in 1914) from 1919. Karafuto became part of Japan proper in 1943."},
    "manchukuo": {"n": "Manchukuo", "col": GOLD, "flags": [(1932, "manchukuo")], "years": "1932–1945", "cap": "Hsinking (Changchun)",
                  "note": "A puppet state of Japan, run by its Kwantung Army, with Puyi, China's last emperor, as its figurehead."},
    "occupied": {"n": "Occupied by Japan", "short": "Occupied", "col": RED, "light": True, "hatch": True, "flags": [(1937, "jp-army")],
                 "years": "1937–1945",
                 "note": "Much of occupied China was run through puppet governments, such as Wang Jingwei's in Nanjing (1940–1945). French Indochina kept its French officials until March 1945.",
                 "flagNote": "The Imperial Japanese Army's rising-sun flag is shown for historical accuracy."},
    "lost45": {"n": "Lost in 1945", "col": ORANGE, "years": "1945",
               "note": "Korea (freed, and divided at the 38th parallel), Taiwan (to the Republic of China), southern Sakhalin and the Kuril Islands (to the Soviet Union; Japan still claims the four southernmost islands), the Kwantung Leased Territory and the Pacific islands of the mandate."},
    "occupation": {"n": "Japan under Allied occupation", "short": "Occupied Japan", "col": SLATE, "years": "1945–1952", "cap": "Tokyo",
                   "note": "Led by the United States under General MacArthur. Japan kept its emperor and its own government; a new constitution came into force in 1947."},
    "usrule": {"n": "Under US rule", "short": "US rule", "col": BLUE, "flags": [(1945, "us-1912"), (1959.5, "us-1959"), (1960.5, "us")],
               "years": "1945–1972",
               "note": "The Ryukyu Islands, with Okinawa, and the Ogasawara (Bonin) Islands. The US returned the Amami Islands in 1953, the Ogasawara Islands in 1968 and Okinawa in 1972."},
    "japan2": {"n": "Japan", "col": RED, "flags": [(1952, "jp-1870")], "years": "independent again from 28 April 1952", "cap": "Tokyo"},
}

# the moments' dates as fractions of a year (a moment can fall within a year: the time machine shows the whole year)
MEIJI, HOKKAIDO, KURILS, RYUKYU = 1868.0, 1869.62, 1875.35, 1879.25
SHIMONOSEKI, PROTECTORATE, ANNEX = 1895.3, 1905.88, 1910.66
MANDATE, MANCHUKUO, NANJING = 1919.5, 1932.17, 1937.95
OKINAWA45, SOVIET45, SURRENDER = 1945.47, 1945.61, 1945.67
INDEPENDENCE, AMAMI, OGASAWARA, REVERSION = 1952.32, 1953.98, 1968.49, 1972.37

japan_then = lambda a: [(a, SURRENDER, "japan"), (SURRENDER, INDEPENDENCE, "occupation"), (INDEPENDENCE, None, "japan2")]
lost = lambda a, k="colony": [(a, SURRENDER, k), (SURRENDER, 1946, "lost45")]


@functools.cache
def lands():
    box, JP, RUS = tlkit.box, tlkit.country("JPN"), tlkit.country("RUS")
    hok = JP.intersection(tlkit.admin1("JPN", ["Hokkaidō"]))
    # (Natural Earth's "Okinawa" takes in the Amami Islands, which are Kagoshima's)
    amami = JP.intersection(box(128.3, 27.0, 130.2, 28.6))
    oki = JP.intersection(tlkit.admin1("JPN", ["Okinawa"])).difference(amami.buffer(0.01))
    ogas = JP.intersection(box(140.8, 24.0, 142.5, 27.8))  # (the Ogasawara and Volcano Islands, with Iwo Jima)
    home = JP.difference(tlkit.union(hok, oki, amami, ogas).buffer(0.01))
    kwantung = tlkit.country("CHN").intersection(box(120.9, 38.7, 122.3, 39.45))
    mandate = tlkit.land().intersection(tlkit.union(
        box(131.0, 2.0, 135.0, 8.5),  # Palau
        box(137.0, 4.0, 164.0, 10.5),  # the Caroline Islands
        box(145.0, 14.0, 146.2, 20.6),  # the Northern Mariana Islands (not Guam, which was American)
        box(160.0, 4.0, 173.0, 15.0)))  # the Marshall Islands
    return {
        "home": home, "hokkaido": hok, "okinawa": oki, "amami": amami, "ogasawara": ogas,
        "kurils_s": RUS.intersection(box(145.2, 43.2, 149.3, 45.75)),  # Kunashir, Iturup, Shikotan, the Habomai islands
        "kurils_n": RUS.intersection(box(149.3, 45.75, 156.55, 50.95)),  # Urup to Shumshu (not Kamchatka's tip)
        "karafuto": RUS.intersection(box(141.5, 45.8, 144.8, 50.0)),  # Sakhalin south of the 50th parallel
        "taiwan": tlkit.country("TWN").difference(box(118.0, 24.2, 118.6, 24.7)),  # (not Kinmen, which stayed China's)
        "korea": tlkit.union(tlkit.country("PRK"), tlkit.country("KOR")),
        "kwantung": kwantung,
        "mandate": mandate,
    }


@functools.cache
def formal():
    """Japan's own lands and colonies (grown a little): the rest of what Cliopatria's Empire of Japan holds is Manchukuo
    or occupied."""
    L = lands()
    return tlkit.union(*L.values()).buffer(0.05)


@functools.cache
def manchukuo():
    """Its one land. (Cliopatria's shape has Japan's garrisons in Tianjin, Langfang and Qingdao too, from before 1931: never
    Manchukuo's; they're part of what Japan occupied from 1937.)"""
    g = tlkit.polity(391, 1933).intersection(tlkit.country("CHN")).difference(formal())
    return max(g.geoms, key=lambda p: p.area) if hasattr(g, "geoms") else g


@functools.cache
def _beside():
    """Japan, Korea, Taiwan and the Soviet and Mongolian lands beside them, with the sea along their coasts: none of it was "occupied"
    (the source's coarser line left a ribbon of that all round Japan's own shore)"""
    own = tlkit.union(*(tlkit.polygonal(tlkit.country(c).intersection(tlkit.box(87, 20, 180, 62))) for c in ("JPN", "KOR", "PRK", "RUS", "MNG", "TWN")))
    return tlkit.union(own.buffer(0.02), tlkit.polygonal(own.buffer(0.5, quad_segs=2).difference(tlkit.land().difference(own))))


def occupied(year, less=None):
    """What Japan held beyond its own lands and Manchukuo (less: and this). Not the scraps left along the coasts and borders of
    those, where Cliopatria's lines and ours don't quite meet."""
    near, mk = _beside(), manchukuo()
    g = tlkit.polity(391, year)
    g = tlkit.union(g, tlkit.polygonal(tlkit.country("CHN").intersection(tlkit.box(116.5, 38.8, 118.2, 39.9))))  # (the source has a hole round Tianjin, taken in July 1937)
    if year == 1938:  # (Taiyuan fell in November 1937: the source's line of 1938 stops just short of it)
        g = tlkit.union(g, tlkit.polygonal(tlkit.polity(391, 1942).intersection(tlkit.box(111.9, 37.3, 115, 38.7))))
    g = g.difference(formal()).difference(mk.buffer(0.02)).difference(near)
    g = g.difference(less.buffer(0.02)) if less is not None else g
    beside = mk.buffer(0.1)
    return shapely.union_all([p for p in getattr(g, "geoms", [g]) if p.area > 0.05 or not p.intersects(beside)])


def _line(w, *pts):
    """The land along a railway or road, `w` degrees each side"""
    return shapely.LineString(pts).buffer(w, quad_segs=2)


# Cliopatria's front in China moves only five times: the shape for a year stands from each of these dates
ROWS = [(1937.5, 1938), (1938.82, 1941), (1942, 1943), (1944.5, 1944), (1945.1, 1945)]
# ...so what fell apart from that: what it gives Japan all at once, cut out but between these dates,
_SOUTH, END = [(118.2, 26.4), (123.9, 26.4)], 9999
_WENZHOU = shapely.Polygon([(118.2, 29.2), (120.0, 29.2), (121.0, 29.3), (122.0, 28.95), (123.9, 28.95), *_SOUTH[::-1]])
_KINMEN = tlkit.box(118.2, 24.36, 118.5, 24.55)
HELD = [("Ningbo", shapely.Polygon([(118.2, 29.4), (119.6, 29.95), (120.25, 30.2), (120.9, 30.42), (122.0, 30.6), (123.9, 30.6), *_SOUTH[::-1]]).difference(_WENZHOU), 1941.3, END),
        ("Wenzhou", _WENZHOU, 1944.69, 1945.46),  # (and for a few weeks in 1941 and 1942)
        ("Fuzhou", tlkit.box(118.9, 25.2, 120.6, 26.4), 1944.76, 1945.38),  # (and from April to September 1941)
        ("Shantou", tlkit.box(116.0, 22.3, 117.5, 23.8), 1939.47, END),
        ("Xiamen", tlkit.box(117.6, 23.8, 118.6, 24.75).difference(_KINMEN), 1938.36, END),
        ("Quanzhou", tlkit.box(118.6, 23.8, 119.4, 25.2).union(tlkit.box(117.6, 24.75, 119.4, 25.2)), END, END),  # (never)
        ("Xuzhou, Kaifeng and Hefei", shapely.Polygon([(112.5, 34.95), (114.4, 35.0), (115.3, 35.5), (116.5, 35.4), (117.3, 35.0), (119.6, 35.0), (119.8, 33.2), (118.6, 32.6), (117.9, 32.1),
                                                       (117.7, 31.3), (117.9, 30.4), (116.0, 29.0), (112.5, 29.0)]), 1938.38, END),
        ("Zhengzhou", tlkit.box(112.0, 33.0, 113.95, 34.92), 1944.3, END),
        ("Nanning", tlkit.box(106.5, 21.4, 109.1, 23.9), 1944.87, 1945.41),  # (and from November 1939 to October 1940)
        ("Guadalcanal", tlkit.box(159.5, -10.0, 160.9, -9.2), 1942.4, 1943.11)]
# ...and what it leaves out
ADDED = [("Kinmen", _KINMEN, 1937.82, END),
         ("Handan and Anyang", tlkit.box(113.6, 35.8, 115.6, 38.2).intersection(tlkit.polity(391, 1942)), 1937.84, END),
         ("Shangqiu", _line(0.25, (117.2, 34.27), (115.65, 34.41), (114.35, 34.8)), 1938.43, END),
         ("Xinyang", _line(0.3, (114.3, 30.6), (114.07, 32.2)), 1938.82, END),
         ("Yueyang", _line(0.3, (114.3, 30.6), (113.9, 29.9), (113.1, 29.37)), 1938.86, END),
         ("Nanchang", _line(0.3, (116.0, 29.7), (115.86, 28.65)), 1939.24, END),
         ("Yichang", _line(0.3, (114.0, 30.7), (112.6, 30.9), (112.24, 30.31), (111.35, 30.7)), 1940.45, END),
         ("Xiamen", shapely.Point(118.1, 24.5).buffer(0.2, quad_segs=2), 1938.36, END),
         ("Zhanjiang", tlkit.box(110.0, 20.7, 110.9, 21.5).intersection(tlkit.country("CHN")), 1943.13, END),  # (France's Guangzhouwan)
         ("Luoyang", _line(0.22, (113.9, 34.8), (112.4, 34.62)), 1944.4, END),
         ("Fuzhou", shapely.Point(119.3, 26.05).buffer(0.35, quad_segs=2), 1944.76, 1945.38),
         ("Guilin", _line(0.22, (112.6, 26.9), (111.6, 26.2), (110.29, 25.27)), 1944.87, 1945.57),
         ("Liuzhou", _line(0.22, (110.29, 25.27), (109.41, 24.33)), 1944.87, 1945.5),
         ("Nanning", _line(0.22, (109.41, 24.33), (108.9, 23.2), (108.32, 22.82)), 1944.9, 1945.41),
         ("Shaoguan", _line(0.22, (112.6, 26.9), (113.0, 25.8), (113.6, 24.8), (113.3, 23.4)), 1945.08, END)]


@functools.lru_cache(maxsize=None)
def _row(year, less=None):
    return occupied(year, less)


def front(y, less=None):
    """What Japan held beyond its own lands and Manchukuo at a date, with each stretch as it fell"""
    g = _row([r for a, r in ROWS if a <= max(y, 1937.5)][-1], less)
    g = tlkit.union(g, *[tlkit.polygonal(s.difference(less)) if less is not None else s for _, s, a, b in ADDED if a <= y < b])
    return tlkit.polygonal(g.difference(tlkit.union(*[s for _, s, a, b in HELD if not a <= y < b])))


def fronts(less):
    """[(id, name, shape, from, to)]: the front as pieces that don't overlap: for each of ROWS' dates, what Japan held until the next one ("front1937"...), and each stretch that it won or lost in between"""
    out = []
    for k, (a, _) in enumerate(ROWS):
        b, now = ROWS[k + 1][0] if k + 1 < len(ROWS) else SURRENDER, less if k else None
        when = [a, *sorted({d for _, _, x, z in HELD + ADDED for d in (x, z) if a < d < b})]
        shapes = {d: front(d, now) for d in when}
        whole = shapes[a]
        for g in shapes.values():
            whole = tlkit.polygonal(whole.intersection(g))
        out.append((f"front{int(a)}", "Occupied China" if b <= 1942 else "Occupied lands", whole, a, b))
        done = whole
        for name, s, x, z in ADDED + HELD:
            if x < b and z > a and (a < x or z < b):
                got = tlkit.polygonal(tlkit.union(*[g for d, g in shapes.items() if x <= d < z]).intersection(s).difference(done.buffer(0.005)))
                if got.area > 0.02:
                    out.append((f"occ{len(out)}", name, got, max(a, x), min(b, z)))
                    done = tlkit.union(done, got)
    return out


def pieces():
    L = lands()
    indochina = tlkit.polygonal(tlkit.polity(451, 1941).intersection(tlkit.box(99.0, 7.0, 112.0, 25.0)).difference(tlkit.box(109.9, 20.6, 111.0, 21.6)))  # (not France's other lands, in the same shape, nor Guangzhouwan)
    out = [
        P50("home", "Honshu, Shikoku and Kyushu", L["home"], japan_then(MEIJI), tol=0.015),
        P50("hokkaido", "Hokkaidō", L["hokkaido"], japan_then(HOKKAIDO), tol=0.015),
        P50("kurils-s", "The southern Kuril Islands", L["kurils_s"], lost(HOKKAIDO, "japan"), tol=0.01, isl=1),
        P50("kurils-n", "The northern Kuril Islands", L["kurils_n"], lost(KURILS, "japan"), tol=0.01, isl=1),
        P50("okinawa", "Okinawa and the Ryukyu Islands", L["okinawa"],
            [(MEIJI, RYUKYU, "ryukyu"), (RYUKYU, OKINAWA45, "japan"), (OKINAWA45, REVERSION, "usrule"), (REVERSION, None, "japan2")], tol=0.01, isl=1),
        P50("amami", "The Amami Islands", L["amami"], [(MEIJI, SURRENDER, "japan"), (SURRENDER, AMAMI, "usrule"), (AMAMI, None, "japan2")], tol=0.01, isl=1),
        tlkit.piece("ogasawara", "The Ogasawara (Bonin) and Volcano Islands", L["ogasawara"],
                    [(1876, SURRENDER, "japan"), (SURRENDER, OGASAWARA, "usrule"), (OGASAWARA, None, "japan2")], clip=False, tol=0.005, isl=1),
        P50("karafuto", "Karafuto (southern Sakhalin)", L["karafuto"], lost(1905.68), tol=0.015),
        P50("taiwan", "Taiwan", L["taiwan"], lost(SHIMONOSEKI), tol=0.015),
        P50("kwantung", "The Kwantung Leased Territory", L["kwantung"], lost(1905.68), tol=0.01),
        P50("korea", "Korea", L["korea"], [(1897, ANNEX, "korea")] + lost(ANNEX), tol=0.015),
        P50("mandate", "The South Seas Mandate", L["mandate"], lost(MANDATE), tol=0.005, isl=1),
        P("manchukuo", "Manchuria", manchukuo(), [(MANCHUKUO, SOVIET45, "manchukuo")], tol=0.03),
        P("indochina", "French Indochina", indochina, [(1941, SURRENDER, "occupied")], tol=0.03),
    ]
    # (the wartime pieces on the 1:110m land, as the time machine draws: they're shown zoomed out, and the 1:50m
    # islands of the Indies made them three times the size and slow to draw)
    for pid, name, g, a, b in fronts(indochina):
        out.append(P(pid, name, g, [(a, b, "occupied")], tol=0.03))
    return out


# the cameras: tlkit.view fits a box (w, s, e, n) above the caption; the globe-wide views of the war are set by hand
V = tlkit.view
V_JP = V(129.5, 31.0, 145.8, 45.5)  # Japan's main islands
V_WAR = (136.0, 14.0, 95)  # Burma to the Solomon Islands, and Midway
S = lambda y, t, v, m=(), **k: {"y": y, "t": t, "v": list(v), "m": [list(x) for x in m], **k}
TOKYO, KYOTO = (139.69, 35.69), (135.76, 35.01)
STOPS = [
    S(MEIJI, "The Meiji Restoration: the emperor takes back power from the shōgun, and Edo is renamed Tokyo.", V_JP,
      [("crown", *KYOTO, "Kyoto"), ("capital", *TOKYO, "Tokyo")]),
    S(HOKKAIDO, "Japan annexes Ezo, the land of the Ainu people, renames it Hokkaidō and settles it.", V(135.0, 34.5, 147.0, 46.0),
      [("label", 142.9, 43.5, "Hokkaidō")]),
    S(KURILS, "Japan gives up its claim to Sakhalin and gets all the Kuril Islands from Russia.", V(139.0, 38.5, 157.0, 52.0),
      [("label", 151.6, 47.8, "Kuril Islands"), ("label", 142.6, 50.3, "Sakhalin")]),
    S(RYUKYU, "Japan annexes the Ryukyu Kingdom, which becomes Okinawa Prefecture.", V(123.5, 24.0, 132.0, 34.0),
      [("city", 127.72, 26.22, "Shuri")]),
    S(SHIMONOSEKI, "Japan defeats China in the First Sino-Japanese War and takes Taiwan.", V(118.0, 21.5, 141.0, 41.0),
      [("battle", 122.12, 37.50, "Weihaiwei"), ("treaty", 130.94, 33.96, "Shimonoseki")]),
    S(PROTECTORATE, "Japan defeats Russia, takes southern Sakhalin and Port Arthur, and makes Korea its protectorate.", V(120.0, 32.0, 146.0, 50.5),
      [("battle", 129.6, 34.3, "Tsushima"), ("battle", 121.25, 38.81, "Port Arthur")]),
    S(ANNEX, "Japan annexes Korea. Its rule there lasts 35 years.", V(123.5, 33.0, 132.0, 43.0),
      [("capital", 126.98, 37.57, "Seoul")]),
    S(MANDATE, "After the First World War, Japan gets Germany's Pacific islands as the South Seas Mandate.", V(120.0, 4.0, 172.0, 46.0, pad=1.1),
      [("label", 150.0, 11.6, "South Seas Mandate")]),
    S(MANCHUKUO, "Japan's army seizes Manchuria and sets up a puppet state, Manchukuo.", V(115.0, 33.0, 135.0, 53.5),
      [("battle", 123.43, 41.80, "Mukden"), ("capital", 125.32, 43.88, "Hsinking")]),
    S(NANJING, "Full war with China begins. In Nanjing, Japanese troops massacre civilians and prisoners: estimates of the dead run from 40,000 to over 300,000.",
      V(108.0, 28.0, 134.0, 45.0), [("battle", 121.47, 31.23, "Shanghai"), ("label", 118.80, 32.06, "Nanjing")]),
    S(1941.93, "Japan, already in French Indochina, attacks the US fleet at Pearl Harbor on 7 December and invades Southeast Asia.",
      (170.0, 22.0, 100), [("battle", -157.95, 21.35, "Pearl Harbor")]),
    S(1942.45, "At its height, Japan's empire reaches from Burma to the Solomon Islands. At Midway in June, it loses four aircraft carriers.",
      V_WAR, [("battle", 103.82, 1.35, "Singapore"), ("battle", -177.37, 28.21, "Midway")]),
    S(1944.9, "American forces push Japan back island by island, and win the naval battle of Leyte Gulf.", V(95.0, -8.0, 150.0, 45.0, pad=1.1),
      [("battle", 145.75, 15.18, "Saipan"), ("battle", 125.0, 10.8, "Leyte Gulf")]),
    S(OKINAWA45, "US forces take Iwo Jima and Okinawa in bloody battles, and US bombers burn Japan's cities.", V(125.0, 23.5, 142.5, 37.0),
      [("battle", 141.32, 24.78, "Iwo Jima"), ("battle", 127.80, 26.40, "Okinawa")]),
    S(1945.6, "The United States drops atomic bombs on Hiroshima (6 August) and Nagasaki (9 August), killing 150,000 to 246,000 people, most of them civilians.",
      V(128.5, 31.5, 135.5, 36.0, pad=1.5), [("radiation", 132.46, 34.39, "Hiroshima, 6 Aug"), ("radiation", 129.87, 32.75, "Nagasaki, 9 Aug")]),
    S(SURRENDER, "The Soviet Union invades Manchuria. Japan surrenders on 2 September 1945, and loses its empire.", V(119.0, 21.0, 157.0, 52.0),
      [("whiteflag", 139.75, 35.35, "2 Sep 1945")]),
    S(1947.34, "Under the US-led occupation, a new constitution makes Japan a democracy that renounces war.", V_JP,
      [("capital", *TOKYO, "Tokyo")]),
    S(INDEPENDENCE, "Japan is independent again; Okinawa and the Ogasawara Islands stay under US rule.", V(123.0, 24.0, 146.0, 46.0),
      [("label", 142.2, 27.1, "Ogasawara")]),
    S(1964.75, "The Shinkansen bullet train opens between Tokyo and Osaka, just before the Tokyo Olympics.", V_JP,
      [("star", *TOKYO, "Tokyo Olympics"), ("city", 135.50, 34.73, "Osaka")]),
    S(OGASAWARA, "The United States returns the Ogasawara Islands to Japan.", V(129.0, 24.0, 146.0, 42.0),
      [("label", 142.2, 27.1, "Ogasawara Islands")]),
    S(REVERSION, "The United States returns Okinawa to Japan, though its military bases stay.", V(123.0, 24.0, 142.0, 36.0),
      [("city", 127.68, 26.21, "Naha")]),
    S(1979.5, "Japanese cars and electronics, like Sony's new Walkman, sell around the world.", V_JP,
      [("star", *TOKYO, "Sony Walkman, 1979")]),
    S(1990, "Japan's \"bubble economy\" of soaring share and land prices begins to burst.", V_JP,
      [("capital", *TOKYO, "Tokyo")]),
]
