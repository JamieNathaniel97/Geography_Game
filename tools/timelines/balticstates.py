"""Estonia, Latvia and Lithuania, 1918–1991 (Timelines.md priority 3, "Baltic states", kind C): a story on the time machine's
world map: three declarations under German occupation (1918); the Red Army's advance (January 1919) and the peace treaties
(1920); Vilnius lost to Poland (1920) and Klaipėda gained (1923); the dictatorships (1926, 1934); Klaipėda lost (1939); Soviet bases, and
Vilnius back (October 1939); annexed (1940); deportations, and Germany's occupation and the Holocaust (1941–1944); the Courland
pocket; the land moved to Russia (1944–1945); the deportations of 1949; the Baltic Way (1989); January 1991; free again.

Shapes: today's three countries (the app's world map), the Soviet Union from its fifteen, and Poland and Germany from Cliopatria. By hand, approximate:
Petseri, the land east of the Narva, Abrene, the Klaipėda Region and the Courland pocket (as in the Soviet Union's story, ussr.py);
the line between Lithuania and Poland (1920–1939), from the towns on either side; the part of the Vilnius region that Lithuania got in
October 1939 (about a fifth of it, 6,900 km²; it got more, not shown, in 1940); and the Red Army's line of early January 1919.
Lithuania is drawn with Vilnius in 1918 and in the summer of 1920, when it was fought over.

Dispute rules: the annexation of 1940, which most Western countries never recognised, is hatched, and its card says so. The border
treaty with Russia isn't in force for Estonia (signed in 2005 and again in 2014, not ratified); Latvia's is (2007).

Facts from English Wikipedia, in my own words: "Act of Independence of Lithuania" (16 February 1918), "Estonian Declaration of
Independence" (24 February 1918; German troops entered Tallinn the next day), "Latvian War of Independence" (18 November 1918; Riga
taken by the Red Army on 3 January 1919), "Estonian War of Independence" (the front 34 km from Tallinn; Britain's navy from 31
December 1918, 2,000 Finnish volunteers from 2 January), "Lithuanian Wars of Independence", "Treaty of Tartu (Estonia–Russia)" (2
February 1920), "Soviet–Lithuanian Peace Treaty" (12 July), "Latvian–Soviet Peace Treaty" (11 August), "Republic of Central Lithuania" (12
October 1920 – 18 April 1922), "Klaipėda Region", "Klaipėda Revolt" (January 1923), "Estonia" (Päts, 12 March 1934), "Latvia" (Ulmanis, 15
May 1934), "Lithuania" (Smetona, December 1926), "1939 German ultimatum to Lithuania", "Soviet–Lithuanian Mutual Assistance Treaty" (10
October 1939), "Occupation of the Baltic states" (ultimatums of 14 and 16 June 1940; annexed in August), "June deportation" (14
June 1941), "Reichskommissariat Ostland", "The Holocaust in Lithuania" (190,000–195,000 of 208,000–210,000), "The Holocaust in
Latvia" (about 70,000 of 93,000), "The Holocaust in Estonia" (950–1,000), "Courland Pocket", "Petseri County", "Abrene County" (1,293.6 km²),
"Operation Priboi" (25–28 March 1949; more than 90,000), "Singing Revolution" (about two million people on 23 August 1989), "Act of the
Re-Establishment of the State of Lithuania" (11 March 1990), "January Events" (14 civilians), "The Barricades" (Riga, January 1991; six
people killed), "Estonian Restoration of Independence" (20 August 1991), "State continuity of the Baltic states", "Guerrilla war in the Baltic states" (until 1956),
"Baltic states" (NATO and the European Union, 2004) and "Estonia–Russia border", all read 2026-12-26.
"""
import functools

import shapely

import tlkit
from timelines.ussr import ABRENE, COURLAND, MEMEL, NARVA, PECHORY
from worldstory import cells, route, states, stop

TITLE = "Estonia, Latvia and Lithuania, 1918–1991"
KIND, MAP, GROUP = "story", "world", "country"
SUBJECTS = ["EST", "LVA", "LTU"]
MIN, MAX = 1918, 1992  # (the last moment is September 1991: a moment can't pass MAX)
CREDIT = "Borders: the app's world map and Cliopatria (CC BY 4.0); approximate. Flags: Wikimedia Commons."
NOTE = "Borders are approximate."

