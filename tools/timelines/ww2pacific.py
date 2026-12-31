"""The Second World War in Asia and the Pacific, 1937–1945 (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines.

Shapes: what Japan held in China and beyond is Japan's own story's (tools/timelines/japan.py: Cliopatria, with each stretch as it fell), less what the Allies took back, which is by hand here: New Guinea, the Philippines, Burma, the islands.
The line at sea is by hand too: about how far Japan's forces reached on a date, not a line of trenches. Islands inside it that the Allies passed by (Rabaul, Truk, Wake) held out until the surrender. Not shown: the Communists' land behind the lines in
north China, and the fighting between Japan and the Soviet Union on Mongolia's border in 1939.

Facts: English Wikipedia, in my own words, read 2026-12-29: "Nanjing Massacre" (the Tokyo tribunal: more than 200,000 killed; newer estimates 100,000 to 200,000), "Battle of Shanghai", "Battle of Wuhan", "Second Sino-Japanese War" (15 to 16 million Chinese deaths; 10 to
20 million), "Japanese invasion of French Indochina", "Attack on Pearl Harbor" (2,403), "Fall of Singapore" (about 80,000 prisoners there), "Burma Railway" (over 90,000 civilians and about 12,000 Allied soldiers died), "Battle of the Coral Sea", "Battle of
Midway", "Guadalcanal campaign", "Battle of Tarawa", "Battle of Imphal", "Battle of Saipan", "Battle of Leyte Gulf", "Operation Ichi-Go", "Battle of Manila (1945)" (at least 100,000 civilians), "Battle of Iwo Jima", "Bombing of Tokyo (10 March 1945)" (90,000 to over
100,000), "Burma campaign (1944–1945)", "Battle of Okinawa", "Atomic bombings of Hiroshima and Nagasaki" (150,000 to 246,000), "Soviet invasion of Manchuria" (over 1.5 million men), "Surrender of Japan".
"""
import functools

import tlkit
from timelines import japan
from warstory import War, both, c, clio, cut, route, spans, spot, stop, zone

TITLE = "The Second World War in Asia and the Pacific, 1937–1945"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "ww2"
MIN, MAX = 1937, 1946
CREDIT = "Borders: Cliopatria (CC BY 4.0) and the app's world map; front lines by hand, approximate. Flags: Wikimedia Commons."
NOTE = "The front lines, and the line at sea round what Japan held, are approximate."
OFF_FRONT = {"Pearl Harbor", "Hiroshima", "Nagasaki", "Tokyo", "Midway", "Singapore", "Leyte Gulf", "Okinawa", "Manila", "Shanghai", "Coral Sea"}  # (from the air, at sea, or cities inside the line)

W = War(
    a={"n": "The Allies", "by": "the Allies", "short": "Allies", "col": "#4d7fd0", "note": "At war with Japan from December 1941: the United States, with the Philippines; Britain, with India, Burma and Malaya; Australia and New Zealand; and the Netherlands, with the East Indies. China, already at war, joined them."},
    b={"n": "The Empire of Japan", "by": "Japan", "short": "Japan", "col": "#c8553d", "note": "Japan with its colonies, Korea, Taiwan, the south of Sakhalin and the Pacific islands it had from Germany; and Thailand, its ally from December 1941."},
    c={"n": "China", "by": "China", "short": "China", "col": "#3f9d86", "note": "The Republic of China, led by Chiang Kai-shek's Nationalists. The Communists, their enemies at home, fought Japan too, mostly behind its lines in the north."},
    s={"n": "The Soviet Union", "by": "the Soviet Union", "short": "Soviet Union", "col": "#8e5aa8", "note": "It kept out of the war with Japan until 9 August 1945."},
    others={"v": {"n": "French Indochina", "short": "French Indochina", "col": "#8d86a8", "note": "France's colony kept its French officials, under the Vichy government. Japan's troops came into the north in September 1940 and the south in July 1941."}})
HOLDERS = W.HOLDERS

IN41, SOV, SURR = 1941.935, 1945.606, 1945.67  # (7–8 December 1941; 9 August 1945; 2 September 1945)


