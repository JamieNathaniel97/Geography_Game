"""Germany, 1815–1990: the story (Timelines.md priority 1, decided by the user 2026-11-18). The German Confederation and
the Zollverein; Prussia's wars of 1864, 1866 and 1870; the German Empire; then zoomed out for Versailles, Nazi Germany's
expansion and collapse; the four zones; West Germany (blue) and East Germany (red), the Wall, and reunification.

Shapes: the states of 1815–1870 from Cliopatria (one reference year each); the German Empire as Cliopatria draws it; the
Weimar Republic and Nazi Germany to 1938 from today's borders (tools/interwar.py); 1939–1944 what it held (tools/wartime.py) split into the land the
Reich annexed (a hand-made mask from today's borders) and the land it occupied; 1945–1990 today's Länder (Natural Earth),
with Baden-Württemberg and Berlin cut by hand-placed lines (tools/timelines/_de.py). All approximate.

Facts checked against Wikipedia (Versailles: 65,000 km² and 7 million people; the Holocaust: around six million Jews
murdered, with millions of others; Zollverein members and years: German Wikipedia "Deutscher Zollverein", after Angelow
2003; flags: "Flag of Germany" and Wikidata), 2026-12-19.
"""
import functools

import shapely

import borderfit
import interwar
import isles
import tlkit
import wartime
from timelines import _de

P = functools.partial(tlkit.piece, clip="110")  # (the time machine clips stories to its 1:110m land as it draws)

TITLE = "Germany, 1815–1990"
KIND = "story"
MAP = "world"
GROUP = "country"
SUBJECTS = ["DEU"]
# Greece's islands in the war (tools/storycoast.py would go by the nearest coast): the Dodecanese were Italy's until Germany
# took them in September 1943, as it did Italy's zone of Greece: the Cyclades and the Ionian islands. Lesbos, Chios and Lemnos were
# Germany's from 1941. Thasos and Samothrace were in Bulgaria's zone; Ischia, Capri and Ponza were the Allies' from September 1943. The Channel Islands, by France, were occupied from 1940
_IT = "occ1944"
ISLANDS = {(25.9, 35.2, 28.5, 37.5): "occ1944", (19.3, 37.5, 21.2, 40.0): _IT, (24.2, 36.2, 25.9, 38.05): _IT, (25.75, 36.7, 26.1, 37.0): _IT,
           (22.8, 35.7, 23.6, 36.5): _IT, (23.0, 38.0, 24.7, 39.4): _IT, **{b: [f"occ{y}" for y in range(1941, 1945)] for k in ("lesbos", "chios", "limnos") for b in isles.WHERE[k][2]},
           (24.5, 40.5, 24.9, 40.85): None, (25.4, 40.3, 25.8, 40.6): None, (12.8, 40.4, 14.4, 41.0): None,
           (-2.8, 49.1, -1.95, 49.8): [f"occ{y}" for y in range(1940, 1945)]}
STRIPS = True  # (Cliopatria's occupied lands leave strips of coast: tools/storycoast.py)
MIN, MAX = 1815, 1990
CREDIT = "Borders: Cliopatria (CC BY 4.0) and Natural Earth; approximate. Flags: Wikimedia Commons."
NOTE = "Borders are approximate."

