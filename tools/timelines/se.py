"""How Sweden's borders changed (Timelines.md priority 3, "Sweden & Norway", kind B; Norway's own is no.py): like Russia's
timeline, on Sweden's own map, the land Sweden held from Gustavus Adolphus's first year (1611): Ingria and Kexholm (1617),
Livonia (1629), Gotland, Ösel, Halland, Jämtland and Härjedalen (1645), its German lands (1648), Skåne, Blekinge and Bohuslän
(1658), with Trøndelag and Bornholm for two years; what it lost in 1720–1721 and 1743, Finland (1809) and Pomerania (1815);
and the union with Norway (1814–1905), in a second colour (TINTS), as Norway kept its own laws and parliament.

Shapes: Sweden's own map and the grey land round it, cut along today's municipalities (Bohuslän; Särna and Idre with
Jämtland), counties (Skåne, Blekinge, Halland, Gotland, Jämtland; Estonia's and Finland's) and Norway's municipalities
(Trøndelag with Nordmøre and Romsdal). By hand: the borders with Russia (_nordic.py), Livonia's along the Daugava and the
Aiviekste, Swedish Pomerania (north and south of the Peene), Wismar, and Bremen–Verden. Not drawn: the Prussian ports held in
1626–1635, the strip of Pomerania east of the Oder lost in 1679, New Sweden (1638–1655, a caption), Saint Barthélemy
(1784–1878), and the towns and forts of other wars.

Facts from English Wikipedia, in my own words: "Swedish Empire", "Dominions of Sweden", "Treaty of Stolbovo", "Truce of
Altmark", "Second Treaty of Brömsebro (1645)", "Treaty of Roskilde", "Treaty of Copenhagen (1660)", "Swedish Pomerania",
"Bremen-Verden", "Treaties of Stockholm (Great Northern War)", "Treaty of Nystad", "Treaty of Åbo", "Treaty of
Fredrikshamn", "Finnish War", "Union between Sweden and Norway", "Dissolution of the union between Norway and Sweden",
"Åland Islands dispute" and "New Sweden", all read 2026-12-26.
"""
import functools

import shapely
from shapely.geometry import box

import tlkit
from timelines import _nordic as N
from timelines.dk import BOHUSLAN, SARNA, TRONDELAG

TITLE = "How Sweden's borders changed"
KIND = "land"
MAP = "se"
GROUP = "country"
SUBJECTS = ["SWE"]
MIN, MAX = 1611, 2024
INTRO = "Drag back through Sweden's history"
WHO, WHOSE = "Sweden", "Sweden's"
NOTE = "Approximate: drawn along today's counties and districts, and by hand in Russia and Germany."
SPEED = 1100
TWO_LINE = True
BOX = ((4.4, 53.2), (31.9, 70.4))  # (from Bremen to Ingria)
CREDIT = "Borders: the map's own, Natural Earth and geoBoundaries; some by hand; approximate. Flags: Wikimedia Commons."
HOLDERS = {}
TINTS = {"union": ("In union with Sweden", "#8a5cc7")}
ESTONIA = ["Harju", "Hiiu", "Ida-Viru", "Järva", "Lääne", "Lääne-Viru", "Rapla"]  # (the Duchy of Estonia, Swedish since 1561)
LIVONIA = ["Jõgeva", "Pärnu", "Põlva", "Tartu", "Valga", "Viljandi", "Võru"]
# Vidzeme: north of the Daugava, up to the Aiviekste (Latgale, beyond it, stayed Poland's)
VIDZEME = shapely.Polygon([(23.9, 57.06), (24.02, 57.02), (24.12, 56.93), (24.4, 56.83), (24.85, 56.72), (25.1, 56.62), (25.45, 56.6), (25.72, 56.6), (25.95, 56.75), (26.3, 56.82), (26.62, 56.95), (26.95, 57.05),
                           (27.15, 57.2), (27.3, 57.45), (27.6, 57.6), (27.2, 58.0), (24.0, 58.2)])
