"""Europe in the Second World War, drawn for the stories that show it: Germany's side of the front and its allies' lands, at six moments. Cliopatria's Nazi Germany (state 975) is well out: it has
specks from the Faroes to Iran, Lakes Ladoga and Onega, Nice in 1940, Libya and Slovakia; it leaves Ljubljana and Larissa German; and its row of 1944 shows Minsk, Pskov, Narva and Chișinău lost, but Rome not.

Built from today's countries (the app's world map) and other stories' shapes: interwar.py for Germany, Danzig and Poland, Yugoslavia's story for the partition of 1941, Austria-Hungary's for Hungary's gains,
Romania's for Bessarabia, Bukovina and Transnistria, Finland's for Karelia, Italy's for its borders of 1924–1943. Cliopatria is kept only for the front in Russia and Ukraine from 1941 to 1943 (its rows show how
things stood early in the year: 1942's is December 1941's front, and 1943's, with the Caucasus and the Don bend, November 1942's), Tunisia, and the line between Germany and the Soviet Union in Poland.
The fronts of 1944 are by hand, from the towns on either side (approximate, within about 20 km), after English Wikipedia: "Operation Bagration" (Polotsk reached by 1 July 1944, Minsk freed on 3–4 July),
"Battle of Narva (1944)" (from late July), "Pskov" (freed on 23 July) and "Ostrov, Ostrovsky District, Pskov Oblast" (21 July), "First Jassy–Kishinev offensive" (Iași and Chișinău not taken before August),
"Vyborg–Petrozavodsk offensive"; those of September and November by "Gothic Line", "Liberation of Finnmark", "Syrmian Front", "Budapest offensive", "Battle of the Scheldt" and "Siegfried Line campaign";
Greece's three zones after its "Axis occupation of Greece", and France's after "Italian occupation of France".

    y = 1939 (1 October 1939), 1940 (1 July 1940), 1941 (December 1941), 1942 (mid-November 1942), 1943 (early February 1943), 1944 (1 July 1944); nazi() also 1944.7 (mid-September 1944) and 1944.86 (mid-November), and soviet() 1945 (May 1945)

    france_zones()        {"north" (occupied in June 1940, with Alsace and Moselle), "italy" (Italy's from November 1942 to September 1943), "south" (the rest)}
    friends(y)            the lands of Germany's allies, each with what it had taken: {"italy", "hungary", "romania", "bulgaria", "croatia", "slovakia", "finland"}; Italy only until 1943
    nazi(y)               what Nazi Germany held, with its own land
    soviet(y)             what the Soviet Union held
    italy(y)              Italy without its colonies, 1861–today
"""
import functools

from shapely import Point, Polygon

import interwar
import tlkit

# west of this line, the land Germany and its allies held on 1 July 1944: from Narva, Pskov, Ostrov, Opochka and Polotsk (all still German) by Barysaw, Slutsk and Pinsk to Kovel, Brody, the Carpathians, Iași and the Dniester
JULY44 = Polygon([(28.25, 60.3), (28.22, 59.36), (27.9, 59.28), (27.6, 59.0), (27.4, 58.4), (28.45, 57.95), (28.75, 57.2), (29.35, 56.7), (29.3, 56.2), (29.05, 55.8), (29.0, 55.45), (28.6, 55.2), (28.25, 54.9), (28.05, 54.6), (28.35, 54.25), (28.1, 53.85),
                  (27.8, 53.5), (27.45, 53.1), (27.35, 52.7), (27.5, 52.25), (27.1, 52.0), (26.5, 52.05), (24.95, 51.9), (25.0, 51.5), (25.0, 51.0), (24.85, 50.7), (25.0, 50.4), (25.3, 50.1), (25.35, 49.7), (25.2, 49.2), (24.95, 48.9), (24.85, 48.6), (24.8, 48.2), (24.8, 47.75),
                  (25.6, 47.5), (26.6, 47.4), (27.5, 47.25), (28.3, 47.3), (29.05, 47.35), (29.2, 47.1), (29.55, 46.85), (29.75, 46.6), (30.2, 46.35), (30.5, 46.05), (30.9, 45.0), (30.9, 34.0), (-12.0, 34.0), (-12.0, 60.3)])