PURPLE, GOLD, SAGE, GREEN, ORANGE, SLATE = "#7c5c99", "#d4a52e", "#a3ad8c", "#5f9a6a", "#e07b39", "#8798a8"
BLUE, RED = "#2f6db5", "#d0312d"
HOLDERS = {
    "prussia": {"n": "Kingdom of Prussia", "col": PURPLE, "flags": [(1815, "prussia-1803")], "years": "1701–1918 (part of Germany from 1871)", "cap": "Berlin"},
    "austria": {"n": "Austrian Empire", "col": GOLD, "flags": [(1815, "habsburg")], "years": "1804–1867", "cap": "Vienna",
                "note": "Austria led the German Confederation; only its western lands were members."},
    "confed": {"inner": True, "n": "German Confederation states", "short": "German states", "col": SAGE, "light": True, "flags": [(1848, "de-brg-32")],
               "years": "1815–1866", "cap": "Frankfurt (the federal assembly)",
               "flagNote": "Black, red and gold: the Confederation's colours from March 1848, little flown after 1850."},
    "zoll": {"inner": True, "n": "Zollverein members", "short": "Zollverein", "col": GREEN, "flags": [(1848, "de-brg-32")], "years": "1834–1919 (the customs union)",
             "note": "The Zollverein was a customs union, led by Prussia, with free trade between its members. Austria never joined."},
    "ngc": {"inner": True, "n": "North German Confederation", "col": PURPLE, "flags": [(1867, "de-bwr")], "years": "1867–1871", "cap": "Berlin"},
    "south": {"inner": True, "n": "South German states", "short": "South German states", "col": GREEN, "light": True, "years": "1867–1871",
              "note": "Bavaria, Württemberg, Baden and Hesse-Darmstadt: independent, but allied to Prussia and in the Zollverein. (Hesse's land north of the Main was in the North German Confederation.)"},
    "reich": {"n": "German Empire", "col": PURPLE, "flags": [(1871, "de-bwr")], "years": "1871–1918", "cap": "Berlin"},
    "weimar": {"n": "Weimar Republic", "col": PURPLE, "flags": [(1919, "de-brg-32")], "years": "1918–1933", "cap": "Berlin"},
    "lost": {"n": "Land lost by the Treaty of Versailles", "short": "Lost in 1919", "col": ORANGE, "years": "1919–1922",
             "note": "To France, Belgium, Denmark, Poland, Czechoslovakia and Lithuania, or put under the League of Nations."},
    "saar": {"n": "Saar (League of Nations)", "short": "Saar", "col": SLATE, "flags": [(1920, "saar-1920")], "years": "1920–1935"},
    "danzig": {"n": "Free City of Danzig", "short": "Danzig", "col": SLATE, "flags": [(1920, "danzig")], "years": "1920–1939"},
    "nazi": {"n": "Nazi Germany", "col": PURPLE, "flags": [(1933, "de-1933"), (1935.7, "de-1935")], "years": "1933–1945", "cap": "Berlin",
             "flagNote": "Flags shown for historical accuracy. 1933–1935: black, white and red, flown beside the Nazi Party's swastika flag; from September 1935 the swastika flag alone."},
    "occupied": {"n": "Occupied by Nazi Germany", "short": "Occupied", "col": PURPLE, "light": True, "hatch": True,
                 "flags": [(1939, "de-1935")], "years": "1939–1945",
                 "flagNote": "The swastika flag is shown for historical accuracy."},
    "zone-us": {"n": "US zone", "col": "#6d9bd1", "flags": [(1945, "us-1912")], "years": "1945–1949"},
    "zone-uk": {"n": "British zone", "col": "#4c7cc2", "flags": [(1945, "uk")], "years": "1945–1949"},
    "zone-fr": {"n": "French zone", "col": "#9dbbe3", "flags": [(1945, "fr")], "years": "1945–1949"},
    "zone-su": {"n": "Soviet zone", "col": "#df6b5f", "flags": [(1945, "su-1936")], "years": "1945–1949"},
    "berlin4": {"n": "Berlin: four sectors", "short": "Berlin", "col": SLATE, "years": "1945–1949",
                "note": "Run jointly by the four Allies, each with its own sector."},
    "lost45": {"n": "Land lost in 1945", "short": "Lost in 1945", "col": ORANGE, "years": "1945",
               "note": "East of the Oder and Neisse rivers: to Poland, and the north of East Prussia to the Soviet Union. Most Germans there fled or were expelled."},
    "saar2": {"n": "Saar Protectorate (France)", "short": "Saar", "col": SLATE, "flags": [(1947, "saar-1947")], "years": "1947–1956"},
    "frg": {"n": "West Germany", "col": BLUE, "flags": [(1949, "de")], "years": "1949–1990", "cap": "Bonn",
            "note": "The Federal Republic of Germany."},
    "gdr": {"n": "East Germany", "col": RED, "flags": [(1949, "de"), (1959.75, "gdr")], "years": "1949–1990", "cap": "East Berlin",
            "note": "The German Democratic Republic (GDR).", "flagNote": "1949–1959 the same flag as West Germany's; from October 1959 with the hammer, compass and wreath."},
    "wberlin": {"n": "West Berlin", "col": BLUE, "light": True, "years": "1949–1990",
                "note": "Tied to West Germany but not formally part of it; surrounded by East Germany, and from 1961 by the Wall."},
    "de": {"n": "Germany", "col": PURPLE, "flags": [(1990, "de")], "years": "since 3 October 1990", "cap": "Berlin"},
}

