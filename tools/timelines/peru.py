"""How Peru's borders formed (Timelines.md priority 2, kind B: "independence; War of the Pacific; Tacna 1929; the 1942
Ecuador border"): like Chile's and Bolivia's timelines, on Peru's own map, the land Peru held or claimed since San
Martín declared its independence (1821).

Independence: the north and the coast (1820–1821), Maynas in the Amazon (1822), the highlands and the south, Spain's
until Ayacucho (1824), and Callao's fortress, its last garrison (1826); the war with Gran Colombia (1829); the
confederation with Bolivia (1836–1839) and the war of 1841; the treaty with Brazil (1851); the War of the Pacific
(Tarapacá 1879, Tacna and Arica 1880, the Treaty of Ancón 1883); the treaties of 1909 with Brazil and Bolivia (Acre
and Madre de Dios); Tarata (1925) and Tacna (1929) back from Chile; Leticia and the Putumayo to Colombia (the treaty
of 1922, the handover of 1930, the war of 1932–1933); Ecuador (the war of 1941, the Rio Protocol of 1942, which
Ecuador declared void in 1960, the Cenepa War of 1995 and the peace of 1998).

Shapes: Peru's own land is the map's regions. Tacna is cut in three: at the Sama river (Chile's line, drawn by hand,
as Chile's timeline has it), and Tarata, the province's part south of that line (geoBoundaries' provinces, CC BY 3.0
IGO). Tarapacá and Arica are Chile's regions, from Chile's own map. From Natural Earth (public domain): Acre (Brazil's
state), Guayaquil, El Oro and Loja (Ecuador's provinces), and Colombia's department of Amazonas, cut by hand along the
Caquetá and the Putumayo: the land between the two rivers, and Leticia's corridor to the Amazon.

Claims: Peru claimed the land up to the Caquetá, and Acre, but held neither (its rubber company ran much of the
Putumayo), so they are "Claimed by Peru"; so is Madre de Dios to 1909, which Bolivia claimed too. Maynas, Jaén and
Tumbes were Peru's from independence and were claimed by Gran Colombia, then Ecuador, until 1942: their cards say so.

Not drawn: the rest of Peru's claims in Brazil (to the Madeira and east of the Yavarí) and in Bolivia; the land south
of the Putumayo that Colombia gave Peru in 1922, and Peru gave Ecuador in 1942; the parts of Loja and the Amazon that
Peru's army occupied in 1941; Lima and the coast under Chile's army (1881–1883); the south under Bolivia's army in
1841–1842 (Puno, Tacna, Arica, Tarapacá and, briefly, Moquegua); and the sea border with Chile (2014).

Death toll: the Putumayo's Indigenous peoples under Julio César Arana's rubber company, 32,000 to over 40,000 (English
Wikipedia, "Putumayo genocide").

Facts from Wikipedia (English and Spanish, in tools/downloads/pe/wiki, in my own words; read 2026-12-23):
"Independence of Trujillo", "Peruvian War of Independence", "Protectorate of Peru", "Second siege of Callao",
"Capitulation of Ayacucho", "Viceroyalty of Peru", "History of Peru", "Historia territorial del Perú" and the
departments' own articles (for when each one joined); "Gran Colombia–Peru War", "Peru–Bolivian Confederation", "War of
the Confederation", "Frontera entre Bolivia y Perú", "Brazil–Peru border", "Conflictos fronterizos entre Brasil y
Perú", "Tratado Velarde-Río Branco", "Tratado Polo-Bustamante"; "War of the Pacific", "Treaty of Ancón", "Tacna
Province (Chile)", "Provincia de Tarata", "Treaty of Lima (1929)"; "Leticia, Colombia", "Salomón–Lozano Treaty",
"Incidente de Leticia", "Guerra colombo-peruana", "Colombia–Peru War", "Putumayo genocide"; "Ecuadorian–Peruvian
territorial dispute", "Ecuadorian–Peruvian War", "Rio Protocol", "Cenepa War", "Brasilia Presidential Act"; "Flag of
Peru" and "Bandera del Perú".
"""
import functools

import shapely

import tlkit
from timelines import cl

TITLE = "How Peru's borders formed"
KIND = "land"
MAP = "pe"
GROUP = "country"
SUBJECTS = ["PER"]
MIN, MAX = 1821, 2024
INTRO = "Drag back through Peru's history"
WHO, WHOSE = "Peru", "Peru's"
NOTE = ("Approximate: drawn with today's regions and neighbours' provinces. In the Amazon, much of the land was also "
        "claimed by Colombia, Ecuador, Brazil or Bolivia.")
