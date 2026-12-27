"""Europe in 1914 and after the First World War (Timelines.md, "C. World stories", 15): a story on the time machine's map.

Shapes: Cliopatria in 1914, 1920 and 1923, but Germany and Poland after 1918 from tools/interwar.py (the Saar, under the League of Nations, is left in Germany); the mandates in the Middle East from today's countries.

Facts: English Wikipedia, in my own words: "World War I" (15 to 22 million deaths), "Treaty of Brest-Litovsk", "Treaty of Versailles", "Treaty of Saint-Germain-en-Laye (1919)", "Treaty of
Trianon", "Treaty of Sèvres", "Treaty of Lausanne", "Paris Peace Conference (1919–1920)", "Second Polish Republic", "First Czechoslovak Republic", "Kingdom of Yugoslavia".
"""
import functools

import interwar
import isles
import tlkit
from worldstory import cells, states, stop

TITLE = "Europe in 1914 and in 1919"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "world", []
MIN, MAX = 1914, 1924
CREDIT = "Borders: Cliopatria (CC BY 4.0) and the app's world map; approximate."
NOTE = "Borders are approximate."

HOLDERS = {
    "germany": {"n": "Germany", "short": "Germany", "col": "#6b6f78", "cap": "Berlin"},
    "austriahungary": {"n": "Austria-Hungary", "short": "Austria-Hungary", "col": "#d9a53a", "years": "to 1918", "cap": "Vienna and Budapest"},
    "ottoman": {"n": "Ottoman Empire, then Turkey", "short": "Ottomans, then Turkey", "col": "#9a7a5a", "years": "Turkey from 1923"},
    "russia": {"n": "Russian Empire, then Soviet Russia", "short": "Russia", "col": "#b5544a", "cap": "Petrograd, then Moscow"},
    "bulgaria": {"n": "Bulgaria", "short": "Bulgaria", "col": "#a87fb8", "cap": "Sofia"},
    "austria": {"n": "Austria", "short": "Austria", "col": "#e8c674", "years": "a republic from 1918", "cap": "Vienna"},
    "hungary": {"n": "Hungary", "short": "Hungary", "col": "#c98a3a", "cap": "Budapest"},
    "gained": {"n": "Countries that gained land", "short": "Gained land after the war", "col": "#4d7fc4", "note": "France, Italy, Romania, Greece, Belgium and Denmark, and Serbia as the centre of the new Yugoslavia."},
    "new": {"n": "New countries", "short": "New countries", "col": "#5fc27a", "note": "Poland, Czechoslovakia, Yugoslavia, Finland, Estonia, Latvia and Lithuania; the Irish Free State from 1922; Danzig, a free city."},
    "mandate": {"n": "Mandates: ruled by Britain and France for the League of Nations", "short": "Mandates", "col": "#7fb0c9", "years": "from 1920"},
}


@functools.cache
def _c(*a3):
    return tlkit.union(*[tlkit.country(x) for x in a3])


def _s(y, *nos):
    """Cliopatria's states of year y, as one shape"""
    return states(*[(n, y) for n in nos])


def _cut(g, *q):
    return tlkit.polygonal(g.difference(tlkit.union(*q)))


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "aegean ionian dalmatia kurils", "greece": "gained", "italy": "gained", "yugoslavia": "new", "austria": "austriahungary",
         # (Italian troops held much of Dalmatia and its islands from November 1918; shown with Yugoslavia, as its coast is: the Treaty of Rapallo, in November 1920, gave Italy only Zadar and Lastovo)
         "own": {**isles.all_of("rab pag zadar hvar vis korcula mljet", (1914, 1918.85, "austriahungary"), (1918.85, None, "new")),
                 "lastovo": [(1914, 1918.85, "austriahungary"), (1918.85, 1920.87, "new"), (1920.87, None, "gained")]}}