# (No Cliopatria states drawn whole (POL): the story's own pieces are cut to the time machine's land when built, so a frame
# needs no clip. Prussia 1815–1870 is made of pieces anyway: Cliopatria labels its land "German Confederation" 1815–1867
# and "North German Confederation" 1868–1870, and its 1815–1819 shape takes in Hanover.)

# The states of the German Confederation (Cliopatria's number, the reference year of its shape, name) and the years
# each was in the Confederation, the Zollverein, the North German Confederation or the south
MEMBERS = [
    (693, 1860, "Kingdom of Bavaria", 1834, "south"),
    (824, 1860, "Kingdom of Württemberg", 1834, "south"),
    (493, 1860, "Grand Duchy of Baden", 1835, "south"),
    (495, 1860, "Grand Duchy of Hesse (Hesse-Darmstadt)", 1834, "south"),
    (803, 1860, "Kingdom of Saxony", 1834, "ngc"),
    (498, 1860, "Saxe-Weimar-Eisenach", 1834, "ngc"),
    (1289, 1860, "Saxe-Coburg and Gotha", 1834, "ngc"),
    (1288, 1860, "Saxe-Altenburg", 1834, "ngc"),
    (1292, 1860, "Schwarzburg-Rudolstadt", 1834, "ngc"),
    (1112, 1860, "Reuss", 1834, "ngc"),
    (288, 1860, "Anhalt", 1834, "ngc"),
    (1131, 1860, "Waldeck and Pyrmont", 1834, "ngc"),
    (1099, 1860, "Lippe", 1834, "ngc"),
    (295, 1860, "Duchy of Brunswick", 1841, "ngc"),
    (317, 1860, "Grand Duchy of Oldenburg", 1854, "ngc"),
    (311, 1860, "Mecklenburg", None, "ngc"),
    (435, 1850, "Free City of Hamburg", None, "ngc"),
    (432, 1860, "Free City of Bremen", None, "ngc"),
    (437, 1860, "Free City of Lübeck", None, "ngc"),
    (371, 1860, "Electorate of Hesse (Hesse-Kassel)", 1834, "annexed"),
    (315, 1860, "Duchy of Nassau", 1835, "annexed"),
    (434, 1860, "Free City of Frankfurt", 1836, "annexed"),
    (736, 1860, "Kingdom of Hanover", 1854, "annexed"),
    (1091, 1850, "Hohenzollern-Sigmaringen", 1834, "prussian1850"),
]


def held_member(zoll, then):
    h = []
    if zoll:
        h += [(1815, zoll, "confed"), (zoll, 1867 if then != "annexed" else 1866, "zoll")]
    else:
        h += [(1815, 1867 if then != "annexed" else 1866, "confed")]
    if then == "prussian1850":  # (sold to Prussia in 1850: in Prussia's own shape after that)
        h = [(a, min(b, 1850), k) for a, b, k in h if a < 1850]
    elif then in ("ngc", "south"):
        h.append((1867, 1871, then))
    return h


