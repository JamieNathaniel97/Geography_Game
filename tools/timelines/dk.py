"""How Denmark's borders changed (Timelines.md priority 3, kind B): like Russia's timeline, on Denmark's own map, the land
Denmark and its king held from 1640: Norway, Iceland and the Faroe Islands with it; Gotland, Ösel, Halland, Jämtland and
Härjedalen lost to Sweden (1645); Skåne, Blekinge and Bohuslän (1658), with Bornholm and Trøndelag for two years; the
Duke of Gottorp's share of Schleswig taken (1720), and Oldenburg swapped for his share of Holstein (1773); Norway lost
(1814) and Lauenburg gained (1815); Schleswig, Holstein and Lauenburg lost (1864); North Schleswig back (1920); Iceland a
kingdom (1918), then a republic (1944).

Colours: Denmark's own land in the map's history colour; the lands that weren't part of Denmark but had the same king
(Norway, its islands in the Atlantic, the duchies) in a second one (TINTS).

Shapes: Denmark's own map, and the grey land round it (WIDE in tools/dk_facts.py: as far as Iceland and Norway's North Cape),
cut along today's districts: Sweden's municipalities (Skåne, Blekinge, Halland, Gotland; Jämtland with Härjedalen, Särna and
Idre; Bohuslän), Norway's (Trøndelag with Nordmøre and Romsdal, which were lost with it) and Denmark's (North Schleswig:
Haderslev, Aabenraa, Sønderborg and Tønder). By hand: the 1864 border north of those four (south of Ribe, along the Kongeå
and past Christiansfeld), the Eider between Schleswig and Holstein, Lauenburg, Lübeck (a free city, left out) and Oldenburg
with Delmenhorst. Not drawn: the Danish enclaves in Schleswig before 1864, Heligoland (Danish 1714–1807, a caption),
Swedish Pomerania (owed to Denmark in 1814, and swapped for Lauenburg before it was handed over), and the colonies in the
Caribbean, Africa and India. Only a corner of Greenland is on the map. In 1640 the dukes of Gottorp ruled part of both
duchies: they're drawn whole. Bornholm is the map's inset.

Facts from English Wikipedia, in my own words: "Denmark–Norway", "Second Treaty of Brömsebro (1645)", "Treaty of Roskilde",
"Treaty of Copenhagen (1660)", "Treaty of Frederiksborg", "Duchy of Schleswig", "Duchy of Holstein", "History of Denmark"
(1773), "Treaty of Kiel", "Saxe-Lauenburg", "Heligoland", "First Schleswig War", "Second Schleswig War", "Treaty of Vienna
(1864)", "1920 Schleswig plebiscites", "Danish–Icelandic Act of Union", "Kingdom of Iceland", "Danish colonial empire",
"County of Oldenburg", "Saaremaa" and "Hans Island", all read 2026-12-26.
"""
import functools

import shapely
from shapely.geometry import box

import tlkit

TITLE = "How Denmark's borders changed"
KIND = "land"
MAP = "dk"
GROUP = "country"
SUBJECTS = ["DNK"]
MIN, MAX = 1640, 2024
INTRO = "Drag back through Denmark's history"
WHO, WHOSE = "Denmark", "Denmark's"
NOTE = "Approximate: drawn along today's districts. Most of Greenland and the colonies overseas aren't shown."
SPEED = 1100
TWO_LINE = True
BOX = ((-24.6, 53.0), (31.2, 71.4))  # (Iceland to the North Cape)
CREDIT = "Borders: the map's own, Natural Earth and geoBoundaries; some by hand; approximate. Flags: Wikimedia Commons."
HOLDERS = {}
TINTS = {"king": ("Also ruled by its king", "#8a5cc7")}


@functools.cache
def _parts():
    return tlkit.map_parts("dk")


SKANE = ("Bjuv, Bromölla, Burlöv, Båstad, Eslöv, Helsingborg, Hässleholm, Höganäs, Hörby, Höör, Klippan, Kristianstad, Kävlinge, Landskrona, Lomma, "
         "Lund, Malmö, Osby, Perstorp, Simrishamn, Sjöbo, Skurup, Staffanstorp, Svalöv, Svedala, Tomelilla, Trelleborg, Vellinge, Ystad, Åstorp, "
         "Ängelholm, Örkelljunga, Östra Göinge")