NEVER = "Most Western countries never recognised the Soviet Union's annexation of 1940."
HOLDERS = {
    "est": {"n": "Estonia", "short": "Estonia", "col": "#4c7cc2", "flags": [(MIN, "ee")], "years": "1918–1940; since 1991", "cap": "Tallinn", "note": NEVER},
    "lva": {"n": "Latvia", "short": "Latvia", "col": "#a86fb5", "flags": [(MIN, "lv")], "years": "1918–1940; since 1991", "cap": "Riga", "note": NEVER},
    "ltu": {"n": "Lithuania", "short": "Lithuania", "col": "#6d9a3c", "flags": [(MIN, "lt-1918"), (1988.8, "lt")], "years": "1918–1940; since 1991",
            "cap": "Vilnius; Kaunas in 1920–1940", "note": NEVER},
    "occ18": {"n": "Occupied by Germany (First World War)", "short": "Held by Germany", "col": "#6b6f78", "light": True, "hatch": True, "inner": True, "years": "1915–1918",
              "note": "Lithuania and western Latvia from 1915, Riga from September 1917, and the rest from February 1918."},
    "red": {"n": "Held by the Red Army (Soviet Russia)", "short": "Held by the Red Army", "col": "#c0423a", "light": True, "hatch": True, "inner": True, "years": "from November 1918"},
    "memel": {"n": "The Klaipėda (Memel) Region, run for the Allies by France", "short": "Klaipėda (Memel)", "col": "#7f93b5", "years": "1920–1923",
              "note": "Taken from Germany by the Treaty of Versailles. Lithuania took it over in January 1923."},
    "mid": {"n": "The Republic of Central Lithuania, under Polish control", "short": "Central Lithuania", "col": "#d4a52e", "light": True, "hatch": True, "years": "October 1920 – April 1922",
            "cap": "Vilnius", "note": "Set up by the Polish general Lucjan Żeligowski, whose troops had taken Vilnius. Poland annexed it in 1922; Lithuania never accepted that."},
    "pol": {"n": "Poland", "short": "Poland", "col": "#d4a52e", "flags": [(MIN, "pl-1919"), (1928, "pl-1928")], "years": "1918–1939", "cap": "Warsaw"},
    "ger": {"n": "Germany, with the lands it holds", "short": "Germany", "col": "#6b6f78", "flags": [(MIN, "de-brg-32"), (1935.7, "de-1935")], "cap": "Berlin", "flagNote": "Flag shown for historical accuracy."},
    "su": {"n": "Soviet Russia, then the Soviet Union", "short": "Soviet Union", "col": "#c0423a", "flags": [(1923.87, "su-1924"), (1936.93, "su-1936"), (1955.63, "su")], "years": "1917–1991", "cap": "Moscow"},
    "annexed": {"n": "Annexed by the Soviet Union", "short": "Annexed by the USSR", "col": "#c0423a", "hatch": True, "inner": True, "years": "1940–1941, 1944–1991",
                "note": "Three Soviet republics, after an occupation in June 1940 and elections with one list of candidates. " + NEVER},
    "occ41": {"n": "Occupied by Nazi Germany", "short": "Held by Germany", "col": "#8e5ea2", "light": True, "hatch": True, "inner": True, "flags": [(MIN, "de-1935")], "years": "1941–1945",
              "note": "Part of the Reichskommissariat Ostland. The Nazis and local helpers murdered most of the Jews of Lithuania and Latvia.",
              "flagNote": "Flag shown for historical accuracy."},
    "declared": {"n": "Independence declared, but not accepted by Moscow", "short": "Independence declared", "col": "#d98f2b", "hatch": True, "inner": True, "years": "1990–1991"},
}

# Poland's side of the line of 1920–1939 in today's Lithuania: Turmantas, Ignalina, Švenčionys, Vilnius, Trakai, Varėna and Druskininkai;
# Zarasai, Utena, Molėtai, Širvintos, Vievis, Daugai and Merkinė stayed Lithuanian
VILNA = shapely.Polygon([(26.45, 55.75), (26.2, 55.62), (26.0, 55.5), (25.95, 55.38), (25.8, 55.28), (25.6, 55.15), (25.4, 55.05), (25.15, 54.98), (24.98, 54.92), (24.88, 54.78), (24.75, 54.65), (24.7, 54.52),
                         (24.72, 54.42), (24.6, 54.32), (24.42, 54.24), (24.3, 54.17), (24.1, 54.08), (23.9, 54.06), (23.75, 53.98), (23.7, 53.85), (24.5, 53.7), (26.0, 53.9), (27.0, 54.8), (27.0, 55.7)])
