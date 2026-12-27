"""The Ottoman Empire, 1299–1922 (Timelines.md, "C. Empire stories"): a story on the time machine's map. Its last ten years are told in
more detail in Turkey's own story (turkey.py).

Shapes: Cliopatria's Ottoman Empire (1030), until 1453 as tools/medieval.py has it, then put right by today's provinces where the towns in it say so: south-eastern Anatolia (won in 1514-1517), without Yemen before 1547,
with all of Anatolia in 1918. A lighter shade marks the vassals and the lands that were Ottoman in name only (Cliopatria leaves most of them out): Serbia and Wallachia, the Morea to 1460,
Moldavia, the Crimean khans, Transylvania, Algiers, Tunis and Tripoli in 1830, Egypt, Serbia, Bulgaria and Eastern Rumelia (bg.py), Bosnia and Cyprus in 1878.

Flags (Wikimedia Commons, already in the app): the flag of 1844.

Facts: English Wikipedia, in my own words: "Ottoman Empire" (about 1299; Bursa 1326; Kosovo 1389; Ankara 1402 and the civil war to 1413;
Constantinople 1453; Egypt 1517; Vienna 1529; Lepanto 1571; the Balkan Wars; the war of 1914; the sultanate's end 1922), "Rise of the Ottoman
Empire" (a foothold in Europe 1354; Adrianople 1362 by the traditional date), "Suleiman the Magnificent" (Belgrade 1521, Mohács 1526, Baghdad;
died 6 September 1566), "Battle of Vienna" (12 September 1683), "Treaty of Karlowitz" (26 January 1699), "Armenian genocide"; the caption of
1915 is the one the user approved for Turkey's story. The vassals and their years: "Vassal and tributary states of the Ottoman Empire" (Wallachia 1417-1861, Serbia to 1459, Crimea 1478-1774,
Moldavia to 1861, Transylvania 1570-1699, Algiers to 1830, Tunis to 1881, Tripoli's Karamanlis 1711-1835, Serbia 1815-1878, Egypt to 1914, Bulgaria and Eastern Rumelia 1878-1908, Cyprus 1878-1914, Bosnia
1878-1908).
"""
import functools

import medieval
import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Ottoman Empire, 1299–1922"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["ottoman"]
MIN, MAX = 1299, 1922.84
CREDIT = _CREDIT + " Flag: Wikimedia Commons."
NOTE = "Borders are approximate. Far-off provinces often ran their own affairs."

HOLDERS = {
    "ottoman": {"n": "Ottoman Empire", "short": "Ottoman Empire", "col": colour(1030), "flags": [(1844, "ottoman-1844")], "years": "about 1299–1922",
                "cap": "Bursa, Edirne, then Constantinople (Istanbul) from 1453",
                "note": "One family, the house of Osman, ruled it for more than 600 years. Its people were Muslims, Christians and Jews, of many "
                        "languages.",
                "flagNote": "The red flag with a white crescent and star, in use from 1844; Turkey's flag comes from it."},
    "vassal": {"n": "Under the sultan, but with their own rulers", "short": "Vassals, or Ottoman in name", "col": colour(1030), "light": True, "years": "until 1914",
               "note": "They paid tribute, or were Ottoman in name only: the princes of Wallachia, Moldavia and Transylvania, the khans of Crimea, and later Egypt, Tunis and Bulgaria."},
    "turkey": {"n": "Turkey (the Ankara government)", "short": "Turkey", "col": "#c0623a", "years": "from 1920; a republic from 1923", "cap": "Ankara",
               "note": "Led by Mustafa Kemal, later Atatürk. Its own story goes on from here."},
}


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "aegean ionian", "ottoman": "ottoman", "samos": "vassal"}


# Failaka goes with the mainland of Kuwait, not with Iraq's nearer shore
ISLANDS = {(48.2, 29.3, 48.5, 29.6): (47.9, 29.3)}