# Swedish Pomerania: north of the Peene (kept until 1815), and south and east of it, with Stettin, Usedom and Wolin (ceded in 1720)
PEENE = [(12.75, 53.93), (13.03, 53.91), (13.15, 53.96), (13.34, 53.92), (13.55, 53.87), (13.7, 53.86), (13.86, 53.88), (13.8, 53.98), (13.77, 54.06), (13.74, 54.15), (13.85, 54.22)]
POM_NORTH = shapely.Polygon([(12.36, 54.5), (12.36, 54.25), (12.47, 54.23), (12.6, 54.15), (12.78, 54.08), (12.72, 54.0)] + PEENE + [(13.9, 54.75), (13.0, 54.75)])
POM_SOUTH = shapely.Polygon([(12.98, 53.91), (13.1, 53.78), (13.25, 53.68), (13.5, 53.66), (13.75, 53.52), (14.0, 53.42), (14.2, 53.28), (14.38, 53.18), (14.6, 53.18), (14.78, 53.35), (14.82, 53.58),
                             (14.7, 53.72), (14.78, 53.95), (14.2, 54.1), (13.85, 54.22)] + PEENE[::-1][1:-1])
WISMAR = shapely.Polygon([(11.33, 53.98), (11.4, 53.86), (11.5, 53.83), (11.68, 53.83), (11.68, 53.93), (11.56, 54.0), (11.52, 54.08), (11.36, 54.06)])
# the duchies of Bremen and Verden: between the Elbe and the Weser, without the city of Bremen, Hadeln and Hamburg's Ritzebüttel
BREMEN = shapely.Polygon([(8.4, 53.7), (8.72, 53.77), (8.85, 53.68), (9.02, 53.72), (9.1, 53.9), (9.55, 53.7), (9.82, 53.55), (9.72, 53.42), (9.55, 53.3), (9.6, 53.1), (9.55, 52.95), (9.3, 52.85), (9.0, 52.9),
                          (9.05, 53.02), (8.95, 53.15), (8.6, 53.2), (8.48, 53.3), (8.52, 53.5)])


@functools.cache
def _parts():
    return tlkit.map_parts("se")


@functools.cache
def lands():
    P = _parts()
    own = lambda *ids: tlkit.union(*[P["SE-" + i] for i in ids])
    U = tlkit.units("se", "ADM2")
    west = tlkit.split(P["SE-O"], {"bohuslan": tlkit.districts("se", "ADM2", BOHUSLAN), "rest": tlkit.union(*[g for n, g in U.items() if n not in BOHUSLAN.split(", ")])})
    dala = P["SE-W"].intersection(tlkit.filled(tlkit.districts("se", "ADM2", "Älvdalen")).buffer(0.03)).intersection(SARNA)
    lost = {"skane": own("M", "K"), "halland": own("N"), "gotland": own("I"), "jamtland": tlkit.filled(tlkit.union(own("Z"), dala)), "bohuslan": west["bohuslan"]}
    out = {"sweden": tlkit.union(*[g for k, g in P.items() if k.startswith("SE-")]).difference(tlkit.union(*lost.values())), **lost}
    out = {k: tlkit.polygonal(g) for k, g in out.items()}
    out = dict(zip(out, [tlkit.polygonal(g) for g in shapely.coverage_simplify(list(out.values()), 0.006)]))  # (shared borders stay shared: no seams)
    nor = tlkit.split(P["T-NOR"], {"trondelag": tlkit.districts("no", "ADM2", TRONDELAG),
                                   "norway": tlkit.districts("no", "ADM2", [n for n in tlkit.units("no", "ADM2") if n not in TRONDELAG.split(", ")])})
    out["trondelag"], out["norway"] = nor["trondelag"], tlkit.union(nor["norway"], nor[None]).intersection(box(4, 57, 32, 72))
    est = tlkit.split(P["T-EST"], {"estonia": tlkit.admin1("EST", ESTONIA), "osel": tlkit.admin1("EST", ["Saare"]), "livonia": tlkit.admin1("EST", LIVONIA)})
    out["estonia"], out["osel"] = est["estonia"], est["osel"]
    out["livonia"] = tlkit.union(est["livonia"], P["T-LVA"].intersection(VIDZEME))
    lakes = N.lake((29.5, 59.8, 33.2, 61.9))
    rus = P["T-RUS"].difference(lakes)
    out["ingria"] = rus.intersection(N.INGRIA)
    out["vyborg"] = rus.intersection(N.KARELIA).intersection(N.VYBORG)
    out["kexholm"] = rus.intersection(N.KARELIA).difference(N.VYBORG)
    fin = tlkit.union(P["T-FIN"], P["T-ALD"])
    kare = fin.intersection(tlkit.admin1("FIN", ["North Karelia"]))
    old = fin.intersection(N.OLD_FINLAND).difference(kare)
    out["kexholmfi"], out["kymi"], out["finland"] = kare, old, fin.difference(tlkit.union(kare, old))
    ger = tlkit.union(P["T-DEU"], P["T-POL"])
    out["pomerania"], out["stettin"] = ger.intersection(POM_NORTH), ger.intersection(POM_SOUTH).difference(POM_NORTH)
    out["wismar"], out["bremen"] = ger.intersection(WISMAR), ger.intersection(BREMEN)
    out["bornholm"] = P["T-DNK"].intersection(box(14.6, 54.9, 15.3, 55.4))
    return {k: tlkit.polygonal(g) for k, g in out.items()}


