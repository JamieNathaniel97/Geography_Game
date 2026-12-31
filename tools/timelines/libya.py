"""Libya, 1911–1951 (Timelines.md priority 3, "Libya", kind C): a story on the time machine's world map. The Ottoman Empire's last land in Africa; Italy's attack (1911) and the peace of 1912; its columns reach Fezzan (1914) and are thrown back to a few ports (1915); the Tripolitanian Republic (1918) and the Senussi emirate
(1920); the Fascists' conquest (1923–1932), the camps of Cyrenaica and Omar al-Mukhtar's death (1931); one colony named Libya (1934); the war in the desert (1940–1943); British and French rule (1943–1951); Cyrenaica's emirate and the United Nations' vote (1949); and independence (1951).

Shapes: today's Libya, Natural Earth's districts, and tools/colonies.py for the neighbours. By hand, approximate: the ports Italy held in 1911 and 1915 (circles round the towns), the strip of coast it held in Cyrenaica from 1916, the hills where al-Mukhtar fought, and the Sarra Triangle (Libya south of 22° N and west of 25° E:
Sudan's until the treaty of 20 July 1934). The Tripolitanian Republic is drawn as the districts between the Nafusa hills and Misrata. Fezzan under France (1943–1951) is five districts and Ghadames, as in tools/colonies.py; whether the oases of Jufra (Hun) were in it isn't clear from the sources, so they're drawn as Britain's.

Facts from English Wikipedia, in my own words, read 2026-12-26: "Italo-Turkish War" (war declared 29 September 1911; the ports taken 3–21 October; the first bomb from a plane, 1 November; the treaty of 18 October 1912; the massacre in Tripoli after Sciara Sciat), "Italian colonization of Libya" (100,000 people deported;
40,000 dead in the camps by September 1933; 108,419 Italians in 1939), "Second Italo-Senussi War" (the north-west retaken 1923–1924; Fezzan 1930), "Libyan genocide (1929–1934)" (20,000 to 100,000 dead), "Battle of Gasr Bu Hadi" (29 April 1915), "Murzuk" (occupied in 1914), "Senussi campaign" (Ghat, August 1914), "Tripolitanian Republic",
"Emirate of Cyrenaica" (1 March 1949), "Omar al-Mukhtar" (born 1858; hanged 16 September 1931), "Italian Cyrenaica" (Jaghbub 1926, the 29th parallel 1928, Kufra 1931), "Libya–Sudan border", "Capture of Kufra" (1 March 1941), "Siege of Tobruk" (231 days), "Allied administration of Libya", "Idris of Libya" and "Kingdom of Libya"
(24 December 1951; oil in 1959).
"""
import functools

import shapely

import colonies
import tlkit
from worldstory import cells, route, stop

TITLE = "Libya, 1911–1951"
KIND, MAP, GROUP = "story", "world", "country"
SUBJECTS = ["LBY"]
MIN, MAX = 1911, 1952
CREDIT = "Borders: the app's world map, Natural Earth and Cliopatria (CC BY 4.0); approximate. Flags: Wikimedia Commons."
NOTE = "What each side held in the desert is approximate."

