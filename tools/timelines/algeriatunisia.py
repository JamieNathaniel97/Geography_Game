"""Algeria and Tunisia, 1830–1962 (Timelines.md priority 3, "Algeria and Tunisia", kind C): a story on the time machine's world map. Two lands that were the Ottoman Empire's on paper (1830); France takes Algiers (1830) and the ports; Abdelkader's state (1832–1847); Constantine (1837); Algeria becomes part of France (1848);
Kabylia (1857) and its revolt (1871); Tunisia's protectorate (1881); the Sahara (1882–1903); the Second World War (1942–1943); Sétif (1945); the Algerian War (1954–1962); Tunisia's independence (1956) and Algeria's (1962).

Shapes: today's countries and Natural Earth's provinces of Algeria and Tunisia, put together by the date France took each (approximate, as the provinces are today's); the Regency of Algiers of 1829 is Cliopatria's; tools/colonies.py for the neighbours. By hand, approximate: the ports held in 1830–1837 (circles round the towns).
Abdelkader's state is drawn as the provinces that the treaty of Tafna (1837) left him in the west and the middle, about two-thirds of what France then called Algeria. In 1942–1943 the German and Italian side of Tunisia is its eastern provinces.

Facts from English Wikipedia, in my own words, read 2026-12-26: "French conquest of Algeria" (the fly-whisk, 29 April 1827; 34,000 soldiers, 14 June 1830; Algiers, 5 July; plunder; 500,000 to 1 million dead in the first three decades, of about 3 million), "Invasion of Algiers (1830)", "Emir Abdelkader" (chosen 1832; the caves of 1844–1845;
surrender in December 1847), "Treaty of Tafna" (30 May 1837), "Ahmed Bey ben Mohamed Chérif" (Constantine, 13 October 1837), "French Algeria" (part of France in 1848; 109,380 Europeans in 1847; one million settlers and nine million Muslims), "Lalla Fatma N'Soumer" (Kabylia, July 1857), "Mokrani Revolt" (450,000 hectares),
"French conquest of Tunisia" (Bardo, 12 May 1881), "French protectorate of Tunisia", "M'zab" (1882), "Tunisian campaign" (over 260,000 prisoners), "Sétif and Guelma massacre" (102 dead, then 3,000 to 30,000 by historians' estimates), "Algerian War" (1 November 1954; over 2 million moved; 400,000 to 1.5 million dead; 99.72%),
"Tunisian independence" (20 March 1956), "Kingdom of Tunisia" (a republic, 25 July 1957), "Bizerte crisis" (July 1961; 630 Tunisians dead; handed over 15 October 1963), "Pied-Noir" (about 800,000 left) and "Harki" (at least 30,000 killed).
"""
import functools

import shapely

import colonies
import tlkit
from worldstory import cells, route, stop

TITLE = "Algeria and Tunisia, 1830–1962"
KIND, MAP, GROUP = "story", "world", "country"
SUBJECTS = ["DZA", "TUN"]
MIN, MAX = 1830, 1963
CREDIT = "Borders: the app's world map, Natural Earth and Cliopatria (CC BY 4.0); approximate. Flags: Wikimedia Commons."
NOTE = "What each side held inland is approximate until about 1903."