BASE = ("sweden", "skane", "halland", "gotland", "jamtland", "bohuslan")
NYSTAD = "ceded to Russia by the Treaty of Nystad (1721)"


def pieces():
    L = lands()

    def P(pid, name, held, fr, **k):
        base = {"base": 1} if pid in BASE else {}
        return tlkit.piece(pid, name, L[pid], held, clip=False, tol=0 if base else 0.006, **base, **{"from": fr}, **k)

    union = {"as": "In union with Sweden", "tint": "union"}
    return [
        P("sweden", "The old Kingdom of Sweden", [(MIN, None)], "the medieval kingdom, independent of the Danish-led Kalmar Union from 1523"),
        P("jamtland", "Jämtland and Härjedalen", [(1645, None)], "Norway, by the Treaty of Brömsebro (1645)"),
        P("gotland", "Gotland", [(1645, None)], "Denmark, by the Treaty of Brömsebro (1645)"),
        P("halland", "Halland", [(1645, None)], "Denmark: for 30 years by the Treaty of Brömsebro (1645), and for good by the Treaty of Roskilde (1658)"),
        P("skane", "Skåne and Blekinge", [(1658, None)], "Denmark, by the Treaty of Roskilde (1658)"),
        P("bohuslan", "Bohuslän", [(1658, None)], "Norway, by the Treaty of Roskilde (1658)"),
        P("trondelag", "Trøndelag, Nordmøre and Romsdal", [(1658, 1660), (1814, 1905)], "Norway, by the Treaty of Roskilde (1658), and returned in 1660; then in union with the rest of Norway (1814–1905)",
          as_from=1814, **union),
        P("norway", "Norway", [(1814, 1905)], "Denmark, by the Treaty of Kiel (1814); it kept its own constitution, parliament and laws, and left the union in 1905", **union),
        P("bornholm", "Bornholm", [(1658, 1660)], "Denmark, by the Treaty of Roskilde (1658); its people drove the Swedes out, and Denmark kept it by the Treaty of Copenhagen (1660)"),
        P("finland", "Finland and Åland", [(MIN, 1809)], "the medieval kingdom, which Finland belonged to since the 1200s; ceded to Russia by the Treaty of Fredrikshamn (1809)"),
        P("kymi", "The land east of the Kymi river", [(MIN, 1743)], "the medieval kingdom; ceded to Russia by the Treaty of Åbo (1743)"),
        P("vyborg", "Vyborg (Viipuri) and the Karelian Isthmus", [(MIN, 1721)], "the medieval kingdom; " + NYSTAD),
        P("kexholm", "Kexholm (Käkisalmi)", [(1617, 1721)], "Russia, by the Treaty of Stolbovo (1617); " + NYSTAD),
        P("kexholmfi", "The north of Kexholm county (today's North Karelia)", [(1617, 1809)], "Russia, by the Treaty of Stolbovo (1617); ceded to Russia with Finland (1809)"),
        P("ingria", "Ingria", [(1617, 1721)], "Russia, by the Treaty of Stolbovo (1617); Russia retook it from 1702, founded St Petersburg there in 1703, and kept it by the Treaty of Nystad (1721)"),
        P("estonia", "Estonia", [(MIN, 1721)], "the old Livonian Order's lands, which asked for Sweden's protection in 1561; " + NYSTAD),
        P("osel", "Ösel (Saaremaa)", [(1645, 1721)], "Denmark, by the Treaty of Brömsebro (1645); " + NYSTAD),
        P("livonia", "Livonia, with Riga", [(1629, 1721)], "Poland–Lithuania: Riga taken in 1621, the rest kept by the Truce of Altmark (1629); " + NYSTAD),
        P("pomerania", "Swedish Pomerania, with Rügen and Stralsund", [(1648, 1815)], "the Duchy of Pomerania: held since 1630, and Sweden's by the Peace of Westphalia (1648); given up in 1814, and Prussia's from 1815"),
        P("stettin", "Stettin (Szczecin), Usedom and Wolin", [(1648, 1720)], "the Duchy of Pomerania, by the Peace of Westphalia (1648); ceded to Prussia by the Treaty of Stockholm (1720)"),
        P("wismar", "Wismar", [(1648, 1803)], "Mecklenburg, by the Peace of Westphalia (1648); pawned to Mecklenburg in 1803, for 100 years, and never bought back"),
        P("bremen", "The duchies of Bremen and Verden", [(1648, 1719)], "two bishops' lands, by the Peace of Westphalia (1648); taken by Denmark in 1712, and ceded to Hanover in 1719"),
    ]