@functools.cache
def lands():
    J = japan.lands()
    L = {"jp": tlkit.union(*J.values()), "mk": japan.manchukuo(), "cn": cut(c("CHN"), J["kwantung"]), "kinmen": both(c("TWN"), tlkit.box(118.0, 24.2, 118.6, 24.7))}
    L["cn"] = tlkit.union(L["cn"], L["kinmen"])
    L["hk"] = both(c("CHN"), tlkit.box(113.83, 22.15, 114.45, 22.56))
    L["cn"] = cut(L["cn"], L["hk"])
    L["burma"] = c("MMR")
    L["raj"] = c("IND", "PAK", "BGD", "LKA")
    L["malaya"] = c("MYS", "SGP", "BRN")
    L["ph"], L["nei"], L["th"], L["indo"] = c("PHL"), c("IDN"), c("THA"), c("VNM", "LAO", "KHM")
    L["png"], L["sol"], L["anz"] = c("PNG"), c("SLB", "VUT", "FJI"), c("AUS", "NZL")
    L["isl"] = tlkit.union(c("KIR", "NRU"), both(c("USA"), tlkit.box(144.4, 13.1, 145.1, 13.8)))  # (with Guam)
    L["us"] = cut(c("USA"), L["isl"])
    L["su"] = both(cut(c("RUS"), L["jp"]), tlkit.box(80, 40, 180, 82))
    L["ea"] = tlkit.box(60, -15, 180, 60)
    return L


# where the Allies' lines ran in Burma and India, the land to the south and east of them Japan's
IMPHAL = [(92.3, 20.9), (92.8, 21.5), (93.2, 22.3), (93.3, 23.2), (93.6, 24.0), (93.85, 24.6), (93.95, 25.2), (94.2, 25.75), (94.7, 25.7), (95.2, 25.9), (96.2, 26.2), (97.4, 26.3), (98.4, 26.3), (98.7, 25.5), (98.9, 24.6), (99.2, 24.0)]
MAR45 = [(94.0, 18.8), (94.6, 19.8), (94.7, 20.6), (95.1, 21.1), (95.9, 20.9), (96.3, 21.5), (96.7, 22.1), (97.6, 22.6), (98.4, 22.9), (99.4, 22.3)]
MAY45 = [(95.3, 15.5), (96.3, 16.7), (96.9, 17.3), (96.8, 18.2), (96.9, 19.3), (97.3, 20.1), (98.1, 20.6), (99.2, 21.2), (100.3, 21.6)]
burma = lambda line, back: zone(line, *back)


@functools.cache
def held(y):
    """what Japan held beyond its own lands and Manchukuo, as its own story draws it; Burma, and what was won back in 1945, apart (below)"""
    return japan.front(y)


