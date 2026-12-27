"""The Russian Empire, 1721–1917 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's Russian Empire, put right where it goes wrong (tools/olderlands.py: Ukraine east of the Dnieper, Courland, Azerbaijan, Central Asia in 1867); its shape of 1811
for 1812, with Finland, Georgia and Bessarabia. Alaska, which it draws only as posts on the coast, is the world map's, hatched as a claim.

Flags (Wikimedia Commons, already in the app): the black, yellow and white flag of 1858 and the white, blue and red one, the only national flag from 1896.

Facts: English Wikipedia, in my own words: "Russian Empire" (22 October 1721; the most populous state in Europe by 1795; Finland, Bessarabia; about 23 million serfs
freed 1861; 22.8 million km2, the third-largest empire in history; 126 million people in 1897; Alaska; the February Revolution), "Treaty of Nystad", "Partitions of
Poland" (1772, 1793, 1795), "French invasion of Russia" (Moscow, 14 September 1812), "Crimean War" (1853–1856), "Alaska Purchase" (30 March 1867, $7.2 million), "Russian
conquest of Central Asia" (Tashkent, Khiva 1873, the Turkmens 1881, Merv 1884), "Russo-Japanese War" (Portsmouth, September 1905), "February Revolution".
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, stop
from olderlands import chukotka, russia

TITLE = "The Russian Empire, 1721–1917"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["russia"]
MIN, MAX = 1721, 1917.2
CREDIT = _CREDIT + " Flags: Wikimedia Commons."
NOTE = "Borders are approximate."

HOLDERS = {
    "russia": {"n": "Russian Empire", "short": "Russian Empire", "col": colour(1260), "flags": [(1858, "ru-1858"), (1896, "ru")], "years": "1721–1917", "cap": "Saint Petersburg",
               "note": "Ruled by the tsars. The census of 1897 counted 126 million people, of many nations, languages and faiths.",
               "flagNote": "The black, yellow and white flag was official from 1858. The white, blue and red one, older as a merchant flag, became the only national flag in 1896."},
    "alaska": {"n": "Russian America (claimed)", "short": "Russian America", "col": colour(1260), "light": True, "hatch": True, "flags": [(1858, "ru-1858")], "years": "1799–1867", "cap": "Novo-Arkhangelsk (Sitka)",
               "note": "A fur company's posts along the coast. Most of Alaska stayed in the hands of its Native peoples."},
}


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "kurils skurils neringa", "russia": "russia"}  # (the Kurils north of Iturup went to Japan in 1875, the others were its own; the Curonian Spit was Prussia's)


# (the Commander Islands, found by Bering's crew in 1741, with Chukotka)
ISLANDS = {(165.5, 54.3, 168.3, 55.6): (177.0, 66.5)}


@functools.cache
def pieces():
    usa = tlkit.country("USA")
    alaska = tlkit.polygonal(usa.intersection(tlkit.union(tlkit.box(-180, 50, -129, 73), tlkit.box(170, 50, 180, 56))))
    tianjin = tlkit.box(116, 38, 118.5, 40)  # (its small concession there, from 1900, is a quarter of a city: left out)
    r = lambda y: {"russia": tlkit.polygonal(russia(y).difference(alaska.difference(chukotka().buffer(0.3)).buffer(0.2)).difference(tianjin))}
    ra = lambda y: {**r(y), "alaska": alaska}
    return cells([(1721.8, r(1722)), (1783.3, r(1785)), (1795.8, r(1796)), (1799.5, ra(1800)), (1801.7, ra(1803)), (1812.4, {**ra(1811), "russia": tlkit.polygonal(ra(1811)["russia"].difference(tlkit.union(tlkit.country("ROU"), tlkit.country("BGR"))))}), (1815, ra(1816)), (1856.2, ra(1856)), (1860.9, ra(1862)), (1867.8, {"russia": tlkit.polygonal(r(1870)["russia"].difference(tlkit.box(52.5, 37, 54.5, 42.2)))}), (1885, r(1886)),
                  (1905.7, r(1907)), (1914.6, r(1914)), (1917.2, r(1916))], HOLDERS, tol=0.05)


V = tlkit.view
V_ALL = V(20, 36, 178, 76)
V_WEST = V(16, 40, 62, 66)
V_ASIA = V(44, 32, 92, 56)
V_FAR = V(98, 34, 160, 62)
V_ALASKA = V(158, 48, 230, 72)
PETER, MOSCOW = (30.32, 59.94), (37.62, 55.75)
STOPS = [
    stop(1721.8, "Peter the Great beats Sweden and wins a coast on the Baltic (1721). He takes the title of emperor, and rules from his new city, Saint Petersburg.", V_ALL,
         [("capital", *PETER, "Saint Petersburg")]),
    stop(1783.3, "Catherine the Great wins the Black Sea's northern shore from the Ottomans, and annexes Crimea in 1783.", V_WEST, [("city", 33.52, 44.6, "Sevastopol")]),
    stop(1795.8, "Russia, Prussia and Austria divide up Poland in 1772, 1793 and 1795, until nothing is left of it.", V_WEST, [("city", 21.01, 52.23, "Warsaw")]),
    stop(1812.7, "Napoleon invades in 1812 and reaches Moscow, but finds it empty and burning. Hunger, cold and Russian attacks destroy his army.", V_WEST,
         [("battle", *MOSCOW, "Moscow")]),
    stop(1856.2, "Britain, France and the Ottomans defeat Russia in the Crimean War (1853–1856).", V_WEST, [battle("Battle of Balaclava", "Balaclava")]),
    stop(1861.2, "Tsar Alexander II frees about 23 million serfs, peasants who had belonged to landowners (1861). In the east Russia has taken China's Pacific coast.", V_FAR,
         [("city", 131.9, 43.12, "Vladivostok")]),
    stop(1867.8, "Alaska, hard to defend, is sold to the United States in 1867 for $7.2 million.", V_ALASKA, [("treaty", -135.33, 57.05, "Sitka")]),
    stop(1885, "Russian armies conquer Central Asia: Tashkent (1865), Khiva (1873), the Turkmens (1881). The empire is the third-largest in history.", V_ASIA,
         [("battle", 69.24, 41.3, "Tashkent"), ("battle", 60.36, 41.38, "Khiva"), ("battle", 61.8, 37.6, "Merv")]),
    stop(1905.7, "Japan destroys Russia's fleet and wins the war of 1904–1905. At home, a revolution forces the tsar to allow a parliament.", V_FAR,
         [("battle", 121.26, 38.8, "Port Arthur"), ("battle", 129.9, 34.6, "Tsushima")]),
    stop(1914.6, "Russia goes to war with Germany and Austria-Hungary in 1914. Millions of its soldiers are killed, wounded or captured.", V_ALL,
         [("capital", *PETER, "Petrograd"), ("city", *MOSCOW, "Moscow")]),
    stop(1917.2, "Hungry crowds and mutinous soldiers bring down the tsar in the February Revolution (1917). By the end of the year the Bolsheviks rule.", V_ALL,
         [("capital", *PETER, "Petrograd")]),
]
