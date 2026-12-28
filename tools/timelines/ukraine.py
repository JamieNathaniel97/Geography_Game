"""Ukraine, 1917–2024 (Timelines.md priority 3, "Ukraine", kind C): a story on the time machine's world map: the People's Republic (1917), the hetman's
state and West Ukraine (1918), the war of five armies (1919), Warsaw's treaty (1920) and Riga's (1921); Soviet Ukraine (1922); the Holodomor (1932–33); the west added
(1939–40); the German occupation and Babyn Yar (1941); Volhynia (1943); the Crimean Tatars deported (1944); the borders of 1945; Crimea transferred (1954);
Chernobyl (1986); independence (1991); Budapest (1994); the revolutions of 2004 and 2014; Crimea and the Donbas (2014); the invasion of 2022, to the end of 2024.
Disputed land by the app's rules (data/disputes.json's words): what Russia has held since 2014 and 2022 is hatched, "Held by Russia", and its card says that most
countries recognise it as Ukraine's. The war hasn't ended (checked 2026-12-26): the last moment says which year it shows.

Shapes, all approximate: today's country (the app's world map) and its regions; the districts of 2020 (geoBoundaries, public domain) for the lines inside it. By hand from towns
on either side: the front on the Stokhid (1917), the strips of southern Belarus and western Russia in the hetman's state, the fronts of May 1920, July 1943 and May 1944. The front of December 1941 and what
Romania and Hungary took are Cliopatria's, as in the stories of the Soviet Union and Romania. 1917's republic is the nine governorates of its Third Universal, by today's regions. The land Russia held in March
2022, November 2022 and at the end of 2024 is whole districts, chosen from the towns taken: they come to 26%, 17% and 18% of Ukraine, where the sources give 27%, 18% and "almost 20%".
Not shown: Taganrog and Shakhty, in Soviet Ukraine until 1924; the towns traded with Belarus and Russia in the 1920s; Snake Island; the Kursk salient that Ukraine held from August 1924… to 2025.

Facts from English Wikipedia, in my own words, read 2026-12-26: "Ukrainian People's Republic" (Third Universal, 20 November 1917; Kyiv lost on 9 February 1918, the day of its peace at Brest-Litovsk), "Ukrainian State" (29 April to 14 December
1918), "West Ukrainian People's Republic" (1 November 1918; the union of 22 January 1919), "Polish–Ukrainian War" (won by Poland by 18 July 1919), "Ukrainian–Soviet War", "Pogroms during the Russian Civil War" (1,500 pogroms, 35,000 to 250,000 dead; Ukrainian
nationalists were responsible for half of them, the Whites for 17%, the Bolsheviks for 9%), "Ukrainization", "Ukrainian Soviet Socialist Republic" (one of four founders of the USSR; capital Kharkiv until 1934), "Holodomor" (3.5 to 5 million dead; whether it was genocide is debated),
"Soviet annexation of Eastern Galicia and Volhynia", "Babi Yar" (33,771 Jews on 29 and 30 September 1941), "The Holocaust in Ukraine" (about 1.5 million), "Massacres of Poles in Volhynia and Eastern Galicia" (up to 100,000 Poles; thousands of Ukrainians killed in return),
"Deportation of the Crimean Tatars" (at least 191,044 people from 18 May 1944; nearly 8,000 died on the way), "1954 transfer of Crimea", "Chernobyl disaster" (49,000, then about 68,000 more people moved out), "1991 Ukrainian independence referendum" (92.3%), "Budapest
Memorandum" (5 December 1994; the third-largest nuclear stockpile), "Orange Revolution", "Revolution of Dignity" (108 protesters and 13 police killed), "Annexation of Crimea by the Russian Federation", "War in Donbas" (over 14,000 dead by 2022), "Russian
invasion of Ukraine", "Russian-occupied territories of Ukraine" (161,000 km², 27%, in March 2022; 18% that November; almost 20% in 2024) and "United Nations General Assembly Resolution ES-11/4" (143 to 5, 12 October 2022).
"""
import functools

import shapely

import interwar
import tlkit
import wartime
from timelines import austriahungary, ro, ussr
from timelines.balticstates import USSR
from worldstory import cells, route, states, stop

TITLE = "Ukraine, 1917–2024"
KIND, MAP, GROUP = "story", "world", "country"
SUBJECTS = ["UKR"]
MIN, MAX = 1917, 2025
CREDIT = "Borders: the app's world map, geoBoundaries and Cliopatria (CC BY 4.0); approximate. Flags: Wikimedia Commons."
NOTE = "Borders and front lines are approximate."