@functools.cache
def war():
    L = lands()
    W.home("c", L["cn"])
    W.home("c", L["mk"])
    W.home("b", L["jp"])
    W.home("a", tlkit.union(L["raj"], L["burma"], L["malaya"], L["hk"], L["ph"], L["nei"], L["png"], L["sol"], L["anz"], L["isl"], L["us"], c("TLS")), IN41)
    W.home("v", L["indo"], None, 1941.57)
    W.home("a", L["indo"], 1941.57)
    W.home("b", L["th"], 1941.98, SURR)
    W.home("s", L["su"], SOV)
    # what Japan's armies took, from the dates its own story has
    W.take("b", L["mk"], None, SURR)
    W.take("b", both(L["indo"], tlkit.box(99, 20.0, 110, 24)), 1940.73, 1941.57)
    W.take("b", L["indo"], 1941.57, SURR)
    dates = [1937.9, 1938.9, 1941.4, 1941.96, 1942.2, 1942.4, 1942.95, 1943.2, 1944.3, 1944.65, 1944.92, 1945.2, 1945.42, SURR]
    asia = tlkit.union(L["cn"], L["hk"])
    seam = both(L["mk"].buffer(0.12), L["cn"])  # (the source leaves a thread of land between Manchukuo and what Japan held beside it)
    edge = both(c("MNG").buffer(0.25), L["cn"])  # (and between what Japan held and Mongolia)
    took = lambda y: tlkit.union(both(held(y), asia), both(held(y).buffer(0.25), edge), seam)
    sea = cut(L["ea"], asia, L["jp"], L["mk"], L["indo"], L["th"])
    W.take("b", took(1937.9), 1937.6, 1937.9)
    for a, b in zip(dates, dates[1:]):
        W.take("b", took(a + 0.01), a, b)
    # Malaya, the Indies and the Philippines, December 1941 to May 1942
    luzon_n = both(L["ph"], tlkit.box(119, 14.95, 123.0, 19.5))
    W.take("b", tlkit.union(L["hk"], both(L["malaya"], tlkit.box(99, 1.0, 105, 7)), luzon_n, both(L["malaya"], tlkit.box(108, 0, 120, 8)), both(L["nei"], tlkit.box(108, -3.6, 129, 4.5)), both(L["nei"], tlkit.box(103, -4.6, 106.8, -1.6)),
                            both(L["burma"], tlkit.box(96.6, 9, 99.5, 17.2)), both(L["png"], tlkit.box(148, -6.5, 153.5, -2.0))), 1941.96, 1942.3)
    all42 = tlkit.union(held(1942.45), L["ph"], L["nei"], L["malaya"], L["hk"], both(c("TLS"), L["ea"]), L["burma"], both(L["isl"], tlkit.box(140, -1, 179, 15)))
    papua = zone([(140.9, -5.2), (143.5, -5.4), (145.5, -6.0), (146.6, -7.6), (147.6, -8.9), (148.3, -9.5), (149.2, -9.9)], (152.5, -9.0), (157.0, -5.5), (150.0, -1.0), (140.9, -1.0))
    solomons = both(L["sol"], tlkit.box(155, -10.2, 161.2, -6))
    solomons43 = both(L["sol"], tlkit.box(154.5, -7.6, 158.2, -6.4))
    burma42 = cut(L["burma"], tlkit.box(96.5, 26.4, 99, 29))
    b42 = cut(both(all42, sea), L["png"], L["sol"], L["burma"])
    aleut = both(L["us"], tlkit.box(172, 51, 178, 53.5))
    W.take("b", tlkit.union(b42, solomons, both(L["png"], papua), burma42), 1942.3, 1943.11)
    W.take("b", both(L["nei"], tlkit.box(130, -8, 141, 1)), 1942.3, 1944.4)
    W.take("b", aleut, 1942.43, 1943.62)
    huon = zone([(140.9, -4.6), (143.5, -5.1), (145.3, -5.5), (146.4, -6.0), (147.3, -6.1), (147.7, -6.1)], (149.0, -6.6), (153.0, -7.5), (157.0, -5.5), (150.0, -1.0), (140.9, -1.0))
    b43 = tlkit.union(b42, solomons43, both(L["png"], huon), burma42)
    W.take("b", cut(b43, c("KIR")), 1943.11, 1944.3)
    im = burma(IMPHAL, [(102, 20), (99, 8), (91.5, 9), (91.5, 20.5)])
    j44 = cut(b42, c("KIR"), L["raj"])
    ng44 = tlkit.union(tlkit.box(142.2, -4.4, 145.2, -3.2), tlkit.box(150.0, -7.0, 156.0, -2.0), tlkit.box(148.2, -6.4, 152.5, -4.0))
    W.take("b", tlkit.union(j44, both(im, tlkit.union(L["raj"], L["burma"])), both(L["png"], ng44), both(L["sol"], tlkit.box(154.5, -7.6, 157.0, -6.4))), 1944.3, 1944.65)
    west_ng = tlkit.box(129.5, -9.2, 141.1, 0.5)
    j44b = tlkit.union(cut(j44, west_ng, tlkit.box(144.4, 13.1, 145.1, 13.8)), both(L["nei"], tlkit.box(131.8, -4.6, 139.0, -2.6)), both(L["png"], ng44))
    bur44 = zone([(94.0, 18.8), (93.6, 20.4), (94.0, 22.0), (94.4, 23.6), (95.2, 24.6), (96.3, 24.9), (97.4, 24.6), (98.3, 24.2), (99.0, 23.9)], (102, 20), (99, 8), (93, 9))
    leyte = both(L["ph"], tlkit.box(123.9, 9.9, 126.2, 12.9))
    W.take("b", tlkit.union(j44b, both(L["burma"], bur44)), 1944.65, 1944.8)
    W.take("b", tlkit.union(cut(j44b, leyte), both(L["burma"], bur44)), 1944.8, 1945.12)
    ph45 = tlkit.union(both(L["ph"], tlkit.box(120.2, 15.9, 122.6, 18.8)), both(L["ph"], tlkit.box(123.0, 5.2, 126.8, 9.6)), both(L["ph"], tlkit.box(121.8, 9.0, 124.0, 11.9)))
    W.take("b", tlkit.union(cut(j44b, L["ph"]), ph45, both(L["burma"], burma(MAR45, [(102, 21), (99, 8), (93, 9)]))), 1945.12, 1945.3)
    ph45b = tlkit.union(both(L["ph"], spot(121.1, 17.0, 0.6, 1)), both(L["ph"], spot(125.4, 7.9, 0.75, 1)))
    borneo = both(tlkit.union(L["malaya"], L["nei"]), tlkit.union(tlkit.box(114.3, 4.2, 116.0, 5.8), tlkit.box(117.3, 3.0, 118.0, 3.6), tlkit.box(116.4, -1.6, 117.6, -0.8)))
    W.take("b", tlkit.union(cut(j44b, L["ph"], borneo), ph45b, both(L["burma"], burma(MAY45, [(102, 21), (102, 8), (95, 8)]))), 1945.3, SURR)
    # the Pacific islands of Japan's own that the Allies took
    J = japan.lands()
    W.take("a", both(J["mandate"], tlkit.box(165.5, 6.5, 172.5, 12.5)), 1944.1, SURR)
    W.take("a", both(J["mandate"], tlkit.box(145, 14, 146.5, 20.6)), 1944.6, SURR)
    W.take("a", both(J["mandate"], tlkit.box(131, 6.5, 135, 8.5)), 1944.8, SURR)
    W.take("a", both(J["ogasawara"], tlkit.box(140.8, 24.0, 142.0, 25.6)), 1945.2, SURR)
    W.take("a", tlkit.union(J["okinawa"], both(J["amami"], tlkit.box(0, 0, 0.1, 0.1))), 1945.47, SURR)
    # the Soviet attack, 9 August 1945; and where its army stood on 2 September
    first = zone([(119.0, 41.5), (119.6, 44.0), (120.6, 46.3), (122.0, 48.5), (125.0, 49.5), (128.5, 48.6), (130.6, 46.9), (130.6, 45.0), (129.8, 43.6), (130.2, 42.4)], (140, 42), (140, 56), (112, 56), (110, 42))
    W.take("s", both(tlkit.union(L["mk"], seam, both(J["korea"], tlkit.box(129.5, 41.6, 131, 43.2)), both(J["karafuto"], tlkit.box(141, 49.2, 145, 50.2))), first), SOV, 1945.64)
    W.take("s", tlkit.union(L["mk"], seam, both(J["korea"], tlkit.box(123, 38, 131, 43.5)), J["karafuto"], J["kurils_n"], J["kurils_s"], J["kwantung"]), 1945.64)
    W.take("a", tlkit.union(J["home"], J["hokkaido"], J["okinawa"], J["amami"], J["ogasawara"], J["mandate"], both(J["korea"], tlkit.box(124, 33, 131, 38))), SURR)
    W.take("c", J["taiwan"], SURR)
    return W