# what the Allies had won in Normandy by 1 July 1944 (Cherbourg, Carentan and Bayeux; not yet Saint-Lô or Caen), and Italy north of their line that day (Cecina, Siena and Perugia; Macerata just taken)
NORMANDY = Polygon([(-2.1, 49.8), (-2.1, 49.3), (-1.75, 49.24), (-1.45, 49.26), (-1.2, 49.21), (-1.0, 49.15), (-0.84, 49.07), (-0.65, 49.12), (-0.5, 49.2), (-0.3, 49.23), (-0.18, 49.2), (-0.18, 49.8)])
TRASIMENE = Polygon([(10.3, 43.3), (10.9, 43.27), (11.35, 43.24), (11.9, 43.12), (12.4, 43.18), (12.9, 43.25), (13.35, 43.36), (13.9, 43.42), (14.2, 45.0), (14.2, 47.3), (6.3, 47.3), (6.3, 43.6), (8.0, 43.6), (9.0, 43.3)])
# mid-September 1944: from Narva by Lake Peipus, Tartu, Valga, Bauska, Šiauliai and Vilkaviškis to the Narew, Warsaw's Praga, the Vistula and the Dukla Pass, then round Hungary and Romania; and Italy north of the Gothic Line
SEPT44 = Polygon([(28.05, 59.7), (28.05, 59.3), (27.3, 58.8), (26.75, 58.42), (26.2, 58.3), (26.05, 57.9), (26.3, 57.4), (25.8, 56.95), (25.2, 56.6), (24.3, 56.35), (23.7, 56.5), (23.2, 56.45), (22.9, 56.1), (22.9, 55.6), (22.95, 55.2), (22.85, 54.95),
                  (22.95, 54.6), (22.9, 54.0), (22.5, 53.4), (21.9, 53.05), (21.4, 52.8), (21.05, 52.5), (21.03, 52.25), (21.2, 51.9), (21.55, 51.5), (21.6, 51.0), (21.2, 50.75), (21.3, 50.4), (21.5, 49.95), (21.75, 49.6), (21.75, 49.3), (18.8, 47.5), (18.9, 45.9), (20.3, 46.2),
                  (21.4, 44.9), (22.7, 44.5), (22.8, 42.4), (21.0, 41.3), (24.0, 41.2), (26.6, 41.8), (30.0, 38.0), (28.5, 33.0), (17.0, 33.0), (12.5, 44.0), (3.0, 48.0), (-12.0, 60.0), (0.0, 73.0), (34.0, 73.0), (32.0, 69.0), (20.0, 60.0)])
GOTHIC = Polygon([(10.1, 43.95), (10.5, 44.05), (11.0, 44.1), (11.5, 44.05), (12.0, 43.95), (12.45, 43.95), (12.75, 43.98), (13.2, 44.6), (14.2, 45.0), (14.2, 47.3), (6.3, 47.3), (6.3, 43.6), (8.0, 43.6)])
# mid-November 1944: from the Tana in Norway by the Niemen, Goldap, the Narew, Warsaw, the Vistula and its three bridgeheads, Jasło and the Dukla Pass, east Slovakia, the Tisza, Budapest and the Danube to
# Syrmia; round Kosovo, Skopje and Tirana, which it was leaving, and inland of Dalmatia; then south of Ravenna and Bologna to Massa; and in the west by Belfort, Saint-Dié, Metz, Aachen, Roermond and the Waal
NOV44 = Polygon([(-12, 73), (28.2, 73), (28.2, 69.0), (20.0, 66.0), (19.0, 58.0), (20.5, 55.9), (21.2, 55.35), (22.0, 55.05), (22.6, 54.95), (22.5, 54.65), (22.45, 54.4), (22.55, 54.1), (22.75, 53.85), (22.55, 53.5), (22.2, 53.25), (21.85, 53.2), (21.5, 53.1),
                 (21.3, 52.9), (21.0, 52.72), (20.95, 52.5), (20.95, 52.4), (21.03, 52.25), (21.2, 51.95), (21.1, 51.75), (21.5, 51.6), (21.85, 51.45), (21.75, 51.3), (21.85, 51.0), (21.5, 50.85), (21.0, 50.6), (21.1, 50.35), (21.3, 50.2), (21.4, 50.0), (21.5, 49.7),
                 (21.65, 49.5), (21.7, 49.4), (22.1, 49.1), (22.3, 48.75), (22.15, 48.4), (21.7, 48.3), (21.4, 48.1), (21.1, 47.9), (20.75, 47.65), (20.3, 47.7), (19.9, 47.55), (19.5, 47.45), (19.2, 47.4), (18.95, 47.25), (18.9, 46.8), (18.85, 46.3), (18.75, 45.95),
                 (18.9, 45.6), (19.05, 45.35), (19.4, 45.2), (19.5, 44.9), (19.2, 44.8), (19.2, 44.4), (19.35, 44.1), (19.9, 44.0), (20.7, 43.85), (20.95, 43.6), (20.95, 43.2), (21.3, 42.85), (21.5, 42.4), (21.65, 42.05), (21.6, 41.85), (21.0, 41.8), (20.6, 41.9),
                 (20.3, 41.3), (20.1, 41.0), (19.4, 41.1), (19.3, 41.6), (19.0, 42.1), (18.5, 42.6), (18.0, 43.0), (17.4, 43.3), (16.6, 43.6), (16.1, 43.95), (15.7, 44.2), (15.2, 44.35), (14.3, 44.4), (13.5, 44.5), (12.45, 44.35), (12.1, 44.27), (11.8, 44.15),
                 (11.5, 44.25), (11.3, 44.33), (11.0, 44.25), (10.8, 44.15), (10.5, 44.1), (10.25, 44.0), (10.1, 43.98), (9.0, 43.5), (7.53, 43.6), (7.53, 43.8), (6.6, 44.3), (6.6, 45.2), (6.9, 45.9), (7.1, 46.0), (6.9, 47.3), (6.95, 47.45), (6.75, 47.6), (6.65, 47.85),
                 (6.8, 48.0), (6.8, 48.3), (6.85, 48.5), (6.7, 48.65), (6.45, 48.8), (6.2, 48.95), (6.05, 49.05), (6.12, 49.25), (6.25, 49.45), (6.4, 49.55), (6.5, 49.75), (6.3, 49.9), (6.15, 50.15), (6.3, 50.55), (6.25, 50.75), (6.15, 50.85), (6.05, 50.95), (5.95, 51.1),
                 (5.9, 51.2), (5.75, 51.35), (5.95, 51.5), (5.98, 51.7), (5.95, 51.8), (5.95, 51.93), (5.7, 51.92), (5.4, 51.82), (5.1, 51.75), (4.85, 51.72), (4.6, 51.7), (4.3, 51.7), (4.0, 51.62), (3.7, 51.63), (3.4, 51.7), (2.0, 53.0), (0, 60), (-12, 60)])
