"""How Serbia's borders changed (Timelines.md priority 3, kind B): like Russia's timeline, on Serbia's own map: the two uprisings
against Ottoman rule (1804–1813, 1815); the principality in the old Pashalik of Belgrade, and the six districts returned in 1833; Niš, Pirot and
Vranje (1878); the Balkan Wars (the Sandžak, Kosovo and Macedonia, 1912–1913); Vojvodina and Yugoslavia (1918), and the land round Tsaribrod and
Bosilegrad (1919); Macedonia a republic of its own (1945); independent again (2006); Kosovo (1999, 2008).

Colours: Serbia's own land in the map's history colour; while it was in Yugoslavia (1918–2006), in a second one. Kosovo from 2008 is
hatched as claimed land, as the app's rules for disputes ask: its card gives both sides.

Shapes: Serbia's own map cut along today's municipalities (geoBoundaries), the Danube and the Sava (Natural Earth's rivers: Austria's border until
1918), and the map's North Macedonia and Kosovo. By hand: Kosovo's west (Peja and Gjakova), which Montenegro held in 1912–1915. The six districts are named in the Serbian Wikipedia's
"Кнежевина Србија" (Krajina, Crna Reka, Paraćin, Kruševac, Stari Vlah, Jadar and Rađevina); their edges here follow today's municipalities, roughly. Not drawn: the
army's advance into Albania (1912–1913) and Hungary (1918–1921), Montenegro (joined to Serbia for five days in 1918), the occupations of 1915–1918 and
1941–1944, when Serbia was divided among its occupiers (captions only).

Facts from English Wikipedia, in my own words: "First Serbian Uprising" (14 February 1804 – 7 October 1813), "Karađorđe", "Second Serbian Uprising"
(1815–1817), "Miloš Obrenović", "Principality of Serbia" (1830, 1831–1833, 1867), "Serbian–Ottoman Wars (1876–1878)", "Milan I of Serbia" (king
in 1882), "Kingdom of Serbia" (1912–1918), "Metohija", "Preševo Valley", "Serbian campaign", "Creation of Yugoslavia" (1 December 1918), "Western Outlands",
"Territory of the Military Commander in Serbia", "The Holocaust in German-occupied Serbia", "Kragujevac massacre", "Socialist Republic of Serbia",
"Serbia and Montenegro", "2008 Kosovo declaration of independence" and "International recognition of Kosovo" (110 of 193 UN members, December 2025), all read 2026-12-26.
"""
import functools

import shapely

import tlkit

TITLE = "How Serbia's borders changed"
KIND = "land"
MAP = "rs"
GROUP = "country"
SUBJECTS = ["SRB"]
MIN, MAX = 1804, 2024
INTRO = "Drag back through Serbia's history"
WHO, WHOSE = "Serbia", "Serbia's"
NOTE = "Approximate: drawn along today's municipalities. Until 1878 Serbia was under the Ottoman sultan."
SPEED = 1100
TWO_LINE = True
BOX = ((18.4, 40.7), (23.4, 46.3))
CREDIT = "Borders: the map's own, Natural Earth and geoBoundaries; some by hand; approximate."
HOLDERS = {}
TINTS = {"yu": ("In Yugoslavia", "#8a5cc7")}

M = lambda names: [n if n in ("Belgrade",) or n.endswith((" City", "*")) else n + " Municipality" for n in names.split(", ")]
SIX = M("Negotin, Kladovo, Majdanpek, Bor, Zajecar City, Boljevac, Knjazevac, Sokobanja, Svrljig, Aleksinac, Razanj, Paracin, Krusevac City, Cicevac, Aleksandrovac, "
        "Brus, Ivanjica, Raska, Loznica City, Krupanj, Mali Zvornik")
SOUTH = M("Nis City, Merosina, Doljevac, Gadzin Han, Bela Palanka, Pirot, Babusnica, Leskovac City, Vlasotince, Crna Trava, Bojnik, Lebane, Medvedja, Prokuplje, "
          "Kursumlija, Zitoradja, Blace, Vranje City, Vladicin Han, Surdulica, Trgoviste")