SPEED = 1100
TWO_LINE = True
# the lands it lost or claimed lie beyond Peru's own map (Acre to 66.6° W, the Caquetá to 0.1° S, Tarapacá to 21.6° S)
BOX = ((-81.8, -21.8), (-66.3, 0.6))
CREDIT = ("Borders: the map's own, Natural Earth and geoBoundaries (CC BY 3.0 IGO), rivers by hand; approximate. "
          "Flags: Wikimedia Commons.")
HOLDERS = {}

AYACUCHO = "Spain: royalist until the viceroy's army surrendered at Ayacucho, on 9 December 1824"
ECUADOR = "Gran Colombia, then Ecuador, claimed it until 1942"
REGIONS = [  # (part, year held from, gained from)
    ("PE-LAL", 1821, "Spain: Trujillo declared its independence on 29 December 1820"),
    ("PE-LAM", 1821, "Spain: part of Trujillo's province, which declared its independence in December 1820"),
    ("PE-PIU", 1821, "Spain: Piura declared its independence on 4 January 1821"),
    ("PE-TUM", 1821, f"Spain: Tumbes declared its independence on 7 January 1821; {ECUADOR}"),
    ("PE-CAJ", 1821, "Spain: Cajamarca declared its independence in January 1821, and Jaén, in the north, in June; "
                     "Gran Colombia, then Ecuador, claimed Jaén until 1942"),
    ("PE-AMA", 1821, "Spain: Chachapoyas joined the patriots in April 1821; Gran Colombia, then Ecuador, claimed "
                     "the north, and the last stretch of that border was only agreed in 1998"),
    ("PE-ANC", 1821, "Spain: a department, Huaylas, set up by San Martín in February 1821"),
    ("PE-HUC", 1821, "Spain: Huánuco declared its independence on 15 December 1820"),
    ("PE-LIM", 1821, "Spain: San Martín's base, at Huaura, in early 1821"),
    ("PE-LMA", 1821, "Spain: San Martín declared Peru's independence in Lima on 28 July 1821; the royalists took "
                     "the city back for a time in 1823, and again in 1824"),
    ("PE-ICA", 1821, "Spain: San Martín's army landed at Paracas in September 1820, and Ica declared its "
                     "independence in October"),
    ("PE-SAM", 1822, "Spain: Moyobamba, the capital of its province of Maynas, was won in 1822"),
    ("PE-LOR", 1822, f"Spain: most of its province of Maynas, won in 1822–1823; {ECUADOR}"),
    ("PE-UCA", 1822, "Spain: part of its province of Maynas, and mostly unknown to it; the border with Brazil was "
                     "settled in 1909"),
    ("PE-PAS", 1824, "Spain: fought over from 1820, and won for good before the battle of Junín (6 August 1824)"),
    ("PE-JUN", 1824, "Spain: held by the royalists until Bolívar's victory at Junín, on 6 August 1824"),
    ("PE-HUV", 1824, AYACUCHO),
    ("PE-AYA", 1824, "Spain: the war's last great battle was fought near Ayacucho, on 9 December 1824, and the "
                     "viceroy's army surrendered"),
    ("PE-APU", 1824, AYACUCHO),
    ("PE-CUS", 1824, "Spain: Cusco was the last viceroy's capital, until his army surrendered at Ayacucho, on 9 "
                     "December 1824"),
    ("PE-ARE", 1824, AYACUCHO),
    ("PE-PUN", 1824, AYACUCHO),
    ("PE-MOQ", 1824, AYACUCHO),
]
CALLAO = ("Spain: its fortress fell in September 1821; a mutiny gave it back to the royalists in 1824, and they held "
          "out until 23 January 1826")
MADRE = ("Spain: rainforest that Bolivia claimed too, divided in 1909 by Argentina's arbitration and a treaty; a "
         "region of its own since 1912")
# the Caquetá (Japurá) from Colombia's department of Amazonas's western edge to Brazil, by hand: Peru claimed up to it
CAQUETA = [(-74.66, -0.05), (-74.33, -0.12), (-74.24, -0.23), (-73.70, -0.39), (-73.55, -0.52), (-73.33, -0.51), (-73.0, -0.55),
           (-72.75, -0.56), (-72.56, -0.69), (-72.42, -0.56), (-72.17, -0.54), (-72.04, -0.75), (-71.83, -0.81), (-71.72, -0.95),
           (-71.54, -0.94), (-71.51, -1.12), (-71.18, -1.05), (-70.67, -1.40), (-70.31, -1.41), (-70.08, -1.53), (-69.85, -1.20),
           (-69.65, -1.27), (-69.20, -1.20)]
# the Putumayo where Colombia's corridor to the Amazon leaves it, to Brazil, by hand: Leticia's land lies south of it
PUTUMAYO = [(-70.60, -2.42), (-70.36, -2.52), (-70.15, -2.65), (-70.06, -2.71), (-69.76, -2.72), (-69.74, -2.86), (-69.60, -2.96),
            (-69.20, -2.90)]