# the part that Lithuania was given in October 1939: Vilnius, Trakai, Švenčionėliai and Varėna, without Švenčionys, Ignalina and Druskininkai
VILNA39 = shapely.Polygon([(26.02, 55.5), (26.05, 55.3), (26.0, 55.18), (25.85, 55.0), (25.8, 54.85), (25.72, 54.65), (25.55, 54.48), (25.3, 54.38), (25.0, 54.25), (24.8, 54.1), (24.55, 54.08), (24.3, 54.1),
                           (24.0, 54.3), (24.4, 55.2), (25.6, 55.6)])
# the Red Army's line at the start of January 1919: east of Tallinn, west of Tartu, at Ainaži and Riga, then by Panevėžys to Vilnius
RED19 = shapely.Polygon([(25.3, 59.9), (25.35, 59.3), (25.55, 58.95), (26.1, 58.7), (26.3, 58.4), (25.7, 58.15), (24.9, 57.95), (24.2, 57.87), (23.9, 57.2), (23.95, 56.85), (24.1, 56.55), (24.35, 56.2),
                         (24.6, 55.9), (24.9, 55.45), (25.0, 55.05), (24.95, 54.7), (24.9, 54.4), (24.9, 53.8), (29.0, 53.8), (29.0, 59.9)])


USSR = "RUS BLR UKR MDA GEO ARM AZE KAZ UZB TKM KGZ TJK".split()


