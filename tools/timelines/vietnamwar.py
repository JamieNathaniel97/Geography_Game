"""The Vietnam War, 1955–1975 (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines.

Shapes: today's Vietnam (cut along the 17th parallel), Laos and Cambodia on the world map. It was a guerrilla war with no front line until 1972: the lands of the Viet Cong in the South, and the
strips of Laos and Cambodia that the Ho Chi Minh trail ran through, are drawn by hand and very rough. The lines of 1972 and 1975 are by hand too, from the towns each ran by.

Facts: English Wikipedia, in my own words, read 2026-12-29: "Vietnam War" (970,000 to 3 million Vietnamese, 275,000 to 310,000 Cambodians, 20,000 to 62,000 Laotians and 58,220 Americans dead; two million tons of bombs on Laos), "1954 Geneva Conference", "Ho Chi Minh trail", "Gulf of Tonkin
incident" (the attack of 4 August 1964 didn't happen), "Tet Offensive" (77,000 to 85,000 troops, more than 100 towns and cities), "My Lai massacre" (347 to 504 dead), "Massacre at Huế" (some 2,800), "Operation Menu", "Easter Offensive", "1975 spring offensive", "Fall of Saigon", "Vietnamese
boat people" (almost 800,000 reached other countries by boat, 1975–1995; 200,000 to 250,000 died at sea by the UN's estimate).
"""
import functools

import shapely

import tlkit
from warstory import War, arrow, both, c, cut, ship, soft, spans, spot, stop, zone

TITLE = "The Vietnam War, 1955–1975"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "vietnam"
MIN, MAX = 1954, 1976
CREDIT = "Borders: the app's world map (Natural Earth); front lines and guerrilla areas by hand, approximate. Flags: Wikimedia Commons."
NOTE = "Who held what is approximate."
OFF_FRONT = {"Saigon", "Gulf of Tonkin", "Huế"}

W = War(
    a={"n": "South Vietnam and the United States", "by": "the South and the US", "short": "South Vietnam and the US", "col": "#4a78c8", "note": "The Republic of Vietnam, with American troops from 1965 to 1973, and soldiers from South Korea, Thailand, Australia, New Zealand and the Philippines."},
    b={"n": "North Vietnam and the Viet Cong", "by": "the North and the Viet Cong", "short": "North Vietnam and the Viet Cong", "col": "#c0503f", "note": "The Democratic Republic of Vietnam, led by Ho Chi Minh until he died in 1969, and the guerrillas of the South, armed by the Soviet Union and China."},
    others={"l": {"n": "Laos", "col": "#b59a5a", "note": "Neutral on paper, but fought over in a civil war of its own, and bombed more heavily than any country before or since. The Communist Pathet Lao took power in December 1975."},
            "k": {"n": "Cambodia", "col": "#8a7fb8", "note": "Neutral under Norodom Sihanouk until 1970, then at war. The Khmer Rouge took Phnom Penh on 17 April 1975, and 1.5 to 2 million people died under their rule."}})
HOLDERS = W.HOLDERS
P = shapely.Polygon

# where the guerrillas ruled the villages by the middle of the 1960s, very roughly
VC = [P([(104.5, 8.4), (104.7, 9.3), (105.0, 9.9), (105.35, 9.75), (105.45, 9.2), (105.1, 8.5)]), P([(105.3, 10.95), (105.5, 10.5), (105.95, 10.45), (106.05, 10.8), (105.8, 11.0)]), spot(106.3, 10.05, 0.25, 0.8),
      P([(105.7, 11.8), (106.3, 11.9), (107.0, 11.9), (107.4, 11.5), (107.1, 11.2), (106.6, 11.15), (106.2, 11.3), (105.7, 11.3)]), P([(108.0, 15.4), (108.6, 15.4), (108.9, 14.9), (108.95, 14.2), (108.6, 13.8), (108.2, 14.4)]),
      P([(108.6, 13.3), (109.1, 13.3), (109.1, 12.9), (108.6, 12.9)]), P([(106.4, 16.95), (107.0, 16.7), (107.3, 16.2), (107.7, 15.6), (107.9, 14.9), (107.75, 14.3), (107.2, 14.3), (107.2, 15.6), (106.6, 16.4)])]