ISTHMUS44 = Polygon([(27.6, 60.3), (28.3, 60.66), (28.65, 60.8), (29.0, 60.88), (29.5, 60.97), (29.95, 60.85), (30.5, 60.6), (31.2, 60.6), (31.0, 59.9), (28.0, 59.9)])  # (the Karelian Isthmus with Vyborg, taken in June 1944)
CORSICA = tlkit.box(8.3, 41.2, 9.8, 43.2)
SOVIET = "RUS BLR UKR MDA EST LVA LTU GEO ARM AZE KAZ UZB TKM KGZ TJK".split()


def _cut(g, *q):
    return tlkit.polygonal(g.difference(tlkit.union(*q)))


def _in(g, *q):
    return tlkit.polygonal(g.intersection(tlkit.union(*q)))


@functools.cache
def france_zones():
    from timelines import fr
    dep = lambda *n: tlkit.admin1("FRA", list(n))
    fra = _in(tlkit.country("FRA"), tlkit.box(-6, 41, 10, 52))
    east = tlkit.union(dep("Savoie", "Haute-Savoie", "Alpes-Maritimes"), CORSICA)
    north = _cut(tlkit.union(_in(fra, fr.NORTH), _in(fra, dep("Bas-Rhin", "Haute-Rhin", "Moselle"))), east)
    italy = _cut(_in(fra, _cut(fr.ALPS, dep("Vaucluse", "Bouches-du-Rhône")), east), north)
    return {"north": north, "italy": italy, "south": _cut(fra, north, italy)}


@functools.cache
def italy(y):
    """Italy itself: without Venetia and Rome before 1866 and 1870; with Trento, Trieste and Istria from the end of 1918, Fiume from 1924, and without Istria from 1947 (Trieste back in 1954)"""
    from timelines import italy as story
    G = story.shapes()
    ita, late = tlkit.country("ITA"), [G[k] for k in ("trentino", "gorizia", "trieste")]
    if y < 1918.85:
        return _cut(ita, *late, *([G["venetia"]] if y < 1866.8 else []), *([G["lazio"]] if y < 1870.72 else []))
    if y < 1947.7:
        return tlkit.union(ita, *[G[k] for k in ("littoral", "zoneb", "istria", "zara")], *([G["fiume"]] if y >= 1924.15 else []))
    return _cut(ita, G["trieste"]) if y < 1954.8 else ita