@functools.cache
def pieces():
    ee, lv, lt, ru = (tlkit.country(k) for k in ("EST", "LVA", "LTU", "RUS"))
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    memel = lt.intersection(MEMEL)
    lt = cut(lt, memel)
    vilna = lt.intersection(VILNA)
    vil39 = vilna.intersection(VILNA39)
    gain_e, gain_l = tlkit.union(ru.intersection(PECHORY), ru.intersection(NARVA)), ru.intersection(ABRENE)
    kal = tlkit.admin1("RUS", ["Kaliningrad"])
    isles = tlkit.box(21.5, 57.85, 23.42, 59.2)  # (Saaremaa and Hiiumaa, with the sea round them: no slivers of others' there)
    ours = tlkit.union(ee, lv, lt, memel, gain_e, gain_l, isles)
    s = lambda y, *nos: cut(states(*[(n, y) for n in nos]), ours)
    grodno = tlkit.country("BLR").intersection(tlkit.box(23.0, 53.2, 25.7, 54.45))  # (Poland's in 1920–1939, but nobody's in Cliopatria)
    lt20 = cut(lt, vilna)
    e20, l20, three = tlkit.union(ee, gain_e), tlkit.union(lv, gain_l), tlkit.union(ee, lv, lt)
    # the Soviet Union from today's countries, less what its neighbours held then (Cliopatria's shape of it has its allies in too)
    whole = cut(tlkit.union(*[tlkit.country(k) for k in USSR]), three, memel)
    far = tlkit.union(tlkit.admin1("RUS", ["Tuva"]), ru.intersection(tlkit.box(140, 45, 146, 50)), tlkit.admin1("UKR", ["Transcarpathia"]))  # (not yet Soviet; southern Sakhalin was Japan's)
    FIN, ROM, POL, GER = 1194, 799, 1301, 975
    su = lambda *q: cut(whole, gain_e, gain_l, kal, *q)
    pol21, pol = tlkit.union(s(1921, POL), grodno), tlkit.union(s(1938, POL), vilna, grodno)
    su21, su38 = su(far, pol21, s(1938, ROM), s(1939, FIN)), su(far, pol, s(1938, ROM), s(1939, FIN))
    # (Cliopatria's Germany has stray bits in it: Lakes Ladoga and Onega, and islands of Greece, Sweden and Italy before it held any)
    stray = [tlkit.box(29.5, 59.5, 36.6, 63.6), tlkit.box(18.2, 58.8, 19.4, 59.8)]
    early = stray + [tlkit.box(20, 34, 30, 41.6), tlkit.box(8, 41, 12, 43.3)]
    clean = lambda g, boxes: tlkit.union(*[p for p in g.geoms if not any(b.contains(p) for b in boxes)])
    ger38 = tlkit.union(tlkit.polygonal(s(1938, GER).intersection(tlkit.box(5.5, 45.5, 23.5, 56))), kal, memel)
    su39 = su(far, s(1938, ROM), s(1939, FIN), clean(s(1940, GER), early))
    ger39 = tlkit.union(ger38, tlkit.country("CZE"), cut(pol, su39, vilna))
    su40 = su(far, s(1940, FIN), clean(s(1940, GER), early))
    ger40, ger42 = tlkit.union(clean(s(1940, GER), early), kal, memel), tlkit.union(clean(s(1942, GER), stray), kal, memel)
    su42 = su(far, ger42, s(1942, FIN), s(1942, ROM))
    all_su = tlkit.union(whole, kal, gain_e, gain_l)
    return cells([
        (1918.0, {"occ18": three}),
        (1918.88, {"est": ee, "lva": lv, "ltu": lt}),
        (1919.0, {"red": three.intersection(RED19), "est": ee, "lva": lv, "ltu": lt}),
        (1920.61, {"est": e20, "lva": l20, "ltu": lt, "memel": memel, "su": su21}),
        (1920.77, {"est": e20, "lva": l20, "ltu": lt20, "mid": vilna, "memel": memel, "pol": pol21, "su": su21}),
        (1923.04, {"est": e20, "lva": l20, "ltu": tlkit.union(lt20, memel), "pol": pol, "su": su38}),
        (1939.22, {"est": e20, "lva": l20, "ltu": lt20, "pol": pol, "su": su38, "ger": ger38}),
        (1939.82, {"est": e20, "lva": l20, "ltu": tlkit.union(lt20, vil39), "su": tlkit.union(su39, cut(vilna, vil39)), "ger": ger39}),
        (1940.6, {"annexed": tlkit.union(three, gain_e, gain_l), "su": su40, "ger": ger40}),
        (1941.6, {"occ41": tlkit.union(three, gain_e, gain_l), "ger": ger42, "su": su42}),
        (1944.85, {"occ41": lv.intersection(COURLAND), "annexed": three, "ger": ger38, "su": cut(all_su, kal)}),
        (1945.4, {"annexed": tlkit.union(three, memel), "su": all_su}),
        (1990.2, {"declared": tlkit.union(three, memel), "su": all_su}),
        (1991.68, {"est": ee, "lva": lv, "ltu": tlkit.union(lt, memel), "su": all_su}),
    ], HOLDERS, tol=0.03, tiny=0.08)


