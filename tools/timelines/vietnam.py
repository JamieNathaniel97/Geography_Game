"""Vietnam, 1858–1976 (Timelines.md priority 2, kind C: "French conquest 1858–87; Indochina; division 1954; reunification
1976"): a story on the time machine's world map.

The Franco-Spanish attack (1858); the Treaty of Saigon (1862) and the rest of Cochinchina (1867); the protectorates over
Annam and Tonkin (1884); French Indochina (1887); Japan's troops (1940) and its coup (March 1945), and the famine; the
Democratic Republic of Vietnam (2 September 1945) and France's return south of the 16th parallel; the First Indochina War
(1946–1954), Điện Biên Phủ and the Geneva partition (1954); the Republic of Vietnam (1955); the American war (1965), Tet
(1968), the Paris accords (1973), the fall of Saigon (1975) and reunification (1976).

Shapes: the world map's own Vietnam, split along Natural Earth's provinces (1:10m admin 1, public domain) into French
Cochinchina (its eastern provinces, ceded in 1862, and western, 1867), Annam and Tonkin; approximate, as today's provinces
don't follow the old borders exactly. In 1945–1946 Vietnam is cut at the 16th parallel (France declared its authority
restored south of it on 23 September 1945; in fact it took months to retake), and from 1954 at about 17°N (the line ran
along the Bến Hải River). Cambodia (from 1863) and Laos (from late 1893), the world map's own, are shown as French
protectorates until the Japanese coup of March 1945; not after. 1946–1954 is drawn as one area fought over, without the
shifting lines of control. What the source gets wrong is put right in tools/colonies.py.

Flags (Wikimedia Commons, all public domain): France's; Japan's; the Democratic Republic of Vietnam's of 1945–1955 and its
straighter star from 30 November 1955 (Vietnam's flag since); the yellow flag with three red stripes of the State of
Vietnam and the Republic of Vietnam; and the National Liberation Front's, flown by the Republic of South Vietnam
(1975–1976). No flag is shown for Đại Nam or for Annam and Tonkin.

Facts from English Wikipedia (in the scratchpad's wiki/, in my own words): "French conquest of Vietnam" (the empire of Đại
Nam; Tourane in September 1858, Saigon five months later), "Treaty of Saigon (1862)" (5 June 1862: Emperor Tự Đức ceded
Saigon, Poulo Condor and three provinces), "Cochinchina campaign" (three more provinces in 1867; recognised in 1874),
"Treaty of Huế (1884)" (6 June 1884: the protectorates over Annam and Tonkin, three weeks after the Tientsin Accord, which
in effect renounced China's suzerainty), "Annam (French protectorate)" (the emperors in Huế still nominally ruling Annam
and Tonkin, under French control), "French Indochina" (formed 17 October 1887; Laos added after the 1893 crisis with Siam,
formally on 19 April 1899; Cambodia a protectorate from 1863; Laos and Cambodia independent on 22 October and 9 November
1953), "Tonkin (French protectorate)" (Hanoi its capital, and all Indochina's from 1901), "Japanese occupation of French
Indochina" (22 September 1940, the south only in 1941; the Vichy administration kept, as Japan's puppet; the French
replaced on 9 March 1945), "Empire of Vietnam" (a Japanese-sponsored state), "Vietnamese famine of 1945" (400,000 to 2
million dead), "Proclamation of Independence of the Democratic Republic of Vietnam" (2 September 1945), "First Indochina
War" (19 December 1946 – 11 August 1954; Chinese troops in the north, which acknowledged the DRV, and British in the
south; French authority declared restored south of the 16th parallel on 23 September 1945, and guerrilla war at once;
400,000 to 842,707 killed), "French Cochinchina" (united with Annam and Tonkin in June 1949), "State of Vietnam" (8 March
1949; the former emperor Bảo Đại chief of state), "Battle of Dien Bien Phu" (13 March – 7 May 1954; the war's decisive
battle), "1954 Geneva Conference" (21 July 1954; the 17th parallel), "Vietnamese Demilitarized Zone" (the Bến Hải River),
"South Vietnam" (Diệm's republic, 26 October 1955, after a referendum marred by fraud that deposed Bảo Đại), "Vietnam
War" (the Gulf of Tonkin resolution, which let Johnson build up forces without declaring war; 3,500 Marines near Đà Nẵng
on 8 March 1965; Tet in 1968, a tactical defeat that added to American opposition; talks in Paris from 10 May 1968; the
1973 accords; Saigon's fall on 30 April 1975; 966,000 to 3,010,000 Vietnamese dead), "Republic of South Vietnam" (the
Provisional Revolutionary Government, formed by North Vietnam on 8 June 1969 with Viet Cong delegates; the South's nominal
government from 30 April 1975; merged with the North on 2 July 1976), "Flag of Vietnam" and "Flag of South Vietnam" (2
June 1948).
"""
import functools