GOLD, RED, ITALY, BLUE, ORANGE = "#d9a62e", "#c8506e", "#58b8d8", "#4d6fc4", "#c9742e"
HOLDERS = {
    "ott": {"n": "The Ottoman Empire", "short": "Ottoman Empire", "col": "#8a9a4a", "flags": [(MIN, "ottoman-1844")], "years": "until 1912", "cap": "Tripoli", "note": "Two provinces, Tripoli and Benghazi. In the desert the sultan's officers had little power."},
    "it": {"n": "Held by Italy", "short": "Held by Italy", "col": ITALY, "flags": [(MIN, "it-1861")], "years": "1911–1943", "cap": "Tripoli", "note": "Two colonies, Tripolitania and Cyrenaica, until 1934."},
    "free": {"n": "Held by Libyans", "short": "Held by Libyans", "col": GOLD, "light": True, "years": "1912–1932", "note": "Many different peoples and leaders. Italy claimed all of it."},
    "sen": {"n": "Led by the Senussi", "short": "The Senussi", "col": ORANGE, "years": "until 1932", "note": "A Muslim brotherhood, whose lodges in the oases ran schools and trade. Idris was its head from 1916."},
    "rep": {"n": "The Tripolitanian Republic", "short": "Tripolitanian Republic", "col": "#3f9f5f", "years": "1918–1923", "cap": "Al ‘Aziziya", "note": "Four chiefs led it together. No other country recognised it."},
    "br": {"n": "Held by Britain", "short": "Held by Britain", "col": RED, "flags": [(MIN, "uk")], "years": "1943–1951", "cap": "Tripoli", "note": "Tripolitania and Cyrenaica."},
    "fr": {"n": "Held by France", "short": "Held by France", "col": BLUE, "years": "1943–1951", "flags": [(MIN, "fr")], "cap": "Sabha", "note": "Fezzan and Ghadames. The Free French took the oasis of Kufra in 1941, and gave it to Britain to guard."},
    "cyr": {"n": "The Emirate of Cyrenaica", "short": "Cyrenaica", "col": ORANGE, "flags": [(MIN, "cyrenaica")], "years": "1949–1951", "cap": "Benghazi", "note": "Ruled by Idris. Only Britain recognised it, and its army stayed."},
    "ly": {"n": "Libya", "short": "Libya", "col": "#3f9f5f", "flags": [(MIN, "ly")], "years": "since 24 December 1951", "cap": "Tripoli and Benghazi", "note": "A kingdom until 1969, of three provinces: Tripolitania, Cyrenaica and Fezzan."},
    "egy": {"n": "Egypt, with British troops there until 1956", "short": "Egypt", "col": RED, "light": True},
    "ob": {"n": "Sudan, run by Britain", "short": "Sudan (British)", "col": RED, "light": True},
    "of": {"n": "Ruled by France", "short": "Ruled by France", "col": BLUE, "light": True},
}

TRIPOLI, HOMS, BENGHAZI, DERNA, TOBRUK, CYRENE = (13.19, 32.88), (14.26, 32.65), (20.07, 32.12), (22.64, 32.76), (23.98, 32.08), (21.86, 32.82)