BLEKINGE = "Karlshamn, Karlskrona, Olofström, Ronneby, Sölvesborg"
HALLAND = "Falkenberg, Halmstad, Hylte, Kungsbacka, Laholm, Varberg"
BOHUSLAN = "Kungälv, Lysekil, Munkedal, Orust, Sotenäs, Stenungsund, Strömstad, Tanum, Tjörn, Uddevalla, Öckerö"
JAMTLAND = "Berg, Bräcke, Härjedalen, Krokom, Ragunda, Strömsund, Åre, Östersund"
SARNA = shapely.Polygon([(11.9, 62.5), (14.0, 62.5), (13.86, 62.1), (13.78, 61.86), (13.64, 61.7), (13.46, 61.6), (13.24, 61.54), (13.0, 61.47), (12.74, 61.43), (12.4, 61.46), (11.9, 61.5)])  # (Särna and Idre: the north of Älvdalen)
TRONDELAG = ("Flatanger, Frosta, Frøya, Grong, Heim, Hitra, Holtålen, Høylandet, Inderøy, Indre Fosen, Leka, Levanger, Lierne, Malvik, Melhus, Meråker, "
             "Midtre Gauldal, Namsos – Nåavmesjenjaelmie, Namsskogan, Nærøysund, Oppdal, Orkland, Osen, Overhalla, Raarvihke – Røyrvik, Rennebu, Rindal, "
             "Røros, Selbu, Skaun, Snåase – Snåsa, Steinkjer, Stjørdal, Trondheim, Tydal, Verdal, Ørland, Åfjord, "
             "Aure, Averøy, Gjemnes, Kristiansund, Smøla, Sunndal, Surnadal, Tingvoll, "  # (Nordmøre)
             "Aukra, Hustadvika, Molde, Rauma, Vestnes")  # (Romsdal)
# the border of 1864–1920: from the North Sea south of Ribe up to the Kongeå, along it to Vamdrup, and past Christiansfeld to Hejlsminde
NORTH_SCHLESWIG = shapely.Polygon([
    (8.2, 55.225), (8.56, 55.215), (8.69, 55.262), (8.82, 55.285), (8.90, 55.345), (8.93, 55.415), (9.02, 55.445), (9.14, 55.432), (9.26, 55.425),
    (9.33, 55.405), (9.42, 55.385), (9.52, 55.385), (9.60, 55.362), (9.68, 55.33), (9.745, 55.27), (9.79, 55.20), (9.95, 55.10), (10.13, 55.08), (10.13, 54.80),
    (9.75, 54.70), (8.2, 54.70)])
# the Eider and the old canal to Kiel: Schleswig to the north (with the island of Fehmarn), Holstein to the south
EIDER = [(8.3, 54.24), (8.72, 54.26), (8.93, 54.30), (9.08, 54.365), (9.2, 54.345), (9.3, 54.285), (9.44, 54.25), (9.56, 54.275), (9.66, 54.30), (9.8, 54.36), (9.95, 54.365),
         (10.15, 54.372), (10.3, 54.55)]
SCHLESWIG = tlkit.union(shapely.Polygon(EIDER + [(10.3, 55.0), (8.0, 55.2), (8.0, 54.24)]), box(10.95, 54.38, 11.4, 54.6))
LAUENBURG = shapely.Polygon([(10.2, 53.2), (10.25, 53.5), (10.36, 53.56), (10.43, 53.62), (10.43, 53.72), (10.55, 53.77), (10.68, 53.8), (10.78, 53.83), (11.2, 53.83), (11.2, 53.2)])
LUBECK = shapely.Polygon([(10.6, 53.8), (10.68, 53.8), (10.78, 53.83), (11.0, 53.88), (11.0, 53.99), (10.83, 53.98), (10.75, 53.93), (10.62, 53.9)])
OLDENBURG = shapely.Polygon([(7.75, 53.05), (7.78, 53.25), (7.98, 53.36), (8.12, 53.38), (8.25, 53.45), (8.2, 53.65), (8.5, 53.65), (8.52, 53.3), (8.5, 53.17), (8.66, 53.08), (8.66, 52.99),
                             (8.4, 52.92), (8.05, 52.98), (7.9, 53.0)])
BORNHOLM_INSET = box(11.2, 56.75, 11.95, 57.3)  # (the map draws Bornholm as an inset in the Kattegat)
AERO = box(10.14, 54.8, 10.58, 55.0)