# The Reich's annexations of 1938–1945 (the rest of what it held was occupied), from today's borders; approximate
@functools.cache
def reich_mask():
    pol = lambda names: tlkit.admin1("POL", names, grow=0.02)
    return tlkit.union(
        interwar.germany().buffer(0.03),  # Germany in 1937
        tlkit.country("AUT"), tlkit.country("CZE"),  # Austria; the Sudetenland, then the Protectorate of Bohemia and Moravia
        pol(["Pomeranian", "Kuyavian-Pomeranian", "Greater Poland", "Łódź", "Silesian"]),  # Danzig-West Prussia, Wartheland, East Upper Silesia
        pol(["Masovian"]).intersection(tlkit.box(19.2, 52.72, 21.75, 53.5)),  # Zichenau
        pol(["Lesser Poland"]).intersection(tlkit.box(19.1, 49.8, 19.6, 50.3)),  # Chrzanów and Oświęcim
        pol(["Podlachian"]).intersection(tlkit.box(22.5, 53.87, 23.6, 54.5)),  # Suwałki
        interwar.memel().buffer(0.02),  # Memel
        tlkit.country("LUX"),
        tlkit.admin1("FRA", ["Bas-Rhin", "Haute-Rhin", "Moselle"], grow=0.02),  # Alsace-Moselle, annexed in all but name (Natural Earth spells it "Haute-Rhin")
        tlkit.admin1("BEL", ["Liege"], grow=0.02).intersection(tlkit.box(5.93, 50.15, 6.5, 50.8)),  # Eupen-Malmedy
        tlkit.country("SVN").intersection(tlkit.box(13.6, 46.08, 16.0, 46.9)).difference(tlkit.box(14.3, 45.9, 14.75, 46.13)).difference(tlkit.box(15.95, 46.45, 16.7, 47.0)),  # Upper Carniola, Lower Styria
    )


# Borders still there today: the countries' and Alsace-Lorraine's. Where one of Cliopatria's follows one,
# it gets that border's own line (tools/borderfit.py)
@functools.cache
def cells():
    al = ("Bas-Rhin", "Haute-Rhin", "Moselle")
    fra = tuple(n for n in tlkit.admin1_names("FRA") if n not in al)
    lt = borderfit.admin("LTU")  # (Memel's old border, not today's county's: Palanga and Kretinga were never Prussian)
    return [borderfit.admin("DEU"), borderfit.admin("FRA", al), borderfit.admin("FRA", fra), *[tlkit.polygonal(g) for g in (lt.intersection(interwar.MEMEL), lt.difference(interwar.MEMEL))], borderfit.admin("RUS", ("Kaliningrad",)),
            *[borderfit.admin(c) for c in ("NLD", "BEL", "LUX", "DNK", "CHE", "AUT", "CZE", "SVK", "POL", "HUN", "SVN", "HRV", "ITA", "NOR", "SWE", "BLR", "UKR", "LVA", "EST",
                                           "ROU", "SRB", "BIH", "MNE", "ALB", "GRC", "MKD", "BGR", "ESP")]]


@functools.cache
def state(no, y):
    return borderfit.snap(tlkit.polity(no, y), cells())


def nazi(y):
    """What Nazi Germany held in October 1939, July 1940, December 1941, November 1942, February 1943 and on 1 July 1944: tools/wartime.py"""
    return borderfit.snap(wartime.nazi(y), cells())