from shapely.geometry import Polygon

import tlkit

P = functools.partial(tlkit.piece, clip="110")  # (the time machine's 1:110m land)

TITLE = "Vietnam, 1858–1976"
KIND = "story"
MAP = "world"
GROUP = "country"
SUBJECTS = ["VNM"]
ISLANDS = {(106.4, 8.5, 106.8, 8.9): ["east62", "vn", "south45", "south54"]}  # Côn Đảo, ceded with the eastern provinces
MIN, MAX = 1858, 1976
CREDIT = "Borders: Natural Earth and the app's world map; approximate. Flags: Wikimedia Commons."
NOTE = "Borders are approximate."

# ----- the moments: years with fractions for the month -----
C62 = 1862.43  # the Treaty of Saigon, 5 June 1862
C67 = 1867.5  # the three western provinces, 1867
PROT84 = 1884.43  # the protectorate treaty, 6 June 1884
UNION = 1887.79  # French Indochina, 17 October 1887
JAPAN40 = 1940.73  # Japanese troops enter Indochina, 22 September 1940
JAPAN45 = 1945.19  # Japan's coup against the French, 9 March 1945
DRV45 = 1945.67  # Ho Chi Minh's declaration, 2 September 1945
SAIGON45 = 1945.73  # French forces retake Saigon, 23 September 1945
WAR46 = 1946.97  # the war begins, 19 December 1946
DBP = 1954.35  # Điện Biên Phủ falls, 7 May 1954
GENEVA = 1954.55  # the Geneva conference ends, 21 July 1954
RVN55 = 1955.82  # the Republic of Vietnam, 26 October 1955
FLAG55 = 1955.91  # the DRV's star made straighter, 30 November 1955
MARINES = 1965.18  # US Marines near Đà Nẵng, 8 March 1965
TET = 1968.1  # the Tet Offensive, 1968
PARIS = 1973.1  # the Paris Peace Accords, 1973
SAIGON75 = 1975.33  # Saigon falls, 30 April 1975
REUNIFY = 1976.0  # reunification, 2 July 1976 (as 1976.0: a story's moments can't pass its MAX)

RED, GOLD, BLUE, SLATE, SAGE, CRIMSON = "#c0423a", "#d4a52e", "#3e6fb0", "#7f93b5", "#8fa77a", "#a8343a"
BLUE2, BLUE3, GREY, AMBER, RUST = "#6b8ccf", "#4f73b5", "#8a8a8a", "#c9a227", "#c0623a"

