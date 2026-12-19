"""How Greece grew (Timelines.md priority 2, kind B): like Russia's timeline, on Greece's own map, the land Greece held
from the kingdom's first borders (1832): the Ionian Islands (1864), Thessaly and Arta (1881), the gains of the Balkan
Wars (1913: Macedonia, Epirus, Crete, the north Aegean islands), Western Thrace (1920), Eastern Thrace and the Smyrna
zone (1919/1920 to 1922, lost), Imbros and Tenedos (1913 to 1923, lost) and the Dodecanese (1947).

Shapes: the map's own regions (so the pieces follow its coast), cut where the old borders ran inside them: the Nestos
(Natural Earth's river) between Macedonia (1913) and Western Thrace (1920); the Arachthos for the Arta district (1881;
drawn by hand); the Othrys and the Meluna pass and Tempe for Thessaly (1881; by hand: the Domokos district in today's
Central Greece came with Thessaly, Elassona not until 1913); longitude 26.1 between the Cyclades (1832) and the
Dodecanese (1947); Kythira (Ionian, 1864) out of Attica and the Northern Sporades (1832) out of Thessaly. Outside
today's Greece: the map's Turkey, cut at the Chatalja lines for Eastern Thrace and with Natural Earth's provinces
(1:10m) for the Smyrna zone (the province of İzmir, Manisa's west and Ayvalık: the zone's districts as Wikipedia lists
them). The 1897 border changes, the Karagach triangle and northern Epirus (held by the Greek army in 1912–1916 and
1940–1941) are not drawn; nor is the Greek army's advance into Anatolia beyond the zone (1920–1922).

Facts from "Territorial evolution of Greece", "Zone of Smyrna", "Western Thrace", "Imbros", "Cretan State",
"Principality of Samos" and "Treaty of Sèvres" (English Wikipedia).
"""
import functools
import pathlib

import shapely

import tlkit

TITLE = "How Greece grew"
KIND = "land"
MAP = "gr"
GROUP = "country"
SUBJECTS = ["GRC"]
MIN, MAX = 1832, 2024
INTRO = "Drag back through Greece's history"
WHO, WHOSE = "Greece", "Greece's"
NOTE = "Approximate: the old borders are drawn by hand, or along today's where they ran close."
SPEED = 1100
TWO_LINE = True
CREDIT = "Borders: Natural Earth and the map's own; approximate. Flags: Wikimedia Commons (public domain)."
HOLDERS = {}

box = shapely.box


@functools.cache
def _parts():
    return tlkit.map_parts("gr")


def gr(*ids):
    return tlkit.union([_parts()[i] for i in ids])


@functools.cache
def nestos_west():
    """The land west of the Nestos (Mesta): Macedonia's border with Thrace, and Greece's with Bulgaria in 1913–1919."""
    import geopandas as gpd
    shp = next((tlkit.ROOT / "tools" / "downloads" / "features" / "ne_10m_rivers_europe").glob("*.shp"))
    r = gpd.read_file(shp)
    line = shapely.line_merge(shapely.unary_union(list(r[r["name"] == "Mesta"].geometry)))
    lines = list(getattr(line, "geoms", [line]))
    main = max(lines, key=lambda g: g.length)
    pts = list(main.coords)
    if pts[0][1] < pts[-1][1]:
        pts.reverse()  # (north to south: from its source in Bulgaria to its mouth, opposite Thasos)
    n, s = pts[0], pts[-1]
    ring = [(23.0, 42.4), (n[0], 42.4)] + pts + [(s[0] + 0.12, 40.45), (23.0, 40.45)]
    return shapely.Polygon(ring).buffer(0)


# the Arachthos, from the Gulf of Arta up into the Pindus (the border of 1881–1912: Arta, east of it, was Greece's)
ARACHTHOS = [(20.96, 38.9), (21.0, 39.03), (20.97, 39.12), (20.965, 39.16), (20.93, 39.2), (20.97, 39.3), (21.04, 39.45),
             (21.1, 39.58), (21.17, 39.72)]
ARTA = shapely.Polygon(ARACHTHOS + [(21.6, 39.72), (21.6, 38.9)])
# Thessaly's northern border of 1881–1912: from the Pindus by the Chasia and the Meluna pass to Tempe and the sea
ELASSONA = shapely.Polygon([(21.55, 39.79), (21.9, 39.8), (22.2, 39.81), (22.45, 39.86), (22.58, 39.89), (22.8, 39.88),
                            (22.8, 40.4), (21.55, 40.4)])