@functools.cache
def greece():
    """{"germany", "bulgaria", "italy"}: Greece's zones from April 1941 to September 1943: Germany's were Salonika's with Florina and Kozani, the strip along the Evros, Lemnos, Lesbos, Chios and Crete without Lasithi (Athens, held by both, is with Italy's)"""
    grc, reg = tlkit.country("GRC"), lambda *n: tlkit.admin1("GRC", list(n))
    row = lambda no: tlkit.polity(no, 1942)
    evros = _in(_in(grc, row(975)), tlkit.box(25.88, 40.6, 27, 42))
    bg = _cut(tlkit.union(_in(grc, _in(row(702), tlkit.box(22.8, 40.6, 27, 42))), _in(grc, tlkit.box(24.5, 40.5, 24.9, 40.85), tlkit.box(25.4, 40.3, 25.8, 40.6))), evros)
    west = _in(reg("Dytiki Makedonia"), Polygon([(21.35, 41.0), (21.3, 40.65), (21.55, 40.45), (21.6, 40.2), (21.75, 40.0), (22.6, 40.0), (22.6, 41.3)]))
    de = _cut(tlkit.union(evros, _in(grc, _cut(reg("Kentriki Makedonia", "Ayion Oros"), tlkit.box(21, 38, 25, 39.85)), west), _in(grc, tlkit.box(24.9, 39.7, 25.5, 40.1), tlkit.box(25.7, 38.85, 26.7, 39.45), tlkit.box(25.8, 38.1, 26.2, 38.65), tlkit.box(23.4, 34.6, 25.5, 35.75))), bg)
    return {"germany": de, "bulgaria": bg, "italy": _cut(grc, de, bg)}


@functools.cache
def _parts():
    """The countries' lands in the war, whole"""
    from timelines import austriahungary, fi, ro, yugoslavia
    c = tlkit.country
    Y, R, F, G = yugoslavia.lands(), ro.lands(), fi.lands(), austriahungary.lands()["gains"]
    hungary = tlkit.union(c("HUN"), G[40], G[41], interwar.ruthenia())
    dodecanese = _in(c("GRC"), tlkit.box(26.2, 35.3, 28.4, 37.5))
    return {"Y": Y, "F": F, "hungary": hungary, "dodecanese": dodecanese,
            "bessarabia": tlkit.union(R["bessarabia"], R["sbessarabia"], R["nbukovina"], R["hertsa"]),
            "romania": _cut(tlkit.union(c("ROU"), R["bessarabia"], R["sbessarabia"], R["nbukovina"], R["hertsa"], R["transnistria"]), hungary),
            "bulgaria": tlkit.union(c("BGR"), Y["bg_mk"], Y["bg_rs"], greece()["bulgaria"]),
            "slovakia": _cut(c("SVK"), interwar.award()[0], interwar.strip()),
            "finland39": tlkit.union(*[g for g in (F["karelia"], F["salla"], F["petsamo"], F["rybachy"], F["janiskoski"])], c("FIN")),
            "finland40": tlkit.union(F["petsamo"], F["janiskoski"], c("FIN")),
            "finland41": tlkit.union(*[F[k] for k in ("karelia", "salla", "petsamo", "janiskoski", "repola", "eastkarelia")], c("FIN"))}


@functools.cache
def friends(y):
    P, Z, c = _parts(), france_zones(), tlkit.country
    Y = P["Y"]
    italian = tlkit.union(italy(1940), c("ALB"), P["dodecanese"])
    menton = _in(c("FRA"), tlkit.box(7.42, 43.7, 7.6, 43.85))
    if y == 1939:
        return {"slovakia": P["slovakia"]}
    if y == 1940:
        return {"italy": tlkit.union(italian, menton), "slovakia": P["slovakia"]}
    out = {k: P[k] for k in ("hungary", "romania", "bulgaria", "slovakia")}
    if y < 1944:
        out |= {"croatia": Y["ndh41"], "finland": P["finland41"],
                "italy": tlkit.union(italian, *[Y[k] for k in ("it_si", "it_me", "it_boka", "it_al", "it_kv", "it_hr")], _cut(greece()["italy"], P["dodecanese"]), menton if y == 1941 else Z["italy"], *([c("MCO")] if y > 1941 else []))}
        return out
    # (1 July 1944: Hungary occupied since March, Italy's own lands since September 1943, when Croatia got Dalmatia; Finland without the isthmus and East Karelia)
    del out["hungary"]
    return out | {"romania": _in(P["romania"], JULY44), "croatia": tlkit.union(Y["ndh41"], Y["it_hr"]), "finland": tlkit.union(P["finland40"], P["F"]["salla"], _cut(P["F"]["karelia"], ISTHMUS44))}


