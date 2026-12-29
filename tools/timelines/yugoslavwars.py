"""The Yugoslav Wars, 1991–1999 (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines.

Shapes: today's countries on the world map. The lines in Croatia (1991–1995) and Bosnia (1992–1995) are by hand, from the towns each side held at each date (approximate). Serbia, Montenegro and Kosovo are drawn as one land with the Serb forces until June 1999; Kosovo is then under the United Nations. (Kosovo's status now
follows the app's dispute rules: the last caption says that Serbia doesn't recognise its independence.)

Facts: English Wikipedia, in my own words, read 2026-12-29: "Yugoslav Wars" (130,000 to 140,000 dead), "Ten-Day War", "Croatian War of Independence" (over 20,000 dead; the Serb Krajina held more than a quarter of Croatia), "Battle of Vukovar" (87 days), "Vukovar massacre" (at least 200 dead), "Bosnian War" (over 100,000 dead, 2.2 million displaced),
"Siege of Sarajevo" (1,425 days; 13,952 dead, 5,434 of them civilians), "Croat–Bosniak War", "Srebrenica massacre" (more than 8,000 dead; ruled a genocide by the ICTY in 2004 and the ICJ in 2007), "Operation Storm" (4 to 7 August 1995; 150,000 to 200,000 Serbs fled), "1995 NATO bombing campaign in Bosnia and Herzegovina", "Dayton Agreement",
"Kosovo War" (13,500 dead or missing; about 850,000 Albanians driven out of Kosovo; some 200,000 Serbs, Roma and others fled afterwards), "NATO bombing of Yugoslavia" (78 days), "2008 Kosovo declaration of independence".
"""
import functools

import shapely

import tlkit
from warstory import War, arrow, both, c, cut, spans, spot, stop, zone

TITLE = "The Yugoslav Wars, 1991–1999"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "yugoslav"
MIN, MAX = 1991, 2000
CREDIT = "Borders: the app's world map (Natural Earth); front lines by hand, approximate. Flags: Wikimedia Commons."
NOTE = "The front lines are approximate."
OFF_FRONT = {"Ljubljana", "Dubrovnik", "Belgrade"}

W = War(
    s={"n": "Yugoslavia, then Serb forces", "by": "Serb forces", "short": "Yugoslavia, Serb forces", "col": "#c0564c", "note": "At first the Yugoslav People's Army; then the armies of the Serb republics set up inside Croatia and Bosnia, backed by Slobodan Milošević's government in Belgrade."},
    h={"n": "Croatia and Bosnian Croat forces", "by": "Croat forces", "short": "Croatia, Croat forces", "col": "#4a78c8", "note": "Croatia's army and, in Bosnia, the Croatian Defence Council: allies of Bosnia's government against the Serb forces, but at war with it from late 1992 to March 1994."},
    b={"n": "Bosnia's government", "by": "Bosnia's government", "col": "#4f9a6a", "note": "The Republic of Bosnia and Herzegovina, and its army: mostly Bosniaks (Bosnian Muslims), with some Serbs and Croats."},
    others={"o": {"n": "Other new countries", "col": "#c9a648", "note": "Slovenia, independent after ten days of war in 1991, and Macedonia, which left Yugoslavia without one."},
            "u": {"n": "Kosovo, run by the United Nations", "short": "Kosovo, run by the UN", "col": "#8a7fb8", "note": "From June 1999. It declared independence in 2008; about half the world's countries recognise it, and Serbia, among others, doesn't."}})
HOLDERS = W.HOLDERS
P = shapely.Polygon