SOUTH = lambda line, w, e, s: shapely.Polygon(line + [(e, s), (w, s)])


@functools.cache
def _parts():
    return tlkit.map_parts("pe")


@functools.cache
def _names():
    """{region id: name}, from the map's own list."""
    import json
    return {p["id"]: p["name"] for p in json.loads((tlkit.ROOT / "data" / "pe-parts.json").read_text(encoding="utf8"))}


def _own():
    """[(piece id, name, shape, held, props)]: today's Peru, region by region, with Tacna in three."""
    P = _parts()
    out = [(part.lower().replace("-", ""), _names()[part], P[part], [(y, None)], {"from": fr}) for part, y, fr in REGIONS]
    out.append(("pecal", _names()["PE-CAL"], P["PE-CAL"], [(1821, 1824), (1826, None)], {"from": CALLAO}))
    out.append(("pemdd", _names()["PE-MDD"], P["PE-MDD"], [(1824, None)],
                {"as": "Claimed by Peru", "as_to": 1909, "from": MADRE}))
    south = P["PE-TAC"].intersection(cl.south_of_sama())
    tarata = tlkit.polygonal(cl.tarata().intersection(south))
    out += [
        ("petac_n", "Tacna, north of the Sama river", P["PE-TAC"].difference(south), [(1824, None)], {"from": AYACUCHO}),
        ("petac", "Tacna", south.difference(tarata), [(1824, 1880), (1929, None)],
         {"from": "Spain, in 1824, then Chile, which took it in May 1880 and held it until a vote that never came: the "
                  "Treaty of Lima gave it back, on 28 August 1929"}),
        ("tarata", "Tarata", tarata, [(1824, 1880), (1925, None)],
         {"from": "Spain, in 1824, then Chile, which held it from 1880 with Tacna: Peru said the Treaty of Ancón "
                  "didn't cover it, and a ruling by the US president, Calvin Coolidge, returned it on 1 September "
                  "1925"}),
    ]
    return out


def _colombia():
    """Colombia's department of Amazonas: (the land between the Caquetá and the Putumayo, Leticia's corridor)."""
    am = tlkit.admin1("COL", ["Amazonas"])
    leticia = am.intersection(SOUTH(PUTUMAYO, -71.2, -69.2, -4.6))
    return am.intersection(SOUTH(CAQUETA, -75.0, -69.2, -5.0)).difference(leticia), leticia


def pieces():
    own = _own()
    simple = shapely.coverage_simplify([tlkit.polygonal(o[2]) for o in own], 0.01)  # (shared borders stay shared: no seams)
    out = [tlkit.piece(pid, name, g, held, clip=False, tol=0, base=1, **props)
           for (pid, name, _, held, props), g in zip(own, simple)]
    peru = tlkit.union([v for k, v in _parts().items() if k.startswith("PE-")]).buffer(0.005)
    chile = tlkit.map_parts("cl")
    putumayo, leticia = _colombia()
    forces = "Held by Peru's forces"
    for pid, name, shape, held, props in [
        ("tarapaca", "Tarapacá (Iquique)", chile["CL-TA"], [(1824, 1879)],
         {"from": "Spain, in 1824; occupied by Chile in November 1879, for its nitrates, and ceded by the Treaty of "
                  "Ancón (1883)"}),
        ("arica", "Arica", chile["CL-AP"], [(1824, 1880)],
         {"from": "Spain, in 1824; taken by Chile in June 1880. A vote due after ten years was to decide on it, but "
                  "was never held, and the Treaty of Lima (1929) left it to Chile"}),
        ("putumayo", "Between the Caquetá and the Putumayo", putumayo, [(1822, 1930)],
         {"as": "Claimed by Peru",
          "from": "as part of Spain's old province of Maynas; Colombia claimed it too. Around 1900 it was run by Julio "
                  "César Arana's rubber company, which enslaved its Indigenous peoples: an estimated 32,000 to over "
                  "40,000 died. Given up to Colombia by a treaty of 1922, carried out in 1930"}),
        ("leticia", "Leticia and its corridor to the Amazon", leticia, [(1822, 1930), (1932, 1933)],
         {"as": "Held by Peru",
          "from": "Spain: part of its province of Maynas, which Colombia claimed too; Peru founded Leticia in 1867. "
                  "Handed to Colombia in August 1930, seized by armed Peruvians in September 1932, and left to the "
                  "League of Nations in June 1933, which returned it to Colombia in 1934"}),
        ("acre", "Acre", tlkit.admin1("BRA", ["Acre"]), [(1824, 1909)],
         {"as": "Claimed by Peru",
          "from": "by the border that Spain and Portugal agreed in 1777; Bolivia claimed it too, and ceded it to "
                  "Brazil in 1903. Peru's troops had posts on its upper rivers. Given up by the treaty of 1909 with "
                  "Brazil"}),
        ("guayaquil", "Guayaquil and Loja", tlkit.admin1("ECU", ["Guayas", "Santa Elena", "Loja"]), [(1829, 1829)],
         {"as": forces, "from": "Gran Colombia: Loja held in early 1829, and Guayaquil from January to July, in a war "
                                "over the border and Peru's hold on Jaén and Maynas"}),
        ("eloro", "El Oro (Machala)", tlkit.admin1("ECU", ["El Oro"]), [(1829, 1829), (1941, 1942)],
         {"as": forces, "from": "Gran Colombia, for some months in 1829, and Ecuador, in the war of 1941: Peru left it "
                                "after the Rio Protocol of January 1942"}),
    ]:
        out.append(tlkit.piece(pid, name, shape.difference(peru), held, clip=False, tol=0.01, **props))
    return out