HOLDERS = {
    "dainam": {"n": "Đại Nam (the Nguyễn dynasty's Vietnam)", "short": "Đại Nam", "col": GOLD, "years": "until 1884",
               "note": "The Vietnamese empire of the Nguyễn dynasty. Under the French protectorates from 1884 its emperors, in "
                       "Huế, still nominally ruled Annam and Tonkin."},
    "cochin": {"n": "French Cochinchina", "short": "Cochinchina", "col": BLUE, "flags": [(MIN, "fr")], "years": "1862–1949",
               "cap": "Saigon",
               "note": "Southern Vietnam, a French colony: three provinces from 1862 and three more from 1867. In June 1949 France "
                       "united it with Annam and Tonkin."},
    "annam": {"n": "Annam (a French protectorate)", "short": "Annam", "col": BLUE2, "years": "1884–1945",
              "note": "Central Vietnam, a French protectorate from 6 June 1884. The Nguyễn emperors, in Huế, still nominally "
                      "ruled it and Tonkin, but France was in control."},
    "tonkin": {"n": "Tonkin (a French protectorate)", "short": "Tonkin", "col": BLUE3, "years": "1884–1945", "cap": "Hanoi",
               "note": "Northern Vietnam, a French protectorate from 6 June 1884. Its capital, Hanoi, became the capital of all "
                       "French Indochina in 1901."},
    "khm": {"n": "Cambodia (a French protectorate)", "short": "Cambodia", "col": SLATE, "light": True, "years": "1863–1953",
            "note": "A French protectorate from 1863 and part of French Indochina from 1887; independent on 9 November 1953."},
    "lao": {"n": "Laos (a French protectorate)", "short": "Laos", "col": SAGE, "light": True, "years": "1893–1953",
            "note": "A French protectorate after France's crisis with Siam in 1893, formally added to French Indochina on 19 April "
                    "1899; independent on 22 October 1953."},
    "japan45": {"n": "Under Japanese control", "short": "Under Japan", "col": CRIMSON, "flags": [(MIN, "jp-1870")],
                "years": "March–August 1945",
                "note": "Japan's troops had been in Indochina since September 1940. On 9 March 1945 Japan overthrew the French and "
                        "sponsored a short-lived Empire of Vietnam, until its own surrender in August."},
    "drv45": {"n": "The Democratic Republic of Vietnam", "short": "Democratic Republic of Vietnam", "col": RED,
              "flags": [(MIN, "vn-1945")], "years": "1945–1976", "cap": "Hanoi",
              "note": "Declared by Ho Chi Minh in Hanoi on 2 September 1945. Chinese Nationalist troops, who took the Japanese "
                      "surrender north of the 16th parallel, acknowledged it."},
    "france45": {"n": "French control, declared restored south of the 16th parallel", "short": "French", "col": BLUE,
                 "flags": [(MIN, "fr")], "years": "1945–1946", "cap": "Saigon",
                 "note": "On 23 September 1945 French forces overthrew the Viet Minh's administration in Saigon and declared "
                         "French authority restored south of the 16th parallel, where British troops had taken the Japanese "
                         "surrender. Guerrilla war began at once."},
    "drv": {"n": "North Vietnam (the Democratic Republic of Vietnam)", "short": "North Vietnam", "col": RED,
            "flags": [(MIN, "vn-1945"), (FLAG55, "vn")], "years": "1945–1976", "cap": "Hanoi",
            "note": "After the Geneva conference of 1954 the Democratic Republic of Vietnam ruled the North. Its army took "
                    "Saigon on 30 April 1975, and Vietnam was reunited in 1976.",
            "flagNote": "The star was made straighter on 30 November 1955: Vietnam's flag since."},
    "war46": {"n": "Fought over by France and the Viet Minh", "short": "Fought over", "col": GREY, "light": True, "hatch": True,
              "years": "1946–1954",
              "note": "The First Indochina War, between France (with, from 1949, its State of Vietnam) and the Viet Minh of the "
                      "Democratic Republic. The lines between them shifted, and aren't drawn."},
    "sov": {"n": "The State of Vietnam (South Vietnam)", "short": "State of Vietnam", "col": AMBER, "flags": [(MIN, "rvn")],
            "years": "1949–1955", "cap": "Saigon",
            "note": "Set up by France in 1949, with the former emperor Bảo Đại as chief of state; after 1954 it held the South."},
    "rvn": {"n": "The Republic of Vietnam (South Vietnam)", "short": "South Vietnam", "col": AMBER, "flags": [(MIN, "rvn")],
            "years": "1955–1975", "cap": "Saigon",
            "note": "Proclaimed by Ngô Đình Diệm on 26 October 1955, after a referendum marred by fraud. It fell when Saigon "
                    "was taken on 30 April 1975."},
    "prg": {"n": "The Republic of South Vietnam", "short": "Republic of South Vietnam", "col": RUST, "flags": [(MIN, "prg")],
            "years": "1975–1976", "cap": "Saigon",
            "note": "Formed by North Vietnam on 8 June 1969 as an armed rival government to the Republic of Vietnam, with "
                    "delegates of the Viet Cong (the Provisional Revolutionary Government). After Saigon fell it was the "
                    "South's nominal government, until it merged with the North on 2 July 1976."},
    "srv": {"n": "The Socialist Republic of Vietnam", "short": "Vietnam", "col": RED, "flags": [(MIN, "vn")], "years": "since 1976",
            "cap": "Hanoi", "note": "Vietnam, reunited on 2 July 1976, with its capital in Hanoi."},
}