SANDZAK = M("Novi Pazar City, Tutin, Sjenica, Nova Varos, Prijepolje, Priboj")
PRESEVO = M("Bujanovac, Presevo")
OUTLANDS = M("Dimitrovgrad, Bosilegrad")
STRUMICA = "Strumitsa, Novo Selo, Bosilovo, Vasilevo"
# Kosovo's west (Peja, Istog, Klina, Deçan and Gjakova), Montenegro's in 1912–1915
WEST_KOSOVO = shapely.Polygon([(19.9, 42.5), (19.9, 42.9), (20.4, 42.97), (20.58, 42.86), (20.66, 42.68), (20.62, 42.52), (20.52, 42.4), (20.45, 42.28), (20.3, 42.2), (19.9, 42.3)])


@functools.cache
def _parts():
    return tlkit.map_parts("rs")


@functools.cache
def lands():
    P = _parts()
    own = tlkit.union(*[v for k, v in P.items() if k.startswith("RS-")])
    S = lambda names: tlkit.districts("rs", "ADM2", names)
    # Austria-Hungary's until 1918: Vojvodina's seven districts, and Belgrade north of the Sava and the Danube (Zemun and New Belgrade)
    sava = tlkit.river10("Sava", 18.6, 44.4, 20.6, 45.3)
    danube = [p for p in tlkit.river10("Danube", 20.3, 44.2, 22.8, 45.4) if p[0] > sava[-1][0]]
    north = shapely.Polygon([(18.6, 44.86), *sava, *danube, (22.8, 44.7), (22.8, 46.6), (18.6, 46.6)]).buffer(0)
    voj = tlkit.union(*[P[f"RS-0{i}"] for i in range(1, 8)], P["RS-00"].intersection(north))
    rest = own.difference(voj)
    named = SIX + SOUTH + SANDZAK + PRESEVO + OUTLANDS
    groups = {"six": S(SIX), "south": S(SOUTH), "sandzak": S(SANDZAK), "presevo": S(PRESEVO), "outlands": S(OUTLANDS),
              "belgrade": S([n for n in tlkit.units("rs", "ADM2") if n not in named])}
    out = tlkit.split(rest, groups, reach=0.1)
    out.pop(None)
    out["vojvodina"] = voj
    out = dict(zip(out, [tlkit.polygonal(g) for g in shapely.coverage_simplify([tlkit.polygonal(g) for g in out.values()], 0.004)]))  # (shared borders stay shared: no seams)
    mk = tlkit.split(P["T-MKD"], {"strumica": tlkit.districts("mk", "ADM2", STRUMICA),
                                  "macedonia": tlkit.districts("mk", "ADM2", [n for n in tlkit.units("mk", "ADM2") if n not in STRUMICA.split(", ")])}, reach=0.1)
    out["macedonia"], out["strumica"] = mk["macedonia"], mk["strumica"]
    out["wkosovo"] = P["T-KOS"].intersection(WEST_KOSOVO)
    out["ekosovo"] = P["T-KOS"].difference(WEST_KOSOVO)
    out["kosovo"] = P["T-KOS"]
    return {k: tlkit.polygonal(g) for k, g in out.items()}


BASE = ("belgrade", "six", "south", "sandzak", "presevo", "outlands", "vojvodina")
YU = {"as": "In Yugoslavia", "as_from": 1918, "tint": "yu"}
OTT12 = "the Ottoman Empire, in the First Balkan War (1912)"