# the 1832 border along the Othrys: the Domokos district, north of it in today's Central Greece, came with Thessaly
DOMOKOS = shapely.Polygon([(21.9, 39.04), (22.3, 39.02), (22.62, 39.05), (22.95, 39.03), (22.95, 39.4), (21.9, 39.4)])
KYTHIRA = box(22.85, 35.75, 23.45, 36.45)  # (and Antikythira: Ionian Islands until 1864)
SPORADES = box(23.37, 38.95, 24.25, 39.5)  # (Skiathos, Skopelos, Alonnisos: Greek since 1832)
SAMOTHRACE = box(25.4, 40.33, 25.75, 40.56)
DODECANESE = box(26.1, 35.2, 28.6, 37.9)


@functools.cache
def turkey():
    """The map's Turkey: (Anatolia, Europe, Imbros, Tenedos)."""
    t = _parts()["T-TUR"]
    gs = list(getattr(t, "geoms", [t]))
    at = lambda x, y: tlkit.union([g for g in gs if g.contains(shapely.Point(x, y))])
    return at(29.5, 38.5), at(26.56, 41.68), at(25.83, 40.17), at(26.04, 39.82)


def pieces():
    gA, gD, gE, gH, gA1, gL = gr("GR-A"), gr("GR-D"), gr("GR-E"), gr("GR-H"), gr("GR-A1"), gr("GR-L")
    west = nestos_west()
    first = tlkit.union(gr("GR-J", "GR-G"), gH.difference(DOMOKOS), gA1.difference(KYTHIRA), gL.difference(DODECANESE),
                        gE.intersection(SPORADES))
    ionian = tlkit.union(gr("GR-F"), gA1.intersection(KYTHIRA))
    thessaly = tlkit.union(gE.difference(SPORADES).difference(ELASSONA), gH.intersection(DOMOKOS), gD.intersection(ARTA))
    elassona = gE.difference(SPORADES).intersection(ELASSONA)
    epirus = gD.difference(ARTA)
    macedonia = tlkit.union(gr("GR-B", "GR-C"), gA.intersection(west))
    aegean = tlkit.union(gr("GR-K"), gA.intersection(SAMOTHRACE))
    thrace = gA.difference(west).difference(SAMOTHRACE)
    dodecanese = gL.intersection(DODECANESE)
    anatolia, europe, imbros, tenedos = turkey()
    ethrace = europe.intersection(box(25.9, 39.9, 28.55, 42.3))
    zone = anatolia.intersection(tlkit.union(
        tlkit.admin1("TUR", ["Izmir"], grow=0.08),
        tlkit.admin1("TUR", ["Manisa"], grow=0.08).intersection(box(26.5, 38.0, 27.92, 39.4)),
        tlkit.admin1("TUR", ["Balikesir"], grow=0.08).intersection(box(26.5, 39.1, 27.05, 39.42))))
    # (Greece's own pieces simplified together, so that the borders they share stay shared: no slivers between them)
    own = {"first": first, "ionian": ionian, "thessaly": thessaly, "elassona": elassona, "epirus": epirus,
           "macedonia": macedonia, "crete": gr("GR-M"), "aegean": aegean, "athos": gr("GR-69"), "thrace": thrace,
           "dodecanese": dodecanese}
    own = dict(zip(own, shapely.coverage_simplify(list(own.values()), 0.008)))

    def P(pid, name, geom, held, **k):
        if pid in own:
            return tlkit.piece(pid, name, own[pid], held, clip=False, tol=0, base=1, **k)
        return tlkit.piece(pid, name, geom, held, clip=False, tol=0.008, **k)
    return [
        P("first", "The Kingdom of Greece of 1832", first, [(1832, None)],
          **{"from": "the Ottoman Empire, in the War of Independence (1821–1829); independent from 1830, with these borders from 1832"}),
        P("ionian", "The Ionian Islands", ionian, [(1864, None)],
          **{"from": "Britain, which ran them as a protectorate (the United States of the Ionian Islands, 1815–1864)"}),
        P("thessaly", "Thessaly and Arta", thessaly, [(1881, None)],
          **{"from": "the Ottoman Empire, by the Convention of Constantinople (1881), after talks led by the Great Powers"}),
        P("elassona", "Elassona", elassona, [(1913, None)],
          **{"from": "the Ottoman Empire, which kept it in 1881; taken in the First Balkan War (1912)"}),
        P("epirus", "Epirus", epirus, [(1913, None)],
          **{"from": "the Ottoman Empire, in the First Balkan War (Preveza 1912, Ioannina 1913)"}),
        P("macedonia", "Macedonia", macedonia, [(1913, None)],
          **{"from": "the Ottoman Empire, in the First Balkan War (Thessaloniki, 1912); the east (Serres, Drama, Kavala) from Bulgaria, in the Second (1913)"}),
        P("crete", "Crete", gr("GR-M"), [(1913, None)],
          **{"from": "the Cretan State, self-governing under the Ottomans from 1898; it declared union with Greece in 1908"}),
        P("aegean", "The north Aegean islands", aegean, [(1913, None)],
          **{"from": "the Ottoman Empire (Samos was a self-governing principality); taken in 1912, and given to Greece by the Great Powers in 1914"}),
        P("athos", "Mount Athos", gr("GR-69"), [(1913, None)],
          **{"from": "the Ottoman Empire, in the First Balkan War (1912); its monasteries govern themselves"}),
        P("thrace", "Western Thrace", thrace, [(1920, None)],
          **{"from": "Bulgaria, which won it in 1913 and gave it up by the Treaty of Neuilly (1919); the Allies handed it to Greece in 1920"}),
        P("dodecanese", "The Dodecanese", dodecanese, [(1947, None)],
          **{"from": "Italy, which took the islands from the Ottoman Empire in 1912; ceded by the Treaty of Paris (1947)"}),
        P("ethrace", "Eastern Thrace", ethrace, [(1920, 1922)],
          **{"from": "the Ottoman Empire, given to Greece by the Treaty of Sèvres (1920); left in 1922, and Turkey's by the Treaty of Lausanne (1923)"}),
        P("islands", "Imbros and Tenedos (Gökçeada and Bozcaada)", tlkit.union(imbros, tenedos), [(1913, 1923)], **{"as": "Run by Greece"},
          **{"from": "the Ottoman Empire; run by the Greek navy from November 1912, and Turkey's by the Treaty of Lausanne (1923)"}),
        P("smyrna", "Smyrna (İzmir) and its zone", zone, [(1919, 1922)], **{"as": "Run by Greece"},
          **{"from": "the Ottoman Empire: Greek troops landed in May 1919, and the Treaty of Sèvres (1920) left the zone to Greece to run; Turkish forces took it in September 1922"}),
    ]