# how far Japan's forces reached at sea, from the Kurils round to Burma
R = {
    "may42": [(157.5, 50.5), (163, 49), (171, 40), (171, 24), (173.5, 14), (176.0, 4), (175.5, -2), (168, -7), (162.5, -11.2), (156, -10.8), (150.5, -9.2)],
    "java": [(140.0, -9.4), (133, -10.2), (127.5, -10.8), (122, -11.4), (112, -10.3), (104.5, -8.2), (98.5, -3), (94.5, 3), (91.3, 9), (91.5, 15), (92.6, 20.3)],
    "jun42": [(157.5, 50.5), (165, 51), (171, 54), (178.5, 53.2), (179.5, 50.5), (174, 42), (171, 24), (173.5, 14), (176.0, 4), (175.5, -2), (168, -7), (162.5, -11.2), (156, -10.8), (150.5, -9.2)],
    "feb43": [(157.5, 50.5), (165, 51), (171, 54), (178.5, 53.2), (179.5, 50.5), (174, 42), (171, 24), (173.5, 14), (176.0, 4), (175.5, -2), (169, -5.5), (163.5, -8.6), (160.2, -9.7), (156.5, -9.6), (150.5, -9.2)],
    "nov43": [(157.5, 50.5), (163, 46), (170, 33), (170.5, 20), (173.0, 12), (173.4, 6), (172.7, 1.7), (169, -1.4), (160, -4.5), (155.6, -6.7), (152, -7.6), (148.4, -6.4)],
    "jul44": [(157.5, 50.5), (158, 44), (152, 34), (146.5, 25), (145.0, 19.0), (144.7, 14.8), (143.6, 11.5), (138.5, 9), (137, 4), (135, 1.0), (130.8, 0.6), (129.6, -3), (131, -7)],
    "oct44": [(157.5, 50.5), (158, 44), (152, 34), (145.5, 25), (141.5, 18.5), (136.5, 12.0), (129.5, 10.5), (127.0, 9.0), (128.0, 4.0), (129.5, 1.0), (129.6, -3), (131, -7)],
    "mar45": [(157.5, 50.5), (156, 43), (149, 34), (143.5, 28.5), (140.6, 25.0), (137.5, 23.2), (131, 22.5), (124, 21.3), (118.5, 18.5), (116.8, 12), (116.0, 8.0), (119.0, 5.0), (126, 4.0), (129.0, 1.5), (129.6, -3), (131, -7)],
    "jun45": [(157.5, 50.5), (155, 42), (146, 33), (139, 30.3), (132, 29.0), (127.5, 28.3), (124, 25.6), (122.5, 23.2), (119.0, 20.5), (114.5, 15), (112.8, 8), (113.5, 5.0)],
}
R["java2"] = [(131, -7)] + R["java"][2:]
R["java3"] = R["java2"][:-3] + [(94.0, 8.0), (94.0, 13.5), (95.4, 15.4)]

