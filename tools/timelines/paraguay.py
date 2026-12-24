"""How Paraguay's borders formed (Timelines.md priority 2, kind B: "1811–1938: independence; the Paraguayan War losses
1870; the Chaco gained 1938"): like Bolivia's and Peru's timelines, on Paraguay's own map, the land Paraguay held or
claimed since Asunción overthrew Spain's governor (1811).

Independence (1811), the republic (1813) and its formal declaration (1842); Candelaria and the Paraná's left bank, held
on and off until 1865; the Paraguayan War (1864–1870): Paraguay's armies in Mato Grosso and Corrientes, then the
country's defeat; the treaties with Brazil (1872) and Argentina (1876), and US president Hayes's ruling on the Chaco
north of the Pilcomayo (1878, carried out in 1879); Bolivia driven from Bahía Negra (1888), the Chaco War (1932–1935)
and the peace of 1938; the Itaipu treaty (1973) and the last agreement with Bolivia (2009).

Shapes: Paraguay's own land is the map's departments. Misiones, Formosa and Corrientes are Argentina's provinces, from
Natural Earth. By hand, on the map's own grey neighbours: the land claimed from Brazil (from the Paraguay river, at the
Blanco's mouth, to the Ivinhema and down it to the Paraná, as published maps of the war draw it: about 64,600 km²,
against the 62,325 km² that the treaty of 1872 gave Brazil), the strip of Misiones along the Paraná, and the land that
Paraguay's armies held in 1864–1868, 1865 and 1935–1938, round the towns the sources name: in Mato Grosso up to the
Taquari river, in Corrientes up to the Santa Lucía, and in Bolivia short of Villamontes, the Parapetí and Ravelo.

Claims: the Chaco, Formosa, inland Misiones and the land beyond the Apa are "Claimed by Paraguay" (hatched) until they
were won or given up. The Chaco's river shore had Paraguayan forts, and most of the rest was no state's in practice, but
the land of its Indigenous peoples. Presidente Hayes turns Paraguay's own in 1879, though Bolivia claimed it until 1938;
Alto Paraguay and Boquerón in 1935, as on Bolivia's timeline.

Not drawn: the wider claims of 1811 (north to the Miranda river, and in the Chaco to the Jaurú); the column that marched
down the Uruguay river to Uruguaiana in 1865; the Allied armies in Paraguay (1869–1876), a caption; Bolivia's advance
in the Chaco (1932); the Isla del Cerrito, Argentina's since 1876; and the Guairá falls, claimed by Brazil too until the
Itaipu dam's lake covered them in 1982.

Death tolls: the Paraguayan War, 7% to 69% of Paraguay's people (English Wikipedia, "Paraguayan War casualties": the
lowest and the highest academic estimates; a million or more people before the war is called absurd there); the Chaco War,
85,000 to 130,000 killed, as on Bolivia's timeline.

Facts from Wikipedia (English and Spanish, in tools/downloads/py/wiki, in my own words; read 2026-12-24):
"Independence of Paraguay", "Independencia del Paraguay", "Paraguay campaign", "History of Paraguay", "Historia del
Paraguay", "José Gaspar Rodríguez de Francia", "Carlos Antonio López"; "Historia de la provincia de Misiones",
"Candelaria, Misiones", "Posadas (Argentina)", "Trinchera de San José"; "Paraguayan War", "Guerra de la Triple Alianza",
"Mato Grosso campaign", "Corrientes campaign", "Siege of Uruguaiana", "Siege of Humaitá", "Campaign of the Hills",
"Battle of Cerro Corá", "Paraguayan War casualties", "Tratado de la Triple Alianza", "Loizaga–Cotegipe Treaty", "Tratado
Machaín-Irigoyen", "Laudo Hayes", "Villa Hayes", "Provincia de Formosa"; "Bahía Negra", "Fuerte Olimpo", "Mennonites in
Paraguay", "Chaco War", "Guerra del Chaco", "Frontera entre Bolivia y Paraguay"; "Guaíra Falls", "Itaipu Dam";
"Flag of Paraguay" and "Bandera del Paraguay".
"""
import functools