def today():
    """Today's border of Sweden, drawn dashed to compare with."""
    return tlkit.outline(tlkit.union(*[v for k, v in _parts().items() if k.startswith("SE-")]))


F = lambda *fl: {"f": [list(x) for x in fl]}
STOPS = [
    (1611, "Gustavus Adolphus becomes king; Finland and Estonia are already Swedish"),
    (1617, "Russia cedes Ingria and Kexholm, and is cut off from the Baltic Sea"),
    (1629, "A truce with Poland leaves Livonia, with Riga, to Sweden"),
    (1632, "Gustavus Adolphus is killed at Lützen, in the Thirty Years' War"),
    (1638, "Swedes and Finns found New Sweden, in America; the Dutch take it in 1655"),
    (1645, "Denmark–Norway cedes Gotland, Ösel, Halland, Jämtland and Härjedalen"),
    (1648, "The Peace of Westphalia gives Sweden land on Germany's coasts"),
    (1658, "Sweden at its largest, after Denmark–Norway cedes Skåne, Bohuslän and more"),
    (1660, "Trøndelag and Bornholm go back to Denmark–Norway"),
    (1700, "Denmark–Norway, Saxony and Russia attack: the Great Northern War"),
    (1709, "Russia defeats Charles XII at Poltava, in Ukraine"),
    (1720, "Sweden gives up Stettin to Prussia, and Bremen and Verden to Hanover"),
    (1721, "Russia gains Estonia, Livonia, Ingria and Vyborg: Sweden's empire is over"),
    (1743, "After another lost war, the border with Russia moves west to the Kymi"),
    (1809, "Russia takes Finland, a third of Sweden's land"),
    (1814, "Norway, ceded by Denmark, joins a union under Sweden's king", F(("no-1814", "Norway, 1814–1821"))),
    (1815, "Swedish Pomerania, Sweden's last land in Germany, goes to Prussia"),
    (1844, "Both flags get a mark of the union in their corner", F(("se-1844", "Sweden, 1844–1905"), ("no-1844", "Norway, 1844–1899"))),
    (1905, "Norway leaves the union, after a vote; Sweden agrees", F(("se", "Sweden, since 1906"), ("no", "Norway"))),
    (1921, "Åland asked to join Sweden: the League of Nations leaves it to Finland"),
    (1995, "Sweden joins the European Union", F(("se", "Sweden"))),
]