# ----- Croatia: what Serb forces held
KRAJINA = P([(16.6, 43.95), (16.4, 43.88), (16.2, 43.8), (15.95, 43.9), (15.7, 43.93), (15.5, 44.02), (15.42, 44.2), (15.6, 44.3), (15.48, 44.5), (15.52, 44.72), (15.35, 44.88), (15.48, 45.02), (15.38, 45.18), (15.48, 45.38), (15.75, 45.44), (16.1, 45.5), (16.32, 45.5), (16.5, 45.4), (16.7, 45.25), (17.0, 45.1), (16.6, 44.6), (16.8, 44.2)])
WSLAV91, WSLAV = P([(16.9, 45.1), (16.95, 45.35), (17.0, 45.65), (17.4, 45.7), (17.65, 45.5), (17.5, 45.3), (17.45, 45.05)]), P([(16.85, 45.1), (16.98, 45.4), (17.2, 45.48), (17.4, 45.32), (17.38, 45.05)])
ESLAV = P([(18.35, 46.0), (18.55, 45.78), (18.68, 45.58), (18.85, 45.5), (18.84, 45.35), (18.88, 45.25), (18.98, 45.18), (19.1, 45.05), (19.6, 45.1), (19.3, 46.0)])
DUBR = P([(17.7, 42.95), (17.98, 42.78), (18.07, 42.68), (18.14, 42.62), (18.35, 42.45), (18.6, 42.35), (18.7, 42.6), (18.2, 42.9)])
# ----- Bosnia, end of 1992 to summer 1995: what Serb forces did NOT hold
MAIN = P([(16.4, 43.95), (16.75, 43.95), (17.1, 43.92), (17.35, 43.95), (17.45, 44.12), (17.5, 44.3), (17.65, 44.42), (17.85, 44.52), (17.92, 44.66), (18.05, 44.68), (18.15, 44.64), (18.27, 44.78), (18.38, 44.93), (18.6, 44.86), (18.8, 44.8), (18.95, 44.62), (18.9, 44.45), (18.85, 44.3), (18.75, 44.15), (18.6, 44.05), (18.4, 44.02),
          (18.22, 43.93), (18.12, 43.8), (18.22, 43.72), (18.36, 43.7), (18.35, 43.55), (18.12, 43.5), (18.0, 43.35), (17.98, 43.2), (18.05, 43.05), (17.98, 42.9), (17.8, 42.75), (16.2, 43.8)])
BIHAC = P([(15.6, 45.3), (15.95, 45.25), (16.12, 45.08), (16.17, 44.9), (16.05, 44.72), (15.88, 44.62), (15.65, 44.7)])
SARA, GOR, ZEPA, SREB = spot(18.39, 43.86, 0.11, 0.6), spot(18.98, 43.67, 0.2, 0.6), spot(19.1, 43.95, 0.1, 0.7), spot(19.3, 44.12, 0.15, 0.7)
ORAS = spot(18.65, 45.05, 0.15, 0.8)
# …and of that, what Croat forces held
HERC = P([(16.2, 43.8), (16.4, 44.0), (17.1, 43.98), (17.38, 43.9), (17.55, 43.86), (17.68, 43.8), (17.68, 43.6), (17.76, 43.45), (17.8, 43.34), (17.83, 43.22), (18.0, 43.12), (18.1, 43.0), (17.98, 42.8), (17.7, 42.75)])
LASVA = tlkit.union(spot(18.08, 43.94, 0.13, 0.7), spot(17.8, 44.16, 0.13, 0.5), spot(18.03, 44.43, 0.1, 0.6))
# ----- September and October 1995: Croat and Bosnian forces push north-west
FED95 = P([(16.3, 45.15), (16.38, 45.0), (16.55, 44.9), (16.72, 44.8), (16.82, 44.65), (17.0, 44.52), (17.2, 44.48), (17.45, 44.42), (17.65, 44.42), (17.6, 43.9), (16.2, 43.8), (15.6, 44.6), (15.7, 45.3)])
CRO95 = P([(16.1, 44.3), (16.3, 44.45), (16.7, 44.5), (17.0, 44.48), (17.35, 44.42), (17.35, 44.05), (17.2, 43.9), (16.2, 43.8)])