GOLD, BLUE, GREEN, PINK = "#d9a62e", "#4d6fc4", "#3f9f5f", "#c060b0"
HOLDERS = {
    "reg": {"n": "The Regency of Algiers", "short": "Algiers", "col": "#5f9f3f", "years": "until 1830", "cap": "Algiers", "note": "Ottoman on paper. A ruler called the dey ran it, with three beys under him."},
    "tun": {"n": "Tunis, ruled by a bey", "short": "Tunis", "col": PINK, "light": True, "years": "until 1881", "cap": "Tunis", "note": "Ottoman on paper, but the beys, of one family since 1705, ruled it themselves."},
    "abd": {"n": "Abdelkader's state", "short": "Abdelkader", "col": GREEN, "flags": [(MIN, "abdelkader")], "years": "1832–1847", "cap": "Mascara, then Tagdemt", "note": "It had its own army, taxes, courts and coins. The flag is from a museum's copy."},
    "free": {"n": "Other Algerians, not under France", "short": "Other Algerians", "col": GOLD, "light": True, "years": "until about 1903", "note": "Arab and Berber peoples who ruled themselves. In the east the last Ottoman bey, Ahmed, held out in the hills until 1848."},
    "fr": {"n": "French Algeria", "short": "French Algeria", "col": BLUE, "flags": [(MIN, "fr")], "years": "1830–1962", "cap": "Algiers", "note": "From 1848 France counted the north as a part of France itself. The army ran the south."},
    "rev": {"n": "In revolt, 1871", "short": "In revolt", "col": "#c8506e", "hatch": True, "inner": True},
    "tp": {"n": "Tunisia, under French rule", "short": "Tunisia (French)", "col": BLUE, "hatch": True, "inner": True, "flags": [(MIN, "tn")], "years": "1881–1956", "cap": "Tunis", "note": "The bey stayed on the throne, but a French official made the decisions."},
    "ax": {"n": "Held by Germany and Italy", "short": "Germany and Italy", "col": "#8a6a4a", "years": "November 1942 – May 1943"},
    "tn": {"n": "Tunisia", "short": "Tunisia", "col": PINK, "flags": [(MIN, "tn")], "years": "since 20 March 1956", "cap": "Tunis", "note": "A kingdom for its first 16 months, then a republic."},
    "bz": {"n": "Bizerte, France's naval base", "short": "Bizerte (French)", "col": BLUE, "years": "until October 1963"},
    "dz": {"n": "Algeria", "short": "Algeria", "col": GREEN, "flags": [(MIN, "dz")], "years": "since 5 July 1962", "cap": "Algiers"},
    "of": {"n": "Ruled by France", "short": "Ruled by France", "col": BLUE, "light": True},
    "oi": {"n": "Ruled by Italy", "short": "Ruled by Italy", "col": "#58b8d8", "light": True},
    "ob": {"n": "Run by Britain", "short": "Run by Britain", "col": "#c8506e", "light": True},
}

ALGIERS, ORAN, BONE, BOUGIE, TUNIS, BIZERTE = (3.06, 36.77), (-0.64, 35.7), (7.76, 36.9), (5.07, 36.75), (10.18, 36.8), (9.87, 37.27)


