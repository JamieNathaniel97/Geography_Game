"""Turkey, 1912–1939: the story (Timelines.md priority 2, kind C). The Ottoman Empire before the Balkan Wars, with Italy
taking Libya (1912); the Balkan Wars (1913); the First World War (1914), Gallipoli (1915), the Armenian genocide
(1915), the Arab lands lost (1917) and the armistice (1918); the Greek landing at Smyrna and Mustafa Kemal at Samsun
(1919); the Treaty of Sèvres, as planned (1920); the war of independence: the Sakarya (1921) and Smyrna retaken
(1922); the sultanate abolished (1922); Lausanne (1923) and the republic (1923); the caliphate abolished (1924); Mosul
left to Iraq (1926); the Latin alphabet (1928); the vote for women and the name Atatürk (1934); Montreux (1936); the
Hatay State (1938); Atatürk's death (1938); and Hatay joining Turkey (1939).

Shapes: to 1918 Cliopatria's (Seshat Global History Databank, CC BY 4.0) for that year: the Ottoman Empire (1030), the
Balkan states of 1913, Italy's Libya (Italian Africa, 594) and the Kingdom of Hejaz (738). From 1919 Natural Earth's
Turkish provinces (1:10m, public domain), cut where the zones ran: the Smyrna zone (İzmir, Manisa's west, Ayvalık, as
in the Greece timeline); the land the Greek army took in 1920–1921 (to the Eskişehir–Afyon line); Eastern Thrace (to
the Chatalja lines, 28.55° E); Cilicia (French); Antalya (Italian); Constantinople (Allied). Sèvres's plan: Armenia as
Wilson drew it (the provinces of Trabzon, Erzurum, Van and Bitlis's lands), Kurdish self-rule (east of the Euphrates,
south of Armenia), the French and Italian zones and the Zone of the Straits, all from today's provinces: approximate.

Facts from "Turkish War of Independence", "Treaty of Sèvres", "Treaty of Lausanne", "Balkan Wars", "Italo-Turkish
War", "Partition of the Ottoman Empire", "Mosul question", "Hatay State" and "Armenian genocide" (English Wikipedia,
2026-12-19). The genocide's death toll: "figures ranging from 600,000 to 1.5 million deaths" (Wikipedia, citing Morris
and Ze'evi 2019); Wikipedia's lead says "around one million".
"""
import functools

import shapely

import tlkit

TITLE = "Turkey, 1912–1939"
KIND = "story"
MAP = "world"
GROUP = "country"
SUBJECTS = ["TUR", "ottoman"]
# islands (tools/storycoast.py would go by the nearest coast): Italy took the Dodecanese in May 1912; the Cyclades, the
# Sporades and the Ionian islands were Greek long before 1912; Lesbos, Chios, Samos, Lemnos, Thasos and Samothrace from late 1912;
# Imbros and Tenedos were occupied from 1912 and Turkey's from 1923; Britain took Kamaran in 1915
_OLD, _NEW, _IMB = "gr1913", ["o1912", "gr1913"], ["o1912", "ethrace1920", "tr1923", "tr1939"]
ISLANDS = {(26.75, 36.98, 27.02, 37.5): "dodec1912", (26.2, 35.2, 28.5, 36.99): "dodec1912", (25.75, 36.7, 26.1, 37.0): _OLD,
           (24.2, 36.2, 25.75, 38.05): _OLD, (23.0, 38.0, 24.75, 39.45): _OLD, (22.8, 35.7, 23.6, 38.0): _OLD, (19.3, 37.5, 21.2, 40.0): _OLD,
           (25.6, 40.0, 26.0, 40.3): _IMB, (26.0, 39.75, 26.1, 39.9): _IMB,
           (24.4, 40.35, 25.75, 40.85): _NEW, (25.0, 39.7, 25.5, 40.1): _NEW, (25.9, 37.5, 27.1, 39.5): _NEW,
           (27.4, 40.45, 27.75, 40.75): ["o1912", "o1913", "o1915", "o1917", "o1918", "o1919", "straits1920", "ank1922b", "tr1923", "tr1939"],
           (42.5, 15.2, 42.7, 15.5): ["o1912", "o1913"], (42.6, 13.6, 42.9, 14.2): ["o1912", "o1913"], (48.2, 29.3, 48.5, 29.6): None}  # (Failaka, Kuwait's)