def today():
    """Today's border of Greece (the map's own outline), drawn dashed to compare with."""
    g = tlkit.union([v for k, v in _parts().items() if k.startswith("GR-")]).simplify(0.01)
    lines = [list(p.exterior.coords) for p in getattr(g, "geoms", [g]) if p.area > 0.012]
    return tlkit.rounded(shapely.MultiLineString(lines))


F = lambda *fl: {"f": [list(x) for x in fl]}
STOPS = [
    (1832, "Independent since 1830, the Kingdom of Greece gets its northern border", F(("gr-1822", "Greece, 1822–1978"))),
    (1834, "Athens replaces Nafplio as the capital"),
    (1863, "A Danish prince becomes King George I; Otto was deposed in 1862"),
    (1864, "Britain hands the Ionian Islands to Greece"),
    (1881, "The Ottoman Empire cedes Thessaly and Arta, after long talks"),
    (1897, "Greece loses a short war with the Ottoman Empire over Crete"),
    (1898, "Crete becomes a self-governing state, nominally still Ottoman", F(("crete-1898", "the Cretan State, 1898–1913"))),
    (1912, "The First Balkan War: Greece and its allies fight the Ottoman Empire"),
    (1913, "After two Balkan wars, Greece gains Macedonia, Epirus, Crete and islands"),
    (1917, "Greece enters the First World War on the Allied side"),
    (1919, "Greek troops land at Smyrna (İzmir), with the Allies' approval"),
    (1920, "Greece gains Western and Eastern Thrace, and runs the Smyrna zone"),
    (1921, "The Greek army advances deep into Anatolia but is stopped"),
    (1922, "Defeated by Turkish forces, Greece loses Smyrna and Eastern Thrace"),
    (1923, "The Treaty of Lausanne: Greece and Turkey exchange about 1.6 million people"),
    (1924, "Greece becomes a republic"),
    (1935, "The monarchy is restored"),
    (1940, "Italy invades from Albania; the Greek army drives it back"),
    (1941, "Germany, Italy and Bulgaria invade and occupy Greece",
     F(("de-1935", "Nazi Germany, 1935–1945"), ("it-1861", "the Kingdom of Italy"), ("bg-1879", "Bulgaria"))),
    (1944, "The occupiers leave; a civil war follows, 1946–1949"),
    (1947, "Italy cedes the Dodecanese, the last land Greece gained"),
    (1967, "Army officers seize power and rule as a junta"),
    (1974, "The junta falls after the Cyprus crisis; a vote ends the monarchy"),
    (1981, "Greece joins the European Community"),
]