@functools.cache
def pieces():
    box = tlkit.box(-12, 28, 62, 72)
    s = lambda y, *n: tlkit.polygonal(_s(y, *n).intersection(box))
    ASIA = tlkit.polygonal(_s(1914, 1260).difference(box))  # (the rest of Russia, the same all through)
    levant = _c("SYR", "LBN", "IRQ", "JOR", "ISR", "PSE")
    turkey, hatay = _c("TUR"), tlkit.admin1("TUR", ["Hatay"])  # (Hatay, round Antakya, was part of France's Syria until 1939)
    gain14 = s(1914, 455, 746, 799, 733, 694, 275)
    memel = interwar.memel()  # (Germany's until the treaty; then the Allies', with a French garrison; Lithuania's from January 1923)
    y1914 = {"germany": tlkit.union(s(1914, 472), memel), "austriahungary": s(1914, 89), "ottoman": tlkit.union(turkey, levant), "russia": tlkit.union(s(1914, 1260), ASIA), "bulgaria": s(1914, 702), "gained": tlkit.union(gain14, s(1914, 806, 773))}
    de = interwar.germany
    new = lambda y: tlkit.union(interwar.poland(y), _cut(s(y, 262, 826, 1194, 399, 1207, 1209, 433), de(y)))
    gain20 = lambda y: _cut(s(y, 455, 746, 799, 733, 694, 275), turkey, tlkit.polygonal(turkey.intersection(tlkit.box(26, 35.5, 36, 39.8))).buffer(0.1), de(y))  # (and not the shore of Asia Minor, opposite the Greek islands)
    base = lambda y, ru: {"new": new(y), "gained": gain20(y), "germany": de(y), "austria": s(y, 1168), "hungary": s(y, 741), "bulgaria": s(y, 702), "russia": tlkit.union(ru, ASIA), "ottoman": turkey}
    ru20 = _cut(s(1920, 1247), turkey, new(1923))
    # (Georgia, Armenia and Azerbaijan were free states from 1918: until April 1920 in Azerbaijan, December 1920 in Armenia and early 1921 in Georgia)
    y1919 = base(1920, _cut(ru20, _c("AZE", "ARM", "GEO").buffer(0.03)))
    y1919["ottoman"] = tlkit.union(turkey, levant)
    y1918 = {**y1919, "germany": tlkit.union(_cut(s(1914, 472), interwar.poland(1920), _c("FRA")), memel), "gained": gain20(1920)}
    y1920 = {**y1919, "ottoman": _cut(turkey, hatay), "mandate": tlkit.union(levant, hatay), "russia": tlkit.union(_cut(ru20, _c("ARM", "GEO").buffer(0.03)), ASIA)}
    # (the north of Schleswig voted for Denmark in February 1920, and joined it on 15 June: a moment of its own)
    schleswig = tlkit.polygonal(_c("DNK").intersection(s(1914, 472)))
    y1919["germany"] = tlkit.union(y1919["germany"], schleswig)
    june = {**y1919, "germany": y1920["germany"], "gained": tlkit.union(y1919["gained"], schleswig)}
    y1920["gained"] = june["gained"]
    ireland = _c("IRL")
    y1923 = base(1923, _cut(s(1923, 1494), turkey))
    y1923.update(ottoman=_cut(turkey, hatay), mandate=tlkit.union(levant, hatay), new=tlkit.union(new(1923), ireland, memel))
    for H in (y1918, y1919, june, y1920):
        H.update({h: _cut(g, memel) for h, g in H.items() if H is not y1918 or h != "germany"})
    return cells([(1914, y1914), (1918.86, y1918), (1919.48, y1919), (1920.46, june), (1920.6, y1920), (1922.93, y1923)], HOLDERS, tol=0.04, tiny=0.3)


V = tlkit.view
V_ALL = V(-10, 35, 42, 66)
V_MID = V(5, 40, 34, 57)
V_ME = V(20, 28, 50, 46)
STOPS = [
    stop(1914.5, "Summer 1914: empires rule central and eastern Europe. Poles, Czechs, Irish and many other peoples have no country of their own.", V_ALL,
         [("capital", 13.4, 52.52, "Berlin"), ("capital", 16.37, 48.21, "Vienna"), ("capital", 30.32, 59.94, "St Petersburg"), ("battle", 18.41, 43.86, "Sarajevo")]),
    stop(1918.87, "After four years of war and 15 to 22 million deaths, the fighting stops on 11 November 1918. Four empires have fallen or are falling.", V_ALL, [("treaty", 2.9, 49.43, "Compiègne")]),
    stop(1919.5, "The winners meet near Paris. By the Treaty of Versailles Germany gives Alsace-Lorraine to France, and land to Poland, and must pay for the war.", V(-3, 42, 30, 57),
         [("treaty", 2.12, 48.8, "Versailles"), ("city", 7.75, 48.58, "Strasbourg"), ("city", 18.65, 54.35, "Danzig")]),
    stop(1919.75, "Austria-Hungary is gone. Czechoslovakia and Yugoslavia are new, and Austria is a small country, forbidden to join Germany.", V_MID,
         [("capital", 14.42, 50.09, "Prague"), ("capital", 20.46, 44.8, "Belgrade"), ("capital", 16.37, 48.21, "Vienna")]),
    stop(1920.5, "By the Treaty of Trianon in 1920, Hungary loses over two thirds of its land. Over three million Hungarians now live in other countries.", V_MID, [("capital", 19.04, 47.5, "Budapest")]),
    stop(1920.65, "Britain and France take over the Ottomans' Arab lands, though many Arabs had been promised independence.", V_ME, [("city", 36.3, 33.51, "Damascus"), ("city", 44.4, 33.3, "Baghdad"), ("city", 35.24, 31.78, "Jerusalem")]),
    stop(1921.3, "Finland, the Baltic states and Poland win their freedom from Russia, some by war. In 1921 Poland and Soviet Russia agree a border.", V(8, 47, 42, 68),
         [("capital", 21.01, 52.23, "Warsaw"), ("treaty", 24.11, 56.95, "Riga"), ("capital", 24.94, 60.17, "Helsinki")]),
    stop(1923.6, "Turkey wins a new treaty in 1923, with borders much like today's. Over a million people, Greeks and Turks, are made to move.", V_ME, [("capital", 32.85, 39.93, "Ankara")]),
    stop(1923.95, "Compare the map with 1914. Millions are now citizens of countries they didn't choose, and many Germans and Hungarians want the old borders back.", V_ALL),
]