MIN, MAX = 1912, 1939
CREDIT = "Borders: Cliopatria (Seshat, CC BY 4.0) and Natural Earth; approximate. Flags: Wikimedia Commons."
NOTE = "Borders are approximate; the 1920 zones are the Treaty of Sèvres's plan, never carried out."

RED, BLUE, GREEN, SLATE, TEAL, GOLD, PURPLE, PINK, ORANGE, GREY, OLIVE, SAND = (
    "#d6455a", "#4c7cc2", "#5b8f4e", "#7f93b5", "#3e9c8f", "#d4a52e", "#7b52ab", "#cd5185", "#e07b39", "#5f6672",
    "#2f8f5b", "#b08d57")
HOLDERS = {
    "ottoman": {"n": "Ottoman Empire", "col": RED, "flags": [(1844, "ottoman-1844")], "years": "about 1299–1922",
                "cap": "Constantinople (Istanbul)",
                "note": "Ruled by its sultans; from 1913 in practice by the Committee of Union and Progress (the Young Turks)."},
    "ankara": {"n": "Grand National Assembly (Ankara)", "short": "Ankara government", "col": RED, "flags": [(1920, "ottoman-1844")],
               "years": "1920–1923", "cap": "Ankara",
               "note": "Mustafa Kemal's rival government, which fought the War of Independence and abolished the sultanate in 1922."},
    "turkey": {"n": "Republic of Turkey", "short": "Turkey", "col": RED, "flags": [(1923, "tr")], "years": "from 1923", "cap": "Ankara",
               "note": "Its first president was Mustafa Kemal (Atatürk), until his death in 1938."},
    "greece": {"n": "Greece", "col": BLUE, "flags": [(1822, "gr-1822")], "cap": "Athens"},
    "bulgaria": {"n": "Bulgaria", "col": GREEN, "flags": [(1879, "bg-1879")], "cap": "Sofia"},
    "serbia": {"n": "Serbia", "col": SLATE, "cap": "Belgrade"},
    "montenegro": {"n": "Montenegro", "col": SLATE, "light": True, "cap": "Cetinje"},
    "albania": {"n": "Albania", "col": TEAL, "light": True, "years": "independent from 1912", "cap": "Durrës, then Tirana"},
    "italy": {"n": "Italy", "col": OLIVE, "flags": [(1861, "it-1861")], "cap": "Rome",
              "note": "Took Libya and the Dodecanese from the Ottoman Empire in 1911–1912."},
    "hejaz": {"n": "Kingdom of Hejaz", "col": GOLD, "flags": [(1917, "hejaz-1917")], "years": "1916–1925", "cap": "Mecca",
              "note": "Sharif Hussein of Mecca's kingdom, from the Arab Revolt against the Ottomans (1916)."},
    "allied": {"n": "Occupied by the Allies", "col": GREY, "light": True, "years": "1918–1923",
               "note": "British, French and Italian troops, after the armistice of Mudros."},
    "france": {"n": "France", "col": PURPLE, "flags": [(1794, "fr")], "cap": "Paris",
               "note": "Held Cilicia from 1919 until the Treaty of Ankara (1921) with Kemal's government."},
    "armenia": {"n": "Armenia", "col": ORANGE, "flags": [(1918, "am-1918")], "years": "1918–1920", "cap": "Yerevan",
                "note": "The First Republic of Armenia, conquered in 1920 by Kemal's army and the Soviet Red Army."},
    "warmenia": {"n": "Armenia (planned)", "col": ORANGE, "light": True, "hatch": True,
                 "note": "Its border with Turkey was left to US President Wilson, who drew it in November 1920. Never carried out."},
    "kurds": {"n": "Kurdish self-rule (planned)", "col": SAND, "light": True, "hatch": True,
              "note": "A Kurdish region that could ask the League of Nations for independence within a year. Never carried out."},
    "frzone": {"n": "French zone (planned)", "col": PURPLE, "light": True, "hatch": True},
    "itzone": {"n": "Italian zone (planned)", "col": OLIVE, "light": True, "hatch": True},
    "straits": {"n": "Straits zone (planned)", "col": GREY, "light": True, "hatch": True,
                "note": "Run by an international commission; Constantinople stayed the sultan's capital."},
    "britain": {"n": "Britain", "col": PINK, "flags": [(1801, "uk")], "cap": "London",
                "note": "Ruled Iraq under a League of Nations mandate, 1920–1932."},
    "hatay": {"n": "Hatay State", "col": GOLD, "light": True, "years": "1938–1939", "cap": "Antakya",
              "note": "The Sanjak of Alexandretta, part of French-ruled Syria until 1938."},
}