def pieces():
    out = []
    Q = lambda *a, **k: [list(a), k]  # (pieces are made at the end, when the gaps between them are filled)
    shapes = {}
    bremen = tlkit.polygonal(tlkit.admin1("DEU", ["Bremen"], grow=0))  # (Cliopatria's Bremen lies beside the city)
    # (and its Frankfurt lies at Mainz, which was Hesse-Darmstadt's, like the Rhine's left bank up to Bingen)
    frankfurt = tlkit.box(8.58, 50.04, 8.77, 50.18)
    mainz = shapely.Polygon([(7.87, 49.97), (8.0, 49.985), (8.1, 50.02), (8.2, 50.035), (8.26, 50.02), (8.297, 49.994), (8.37, 50.005), (8.44, 50.02), (8.52, 50.06), (8.58, 50.09), (8.58, 49.9), (8.3, 49.82), (7.87, 49.82)])
    right = {434: lambda g: frankfurt, 495: lambda g: tlkit.union(g, mainz).difference(frankfurt), 371: lambda g: g.difference(frankfurt),
             315: lambda g: tlkit.union(g, state(434, 1860)).difference(tlkit.union(mainz, frankfurt))}
    for no, ref, name, zoll, then in MEMBERS:
        g = bremen if no == 432 else state(no, ref) if no != 736 else tlkit.polygonal(state(no, ref).difference(bremen.buffer(0.001)))
        g = tlkit.polygonal(right[no](g)) if no in right else g
        shapes[no] = g
        h = held_member(zoll, then)
        before, after = [x for x in h if x[0] < 1866], [x for x in h if x[0] >= 1866]
        if no == 495:  # Hesse-Darmstadt: its land north of the Main (Upper Hesse) joined the North German Confederation
            north = g.intersection(tlkit.box(8.0, 50.2, 10.0, 51.2))
            out.append(Q("m495", name, g, before, tol=0.01))
            out.append(Q("m495n", "Upper Hesse (Hesse-Darmstadt)", north, [(1867, 1871, "ngc")], tol=0.01))
            out.append(Q("m495s", name, g.difference(north), [(1867, 1871, "south")], tol=0.01))
            continue
        out.append(Q(f"m{no}", name, g, before, tol=0.01))
        if after:
            out.append(Q(f"m{no}b", name, g, after, tol=0.01))
        if then == "prussian1850":
            out.append(Q(f"m{no}p", "Hohenzollern (Prussian from 1850)", g, [(1850, 1867, "prussia"), (1867, 1871, "ngc")], tol=0.01))
    # Prussia: its 1850 shape to 1863, with Schleswig 1864–1865, and its annexations from 1866 (the states' shapes cut out)
    states = tlkit.union(list(shapes.values())).buffer(0.005)
    ngc_states = tlkit.union([shapes[n] for n, _, _, _, then in MEMBERS if then in ("ngc", "south", "prussian1850")]).buffer(0.005)
    # (Cliopatria's Prussia of 1866 has Bohemia, which it only occupied in the war; its Austria of 1850 has Tuscany, a grand duchy
    # of its own, and not Hungary, which was in the empire throughout)
    memel = interwar.memel().buffer(0.02).difference(tlkit.country("LTU").difference(interwar.memel()))  # (Cliopatria leaves the town out)
    austria = state(90, 1862)
    austria50 = tlkit.union(state(90, 1850).difference(tlkit.box(9.0, 42.0, 12.5, 44.46)), austria)
    out.append(Q("prussia1850", "Kingdom of Prussia", state(470, 1850).union(memel).difference(states), [(1815, 1864, "prussia")], tol=0.01))
    out.append(Q("prussia1864", "Kingdom of Prussia, with Schleswig", state(470, 1864).union(memel).difference(states), [(1864, 1866, "prussia")], tol=0.01))
    out.append(Q("prussia1866", "Kingdom of Prussia, with its annexations of 1866", tlkit.union(state(470, 1866), state(1005, 1868), memel).difference(ngc_states).difference(austria.buffer(0.005)),
                           [(1866, 1867, "prussia"), (1867, 1871, "ngc")], tol=0.01))
    sh = tlkit.admin1("DEU", ["Schleswig-Holstein"])
    holstein = sh.intersection(tlkit.box(8.0, 53.2, 11.6, 54.33)).difference(tlkit.union([shapes[n] for n in (435, 437, 317, 311)]).buffer(0.005))
    out.append(Q("holstein", "Holstein and Lauenburg", holstein,
                           [(1815, 1864, "confed"), (1864, 1866, "austria")], tol=0.01,
                           from_="Ruled by the King of Denmark as Duke of Holstein, but a member of the German Confederation"))
    # Austria (1850 and 1862 shapes: Lombardy lost in 1859), the German Empire (its borders in Europe hardly changed
    # 1871–1914), the Weimar Republic, Nazi Germany before the war, and Danzig, each from one Cliopatria year
    krakow = tlkit.polygonal(tlkit.union(state(436, 1830), shapely.Point(19.94, 50.06).buffer(0.05)).intersection(austria50))  # (the Free City of Kraków, Austrian from November 1846)
    out.append(Q("austria1850", "Austrian Empire", tlkit.polygonal(austria50.difference(krakow)), [(1815, 1859, "austria")], tol=0.02))
    out.append(Q("krakow", "Kraków", krakow, [(1846.88, 1859, "austria")], tol=0.01))
    out.append(Q("austria1862", "Austrian Empire", austria, [(1859, 1867, "austria")], tol=0.02))
    reich = lambda y: tlkit.union(tlkit.polygonal(state(472, y).intersection(tlkit.box(5, 47, 23.5, 56))), memel)  # (without Tianjin, Qingdao and New Guinea)
    out.append(Q("reich1900", "German Empire", reich(1900), [(1871, 1914, "reich")], tol=0.02))
    out.append(Q("reich1914", "German Empire", reich(1914), [(1914, 1919, "reich")], tol=0.02))
    out.append(Q("danzig", "Free City of Danzig", state(433, 1925), [(1919, 1920, "lost"), (1920, 1939, "danzig")], tol=0.01))
    out.append(Q("lux", "Luxembourg", tlkit.country("LUX"), [(1815, 1842, "confed"), (1842, 1867, "zoll")], tol=0.01,
                           from_="Ruled by the King of the Netherlands as Grand Duke"))
    # Versailles: the land lost (shown 1919–1921), the Saar and, from 1945, the zones and the two states
    saar = tlkit.admin1("DEU", ["Saarland"])
    de14 = state(472, 1914).buffer(0.02)
    lost = tlkit.union(
        tlkit.admin1("FRA", ["Bas-Rhin", "Haute-Rhin", "Moselle"], grow=0.02),  # Alsace-Lorraine, to France
        interwar.poland().intersection(de14),  # Posen, West Prussia, Soldau and East Upper Silesia, to Poland
        tlkit.admin1("DNK", ["Syddanmark"]).intersection(tlkit.box(8.0, 54.7, 10.1, 55.47)).difference(tlkit.box(9.72, 55.05, 11.0, 56.0)),  # North Schleswig, to Denmark (1920)
        interwar.memel().buffer(0.02),  # Memel, to the Allies, then Lithuania (1923)
        tlkit.admin1("BEL", ["Liege"], grow=0.02).intersection(tlkit.box(5.93, 50.15, 6.5, 50.8)),  # Eupen-Malmedy, to Belgium
    ).difference(state(433, 1925).buffer(0.01))
    out.append(Q("lost1919", "Lost in 1919–1922", lost, [(1919, 1922, "lost")], tol=0.02))
    out.append(Q("weimar1919", "Germany after the Treaty of Versailles", interwar.germany().difference(lost.buffer(0.005)), [(1919, 1920, "weimar")], tol=0.02))
    out.append(Q("weimar", "Germany", interwar.germany().difference(saar.buffer(0.005)), [(1920, 1933, "weimar"), (1933, 1938, "nazi")], tol=0.02))
    out.append(Q("nazi1938", "Germany, with Austria and the Sudetenland", interwar.germany38().difference(saar.buffer(0.005)), [(1938, 1939, "nazi")], tol=0.02))
    out.append(Q("saar", "The Saar", saar, [(1920, 1935, "saar"), (1935, 1939, "nazi"), (1945, 1947, "zone-fr"), (1947, 1957, "saar2"), (1957, 1990, "frg"), (1990, None, "de")], tol=0.01))
    # 1939–1944: what Nazi Germany held, cut into the Reich and the land it occupied
    mask = reich_mask()
    mask = tlkit.union([shapely.Polygon(p.exterior) for p in borderfit.polys(shapely.buffer(shapely.buffer(mask, 0.12), -0.12))])  # (no slivers between its parts)
    for y in range(1939, 1945):
        g = nazi(y)
        inner, rest = g.intersection(mask), g.difference(mask)
        edge = inner.boundary
        rims = [p for p in borderfit.thin(rest, 0.2) if borderfit.along(p, edge, 0.3)]  # (the Reich's own edge)
        out.append(Q(f"reich{y}", "Greater German Reich", tlkit.union(inner, *rims), [(y, y + 1, "nazi")], tol=0.02))
        out.append(Q(f"occ{y}", f"Occupied in {y}", rest.difference(tlkit.union(rims).buffer(0.001)) if rims else rest, [(y, y + 1, "occupied")], tol=0.02))
    # 1945–1990: the zones, then West and East Germany, then Germany
    de = lambda names: tlkit.admin1("DEU", names)
    bw = _de.bw_three()
    be = _de.berlin_two()
    later = lambda z, state: [(1945, 1949, z), (1949, 1990, state), (1990, None, "de")]
    out.append(Q("z-uk", "Schleswig-Holstein, Hamburg, Lower Saxony and North Rhine-Westphalia", de(["Schleswig-Holstein", "Hamburg", "Niedersachsen", "Nordrhein-Westfalen"]).difference(tlkit.box(8.455, 55.055, 8.75, 55.32)), later("zone-uk", "frg"), tol=0.01))
    out.append(Q("z-us", "Bavaria, Hesse, Bremen and Württemberg-Baden", tlkit.union(de(["Bayern", "Hessen", "Bremen"]), bw["WB"]), later("zone-us", "frg"), tol=0.01))
    out.append(Q("z-fr", "Rhineland-Palatinate, Baden and Württemberg-Hohenzollern", tlkit.union(de(["Rheinland-Pfalz"]), bw["SB"], bw["WH"]).difference(saar.buffer(0.005)), later("zone-fr", "frg"), tol=0.01))
    out.append(Q("z-su", "Mecklenburg, Brandenburg, Saxony-Anhalt, Saxony and Thuringia", de(["Mecklenburg-Vorpommern", "Brandenburg", "Sachsen-Anhalt", "Sachsen", "Thüringen"]).difference(tlkit.union(de(["Berlin"]).buffer(0.003), tlkit.admin1("POL", ["West Pomeranian"], grow=0.01))), later("zone-su", "gdr"), tol=0.01, clip="50"))  # (its coast is on screen when 1961 shows Berlin close up)
    out.append(Q("wberlin", "West Berlin", be["W"], [(1945, 1949, "berlin4"), (1949, 1990, "wberlin"), (1990, None, "de")], tol=0.003))
    out.append(Q("eberlin", "East Berlin", be["E"], [(1945, 1949, "berlin4"), (1949, 1990, "gdr"), (1990, None, "de")], tol=0.003))
    east = tlkit.union(interwar.german_east(), interwar.kaliningrad())
    out.append(Q("lost1945", "East Prussia, Pomerania, Silesia and East Brandenburg", east, [(1945, 1947, "lost45")], tol=0.02))
    for y in (1815, 1845, 1855, 1864, 1866, 1867, 1872, 1920, 1921, 1936, 1938, *range(1939, 1945), 1946, 1950):
        now = {n: a[2] for n, (a, k) in enumerate(out) if any(h[0] <= y and (h[1] is None or y < h[1]) for h in a[3])}
        # (after 1945 only between the zones, and those and the lost lands: Świnoujście, Poland's end of Usedom, turned East German in 1947)
        inside = None if y < 1945 else tlkit.country("DEU").buffer(0.02).difference(tlkit.admin1("POL", ["West Pomeranian"], grow=0.01)) if y > 1946 else tlkit.union(tlkit.country("DEU"), east).buffer(0.02)
        for n, g in borderfit.fill(now, within=inside).items():
            out[n][0][2] = g
    out = [P(*a, **k) for a, k in out]
    for f in out:  # ("from_" is "from" on the card: who it was taken from)
        if "from_" in f["properties"]:
            f["properties"]["from"] = f["properties"].pop("from_")
    return out