GOLD, RED = "#d4a52e", "#c0423a"
HOLDERS = {
    "upr": {"n": "The Ukrainian People's Republic", "short": "People's Republic", "col": GOLD, "flags": [(MIN, "ua-1917")], "years": "1917–1921", "cap": "Kyiv", "note": "It claimed nine of the Russian Empire's governorates."},
    "hetman": {"n": "The Ukrainian State, kept in power by Germany and Austria-Hungary", "short": "Ukrainian State", "col": GOLD, "hatch": True, "inner": True, "years": "April – December 1918", "cap": "Kyiv", "note": "Pavlo Skoropadskyi ruled it as hetman, the old title of the Cossacks' leaders."},
    "west": {"n": "The West Ukrainian People's Republic", "short": "West Ukraine", "col": "#4c7cc2", "years": "1918–1919", "note": "In eastern Galicia, which had been Austria's. Poland won the war for it by July 1919."},
    "fought": {"n": "Fought over by the Red Army, the Whites, Petliura's army, Makhno's anarchists and Poland", "short": "Fought over", "col": "#8a8f98", "hatch": True, "inner": True, "years": "1919"},
    "sov": {"n": "Soviet Ukraine", "short": "Soviet Ukraine", "col": RED, "flags": [(MIN, "uassr-1919"), (1929.3, None), (1937.08, "uassr-1937"), (1949.89, "uassr-1949")], "years": "1919–1991", "cap": "Kharkiv, then Kyiv from 1934", "note": "In the 1930s Stalin's police arrested, deported or shot up to 30,000 of its writers, artists and scholars."},
    "su": {"n": "The rest of the Soviet Union", "short": "Soviet Union", "col": "#e0705f", "light": True, "flags": [(MIN, None), (1924.5, "su-1924"), (1936.93, "su-1936"), (1955.63, "su")], "years": "1922–1991", "cap": "Moscow"},
    "russia": {"n": "Russia and the rest of its old empire, in revolution and civil war", "short": "Russia", "col": "#e0705f", "light": True, "years": "1917–1922"},
    "cp": {"n": "Germany and Austria-Hungary, and the land they hold", "short": "Germany and Austria", "col": "#8f6fd0", "light": True, "years": "until November 1918"},
    "pol": {"n": "Poland", "short": "Poland", "col": "#58b848", "light": True, "flags": [(MIN, "pl-1919"), (1928, "pl-1928")], "years": "1918–1939", "cap": "Warsaw", "note": "Between the wars about 5 million Ukrainians lived in Poland."},
    "rom": {"n": "Romania", "short": "Romania", "col": "#e8a020", "light": True, "cap": "Bucharest"},
    "cs": {"n": "Czechoslovakia", "short": "Czechoslovakia", "col": "#c060b0", "light": True, "years": "1918–1939", "cap": "Prague"},
    "hun": {"n": "Hungary", "short": "Hungary", "col": "#5fb8c8", "light": True, "cap": "Budapest", "note": "It held Subcarpathia, taken from Czechoslovakia, from 1939 to 1944."},
    "occ": {"n": "Ukraine, occupied by Nazi Germany", "short": "Held by Germany", "col": "#7a55a8", "hatch": True, "inner": True, "years": "1941–1944", "note": "About 1.5 million Jews were murdered in what is now Ukraine. More than 2 million people were taken to Germany to work."},
    "occ_r": {"n": "Ukraine, occupied by Romania", "short": "Held by Romania", "col": "#e8a020", "hatch": True, "inner": True, "years": "1941–1944", "note": "Romania was Germany's ally. It deported Jews and Roma to the land between the Dniester and the Southern Bug, where most of them died."},
    "ger": {"n": "Nazi Germany, and the other lands it holds", "short": "Nazi Germany", "col": "#7a55a8", "light": True, "years": "1933–1945", "cap": "Berlin"},
    "ua": {"n": "Ukraine", "short": "Ukraine", "col": GOLD, "flags": [(MIN, "ua")], "years": "since 1991", "cap": "Kyiv"},
    "held": {"n": "Held by Russia; most countries recognise it as Ukraine's", "short": "Held by Russia", "col": RED, "hatch": True, "inner": True, "note": "Crimea since 2014, and parts of the Donbas, first held by fighters Russia backed; more since 2022. Russia claims Crimea and four more regions as its own."},
    "rus": {"n": "Russia", "short": "Russia", "col": "#e0705f", "light": True, "flags": [(MIN, "ru-1991"), (1993.95, "ru")], "years": "since 1991", "cap": "Moscow"},
}