@functools.cache
def pieces():
    from timelines import bg
    A, C = tlkit.admin1, lambda *a: tlkit.union(*map(tlkit.country, a))
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    v = lambda y, *nos: [states((n, y)) for n in nos]
    o = lambda y: {"ottoman": states((1030, y))}
    # (Anatolia's south-east, won from Persia and the Mamluks in 1514–1517; Van and Hakkâri only in 1548)
    EAST = tlkit.union(A("TUR", ["Mardin", "Bitlis", "Batman", "Siirt", "Mus", "Sirnak", "Diyarbakir", "Sanliurfa", "Bingöl", "Adiyaman"]), A("IRQ", ["Ninawa", "Dihok"]), A("SYR", ["Ar Raqqah", "Dayr Az Zawr", "Hasaka (Al Haksa)"]))
    YEMEN = tlkit.union(C("YEM"), A("SAU", ["Jizan", "`Asir", "Najran"]))  # (Ottoman in fact from 1547)
    WALLACHIA, MOLDAVIA, CRIMEA, TRANSYLVANIA = 1132, 1102, 251, 1121
    sudan = tlkit.polygonal(states((673, 1880)).difference(C("EGY")).intersection(C("SDN", "SSD", "ERI", "ETH", "UGA", "SOM", "DJI")))
    sudan30 = A("SDN", ["Northern", "River Nile", "Khartoum", "Gezira", "Sennar", "White Nile", "North Kordufan", "Blue Nile"])
    regencies = tlkit.union(states((1163, 1830)), states((126, 1831)), tlkit.polygonal(states((1030, 1700)).intersection(C("LBY"))))
    o53 = {"ottoman": medieval.ottoman(1453.4), "vassal": tlkit.union(medieval.morea(1453.4), *v(1455, 1310, WALLACHIA))}
    south = lambda y: cut(tlkit.union(states((1030, y)), EAST), YEMEN.buffer(0.15))
    o17 = {"ottoman": south(1520), "vassal": tlkit.union(*v(1520, WALLACHIA, MOLDAVIA, CRIMEA))}
    o26 = {"ottoman": south(1527), "vassal": tlkit.union(*v(1527, WALLACHIA, MOLDAVIA, CRIMEA))}
    o66 = {**o(1565), "vassal": tlkit.union(*v(1565, WALLACHIA, MOLDAVIA, CRIMEA), states((TRANSYLVANIA, 1575)))}
    o71 = {**o(1575), "vassal": tlkit.union(*v(1575, WALLACHIA, MOLDAVIA, TRANSYLVANIA), *v(1565, CRIMEA))}
    o83 = {**o(1680), "vassal": tlkit.union(*v(1680, WALLACHIA, MOLDAVIA, CRIMEA, TRANSYLVANIA))}
    o99 = {**o(1700), "vassal": tlkit.union(*v(1700, WALLACHIA, MOLDAVIA, CRIMEA))}
    o30 = {**o(1831), "vassal": tlkit.union(regencies, C("EGY"), sudan30, A("GRC", ["Kriti"]), states((1116, 1831)), *v(1827, WALLACHIA, MOLDAVIA))}
    in_name78 = tlkit.union(C("EGY", "TUN", "CYP", "BIH"), sudan, states((1084, 1880)), bg.lands()["rumelia"])
    o78 = {"ottoman": cut(tlkit.union(states((1030, 1880)), states((1031, 1880)), tlkit.polygonal(C("LBY").intersection(tlkit.box(19.5, 28.8, 25.3, 33.2)))), in_name78), "vassal": in_name78}
    o13 = {"ottoman": cut(states((1030, 1914)), C("KWT")), "vassal": C("EGY")}
    early = lambda y: (y, {"ottoman": medieval.ottoman(y)})
    return cells([(1299, o(1310)), (1326.3, o(1335)), early(1362), early(1389.5), early(1402.6), (1453.4, o53), (1517, o17), (1526.7, o26),
                  (1566.7, o66), (1571.7, o71), (1683.7, o83), (1699.1, o99), (1830.1, o30), (1878.5, o78), (1913.7, o13), (1914.96, {"ottoman": o13["ottoman"]}), (1918.8, {"ottoman": C("TUR")}),
                  (1922.84, {"turkey": cut(C("TUR"), A("TUR", ["Hatay"]))})], HOLDERS, tol=0.04)


