"""Austria and Hungary, 1867–1955 (Timelines.md priority 2, kind C, "(at, hu)": "Austria-Hungary 1867; Bosnia 1908; Trianon
and Saint-Germain 1919–20; Anschluss 1938; occupation zones 1945–55"): a story on the time machine's world map.

The Compromise of 1867 and the dual monarchy's two halves; Bosnia and Herzegovina occupied (1878) and annexed (1908);
Sarajevo and the war (1914); the break-up (1918); the treaties of Saint-Germain (1919) and Trianon (1920), and Burgenland
(1921); the Anschluss (1938); Hungary's gains of 1938–1941 and the war; the German occupation of Hungary and the Holocaust
(1944); 1945 and Austria's four occupation zones; Hungary's People's Republic (1949); the Austrian State Treaty (1955).

Shapes: Austria-Hungary's outline is Cliopatria's (Seshat Global History Databank, CC BY 4.0) for 1912–1914, split into
its Austrian and Hungarian halves and Bosnia along Natural Earth's provinces (1:10m admin 1, public domain), roughly:
Hungary with Slovakia, Transcarpathia, Romania's Transylvanian, Banat, Crișana and Maramureș counties, Vojvodina, most of
Croatia (Croatia-Slavonia: Primorje-Gorski Kotar is counted in it, though its islands were Austrian), Burgenland and
Prekmurje (north of the Mura, by a hand-drawn line); Austria with the rest. The lands lost in 1918–1920 are cut the same
way by today's borders, except Italy's share, which is Cliopatria's Italy of 1920. Austria and Hungary from 1918 are the
world map's own (Burgenland is Natural Earth's); Hungary's gains of 1938–1941 are Cliopatria's Hungary of 1938, 1939 and 1941 less
today's Hungary (its 1940 shape predates the award of August 1940, so northern Transylvania is the 1941 shape's part in
today's Romania). The occupation zones of 1945–1955 are Natural Earth's Austrian states, with Upper Austria cut along the
Danube (hand-drawn) and East Tyrol taken from Tyrol. The lost lands are drawn only to 1921, and Hungary's gains end at
1945.0 (they were retaken in 1944–1945).

Flags (Wikimedia Commons, all public domain): the Habsburgs' black and yellow for the Austrian half; Hungary's, which
changed with its coat of arms (1869, 1874, 1896, 1915; the first is shown from 1867); Austria's red-white-red; Nazi
Germany's (1938–1945, as in the Germany story); the four occupying powers' (the United States' of 48 stars, the United
Kingdom's, France's, the Soviet Union's of 1936–1955); and Hungary's of 1946–1949 and 1949–1956. Bosnia, the successor
states and Hungary in 1918–1920 (several short-lived governments) are shown without flags.

Facts from English Wikipedia (in the scratchpad's wiki/, in my own words): "Austro-Hungarian Compromise of 1867" (one
monarch, emperor of Austria and king of Hungary; separate parliaments and prime ministers; joint diplomacy and defence;
the coronation of 8 June 1867), "Croatian–Hungarian Settlement" (24 September 1868), "Austria-Hungary" (Vienna, and
Budapest the capital of Transleithania), "Dissolution of Austria-Hungary" (the lands of each half and Bosnia's joint rule;
Prague 28 October 1918, the Slovaks 30 October, the South Slavs' state 29 October, Károlyi's break with the compromise 31
October, Karl's proclamation 11 November; the Romanian army ousting Béla Kun in 1919), "Austro-Hungarian rule in Bosnia and
Herzegovina" (the Congress of Berlin, 13 July 1878; officially still Ottoman), "Bosnian Crisis" (5 October 1908; the
protests and the harm to relations with Serbia, Italy and Russia), "Assassination of Archduke Franz Ferdinand" (the Bosnian
Serb student Gavrilo Princip, Sarajevo, 28 June 1914; war on Serbia on 28 July), "World War I casualties" (Austria-Hungary:
1,200,000 to 1,494,200 military dead), "Republic of German-Austria" (12 November 1918; renamed the Republic of Austria on 21
October 1919; union with Germany forbidden), "First Hungarian Republic" (16 November 1918), "Hungarian Soviet Republic" (21
March – 1 August 1919; the Romanians in Budapest in August), "Treaty of Saint-Germain-en-Laye (1919)" (10 September 1919;
over 60% of the Austrian half's land lost; where each part went), "Treaty of Trianon" (4 June 1920; Romania gained all of
Transylvania, with 2.8 million Romanians, 1.6 million Hungarians and about 250,000 Germans; 3.3 million Hungarians left
outside; Carpathian Ruthenia, Burgenland, Međimurje and Prekmurje; the Sopron plebiscite of December 1921), "Burgenland"
(the crisis of 1921 settled in the autumn; Sopron meant to be its capital), "Sopron plebiscite" (14 December 1921; 65.1% for
Hungary), "Federal State of Austria" (dictatorship completed on 1 May 1934), "Anschluss" (12 March 1938; the plebiscite of
10 April, 99.7%), "History of the Jews in Austria" (about 65,000 murdered in the Holocaust), "Kingdom of Hungary
(1920–1946)" (a regency with no king; Horthy head of state 1920–1944; Subcarpathia invaded 14 March 1939; Yugoslavia 11
April 1941; the USSR 27 June 1941; the German occupation 19 March 1944; the Arrow Cross 16 October 1944; the monarchy
abolished 1 February 1946), "First Vienna Award" (2 November 1938, by Germany's and Italy's foreign ministers: southern
Slovakia and southern Carpathian Rus', "regained"; Carpathian Rus' in March 1939; declared null and void in 1947), "Second
Vienna Award" (30 August 1940: Northern Transylvania; the Trianon border reaffirmed in 1947), "The Holocaust in Hungary"
(over 434,000 deported from 15 May to 9 July 1944, most to Auschwitz; 564,000 dead, 1941–1945), "Siege of Budapest" (to 13
February 1945), "Vienna offensive" (Vienna taken 13 April 1945), "Allied-occupied Austria" (independence declared 27 April
1945; the zones agreed on 9 July 1945, and which land each power had; Vienna's four sectors and international centre;
the occupation's end, 27 July 1955), "Austrian State Treaty" (15 May 1955; perpetual neutrality; the last troops gone on
25 October 1955), "Second Hungarian Republic" (1 February 1946 – 20 August 1949) and "Hungarian People's Republic" (from 20
August 1949; Rákosi; a Soviet satellite in the Warsaw Pact).
"""
import functools

