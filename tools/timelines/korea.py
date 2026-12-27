"""Korea, 1910–1953 (Timelines.md priority 2, kind C: "Japanese rule 1910; division at the 38th parallel 1945; the war's
fronts 1950–53 (four keyframes); the 1953 line"): a story on the time machine's world map.

The Korean Empire under Japan's protectorate (1905–1910); annexation (1910); the March 1st Movement (1919); the war
mobilisation (from 1939); Japan's surrender and the Soviet and US zones at the 38th parallel (1945); the two states
(1948); the Korean War: the invasion (June 1950), the Pusan Perimeter (August–September 1950), the UN advance towards
the Yalu and China's entry (October–November 1950), Seoul's second fall (January 1951), the front near the 38th parallel
and the talks (from July 1951); and the armistice (27 July 1953).

Shapes: the world map's own South and North Korea (Natural Earth, as the app draws them). Korea until 1945 is the two
together; 1945–1950 they are split along the 38th parallel; the war's front lines are hand-drawn and approximate (the
Pusan Perimeter along the Naktong River from Masan to Waegwan, then through the mountains to Yongdok; the UN's furthest
advance in late November 1950, from north of the Chongchon River to the Chosin Reservoir, Hyesan on the Yalu and
Chongjin; and Line D, from Pyeongtaek through Wonju to Samcheok, in January 1951). From July 1951 the front is drawn
as the armistice line, today's border on the world map, which it was close to. Jeju is the South's throughout.

Flags (Wikimedia Commons, all public domain): the Korean Empire's, Japan's, the Soviet Union's (1936–1955), the United
States' 48-star flag, South Korea's as standardised in 1949, and North Korea's of 1948–1992 (Commons' "Flag of North
Korea.svg" is now the flag of 2026).

Facts from English Wikipedia (in the scratchpad's wiki/, in my own words): "Korean Empire" (Gojong crowned emperor in
October 1897), "Japan–Korea Treaty of 1905" (in effect 17 November 1905), "Japan–Korea Treaty of 1910" (signed 22
August, in effect 29 August 1910), "Korea under Japanese rule" (the Governor-General of Chōsen in Keijō; some 5.4
million Koreans mobilised from 1939; about 450,000 men sent to Japan), "Comfort women" (most historians' range,
20,000–200,000, mostly from Korea and China), "March 1st Movement" (553 killed by Japan's report; 7,509 by a Korean
estimate of 1920), "Division of Korea" (Rusk and Bonesteel's 38th parallel, 10 August 1945, on a National Geographic
map; US troops in Seoul on 8 September; Syngman Rhee's government on 15 August 1948), "Flag of North Korea" (adopted 8
September 1948), "Korean War" (25 June 1950 – 27 July 1953; Seoul taken on 28 June; Inchon on 15 September; Pyongyang
taken on 19 October; China's army across the Yalu on 19 October; Seoul's second fall on 4 January 1951, retaken on 14
March; talks at Kaesong from 10 July 1951; both states claiming to be the only lawful government of all Korea; about a
million military deaths and 1.5 to 3 million civilian deaths), "Pusan Perimeter" (six weeks of fighting; Masan,
Waegwan, Yongdok), "Third Battle of Seoul" (Line D) and "Korean Armistice Agreement" (a demarcation line and a
demilitarised zone; no peace treaty has been signed).
"""
import functools

from shapely.geometry import Polygon, box

import tlkit

P = functools.partial(tlkit.piece, clip="110")  # (the time machine's 1:110m land)

TITLE = "Korea, 1910–1953"
KIND = "story"
MAP = "world"
GROUP = "country"
SUBJECTS = ["KOR", "PRK"]
# (Jeju was never taken by North Korea; it's nearest to land that was: tools/storycoast.py)
ISLANDS = {(126.0, 33.0, 127.1, 33.7): ["korea", "s38", "pusan_s", "nov_s", "jan_s", "kr"],
           (130.7, 37.4, 131.0, 37.6): (129.1, 35.3)}  # (Ulleungdo, which the North never held: with Busan)
MIN, MAX = 1910, 1953
CREDIT = "Borders: Natural Earth and the app's world map; front lines approximate. Flags: Wikimedia Commons."
NOTE = "Borders and front lines are approximate."