V = tlkit.view
V_CN, V_SEA, V_PAC, V_BUR = V(104, 21, 131, 45), V(92, -11, 129, 24), V(118, -14, 184, 46), V(90.5, 14, 102, 28.5)
B = "battle"
STOPS = [
    stop(1937.98, "Japan took Manchuria in 1931. In July 1937 it attacks the rest of China. In December its soldiers take Nanjing and murder perhaps 100,000 to over 200,000 people there.", V_CN,
         [(B, 121.47, 31.23, "Shanghai"), ("capital", 118.8, 32.06, "Nanjing"), ("city", 116.4, 39.9, "Beijing"), ("flag", 108.5, 31.5, "roc"), ("flag", 127.6, 38.2, "jp-1870")]),
    stop(1938.95, "China won't give in. Its government moves far inland, to Chongqing. By the end of 1938 Japan has the big cities, the railways and the coast, and can't get much further.", V_CN,
         [(B, 114.3, 30.6, "Wuhan"), ("capital", 106.55, 29.56, "Chongqing"), ("city", 113.26, 23.13, "Guangzhou")]),
    stop(1941.6, "In July 1941 Japan's troops move into the south of French Indochina. The United States, Britain and the Dutch stop selling it oil. Japan decides to seize the oil of the East Indies.", V(94, -9, 131, 33),
         [("city", 106.7, 10.78, "Saigon"), ("city", 104.75, -2.98, "Palembang"), ("city", 105.85, 21.03, "Hanoi")]),
    stop(1941.94, "On 7 December 1941, without warning, Japanese aircraft bomb the American fleet at Pearl Harbor in Hawaii. 2,403 people are killed. The United States goes to war.", V(128, 8, 212, 54),
         [(B, -157.95, 21.35, "Pearl Harbor"), ("capital", 139.7, 35.7, "Tokyo")]),
    stop(1942.14, "On the same day Japan attacks Malaya, Hong Kong and the Philippines. On 15 February 1942 Singapore falls with some 80,000 soldiers: Britain's largest surrender ever.", V_SEA,
         [(B, 103.85, 1.3, "Singapore"), ("city", 114.17, 22.3, "Hong Kong"), ("city", 120.98, 14.6, "Manila")]),
    stop(1942.37, "By May 1942 Japan holds everything from Burma to New Guinea. It works its prisoners to death: over 100,000 people die building one railway, from Thailand to Burma.", V(91, -11, 153, 30),
         [("city", 99.0, 14.6, "Burma Railway"), ("city", 120.45, 14.45, "Bataan"), ("city", 106.8, -6.2, "Jakarta"), ("city", 96.16, 16.8, "Yangon")]),
    stop(1942.44, "At sea the United States stops Japan: in May 1942 in the Coral Sea, and in June near Midway, where aircraft sink four of its aircraft carriers. Japan has reached its limit.", V(136, -19, 186, 43),
         [(B, -177.4, 28.2, "Midway"), (B, 156.5, -13.0, "Coral Sea")]),
    stop(1943.1, "In August 1942 American marines land on Guadalcanal. The fight for the island lasts six months. In New Guinea, Australians push the Japanese back over jungle mountains.", V(140, -13.5, 165, 0.5),
         [(B, 160.0, -9.55, "Guadalcanal"), (B, 148.4, -8.75, "Buna"), ("city", 147.18, -9.45, "Port Moresby"), ("city", 152.2, -4.2, "Rabaul")]),
    stop(1943.93, "Now the Americans go from island to island towards Japan. They take some, like Tarawa in November 1943, and pass by others, whose soldiers are left there without supplies.", V(139, -13, 182, 20),
         [(B, 173.0, 1.4, "Tarawa"), (B, 154.9, -6.2, "Bougainville"), ("city", 151.85, 7.4, "Truk")]),
    stop(1944.45, "In March 1944 Japan attacks India from Burma. At Imphal and Kohima British and Indian troops, cut off for weeks, hold out. Of Japan's soldiers, more starve or fall ill than are killed.", V_BUR,
         [(B, 93.94, 24.81, "Imphal"), (B, 94.1, 25.67, "Kohima"), ("city", 96.08, 21.97, "Mandalay")]),
    stop(1944.62, "In the summer of 1944 the Americans take Saipan, Tinian and Guam. From there their new bombers can reach Tokyo.", V(125, 2, 158, 41),
         [(B, 145.75, 15.19, "Saipan"), ("capital", 139.7, 35.7, "Tokyo"), ("city", 144.75, 13.47, "Guam")]),
    stop(1944.83, "In October 1944 the Americans land on Leyte. Japan sends its whole fleet, and loses the largest sea battle of the war. For the first time its pilots crash into ships on purpose.", V(114, 3, 137, 22),
         [(B, 126.0, 11.2, "Leyte Gulf"), ("city", 120.98, 14.6, "Manila")]),
    stop(1944.94, "But in China Japan is still winning. In 1944 half a million of its soldiers push south, to join up with Indochina and take the airfields American bombers use.", V_CN,
         [(B, 110.29, 25.27, "Guilin"), ("city", 112.94, 28.23, "Changsha"), ("capital", 106.55, 29.56, "Chongqing")]),
    stop(1945.2, "American troops come back to Manila: at least 100,000 civilians die, many murdered by Japan's soldiers. In one night in March, fire bombs kill 90,000 to over 100,000 people in Tokyo.", V(116, 5, 147, 40),
         [(B, 120.98, 14.6, "Manila"), (B, 139.7, 35.7, "Tokyo"), (B, 141.3, 24.78, "Iwo Jima")]),
    stop(1945.36, "The British, Indian and African troops of the Fourteenth Army drive the Japanese out of most of Burma. They take back Yangon at the beginning of May 1945.", V_BUR,
         [(B, 96.4, 17.1, "Yangon"), ("city", 96.08, 21.97, "Mandalay"), ("city", 95.9, 20.9, "Meiktila")]),
    stop(1945.48, "The Americans fight for Okinawa from April to June 1945. Some 100,000 Japanese soldiers die and over 12,000 Americans; by the island's own count, 149,000 of its people.", V(117, 21, 145, 41),
         [(B, 127.8, 26.4, "Okinawa"), ("capital", 139.7, 35.7, "Tokyo")]),
    stop(1945.604, "On 6 August 1945 the United States drops an atomic bomb on Hiroshima, and three days later another on Nagasaki. The two bombs kill 150,000 to 246,000 people, most of them civilians.", V(127, 29.5, 143, 39.5),
         [("radiation", 132.46, 34.39, "Hiroshima, 6 Aug"), ("radiation", 129.87, 32.75, "Nagasaki, 9 Aug"), ("capital", 139.7, 35.7, "Tokyo")]),
    stop(1945.62, "On 9 August the Soviet Union attacks as well, with more than 1.5 million men. In days they are deep in Manchuria. On 15 August Japan's emperor says on the radio that the war is lost.", V(112, 36, 146, 54.5),
         [(B, 129.6, 44.6, "Mudanjiang"), ("city", 125.32, 43.88, "Changchun"), ("capital", 139.7, 35.7, "Tokyo")]),
    stop(1945.7, "Japan signs its surrender on 2 September 1945. The Second World War is over. China alone has lost perhaps 15 million people. All that Japan took is lost, and colonies will soon ask to be free.", V(92, -12, 160, 50),
         [("treaty", 139.75, 35.35, "Tokyo Bay"), ("capital", 118.8, 32.06, "Nanjing"), ("city", 103.85, 1.3, "Singapore")]),
]
BRIEFS = """
Japan attacks China
China fights on from Chongqing
Japan and the oil of the Indies
Pearl Harbor
Singapore falls
Japan at its greatest reach
Midway: Japan is stopped
Guadalcanal and New Guinea
From island to island
Imphal and Kohima
Saipan: bombers near Japan
Leyte Gulf
Japan's last attack in China
Manila, Iwo Jima and Tokyo
Burma is taken back
Okinawa
Hiroshima and Nagasaki
The Soviet Union attacks
Japan surrenders
"""
MOMENTS = [s["y"] for s in STOPS]
AR = lambda col, *p, at, name=None, **k: route(list(p), at, col, name, kind="arrow", slim=True, sea=False, **k)
SEA = lambda col, *p, at, name=None, dot=False: route(list(p), at, col, name, kind="arrow", slim=True, dot=dot, sea=True)
RED, BLUE, PINK = "#ffbda8", "#a9c8ff", "#e2b8f5"
ROUTES = {
    "cn1": AR(RED, (121.2, 31.3), (120.3, 31.6), (119.2, 32.0), at=1937.98), "cn2": AR(RED, (116.6, 39.6), (115.6, 38.6), (114.7, 37.4), at=1937.98),
    "wu": AR(RED, (118.4, 31.8), (116.6, 30.8), (114.7, 30.5), at=1938.95), "gz": SEA(RED, (117.0, 21.6), (114.8, 22.5), at=1938.95),
    "ind": SEA(RED, (110.2, 17.6), (109.0, 11.5), (107.3, 10.2), at=1941.6),
    "pearl": SEA(RED, (148.0, 45.0), (175.0, 43.0), (196.0, 33.0), (201.2, 22.6), at=1941.94),
    "mal": AR(RED, (102.0, 6.4), (101.6, 4.0), (103.4, 1.8), at=1942.14), "ph41": SEA(RED, (120.2, 21.6), (119.6, 18.0), (119.9, 16.4), at=1942.14),
    "nei": SEA(RED, (110.5, 6.5), (107.8, -1.0), (107.0, -5.3), at=1942.37), "bur42": AR(RED, (98.5, 17.0), (96.6, 18.6), (96.0, 21.6), at=1942.37), "ng42": SEA(RED, (134.5, 7.0), (146.0, 1.0), (151.6, -3.6), at=1942.37),
    "mid": SEA(RED, (143.0, 34.0), (162.0, 32.0), (180.6, 29.0), at=1942.44), "cor": SEA(RED, (153.2, -5.2), (156.8, -9.2), (155.8, -12.3), at=1942.44),
    "gua": SEA(BLUE, (164.6, -13.0), (162.6, -11.2), (160.4, -10.2), at=1943.1), "kok": AR(BLUE, (147.3, -9.3), (147.8, -9.0), (148.25, -8.85), at=1943.1),
    "tar": SEA(BLUE, (180.0, -8.0), (176.5, -1.0), (173.5, 1.0), at=1943.93), "bou": SEA(BLUE, (158.5, -9.5), (155.6, -7.6), (154.6, -6.5), at=1943.93),
    "imp": AR(RED, (95.4, 23.6), (94.8, 24.3), (94.15, 24.7), at=1944.45), "koh": AR(RED, (95.4, 25.0), (94.8, 25.4), (94.3, 25.62), at=1944.45),
    "sai": SEA(BLUE, (157.5, 9.5), (151.0, 13.5), (146.3, 15.1), at=1944.62), "b29": AR(BLUE, (145.6, 15.9), (144.4, 25.0), (140.4, 34.6), over=True, at=1944.62),
    "ley": SEA(BLUE, (133.5, 4.5), (129.5, 9.0), (126.3, 10.8), at=1944.83), "ley2": SEA(RED, (114.6, 5.5), (118.8, 8.6), (125.0, 9.8), at=1944.83),
    "ichi": AR(RED, (113.6, 34.0), (113.7, 30.6), (112.8, 27.2), (110.7, 25.5), at=1944.94), "ichi2": AR(RED, (113.0, 23.4), (111.0, 23.5), (109.0, 22.9), at=1944.94),
    "luz": SEA(BLUE, (118.6, 12.6), (119.2, 15.0), (120.0, 16.2), at=1945.2), "iwo": SEA(BLUE, (145.4, 16.2), (143.4, 21.0), (141.6, 24.3), at=1945.2),
    "b45": AR(BLUE, (94.4, 23.4), (95.6, 21.4), (96.2, 19.6), (96.4, 17.7), at=1945.36), "oki": SEA(BLUE, (133.5, 22.0), (130.5, 24.6), (128.3, 26.1), at=1945.48),
    "su1": AR(PINK, (115.5, 47.4), (119.0, 46.2), (123.4, 44.6), at=1945.62), "su2": AR(PINK, (132.0, 45.2), (130.5, 45.0), (127.4, 44.6), at=1945.62), "su3": AR(PINK, (127.8, 50.6), (127.2, 48.6), (126.8, 46.4), at=1945.62),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.03)


