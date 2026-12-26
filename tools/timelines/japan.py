"""Japan, 1868–1990: the story (Timelines.md priority 1, decided by the user 2026-11-18). The Meiji Restoration;
Hokkaidō, the Kurils and Ryukyu; Taiwan, Karafuto, Kwantung, Korea and the South Seas Mandate; Manchukuo and the war
in China; the greatest extent in 1942; the collapse, the atomic bombs (radiation symbols on Hiroshima and Nagasaki) and
the surrender (a white flag); the occupation; Okinawa and the Ogasawara Islands returned; the boom years as captions.

Shapes: Japan's own islands, Korea, Taiwan, Sakhalin and the Kurils from the world map (Natural Earth, 1:50m, with
Japan's prefectures from Natural Earth's 1:10m provinces); the Kwantung Leased Territory a box on the tip of the Liaodong
peninsula; Manchukuo, and the land Japan occupied 1937–1945, from Cliopatria's Empire of Japan (391) less Japan's own
lands and colonies; French Indochina from Cliopatria (451). All approximate. Japan's islands are cut to the 1:50m land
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
# islands (tools/storycoast.py would go by the nearest coast, or leave them): Kinmen, occupied in 1937; the Andamans and
# Nicobars, held to the end; Guam, New Georgia and the Gilberts, retaken before the "occ1944" lands
_OCC = ["occ1942", "occ1944", "occ1945"]
ISLANDS = {(118.0, 24.2, 118.6, 24.7): ["occ1938", "occ1941", *_OCC], (119.8, 25.9, 120.6, 26.5): ["occ1938", "occ1941", *_OCC],
           (92.0, 6.5, 94.5, 14.5): _OCC, (144.5, 13.2, 145.0, 13.7): "occ1942", (156.4, -9.0, 158.4, -7.6): "occ1942",
           (166.8, -0.6, 167.0, -0.4): _OCC, (128.1, 1.9, 128.8, 2.8): "occ1942", (172.5, 0.5, 173.6, 3.4): "occ1942"}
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


def occupied(year, less=None):
    """What Japan held beyond its own lands and Manchukuo (less: and this). Not the scraps left along the coasts and borders of
    those, where Cliopatria's lines and ours don't quite meet."""
    near = tlkit.union(*(tlkit.country(c) for c in ("JPN", "KOR", "PRK", "RUS", "MNG"))).buffer(0.02)
    mk = manchukuo()
    g = tlkit.polity(391, year)
    if year == 1938:  # (Taiyuan fell in November 1937: the source's line of 1938 stops just short of it)
        g = tlkit.union(g, tlkit.polygonal(tlkit.polity(391, 1942).intersection(tlkit.box(111.9, 37.3, 115, 38.7))))
    g = g.difference(formal()).difference(mk.buffer(0.02)).difference(near)
    g = g.difference(less.buffer(0.02)) if less is not None else g
    beside = mk.buffer(0.1)
    return shapely.union_all([p for p in getattr(g, "geoms", [g]) if p.area > 0.05 or not p.intersects(beside)])


def pieces():
    L = lands()
    indochina = tlkit.polity(451, 1941).intersection(tlkit.box(99.0, 7.0, 112.0, 25.0))  # (not France's other lands, in the same shape)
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
        P("occ1938", "Occupied China", occupied(1938), [(1937.5, 1941, "occupied")], tol=0.03),
        P("occ1941", "Occupied China", occupied(1941, indochina), [(1941, 1942, "occupied")], tol=0.03),
        P("indochina", "French Indochina", indochina, [(1941, 1945.1, "occupied")], tol=0.03),
        # (the wartime pieces on the 1:110m land, as the time machine draws: they're shown zoomed out, and the 1:50m
        # islands of the Indies made them three times the size and slow to draw)
        P("occ1942", "Occupied lands", occupied(1943, indochina), [(1942, 1944.5, "occupied")], tol=0.03),
        P("occ1944", "Occupied lands", occupied(1944, indochina), [(1944.5, 1945.1, "occupied")], tol=0.03),  # (Burma and the Philippines still: retaken from early 1945)
        P("occ1945", "Occupied lands", occupied(1945), [(1945.1, SURRENDER, "occupied")], tol=0.03),
    ]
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