@functools.cache
def war():
    hr, ba, si, mk, rs, me, xk = (c(k) for k in ("HRV", "BIH", "SVN", "MKD", "SRB", "MNE", "XKX"))
    U = tlkit.union
    W.home("s", U(rs, me))
    W.home("s", xk, None, 1999.45)
    W.other("u", xk, 1999.45)
    W.home("s", ba, None, 1992.17)
    W.home("b", ba, 1992.17)
    W.home("s", mk, None, 1991.7)
    W.other("o", mk, 1991.7)
    W.home("h", hr)
    W.other("o", si)
    W.take("s", both(hr, U(KRAJINA, WSLAV91, ESLAV, DUBR)), 1991.7, 1992.1)
    W.take("s", both(hr, U(KRAJINA, WSLAV, ESLAV)), 1992.1, 1995.33)
    W.take("s", both(hr, U(KRAJINA, ESLAV)), 1995.33, 1995.595)
    W.take("s", both(hr, ESLAV), 1995.595, 1998.04)
    free = both(ba, U(MAIN, BIHAC, SARA, GOR, ZEPA, SREB, ORAS))
    croat = both(ba, U(HERC, LASVA, ORAS))
    W.take("s", cut(ba, free), 1992.3, 1995.52)
    W.take("s", cut(ba, cut(free, SREB)), 1995.52, 1995.7)
    W.take("s", cut(ba, cut(U(free, both(ba, FED95)), SREB, ZEPA)), 1995.7)
    W.take("h", croat, 1992.3)
    W.take("h", both(ba, CRO95), 1995.7)
    return W