from shapely.geometry import Polygon

import interwar
import tlkit

P = functools.partial(tlkit.piece, clip="110")  # (the time machine's 1:110m land)

TITLE = "Austria and Hungary, 1867–1955"
KIND = "story"
MAP = "world"
GROUP = "country"
SUBJECTS = ["AUT", "HUN", "austria-hungary"]  # (the last one: the empire's card)
# (Krk and Rab were Austria's, as part of Istria and Dalmatia, though Hungary's coast is as near: tools/storycoast.py)
ISLANDS = {(14.4, 44.93, 14.85, 45.27): ["cis", "lost_scs"], (14.6, 44.68, 14.88, 44.87): ["cis", "lost_scs"]}
MIN, MAX = 1867, 1955
CREDIT = "Borders: Cliopatria (CC BY 4.0), Natural Earth and the app's world map; approximate. Flags: Wikimedia Commons."
NOTE = "Borders are approximate."

# ----- the moments: years with fractions for the month -----
COMPROMISE = 1867.43  # Franz Joseph crowned king of Hungary, 8 June 1867
BOSNIA78 = 1878.53  # the Treaty of Berlin, 13 July 1878
ANNEX08 = 1908.76  # the annexation of Bosnia, 5 October 1908
SARAJEVO = 1914.49  # the assassination, 28 June 1914
BREAKUP = 1918.88  # Hungary's republic, 16 November 1918 (Austria's, 12 November)
STGERMAIN = 1919.69  # the Treaty of Saint-Germain, 10 September 1919
HUKING = 1920.0  # the regency (Horthy, 1920)
TRIANON = 1920.43  # the Treaty of Trianon, 4 June 1920
BGL21 = 1921.85  # Burgenland to Austria, after the crisis was settled in the autumn of 1921
SOPRON = 1921.96  # the Sopron plebiscite, 14 December 1921
SUCC_END = 1922.0  # (the lost lands are drawn until here)
ANSCHLUSS = 1938.2  # 12 March 1938
AWARD38 = 1938.84  # the First Vienna Award, 2 November 1938
RUTHENIA39 = 1939.2  # Hungary invades Carpatho-Ukraine, 14 March 1939
AWARD40 = 1940.66  # the Second Vienna Award, 30 August 1940
YUGO41 = 1941.28  # Hungary invades Yugoslavia, 11 April 1941
GAINS = 1941.5  # (the moment that shows them all: after Hungary's entry into the war on the USSR, 27 June 1941)
GAINS_END = 1945.0  # (retaken in 1944–1945)
OCC44 = 1944.21  # Germany occupies Hungary, 19 March 1944
LIB45 = 1945.32  # Austria declares its independence, 27 April 1945
ZONES45 = 1945.52  # the zones agreed, 9 July 1945
HUREP46 = 1946.08  # the Republic of Hungary, 1 February 1946
PR49 = 1949.63  # the Hungarian People's Republic, 20 August 1949
TREATY55 = 1955.0  # the Austrian State Treaty, 15 May 1955 (as 1955.0: a story's moments can't pass its MAX)