P = shapely.Polygon
STOKHID = P([(24.75, 50.35), (24.8, 50.73), (24.95, 51.0), (25.2, 51.25), (25.4, 51.55), (25.6, 51.85), (25.9, 52.3), (23.0, 52.3), (23.0, 50.35)])  # (west of the river: German and Austrian-held in 1917)
STARODUB = P([(31.2, 52.05), (31.2, 53.2), (32.3, 53.35), (33.1, 53.15), (33.55, 52.85), (33.6, 52.45), (33.9, 52.3), (33.0, 52.2)])  # (the north of the Chernihiv governorate, in Russia's Bryansk region today)
POLESIA = P([(23.2, 51.4), (23.2, 52.35), (24.2, 52.6), (25.3, 52.65), (26.5, 52.45), (27.5, 52.5), (28.5, 52.45), (29.5, 52.55), (30.5, 52.7), (31.4, 52.65), (31.8, 52.1), (31.5, 51.4)])  # (Brest, Pinsk, Mozyr and Homel)
KURSK = P([(33.8, 52.45), (34.3, 51.9), (34.9, 51.75), (35.5, 51.4), (36.2, 51.1), (36.9, 51.05), (37.6, 50.95), (38.4, 50.4), (38.6, 49.9), (37.0, 49.9), (34.0, 50.9), (33.0, 52.2)])  # (Rylsk, Sudzha, Belgorod, Korocha and Valuyki)
MINSK1920 = P([(26.6, 55.7), (28.8, 55.45), (28.7, 54.9), (28.55, 54.25), (29.25, 53.15), (30.4, 52.35), (30.8, 51.95), (30.4, 51.2), (23.0, 51.2), (23.0, 54.5)])  # (west of the same front, in Belarus: the Berezina)
KYIV1920 = P([(26.0, 51.9), (30.55, 51.6), (30.6, 51.2), (30.5, 50.8), (30.75, 50.45), (30.6, 50.1), (30.1, 49.75), (29.5, 49.4), (28.9, 49.1), (28.7, 48.6), (28.3, 48.1), (26.0, 48.3)])  # (west of the front of May 1920)
JULY43 = P([(38.5, 46.9), (38.85, 47.3), (38.85, 47.8), (38.75, 48.15), (38.6, 48.6), (38.25, 48.92), (37.7, 49.0), (37.2, 49.2), (36.85, 49.5), (36.75, 49.85), (36.95, 50.1), (36.95, 50.4), (36.7, 50.75), (36.2, 50.95),
            (35.3, 50.95), (34.9, 51.05), (34.75, 51.35), (34.75, 51.7), (34.9, 52.0), (35.2, 52.3), (36.3, 52.5), (36.9, 53.3), (35.0, 54.2), (32.5, 54.8), (32.0, 56.0), (30.8, 56.4), (30.8, 57.3), (31.5, 57.95), (31.3, 58.6), (31.7, 59.3), (30.9, 59.65), (30.2, 59.75), (29.0, 59.95), (28.0, 60.3),
            (28.0, 72.0), (-12.0, 72.0), (-12.0, 34.0), (36.6, 34.0), (37.8, 45.2), (36.8, 46.2)])
MAY44 = P([(24.7, 51.95), (25.0, 51.5), (25.0, 51.0), (24.85, 50.7), (25.0, 50.4), (25.3, 50.1), (25.35, 49.7), (25.2, 49.2), (24.95, 48.9), (24.85, 48.6), (24.8, 48.2), (24.8, 47.75), (25.6, 47.5), (26.6, 47.4), (27.5, 47.25), (28.3, 47.3),
           (29.05, 47.35), (29.2, 47.1), (29.55, 46.85), (29.75, 46.6), (30.2, 46.35), (30.5, 46.05), (30.9, 45.0), (30.9, 34.0), (-12.0, 34.0), (-12.0, 72.0), (28.0, 72.0), (28.0, 60.3), (28.15, 59.4), (27.5, 59.0), (27.4, 58.4), (28.4, 57.9), (28.7, 57.2),
           (29.5, 56.6), (29.7, 56.0), (30.4, 55.5), (30.9, 55.0), (30.7, 54.4), (30.9, 53.6), (29.9, 52.6), (28.6, 52.0), (26.5, 52.1)])