V = tlkit.view
V_ALL, V_HR, V_BA, V_E, V_KO = V(13.2, 40.8, 23.1, 47.0), V(14.2, 42.2, 19.8, 46.7), V(15.4, 42.4, 19.8, 45.5), V(17.8, 43.2, 19.8, 45.0), V(19.0, 41.0, 22.6, 44.9)
B = "battle"
SAR, ZAG, BEL = ("capital", 18.41, 43.86, "Sarajevo"), ("capital", 15.98, 45.81, "Zagreb"), ("capital", 20.46, 44.82, "Belgrade")
STOPS = [
    stop(1991.5, "Yugoslavia, a country of six republics, falls apart. On 25 June 1991 Slovenia and Croatia say they're independent. In Slovenia the Yugoslav army gives up after ten days.", V_ALL,
         [(B, 14.51, 46.05, "Ljubljana"), ZAG, BEL, ("flag", 20.9, 43.6, "yu-1946")]),
    stop(1991.88, "In Croatia, Serbs who won't leave Yugoslavia take over a quarter of the land, with the army's help. Vukovar falls after 87 days; at least 200 prisoners from its hospital are murdered.", V_HR,
         [(B, 19.0, 45.35, "Vukovar"), (B, 18.09, 42.65, "Dubrovnik"), ZAG, ("city", 16.2, 44.04, "Knin")]),
    stop(1992.9, "In 1992 Bosnia votes to leave as well; most of its Serbs stay away. Serb forces take about two thirds of it, and kill or drive out Bosniaks and Croats: “ethnic cleansing”.", V_BA,
         [SAR, ("city", 17.19, 44.77, "Banja Luka"), ("city", 16.7, 44.98, "Prijedor"), ("city", 19.1, 44.38, "Zvornik")]),
    stop(1993.2, "Sarajevo is surrounded for 1,425 days, longer than any other capital in modern war. Shells and snipers' bullets kill 13,952 people, 5,434 of them civilians.", V_E,
         [(B, 18.41, 43.86, "Sarajevo")]),
    stop(1993.85, "In 1993 Croat forces and Bosnia's government, who were allies, fight each other too, and both drive people out. In November Croat guns bring down Mostar's old bridge. Peace comes in March 1994.", V_BA,
         [(B, 17.81, 43.34, "Mostar"), SAR]),
    stop(1995.53, "In July 1995 Serb forces take Srebrenica, which the UN had promised to protect. They murder more than 8,000 Bosniak men and boys. Two international courts have ruled it a genocide.", V_E,
         [("city", 19.3, 44.1, "Srebrenica"), SAR]),
    stop(1995.72, "In August 1995 Croatia wins back most of its land in four days, and 150,000 to 200,000 Serbs flee. In September NATO bombs the Serb forces in Bosnia, who lose land fast.", V_HR,
         [("city", 16.2, 44.04, "Knin"), ZAG, SAR, ("city", 17.19, 44.77, "Banja Luka")]),
    stop(1995.95, "Peace is made at Dayton, in the United States, and signed on 14 December 1995. Bosnia stays one country, in two halves. Over 100,000 have died there; 2.2 million had to leave home.", V_BA,
         [SAR, ("city", 17.19, 44.77, "Banja Luka")]),
    stop(1999.3, "In Kosovo, where most people are Albanians, some fight for independence; Serb forces strike at whole villages. From March 1999 NATO bombs for 78 days; some 850,000 Albanians are driven out.", V_KO,
         [("city", 21.17, 42.67, "Pristina"), (B, 20.46, 44.82, "Belgrade")]),
    stop(1999.6, "In June 1999 Serb forces leave Kosovo. The Albanians come back, and some 200,000 Serbs, Roma and others flee. In all, these wars have killed 130,000 to 140,000 people.", V_ALL,
         [("city", 21.17, 42.67, "Pristina"), BEL, SAR, ZAG]),
]
BRIEFS = """
Slovenia and Croatia leave
War in Croatia
War in Bosnia
The siege of Sarajevo
Croats against Bosniaks
Srebrenica
Croatia takes its land back
Peace at Dayton
Kosovo
After the wars
"""
MOMENTS = [s["y"] for s in STOPS]
RED, BLUE, GREEN, SAND = "#ffc4b8", "#bcd0ff", "#c4f2d2", "#ffe3a3"
ROUTES = {
    "vuk": arrow(RED, (19.55, 45.1), (19.3, 45.2), (19.07, 45.31), at=1991.88), "dub": arrow(RED, (18.5, 42.75), (18.3, 42.72), (18.14, 42.68), at=1991.88),
    "sto": arrow(BLUE, (15.7, 43.75), (15.95, 43.85), (16.14, 43.99), at=1995.72), "sto2": arrow(BLUE, (16.6, 43.8), (16.75, 44.1), (16.9, 44.42), at=1995.72),
    "flee": arrow(SAND, (15.9, 44.9), (16.9, 44.92), (18.4, 44.95), at=1995.72, name="Serbs fleeing"),
    "alb": arrow(SAND, (20.7, 42.4), (20.3, 42.15), (19.9, 41.9), at=1999.3, name="Albanians driven out"), "alb2": arrow(SAND, (21.2, 42.4), (21.35, 42.2), (21.4, 41.95), at=1999.3),
    "ser": arrow(SAND, (21.0, 42.8), (21.0, 43.2), (20.9, 43.7), at=1999.6, name="Serbs, Roma and others fleeing"),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.006, tiny=0.004)


def FRONTS():
    s = spans([y for y in MOMENTS if 1991.6 < y < 1995.9], 1995.9)
    k = dict(least=0.25, tol=0.008, slim=0.008)
    w = tlkit.box(14.8, 42.4, 19.7, 46.0)
    bh = both(c("BIH"), w)
    hr = both(c("HRV"), tlkit.union(KRAJINA, WSLAV91, ESLAV, DUBR)).buffer(0.05)  # (in 1991 Bosnia's border with Croatia was no front)
    return war().fronts(s, pairs=("sh",), within=lambda t: hr if t < 1992 else w, **k) + war().fronts([q for q in s if q[0] > 1992.3], pairs=("sb",), within=w, **k) + war().fronts([q for q in s if 1993 < q[0] < 1994.2], pairs=("hb",), within=bh.buffer(-0.03), **k)