GOLD, GREEN, GREEN2, GREEN3, RED, RED2 = "#c9a227", "#4f8f5a", "#6aa06f", "#3f7a4a", "#c0423a", "#d0605a"
TAN, SLATE, ROSE, MAUVE, SAGE, SKY = "#b08a3e", "#7f93b5", "#b5838d", "#b07aa1", "#8fa77a", "#6b8ccf"
PURPLE, BLUE, RUST, CRIMSON, GREY = "#6a4c8c", "#3e6fb0", "#c0623a", "#a8343a", "#8a8a8a"

HOLDERS = {
    "cis": {"n": "Austria (Cisleithania), the Austrian half of Austria-Hungary", "short": "Austria", "col": GOLD,
            "flags": [(MIN, "habsburg")], "years": "1867–1918", "cap": "Vienna",
            "note": "With its own parliament and prime minister: Bohemia, Moravia, Silesia, Galicia, Bukovina, the Alpine lands, "
                    "Carniola, the Littoral and Dalmatia. Its monarch, the emperor, was also Hungary's king."},
    "trans": {"n": "Hungary (Transleithania), the Hungarian half of Austria-Hungary", "short": "Hungary", "col": GREEN,
              "flags": [(MIN, "hu-1869"), (1874, "hu-1874"), (1896, "hu-1896"), (1915, "hu-1915")], "years": "1867–1918",
              "cap": "Budapest",
              "note": "With its own parliament and prime minister: Hungary proper and Croatia-Slavonia, which accepted its "
                      "subordination to Hungary in the settlement of 1868. Franz Joseph was crowned king on 8 June 1867.",
              "flagNote": "Hungary's flag changed with its coat of arms in 1869, 1874, 1896 and 1915; the first is shown from "
                          "1867."},
    "bosnia_occ": {"n": "Bosnia and Herzegovina, occupied by Austria-Hungary", "short": "Bosnia", "col": TAN, "light": True,
                   "years": "1878–1908", "cap": "Sarajevo",
                   "note": "The Congress of Berlin let Austria-Hungary occupy it in 1878, though it officially remained part of "
                           "the Ottoman Empire."},
    "bosnia_ann": {"n": "Bosnia and Herzegovina, annexed by Austria-Hungary", "short": "Bosnia", "col": TAN,
                   "years": "1908–1918", "cap": "Sarajevo",
                   "note": "Annexed in October 1908, setting off the Bosnian Crisis, and ruled jointly by Austria and Hungary."},
    "to_cs": {"n": "Czechoslovakia (lost by Austria-Hungary)", "short": "Czechoslovakia", "col": SLATE, "light": True,
              "years": "from 1918",
              "note": "Proclaimed in Prague on 28 October 1918, with the Slovaks joining on 30 October: Bohemia, Moravia, part "
                      "of Silesia, Slovakia and, by the treaties, Carpathian Ruthenia."},
    "to_pl": {"n": "Poland (lost by Austria-Hungary)", "short": "Poland", "col": ROSE, "light": True, "years": "from 1918",
              "note": "Galicia, Austria's share of the partition of Poland in 1772, went back to the re-established Polish "
                      "state."},
    "to_ro": {"n": "Romania (lost by Austria-Hungary)", "short": "Romania", "col": MAUVE, "light": True, "years": "from 1918",
              "note": "Bukovina, and all of Transylvania with more of eastern Hungary. Transylvania had 2.8 million Romanians, "
                      "1.6 million Hungarians and about 250,000 Germans."},
    "to_scs": {"n": "The Kingdom of Serbs, Croats and Slovenes (lost by Austria-Hungary)", "short": "Serbs, Croats and Slovenes",
               "col": SAGE, "light": True, "years": "from 1918",
               "note": "The South Slavs of both halves proclaimed a state of their own on 29 October 1918, meaning to unite with "
                       "Serbia: Carniola, Lower Styria, Dalmatia, Croatia-Slavonia, Bosnia and Herzegovina and southern "
                       "Hungary went to the new kingdom (later Yugoslavia)."},
    "to_it": {"n": "Italy (lost by Austria-Hungary)", "short": "Italy", "col": SKY, "light": True, "years": "from 1918",
              "note": "South Tyrol and Trentino up to the Brenner Pass, occupied by Italian forces after the war, and Gorizia, "
                      "Trieste and Istria (confirmed in 1920)."},
    "hu_rev": {"n": "Hungary in revolution and war", "short": "Hungary", "col": GREEN2, "years": "1918–1920", "cap": "Budapest",
               "note": "A republic from 16 November 1918, then the Hungarian Soviet Republic (21 March – 1 August 1919). Romanian "
                       "troops ousted its communist government and entered Budapest in August 1919."},
    "hu_king": {"n": "The Kingdom of Hungary (a regency)", "short": "Hungary", "col": GREEN, "flags": [(MIN, "hu-1915")],
                "years": "1920–1946", "cap": "Budapest",
                "note": "A kingdom with no king: Miklós Horthy was head of state as regent from 1920 to 1944. Germany occupied "
                        "it on 19 March 1944, and the fascist Arrow Cross took power on 16 October 1944."},
    "hu_gain": {"n": "Taken by Hungary, 1938–1941", "short": "Taken by Hungary", "col": GREEN, "light": True, "hatch": True,
                "years": "1938–1945",
                "note": "All part of Hungary before Trianon: southern Slovakia and Carpathian Ruthenia (1938–1939), northern "
                        "Transylvania (1940) and land taken from Yugoslavia (1941). The peace treaties of 1947 restored the "
                        "Trianon borders."},
    "at1": {"n": "Austria (the First Republic)", "short": "Austria", "col": RED2, "flags": [(MIN, "at")], "years": "1918–1938",
            "cap": "Vienna",
            "note": "Proclaimed as German-Austria on 12 November 1918 and renamed the Republic of Austria under the Treaty of "
                    "Saint-Germain, which forbade union with Germany. From 1 May 1934 an authoritarian dictatorship."},
    "nazi": {"n": "Part of Nazi Germany", "short": "Nazi Germany", "col": PURPLE, "flags": [(MIN, "de-1935")],
             "years": "1938–1945", "cap": "Berlin",
             "note": "Annexed on 12 March 1938, the Anschluss; a plebiscite on 10 April reported 99.7% approval. About 65,000 "
                     "of Austria's Jews were murdered in the Holocaust."},
    "at_prov": {"n": "Austria, independent again, under the Allied armies", "short": "Austria", "col": RED2,
                "flags": [(MIN, "at")], "years": "April–July 1945", "cap": "Vienna",
                "note": "Austria declared its independence from Nazi Germany on 27 April 1945, after Soviet troops took Vienna "
                        "on 13 April."},
    "zone_us": {"n": "Austria: the American zone", "short": "American zone", "col": BLUE, "flags": [(MIN, "us-1912")],
                "years": "1945–1955", "note": "Salzburg and Upper Austria south of the Danube."},
    "zone_uk": {"n": "Austria: the British zone", "short": "British zone", "col": RUST, "flags": [(MIN, "uk")],
                "years": "1945–1955", "note": "Carinthia, Styria and East Tyrol."},
    "zone_fr": {"n": "Austria: the French zone", "short": "French zone", "col": SKY, "flags": [(MIN, "fr")],
                "years": "1945–1955", "note": "Vorarlberg and North Tyrol."},
    "zone_su": {"n": "Austria: the Soviet zone", "short": "Soviet zone", "col": CRIMSON, "flags": [(MIN, "su-1936")],
                "years": "1945–1955", "note": "Lower Austria, Burgenland and the Mühlviertel, north of the Danube."},
    "vienna4": {"n": "Vienna, divided among the four powers", "short": "Vienna", "col": GREY, "hatch": True,
                "years": "1945–1955",
                "note": "The city was split into four sectors, and its historic centre was an international zone, held by each "
                        "power in turn, a month at a time."},
    "at2": {"n": "Austria (the Second Republic)", "short": "Austria", "col": RED2, "flags": [(MIN, "at")], "years": "since 1945",
            "cap": "Vienna",
            "note": "Fully independent from 15 May 1955, by the State Treaty, after promising perpetual neutrality; the last "
                    "occupation troops left on 25 October 1955."},
    "hu_rep2": {"n": "The Republic of Hungary", "short": "Hungary", "col": GREEN2, "flags": [(MIN, "hu-1946")],
                "years": "1946–1949", "cap": "Budapest",
                "note": "A parliamentary republic, proclaimed on 1 February 1946 after the Soviet occupation; dissolved on 20 "
                        "August 1949."},
    "hu_pr": {"n": "The Hungarian People's Republic", "short": "Hungary", "col": GREEN3, "flags": [(MIN, "hu-1949")],
              "years": "1949–1989", "cap": "Budapest",
              "note": "A communist state and Soviet satellite from 20 August 1949, led by Mátyás Rákosi; a member of the Warsaw "
                      "Pact."},
}