# the districts Russia held (those of 2020), from the towns taken
LUHANSK = "Antratsyt, Dovzhansk, Sorokyne, Stanytsia-Luhanska, Lutuhyne, Perevalsk, Slovianoserbsk, Novoaidar, Svatove, Troitske, Starobilsk, Bilovodsk, Bilokurakyne, Novopskov, Markivka, Milove"
LUHANSK_LATE = "Kreminna, Popasna"  # (taken from April to July 2022)
DONETSK = "Manhush, Novoazovsk, Nikolske, Boikivske, Volnovakha, Starobesheve, Amvrosiivka, Shakhtarsk"
KHERSON_L = "Kalanchak, Skadovsk, Holo Prystan, Oleshky, Chaplynka, Kakhovka, Novotroitske, Henichesk, Ivanivka, Nyzhni Sirohozy, Hornostaivka, Velyka Lepetkya, Verkhniy Rohackyk"
KHERSON_R = "Bilozerka, Beryslav, Velyka Oleksandrivka, Novovorontsovka, Vysokopillia, Snihurivka"  # (west of the Dnieper: until 11 November 2022)
ZAPORIZHZHIA = "Kamianka Dniprovska, Velyka Bilozerka, Vesele, Melitopol, Yakymivka, Pryazovske, Vasylivka, Mykhailivka, Tokmak, Prymorsk, Chernihivka, Berdiansk, Bilmak, Rozivka, Polohy"
KHARKIV = "Kupiansk, Dvorichna, Velykyi Burluk, Vovchansk, Borova, Shevchenkove, Balakliia, Izium, Pechenihy, Chuhuiv, Derhachi"  # (until September 2022)
NORTH = ("Poliske, Ivankiv, Borodianka, Vyshhorod, Makariv, Ripky, Horodnia, Kulykivka, Snovsk, Borzna, Nosivka, Bobrovytsia, Kozelets, Bakhmach, Seredyna-Buda, Yampil, Krolevets, Konotop, Putyvl, Buryn, Bilopillia, "
         "Krasnopillia, Trostianets, Velyka Pysarivka, Nedryhailiv, Narodychi")  # (until the start of April 2022)
LATE2024 = "Bakhmut, Marinka, Yasynuvata"


@functools.cache
def lands():
    R = ussr.regions()
    r = lambda k: R[("UKR", k)]
    raions = lambda names: tlkit.districts("ua", "ADM2", names)
    D = ussr._disputes()
    ua = tlkit.country("UKR")
    of = lambda g: tlkit.polygonal(g.intersection(ua))
    out = {"ua": ua, **{k: of(r(k)) for k in ("crimea", "west39", "bukovina", "budjak", "ruthenia")}}
    volhynia = tlkit.union(tlkit.admin1("UKR", ["Volyn", "Rivne"]), raions("Kremenets, Shumsk, Lanivtsi").buffer(0.02))
    out["galicia"] = tlkit.polygonal(out["west39"].difference(volhynia))
    out["volhynia"] = tlkit.polygonal(out["west39"].intersection(volhynia))
    out["trans"] = tlkit.polygonal(tlkit.country("MDA").intersection(D["Transnistria"].buffer(0.01)))
    # what Russia held: 2014's line in the Donbas, then whole districts
    donbas = of(tlkit.union(D["Donetsk region (occupied part)"], D["Luhansk region (occupied part)"]))
    # (three of these names are found twice in Ukraine: Ivanivka, Yampil and Trostianets have namesakes near Odesa and Vinnytsia)
    away = tlkit.admin1("UKR", ["Odessa", "Vinnytsya"], grow=0.0)
    near = lambda names: tlkit.union(*[tlkit.polygonal(raions(n).difference(away)).buffer(0.03) for n in names])
    out["donbas"] = donbas
    base = tlkit.union(out["crimea"], donbas)
    autumn = tlkit.union(base, of(near([LUHANSK, LUHANSK_LATE, DONETSK, KHERSON_L, ZAPORIZHZHIA]).buffer(-0.028)))
    out["held22"] = tlkit.union(*[p for p in tlkit.union(base, of(near([LUHANSK, DONETSK, KHERSON_L, ZAPORIZHZHIA, KHERSON_R, KHARKIV, NORTH]).buffer(-0.028))).geoms if p.area > 0.01])  # (without scraps of the namesakes' edges)
    out["held22b"] = autumn
    out["held24"] = tlkit.union(autumn, of(near([LATE2024]).buffer(-0.028)))
    return out


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "aegean ionian saaremaa hiiumaa kurils", "germany": [("cp", 1917.8, 1918.87), ("ger", 1940, 1945.36)], "ussr": "su", "russia": "rus"}