def pieces():
    L = lands()

    def P(pid, name, held, fr, **k):
        base = {"base": 1} if pid in BASE else {}
        return tlkit.piece(pid, name, L[pid], held, clip=False, tol=0 if base else 0.006, **base, **{"from": fr, **YU, "as_to": 2006, **k})

    return [
        P("belgrade", "The Pashalik of Belgrade", [(MIN, 1813), (1815, None)],
          "the Ottoman Empire, in two uprisings: the first was crushed in 1813, the second (1815) won self-rule under the sultan, which he confirmed in 1830"),
        P("six", "The six districts: Krajina, Crna Reka, Paraćin, Kruševac, Stari Vlah and Jadar", [(1807, 1813), (1833, None)],
          "the Ottoman Empire: held in the First Uprising, lost in 1813, and returned by the sultan in 1833"),
        P("south", "Niš, Pirot, Leskovac and Vranje", [(1878, None)], "the Ottoman Empire, in the wars of 1876–1878, by the Treaty of Berlin"),
        P("sandzak", "The Sandžak: Novi Pazar and Prijepolje", [(1912, None)], OTT12 + ", which Serbia shared out with Montenegro"),
        P("presevo", "Bujanovac and Preševo", [(1912, None)], OTT12),
        P("vojvodina", "Vojvodina: Bačka, the Banat and Syrmia", [(1918, None)], "Hungary, in Austria-Hungary: its Slavs' assemblies voted in November 1918 to join Serbia, and the Treaty of Trianon confirmed it in 1920"),
        P("outlands", "Dimitrovgrad (Tsaribrod) and Bosilegrad", [(1919, None)], "Bulgaria, by the Treaty of Neuilly (1919)"),
        P("macedonia", "Vardar Macedonia: Skopje, Bitola and Ohrid", [(1912, 1945)], OTT12 + "; kept by the Treaty of Bucharest (1913), and a republic of its own in Yugoslavia from 1945", as_to=1945),
        P("strumica", "Strumica", [(1919, 1945)], "Bulgaria, by the Treaty of Neuilly (1919); part of the Republic of Macedonia from 1945", as_to=1945),
        # (gone: after 2008 the hatched piece below shows it instead)
        P("ekosovo", "Eastern Kosovo, with Prizren", [(1912, 2008)], OTT12 + ". The United Nations has run it since 1999", gone=1),
        P("wkosovo", "Western Kosovo: Peja and Gjakova", [(1918, 2008)], "Montenegro, which took it from the Ottoman Empire in 1912 and joined Serbia in November 1918. The United Nations has run it since 1999", gone=1),
        tlkit.piece("kosovo", "Kosovo", L["kosovo"], [(2008, None)], clip=False, tol=0.006, **{"as": "Claimed by Serbia", "from":
                    "Kosovo declared independence on 17 February 2008. Serbia says that it is still part of Serbia. About half of the United Nations' members recognise it as a country, and others don't"}),
    ]


def today():
    """Today's border of Serbia (the map's own outline, without Kosovo), drawn dashed to compare with."""
    return tlkit.outline(tlkit.union(*[v for k, v in _parts().items() if k.startswith("RS-")]), 0.02, 0.008)


F = lambda *fl: {"f": [list(x) for x in fl]}
STOPS = [
    (1804, "Serbs rise up against the janissaries who rule them; Karađorđe leads"),
    (1807, "The rebels hold Belgrade, and now fight for independence"),
    (1813, "The Ottomans take it all back"),
    (1815, "A second uprising, under Miloš Obrenović, wins self-rule under the sultan"),
    (1833, "The sultan gives back six districts, lost in 1813"),
    (1867, "The last Ottoman soldiers leave Belgrade"),
    (1878, "Independent, after two wars, with Niš, Pirot and Vranje"),
    (1882, "Serbia becomes a kingdom", F(("rs-civil", "Serbia's red, blue and white tricolour"))),
    (1912, "First Balkan War: Serbia takes Kosovo, Skopje and much of the Sandžak"),
    (1913, "It beats Bulgaria, once its ally, and keeps Macedonia"),
    (1914, "Austria-Hungary attacks: the First World War begins"),
    (1915, "Overrun by three armies; the survivors retreat over Albania's mountains"),
    (1918, "Vojvodina joins, and Serbia becomes part of the new Yugoslavia", F(("yu-1918", "the Kingdom of Serbs, Croats and Slovenes, 1918–1941"))),
    (1941, "Germany occupies Serbia; most of its Jews, and thousands of hostages, are killed"),
    (1945, "A republic in Tito's Yugoslavia; Macedonia becomes another", F(("yu-1946", "Yugoslavia, 1946–1992"))),
    (1992, "Yugoslavia breaks up; only Montenegro stays with Serbia"),
    (1999, "NATO bombs Yugoslavia over Kosovo; the UN takes over there"),
    (2006, "Montenegro leaves: Serbia is a country of its own again", F(("rs", "Serbia, since 2004"))),
    (2008, "Kosovo declares independence; Serbia doesn't accept it"),
]