# the halves (today's provinces, roughly the old crown lands)
CIS = {"AUT": ["Kärnten", "Niederösterreich", "Oberösterreich", "Salzburg", "Steiermark", "Tirol", "Vorarlberg", "Wien"],
       "POL": ["Lesser Poland", "Subcarpathian"], "UKR": ["L'viv", "Ternopil'", "Ivano-Frankivs'k", "Chernivtsi"],
       "ROU": ["Suceava"], "ITA": ["Bozen", "Trento", "Gorizia", "Trieste"],
       "HRV": ["Istarska", "Zadarska", "Šibensko-Kninska", "Splitsko-Dalmatinska", "Dubrovacko-Neretvanska"],
       "MNE": ["Herceg Novi", "Kotor", "Tivat", "Budva"]}
TRANSYLVANIA = ["Alba", "Arad", "Bihor", "Bistrita-Nasaud", "Brasov", "Caras-Severin", "Cluj", "Covasna", "Harghita",
                "Hunedoara", "Maramures", "Mures", "Salaj", "Satu Mare", "Sibiu", "Timis"]
VOJVODINA = ["Južno-Backi", "Južno-Banatski", "Severno-Backi", "Severno-Banatski", "Srednje-Banatski", "Sremski", "Zapadno-Backi"]
CROATIA = ["Bjelovarsko-bilogorska", "Brodsko-Posavska", "Grad Zagreb", "Karlovacka", "Koprivničko-Križevačka",
           "Krapinsko-Zagorska", "Licko-Senjska", "Medimurska", "Osjecko-Baranjska", "Primorsko-Goranska", "Sisacko-Moslavacka",
           "Varaždinska", "Viroviticko-Podravska", "Vukovarsko-Srijemska", "Zagrebacka"]