TRAIL_L = P([(104.6, 18.6), (105.3, 17.9), (106.0, 17.1), (106.6, 16.5), (107.6, 15.8), (107.7, 14.4), (106.6, 14.2), (106.3, 15.0), (106.1, 15.9), (105.5, 16.7), (104.8, 17.6), (104.2, 18.2)])
PATHET = P([(101.5, 22.8), (102.2, 21.6), (103.0, 20.6), (103.1, 19.6), (103.8, 19.1), (105.6, 18.6), (105.4, 20.5), (103.4, 21.5), (102.4, 22.9)])
TRAIL_K = P([(107.8, 14.7), (106.4, 14.7), (106.3, 13.6), (106.3, 12.5), (105.7, 12.1), (105.5, 11.2), (105.0, 11.0), (105.0, 10.7), (106.4, 10.7), (106.4, 11.8), (107.8, 12.3)])
EASTK = P([(108, 15), (103.4, 14.8), (103.6, 13.6), (104.6, 13.2), (105.3, 12.2), (105.7, 11.3), (105.3, 10.6), (106.5, 10.6), (108, 12)])
# the lines of 1972 (June) and of the ceasefire of January 1973: the North's army inside the South, along the western border
L72 = [(107.45, 16.85), (107.2, 16.62), (107.15, 16.3), (107.45, 15.95), (107.75, 15.5), (107.95, 15.0), (107.85, 14.6), (107.75, 14.35), (107.6, 13.9), (107.5, 13.2), (107.4, 12.6), (107.2, 12.1), (106.85, 11.75), (106.6, 11.62), (106.2, 11.55), (105.8, 11.35), (105.2, 11.3)]
L73 = [(107.4, 16.98), (107.12, 16.75), (107.15, 16.3), (107.45, 15.95), (107.75, 15.5), (107.95, 15.0), (107.9, 14.6), (107.6, 14.35), (107.55, 13.9), (107.5, 13.2), (107.4, 12.6), (107.1, 12.1), (106.8, 11.8), (106.4, 11.6), (106.2, 11.5), (105.8, 11.35), (105.2, 11.3)]
WEST = [(103, 11.5), (103, 18), (107.6, 18)]
# the end of March 1975: only the south and the delta are left
L75 = [(110.2, 12.75), (109.2, 12.7), (108.7, 12.45), (108.2, 11.95), (107.7, 11.75), (107.2, 11.55), (106.7, 11.45), (106.3, 11.4), (105.9, 11.15), (105.3, 11.0)]


@functools.cache
def war():
    vn, la, kh = c("VNM"), c("LAO"), c("KHM")
    north = zone([(106.2, 17.0), (106.7, 17.0), (107.1, 17.02), (109.5, 17.4)], (109.5, 24), (100, 24), (100, 17), smooth=0)
    W.home("b", both(vn, north))
    W.home("a", cut(vn, north), None, 1975.33)
    W.home("b", vn, 1975.33)
    W.other("l", la)
    W.other("k", kh)
    U = tlkit.union
    vc = U(*[soft(g, 0.12) for g in VC])
    south = cut(vn, north)
    early = U(soft(VC[0], .12), soft(VC[3], .12), soft(VC[1], .1))
    W.take("b", both(south, early), 1960.5, 1964.5)
    W.take("b", both(south, vc), 1964.5, 1975.2)
    W.take("b", both(la, U(soft(TRAIL_L, .15), soft(PATHET, .15))), 1960.5)
    W.take("b", both(kh, soft(TRAIL_K, .15)), 1965.0, 1970.45)
    W.take("b", both(kh, soft(EASTK, .15)), 1970.45, 1975.2)
    W.take("b", both(south, zone(L72, *WEST)), 1972.2, 1972.75)
    W.take("b", both(south, zone(L73, *WEST)), 1972.75, 1975.2)
    W.take("b", both(south, U(zone(L75, (103, 11.0), (103, 18), (110.2, 18)), soft(VC[0], .12), VC[2])), 1975.2, 1975.33)
    W.take("k", kh, 1975.33)
    W.take("l", cut(la, U(soft(TRAIL_L, .15), soft(PATHET, .15))), 1960.0)
    W.take("l", la, 1975.33)
    return W


