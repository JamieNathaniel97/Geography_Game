"""The Ottoman Empire, 1299–1922 (Timelines.md, "C. Empire stories"): a story on the time machine's map. Its last ten years are told in
more detail in Turkey's own story (turkey.py).

Shapes: Cliopatria's. Flags (Wikimedia Commons, already in the app): the flag of 1844.

Facts: English Wikipedia, in my own words: "Ottoman Empire" (about 1299; Bursa 1326; Kosovo 1389; Ankara 1402 and the civil war to 1413;
Constantinople 1453; Egypt 1517; Vienna 1529; Lepanto 1571; the Balkan Wars; the war of 1914; the sultanate's end 1922), "Rise of the Ottoman
Empire" (a foothold in Europe 1354; Adrianople 1362 by the traditional date), "Suleiman the Magnificent" (Belgrade 1521, Mohács 1526, Baghdad;
died 6 September 1566), "Battle of Vienna" (12 September 1683), "Treaty of Karlowitz" (26 January 1699), "Armenian genocide"; the caption of
1915 is the one the user approved for Turkey's story.
"""
import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Ottoman Empire, 1299–1922"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["ottoman"]
MIN, MAX = 1299, 1922.84
CREDIT = _CREDIT + " Flag: Wikimedia Commons."
NOTE = "Borders are approximate. Far-off provinces and vassals often ran their own affairs."

HOLDERS = {
    "ottoman": {"n": "Ottoman Empire", "short": "Ottoman Empire", "col": colour(1030), "flags": [(1844, "ottoman-1844")], "years": "about 1299–1922",
                "cap": "Bursa, Edirne, then Constantinople (Istanbul) from 1453",
                "note": "One family, the house of Osman, ruled it for more than 600 years. Its people were Muslims, Christians and Jews, of many "
                        "languages.",
                "flagNote": "The red flag with a white crescent and star, in use from 1844; Turkey's flag comes from it."},
    "turkey": {"n": "Turkey (the Ankara government)", "short": "Turkey", "col": "#c0623a", "years": "from 1920; a republic from 1923", "cap": "Ankara",
               "note": "Led by Mustafa Kemal, later Atatürk. Its own story goes on from here."},
}


def pieces():
    o = lambda y: {"ottoman": states((1030, y))}
    # (Cliopatria has a second patch round Sivas from 1385, which the Ottomans took only about 1398, and lost in 1402)
    west = lambda y: {"ottoman": tlkit.polygonal(states((1030, y)).intersection(tlkit.box(10, 30, 33, 50)))}
    return cells([(1299, o(1310)), (1326.3, o(1335)), (1362, o(1365)), (1389.5, west(1386)), (1402.6, west(1403)), (1453.4, o(1455)), (1517, o(1520)), (1526.7, o(1527)),
                  (1566.7, o(1565)), (1683.7, o(1680)), (1699.1, o(1700)), (1830.1, o(1831)), (1878.5, o(1880)), (1913.7, o(1914)), (1918.8, o(1920)),
                  (1922.84, {"turkey": states((1030, 1922))})], HOLDERS, tol=0.04)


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