TONKIN = ["Cao Bằng", "Hà Giang", "Lào Cai", "Lai Chau", "Điện Biên", "Son La", "Yên Bái", "Tuyên Quang", "Đông Bắc",
          "Lạng Sơn", "Quảng Ninh", "Thái Nguyên", "Phú Thọ", "Vĩnh Phúc", "Bắc Giang", "Bắc Ninh", "Ha Noi", "Hải Dương",
          "Hải Phòng", "Đồng Bằng Sông Hồng", "Hà Nam", "Nam Định", "Thái Bình", "Ninh Bình", "Hòa Bình"]
ANNAM = ["Thanh Hóa", "Nghệ An", "Ha Tinh", "Quảng Bình", "Quảng Trị", "Thừa Thiên - Huế", "Đà Nẵng", "Quàng Nam",
         "Quảng Ngãi", "Bình Định", "Phú Yên", "Khánh Hòa", "Ninh Thuận", "Bình Thuận", "Kon Tum", "Gia Lai", "Đắk Lắk",
         "Đắk Nông", "Lâm Đồng"]
# Cochinchina's eastern provinces (Biên Hòa, Gia Định, Định Tường, ceded in 1862) and western (Vĩnh Long, Châu Đốc, Hà Tiên,
# 1867), as today's provinces, roughly
EAST62 = ["Đông Nam Bộ", "Bà Rịa - Vũng Tàu", "Bình Dương", "Bình Phước", "Hồ Chí Minh city", "Tây Ninh", "Long An",
          "Tiền Giang"]
WEST67 = ["An Giang", "Kiên Giang", "Vĩnh Long", "Bến Tre", "Trà Vinh", "Can Tho", "Hau Giang", "Sóc Trăng", "Bạc Liêu",
          "Cà Mau", "Ðong Tháp"]
# the partition line of 1954, at about the 17th parallel (in fact the Bến Hải River, and a straight line west of it)
LINE54 = [(100.0, 16.95), (106.45, 16.95), (106.75, 17.0), (107.15, 17.02), (109.5, 17.02)]
LINE45 = [(100.0, 16.0), (110.0, 16.0)]  # the 16th parallel, where France declared its authority restored in 1945


def _split(whole, parts):
    """{name: shape} of `whole`, cut along `parts` (shapes that roughly cover it): each slice is whole ∩ part, and the
    slivers between them go to the slice each touches most."""
    out = {k: whole.intersection(g) for k, g in parts.items()}
    left = whole.difference(tlkit.union(*out.values()))
    for bit in getattr(left, "geoms", [left]):
        if bit.area < 1e-7:
            continue
        k = max(out, key=lambda k: out[k].intersection(bit.buffer(0.02)).area)
        out[k] = out[k].union(bit)
    return {k: tlkit.polygonal(g) for k, g in out.items()}


@functools.cache
def lands():
    vn = tlkit.country("VNM")
    a1 = lambda names: tlkit.admin1("VNM", names)
    L = _split(vn, {"tonkin": a1(TONKIN), "annam": a1(ANNAM), "east62": a1(EAST62), "west67": a1(WEST67)})
    north_of = lambda line: Polygon(line + [(line[-1][0], 25.0), (line[0][0], 25.0)])
    L["vn"] = vn
    L["north45"] = tlkit.polygonal(vn.intersection(north_of(LINE45)))
    L["south45"] = tlkit.polygonal(vn.difference(north_of(LINE45)))
    L["north54"] = tlkit.polygonal(vn.intersection(north_of(LINE54)))
    L["south54"] = tlkit.polygonal(vn.difference(north_of(LINE54)))
    from colonies import siamese_cambodia  # (it reads this story too)
    L["khm07"], L["lao"] = siamese_cambodia(), tlkit.country("LAO")
    L["khm"] = tlkit.polygonal(tlkit.country("KHM").difference(L["khm07"]))
    return L