TRANS = {"AUT": ["Burgenland"], "UKR": ["Transcarpathia"], "ROU": TRANSYLVANIA, "SRB": VOJVODINA, "HRV": CROATIA}
GALICIA = {"POL": ["Lesser Poland", "Subcarpathian"], "UKR": ["L'viv", "Ternopil'", "Ivano-Frankivs'k"]}
# the Mura, roughly: Prekmurje lies north-east of it
MURA = [(15.9, 46.71), (16.02, 46.66), (16.17, 46.59), (16.3, 46.54), (16.45, 46.51), (16.62, 46.47), (16.75, 46.47)]
# the Danube across Upper Austria, roughly: the Mühlviertel lies north of it
DANUBE = [(13.38, 48.6), (13.47, 48.57), (13.73, 48.51), (13.87, 48.44), (14.02, 48.37), (14.29, 48.31), (14.52, 48.24),
          (14.86, 48.23), (15.05, 48.2)]


def _north_of(line, top=60.0):
    return Polygon(line + [(line[-1][0], top), (line[0][0], top)])


def _split(whole, parts):
    """{name: shape} of `whole`, cut along `parts` (shapes that roughly cover it, without overlapping): each slice is
    whole ∩ part, and the slivers between them go to the slice each touches most."""
    out = {k: whole.intersection(g) for k, g in parts.items()}
    left = whole.difference(tlkit.union(*out.values()))
    for bit in getattr(left, "geoms", [left]):
        if bit.area < 1e-7:
            continue
        k = max(out, key=lambda k: out[k].intersection(bit.buffer(0.02)).area)
        out[k] = out[k].union(bit)
    return {k: tlkit.polygonal(g) for k, g in out.items()}