import shapely

import tlkit

TITLE = "How Paraguay's borders formed"
KIND = "land"
MAP = "py"
GROUP = "country"
SUBJECTS = ["PRY"]
MIN, MAX = 1811, 2024
INTRO = "Drag back through Paraguay's history"
WHO, WHOSE = "Paraguay", "Paraguay's"
NOTE = ("Approximate: drawn with today's departments and neighbours' provinces, and wartime lines by hand. Most of the "
        "land beyond its rivers was also claimed by Argentina, Bolivia or Brazil.")
SPEED = 1100
TWO_LINE = True
# the lands it lost or claimed lie beyond Paraguay's own map (Coxim to 18.2° S, Goya to 29.3° S, the Ivinhema to 53.5° W)
BOX = ((-63.9, -29.4), (-53.0, -17.8))
CREDIT = "Borders: the map's own and Natural Earth, rivers and wartime lines by hand; approximate. Flags: Wikimedia Commons."
HOLDERS = {}

RISING = "Spain: its governor was overthrown in Asunción on 14–15 May 1811"
DEPARTMENTS = [  # (part, gained from), all from 1811
    ("PY-ASU", "Spain: a rising in the city, on 14–15 May 1811, overthrew its governor. Brazil's army took Asunción on 1 "
               "January 1869, and Allied troops stayed in Paraguay until 1876"),
    ("PY-1", RISING + ". Brazil claimed the land north of the Apa river, its border since 1872"),
    ("PY-2", RISING),
    ("PY-3", RISING + ". Piribebuy, Paraguay's capital for a time in the war, fell to the Allies in 1869"),
    ("PY-4", RISING),
    ("PY-5", RISING),
    ("PY-6", RISING),
    ("PY-7", RISING + ". An army from Buenos Aires had been beaten here, at the Tacuarí river, earlier that year"),
    ("PY-8", RISING),
    ("PY-9", RISING + ". An army from Buenos Aires had been beaten here, at Paraguarí, earlier that year"),
    ("PY-10", RISING),
    ("PY-11", RISING),
    ("PY-12", RISING + ". In the war of 1864–1870 its fortress of Humaitá held the Allies up for more than two years, "
                       "until July 1868"),
    ("PY-13", RISING + ". Its border with Brazil, along the Amambay hills, was set in 1872. The Paraguayan War ended here, "
                       "at Cerro Corá, where President Francisco Solano López was killed on 1 March 1870"),
    ("PY-14", RISING + ". Its border with Brazil, along the Mbaracayú hills to the Guairá falls, was set in 1872; both "
                       "claimed the falls, until the Itaipu dam's lake covered them in 1982"),
]
CLAIM = "Claimed by Paraguay"
ARMY = "Held by Paraguay's army"
CHACO = [  # (part, claimed until, gained from)
    ("PY-15", 1879,
     "Argentina, which claimed the land up to the Verde river, and held its main town, Villa Occidental, from 1869: US "
     "president Rutherford Hayes awarded it to Paraguay on 12 November 1878, and it was handed over on 14 May 1879. "
     "Bolivia claimed it too, until 1938. Most of it was Indigenous peoples' land"),
    ("PY-16", 1935,
     "Bolivia, which claimed it too: won in the Chaco War (1932–1935), and kept by the treaty of 1938. Before the war "
     "Paraguay held the river shore, with Spain's old fort, Fuerte Olimpo, and Bahía Negra from 1888; the rest was "
     "Indigenous peoples' land"),
    ("PY-19", 1935,
     "Bolivia, which claimed it too, and had forts here from 1905: won in the Chaco War (1932–1935), and kept by the "
     "treaty of 1938. Mennonite farmers from Canada had come in 1927; Indigenous peoples had lived here for centuries"),
]