M = [1912.3, 1913.7, 1914.83, 1915.3, 1915.5, 1917.9, 1918.87, 1919.38, 1920.61, 1921.7, 1922.69, 1922.84, 1923.56,
     1923.83, 1924.17, 1926.45, 1928.83, 1934.92, 1936.55, 1938.67, 1938.86, 1939]
NEXT = dict(zip(M, M[1:] + [None]))
TOL = 0.025
box = tlkit.box


@functools.cache
def clio(no, year):
    return tlkit.polity(no, year)


@functools.cache
def tr(*names):
    return tlkit.admin1("TUR", list(names), grow=0)


# the European side of the Straits (the Dardanelles, the Sea of Marmara and the Bosphorus)
EUROPE = shapely.Polygon([(25.5, 39.9), (26.18, 40.0), (26.4, 40.13), (26.68, 40.38), (27.2, 40.6), (28.0, 40.9),
                          (28.97, 40.98), (29.05, 41.1), (29.12, 41.25), (29.3, 42.3), (25.5, 42.3)])


@functools.cache
def areas():
    T = tlkit.union(tlkit.country("TUR"), tr("Hatay"))
    hatay = tlkit.polygonal(tlkit.admin1("TUR", ["Hatay"]).difference(tr("Adana", "Osmaniye", "Gaziantep", "Kilis")))  # (out to the sea at Iskenderun)
    zone = tlkit.union(tr("Izmir"), tr("Manisa").intersection(box(26.5, 38.0, 27.92, 39.4)),
                       tr("Balikesir").intersection(box(26.5, 39.1, 27.05, 39.42)))
    adv = tlkit.union(tr("Manisa"), tr("Balikesir"), tr("Bursa"), tr("Bilecik"), tr("Kütahya"), tr("Usak"),
                      tr("Eskisehir").intersection(box(29.0, 38.5, 31.0, 40.5)),
                      tr("Afyonkarahisar").intersection(box(29.5, 37.5, 30.8, 39.5)),
                      tr("Aydin").intersection(box(27.0, 37.8, 29.0, 38.3))).difference(zone)
    ethrace = T.intersection(EUROPE).intersection(box(25.5, 39.8, 28.55, 42.3))
    cpol = tr("Istanbul")
    cil21 = tlkit.union(tr("Adana"), tr("Mersin").intersection(box(34.0, 36.0, 35.5, 37.8)), tr("Osmaniye"), tr("Gaziantep"), tr("Kilis"))
    cil19 = tlkit.union(cil21, tr("K. Maras"), tr("Sanliurfa"))
    antalya = tr("Antalya")
    kars = tr("Kars", "Iğdir")
    caucasus = tlkit.union(kars, tr("Ardahan", "Artvin"))
    warmenia = tr("Trabzon", "Rize", "Gümüshane", "Bayburt", "Erzurum", "Erzincan", "Agri", "Mus", "Bitlis", "Van")
    kurds = tr("Diyarbakir", "Batman", "Siirt", "Sirnak", "Hakkari", "Mardin", "Bingöl", "Tunceli", "Elazig")
    frzone = tlkit.union(cil19, tr("Adiyaman", "Malatya", "Sivas"))
    itzone = tlkit.union(tr("Antalya", "Mugla", "Burdur", "Isparta", "Denizli", "Konya", "Karaman"),
                         tr("Aydin").intersection(box(27.0, 37.0, 29.0, 37.8)))
    straits = tlkit.union(cpol, tr("Kocaeli", "Yalova"), tr("Çanakkale").difference(EUROPE).difference(zone))
    return dict(T=T, hatay=hatay, zone=zone, adv=adv, ethrace=ethrace, cpol=cpol, cil21=cil21, cil19=cil19,
                antalya=antalya, kars=kars, caucasus=caucasus, warmenia=warmenia, kurds=kurds, frzone=frzone,
                itzone=itzone, straits=straits)