def _a1(groups):
    return tlkit.union(*[tlkit.admin1(a3, names) for a3, names in groups.items()])


def _opened(g, keep):
    """g without slivers thinner than about 4 km, and without bits under `keep` square degrees"""
    g = tlkit.polygonal(g.buffer(-0.02).buffer(0.02).intersection(g))
    return tlkit.polygonal(tlkit.union(*[p for p in getattr(g, "geoms", [g]) if p.area >= keep]))


@functools.cache
def lands():
    ah = tlkit.polity(89, 1912)  # Austria-Hungary in 1912–1914, with Bosnia
    svn, hun, aut = tlkit.country("SVN"), tlkit.country("HUN"), tlkit.country("AUT")
    bgl = tlkit.admin1("AUT", ["Burgenland"])
    prek = tlkit.polygonal(svn.intersection(_north_of(MURA, 47.2)))
    cis = tlkit.union(_a1(CIS), tlkit.country("CZE"), svn.difference(prek))
    trans = tlkit.union(_a1(TRANS), hun, tlkit.country("SVK"), prek).difference(cis)
    halves = _split(ah, {"cis": cis, "trans": trans, "bih": tlkit.country("BIH").difference(cis)})
    # after 1918: Austria and Hungary (the world map's), and where the rest went
    base = {"at": aut.difference(bgl), "bgl": bgl, "hu": hun}
    taken = tlkit.union(*base.values())
    it = tlkit.polity(746, 1920).difference(taken)
    cs = tlkit.union(tlkit.country("CZE"), tlkit.country("SVK"), tlkit.admin1("UKR", ["Transcarpathia"])).difference(taken)
    pl = _a1(GALICIA).difference(taken)
    ro = tlkit.union(tlkit.admin1("ROU", TRANSYLVANIA + ["Suceava"]), tlkit.admin1("UKR", ["Chernivtsi"])).difference(taken)
    scs = tlkit.union(svn, tlkit.country("HRV"), tlkit.country("BIH"), tlkit.admin1("SRB", VOJVODINA),
                      tlkit.admin1("MNE", CIS["MNE"])).difference(taken).difference(it)
    after = _split(ah, {**base, "cs": cs, "pl": pl, "ro": ro, "it": it.difference(tlkit.union(cs, pl, ro)), "scs": scs})
    # Austria's occupation zones
    a1 = lambda *names: tlkit.admin1("AUT", list(names))
    tirol = a1("Tirol")
    east_tirol = tlkit.union(*[p for p in getattr(tirol, "geoms", [tirol]) if p.centroid.x > 12.1 and p.centroid.y < 47.15])
    ooe = a1("Oberösterreich")
    muehl = tlkit.polygonal(ooe.intersection(_north_of(DANUBE)))
    zones = _split(aut, {
        "fr": tlkit.union(a1("Vorarlberg"), tirol.difference(east_tirol)),
        "us": tlkit.union(a1("Salzburg"), ooe.difference(muehl)),
        "uk": tlkit.union(east_tirol, a1("Kärnten"), a1("Steiermark")),
        "su": tlkit.union(a1("Niederösterreich"), muehl, bgl),
        "vie": a1("Wien")})
    # Hungary's gains (Cliopatria's Hungary less today's): 1938, then what 1939 added; Cliopatria's 1940 shape is from
    # before the award of 30 August, so 1940 and 1941 are cut from its 1941 shape: the part in today's Romania, and the rest
    # (what it took from Czechoslovakia is from tools/interwar.py: Cliopatria's award of 1938 is half as large again as it was)
    a38 = tlkit.union(*interwar.award())
    a39 = tlkit.union(interwar.ruthenia().difference(a38), interwar.strip())
    k = {y: tlkit.polity(741, y) for y in (1939, 1941)}
    later = k[1941].difference(hun).difference(tlkit.union(k[1939], a38, a39).buffer(0.03))
    gains = {38: tlkit.polygonal(a38), 39: tlkit.polygonal(a39),  # (0.03: Cliopatria's and Natural Earth's borders differ in slivers)
             40: _opened(later.intersection(tlkit.country("ROU").buffer(0.05)), 0.03)}
    gains[41] = _opened(later.difference(gains[40].buffer(0.03)), 0.03)
    return {"halves": halves, "lost": {k: after[k] for k in ("cs", "pl", "ro", "it", "scs")}, "at1918": base["at"],
            "bgl": bgl, "aut": aut, "hu": hun, "zones": zones, "gains": gains}