# ----- the moments: years with fractions for the month -----
ANNEX = 1910.66  # the annexation treaty in effect, 29 August 1910
MARCH1 = 1919.17  # the declaration of independence, 1 March 1919
WAR39 = 1939.5  # the war mobilisation, from 1939
LIBERATION = 1945.62  # Japan's surrender, 15 August 1945
STATES = 1948.69  # the North's state, September 1948 (the South's on 15 August)
INVASION = 1950.48  # North Korea invades, 25 June 1950
PUSAN = 1950.6  # the Pusan Perimeter, early August 1950
ADVANCE = 1950.89  # the UN's furthest advance, late November 1950
JAN51 = 1951.02  # Seoul's second fall, 4 January 1951
TALKS = 1951.52  # the talks at Kaesong, 10 July 1951
ARMISTICE = 1953.0  # the armistice, 27 July 1953 (as 1953.0: a story's moments can't pass its MAX)

RED, BLUE, PURPLE, CRIMSON = "#c0423a", "#3e6fb0", "#8e5ea2", "#a8343a"
SOVRED, USBLUE, WARRED, WARBLUE = "#b85a4f", "#5b84bd", "#d0604f", "#5b8fd1"

HOLDERS = {
    "empire": {"n": "The Korean Empire", "short": "Korea", "col": PURPLE, "flags": [(MIN, "korea-1899")], "years": "1897–1910",
               "cap": "Seoul",
               "note": "Korea's last monarchy: King Gojong of the Joseon dynasty took the title of emperor in October 1897. "
                       "Japan made it a protectorate in November 1905, taking control of its foreign affairs."},
    "japan": {"n": "Korea under Japanese rule (Chōsen)", "short": "Japanese Korea", "col": CRIMSON, "flags": [(MIN, "jp-1870")],
              "years": "1910–1945", "cap": "Keijō (Seoul)",
              "note": "A colony of Japan, ruled by a Japanese governor-general from Keijō (Seoul), until Japan's surrender in "
                      "August 1945."},
    "sovzone": {"n": "The Soviet zone (north of the 38th parallel)", "short": "Soviet zone", "col": SOVRED, "flags": [(MIN, "su-1936")],
                "years": "1945–1948", "cap": "Pyongyang",
                "note": "Occupied by the Soviet army from August 1945. Kim Il Sung, backed by the Soviets, rose to lead it."},
    "uszone": {"n": "The US zone (south of the 38th parallel)", "short": "US zone", "col": USBLUE, "flags": [(MIN, "us-1912")],
               "years": "1945–1948", "cap": "Seoul",
               "note": "Run by the US Army from September 1945, with Seoul and nearly two-thirds of Korea's people (16 million, "
                       "to 9 million in the north), until the Republic of Korea took over in August 1948."},
    "rok": {"n": "South Korea (the Republic of Korea)", "short": "South Korea", "col": BLUE, "flags": [(MIN, "kr-1949")],
            "years": "since 1948", "cap": "Seoul",
            "note": "Founded on 15 August 1948, after UN-supervised elections held only in the south; its first president "
                    "was Syngman Rhee. It claimed to be the only lawful government of all Korea.",
            "flagNote": "The flag as set out by law in October 1949 (its exact dimensions were fixed in 1984)."},
    "dprk": {"n": "North Korea (the Democratic People's Republic of Korea)", "short": "North Korea", "col": RED,
             "flags": [(MIN, "kp-1948")], "years": "since 1948", "cap": "Pyongyang",
             "note": "Founded in September 1948 under Kim Il Sung, with Soviet backing. It claimed to be the only lawful "
                     "government of all Korea.",
             "flagNote": "The flag adopted on 8 September 1948."},
    "southwar": {"n": "Held by South Korea and the UN forces", "short": "South Korea and the UN", "col": WARBLUE,
                 "flags": [(MIN, "kr-1949")], "years": "1950–1953",
                 "note": "Land held by South Korea's army and the UN forces sent to defend it, led by the United States. The "
                         "front lines are approximate."},
    "northwar": {"n": "Held by North Korea and China's forces", "short": "North Korea and China", "col": WARRED,
                 "flags": [(MIN, "kp-1948")], "years": "1950–1953",
                 "note": "Land held by North Korea's army and, from October 1950, China's People's Volunteer Army; 72,000 Soviet "
                         "troops, 5,000 of them pilots, served along the Yalu. The front lines are approximate."},
}