def FRONTS():
    box = tlkit.box
    china, burma_, papua, manch = box(100, 21.4, 122, 43), box(92, 14, 101, 27), box(140.5, -11, 149.5, -3), box(112, 38, 141, 55)
    luzon = box(119, 13, 124, 19.5)
    FIGHT = ((1937, china), (1941.95, tlkit.union(china, burma_)), (1942.9, tlkit.union(china, burma_, papua)), (1944.3, tlkit.union(china, burma_)), (1945.1, tlkit.union(china, burma_, luzon)), (1945.3, tlkit.union(china, burma_)), (1945.606, tlkit.union(china, manch, burma_)), (1945.65, box(0, 0, 0, 0)))
    fight = lambda y: [g for a, g in FIGHT if a <= y][-1]
    t = spans([y for y in MOMENTS if y < 1945.65], 1945.65)
    out = war().fronts(t, pairs=("cb",), within=lambda y: china, least=1.0) + war().fronts([q for q in t if q[0] > IN41 + .01], pairs=("ab",), within=fight, least=0.5) + war().fronts([q for q in t if q[0] > SOV], pairs=("sb",), within=manch, least=0.5, slim=0.1)
    return out


def LIMITS():
    """how far out to sea Japan's reach went, for the app to draw faintly (the user, 2026-12-31: the one line the colours can't show)"""
    SEAL = {1942.14: None, 1942.37: ("may42", "java"), 1942.44: ("jun42", "java"), 1943.1: ("feb43", "java"), 1943.93: ("nov43", "java"), 1944.45: ("nov43", "java"), 1944.62: ("jul44", "java2"), 1944.83: ("oct44", "java2"), 1944.94: ("oct44", "java2"), 1945.2: ("mar45", "java2"), 1945.36: ("mar45", "java3"),
            1945.48: ("jun45", "java3"), 1945.604: ("jun45", "java3"), 1945.62: ("jun45", "java3")}
    from warstory import curve
    t = spans([y for y in MOMENTS if y < 1945.65], 1945.65)
    return [{"n": "Limit of Japan's reach", "col": RED, "from": a, "to": b, "pts": [[round(x, 2), round(y, 2)] for x, y in curve(R[k], 0.5)]} for a, b in t for k in SEAL.get(a) or ()]