# (each period has its own pieces, so that no later border shows inside an earlier state)
LOST_NAMES = {"cs": "Bohemia, Moravia, Slovakia and Carpathian Ruthenia", "pl": "Galicia",
              "ro": "Bukovina, Transylvania and the east of Hungary", "it": "South Tyrol, Trentino, Gorizia, Trieste and Istria",
              "scs": "Carniola, Lower Styria, Dalmatia, Croatia-Slavonia, Bosnia and southern Hungary"}
ZONE_NAMES = {"fr": ("Vorarlberg and North Tyrol", "zone_fr"), "us": ("Salzburg and Upper Austria", "zone_us"),
              "uk": ("Carinthia, Styria and East Tyrol", "zone_uk"),
              "su": ("Lower Austria, Burgenland and the Mühlviertel", "zone_su"), "vie": ("Vienna", "vienna4")}
GAIN_NAMES = {38: ("Southern Slovakia and southern Carpathian Ruthenia", AWARD38, "Czechoslovakia's"),
              39: ("Carpathian Ruthenia", RUTHENIA39, "Czechoslovakia's"),
              40: ("Northern Transylvania", AWARD40, "Romania's"), 41: ("Land taken from Yugoslavia", YUGO41, "Yugoslavia's")}


def pieces():
    L = lands()
    H = L["halves"]
    out = [P("cis", "The Austrian half of Austria-Hungary", H["cis"], [(MIN, BREAKUP, "cis")], tol=0.02),
           P("trans", "The Hungarian half of Austria-Hungary", H["trans"], [(MIN, BREAKUP, "trans")], tol=0.02),
           P("bosnia", "Bosnia and Herzegovina", H["bih"], [(BOSNIA78, ANNEX08, "bosnia_occ"), (ANNEX08, BREAKUP, "bosnia_ann")],
             tol=0.02)]
    for k, g in L["lost"].items():
        out.append(P("lost_" + k, LOST_NAMES[k], g, [(BREAKUP, SUCC_END, "to_" + k)], tol=0.02))
    out.append(P("austria1918", "Austria", L["at1918"], [(BREAKUP, BGL21, "at1")], tol=0.01))
    out.append(P("burgenland", "Burgenland (the west of Hungary)", L["bgl"], [(BREAKUP, HUKING, "hu_rev"), (HUKING, BGL21, "hu_king")],
                 tol=0.01))
    out.append(P("austria", "Austria", L["aut"], [(BGL21, ANSCHLUSS, "at1"), (ANSCHLUSS, LIB45, "nazi"), (LIB45, ZONES45, "at_prov"),
                                                 (TREATY55, None, "at2")], tol=0.01))
    for z, g in L["zones"].items():
        name, zone = ZONE_NAMES[z]
        out.append(P("zone_" + z, name, g, [(ZONES45, TREATY55, zone)], tol=0.01))
    out.append(P("hungary", "Hungary", L["hu"],
                 [(BREAKUP, HUKING, "hu_rev"), (HUKING, HUREP46, "hu_king"), (HUREP46, PR49, "hu_rep2"), (PR49, None, "hu_pr")],
                 tol=0.02))
    for y, g in L["gains"].items():
        name, start, whose = GAIN_NAMES[y]
        out.append(P(f"gain{y}", name, g, [(start, GAINS_END, "hu_gain")], tol=0.02,
                     from_=f"Part of Hungary until 1920, then {whose}."))
    return out