@functools.cache
def nazi(y):
    from timelines import ussr
    P, Z, c = _parts(), france_zones(), tlkit.country
    Y, home = P["Y"], interwar.germany39()
    if y in (1944.7, 1944.86):
        from timelines.france import FRONT44, PORTS44
        fra = _in(c("FRA"), FRONT44, *[Point(a, b).buffer(r) for a, b, r in PORTS44])
        if y == 1944.86:  # (with the west of Crete; not Courland, which the Baltic states' story draws)
            rest = _cut(nazi(1944), *[c(k) for k in ("FRA", "BEL", "LUX", "ITA", "MCO", "SMR", "GRC", "LTU", "LVA", "EST")])
            return tlkit.union(_in(rest, NOV44), fra, _in(c("ITA"), NOV44), _in(c("GRC"), tlkit.box(23.4, 35.1, 24.35, 35.75)))
        return tlkit.union(_in(_cut(nazi(1944), *[c(k) for k in ("FRA", "BEL", "LUX", "ITA", "HUN", "MCO", "SMR")]), SEPT44), fra, _in(c("ITA"), GOTHIC))
    poland = _cut(_in(c("POL"), interwar.poland()), tlkit.polity(1494, 1940))
    if y == 1939:
        return tlkit.union(home, interwar.danzig(), poland)
    west = tlkit.union(*[c(k) for k in ("DNK", "NLD", "BEL", "LUX")], _in(c("NOR"), tlkit.box(4, 57, 32, 71.5)), Z["north"], interwar.danzig())
    if y == 1940:
        return tlkit.union(home, west, poland)
    behind = tlkit.union(*[c(k) for k in ("POL", "LTU", "LVA", "EST", "BLR")])
    if y == 1944:
        east = _in(tlkit.union(behind, _cut(c("RUS"), interwar.kaliningrad()), c("UKR")), JULY44)
        south = tlkit.union(*[c(k) for k in ("ALB", "MNE", "XKX", "GRC")], P["hungary"], italy(1940), *[Y[k] for k in ("de_si", "de_rs", "it_si", "it_me", "it_boka", "it_al", "it_kv")])
        south = _cut(south, *friends(1944).values(), _cut(_in(c("ITA"), tlkit.box(6, 35, 19, 47.5)), TRASIMENE))
        return tlkit.union(home, _cut(west, NORMANDY), _cut(tlkit.union(Z["south"], Z["italy"]), CORSICA), c("MCO"), south, _cut(east, *friends(1944).values()))
    row = tlkit.polity(975, {1941: 1942, 1942: 1943}.get(y, y))
    land = tlkit.union(_cut(c("RUS"), interwar.kaliningrad()), c("UKR"))
    front = _cut(_in(row, land), tlkit.box(28.2, 59.97, 38, 63.6))
    if y == 1942:
        front = tlkit.union(front, _in(land, ussr.CAUCASUS42))
    front = _cut(front, ussr.LENINGRAD, *([ussr.SEVASTOPOL] if y == 1941 else []))
    front = tlkit.union(*[p for p in getattr(front, "geoms", [front]) if p.area > 1])  # (without its specks)
    ours = tlkit.union(behind, front, Y["de_si"], Y["de_rs"], greece()["germany"], *([_in(row, c("TUN"))] if y > 1941 else []))
    return tlkit.union(home, west, *([Z["south"]] if y > 1941 else []), _cut(ours, *friends(y).values()))


@functools.cache
def soviet(y):
    c, P = tlkit.country, _parts()
    baltic = tlkit.union(*[c(k) for k in ("EST", "LVA", "LTU")])
    far = tlkit.union(tlkit.admin1("RUS", ["Tuva"]), _in(c("RUS"), tlkit.box(140, 45, 146, 50), tlkit.box(145, 43, 156.6, 51)), interwar.kaliningrad(), interwar.ruthenia())
    land = tlkit.union(*[c(k) for k in SOVIET])
    bial = _in(tlkit.polity(1494, 1940), c("POL"))  # (Białystok's land, Soviet from 1939 to 1941: in Poland today)
    if y == 1939:
        return tlkit.union(_cut(land, far, _cut(baltic, interwar.vilnius()), P["finland39"], P["bessarabia"], interwar.memel()), bial)
    if y == 1940:
        return tlkit.union(_cut(land, far, P["finland40"], interwar.memel()), bial)
    if y == 1945:  # (May 1945: with Tuva, Königsberg and Petsamo, but not yet southern Sakhalin and the Kurils, nor Transcarpathia)
        return _cut(land, _in(c("RUS"), tlkit.box(140, 45, 146, 50), tlkit.box(145, 43, 156.6, 51)), interwar.ruthenia())
    # (in 1944 with the north-east of Romania, taken that spring)
    return _cut(tlkit.union(land, _cut(P["romania"], JULY44)) if y == 1944 else land, far, nazi(y), *friends(y).values(), P["hungary"])
