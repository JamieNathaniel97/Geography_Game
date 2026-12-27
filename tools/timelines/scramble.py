"""The Scramble for Africa, 1880–1914 (Timelines.md, "C. World stories", 1): a story on the time machine's map.

Shapes: the colonies are today's countries and provinces, in the years when Europeans took them (tools/colonies.py; Cliopatria leaves out Natal and Nigeria's middle, and gives Britain a
third of Libya). African states are Cliopatria's (Morocco, Sokoto, Bornu, Asante, Wadai, Madagascar, Zanzibar, the Zulu, the Somali sultanates), with others that it doesn't have by the
provinces their land is in today: the Tukulor empire, Samori's, Futa Jallon, the Mossi kingdoms, Dahomey, Benin, Buganda and its neighbours, Rwanda, Burundi, the Ndebele, Gaza, the
Swazi, and the Mahdists' Sudan (1885–1898). Approximate. Ethiopia is Cliopatria's until 1905.

Facts: English Wikipedia, in my own words: "Scramble for Africa" (about 10% of Africa in European hands in the 1870s), "Berlin Conference" (14 countries; no African rulers),
"Battle of Adwa", "Samori Ture", "Fashoda Incident", "Second Boer War", "Herero and Nama genocide" (40,000 to 80,000 Herero, 10,000 Nama), "Congo Free
State", "Italo-Turkish War", "Agadir Crisis"; and for the African states' last years "Tukulor Empire", "Kénédougou Kingdom", "Kong Empire", "Mossi Kingdoms", "Imamate of Futa Jallon",
"Dahomey", "Wadai War", "Rabih az-Zubayr", "Gaza Empire", "First Matabele War", "Kingdom of Rwanda", "Kingdom of Burundi".
"""
import functools

import tlkit
from colonies import held, land
from empirestory import states
from worldstory import battle, cells, stop

TITLE = "The Scramble for Africa, 1880–1914"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "world", []
MIN, MAX = 1880, 1914
CREDIT = "Borders: Cliopatria (CC BY 4.0) and the app's world map; approximate."
NOTE = "Borders are approximate."

HOLDERS = {
    "african": {"n": "African states", "short": "African states", "col": "#c08a3e", "years": "until they were conquered",
                "note": "The larger ones: Morocco, Sokoto, Bornu, Asante, Wadai, the Tukulor and Samori's empires, Kong, the Mossi, Dahomey, the Mahdists' Sudan, Buganda, Madagascar, the Zulu and others. Land with no colour had smaller states and peoples of its own: nobody's map of 1880 shows them all."},
    "ethiopia": {"n": "Ethiopia", "short": "Ethiopia", "col": "#4f8a4c", "years": "independent throughout", "cap": "Addis Ababa, from 1886"},
    "liberia": {"n": "Liberia", "short": "Liberia", "col": "#6fa86c", "years": "independent since 1847", "cap": "Monrovia"},
    "boers": {"n": "Boer republics", "short": "Boers", "col": "#8d6b52", "years": "until 1902", "note": "The South African Republic (the Transvaal) and the Orange Free State, ruled by white settlers of mostly Dutch descent."},
    "ottoman": {"n": "Ottoman Empire, with Egypt", "short": "Ottomans", "col": "#b8c24a", "years": "Tunisia in name to 1881, Egypt to 1914; Libya to 1912"},
    "britain": {"n": "Britain", "short": "Britain", "col": "#c8506e"},
    "france": {"n": "France", "short": "France", "col": "#4d6fc4"},
    "portugal": {"n": "Portugal", "short": "Portugal", "col": "#3d8a7a"},
    "germany": {"n": "Germany", "short": "Germany", "col": "#6b6f78"},
    "belgium": {"n": "Congo Free State, then Belgian Congo", "short": "Leopold II / Belgium", "col": "#d9b53a", "years": "1885–1960", "note": "King Leopold II's own property until 1908, then Belgium's colony."},
    "italy": {"n": "Italy", "short": "Italy", "col": "#7ccbe0"},
    "spain": {"n": "Spain", "short": "Spain", "col": "#c58fd6"},
}
AFRICA = ("DZA AGO BEN BWA BFA BDI CMR CPV CAF TCD COM COG COD CIV DJI EGY GNQ ERI ETH GAB GMB GHA GIN GNB KEN LSO LBR LBY MDG MWI MLI MRT MUS MAR MOZ NAM NER NGA RWA STP SEN SYC SLE SOM ZAF SSD "
          "SDN SWZ TZA TGO TUN UGA ZMB ZWE T-732")