V = tlkit.view
V_HOME = V(22, 36, 34, 44)
V_BALK = V(17, 35, 38, 47)
V_ALL = V(4, 11, 52, 50)
V_EU = V(13, 34, 36, 50)
CONST = (28.95, 41.01)
STOPS = [
    stop(1299.5, "About 1299 Osman leads a small Turkish state in north-west Anatolia, beside what is left of the Byzantine Empire.", V_HOME,
         [("capital", 30.17, 40.02, "Söğüt")]),
    stop(1326.3, "His son Orhan takes Bursa (1326) and makes it the capital. In 1354 the Ottomans gain a foothold in Europe.", V_HOME,
         [("capital", 29.06, 40.18, "Bursa")]),
    stop(1389.5, "They spread through the Balkans. Victory at Kosovo (1389), where Sultan Murad I and Prince Lazar both die, breaks Serbia's power.", V_BALK,
         [battle("Battle of Kosovo", "Kosovo"), ("capital", 26.55, 41.68, "Edirne")]),
    stop(1402.6, "Timur, a conqueror from Central Asia, crushes them at Ankara (1402) and captures the sultan. Bayezid's sons fight a civil war until 1413.",
         V_BALK, [battle("Battle of Ankara", "Ankara")]),
    stop(1453.4, "In 1453 Mehmed II takes Constantinople with giant cannon, ending the Byzantine Empire. The city becomes his capital.", V_BALK,
         [battle("Fall of Constantinople", "Constantinople")]),
    stop(1517, "Selim I conquers Syria and Egypt (1516–1517). The empire now holds Mecca and Medina, Islam's holiest cities.", V_ALL,
         [("capital", *CONST, "Constantinople"), ("city", 31.25, 30.05, "Cairo"), ("star", 39.83, 21.42, "Mecca")]),
    stop(1526.7, "Suleiman the Magnificent defeats Hungary at Mohács (1526). In 1529 he besieges Vienna, but fails to take it.", V_EU,
         [battle("Battle of Mohács", "Mohács"), ("battle", 16.37, 48.21, "Vienna")]),
    stop(1566.7, "Suleiman dies in 1566. His empire runs from Hungary to Yemen and from Algiers to Baghdad.", V_ALL, [("capital", *CONST, "Constantinople")]),
    stop(1571.8, "A Christian fleet destroys the Ottoman navy at Lepanto (1571), but the empire has already taken Cyprus, and soon rebuilds its ships.", V_ALL,
         [battle("Battle of Lepanto", "Lepanto")]),
    stop(1683.7, "A second siege of Vienna ends in defeat on 12 September 1683, when an army led by Poland's king Jan Sobieski arrives.", V_ALL,
         [battle("Battle of Vienna", "Vienna")]),
    stop(1699.1, "At Karlowitz (1699) the sultan gives up most of Hungary: the first great loss of land in Europe.", V_EU,
         [("treaty", 19.93, 45.2, "Karlowitz")]),
    stop(1830.1, "Greece wins its independence after a long war, and France invades Algiers (1830). Egypt runs its own affairs.", V_ALL,
         [battle("Battle of Navarino", "Navarino"), ("city", 3.06, 36.77, "Algiers")]),
    stop(1878.5, "After a war with Russia, the Congress of Berlin (1878) makes Serbia, Romania and Montenegro independent, and Bulgaria self-governing.", V_ALL,
         [("capital", *CONST, "Constantinople")]),
    stop(1913.7, "Italy takes Libya, and the Balkan Wars (1912–1913) cost the empire almost all its land in Europe.", V_ALL,
         [("capital", *CONST, "Constantinople")]),
    stop(1915.5, "The empire has joined the First World War beside Germany. The Armenian genocide: deportations and massacres kill 600,000 to 1.5 million "
                 "Armenians.", V_ALL, [("capital", *CONST, "Constantinople")]),
    stop(1918.8, "Defeated in 1918, it loses its Arab lands. Allied troops occupy Constantinople, and Mustafa Kemal leads a war for Anatolia.", V_ALL,
         [("capital", *CONST, "Constantinople")]),
    stop(1922.84, "The new assembly in Ankara abolishes the sultanate (1922), and Mehmed VI, the last sultan, flees. Turkey becomes a republic in 1923.", V_ALL,
         [("capital", 32.86, 39.93, "Ankara")]),
]