def pieces():
    A = areas()
    T, out = A["T"], []

    def P(pid, name, g, m, k, until=-1, **kw):  # (until: the moment it ends; -1 the next moment, None never)
        out.append(tlkit.piece(pid, name, g, [(m, NEXT[m] if until == -1 else until, k)], clip="110", tol=TOL, **kw))

    # ---- 1912–1918: Cliopatria's shapes
    P("o1912", "Ottoman Empire", clio(1030, 1911), 1912.3, "ottoman")
    P("libya1912", "Libya, taken by Italy", clio(594, 1912).intersection(box(9.0, 19.0, 25.5, 34.0)), 1912.3, "italy",
      from_="Ottoman until the Italo-Turkish War (1911–1912).")
    out.append(tlkit.piece("dodec1912", "The Dodecanese, taken by Italy", tlkit.country("GRC").intersection(box(26.2, 35.2, 28.5, 37.5)), [(1912.3, 1914.83, "italy")], clip=False, tol=TOL, isl=1,
                           from_="Ottoman until the Italo-Turkish War (1911–1912)."))
    P("o1913", "Ottoman Empire", clio(1030, 1913), 1913.7, "ottoman", until=1915.3)
    for pid, name, no, k in (("gr1913", "Greece", 733, "greece"), ("bg1913", "Bulgaria", 702, "bulgaria"),
                             ("rs1913", "Serbia", 806, "serbia"), ("me1913", "Montenegro", 773, "montenegro"),
                             ("al1913", "Albania", 57, "albania")):
        P(pid, name, clio(no, 1913).difference(T.buffer(0.05) if pid == "gr1913" else T), 1913.7, k)
    P("o1915", "Ottoman Empire", clio(1030, 1915), 1915.3, "ottoman", until=1917.9)
    P("o1917", "Ottoman Empire", clio(1030, 1917), 1917.9, "ottoman")
    P("hejaz1917", "Kingdom of Hejaz", clio(738, 1917), 1917.9, "hejaz")
    P("o1918", "Ottoman Empire", clio(1030, 1918).difference(A["cpol"]), 1918.87, "ottoman")
    P("cpol1918", "Constantinople, occupied by the Allies", A["cpol"], 1918.87, "allied", until=1923.83,
      from_="Occupied from 13 November 1918; British, French and Italian troops left in October 1923.")
    # ---- 1919: the Greek landing
    rest19 = T.difference(A["hatay"]).difference(A["zone"]).difference(A["cpol"]).difference(A["cil19"]).difference(
        A["antalya"]).difference(A["caucasus"])
    P("o1919", "Ottoman Empire", rest19, 1919.38, "ottoman")
    P("zone1919", "The Smyrna zone", A["zone"], 1919.38, "greece", from_="Greek troops landed at Smyrna on 15 May 1919.")
    P("cil1919", "Cilicia, occupied by the Allies", A["cil19"], 1919.38, "allied",
      from_="British troops, replaced by French troops in November 1919.")
    P("antalya1919", "Antalya, occupied by Italy", A["antalya"], 1919.38, "allied", from_="Italian troops landed in March 1919.")
    arm = tlkit.union(tlkit.country("ARM"), A["kars"])
    P("arm1919", "Republic of Armenia", arm, 1919.38, "armenia", until=1921.7,
      from_="Kars was Russian 1878–1918; Armenia held it from 1919 until Turkish forces took it in October 1920.")
    # ---- 1920: the Treaty of Sèvres, as planned
    plan = [("warmenia", "Armenia, as Sèvres planned it", A["warmenia"]), ("kurds", "Kurdish self-rule, as Sèvres planned it", A["kurds"]),
            ("frzone", "French zone of influence", A["frzone"]), ("itzone", "Italian zone of influence", A["itzone"]),
            ("straits", "The Zone of the Straits", A["straits"])]
    taken = tlkit.union(A["zone"], A["ethrace"], arm, A["cpol"])  # (Constantinople: occupied, drawn as such)
    for k, name, g in plan:
        g = g.difference(taken)
        P(f"{k}1920", name, g, 1920.61, k)
        taken = tlkit.union(taken, g)
    P("o1920", "Left to the sultan", T.difference(A["hatay"]).difference(taken).difference(A["caucasus"]), 1920.61, "ottoman",
      from_="Most of it was held by Kemal's government in Ankara, which rejected the treaty.")
    P("zone1920", "The Smyrna zone", A["zone"], 1920.61, "greece",
      from_="Left to Greece to run for five years by the Treaty of Sèvres, then a vote; Turkish forces took it in September 1922.")
    P("ethrace1920", "Eastern Thrace", A["ethrace"], 1920.61, "greece", until=1922.84,
      from_="Given to Greece by the Treaty of Sèvres, and held from July 1920; given up in October 1922 (the armistice of Mudanya).")
    # ---- 1921–1923: the war of independence
    ank21 = T.difference(A["hatay"]).difference(A["zone"]).difference(A["adv"]).difference(A["ethrace"]).difference(
        A["cpol"]).difference(A["cil21"])
    P("ank1921", "Held by the Ankara government", ank21, 1921.7, "ankara")
    # (one piece with the zone: two pieces of one colour side by side would show a seam between them)
    P("adv1921", "The Smyrna zone and the land the Greek army took", tlkit.union(A["zone"], A["adv"]), 1921.7, "greece",
      from_="The zone from May 1919; Bursa and Uşak taken in the summer of 1920, Eskişehir, Kütahya and Afyon in 1921; all lost in August–September 1922.")
    P("cil1921", "Cilicia, held by France", A["cil21"], 1921.7, "france",
      from_="Given back to Turkey by the Treaty of Ankara (October 1921); the French left in January 1922.")
    P("ank1922a", "Held by the Ankara government", T.difference(A["hatay"]).difference(A["ethrace"]).difference(A["cpol"]), 1922.69, "ankara")
    P("ank1922b", "Held by the Ankara government", T.difference(A["hatay"]).difference(A["cpol"]), 1922.84, "ankara", until=1923.83)
    # ---- the republic
    P("tr1923", "Republic of Turkey", T.difference(A["hatay"]), 1923.83, "turkey", until=1939)
    mosul = tlkit.admin1("IRQ", ["Ninawa", "Dihok", "Arbil", "As-Sulaymaniyah", "At-Ta'mim"], grow=0)
    P("mosul1926", "Mosul, left to British-run Iraq", mosul, 1926.45, "britain",
      from_="Ottoman until 1918, when British troops took it; Turkey claimed it until the Frontier Treaty of June 1926.")
    P("hatay1938", "Hatay State", A["hatay"], 1938.67, "hatay", until=1939)
    P("tr1939", "Republic of Turkey, with Hatay", T, 1939, "turkey", until=None,
      from_="Hatay (the Sanjak of Alexandretta) was part of French-ruled Syria, then the Hatay State (1938–1939); Turkey's from July 1939.")
    return out