V = tlkit.view
V_ALL, V_S, V_MID, V_N = V(101.6, 8.4, 110.2, 22.8), V(103.8, 8.4, 110.0, 17.6), V(104.6, 13.6, 110.0, 18.2), V(102.6, 15.8, 110.0, 22.8)
B = "battle"
SAI, HAN, HUE, DAN = ("capital", 106.7, 10.78, "Saigon"), ("capital", 105.85, 21.03, "Hanoi"), ("city", 107.58, 16.46, "Huế"), ("city", 108.2, 16.06, "Da Nang")
STOPS = [
    stop(1954.6, "In 1954 France leaves Vietnam. It's split along the 17th parallel, for two years, until a vote. The vote is never held: a Communist state stays in the north, an anti-Communist one in the south.", V_ALL,
         [HAN, SAI, ("flag", 104.6, 21.7, "vn-1945"), ("flag", 108.3, 12.6, "rvn")]),
    stop(1960.9, "In the South a rising begins against president Ngo Dinh Diem. The North helps the rebels, the Viet Cong. Men and weapons come down paths through Laos: the Ho Chi Minh trail.", V_ALL,
         [HAN, SAI]),
    stop(1964.62, "In August 1964 the United States says that the North's boats have attacked its ships twice. The second attack never happened. Congress lets president Johnson go to war.", V_N,
         [(B, 107.3, 19.7, "Gulf of Tonkin"), HAN, HUE]),
    stop(1965.9, "American marines land at Da Nang in March 1965. By 1968 more than 500,000 Americans are there. Their aircraft bomb the North, and drop two million tons of bombs on Laos.", V_ALL,
         [DAN, HAN, SAI]),
    stop(1968.09, "On 30 January 1968, at the New Year holiday, Tet, some 80,000 troops attack more than 100 towns at once. They're beaten back, but fewer Americans now believe that the war can be won.", V_S,
         [(B, 107.58, 16.46, "Huế"), (B, 106.7, 10.78, "Saigon"), ("city", 106.73, 16.62, "Khe Sanh")]),
    stop(1968.21, "Civilians suffer most. In Huế the Communists execute some 2,800 townspeople and prisoners. At My Lai, on 16 March, American soldiers murder between 347 and 504 villagers.", V_MID,
         [HUE, ("city", 108.87, 15.18, "My Lai")]),
    stop(1970.4, "The United States has bombed Cambodia in secret since 1969. In April 1970 its troops go in, to destroy the Communists' bases. At home, hundreds of thousands march against the war.", V(102.4, 8.4, 109.6, 15.2),
         [SAI, ("capital", 104.92, 11.56, "Phnom Penh")]),
    stop(1972.4, "Most Americans have gone home. In spring 1972 the North attacks with tanks, in three places. The South, with American bombers above it, holds on, but loses land in the west.", V_S,
         [(B, 107.19, 16.75, "Quảng Trị"), (B, 108.0, 14.35, "Kontum"), (B, 106.61, 11.65, "An Lộc"), SAI]),
    stop(1973.1, "In January 1973 a peace is signed in Paris, and the last American troops leave. The North's army stays where it is in the South, and soon both sides are fighting again.", V_S,
         [SAI, DAN]),
    stop(1975.25, "In March 1975 the North takes Buôn Ma Thuột. The South's army tries to pull back to the coast, and falls apart. Huế and Da Nang are lost by the end of the month.", V_S,
         [(B, 108.05, 12.67, "Buôn Ma Thuột"), HUE, DAN, SAI]),
    stop(1975.34, "On 30 April 1975 tanks break through the gates of the palace in Saigon. The last Americans have left by helicopter. Vietnam is one country, under the Communists.", V_S,
         [SAI, ("city", 107.08, 10.35, "Vũng Tàu")]),
    stop(1975.95, "Between 1 and 3 million Vietnamese have died, some 300,000 Cambodians, 58,220 Americans. In 20 years 800,000 people flee by boat and arrive; 200,000 or more die at sea.", V_ALL,
         [HAN, ("city", 106.7, 10.78, "Ho Chi Minh City")]),
]
BRIEFS = """
Vietnam is split in two
The Viet Cong rise in the South
The Gulf of Tonkin
American troops arrive
The Tet Offensive
Huế and My Lai
The war goes into Cambodia
The Easter Offensive
Peace on paper
The South falls apart
Saigon falls
What it cost
"""
MOMENTS = [s["y"] for s in STOPS]
BLUE, RED, SAND = "#bcd0ff", "#ffc4b8", "#ffe3a3"
ROUTES = {
    "trail": arrow(RED, (105.6, 18.3), (105.9, 17.2), (106.7, 16.2), (107.2, 14.9), (106.7, 13.2), (106.5, 11.9), at=1960.9, to=1975.3, name="The Ho Chi Minh trail"),
    "dan": ship(BLUE, (110.1, 16.9), (108.35, 16.15), at=1965.9),
    "kh1": arrow(BLUE, (106.2, 11.1), (106.0, 11.5), (105.9, 12.1), at=1970.4), "kh2": arrow(BLUE, (106.1, 10.75), (105.95, 10.95), (105.75, 11.2), at=1970.4),
    "qt": arrow(RED, (106.8, 17.3), (107.0, 17.0), (107.17, 16.8), at=1972.4), "kt": arrow(RED, (107.2, 14.8), (107.6, 14.6), (107.93, 14.4), at=1972.4), "al": arrow(RED, (106.3, 12.3), (106.45, 12.0), (106.58, 11.72), at=1972.4),
    "bm": arrow(RED, (107.2, 13.2), (107.6, 12.95), (107.97, 12.7), at=1975.25), "hu": arrow(RED, (107.0, 17.0), (107.3, 16.75), (107.52, 16.52), at=1975.25), "dn": arrow(RED, (107.75, 14.9), (108.0, 15.4), (108.15, 15.95), at=1975.25),
    "sg1": arrow(RED, (108.4, 11.6), (107.7, 11.1), (106.85, 10.82), at=1975.34), "sg2": arrow(RED, (106.2, 11.6), (106.4, 11.2), (106.66, 10.88), at=1975.34),
    "boat": ship(SAND, (107.2, 10.2), (108.4, 9.6), (109.6, 8.7), at=1975.95, name="People fleeing by sea"),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.012)


def FRONTS():
    return war().fronts(spans([y for y in MOMENTS if 1972 < y < 1975.33], 1975.33), least=0.5, within=tlkit.box(105.8, 10.9, 109.6, 17.02))