# the cameras: tlkit.view fits a box (w, s, e, n) above the caption
V = tlkit.view
V_AH = V(8.8, 41.8, 27.2, 51.4)  # Austria-Hungary
V_CORE = V(9.2, 44.6, 23.4, 49.4)  # Austria and Hungary
V_GAINS = V(12.0, 43.6, 26.8, 49.6)  # Hungary's gains
V_AT = V(9.3, 46.2, 17.4, 49.1)  # Austria
S = lambda y, t, v, m=(), **k: {"y": y, "t": t, "v": list(v), "m": [list(x) for x in m], **k}
VIENNA, BUDAPEST, SARAJEVO_, PRAGUE, SOPRON_ = (16.37, 48.21), (19.04, 47.5), (18.41, 43.86), (14.42, 50.09), (16.59, 47.68)
STOPS = [
    S(COMPROMISE, "The Compromise of 1867 makes the empire a dual monarchy, Austria-Hungary: Franz Joseph is emperor of "
                  "Austria and, crowned on 8 June, king of Hungary. Each half has its own parliament.",
      V_AH, [("capital", *VIENNA, "Vienna"), ("capital", *BUDAPEST, "Budapest")]),
    S(BOSNIA78, "The Congress of Berlin lets Austria-Hungary occupy Bosnia and Herzegovina (1878), which officially remains "
                "part of the Ottoman Empire.",
      V_AH, [("city", *SARAJEVO_, "Sarajevo")]),
    S(ANNEX08, "Austria-Hungary annexes Bosnia and Herzegovina (October 1908). The Bosnian Crisis that follows harms its "
               "relations with Serbia, Italy and Russia.",
      V_AH, [("city", *SARAJEVO_, "Sarajevo")]),
    S(SARAJEVO, "A Bosnian Serb student, Gavrilo Princip, kills the heir, Archduke Franz Ferdinand, in Sarajevo (28 June "
                "1914). War follows; 1.2 to 1.5 million of Austria-Hungary's soldiers die.",
      V_AH, [("star", *SARAJEVO_, "Sarajevo")]),
    S(BREAKUP, "Austria-Hungary falls apart: Czechoslovakia (28 October 1918) and the South Slavs' state (29 October) break "
               "away; Austria (12 November) and Hungary (16 November) become republics.",
      V_AH, [("capital", *VIENNA, "Vienna"), ("capital", *BUDAPEST, "Budapest"), ("city", *PRAGUE, "Prague")]),
    S(STGERMAIN, "The Treaty of Saint-Germain (10 September 1919) takes over 60% of the Austrian half's land and forbids union "
                 "with Germany. In Hungary, Romania's army ousts a Soviet republic.",
      V_AH, [("capital", *VIENNA, "Vienna"), ("capital", *BUDAPEST, "Budapest")]),
    S(TRIANON, "The Treaty of Trianon (4 June 1920) gives most of Hungary's land to its neighbours, leaving 3.3 million "
               "Hungarians outside. Horthy rules as regent of a kingdom with no king.",
      V_AH, [("capital", *BUDAPEST, "Budapest")]),
    S(SOPRON, "Burgenland, the German- and Croatian-speaking west of Hungary, joins Austria (1921); a vote in December keeps "
              "Sopron, meant to be its capital, in Hungary.",
      V_CORE, [("city", *SOPRON_, "Sopron"), ("capital", *VIENNA, "Vienna")]),
    S(ANSCHLUSS, "Nazi Germany annexes Austria (12 March 1938), the Anschluss; a plebiscite on 10 April reports 99.7% approval. "
                 "About 65,000 Austrian Jews will be murdered in the Holocaust.",
      V_CORE, [("capital", *VIENNA, "Vienna")]),
    S(GAINS, "Through German and Italian awards (1938, 1940) and invasions (1939, 1941), Hungary regains land lost at Trianon, "
             "and in June 1941 joins Germany's war on the Soviet Union.",
      V_GAINS, [("capital", *BUDAPEST, "Budapest"), ("treaty", *VIENNA, "Vienna")]),
    S(OCC44, "Germany occupies Hungary (19 March 1944). Over 434,000 Jews are deported from 15 May to 9 July, most to "
             "Auschwitz; about 564,000 Hungarian Jews die in the Holocaust.",
      V_GAINS, [("capital", *BUDAPEST, "Budapest")]),
    S(LIB45, "Soviet troops take Budapest (13 February 1945) and Vienna (13 April). Austria declares its independence (27 April).",
      V_CORE, [("capital", *BUDAPEST, "Budapest"), ("capital", *VIENNA, "Vienna")]),
    S(ZONES45, "In July 1945 the Allies split Austria into four occupation zones: Soviet, American, British and French.",
      V_AT, [("capital", *VIENNA, "Vienna")]),
    S(PR49, "Hungary, a republic since 1 February 1946, becomes a communist People's Republic (20 August 1949) under Mátyás "
            "Rákosi, a Soviet satellite.",
      V_CORE, [("capital", *BUDAPEST, "Budapest")]),
    S(TREATY55, "The Austrian State Treaty (15 May 1955) ends the occupation: Austria, promising perpetual neutrality, is fully "
                "independent, and the last troops leave on 25 October.",
      V_AT, [("treaty", *VIENNA, "Vienna")]),
]