def pieces():
    L = lands()
    return [
        # 1858–1945: Đại Nam, taken piece by piece
        P("east62", "Eastern Cochinchina (Biên Hòa, Gia Định and Định Tường)", L["east62"],
          [(MIN, C62, "dainam"), (C62, JAPAN45, "cochin")], tol=0.02),
        P("west67", "Western Cochinchina (Vĩnh Long, Châu Đốc and Hà Tiên)", L["west67"],
          [(MIN, C67, "dainam"), (C67, JAPAN45, "cochin")], tol=0.02),
        P("annam", "Annam (central Vietnam)", L["annam"], [(MIN, PROT84, "dainam"), (PROT84, JAPAN45, "annam")], tol=0.02),
        P("tonkin", "Tonkin (northern Vietnam)", L["tonkin"], [(MIN, PROT84, "dainam"), (PROT84, JAPAN45, "tonkin")], tol=0.02),
        P("khm", "Cambodia", L["khm"], [(1863.5, JAPAN45, "khm")], tol=0.03),
        P("khm07", "North-western Cambodia, with Angkor", L["khm07"], [(1907.25, JAPAN45, "khm")], tol=0.03, from_="Siam, which gave it back in 1907."),
        P("lao", "Laos", L["lao"], [(1893.8, JAPAN45, "lao")], tol=0.03),
        # 1945–1976
        P("vn", "Vietnam", L["vn"], [(JAPAN45, DRV45, "japan45"), (DRV45, SAIGON45, "drv45"), (WAR46, GENEVA, "war46"),
                                     (REUNIFY, None, "srv")], tol=0.02),
        P("north45", "Vietnam north of the 16th parallel", L["north45"], [(SAIGON45, WAR46, "drv45")], tol=0.02,
          from_="Under Japanese control from 9 March 1945."),
        P("south45", "Vietnam south of the 16th parallel", L["south45"], [(SAIGON45, WAR46, "france45")], tol=0.02,
          from_="Under Japanese control from 9 March 1945; the Viet Minh's administration held Saigon until 23 September."),
        P("north54", "North Vietnam", L["north54"], [(GENEVA, REUNIFY, "drv")], tol=0.02,
          from_="Fought over in the First Indochina War, 1946–1954."),
        P("south54", "South Vietnam", L["south54"], [(GENEVA, RVN55, "sov"), (RVN55, SAIGON75, "rvn"), (SAIGON75, REUNIFY, "prg")],
          tol=0.02, from_="Fought over in the First Indochina War, 1946–1954."),
    ]