def _south_of(line):
    """The land south of a front line drawn west to east across the peninsula (past both coasts)."""
    (x0, y0), (x1, y1) = line[0], line[-1]
    return Polygon(line + [(x1, 32.0), (x0, 32.0)])


PARALLEL = [(123.0, 38.0), (132.0, 38.0)]
# the Pusan Perimeter, early August 1950: Masan, up the Naktong to Waegwan, then through the mountains to Yongdok
PUSAN_LINE = [(128.2, 34.4), (128.35, 35.1), (128.47, 35.4), (128.42, 35.72), (128.38, 36.0), (128.62, 36.3), (129.0, 36.45),
              (129.38, 36.42), (132.0, 36.42)]
JEJU = box(125.9, 33.0, 127.1, 33.7)
# the UN's furthest advance, late November 1950: north of the Chongchon, the Chosin Reservoir, Hyesan, Chongjin
NOV_LINE = [(123.0, 39.85), (124.9, 39.9), (125.5, 40.0), (126.2, 40.05), (126.8, 40.15), (127.15, 40.45), (127.5, 40.75),
            (128.2, 41.45), (128.9, 41.55), (129.6, 41.78), (132.0, 41.78)]
# Line D, January 1951: Pyeongtaek, Anseong, Wonju, Samcheok
JAN_LINE = [(123.0, 36.95), (126.85, 37.0), (127.25, 37.05), (127.6, 37.15), (127.95, 37.3), (128.5, 37.4), (129.17, 37.45),
            (132.0, 37.45)]


@functools.cache
def lands():
    kr, kp = tlkit.country("KOR"), tlkit.country("PRK")
    pen = tlkit.union(kr, kp)
    cut = lambda poly: (tlkit.polygonal(pen.intersection(poly)), tlkit.polygonal(pen.difference(poly)))
    L = {"pen": pen, "kr": kr, "kp": kp}
    L["s38"], L["n38"] = cut(_south_of(PARALLEL))
    L["pusan_s"], L["pusan_n"] = cut(_south_of(PUSAN_LINE).union(JEJU))
    L["nov_s"], L["nov_n"] = cut(_south_of(NOV_LINE))
    L["jan_s"], L["jan_n"] = cut(_south_of(JAN_LINE))
    return L


def pieces():
    L = lands()
    return [
        P("korea", "Korea", L["pen"], [(1897.8, ANNEX, "empire"), (ANNEX, LIBERATION, "japan")], tol=0.02,
          from_="The Joseon kingdom, which King Gojong renamed the Korean Empire in 1897."),
        P("n38", "Korea north of the 38th parallel", L["n38"], [(LIBERATION, STATES, "sovzone"), (STATES, PUSAN, "dprk")], tol=0.02,
          from_="Part of Korea under Japanese rule until August 1945."),
        P("s38", "Korea south of the 38th parallel", L["s38"], [(LIBERATION, STATES, "uszone"), (STATES, PUSAN, "rok")], tol=0.02,
          from_="Part of Korea under Japanese rule until August 1945."),
        P("pusan_s", "The Pusan Perimeter (approximate)", L["pusan_s"], [(PUSAN, ADVANCE, "southwar")], tol=0.02),
        P("pusan_n", "Korea outside the Pusan Perimeter", L["pusan_n"], [(PUSAN, ADVANCE, "northwar")], tol=0.02),
        P("nov_s", "Land taken in the UN advance (approximate)", L["nov_s"], [(ADVANCE, JAN51, "southwar")], tol=0.02),
        P("nov_n", "The far north, still held by North Korea", L["nov_n"], [(ADVANCE, JAN51, "northwar")], tol=0.02),
        P("jan_s", "South of the front, January 1951 (approximate)", L["jan_s"], [(JAN51, TALKS, "southwar")], tol=0.02),
        P("jan_n", "North of the front, January 1951", L["jan_n"], [(JAN51, TALKS, "northwar")], tol=0.02),
        P("kr", "South Korea", L["kr"], [(TALKS, ARMISTICE, "southwar"), (ARMISTICE, None, "rok")], tol=0.02,
          from_="South of the armistice line of 27 July 1953."),
        P("kp", "North Korea", L["kp"], [(TALKS, ARMISTICE, "northwar"), (ARMISTICE, None, "dprk")], tol=0.02,
          from_="North of the armistice line of 27 July 1953."),
    ]