# by hand, to be cut to the land they lie on, with their corners rounded (_smooth). First the claim north of the Apa: from
# the Paraguay river, at the Blanco's mouth, to the Ivinhema, then down it and the Paraná to the Guairá falls
NORTH = [(-58.3, -20.97), (-57.83, -20.97), (-57.30, -21.20), (-56.57, -21.63), (-55.28, -21.80), (-54.47, -21.90),
         (-54.25, -21.95), (-54.04, -21.90), (-53.84, -21.90), (-53.69, -22.05), (-53.59, -22.16), (-53.53, -22.38),
         (-53.49, -22.50), (-53.56, -22.68), (-53.52, -22.80), (-53.63, -22.95), (-53.65, -23.10), (-53.70, -23.27),
         (-53.97, -23.46), (-54.08, -23.80), (-54.09, -23.95), (-54.27, -24.06), (-55.5, -24.6), (-58.6, -24.6)]
# Paraguay's armies north of that: along the Paraguay river, with Coimbra and Corumbá; and inland, by Nioaque and Miranda
# to Coxim, between the Taquari river and the edge of the plateau (the river's land and the claim are cut out of it)
RIVER = [(-58.9, -17.8), (-57.2, -17.8), (-57.1, -18.2), (-57.1, -18.6), (-57.2, -18.95), (-57.0, -19.3), (-57.1, -19.75),
         (-57.3, -20.2), (-57.45, -20.7), (-57.4, -21.2), (-57.4, -21.8), (-58.9, -21.8)]
INLAND = [(-57.6, -19.0), (-57.2, -18.95), (-57.0, -18.75), (-56.6, -18.44), (-56.1, -18.28), (-55.5, -18.22),
          (-55.05, -18.28), (-54.72, -18.38), (-54.62, -18.62), (-55.05, -19.2), (-55.3, -19.8), (-55.4, -20.4),
          (-55.45, -21.0), (-55.35, -21.5), (-55.3, -22.1), (-57.6, -22.1)]
# in Corrientes, 1865: the north, and the land between the Paraná and the Santa Lucía river, down to Goya
PARANA = [(-60.4, -26.8), (-57.5, -26.8), (-57.5, -27.65), (-57.85, -28.0), (-58.2, -28.15), (-58.55, -28.4),
          (-58.72, -28.6), (-58.9, -28.72), (-59.05, -28.95), (-59.1, -29.3), (-60.4, -29.3)]
# the Paraná's left bank: Candelaria, Santa Ana, Loreto, San Ignacio and Corpus; and west to the Tranquera de Loreto
LEFT_BANK = [(-57.0, -26.6), (-55.0, -26.6), (-55.15, -27.0), (-55.35, -27.30), (-55.55, -27.48), (-55.90, -27.68),
             (-56.20, -27.80), (-56.60, -27.80), (-56.95, -27.62)]
# in Bolivia, June 1935: the front from the Pilcomayo, short of Villamontes, to the Parapetí and short of Ravelo
FRONT = [(-62.4, -22.6), (-62.80, -22.13), (-62.84, -21.89), (-62.95, -21.75), (-63.02, -21.55), (-63.32, -21.36),
         (-63.22, -21.00), (-63.15, -20.60), (-63.05, -20.25), (-62.85, -20.00), (-62.50, -19.82), (-62.00, -19.58),
         (-61.30, -19.40), (-60.55, -19.32), (-60.5, -19.8), (-61.50, -21.0)]


@functools.cache
def _parts():
    return tlkit.map_parts("py")


@functools.cache
def _names():
    """{department id: name}, from the map's own list."""
    import json
    return {p["id"]: p["name"] for p in json.loads((tlkit.ROOT / "data" / "py-parts.json").read_text(encoding="utf8"))}


def _smooth(ring, times=2):
    """The area inside a line drawn by hand, its corners rounded (each one cut off a quarter of the way along its sides)."""
    for _ in range(times):
        ring = [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
                for a, b in zip(ring, ring[1:] + ring[:1]) for t in (0.25, 0.75)]
    return shapely.Polygon(ring)