def today():
    """Today's border of Peru (the map's own outline), drawn dashed to compare with."""
    g = tlkit.union([v for k, v in _parts().items() if k.startswith("PE-")]).simplify(0.02)
    lines = [list(p.exterior.coords) for p in getattr(g, "geoms", [g]) if p.area > 0.05]
    return tlkit.rounded(shapely.MultiLineString(lines))


F = lambda *fl: {"f": [list(x) for x in fl]}
CHILE = ("cl", "Chile")
COLOMBIA = ("co", "Colombia, since 1861")
ECUADOR_1900 = ("ec-1900", "Ecuador, 1900–2009")
STOPS = [
    (1821, "San Martín declares independence in Lima; Spain's army still holds the highlands", F(("pe-1820", "Peru, "
                                                                                                             "1820–1822"))),
    (1822, "Maynas, Spain's Amazon province, joins Peru; Colombia, then Ecuador, claims it too"),
    (1824, "Bolívar wins at Junín, and Sucre at Ayacucho: Spain's last viceroy surrenders"),
    (1826, "Spain's last soldiers in Peru surrender, in the fortress at Callao", F(("pe-1825", "Peru, 1825–1884"))),
    (1829, "War with Gran Colombia: Peru holds Guayaquil to July; the peace leaves the border vague",
     F(("co-1821", "Gran Colombia, 1821–1831"))),
    (1836, "Peru is split in two and joined with Bolivia in one confederation", F(("pe-bol", "the Peru–Bolivian "
                                                                                             "Confederation, "
                                                                                             "1836–1839"))),
    (1839, "Chile and its Peruvian allies win at Yungay, and the confederation breaks up"),
    (1841, "Peru's invasion of Bolivia fails at Ingavi; the peace of 1842 keeps the old border"),
    (1851, "A treaty with Brazil begins to fix the border in the Amazon, along the Yavarí river"),
    (1867, "Peru founds Leticia, a port on the Amazon"),
    (1879, "The War of the Pacific: Chile takes Tarapacá, Peru's nitrate desert", F(CHILE)),
    (1880, "Chile takes Tacna and Arica, and in January 1881 occupies Lima"),
    (1883, "The Treaty of Ancón cedes Tarapacá; a vote in ten years is to decide Tacna and Arica"),
    (1909, "Treaties with Brazil and Bolivia: Peru drops its claim to Acre and keeps Madre de Dios"),
    (1922, "A treaty promises Colombia the land north of the Putumayo, and Leticia on the Amazon"),
    (1925, "A US ruling returns Tarata from Chile; the vote on Tacna and Arica is never held"),
    (1929, "The Treaty of Lima: Tacna returns to Peru, and Arica stays Chilean", F(("pe-1884", "Peru, 1884–1950"))),
    (1930, "Peru hands Leticia, and its claim north of the Putumayo, to Colombia", F(COLOMBIA)),
    (1932, "Armed Peruvians seize Leticia, and war with Colombia follows"),
    (1933, "The League of Nations takes over Leticia, and in 1934 returns it to Colombia"),
    (1941, "War with Ecuador over the Amazon: Peru occupies El Oro, on the coast", F(ECUADOR_1900)),
    (1942, "The Rio Protocol sets the border with Ecuador, all but a last stretch; Peru leaves El Oro"),
    (1960, "Ecuador declares the Rio Protocol void; the two armies clash again in 1981"),
    (1995, "The Cenepa War with Ecuador, over 78 km of border that was never marked"),
    (1998, "Peace with Ecuador: they agree the last stretch, in the Cóndor mountains"),
]