V = tlkit.view
V_ALL = V(20.2, 53.6, 28.8, 59.9)
V_MID = V(17.5, 52.0, 32.0, 60.4)
V_LT = V(20.4, 53.4, 27.4, 57.2)
TALLINN, RIGA, VILNIUS, KAUNAS = (24.75, 59.44), (24.11, 56.95), (25.28, 54.69), (23.9, 54.9)
ROUTES = {
    "baltic-way": route([(24.75, 59.44), (24.8, 59.0), (25.6, 58.36), (25.42, 57.54), (25.27, 57.31), (24.11, 56.95), (24.19, 56.41), (24.36, 55.73), (24.75, 55.25), (25.28, 54.69)], [(1989.6, 1), (1989.64, 10)],
                        "#ffe066", "The Baltic Way", kind="line", to=1990, sea=False),
}
STOPS = [
    stop(1918.15, "German troops hold the whole region. Lithuania declares independence from Russia on 16 February 1918, and Estonia on 24 February.", V_ALL,
         [("star", *VILNIUS, "Vilnius"), ("star", *TALLINN, "Tallinn")]),
    stop(1918.88, "Germany is beaten. On 18 November 1918, a week after the fighting stops, Latvia declares independence in Riga.", V_ALL, [("star", *RIGA, "Riga")]),
    stop(1919.02, "The Red Army invades. By January 1919 it holds Riga and Vilnius, and is 34 km from Tallinn. British ships and Finnish volunteers come to help Estonia.", V_ALL,
         [("battle", *RIGA, "Riga"), ("battle", *VILNIUS, "Vilnius"), ("capital", *TALLINN, "Tallinn"), ("capital", *KAUNAS, "Kaunas")]),
    stop(1920.62, "All three drive it out. In 1920 Soviet Russia makes peace with each, and accepts their independence.", V_MID,
         [("treaty", 26.72, 58.38, "Tartu"), ("treaty", *RIGA, "Riga"), ("capital", *VILNIUS, "Vilnius")]),
    stop(1920.78, "In October 1920 Polish troops seize Vilnius, Lithuania's capital. Poland annexes it in 1922, and Lithuania is governed from Kaunas.", V_LT,
         [("battle", *VILNIUS, "Vilnius"), ("capital", *KAUNAS, "Kaunas")]),
    stop(1923.05, "Lithuania takes over Klaipėda, or Memel, in January 1923: a port that Germany lost after the war.", V_LT, [("ship", 21.13, 55.71, "Klaipėda"), ("capital", *KAUNAS, "Kaunas")]),
    stop(1934.4, "Democracy doesn't last. Leaders seize full power in Lithuania in 1926, and in Estonia and Latvia in 1934.", V_ALL,
         [("capital", *TALLINN, "Tallinn"), ("capital", *RIGA, "Riga"), ("capital", *KAUNAS, "Kaunas")]),
    stop(1939.23, "Hitler makes Lithuania hand back Klaipėda in March 1939. In August he and Stalin secretly share out the countries between them.", V_MID, [("ship", 21.13, 55.71, "Klaipėda")]),
    stop(1939.83, "Stalin makes all three take in Soviet troops, and in October gives Vilnius to Lithuania in return.", V_ALL,
         [("capital", *VILNIUS, "Vilnius"), ("ship", 24.05, 59.35, "Paldiski"), ("ship", 21.01, 56.51, "Liepāja")]),
    stop(1940.62, "In June 1940 the Red Army occupies all three. After unfree elections, the Soviet Union annexes them in August. Most Western countries never accept it.", V_ALL,
         [("city", *TALLINN, "Tallinn"), ("city", *RIGA, "Riga"), ("city", *VILNIUS, "Vilnius")]),
    stop(1941.45, "On 14 June 1941 Soviet police start to deport tens of thousands of people to Siberia and the far north, many of them children.", V_ALL),
    stop(1941.75, "Germany invades a week later. By 1944 the Nazis and local helpers murder about 190,000 Jews in Lithuania, 70,000 in Latvia and 1,000 in Estonia.", V_ALL,
         [("city", 25.19, 54.63, "Paneriai"), ("city", 24.23, 56.88, "Rumbula"), ("city", 23.99, 54.95, "Ninth Fort")]),
    stop(1944.86, "The Red Army returns in 1944, and tens of thousands flee west. A German army is trapped in Courland until May 1945.", V_ALL, [("label", 21.9, 56.95, "Courland")]),
    stop(1945.45, "Soviet rule stays. Moscow moves some land into Russia: Petseri, the land across the Narva river, and Abrene.", V_ALL, [("label", 27.6, 57.8, "Petseri"), ("label", 27.95, 57.07, "Abrene")]),
    stop(1949.23, "In March 1949 over 90,000 people, most of them women and children, are deported to Siberia. Partisans, the \"Forest Brothers\", fight on into the 1950s.", V_ALL),
    stop(1989.65, "On 23 August 1989 about two million people join hands, in a chain from Tallinn through Riga to Vilnius: the Baltic Way.", V_ALL,
         [("city", *TALLINN, "Tallinn"), ("city", *RIGA, "Riga"), ("city", *VILNIUS, "Vilnius")]),
    stop(1991.04, "In 1990 all three declare that they're free again. In January 1991 Soviet troops kill 14 people in Vilnius, and people in Riga build barricades.", V_ALL,
         [("star", *VILNIUS, "Vilnius"), ("star", *RIGA, "Riga")]),
    stop(1991.69, "After a failed coup in Moscow, the Soviet Union recognises all three on 6 September 1991. In 2004 they join NATO and the European Union.", V_ALL,
         [("capital", *TALLINN, "Tallinn"), ("capital", *RIGA, "Riga"), ("capital", *VILNIUS, "Vilnius")]),
]