@functools.cache
def lands():
    c = tlkit.country
    P = shapely.Polygon
    both = lambda g, h: tlkit.polygonal(g.intersection(h))
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    A = lambda *n: tlkit.polygonal(tlkit.admin1("LBY", list(n)).intersection(c("LBY")))
    soft = lambda g, r: g.buffer(-r).buffer(2 * r).buffer(-r)  # (rounds a hand-drawn line's corners)
    disc = lambda r, *q: both(c("LBY"), tlkit.union(*[shapely.Point(p).buffer(r) for p in q]))
    ly = c("LBY")
    sarra = both(ly, P([(17, 18.5), (26, 18.5), (26, 22), (17, 22)]))
    cyr = tlkit.split(ly, {"e": A("Al Butnan", "Al Qubbah", "Al Jabal al Akhdar", "Al Marj", "Benghazi", "Ajdabiya", "Al Kufrah")}, reach=0.12)["e"]
    fez = A("Sabha", "Murzuq", "Ghat", "Wadi al Hayaa", "Ash Shati'")
    juf, gha = A("Al Jufrah"), both(A("Ghadamis"), tlkit.box(9, 28, 12.3, 31.05))
    old = cut(ly, sarra)
    north = both(ly, soft(P([(9.0, 29.7), (9.7, 29.75), (10.6, 30.3), (11.7, 30.95), (13.0, 31.2), (14.1, 31.45), (15.0, 31.2), (15.8, 30.75), (16.9, 30.3), (18.2, 29.9), (19.3, 29.75), (20.3, 30.2), (20.7, 30.9), (20.6, 34), (9.0, 34)]), 0.25))
    rep = cut(both(ly, soft(P([(11.3, 33.6), (10.95, 32.3), (11.2, 31.75), (12.2, 31.45), (13.1, 31.2), (14.1, 31.35), (14.9, 31.55), (15.5, 31.95), (15.75, 32.6), (14.5, 33.4)]), 0.2)), disc(0.27, TRIPOLI), disc(0.2, HOMS))
    ports = disc(0.24, TRIPOLI, HOMS, BENGHAZI, DERNA, TOBRUK)
    more = disc(0.3, TRIPOLI, HOMS, BENGHAZI, DERNA, TOBRUK, (12.08, 32.93), (15.1, 32.37), CYRENE)
    few = disc(0.24, TRIPOLI, HOMS, BENGHAZI, DERNA, CYRENE, TOBRUK)
    sea = tlkit.box(19.5, 30, 26, 34.5).difference(ly)
    strip = both(both(cyr, tlkit.box(19.8, 31.7, 25.3, 34)), max(getattr(tlkit.polygonal(sea), "geoms", [sea]), key=lambda p: p.area).buffer(0.33))
    hills = both(cyr, P([(20.75, 32.4), (21.3, 32.62), (22.0, 32.62), (22.6, 32.5), (23.1, 32.05), (22.6, 31.6), (21.6, 31.5), (20.9, 31.8)]))
    line29 = both(ly, tlkit.box(9, 29, 26, 34))
    return {"ly": ly, "sarra": sarra, "old": old, "cyr": cut(cyr, sarra), "cyrall": cyr, "fez": fez, "juf": juf, "gha": gha, "french": tlkit.union(fez, gha), "north": north, "rep": rep, "ports": ports, "more": more, "few": few, "strip": strip,
            "hills": hills, "line29": line29, "kufra": cut(A("Al Kufrah"), sarra), "west14": cut(old, cyr), "coast14": both(cyr, soft(P([(19.5, 31.55), (20.5, 31.5), (21.5, 31.3), (22.6, 31.4), (23.5, 31.62), (24.4, 31.6), (25.4, 31.4), (25.4, 34), (19.5, 34)]), 0.2)), "jagh": both(cyr, tlkit.box(23.3, 29, 25.3, 30.4)), "tob": disc(0.22, TOBRUK), "kuf": disc(0.75, (23.3, 24.2))}


@functools.cache
def pieces():
    L = lands()
    U, cut = tlkit.union, lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    box = (2, 15.5, 38, 39)
    both = lambda g, h: tlkit.polygonal(g.intersection(h))

    def around(y, *own):
        ly = U(L["ly"], *own)
        o = {"egy": tlkit.country("EGY"), "ob": cut(tlkit.country("SDN"), ly), "of": tlkit.near(cut(colonies.held("france", y).buffer(0), ly), *box)}
        if y < 1934.55:
            o["ob"] = U(o["ob"], L["sarra"])
        return {k: g for k, g in o.items() if not g.is_empty}

    was = L["old"]
    cy, west = L["cyr"], L["west14"]
    return cells([
        (1911.0, {"ott": was, **around(1911.1)}),
        (1911.8, {"it": L["ports"], "ott": was, **around(1911.9)}),
        (1912.8, {"it": L["more"], "free": was, **around(1912.85)}),
        (1914.6, {"it": U(west, L["coast14"]), "free": was, **around(1914.6)}),
        (1915.55, {"it": L["few"], "free": was, **around(1915.6)}),
        (1918.88, {"it": U(L["few"], L["strip"]), "rep": L["rep"], "sen": cy, "free": was, **around(1918.9)}),
        (1924.4, {"it": U(L["north"], L["strip"]), "sen": cy, "free": was, **around(1924.5)}),
        (1928.2, {"sen": U(L["hills"], cut(L["kufra"], L["line29"])), "it": U(L["line29"], L["juf"], L["gha"]), "free": was, **around(1928.3)}),
        (1930.1, {"sen": U(L["hills"], cut(L["kufra"], L["line29"])), "it": was, **around(1930.2)}),
        (1931.05, {"sen": L["hills"], "it": was, **around(1931.1)}),
        (1932.05, {"it": was, **around(1932.2)}),
        (1934.55, {"it": L["ly"], **around(1934.6)}),
        (1941.28, {"br": L["tob"], "fr": L["kuf"], "it": L["ly"], **around(1941.6)}),
        (1943.06, {"fr": L["french"], "br": L["ly"], **around(1943.2)}),
        (1949.16, {"cyr": L["cyrall"], "fr": L["french"], "br": L["ly"], **around(1949.2)}),
        (1951.978, {"ly": L["ly"], **around(1951.98)}),
    ], HOLDERS, tol=0.03, tiny=0.004, clip="50")