@functools.cache
def pieces():
    L = lands()
    ua, west, gal, buk, bud, ruth, crimea, trans = (L[k] for k in ("ua", "west39", "galicia", "bukovina", "budjak", "ruthenia", "crimea", "trans"))
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    c = tlkit.country
    ru, by, md = c("RUS"), c("BLR"), c("MDA")
    # (the time machine's coast is coarser than the world map's: the outer Danube delta, and the strait at Kerch, go with the land beside them)
    delta, kerch = cut(tlkit.box(29.4, 45.2, 30.3, 45.95), c("ROU"), md, ua), cut(tlkit.box(36.1, 45.3, 36.56, 45.55), ru, ua)
    bud, crimea, ua = tlkit.union(bud, delta), tlkit.union(crimea, kerch), tlkit.union(ua, delta, kerch)
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    FIN, ROM, KUK = 1194, 799, 89
    thin = lambda g: tlkit.polygonal(g.buffer(-0.04).buffer(0.04).intersection(g))  # (without the slivers where two sources' borders differ)
    # 1917–1921
    rest = cut(ua, west, buk, bud, ruth, crimea)  # (what was always the republic's, and Soviet Ukraine's from the start)
    nine = tlkit.union(rest, L["volhynia"], trans, tlkit.polygonal(ru.intersection(STARODUB)))
    war17 = cut(tlkit.union(s(1917, 472), s(1917, KUK), gal, ruth, tlkit.polygonal(L["volhynia"].intersection(STOKHID)), tlkit.polygonal(buk.intersection(s(1912, KUK)))), cut(rest, STOKHID), cut(L["volhynia"], STOKHID))
    strips = tlkit.union(tlkit.polygonal(by.intersection(POLESIA)), tlkit.polygonal(ru.intersection(KURSK)))
    hetman = tlkit.union(nine, strips)
    kaz = tlkit.union(*[c(k) for k in "KAZ UZB TKM KGZ TJK".split()])
    lviv = tlkit.box(22.5, 49.65, 24.2, 49.97)  # (Lviv and its railway to Przemyśl: Polish from 21 November 1918)
    pol19, pol21 = interwar.poland(1919), interwar.poland(1921)
    pol19b = tlkit.union(pol19, west, interwar.riga(), interwar.vilnius())  # (August 1919)
    pol20 = tlkit.union(pol19b, tlkit.polygonal(by.intersection(MINSK1920)))  # (May 1920)
    rom = tlkit.union(s(1930, ROM), buk, bud, cut(md, trans))
    cs = tlkit.union(c("CZE"), c("SVK"), ruth)
    # the Soviet Union, from today's countries less what its neighbours held then (as in the Baltic states' story)
    baltic = tlkit.union(*[c(k) for k in ("EST", "LVA", "LTU")])
    all_su = tlkit.union(*[c(k) for k in USSR], baltic)
    kal = tlkit.admin1("RUS", ["Kaliningrad"])
    far = tlkit.union(tlkit.admin1("RUS", ["Tuva"]), tlkit.polygonal(ru.intersection(tlkit.union(tlkit.box(140, 45, 146, 50), tlkit.box(145, 43, 156.6, 51)))), ruth)
    russia = cut(tlkit.union(ru, by), far, kal)
    su = lambda *q: cut(all_su, ua, trans, far, kal, *q)
    su21, su23 = su(baltic, pol21, rom, s(1939, FIN)), su(baltic, interwar.poland(), rom, s(1939, FIN))
    uk23 = tlkit.union(rest, trans)
    sov40 = tlkit.union(rest, west, buk, bud)
    bial = tlkit.polygonal(s(1940, 1494).intersection(c("POL")))  # (Białystok's land, Soviet from 1939 to 1941: in Poland today)
    su40 = tlkit.union(su(s(1940, FIN)), md, bial)
    # the war
    fin, _, Z = ussr.zones()
    transn = tlkit.polygonal(ro.lands()["transnistria"].intersection(tlkit.union(ua, md)))
    gains = austriahungary.lands()["gains"]
    hun = cut(tlkit.union(c("HUN"), gains[40], gains[41], ruth), sov40, crimea)
    rom42 = cut(tlkit.union(s(1942, ROM), md), ua, hun)
    occ_r = tlkit.union(tlkit.polygonal(transn.intersection(ua)), buk, bud)
    home = interwar.germany39()

    def war(z, free):
        """The picture of the war with the land z in German and Romanian hands, and the part free of Ukraine in the Red Army's."""
        mine = cut(ua, free)
        or_ = cut(occ_r, free)
        ger = cut(tlkit.union(home, cut(tlkit.polygonal(z.intersection(tlkit.box(-12, 34, 60, 72))), tlkit.box(-12, 30, 11.6, 37.5))), ua, hun, rom42)
        return {"hun": hun, "occ_r": or_, "occ": cut(mine, or_, ruth), "sov": cut(ua, mine, crimea, ruth), "rom": tlkit.polygonal(rom42.intersection(tlkit.union(z, cut(rom42, md, ua)))), "ger": ger,
                "su": cut(tlkit.union(all_su, crimea), z, fin, far, kal, sov40, home)}

    # (what Germany held: tools/wartime.py; in May 1944 with all of France but Corsica; in July 1943 without Tunisia)
    n41, n43, n44 = wartime.nazi(1941), cut(wartime.nazi(1943), c("TUN")), tlkit.union(wartime.nazi(1944), cut(tlkit.polygonal(c("FRA").intersection(tlkit.box(-6, 41, 10, 52))), tlkit.box(8.3, 41.2, 9.8, 43.2)))
    behind = tlkit.union(*[c(k) for k in ("RUS", "BLR", "UKR", "LTU", "LVA", "EST", "POL")])
    wide = tlkit.union(n41, home)
    z41 = tlkit.union(n41, s(1942, ROM), occ_r)
    z43 = tlkit.union(tlkit.polygonal(tlkit.union(Z[1], wide, transn, occ_r, s(1943, ROM)).intersection(tlkit.union(behind, md)).intersection(JULY43)), cut(n43, behind), s(1943, ROM))
    z44 = tlkit.union(tlkit.polygonal(tlkit.union(wide, rom42, occ_r, ua).intersection(MAY44)), cut(n44, behind))
    after = cut(ua, crimea)
    east41 = tlkit.union(tlkit.polygonal(cut(ua, Z[0]).intersection(tlkit.box(36, 47, 41, 51))), tlkit.polygonal(ua.intersection(ussr.SEVASTOPOL)))  # (never the slivers where the sources' borders differ)
    su45 = tlkit.union(cut(all_su, after), crimea)
    with_don = tlkit.union(crimea, L["donbas"])
    return cells([
        (1917.88, {"cp": war17, "upr": nine, "rom": cut(c("ROU"), war17), "russia": cut(tlkit.union(s(1917, 1262), md), war17)}),
        (1918.33, {"hetman": hetman, "rom": tlkit.union(s(1930, ROM).intersection(c("ROU")).buffer(0), cut(md, trans), bud), "cp": thin(tlkit.union(s(1918, 472), s(1918, KUK), gal, buk, ruth, crimea)), "russia": russia}),
        (1918.95, {"pol": tlkit.union(tlkit.polygonal(gal.intersection(lviv)), cut(tlkit.polygonal(pol19.intersection(c("POL"))), tlkit.admin1("POL", ["Podlachian"]))), "west": gal, "upr": nine, "rom": rom, "cs": cs, "russia": cut(russia, pol19)}),
        (1919.55, {"pol": pol19b, "rom": rom, "cs": cs, "fought": tlkit.union(nine, crimea), "russia": russia}),
        (1920.32, {"pol": pol20, "rom": rom, "cs": cs, "upr": tlkit.polygonal(nine.intersection(KYIV1920)), "sov": tlkit.union(rest, trans), "russia": tlkit.union(russia, crimea)}),
        (1921.21, {"pol": tlkit.union(west, pol21), "rom": rom, "cs": cs, "sov": uk23, "russia": tlkit.union(su21, crimea)}),
        (1922.99, {"pol": tlkit.union(west, interwar.poland()), "rom": rom, "cs": cs, "sov": uk23, "su": tlkit.union(su23, crimea)}),
        (1940.6, {"sov": sov40, "hun": tlkit.union(c("HUN"), ruth), "su": tlkit.union(su40, crimea, trans), "ger": cut(wartime.nazi(1940), su40, sov40), "rom": c("ROU")}),
        (1941.92, war(z41, east41)),
        (1943.5, war(z43, cut(ua, JULY43))),
        (1944.36, war(z44, cut(ua, MAY44))),
        (1945.5, {"sov": after, "su": su45}),
        (1954.13, {"sov": ua, "su": cut(all_su, ua)}),
        (1991.65, {"ua": ua, "rus": ru}),
        (2014.21, {"held": crimea, "ua": ua, "rus": ru}),
        (2014.6, {"held": with_don, "ua": ua, "rus": ru}),
        (2022.15, {"held": tlkit.union(L["held22"], crimea), "ua": ua, "rus": ru}),
        (2022.86, {"held": tlkit.union(L["held22b"], crimea), "ua": ua, "rus": ru}),
        (2024.5, {"held": tlkit.union(L["held24"], crimea), "ua": ua, "rus": ru}),
    ], HOLDERS, tol=0.02, tiny=0.05)