@functools.cache
def lands():
    c = tlkit.country
    both = lambda g, h: tlkit.polygonal(g.intersection(h))
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    dza, tun = c("DZA"), c("TUN")
    A = lambda names: tlkit.polygonal(tlkit.admin1("DZA", names.split("+")).intersection(dza))
    T = lambda names: tlkit.polygonal(tlkit.admin1("TUN", names.split("+")).intersection(tun))
    disc = lambda r, *q: both(dza, tlkit.union(*[shapely.Point(p).buffer(r) for p in q]))
    south = "Adrar+Tamanghasset+Illizi+Tindouf+Béchar"
    middle = "Ouargla+Ghardaïa+Naâma+El Bayadh+Laghouat+El Oued+Djelfa+Biskra"
    north = cut(dza, A(south), A(middle))
    P = shapely.Polygon
    soft = lambda g, r: g.buffer(-r).buffer(2 * r).buffer(-r)  # (rounds a hand-drawn line's corners)
    above = lambda *line: both(dza, soft(P([(-9, 39), *line, (13, 39)]), 0.25))  # (Algeria north of a line)
    reg = both(tlkit.polity(1163, 1829), dza)
    kab = A("Tizi Ouzou+Béjaïa+Jijel")
    kabylia = both(cut(kab, disc(0.12, BOUGIE)), tlkit.box(3.8, 36, 6.4, 37.2))
    east = A("Constantine+Annaba+El Tarf+Guelma+Skikda+Mila")
    west = tlkit.union(A("Tlemcen+Aïn Témouchent+Sidi Bel Abbès+Mascara+Saïda+Relizane+Mostaganem+Chlef+Tiaret+Tissemsilt+Aïn Defla+Médéa+Bouira+M'Sila"), A("Djelfa+Laghouat+El Bayadh+Naâma"))
    mitidja = both(A("Alger+Blida+Tipaza+Boumerdès"), tlkit.box(2.4, 36.35, 3.6, 37))
    ports = disc(0.2, ORAN, (-0.31, 35.85), (0.09, 35.93), BONE, BOUGIE)
    s57 = above((-3, 33.75), (-1.2, 33.55), (0.4, 33.35), (1.8, 33.3), (2.9, 33.25), (4.2, 33.3), (5.2, 32.75), (6.2, 32.55), (7.2, 32.9), (8.6, 33.5))  # (Laghouat 1852, Tuggurt and its valley 1854)
    s82 = above((-3, 31.9), (-1.0, 32.0), (0.8, 31.8), (2.4, 31.6), (3.7, 31.5), (5.3, 31.2), (7.0, 31.3), (9.8, 31.0))  # (Aïn Sefra 1881, the M'zab 1882, Ouargla)
    s47 = cut(both(dza, tlkit.union(reg, north, both(A("Biskra"), tlkit.box(4, 34.3, 7, 36)))), kabylia)
    revolt = both(dza, soft(P([(3.45, 37.2), (3.5, 36.45), (3.85, 35.95), (4.6, 35.65), (5.5, 35.55), (6.2, 35.85), (6.45, 36.5), (6.2, 37.3)]), 0.2))
    axis = T("Bizerte+Tunis+Manubah+Ben Arous (Tunis Sud)+Nabeul+Zaghouan+Sousse+Monastir+Mahdia+Kairouan+Sfax+Gabès+Médenine+Tataouine+Kebili")
    axis = tlkit.split(tun, {"ax": axis, "al": T("Béja+Gafsa+Jendouba+Kassérine+Le Kef+Sidi Bou Zid+Siliana+Tozeur")}, reach=0.15)["ax"]
    return {"dza": dza, "tun": tun, "north": north, "kabylia": kabylia, "east": east, "west": cut(both(west, reg), mitidja, ports), "revolt": revolt, "ajjer": both(A("Illizi"), tlkit.box(6, 22.5, 12.2, 26.7)), "mitidja": mitidja, "ports": ports, "s57": s57, "s82": s82, "reg": reg, "axis": axis, "algiers": disc(0.13, ALGIERS), "biz": both(tun, shapely.Point(BIZERTE).buffer(0.12)),
            "tind": A("Tindouf"), "s47": s47}