V = tlkit.view
V_EMP = V(12.0, 12.0, 52.0, 46.0)      # the whole empire
V_BALK = V(18.5, 36.0, 32.0, 46.0)     # the Balkans
V_WEST = V(22.0, 36.0, 34.0, 43.0)     # Gallipoli, Smyrna, the Straits
V_ANA = V(25.0, 34.5, 45.5, 43.0)      # Anatolia
V_GEN = V(26.0, 32.0, 46.0, 42.5)      # Anatolia and the Syrian desert
V_SEV = V(25.5, 35.0, 46.5, 42.5)      # Sèvres, with Thrace and Armenia
V_MOS = V(26.0, 32.5, 48.0, 43.0)      # Turkey and Mosul
V_HAT = V(31.0, 34.2, 40.0, 39.2)      # Hatay
S = lambda y, t, v, m=(), **k: {"y": y, "t": t, "v": list(v), "m": [list(x) for x in m], **k}
CPOL, ANKARA, SMYRNA, SAMSUN = (28.98, 41.01), (32.86, 39.93), (27.14, 38.42), (36.33, 41.29)
ANTAKYA = (36.16, 36.2)
STOPS = [
    S(1912.3, "Italy seizes Libya; the empire still rules from Albania to Yemen.", V_EMP, [("capital", *CPOL, "Constantinople")]),
    S(1913.7, "Two Balkan wars cost the empire almost all its land in Europe.", V_BALK,
      [("capital", *CPOL, "Constantinople"), ("city", 26.56, 41.68, "Edirne")]),
    S(1914.83, "The empire enters the First World War on Germany's side.", V_EMP, [("capital", *CPOL, "Constantinople")]),
    S(1915.3, "Allied landings at Gallipoli fail; Mustafa Kemal makes his name there.", V_WEST, [("battle", 26.3, 40.2, "Gallipoli")]),
    S(1915.5, "The Armenian genocide: deportations and massacres kill 600,000 to 1.5 million Armenians.", V_GEN,
      [("label", 39.6, 34.6, "Syrian desert")]),
    S(1917.9, "Britain takes Baghdad and Jerusalem; an Arab revolt holds the Hejaz.", V_EMP,
      [("city", 44.37, 33.31, "Baghdad"), ("city", 35.21, 31.77, "Jerusalem"), ("city", 39.83, 21.42, "Mecca")]),
    S(1918.87, "After the armistice of Mudros, Allied troops occupy Constantinople.", V_EMP,
      [("whiteflag", 25.27, 39.87, "Mudros"), ("capital", *CPOL, "Constantinople")]),
    S(1919.38, "Greek troops land at Smyrna; Mustafa Kemal starts the resistance at Samsun.", V_ANA,
      [("ship", *SMYRNA, "Smyrna"), ("star", *SAMSUN, "Samsun")]),
    S(1920.61, "The Treaty of Sèvres plans to carve up Anatolia; Ankara rejects it.", V_SEV,
      [("capital", *ANKARA, "Ankara"), ("city", *CPOL, "Constantinople")]),
    S(1921.7, "Turkish forces stop the Greek army at the Sakarya River, near Ankara.", V_ANA,
      [("battle", 31.95, 39.55, "Sakarya"), ("capital", *ANKARA, "Ankara")]),
    S(1922.69, "Turkish forces retake Smyrna; the Greek army leaves Anatolia.", V_ANA,
      [("battle", 29.98, 38.85, "Dumlupınar"), ("city", *SMYRNA, "Smyrna")]),
    S(1922.84, "The assembly abolishes the sultanate; Mehmed VI, the last sultan, flees.", V_ANA,
      [("crown", *CPOL, "Constantinople"), ("capital", *ANKARA, "Ankara")]),
    S(1923.56, "The Treaty of Lausanne sets Turkey's borders; Greece and Turkey exchange peoples.", V_ANA,
      [("capital", *ANKARA, "Ankara")]),
    S(1923.83, "The Republic of Turkey is proclaimed; Ankara is its capital.", V_ANA, [("capital", *ANKARA, "Ankara")]),
    S(1924.17, "The caliphate is abolished and the Ottoman family exiled.", V_ANA, [("capital", *ANKARA, "Ankara")]),
    S(1926.45, "Turkey accepts that Mosul belongs to British-run Iraq.", V_MOS, [("city", 43.13, 36.34, "Mosul")]),
    S(1928.83, "Turkish is now written in Latin letters, not Arabic script.", V_ANA, [("capital", *ANKARA, "Ankara")]),
    S(1934.92, "Women win the vote; Mustafa Kemal takes the surname Atatürk.", V_ANA, [("capital", *ANKARA, "Ankara")]),
    S(1936.55, "The Montreux Convention gives Turkey back control of the Straits.", V_WEST,
      [("ship", 26.4, 40.15, "Dardanelles"), ("ship", 29.06, 41.12, "Bosphorus")]),
    S(1938.67, "Alexandretta becomes the Hatay State, self-governing under French oversight.", V_HAT, [("city", *ANTAKYA, "Antakya")]),
    S(1938.86, "Atatürk dies; İsmet İnönü becomes president.", V_ANA, [("capital", *ANKARA, "Ankara")]),
    S(1939, "Hatay's assembly votes to join Turkey; Syria objects.", V_HAT, [("city", *ANTAKYA, "Antakya")]),
]