@functools.cache
def lands():
    P = _parts()
    own = tlkit.union(*[v for k, v in P.items() if k.startswith("DK-")])
    bornholm = P["DK-84"].intersection(BORNHOLM_INSET)
    schleswig = tlkit.union(tlkit.districts("dk", "ADM2", "Haderslev, Aabenraa, Sønderborg, Tønder").buffer(0.004), NORTH_SCHLESWIG)
    aero = P["DK-83"].intersection(AERO)
    south = P["DK-83"].difference(aero)
    out = {"bornholm": bornholm, "aero": aero, "nschleswig": south.intersection(schleswig),
           "kingdom": own.difference(bornholm).difference(aero).difference(south.intersection(schleswig))}
    simple = shapely.coverage_simplify([tlkit.polygonal(g) for g in out.values()], 0.004)  # (shared borders stay shared: no seams)
    out = dict(zip(out, simple))
    swe = tlkit.split(P["T-SWE"], {
        "skane": tlkit.districts("se", "ADM2", SKANE + ", " + BLEKINGE), "halland": tlkit.districts("se", "ADM2", HALLAND), "gotland": tlkit.districts("se", "ADM2", "Gotland"),
        "bohuslan": tlkit.districts("se", "ADM2", BOHUSLAN),
        "jamtland": tlkit.union(tlkit.districts("se", "ADM2", JAMTLAND), tlkit.filled(tlkit.districts("se", "ADM2", "Älvdalen")).intersection(SARNA)),
        "sweden": tlkit.districts("se", "ADM2", [n for n in tlkit.units("se", "ADM2") if n not in ", ".join((SKANE, BLEKINGE, HALLAND, BOHUSLAN, JAMTLAND, "Gotland")).split(", ")])})
    out.update({k: swe[k] for k in ("skane", "halland", "gotland", "bohuslan", "jamtland")})
    trond = tlkit.districts("no", "ADM2", TRONDELAG)
    nor = tlkit.split(P["T-NOR"], {"trondelag": trond, "norway": tlkit.districts("no", "ADM2", [n for n in tlkit.units("no", "ADM2") if n not in TRONDELAG.split(", ")])})
    out["trondelag"], out["norway"] = nor["trondelag"], tlkit.union(nor["norway"], nor[None]).intersection(box(4, 57, 32, 72))  # (not Jan Mayen, Norway's since 1922)
    de, sh = P["T-DEU"], tlkit.admin1("DEU", ["Schleswig-Holstein"])
    sh = de.intersection(tlkit.union(sh, box(8.2, 54.2, 9.0, 55.1)))
    out["schleswig"] = sh.intersection(SCHLESWIG)
    out["lauenburg"] = sh.intersection(LAUENBURG).difference(LUBECK)
    out["holstein"] = sh.difference(tlkit.union(SCHLESWIG, LAUENBURG, LUBECK))
    out["oldenburg"] = de.intersection(OLDENBURG)
    out["osel"] = P["T-EST"].intersection(box(21.6, 57.85, 23.45, 58.7))
    out["iceland"], out["faroes"], out["greenland"] = P["T-ISL"], P["T-FRO"], P["T-GRL"]
    return {k: tlkit.polygonal(g) for k, g in out.items()}


BROMSEBRO = "ceded to Sweden by the Treaty of Brömsebro (1645)"
ROSKILDE = "ceded to Sweden by the Treaty of Roskilde (1658)"
UNION = "In union with Denmark"