def pieces():
    P = _parts()
    own = [(p, [(1811, None)], {"from": fr}) for p, fr in DEPARTMENTS]
    own += [(p, [(1811, None)], {"as": CLAIM, "as_to": y, "from": fr}) for p, y, fr in CHACO]
    simple = shapely.coverage_simplify([tlkit.polygonal(P[p]) for p, _, _ in own], 0.01)  # (shared borders stay shared)
    out = [tlkit.piece(p.lower().replace("-", ""), _names()[p], g, held, clip=False, tol=0, base=1, **props)
           for (p, held, props), g in zip(own, simple)]
    paraguay = tlkit.union([v for k, v in P.items() if k.startswith("PY-")]).buffer(0.005)
    argentina = lambda name: tlkit.admin1("ARG", [name]).intersection(P["T-ARG"])
    # (neighbours simplified together, so that no seam shows between them)
    together = lambda *gs: shapely.coverage_simplify([tlkit.polygonal(g.difference(paraguay)) for g in gs], 0.01)
    corrientes, brazil, bank = argentina("Corrientes"), P["T-BRA"], _smooth(LEFT_BANK)
    candelaria, misiones = together(argentina("Misiones").intersection(bank), argentina("Misiones").difference(bank))
    north, river, inland = (_smooth(ring).intersection(brazil) for ring in (NORTH, RIVER, INLAND))
    north, river, inland = together(north, river.difference(north), inland.difference(river).difference(north))
    for pid, name, shape, held, props in [
        ("candelaria", "Candelaria, on the Paraná's left bank", candelaria,
         [(1811, 1815), (1821, 1832), (1834, 1865)],
         {"as": "Held by Paraguay",
          "from": "Spain: the land of the Guaraní's old Jesuit missions, left to Paraguay by a treaty with Buenos Aires in "
                  "October 1811. Lost to an ally of José Artigas, Andresito Guacurarí, in 1815, and to Corrientes in "
                  "1832; Paraguay was driven out in October 1865, in the war, and gave it up in the treaty of 1876"}),
        ("tranquera", "The Paraná's shore, west of Posadas", corrientes.intersection(bank), [(1834, 1865)],
         {"as": "Held by Paraguay",
          "from": "Corrientes: a Paraguayan guard post, the Tranquera de Loreto, stood here from 1834. Paraguay was driven "
                  "out in October 1865, in the war"}),
        ("misiones", "Misiones, away from the Paraná", misiones, [(1841, 1865)],
         {"as": CLAIM,
          "from": "by a treaty with Corrientes in 1841, which no government of Argentina accepted. Argentina took all of "
                  "Misiones in the war, in October 1865, and Paraguay gave it up in the treaty of 1876"}),
        ("formosa", "Formosa", argentina("Formosa"), [(1811, 1876)],
         {"as": CLAIM,
          "from": "as part of the Chaco, which Argentina claimed too. Neither ruled it: Paraguay had a few forts on the "
                  "river shore, and the rest was the land of the Qom, the Pilagá and other Indigenous peoples. Given up "
                  "to Argentina in the treaty of 1876"}),
        ("norte", "Between the Apa, Blanco and Ivinhema rivers", north, [(1811, 1872)],
         {"as": CLAIM,
          "from": "by Spain's old border with Portugal, as Paraguay read it; Brazil claimed it too, down to the Apa. It "
                  "was thinly peopled, mostly by Indigenous peoples. Given up to Brazil in the treaty of 1872, two years "
                  "after the war"}),
        ("corumba", "Corumbá and the upper Paraguay river", river, [(1864, 1868)],
         {"as": ARMY,
          "from": "Brazil: its forts and towns on the river fell between 27 December 1864 and January 1865. Brazil took "
                  "Corumbá back in June 1867, but left it in July because of smallpox; Paraguay's troops left for good "
                  "in April 1868"}),
        ("miranda", "Miranda, Nioaque and Coxim", inland, [(1865, 1866)],
         {"as": ARMY,
          "from": "Brazil: taken by columns marching overland, which reached Coxim in April 1865. They had gone when "
                  "Brazil's army came, to Coxim in late 1865 and to Miranda in 1866"}),
        ("corrientes", "Corrientes, along the Paraná", corrientes.intersection(_smooth(PARANA)), [(1865, 1865)],
         {"as": ARMY,
          "from": "Argentina: held from April to the end of October 1865, at first as far south as Goya. A second army "
                  "marched down the Uruguay river and took Uruguaiana, in Brazil, where it surrendered on 18 September"}),
        ("parapeti", "Bolivia's Chaco, up to the Parapetí river", _smooth(FRONT).intersection(P["T-BOL"]), [(1935, 1938)],
         {"as": ARMY,
          "from": "Bolivia, in the last months of the Chaco War: at the ceasefire of June 1935 Paraguay's army stood "
                  "near Villamontes, the Parapetí river and Ravelo. Given back by the peace treaty of 21 July 1938"}),
    ]:
        out.append(tlkit.piece(pid, name, tlkit.polygonal(shape).difference(paraguay), held, clip=False, tol=0.005, **props))
    return out