@functools.cache
def pieces():
    L = lands()
    U, cut = tlkit.union, lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    box = tlkit.box(-18, 12, 26, 38.5)
    dza, tun = L["dza"], L["tun"]

    def around(y):
        o = {k: tlkit.polygonal(cut(colonies.held(who, y).buffer(0), dza, tun).intersection(box)) for k, who in (("of", "france"), ("oi", "italy"), ("ob", "britain"))}
        return {k: g for k, g in o.items() if not g.is_empty and g.area > 0.5}

    T = {"tun": tun}
    coast = U(L["mitidja"], L["ports"])
    return cells([
        (1830.0, {"reg": L["reg"], "free": dza, **T}),
        (1830.52, {"fr": L["algiers"], "free": dza, **T}),
        (1833.7, {"fr": coast, "abd": L["west"], "free": dza, **T}),
        (1837.79, {"fr": U(coast, L["east"]), "abd": L["west"], "free": dza, **T}),
        (1844.5, {"fr": L["s47"], "free": dza, **T}),
        (1854.95, {"fr": cut(L["s57"], L["kabylia"]), "free": dza, **T}),
        (1857.53, {"fr": L["s57"], "free": dza, **T}),
        (1871.2, {"rev": L["revolt"], "fr": L["s57"], "free": dza, **T}),
        (1872.1, {"fr": L["s57"], "free": dza, **T}),
        (1881.36, {"fr": L["s57"], "tp": tun, "free": dza}),
        (1882.9, {"fr": L["s82"], "tp": tun, "free": dza}),
        (1902.35, {"fr": cut(dza, L["tind"], L["ajjer"]), "tp": tun, "free": dza, **around(1903.0)}),
        (1934.3, {"fr": dza, "tp": tun, **around(1942.5)}),
        (1942.88, {"fr": dza, "ax": L["axis"], "tp": tun, **around(1943.0)}),
        (1943.36, {"fr": dza, "tp": tun, **around(1945.4)}),
        (1951.98, {"fr": dza, "tp": tun, **around(1954.8)}),
        (1956.17, {"fr": dza, "tp": tun, **around(1956.2)}),
        (1956.22, {"fr": dza, "bz": L["biz"], "tn": tun, **around(1956.3)}),
        (1960.5, {"fr": dza, "bz": L["biz"], "tn": tun, **around(1960.99)}),
        (1962.508, {"dz": dza, "bz": L["biz"], "tn": tun}),
    ], HOLDERS, tol=0.025, tiny=0.004, clip="50")