# the cameras: tlkit.view fits a box (w, s, e, n) above the caption
V = tlkit.view
V_REGION = V(117.0, 29.0, 146.0, 46.0)  # Korea between China, Russia and Japan
V_KOREA = V(123.6, 33.0, 131.4, 43.0)  # the peninsula
S = lambda y, t, v, m=(), **k: {"y": y, "t": t, "v": list(v), "m": [list(x) for x in m], **k}
SEOUL, PYONGYANG, BUSAN, TOKYO = (126.98, 37.57), (125.75, 39.03), (129.08, 35.18), (139.69, 35.69)
STOPS = [
    S(MIN, "Korea, an empire since 1897, has been a Japanese protectorate since November 1905, when Japan took control of its "
           "foreign affairs.",
      V_REGION, [("capital", *SEOUL, "Seoul"), ("capital", *TOKYO, "Tokyo")]),
    S(ANNEX, "Japan annexes Korea (29 August 1910). For 35 years a Japanese governor-general rules it as a colony.",
      V_REGION, [("capital", *SEOUL, "Keijō (Seoul)"), ("capital", *TOKYO, "Tokyo")]),
    S(MARCH1, "On 1 March 1919 Koreans declare independence in peaceful protests across the country. Japan crushes them: 553 "
              "killed by its own count, 7,509 by a Korean one.",
      V_KOREA, [("city", *SEOUL, "Seoul")]),
    S(WAR39, "From 1939 Japan's war mobilises some 5.4 million Koreans: about 450,000 men are sent to work in Japan, and women "
             "are forced into military brothels as \"comfort women\".",
      V_KOREA, [("city", *SEOUL, "Seoul")]),
    S(LIBERATION, "Japan surrenders (15 August 1945). Soviet troops occupy the north and US troops the south, split at the "
                  "38th parallel, a line two US officers chose on a National Geographic map.",
      V_KOREA, [("city", *SEOUL, "Seoul"), ("city", *PYONGYANG, "Pyongyang"), ("label", 128.75, 38.22, "38th parallel")]),
    S(STATES, "Two states are founded in 1948, each claiming to be the only lawful government of all Korea: the Republic of "
              "Korea in the south (15 August) and the North's Democratic People's Republic.",
      V_KOREA, [("capital", *SEOUL, "Seoul"), ("capital", *PYONGYANG, "Pyongyang")]),
    S(INVASION, "North Korea invades the South (25 June 1950) and takes Seoul three days later. The UN sends forces to defend "
                "the South, led by the United States.",
      V_KOREA, [("battle", *SEOUL, "Seoul"), ("capital", *PYONGYANG, "Pyongyang")]),
    S(PUSAN, "By early August the South and its allies hold only the Pusan Perimeter in the south-east, behind the Naktong "
             "River, and fight off North Korean attacks there for six weeks.",
      V_KOREA, [("city", *BUSAN, "Busan"), ("battle", 128.6, 35.87, "Taegu")]),
    S(ADVANCE, "UN forces land at Inchon (15 September), retake Seoul and push north, taking Pyongyang on 19 October. As "
               "they near the Yalu, China's border, China enters the war.",
      V_KOREA, [("battle", 126.63, 37.47, "Inchon"), ("city", *PYONGYANG, "Pyongyang"), ("label", 125.6, 40.55, "Yalu")]),
    S(JAN51, "China's offensives drive the UN forces back south of the 38th parallel, and Seoul falls a second time on 4 "
             "January 1951.",
      V_KOREA, [("battle", *SEOUL, "Seoul")]),
    S(TALKS, "The UN retakes Seoul on 14 March 1951, and the front settles near the 38th parallel. Talks begin at Kaesong on "
             "10 July 1951; the fighting goes on for two more years.",
      V_KOREA, [("treaty", 126.55, 37.97, "Kaesong"), ("city", *SEOUL, "Seoul")]),
    S(ARMISTICE, "An armistice (27 July 1953) ends the fighting along the front, with a demilitarised zone; no peace treaty "
                 "follows. About a million soldiers and 1.5 to 3 million civilians died.",
      V_KOREA, [("treaty", 126.68, 37.96, "Panmunjom"), ("capital", *SEOUL, "Seoul"), ("capital", *PYONGYANG, "Pyongyang")]),
]