# the cameras: tlkit.view fits a box (w, s, e, n) above the caption
V = tlkit.view
V_VN = V(101.2, 8.2, 110.4, 23.6)  # Vietnam
V_INDO = V(99.2, 8.2, 111.0, 23.6)  # French Indochina
S = lambda y, t, v, m=(), **k: {"y": y, "t": t, "v": list(v), "m": [list(x) for x in m], **k}
HANOI, SAIGON, HUE, DANANG = (105.85, 21.03), (106.70, 10.78), (107.59, 16.46), (108.22, 16.05)
STOPS = [
    S(MIN, "France and Spain attack Vietnam, then called Đại Nam, at Tourane (Đà Nẵng) in September 1858, and take Saigon five "
           "months later.",
      V_VN, [("battle", *DANANG, "Tourane"), ("battle", *SAIGON, "Saigon")]),
    S(C62, "Emperor Tự Đức gives France Saigon, the island of Poulo Condor and three southern provinces in the Treaty of Saigon "
           "(5 June 1862).",
      V_VN, [("treaty", *SAIGON, "Saigon"), ("label", 106.6, 8.69, "Poulo Condor")]),
    S(C67, "France takes the three western provinces of the south (1867), completing its colony of Cochinchina; the emperor "
           "accepts the loss in 1874.",
      V_VN, [("city", *SAIGON, "Saigon")]),
    S(PROT84, "France makes Annam and Tonkin protectorates (6 June 1884), three weeks after an accord in which China in effect "
              "gives up its old overlordship of Vietnam.",
      V_VN, [("treaty", *HUE, "Huế"), ("city", *HANOI, "Hanoi")]),
    S(UNION, "France joins Cochinchina, Annam, Tonkin and Cambodia into French Indochina (17 October 1887); Laos is added after "
             "1893.",
      V_INDO, [("city", *HANOI, "Hanoi"), ("city", *SAIGON, "Saigon")]),
    S(JAPAN40, "Japanese troops enter northern Indochina (22 September 1940) and the south in 1941, but Vichy France's colonial "
               "government stays in place, as Japan's puppet.",
      V_INDO, [("city", *HANOI, "Hanoi")]),
    S(JAPAN45, "Japan overthrows the French (9 March 1945) and sponsors an Empire of Vietnam. A famine in the north kills 400,000 "
               "to 2 million people in 1944–1945.",
      V_VN, [("city", *HANOI, "Hanoi")]),
    S(SAIGON45, "Japan surrenders. Ho Chi Minh declares the Democratic Republic of Vietnam in Hanoi (2 September 1945); on 23 "
                "September France retakes Saigon and claims the south.",
      V_VN, [("capital", *HANOI, "Hanoi"), ("city", *SAIGON, "Saigon"), ("label", 107.3, 16.15, "16th parallel")]),
    S(WAR46, "War between France and the Viet Minh begins (19 December 1946). In 1949 France sets up the State of Vietnam, "
             "headed by the former emperor Bảo Đại.",
      V_VN, [("city", *HANOI, "Hanoi"), ("city", *SAIGON, "Saigon")]),
    S(DBP, "The French lose the war's decisive battle, at Điện Biên Phủ (7 May 1954), after a siege of nearly two months.",
      V_VN, [("battle", 103.02, 21.39, "Điện Biên Phủ")]),
    S(GENEVA, "The Geneva conference (21 July 1954) ends a war that killed 400,000 to 840,000 people, and splits Vietnam at the "
              "17th parallel until elections planned for 1956.",
      V_VN, [("capital", *HANOI, "Hanoi"), ("capital", *SAIGON, "Saigon"), ("label", 106.4, 17.3, "17th parallel")]),
    S(RVN55, "In the South, Ngô Đình Diệm deposes Bảo Đại in a referendum marred by fraud and proclaims the Republic of Vietnam "
             "(26 October 1955). The 1956 elections never take place.",
      V_VN, [("capital", *SAIGON, "Saigon"), ("capital", *HANOI, "Hanoi")]),
    S(MARINES, "After the Gulf of Tonkin incident (1964), Congress lets President Johnson build up US forces without declaring "
               "war; 3,500 Marines land near Đà Nẵng on 8 March 1965.",
      V_VN, [("city", *DANANG, "Đà Nẵng"), ("capital", *SAIGON, "Saigon")]),
    S(TET, "The communists' Tet Offensive (1968) fails on the battlefield but adds to growing American opposition to the war; "
           "peace talks begin in Paris in May.",
      V_VN, [("city", *SAIGON, "Saigon"), ("city", *HUE, "Huế")]),
    S(PARIS, "The Paris Peace Accords (1973): the last American troops leave, but the war between North and South goes on.",
      V_VN, [("capital", *SAIGON, "Saigon"), ("capital", *HANOI, "Hanoi")]),
    S(SAIGON75, "North Vietnam's army takes Saigon (30 April 1975), and the war ends. 966,000 to 3 million Vietnamese died in it.",
      V_VN, [("battle", *SAIGON, "Saigon")]),
    S(REUNIFY, "Vietnam is reunified as the Socialist Republic of Vietnam (2 July 1976), with its capital in Hanoi.",
      V_VN, [("capital", *HANOI, "Hanoi"), ("city", *SAIGON, "Saigon")]),
]