V_CONFED, V_EU, V_WAR, V_ZONES = (11.5, 50.6, 15), (14.0, 51.6, 17), (17.0, 51.0, 36), (10.6, 51.2, 11)
S = lambda y, t, v, m=(), **k: {"y": y, "t": t, "v": list(v), "m": [list(x) for x in m], **k}
BERLIN, VIENNA, FRANKFURT, VERSAILLES = (13.40, 52.52), (16.37, 48.21), (8.68, 50.11), (2.12, 48.80)
STOPS = [
    S(1815, "After Napoleon, 39 German states form a loose German Confederation.", V_CONFED,
      [("treaty", *VIENNA, "Congress of Vienna"), ("capital", *FRANKFURT, "Frankfurt")]),
    S(1834, "The Zollverein customs union begins: free trade between most German states, without Austria.", V_CONFED),
    S(1864, "Prussia and Austria defeat Denmark and take Schleswig and Holstein.", (10.8, 52.6, 10),
      [("battle", 9.73, 54.91, "Dybbøl")]),
    S(1866, "Prussia defeats Austria and annexes Hanover, Hesse-Kassel, Nassau and Frankfurt.", V_CONFED,
      [("battle", 15.85, 50.29, "Königgrätz")]),
    S(1867, "Prussia leads the new North German Confederation; the south stays apart.", V_CONFED,
      [("capital", *BERLIN, "Berlin")]),
    S(1870, "War with France: Prussia and the southern states win at Sedan.", (8.5, 50.3, 15),
      [("battle", 4.94, 49.70, "Sedan")]),
    S(1871, "The German Empire is proclaimed at Versailles and takes Alsace-Lorraine.", (8.5, 50.8, 16),
      [("crown", *VERSAILLES, "Versailles"), ("capital", *BERLIN, "Berlin")]),
    S(1914, "The First World War: four years of fighting end in Germany's defeat.", (12.0, 50.5, 24),
      [("battle", 3.3, 48.95, "Marne"), ("battle", 20.15, 53.48, "Tannenberg")]),
    S(1919, "The Treaty of Versailles takes 65,000 km² and 7 million people from Germany.", V_EU,
      [("label", 7.4, 48.45, "Alsace-Lorraine"), ("label", 17.6, 53.0, "Polish Corridor")]),
    S(1933, "Hitler takes power: the Nazi dictatorship begins.", V_EU, [("capital", *BERLIN, "Berlin")]),
    S(1935, "The Saar votes to return to Germany.", V_EU, [("label", 6.95, 49.25, "Saar")]),
    S(1936, "German troops march into the demilitarised Rhineland.", V_EU, [("label", 7.1, 50.35, "Rhineland")]),
    S(1938, "Germany annexes Austria, then the Sudetenland after the Munich Agreement.", (14.5, 50.4, 17),
      [("treaty", 11.58, 48.14, "Munich")]),
    S(1939, "Germany seizes the Czech lands and Memel, then invades Poland: the Second World War.", (17.0, 51.0, 22),
      [("battle", 18.67, 54.41, "Westerplatte")]),
    S(1940, "Denmark, Norway, the Netherlands, Belgium, Luxembourg and France fall.", (9.0, 54.0, 34),
      [("battle", 2.38, 51.03, "Dunkirk")]),
    S(1941, "Germany conquers Yugoslavia and Greece, then invades the Soviet Union.", (24.0, 50.0, 42),
      [("battle", 37.6, 55.75, "Moscow")]),
    S(1942, "At its height, Nazi Germany rules from France to the Volga.", (22.0, 51.0, 44),
      [("battle", 44.52, 48.71, "Stalingrad")]),
    S(1942, "In the Holocaust, Nazi Germany murders around six million Jews, and millions of others.", (19.0, 51.5, 24),
      [("label", 19.20, 50.03, "Auschwitz"), ("label", 22.05, 52.63, "Treblinka")]),
    S(1943, "Defeat at Stalingrad: the Soviet army starts to push Germany back.", (28.0, 51.0, 40),
      [("battle", 44.52, 48.71, "Stalingrad")]),
    S(1944, "The Allies land in Normandy; Soviet armies advance from the east.", (14.0, 51.0, 34),
      [("battle", -0.6, 49.35, "D-Day")]),
    S(1945, "Germany surrenders on 8 May. The Allies divide it into four zones.", V_ZONES,
      [("whiteflag", *BERLIN, "8 May 1945")]),
    S(1947, "The Saar is split off from the French zone as a protectorate under France.", V_ZONES,
      [("label", 6.95, 49.25, "Saar")]),
    S(1949, "Two states: West Germany and East Germany.", V_ZONES,
      [("capital", 7.10, 50.73, "Bonn"), ("capital", *BERLIN, "East Berlin")]),
    S(1957, "The Saar joins West Germany.", V_ZONES,
      [("label", 6.95, 49.25, "Saarland")]),
    S(1961, "East Germany builds the Berlin Wall around West Berlin.", (13.4, 52.48, 2.2), [("wall", 13.38, 52.515, "Berlin Wall")]),
    S(1989, "Peaceful protests: the Berlin Wall opens on 9 November.", (13.4, 52.48, 2.2), [("wall", 13.38, 52.515, "The Wall opens")]),
    S(1990, "Germany is reunited on 3 October 1990.", V_ZONES, [("star", *BERLIN, "Berlin")]),
]