def pieces():
    L = lands()

    def P(pid, name, held, fr, **k):
        base = {"base": 1} if pid in ("kingdom", "bornholm", "aero", "nschleswig") else {}
        return tlkit.piece(pid, name, L[pid], held, clip=False, tol=0 if base else 0.004, **base, **{"from": fr}, **k)

    king = lambda what, **k: {"as": what, "tint": "king", **k}
    return [
        P("kingdom", "The old Kingdom of Denmark", [(MIN, None)], "the old kingdom, united in the 900s"),
        P("nschleswig", "North Schleswig (Sønderjylland)", [(MIN, 1864), (1920, None)],
          "the Duchy of Schleswig, held by Denmark's king and (until 1720) the Duke of Gottorp; lost to Prussia and Austria in 1864, it voted in 1920 to return",
          **king("A duchy under Denmark's king", as_to=1920)),
        P("aero", "Ærø", [(MIN, None)], "the Duchy of Schleswig: the one part of it that Denmark kept in 1864", **king("Part of the Duchy of Schleswig", as_to=1864)),
        P("bornholm", "Bornholm", [(MIN, 1658), (1660, None)], "the old kingdom; ceded to Sweden in 1658, it rose up and drove the Swedes out, and stayed Danish by the 1660 treaty"),
        P("skane", "Skåne and Blekinge", [(MIN, 1658)], "the old kingdom; " + ROSKILDE),
        P("halland", "Halland", [(MIN, 1645)], "the old kingdom; given to Sweden for 30 years by the Treaty of Brömsebro (1645), and for good by the Treaty of Roskilde (1658)"),
        P("gotland", "Gotland", [(MIN, 1645)], "the old kingdom; " + BROMSEBRO),
        P("osel", "Ösel (Saaremaa)", [(MIN, 1645)], "the Bishopric of Ösel–Wiek, whose bishop sold it to Denmark's king in 1559; " + BROMSEBRO),
        P("norway", "Norway", [(MIN, 1814)], "a kingdom of its own, which had shared Denmark's king since 1380; ceded to Sweden's king by the Treaty of Kiel (1814)", **king(UNION)),
        P("trondelag", "Trøndelag, Nordmøre and Romsdal", [(MIN, 1658), (1660, 1814)],
          "Norway; ceded to Sweden by the Treaty of Roskilde (1658) and returned by the Treaty of Copenhagen (1660)", **king(UNION)),
        P("jamtland", "Jämtland and Härjedalen", [(MIN, 1645)], "Norway; " + BROMSEBRO, **king(UNION)),
        P("bohuslan", "Bohuslän", [(MIN, 1658)], "Norway; " + ROSKILDE, **king(UNION)),
        P("iceland", "Iceland", [(MIN, 1944)],
          "Norway's kings; Denmark kept it when it lost Norway in 1814. From 1918 it was a kingdom of its own under Denmark's king, and in 1944 it became a republic", **king("Ruled by Denmark's king")),
        P("faroes", "The Faroe Islands", [(MIN, None)], "Norway's kings; Denmark kept them when it lost Norway in 1814. They have run their own affairs since 1948", **king("Ruled with Denmark")),
        P("greenland", "Greenland", [(1721, None)],
          "its Inuit people; Hans Egede's mission of 1721 made it a colony of Denmark–Norway, and in 1953 it became part of the Kingdom of Denmark, with home rule since 1979",
          **king("A Danish colony", as_to=1953)),
        P("schleswig", "South Schleswig", [(MIN, 1864)], "the Duchy of Schleswig, held by Denmark's king and (until 1720) the Duke of Gottorp; lost to Prussia and Austria by the Treaty of Vienna (1864)",
          **king("A duchy under Denmark's king")),
        P("holstein", "Holstein", [(MIN, 1864)],
          "the Duchy of Holstein, in the Holy Roman Empire, held by Denmark's king and (until 1773) the Duke of Gottorp; lost to Prussia and Austria by the Treaty of Vienna (1864)",
          **king("A duchy under Denmark's king")),
        P("lauenburg", "Lauenburg", [(1815, 1864)], "Prussia, in exchange for Swedish Pomerania; lost to Prussia and Austria by the Treaty of Vienna (1864)", **king("A duchy under Denmark's king")),
        P("oldenburg", "Oldenburg and Delmenhorst", [(1667, 1773)], "its last count, who died in 1667; swapped in 1773 for the Duke of Gottorp's share of Holstein", **king("Ruled by Denmark's king")),
    ]


def today():
    """Today's border of Denmark, drawn dashed to compare with."""
    own = tlkit.union(*[v for k, v in _parts().items() if k.startswith("DK-")])
    return tlkit.outline(own.difference(BORNHOLM_INSET), 0.13)


F = lambda *fl: {"f": [list(x) for x in fl]}
STOPS = [
    (1640, "Denmark's king also rules Norway, Iceland, Schleswig and much of Holstein", F(("dk", "Denmark"))),
    (1645, "Sweden wins a war, and gains Gotland, Ösel, Halland and Jämtland"),
    (1658, "Sweden's army crosses the frozen sea, and takes Skåne, Bohuslän and more"),
    (1660, "Bornholm and Trøndelag, lost in 1658, are won back"),
    (1667, "Denmark's king inherits Oldenburg, in Germany"),
    (1720, "The king takes the Duke of Gottorp's share of Schleswig"),
    (1773, "The king swaps Oldenburg for the Duke of Gottorp's share of Holstein"),
    (1807, "Britain bombards Copenhagen and takes Heligoland; Denmark sides with Napoleon"),
    (1814, "Denmark loses Norway to Sweden, but keeps Iceland, the Faroes and Greenland"),
    (1815, "Denmark's king gains the Duchy of Lauenburg"),
    (1848, "Germans in Schleswig and Holstein rise up; the war lasts until 1851"),
    (1864, "Prussia and Austria win a war, and take Schleswig, Holstein and Lauenburg"),
    (1918, "Iceland becomes a kingdom of its own, sharing Denmark's king", F(("is", "Iceland"))),
    (1920, "North Schleswig votes to return to Denmark"),
    (1940, "Germany occupies Denmark, until May 1945", F(("de-1935", "Nazi Germany, 1935–1945"))),
    (1944, "Iceland votes to become a republic", F(("is", "Iceland"))),
    (1953, "Greenland stops being a colony and becomes part of Denmark"),
    (1973, "Denmark joins the European Community; the Faroes stay out"),
    (2022, "Denmark and Canada agree to divide tiny Hans Island, off Greenland"),
]
