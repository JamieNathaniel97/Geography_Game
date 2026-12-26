"""The Scramble for Africa, 1880–1914 (Timelines.md, "C. World stories", 1): a story on the time machine's map.

Shapes: Cliopatria's states to 1905, then today's countries, whose borders mostly date from then (Cameroon with the strip Britain later joined to Nigeria,
Togo with the part now in Ghana). Changed: Sudan is the Mahdists' from 1885 to 1898, not Britain's.

Facts: English Wikipedia, in my own words: "Scramble for Africa" (about 10% of Africa in European hands in the 1870s), "Berlin Conference" (14 countries; no African rulers),
"Battle of Adwa", "Samori Ture", "Fashoda Incident", "Second Boer War", "Herero and Nama genocide" (40,000 to 80,000 Herero, 10,000 Nama), "Congo Free
State", "Italo-Turkish War", "Agadir Crisis".
"""
import functools

import shapely

import tlkit
from worldstory import battle, cells, stop

TITLE = "The Scramble for Africa, 1880–1914"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "world", []
MIN, MAX = 1880, 1914
CREDIT = "Borders: Cliopatria (CC BY 4.0) and the app's world map; approximate."
NOTE = "Borders are approximate."

HOLDERS = {
    "african": {"n": "African states", "short": "African states", "col": "#c08a3e", "years": "until they were conquered",
                "note": "The larger ones: Morocco, Sokoto, Bornu, Asante, Wadai, the Mahdists' Sudan, Zanzibar, Madagascar, the Zulu and others. Land with no colour had smaller states and peoples of its own: nobody's map of 1880 shows them all."},
    "ethiopia": {"n": "Ethiopia", "short": "Ethiopia", "col": "#4f8a4c", "years": "independent throughout", "cap": "Addis Ababa, from 1886"},
    "liberia": {"n": "Liberia", "short": "Liberia", "col": "#6fa86c", "years": "independent since 1847", "cap": "Monrovia"},
    "boers": {"n": "Boer republics", "short": "Boers", "col": "#8d6b52", "years": "until 1902", "note": "The South African Republic (the Transvaal) and the Orange Free State, ruled by white settlers of mostly Dutch descent."},
    "ottoman": {"n": "Ottoman Empire, with Egypt", "short": "Ottomans", "col": "#b8c24a", "years": "Egypt in name to 1914, Libya to 1912"},
    "britain": {"n": "Britain", "short": "Britain", "col": "#c8506e"},
    "france": {"n": "France", "short": "France", "col": "#4d6fc4"},
    "portugal": {"n": "Portugal", "short": "Portugal", "col": "#3d8a7a"},
    "germany": {"n": "Germany", "short": "Germany", "col": "#6b6f78"},
    "belgium": {"n": "Congo Free State, then Belgian Congo", "short": "Leopold II / Belgium", "col": "#d9b53a", "years": "1885–1960", "note": "King Leopold II's own property until 1908, then Belgium's colony."},
    "italy": {"n": "Italy", "short": "Italy", "col": "#7ccbe0"},
    "spain": {"n": "Spain", "short": "Spain", "col": "#c58fd6"},
}
_LAND = tlkit.box(-19, -36, 52, 37.6)


@functools.cache
def _c(*a3):
    return tlkit.union(*[tlkit.country(x) for x in a3])


@functools.cache
def _at(y):
    """Africa in year y: Cliopatria's states by holder"""
    def g(*nos):
        out = [tlkit.polity(n, y) for n in nos]
        out = [x for x in out if not x.is_empty]
        return tlkit.polygonal(tlkit.union(*out).intersection(_LAND)) if out else shapely.Polygon()
    sudan = _c("SDN", "SSD")
    europe = _c("ESP", "PRT", "ITA", "FRA", "GRC", "TUR", "SYR", "LBN", "ISR", "PSE", "JOR", "SAU", "YEM", "IRQ")
    cut = lambda x: tlkit.polygonal(x.difference(europe))
    H = {"ethiopia": g(402), "liberia": g(1208), "boers": g(440, 1344, 996), "belgium": g(112)}
    if 1885 <= y < 1898:
        H["african"] = tlkit.union(sudan, g(81, 133, 901, 928, 1316, 1338, 1382, 1401, 1406, 1524, 1589, 767))
    else:
        H["african"] = g(81, 133, 901, 928, 1316, 1338, 1382, 1401, 1406, 1524, 1589, 767)
    H.update(ottoman=cut(g(1030, 1031, 673)), germany=cut(g(469)), portugal=cut(g(35, 1078)), spain=cut(g(38, 812)), italy=cut(g(594)), britain=cut(g(4, 139, 144)), france=cut(g(442, 20)))
    return {k: v for k, v in H.items() if not v.is_empty}