POWERS = ("belgium", "britain", "france", "germany", "italy", "portugal", "spain")
# African states: Cliopatria's (its number), or the provinces their land is in today, and the years when Europeans took them
STATES = [(81, 1896.05), (133, 1894), (901, 1889), (928, 1895.75), (1316, 1912.25), (1338, 1903.2), (1382, 1889), (1401, 1889), (1524, 1909.45), (1589, 1887.4), (767, 1891.4),
          ("MLI:Ségou", 1890.3), ("@nioro", 1891), ("MLI:Mopti", 1893.35),  # the Tukulor empire, at Ségou, Nioro and Bandiagara
          ("MLI:Sikasso CIV:Denguélé", 1898.35), ("CIV:Savanes+Zanzan", 1898.75),  # Kénédougou and Kabadougou, Kong and Gyaman
          ("GIN:Kankan+Kérouané+Beyla+Mandiana+Kouroussa+Siguiri+Kissidougou", 1891.3),  # Samori's empire; then further east:
          ("BFA:Kadiogo+Oubritenga+Kourwéogo+Passoré+Sanmatenga+Bam+Yatenga+Loroum+Zondoma+Bazéga+Zoundwéogo+Kouritenga+Ganzourgou+Boulkiemdé+Namentenga", 1896.7),  # the Mossi kingdoms
          ("GIN:Labé+Mamou+Dalaba+Pita+Koubia+Lélouma+Mali+Tougué+Dabola", 1896.9), ("BEN:Zou+Atlantique+Kouffo", 1894), ("NGA:Edo", 1897.1),  # Futa Jallon, Dahomey, Benin
          ("RWA BDI", 1899), ("ZWE:Matabeleland_North+Matabeleland_South+Bulawayo+Midlands", 1893.9), ("MOZ:Gaza", 1895.96), ("SWZ", 1894.9),  # the Ndebele, Gaza, the Swazi
          ("NGA:Borno+Yobe", 1900.3)]  # (Bornu, from 1893 under Rabih)


@functools.cache
def _c(*a3):
    return tlkit.union(*[tlkit.country(x) for x in a3])


@functools.cache
def _at(y):
    """Africa at y (a decimal), by holder"""
    africa = tlkit.union(land(AFRICA), tlkit.polygonal(tlkit.country("T-France overseas").intersection(tlkit.box(40, -25, 60, -10))))  # (with Réunion and Mayotte)
    of = lambda *nos: tlkit.union(*[g for g in (tlkit.polity(n, int(y)) for n in nos) if not g.is_empty])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    H = {k: tlkit.polygonal(held(k, y).intersection(africa)) for k in POWERS}
    H["ethiopia"] = _c("ETH") if y >= 1908 else of(402)
    H["liberia"] = _c("LBR")
    if y < 1900:
        H["boers"] = land("sa:ofs+conquered" + ("" if y < 1881.6 else "+zar" if y < 1884.6 else "+zar+nieuwe") + (" SWZ" if y >= 1894.9 else ""))
    if y < 1912.8:
        sudan = tlkit.polygonal(states((673, 1880)).difference(_c("EGY")).intersection(africa)) if y < 1885 else None
        H["ottoman"] = tlkit.union(_c("LBY"), *([sudan] if sudan else []), *([_c("EGY")] if y < 1882.7 else []), *([_c("TUN")] if y < 1881.36 else []))
    taken = [H[k] for k in H]
    states_ = [land(x) if isinstance(x, str) else tlkit.polity(x, min(int(y), int(end - 0.01))) for x, end in STATES if y < end]
    if 1893 <= y < 1898.75:  # (Samori, in the north of Ivory Coast)
        states_.append(land("CIV:Denguélé+Savanes+Vallée_du_Bandama+Worodougou+Zanzan"))
    if y < 1894.5:  # (Buganda, Bunyoro and their neighbours)
        states_.append(tlkit.polygonal(_c("UGA").intersection(tlkit.box(29, -2, 33.7, 2.2))))
    if 1885 <= y < 1898.7:  # (the Mahdists)
        states_.append(_c("SDN", "SSD"))
    states_ = [g for g in states_ if not g.is_empty]
    if states_:
        H["african"] = cut(tlkit.polygonal(tlkit.union(*states_).intersection(africa)), *taken)
    return {k: v for k, v in H.items() if not v.is_empty}


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "zanzibar bioko sherbro plazas", "zanzibar": "african", "britain": "britain", "spain": "spain"}


@functools.cache
def pieces():
    moments = [(1880, 1880.5), (1882.7, 1882.75), (1885, 1885.2), (1890, 1890.9), (1896, 1896.2), (1898.7, 1898.76), (1905, 1905.2), (1908, 1908.9), (1912.8, 1912.9), (1914, 1914.5)]
    return cells([(y, _at(at)) for y, at in moments], HOLDERS, tol=0.06, tiny=0.1)


V = tlkit.view
V_ALL = V(-19, -36, 53, 38)
STOPS = [
    stop(1880, "In 1880 Europeans hold only about a tenth of Africa, mostly on the coasts. African states and peoples rule the rest.", V_ALL,
         [("city", 3.06, 36.75, "Algiers"), ("city", 18.42, -33.92, "Cape Town")]),
    stop(1882.7, "France takes Tunisia in 1881. In 1882 Britain invades Egypt, and controls the Suez Canal.", V_ALL,
         [("battle", 31.8, 30.55, "Suez Canal"), ("battle", 10.18, 36.8, "Tunis")]),
    stop(1885.15, "In Berlin, 14 countries agree on rules for claiming Africa. No African rulers are invited. Leopold II of Belgium gets the Congo as his own.", V_ALL,
         [("label", 23.5, -2.5, "Congo")]),
    stop(1890.9, "Europeans draw borders between their claims, often across land they have never seen, and send armies with machine guns.", V_ALL),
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