V = tlkit.view
V_UA = V(21.5, 43.8, 40.6, 52.9)
V_WEST = V(21.8, 46.6, 33.0, 52.4)
V_WIDE = V(16.0, 42.0, 48.0, 57.0)
V_EAST = V(30.0, 43.9, 40.6, 51.2)
KYIV, KHARKIV_C, LVIV, ODESA = (30.52, 50.45), (36.23, 49.99), (24.03, 49.84), (30.73, 46.48)
ARROW = "#ff6a5c"
ROUTES = {
    "north": route([(30.2, 52.0), (30.0, 51.2), (30.25, 50.65)], [(2022.16, 1), (2022.22, 2)], ARROW, "Russia's attacks of February 2022", kind="arrow", slim=True, sea=False),
    "sumy": route([(34.6, 51.75), (33.4, 51.2), (31.6, 50.75)], [(2022.16, 1), (2022.22, 2)], ARROW, kind="arrow", slim=True, sea=False),
    "kharkiv": route([(37.6, 50.6), (37.2, 50.0), (37.2, 49.35)], [(2022.16, 1), (2022.22, 2)], ARROW, kind="arrow", slim=True, sea=False),
    "kherson": route([(34.0, 45.4), (33.5, 46.3), (32.4, 46.85)], [(2022.16, 1), (2022.22, 2)], ARROW, kind="arrow", slim=True, sea=False),
    "azov": route([(34.5, 45.5), (35.2, 46.7), (37.2, 47.15)], [(2022.16, 1), (2022.22, 2)], ARROW, kind="arrow", slim=True, sea=False),
}
STOPS = [
    stop(1917.89, "In 1917 the tsar falls and the Bolsheviks seize power in Russia. In Kyiv, on 20 November, a council, the Rada, proclaims a Ukrainian People's Republic.", V(16.0, 42.0, 48.0, 60.8),
         [("star", *KYIV, "Kyiv"), ("capital", 30.32, 59.93, "Petrograd")]),
    stop(1918.34, "In February 1918 the Bolsheviks take Kyiv. Germany and Austria-Hungary drive them out, in return for grain. In April they back a general as ruler: the hetman.", V_UA,
         [("capital", *KYIV, "Kyiv"), ("treaty", 23.69, 52.1, "Brest-Litovsk")]),
    stop(1918.97, "Germany loses the war, and in December the hetman falls. The republic returns. In the west a second one fights Poland for Lviv. In January the two unite.", V_UA,
         [("capital", *KYIV, "Kyiv"), ("battle", *LVIV, "Lviv")]),
    stop(1919.6, "In 1919 five armies fight over Ukraine: Reds, Whites, republicans, anarchists and Poles. In pogroms, soldiers of all sides murder 35,000 to 250,000 Jews.", V_UA,
         [("battle", *KYIV, "Kyiv"), ("label", 36.25, 47.66, "Huliaipole, Makhno's base")]),
    stop(1920.36, "The republic's leader, Symon Petliura, gives up Lviv to win Poland's help. Together they take Kyiv in May 1920. The Red Army has it back within weeks.", V_UA,
         [("battle", *KYIV, "Kyiv"), ("treaty", 21.01, 52.23, "Warsaw")]),
    stop(1921.23, "In 1921, at Riga, Poland and the Soviets divide Ukraine. Romania and Czechoslovakia hold parts too. The republic's leaders go into exile.", V_WIDE,
         [("treaty", 24.11, 56.95, "Riga"), ("capital", *KHARKIV_C, "Kharkiv")]),
    stop(1923.0, "On 30 December 1922 Soviet Ukraine is one of the four founders of the Soviet Union. In the 1920s Ukrainian schools, books and theatre flourish.", V_WIDE,
         [("capital", *KHARKIV_C, "Kharkiv"), ("capital", 37.62, 55.75, "Moscow")]),
    stop(1933.3, "In 1932 and 1933 Stalin's officials seize the farms' grain. 3.5 to 5 million Ukrainians starve: the Holodomor. Over 30 countries call it genocide; historians differ.", V_UA,
         [("capital", *KHARKIV_C, "Kharkiv"), ("city", *KYIV, "Kyiv")]),
    stop(1940.62, "In September 1939 Hitler and Stalin divide Poland, and Lviv and the west join Soviet Ukraine. In 1940 it gets land from Romania too.", V_UA,
         [("city", *LVIV, "Lviv"), ("capital", *KYIV, "Kyiv"), ("city", 25.94, 48.29, "Chernivtsi")]),
    stop(1941.93, "In 1941 Germany and its allies invade. At Babyn Yar in Kyiv, on 29 and 30 September, they shoot 33,771 Jews. In all, about 1.5 million Jews are murdered in Ukraine.", V_UA,
         [("city", 30.45, 50.47, "Babyn Yar"), ("city", *KHARKIV_C, "Kharkiv")]),
    stop(1943.55, "In Volhynia and Galicia, from 1943, Ukrainian nationalist fighters kill up to 100,000 Poles, to clear the land of them. Polish fighters kill thousands of Ukrainians in return.", V_WEST,
         [("city", 25.34, 50.75, "Lutsk"), ("city", *LVIV, "Lviv")]),
    stop(1944.39, "In May 1944 the Red Army retakes Crimea. Stalin calls all Crimean Tatars traitors, and sends over 190,000 to Central Asia. Tens of thousands die.", V_UA,
         [("city", 33.86, 44.75, "Bakhchysarai"), ("capital", *KYIV, "Kyiv")]),
    stop(1945.7, "By 1945 Ukraine lies in ruins, with millions dead. It gains Subcarpathia from Czechoslovakia, and a seat of its own at the new United Nations.", V_UA,
         [("capital", *KYIV, "Kyiv"), ("label", 23.2, 48.4, "Subcarpathia")]),
    stop(1954.15, "In February 1954 Moscow moves Crimea from Russia to Ukraine, 300 years after a treaty in which Cossacks swore loyalty to the tsar.", V_UA,
         [("star", 34.1, 44.95, "Crimea"), ("treaty", 31.45, 50.07, "Pereiaslav")]),
    stop(1986.33, "On 26 April 1986 a reactor explodes at Chernobyl. Its fallout drifts over Europe. About 117,000 people have to leave their homes.", V_WIDE,
         [("radiation", 30.1, 51.39, "Chernobyl"), ("capital", *KYIV, "Kyiv")]),
    stop(1991.93, "On 1 December 1991, 92% vote for independence, with a majority in every region, Crimea too. By the end of the month the Soviet Union is gone.", V_UA,
         [("star", *KYIV, "Kyiv")]),
    stop(1994.93, "Ukraine has the world's third-largest store of nuclear weapons. It gives them up, and in return Russia, the USA and Britain promise to respect its borders.", V_WIDE,
         [("treaty", 19.04, 47.5, "Budapest"), ("capital", *KYIV, "Kyiv")]),
    stop(2014.14, "In 2004 crowds in Kyiv overturn a rigged election. In 2014 they drive out a president who had turned from Europe to Russia. About 120 people are killed.", V_UA,
         [("star", *KYIV, "Kyiv")]),
    stop(2014.72, "In 2014 Russian troops seize Crimea, and Russia annexes it, after a vote most countries reject. Fighters it backs take part of the Donbas. The war there kills over 14,000.", V_EAST,
         [("battle", 34.1, 44.95, "Simferopol"), ("battle", 37.8, 48.0, "Donetsk"), ("battle", 39.31, 48.57, "Luhansk")]),
    stop(2022.22, "On 24 February 2022 Russia invades from the north, east and south. By March it holds a quarter of Ukraine, but it can't take Kyiv. Millions of people flee.", V_UA,
         [("battle", *KYIV, "Kyiv"), ("battle", *KHARKIV_C, "Kharkiv"), ("battle", 37.54, 47.1, "Mariupol")]),
    stop(2022.9, "In 2022 Ukraine wins back land round Kyiv, Kharkiv and Kherson. Russia says it has annexed four regions. At the United Nations 143 countries reject that.", V_UA,
         [("city", *KYIV, "Kyiv"), ("battle", 37.62, 49.71, "Kupiansk"), ("battle", 32.62, 46.64, "Kherson")]),
    stop(2024.95, "At the end of 2024 Russia holds almost a fifth of Ukraine. This is Europe's deadliest war since 1945, and it hasn't ended.", V_UA,
         [("capital", *KYIV, "Kyiv"), ("battle", 38.0, 48.6, "Bakhmut"), ("battle", 37.18, 48.28, "Pokrovsk")]),
]