@functools.cache
def _1914():
    c = _c
    spain = tlkit.union(c("GNQ", "T-732"), tlkit.polygonal(c("MAR").intersection(tlkit.box(-6.5, 34.75, -2.0, 36.0))), tlkit.polygonal(c("MAR").intersection(tlkit.box(-13.5, 27.0, -10.5, 28.75))))
    kam = tlkit.union(c("CMR"), tlkit.box(9.2, 5.0, 14.8, 11.6).intersection(tlkit.admin1("NGA", ["Adamawa", "Taraba"], 0)))
    togo = tlkit.union(c("TGO"), tlkit.box(-0.2, 6.0, 1.0, 9.0).intersection(tlkit.admin1("GHA", ["Volta"], 0)))
    return {"ethiopia": c("ETH"), "liberia": c("LBR"), "spain": spain, "germany": tlkit.union(kam, togo, c("NAM", "TZA", "RWA", "BDI")), "belgium": c("COD"),
            "italy": tlkit.union(c("LBY", "ERI"), tlkit.polygonal(c("SOM").difference(_somaliland()))),
            "portugal": c("AGO", "MOZ", "GNB", "CPV", "STP"),
            "britain": tlkit.union(c("EGY", "SDN", "SSD", "KEN", "UGA", "ZMB", "ZWE", "MWI", "BWA", "ZAF", "LSO", "SWZ", "NGA", "GHA", "SLE", "GMB", "MUS", "SYC"), _somaliland()),
            "france": c("DZA", "TUN", "MAR", "MRT", "MLI", "SEN", "GIN", "CIV", "BFA", "BEN", "NER", "TCD", "CAF", "COG", "GAB", "MDG", "DJI", "COM")}


@functools.cache
def _somaliland():
    return tlkit.polygonal(tlkit.country("SOM").intersection(tlkit.box(42.0, 7.9, 49.1, 12.0)))


@functools.cache
def pieces():
    first = _at(1880)
    m1884 = {**_at(1885)}
    y1890, y1896, y1900, y1905 = _at(1890), _at(1896), _at(1901), _at(1905)
    if "african" in y1896:  # (Madagascar fell to France in 1895)
        y1896 = {**y1896, "african": tlkit.polygonal(y1896["african"].difference(_c("MDG")))}
    fr = lambda H: {**H, "france": tlkit.union(H["france"], _c("MDG"))}
    end = _1914()
    before = {k: v for k, v in end.items() if k not in ("italy", "spain", "france")}
    before.update(italy=tlkit.polygonal(end["italy"].difference(_c("LBY"))), ottoman=_c("LBY"), france=tlkit.polygonal(end["france"].difference(_c("MAR"))),
                  african=_c("MAR"), spain=_c("GNQ", "T-732"))
    return cells([(1880, first), (1882.7, {**first, "france": tlkit.union(first["france"], _c("TUN")), "britain": tlkit.union(first["britain"], _c("EGY")),
                                          "ottoman": tlkit.polygonal(first["ottoman"].difference(_c("EGY")).difference(_c("TUN")))}),
                  (1885, m1884), (1890, y1890), (1896, fr(y1896)), (1898.7, fr(y1900)), (1905, fr(y1905)), (1908, before), (1912.8, end)], HOLDERS, tol=0.06, tiny=0.4)


V = tlkit.view
V_ALL = V(-19, -36, 53, 38)
STOPS = [
    stop(1880, "In 1880 Europeans hold only about a tenth of Africa, mostly on the coasts. African states and peoples rule the rest.", V_ALL,
         [("city", 3.06, 36.75, "Algiers"), ("city", 18.42, -33.92, "Cape Town")]),
    stop(1882.7, "France takes Tunisia in 1881. In 1882 Britain invades Egypt, and controls the Suez Canal.", V_ALL,
         [("battle", 31.8, 30.55, "Suez Canal"), ("battle", 10.18, 36.8, "Tunis")]),
    stop(1885.15, "In Berlin, 14 countries agree on rules for claiming Africa. No African rulers are invited. Leopold II of Belgium gets the Congo as his own.", V_ALL,
         [("label", 23.5, -2.5, "Congo")]),
    stop(1890.5, "Europeans draw borders between their claims, often across land they have never seen, and send armies with machine guns.", V_ALL),
    stop(1896.2, "Ethiopia beats an Italian army at Adwa in 1896, and stays independent. In West Africa, Samori Ture fights the French until 1898.", V_ALL,
         [battle("Battle of Adwa", "Adwa"), ("battle", -9.0, 9.6, "Samori Ture")]),
    stop(1898.75, "Britain wants land from Cairo to the Cape, France from west to east. In 1898 they nearly go to war where the two cross, at Fashoda.", V_ALL,
         [("battle", 32.1, 9.9, "Fashoda")]),
    stop(1905, "Britain wins South Africa and its gold from the Boers (1899–1902). About 26,000 Boer women and children, and at least 14,000 Africans, die in its camps.", V_ALL,
         [("battle", 28.2, -25.7, "Pretoria")]),
    stop(1908.2, "In German South West Africa, 1904–1908, German troops kill tens of thousands of Herero and Nama people: a genocide.", V_ALL,
         [("battle", 17.3, -20.5, "Waterberg")]),
    stop(1908.9, "In Leopold's Congo people are forced to collect rubber, and many are killed or maimed. The population falls by one to ten million. In 1908 Belgium takes over.", V_ALL,
         [("city", 15.3, -4.33, "Léopoldville")]),
    stop(1912.9, "Italy takes Libya from the Ottomans in 1911–1912. Morocco is divided between France and Spain in 1912.", V_ALL,
         [("battle", 13.19, 32.89, "Tripoli"), ("treaty", -5.0, 34.03, "Fez")]),
    stop(1914, "Only Ethiopia and Liberia are independent now. Many of today's borders were drawn in these years, with no say for the people living there.", V_ALL,
         [("capital", 38.75, 9.02, "Addis Ababa"), ("capital", -10.8, 6.3, "Monrovia")]),
]