V = tlkit.view
V_NORTH = V(-2.6, 27.6, 11.9, 38.4)
V_ALGIERS = V(-0.8, 32.6, 7.6, 38.0)
V_ALL = V(-9.4, 18.6, 12.4, 38.6)
V_TUN = V(5.8, 31.6, 12.4, 38.2)
CONSTANTINE, MASCARA, SETIF = (6.61, 36.36), (0.14, 35.4), (5.41, 36.19)
STOPS = [
    stop(1830.3, "In 1830 Algiers and Tunis belong to the Ottoman Empire on paper, but run themselves. In 1827 the dey of Algiers hit France's consul with a fly-whisk, over unpaid bills.", V_NORTH,
         [("capital", *ALGIERS, "Algiers"), ("capital", *TUNIS, "Tunis"), ("city", *CONSTANTINE, "Constantine")]),
    stop(1830.75, "France's king makes it his excuse. In June 1830 he sends 34,000 soldiers, who take Algiers and plunder it. Weeks later his own people drive him out. But France stays.", V_ALGIERS,
         [("ship", 2.75, 37.05, ""), ("battle", *ALGIERS, "Algiers")]),
    stop(1838.5, "In the west Abdelkader, a young scholar, unites tribes and builds a state. In 1837 France accepts it by treaty, and turns east, to take Constantine from its bey.", V_NORTH,
         [("crown", *MASCARA, "Mascara"), ("battle", *CONSTANTINE, "Constantine"), ("city", *ALGIERS, "Algiers")]),
    stop(1845.7, "In 1839 war returns. French columns burn crops and villages. In 1844 and 1845 they smoke out or wall up hundreds of people in caves. Abdelkader fights on from Morocco.", V_NORTH,
         [("city", 0.8, 36.2, "Dahra caves"), ("battle", -1.7, 35.0, "Sidi Brahim")]),
    stop(1848.9, "In December 1847 Abdelkader gives up. In 1848 France makes Algeria a part of France itself. Over 100,000 settlers have come already. Muslims have no vote.", V_NORTH,
         [("capital", *ALGIERS, "Algiers"), ("city", *ORAN, "Oran"), ("city", *BONE, "Bône (Annaba)")]),
    stop(1857.6, "In 1857 Kabylia, the north's last free part, falls. In 30 years war, hunger and disease have killed 500,000 to a million of about 3 million people.", V_ALGIERS,
         [("battle", 4.25, 36.55, "Icheriden"), ("capital", *ALGIERS, "Algiers")]),
    stop(1871.3, "In 1871 up to a third of Algerians rise, led by a Kabyle chief, Mokrani. France crushes them, and hands 450,000 hectares of their land to settlers.", V_ALGIERS,
         [("battle", 4.76, 36.07, "Bordj Bou Arréridj"), ("capital", *ALGIERS, "Algiers")]),
    stop(1881.9, "In 1881 France invades Tunisia. With soldiers at his palace, the bey signs a treaty. He keeps his throne, but loses his power. Italy, which wanted Tunisia, is furious.", V_NORTH,
         [("treaty", *TUNIS, "Tunis"), ("battle", 10.76, 34.74, "Sfax")]),
    stop(1903.0, "In 1902 French troops beat the Tuareg at Tit, in the Hoggar mountains. Algeria, once a strip by the sea, now reaches deep into the Sahara.", V_ALL,
         [("battle", 5.2, 23.0, "Tit"), ("city", 2.47, 27.2, "In Salah"), ("capital", *ALGIERS, "Algiers")]),
    stop(1943.0, "In November 1942 American and British troops land in Algeria, and Germans and Italians in Tunisia. In May 1943 the last 260,000 of them give up.", V_NORTH,
         [("battle", 8.72, 35.2, "Kasserine"), ("ship", 2.6, 37.15, ""), ("city", *ALGIERS, "Algiers"), ("city", *TUNIS, "Tunis")]),
    stop(1945.4, "On 8 May 1945 police fire on a march for freedom in Sétif. Algerians kill 102 Europeans. French soldiers and settlers then kill 3,000 to 30,000 people.", V_NORTH,
         [("city", *SETIF, "Sétif"), ("city", 7.43, 36.46, "Guelma")]),
    stop(1954.88, "On 1 November 1954 the FLN, a secret army, attacks all over Algeria. A million settlers live there, among nine million Muslims. Paris says that Algeria is France.", V_NORTH,
         [("battle", 6.55, 35.2, "Aurès hills"), ("battle", 3.9, 36.6, "Kabylia"), ("capital", *ALGIERS, "Algiers")]),
    stop(1956.25, "In Tunisia Habib Bourguiba has led the fight for freedom, much of it from French prisons. On 20 March 1956 France lets it go. It keeps a naval base at Bizerte.", V_TUN,
         [("star", *TUNIS, "Tunis"), ("ship", 9.95, 37.5, "Bizerte")]),
    stop(1957.75, "In Algiers the FLN plants bombs in cafés, and France's army tortures prisoners. It moves over 2 million villagers into camps, and fences off Tunisia with electric wire.", V_NORTH,
         [("battle", *ALGIERS, "Algiers"), ("wall", 8.15, 35.9, "Morice Line")]),
    stop(1958.5, "In May 1958 settlers and generals seize power in Algiers, and Charles de Gaulle returns to lead France. In 1959 he surprises them: Algerians may choose their own future.", V_NORTH,
         [("star", *ALGIERS, "Algiers")]),
    stop(1961.6, "In July 1961 Tunisia tries to win back Bizerte, and 630 Tunisians die. France leaves in 1963. In Algeria a secret army of settlers and officers kills to stop peace.", V_TUN,
         [("battle", *BIZERTE, "Bizerte"), ("capital", *TUNIS, "Tunis")]),
    stop(1962.52, "The war has killed 400,000 to 1.5 million Algerians. 99.7% vote for independence, and on 5 July 1962, 132 years after Algiers fell, they celebrate.", V_ALL,
         [("star", *ALGIERS, "Algiers"), ("capital", *TUNIS, "Tunis")]),
    stop(1962.9, "Within months about 800,000 settlers leave for France. Many Algerians who fought for France, the harkis, are left behind, and tens of thousands are killed.", V_NORTH,
         [("ship", 3.3, 37.3, ""), ("capital", *ALGIERS, "Algiers"), ("ship", -0.9, 36.1, "")]),
]