V = tlkit.view
V_ALL = V(8.6, 18.6, 26.4, 35.2)
V_COAST = V(10.6, 26.0, 25.6, 35.0)
V_EAST = V(18.6, 28.6, 26.2, 34.2)
V_WAR = V(9.5, 20.0, 31.5, 35.5)
SABHA, MURZUK, GHAT, KUFRA = (14.43, 27.04), (13.92, 25.92), (10.18, 24.97), (23.3, 24.2)
ORG = "#ff8a3c"
ROUTES = {
    "leclerc": route([(18.6, 18.0), (16.4, 21.6), (14.6, 24.6), (14.43, 27.04), (13.6, 30.2), (13.19, 32.6)], [(1942.95, 1), (1943.0, 3), (1943.08, 6)], "#7fa0ff", "The Free French, 1942–1943", kind="arrow", slim=True, sea=False),
    "eighth": route([(28.95, 30.75), (27.2, 31.25), (25.95, 31.5), (25.1, 31.5), (23.9, 31.95), (23.1, 32.2), (22.6, 32.6), (21.2, 32.5), (20.2, 32.0), (20.25, 30.8), (19.2, 30.2), (17.9, 30.55), (16.6, 31.1), (15.5, 31.5), (15.0, 32.25), (14.2, 32.55), (13.4, 32.72)], [(1942.85, 1), (1942.9, 9), (1943.07, 17)], ORG, "Britain's army, 1942–1943", kind="arrow", slim=True, land=(), dot=True, sea=False),
}
STOPS = [
    stop(1911.6, "In 1911 this is the Ottoman Empire's last land in Africa. France and Britain have taken the others, and Italy, a young country, wants an empire too.", V_ALL,
         [("capital", *TRIPOLI, "Tripoli"), ("city", *BENGHAZI, "Benghazi"), ("city", *MURZUK, "Murzuk")]),
    stop(1911.85, "In September 1911 Italy attacks, and takes the main ports. One of its pilots drops the first bombs ever from a plane. In Tripoli its soldiers kill thousands of civilians.", V_COAST,
         [("battle", *TRIPOLI, "Tripoli"), ("battle", *BENGHAZI, "Benghazi"), ("battle", *TOBRUK, "Tobruk")]),
    stop(1912.85, "The Ottomans and local fighters hold the land behind the ports. But war is starting in the Balkans, so in October 1912 the Ottomans give Libya up. Most Libyans don't.", V_COAST,
         [("city", *TRIPOLI, "Tripoli"), ("city", *BENGHAZI, "Benghazi"), ("city", *DERNA, "Derna")]),
    stop(1914.65, "By August 1914 Italy's soldiers have crossed the desert to the oases of Murzuk and Ghat. They won't hold them for long.", V_ALL,
         [("flag", *MURZUK, "Murzuk"), ("flag", *GHAT, "Ghat"), ("city", *TRIPOLI, "Tripoli")]),
    stop(1915.6, "Libyans rise. In April 1915 they destroy an Italian army near Sirte. By August Italy holds only a few ports, though it still calls all of Libya its own.", V_COAST,
         [("battle", 16.67, 31.0, "Gasr Bu Hadi"), ("city", *TRIPOLI, "Tripoli"), ("city", *TOBRUK, "Tobruk")]),
    stop(1918.92, "In 1918 four chiefs near Tripoli declare a republic, the first in the Arab world. No country recognises it, and by 1920 its leaders are fighting each other.", V_COAST,
         [("star", 13.02, 32.53, "Al ‘Aziziya"), ("city", 15.1, 32.37, "Misrata")]),
    stop(1920.85, "In the east a Muslim brotherhood leads, the Senussi. In 1920 Italy accepts its head, Idris, as Emir of Cyrenaica. He rules from inland oases.", V_ALL,
         [("crown", 20.22, 30.76, "Ajdabiya"), ("city", *KUFRA, "Kufra"), ("city", 24.52, 29.75, "Jaghbub")]),
    stop(1924.5, "In 1922 Mussolini's Fascists take power in Italy. They tear up the deals, and send armies. Idris flees to Egypt. By 1924 most people in the west are under Italy.", V_COAST,
         [("city", *TRIPOLI, "Tripoli"), ("city", 20.22, 30.76, "Ajdabiya"), ("city", 12.98, 31.43, "Mizda")]),
    stop(1930.2, "Early in 1930 they take Fezzan, in the south-west. In the hills of the east Omar al-Mukhtar, a teacher in his seventies, still fights on.", V_ALL,
         [("battle", 21.7, 32.2, "The Green Mountain"), ("flag", *MURZUK, "Murzuk")]),
    stop(1931.72, "To break him, Italy drives 100,000 people, half of the east, into camps in the desert. About 40,000 die. In September 1931 it hangs him. Some historians call it genocide.", V_EAST,
         [("city", 20.25, 31.67, "Suluq"), ("city", 20.12, 31.25, "El Magrun"), ("city", 19.26, 30.29, "El Agheila"), ("city", *BENGHAZI, "Benghazi")]),
    stop(1934.6, "In 1934 Italy joins its two colonies, and brings back an ancient name for them: Libya. By 1939 over 100,000 Italians live there, many on land taken from Libyans.", V_ALL,
         [("capital", *TRIPOLI, "Tripoli"), ("city", *BENGHAZI, "Benghazi"), ("label", 22.4, 20.8, "Sarra Triangle")]),
    stop(1941.6, "In the Second World War armies chase each other along the coast. In 1941 Australians and others hold Tobruk against Germany and Italy for 231 days.", V_WAR,
         [("battle", *TOBRUK, "Tobruk"), ("city", *KUFRA, "Kufra"), ("city", 28.95, 30.83, "El Alamein"), ("capital", *TRIPOLI, "Tripoli")]),
    stop(1943.1, "In January 1943 Britain's army reaches Tripoli, and Free French soldiers cross the desert from Chad. Italy's rule is over. Britain runs the north, and France the south-west.", V(9.5, 17.4, 31.5, 35.5),
         [("flag", *TRIPOLI, "Tripoli"), ("city", *SABHA, "Sabha")]),
    stop(1949.4, "In March 1949 Idris declares Cyrenaica independent. Britain and Italy want to split up the rest. But the United Nations votes for one free country, by 1952.", V_ALL,
         [("crown", *BENGHAZI, "Benghazi"), ("city", *TRIPOLI, "Tripoli")]),
    stop(1951.98, "On 24 December 1951 Libya becomes independent, the first country to do so through the United Nations. Idris is its king. It's very poor: oil isn't found until 1959.", V_ALL,
         [("capital", *TRIPOLI, "Tripoli"), ("capital", *BENGHAZI, "Benghazi"), ("label", 13.5, 30.2, "Tripolitania"), ("label", 14.2, 25.6, "Fezzan"), ("label", 22.4, 27.6, "Cyrenaica")]),
]