def today():
    """Today's border of Paraguay (the map's own outline), drawn dashed to compare with."""
    g = tlkit.union([v for k, v in _parts().items() if k.startswith("PY-")]).simplify(0.02)
    lines = [list(p.exterior.coords) for p in getattr(g, "geoms", [g]) if p.area > 0.05]
    return tlkit.rounded(shapely.MultiLineString(lines))


F = lambda *fl: {"f": [list(x) for x in fl]}
BRAZIL = ("br-1853", "the Empire of Brazil, 1853–1889")
ARGENTINA = ("ar-1861", "Argentina, 1861–2010")
URUGUAY = ("uy", "Uruguay, since 1830")
STOPS = [
    (1811, "Asunción overthrows Spain's governor, and Paraguay governs itself",
     F(("py-1811", "Paraguay's first flag, 1811"))),
    (1813, "Paraguay becomes a republic; Francia rules it alone from 1814 to 1840",
     F(("py-1813", "Paraguay, 1812–1842"))),
    (1815, "Candelaria, across the Paraná, is lost to an ally of Uruguay's José Artigas"),
    (1821, "Paraguay takes Candelaria back, and from 1823 trades there with Brazil"),
    (1832, "The Argentine province of Corrientes takes Candelaria"),
    (1834, "Paraguay's army returns, and builds a walled camp at what is now Posadas"),
    (1842, "A congress formally declares independence; Argentina recognises it in 1852",
     F(("py-1842", "Paraguay, 1842–1954"))),
    (1856, "Paraguay and Brazil put off the question of their border for six years"),
    (1864, "After Brazil invades Uruguay, Paraguay seizes a Brazilian ship, and invades Mato Grosso", F(BRAZIL)),
    (1865, "Paraguay invades Corrientes; Argentina, Brazil and Uruguay ally against it", F(ARGENTINA, URUGUAY)),
    (1868, "Paraguay's troops leave Mato Grosso, and Humaitá, its great fortress, falls"),
    (1869, "Brazil's army takes Asunción; President López fights on in the hills"),
    (1870, "The war ends. Paraguay has lost between 7% and 69% of its people: historians disagree"),
    (1872, "A treaty with Brazil: Paraguay gives up the land beyond the Apa river"),
    (1876, "A treaty with Argentina: Paraguay gives up Formosa and Misiones; the Allies' troops leave"),
    (1879, "Argentina hands over the land north of the Pilcomayo, as US president Hayes had ruled"),
    (1888, "Paraguay drives Bolivia out of Bahía Negra, a river port Bolivia founded in 1885"),
    (1927, "Mennonite farmers from Canada settle in the Chaco, home to Indigenous peoples"),
    (1928, "Clashes with Bolivia over forts in the Chaco: war is only just avoided"),
    (1932, "The Chaco War with Bolivia begins, over land thought to hold oil", F(("bo", "Bolivia, since 1851"))),
    (1935, "The war ends with Paraguay holding most of the Chaco: 85,000 to 130,000 killed"),
    (1938, "The peace treaty gives Paraguay three-quarters of the disputed Chaco, and Bolivia the rest"),
    (1973, "The Itaipu dam is agreed with Brazil: in 1982 its lake drowns the disputed Guairá falls"),
    (2009, "Paraguay and Bolivia sign the final agreement on their border in the Chaco"),
]
