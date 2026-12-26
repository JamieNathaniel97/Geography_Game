"""How Brazil's borders and states formed (Timelines.md priority 3, "Brazil": extended "back to the captaincies and the Acre
1903 annexation (B)"), 1534–1988, on Brazil's own map in Learning mode: the land it held beyond today's borders (Colônia do
Sacramento, French Guiana, Uruguay), the land others claimed, and its states forming.

Until 2026-12-26 this was a "parts" timeline that lit each state in the year on its card. Now the states are cut where old
borders ran (SUBS, as New Zealand's regions are), so a state can be Portugal's in part: in 1534 the captaincies were strips
from the coast to the line of the Treaty of Tordesillas, and most of today's Brazil lay beyond it. The years in which a
state became what it is are still its card's (data/br-parts.json), but for Santa Catarina: a captaincy from 1738, not 1821.

"On paper": the captaincies, the treaties' lines and the Dutch colony are drawn as the documents had them. Nearly all of the
land was still its Indigenous peoples', and Europeans held little more than the coast, the big rivers and the mines.

Shapes:
- the 14 captaincies of 1534 after J. P. Cintra, "Reconstruindo o mapa das capitanias hereditárias" (Anais do Museu Paulista
  21(2), 2013), who went back to the grants themselves: the ones in the north ran south from the coast, not west as on the
  map in school books, and the line of Tordesillas is at 48.70° W. (STRIPS: the limits in his Table 9.) A corner of a state
  too small to be a piece of its own goes with the piece next to it.
- states cut by Brazil's municipalities of 2020 (geoBoundaries, from IBGE: tools/fetch_boundaries.py BRA), which still
  follow the rivers and hills that were borders then: Bahia west of the São Francisco (173,000 km²; the district of 1824 is
  given as 183,000); Santa Catarina's highlands (Lages: São Paulo's until 1820), and its west and north, which Paraná ran
  until 1916 (28,000 km², as in the agreement); the Missions, west of the watershed that was the line of 1777.
- by rivers (Natural Earth): the Araguari in Amapá, the Madeira. By parallels: 7°38'45" south, the line of 1777 across the
  Amazon; 8°48' south, where Mato Grosso met Amazonas at the falls of Santo Antônio, so that Porto Velho was in Amazonas
  until 1943.
- Palmas: between the Pepiri-Guaçu and Santo Antônio rivers and the Chapecó and Jangada, as President Cleveland's award names
  them (Foreign Relations of the United States, 1895); Argentina claimed only as far as the Chopim before 1888.
- Pirara (the land that Britain and Brazil left neutral), and the claim north of the Apa: by hand, from descriptions.

Facts and dates from English, Portuguese and Spanish Wikipedia, in my own words, read 2026-12-26: "Captaincies of Brazil",
"Evolução territorial do Brasil", the articles on each captaincy, treaty and border, "Samuel Fritz" (the upper Amazon,
1709–1710), "Comarca do Rio de São Francisco", "Guerra do Contestado", "Litígio territorial do Paraná", "Cuestión de Palmas",
"Território Federal do Guaporé", "Porto Velho". The neutral land in Amapá: proposed by France on 5 July 1841 and accepted by
Brazil (an article on Cunani in the journal Mundos do Trabalho, UFSC); Portuguese Wikipedia's account of it names the wrong
French ruler.

Some changes are shown at the next moment with a caption: Paraíba and Sergipe (1585 and 1590) at 1599; Rio Grande do Norte
under Pernambuco (1701) at 1718; Paraíba under it (1753) at 1760; São Tomé to the crown (1753), Ilhéus (1754) and Porto Seguro
(1761) at 1763. The São Francisco's west bank was in Minas Gerais in 1824–1827, before Bahia.
Not drawn: the Triângulo Mineiro (Goiás's until 1816), southern Minas (São Paulo's until 1764), Dutch Ceará, Sergipe and
Maranhão (held for a few years), Rio Negro as a captaincy of its own (1755), the neutral strip of 1777, Paraguay's armies in
Mato Grosso (1864–1868: on Paraguay's timeline), the west bank of the Paraguay river (Bolivia's claim until 1867), the
territories of Ponta Porã and Iguaçu (1943–1946), Guanabara (1960–1975) and what France claimed west of Amapá.
"""
import functools
import json

import shapely
from shapely.geometry import Polygon, box, shape

import tlkit

TITLE = "How Brazil's borders and states formed"
KIND = "land"
MAP = "br"
GROUP = "country"
SUBJECTS = ["BRA"]
MIN, MAX = 1534, 2024
INTRO = "Drag back through Brazil's history"
WHO, WHOSE = "Brazil", "Brazil's"
WAS = (1822, "Portuguese Brazil", "Portuguese Brazil's")
NOTE = "Approximate: old borders are drawn from treaties and grants. Much of the land was still its Indigenous peoples'."
SPEED = 1100
TWO_LINE = True
BOX = ((-74.5, -35.5), (-34.0, 6.0))  # (as far south as Uruguay, clear of the bar)
UNFORMED = "Not yet a state"
LIT = True
HOLDERS = {}
PARTS = {}
CREDIT = "1534 after J. P. Cintra. Shapes: geoBoundaries (IBGE, CC BY 3.0 IGO), Natural Earth. Flags: Wikimedia Commons."

# ----- the states forming -----
_STATES = {"AC": "Acre", "AL": "Alagoas", "AM": "Amazonas", "AP": "Amapá", "BA": "Bahia", "CE": "Ceará",
           "DF": "the Federal District", "ES": "Espírito Santo", "GO": "Goiás", "MA": "Maranhão", "MG": "Minas Gerais",
           "MS": "Mato Grosso do Sul", "MT": "Mato Grosso", "PA": "Pará", "PB": "Paraíba", "PE": "Pernambuco", "PI": "Piauí",
           "PR": "Paraná", "RJ": "Rio de Janeiro", "RN": "Rio Grande do Norte", "RO": "Rondônia", "RR": "Roraima",
           "RS": "Rio Grande do Sul", "SC": "Santa Catarina", "SE": "Sergipe", "SP": "São Paulo", "TO": "Tocantins"}
UNITS = {
    **_STATES,
    "ND": "Portuguese land not yet granted",
    "AN": "Fernando Álvares de Andrade's captaincy",
    "IT": "Itamaracá",
    "IL": "Ilhéus",
    "PS": "Porto Seguro",
    "ST": "São Tomé",
    "SV": "São Vicente",
    "SA": "Santo Amaro",
    "SN": "Santana",
    "SPA": "land left to Spain by the Treaty of Tordesillas",
    "SB": "land left to Spain, and to Bolivia from 1825",
    "MIS": "Spain's Missions and the land around them",
    "DUT": "New Holland, the Dutch colony",
    "NEU": "land left to neither Brazil nor France",
}
SELF = {f"BR-{k}": k for k in _STATES}
_W = (1534, "~SPA")  # (west of the line of Tordesillas)
_SP = (1709, "SP")  # São Paulo and the Mines: the whole of the interior
_MG = (_SP, (1720, "MG"))
_GO = (_SP, (1748, "GO"))
_TO = (*_GO, (1988, "TO"))
_CE = ((1621, "MA"), (1654, "PE"), (1799, "CE"))
_PB = ((1599, "PB"), (1635, "~DUT"), (1654, "PB"), (1760, "PE"), (1799, "PB"))
_RO = ((1943, None), (1982, "RO"))
_AP = ((1943, None), (1988, "AP"))
# {piece: (state, its name on the state's card, its units)}
SUBS = {
    "AC": ("BR-AC", "Acre", [_W, (1750, "~SB"), (1903, None), (1962, "AC")]),
    "AL": ("BR-AL", "Alagoas", [(1534, "PE"), (1635, "~DUT"), (1654, "PE"), (1817, "AL")]),
    "AM": ("BR-AM", "most of it", [_W, (1710, "PA"), (1850, "AM")]),
    "AM-S": ("BR-AM", "the south (Boca do Acre)", [_W, (1750, "~SB"), (1867, "AM")]),
    "AP": ("BR-AP", "the south (Macapá)", [_W, (1637, "PA"), *_AP]),
    "AP-N": ("BR-AP", "the north (Oiapoque)", [_W, (1637, "PA"), (1841, "~NEU"), (1900, "PA"), *_AP]),
    "BA": ("BR-BA", "the middle (Salvador)", [(1534, "BA")]),
    "BA-N": ("BR-BA", "the north (Juazeiro)", [(1534, "PE"), (1599, "BA")]),
    "BA-S": ("BR-BA", "the south (Ilhéus)", [(1534, "IL"), (1763, "BA")]),
    "BA-P": ("BR-BA", "the far south (Porto Seguro)", [(1534, "PS"), (1763, "BA")]),
    "BA-R": ("BR-BA", "the north-west (Remanso)", [(1534, "PE"), (1824, "BA")]),
    "BA-W": ("BR-BA", "the west (Barreiras)", [(1534, "BA"), (1599, "PE"), (1824, "BA")]),
    "BA-C": ("BR-BA", "the south-west (Carinhanha)", [(1534, "IL"), (1599, "PE"), (1824, "BA")]),
    "CE": ("BR-CE", "the middle (Fortaleza)", [(1534, "CE"), *_CE]),
    "CE-W": ("BR-CE", "the far west (Viçosa do Ceará)", [(1534, "AN"), (1616, "MA"), *_CE[1:]]),
    "CE-E": ("BR-CE", "the east (Aracati)", [(1534, "RN"), *_CE]),
    "CE-S": ("BR-CE", "the south (Crato)", [(1534, "IT"), *_CE]),
    "DF": ("BR-DF", "the Federal District", [(1534, "PS"), *_GO, (1960, "DF")]),
    "ES": ("BR-ES", "Espírito Santo", [(1534, "ES"), (1718, "BA"), (1810, "ES")]),
    "GO": ("BR-GO", "the west (Goiânia)", [_W, *_GO]),
    "GO-N": ("BR-GO", "the north-east (Formosa)", [(1534, "IL"), *_GO]),
    "GO-E": ("BR-GO", "the south-east (Cristalina)", [(1534, "PS"), *_GO]),
    "MA": ("BR-MA", "the middle (São Luís)", [(1534, "MA")]),
    "MA-W": ("BR-MA", "the west (Imperatriz)", [(1534, "ND"), (1616, "MA")]),
    "MA-E": ("BR-MA", "the east (Caxias)", [(1534, "AN"), (1616, "MA")]),
    "MA-S": ("BR-MA", "the south (Balsas)", [(1534, "IT"), (1616, "MA")]),
    "MA-A": ("BR-MA", "the far south (Alto Parnaíba)", [(1534, "PE"), (1616, "MA")]),
    "MG": ("BR-MG", "the middle (Belo Horizonte)", [(1534, "ES"), *_MG]),
    "MG-N": ("BR-MG", "the north (Montes Claros)", [(1534, "PS"), *_MG]),
    "MG-J": ("BR-MG", "the far north (Januária)", [(1534, "IL"), *_MG]),
    "MG-S": ("BR-MG", "the south (Juiz de Fora)", [(1534, "SV"), *_MG]),
    "MG-W": ("BR-MG", "the far west (Ituiutaba)", [_W, *_MG]),
    "MS": ("BR-MS", "Mato Grosso do Sul", [_W, _SP, (1748, "MT"), (1979, "MS")]),
    "MT": ("BR-MT", "Mato Grosso", [_W, _SP, (1748, "MT")]),
    "PA": ("BR-PA", "most of it", [_W, (1616, "PA")]),
    "PA-E": ("BR-PA", "the east (Belém)", [(1534, "ND"), (1616, "PA")]),
    "PB": ("BR-PB", "most of it", [(1534, "IT"), *_PB]),
    "PB-N": ("BR-PB", "the north (Catolé do Rocha)", [(1534, "RN"), *_PB]),
    "PB-S": ("BR-PB", "the south (Monteiro)", [(1534, "PE"), *_PB]),
    "PE": ("BR-PE", "the south (Recife)", [(1534, "PE"), (1630, "~DUT"), (1654, "PE")]),
    "PE-N": ("BR-PE", "the north (Goiana)", [(1534, "IT"), (1630, "~DUT"), (1654, "IT"), (1763, "PE")]),
    "PI": ("BR-PI", "the south (Bom Jesus)", [(1534, "PE"), (1718, "MA"), (1811, "PI")]),
    "PI-M": ("BR-PI", "the middle (Picos)", [(1534, "IT"), (1599, "PE"), (1718, "MA"), (1811, "PI")]),
    "PI-N": ("BR-PI", "the north (Teresina)", [(1534, "AN"), (1616, "MA"), (1811, "PI")]),
    "PR": ("BR-PR", "most of it", [_W, _SP, (1853, "PR")]),
    "PR-E": ("BR-PR", "the coast's edge (Paranaguá)", [(1534, "SV"), _SP, (1853, "PR")]),
    "RJ": ("BR-RJ", "the west (Rio de Janeiro)", [(1534, "SV"), (1565, "RJ")]),
    "RJ-E": ("BR-RJ", "the north-east (Campos)", [(1534, "ST"), (1763, "RJ")]),
    "RN": ("BR-RN", "Rio Grande do Norte", [(1534, "RN"), (1635, "~DUT"), (1654, "RN"), (1718, "PE"), (1817, "RN")]),
    "RO": ("BR-RO", "the middle and south", [_W, _SP, (1748, "MT"), *_RO]),
    "RO-N": ("BR-RO", "the north (Porto Velho)", [_W, (1710, "PA"), (1850, "AM"), *_RO]),
    "RO-W": ("BR-RO", "the west (Extrema)", [_W, (1750, "~SB"), (1867, "AM"), *_RO]),
    "RR": ("BR-RR", "Roraima", [_W, (1750, "PA"), (1850, "AM"), (1943, None), (1988, "RR")]),
    "RS": ("BR-RS", "the east (Porto Alegre)", [_W, (1738, "SC"), (1760, "RS")]),
    "RS-W": ("BR-RS", "the west (São Borja)", [_W, (1709, "~MIS"), (1801, "RS")]),
    "SC": ("BR-SC", "the coast (Blumenau)", [_W, _SP, (1738, "SC")]),
    "SC-E": ("BR-SC", "the coast's edge (Florianópolis)", [(1534, "SN"), _SP, (1738, "SC")]),
    "SC-H": ("BR-SC", "the highlands (Lages)", [_W, _SP, (1820, "SC")]),
    "SC-W": ("BR-SC", "the west and north (Chapecó, Mafra)", [_W, _SP, (1853, "PR"), (1916, "SC")]),
    "SE": ("BR-SE", "the south (Aracaju)", [(1534, "BA"), (1820, "SE")]),
    "SE-N": ("BR-SE", "the north (Propriá)", [(1534, "PE"), (1599, "BA"), (1820, "SE")]),
    "SP": ("BR-SP", "the west (Bauru)", [_W, _SP]),
    "SP-N": ("BR-SP", "the far north (Franca)", [(1534, "ES"), _SP]),
    "SP-C": ("BR-SP", "the north-east (Campinas)", [(1534, "SV"), _SP]),
    "SP-M": ("BR-SP", "the middle (São Paulo)", [(1534, "SA"), _SP]),
    "SP-S": ("BR-SP", "the south coast (Santos)", [(1534, "SV"), _SP]),
    "TO": ("BR-TO", "the west (Gurupi)", [_W, *_TO]),
    "TO-A": ("BR-TO", "the far north (Araguatins)", [(1534, "ND"), *_TO]),
    "TO-N": ("BR-TO", "the north (Araguaína)", [(1534, "IT"), *_TO]),
    "TO-P": ("BR-TO", "the north-east (Pedro Afonso)", [(1534, "PE"), *_TO]),
    "TO-S": ("BR-TO", "the south-east (Porto Nacional)", [(1534, "BA"), *_TO]),
}

# how land that wasn't Brazil's, or wasn't yet a state, was gained (on its card)
GAINS = {
    "west": "Portuguese settlers, slave-raiders, missionaries and troops went far past the line. Spain accepted it in the treaties of 1750 and 1777",
    "mis": "taken from Spain in the short war of 1801",
    "bol": "by the treaty of 1867, in which Bolivia gave up its claim",
    "acre": "from Bolivia, by the treaty of November 1903, for two million pounds and a railway. Peru gave up its claim in 1909",
}
_HOW = {"RS-W": "mis", "AM-S": "bol", "RO-W": "bol", "AC": "acre"}
SUBS = {k: (*v, _HOW.get(k, "west")) if v[2][0] == _W else v for k, v in SUBS.items()}

# ----- the captaincies' limits (Cintra 2013, Table 9: degrees south, and west of Greenwich) -----
_LINE = -48.70  # the Treaty of Tordesillas


def _strip(n, s):  # (from the coast due west to the line)
    return box(_LINE, -s, -28, -n)


def _north(w, e):  # (from the north coast due south to Itamaracá's limit)
    return box(-w, -6.68, -e, 3)


STRIPS = {
    "ND": _north(48.70, 45.25), "MA": _north(45.25, 43.75), "AN": _north(43.75, 40.85), "CE": _north(40.85, 38.46), "RN": _north(38.46, 28),
    "IT": _strip(6.68, 7.81), "PE": _strip(7.81, 10.50), "BA": _strip(10.50, 13.14), "IL": _strip(13.14, 15.65),
    "PS": _strip(15.65, 18.09), "ES": _strip(18.09, 21.0),
    # (from the mouths of the Macaé and the Juqueriquerê the limits ran north-west to a parallel)
    "ST": Polygon([(-43.16, -21.0), (-28, -21.0), (-28, -22.38), (-41.78, -22.38)]),
    "SV": Polygon([(_LINE, -21.0), (-43.16, -21.0), (-41.78, -22.38), (-28, -22.38), (-28, -24.5), (-45.43, -24.5), (-45.43, -23.71), (-46.14, -23.0), (_LINE, -23.0)]),
    "SA": Polygon([(_LINE, -23.0), (-46.14, -23.0), (-45.43, -23.71), (-45.43, -23.86), (_LINE, -23.86)]),
    "SV2": box(_LINE, -25.55, -45.43, -23.86),
    "SN": box(_LINE, -28.34, -45.4, -25.55),
}
# {state: [(piece, its strip or strips), ...]}: what's left is the piece named after the state
CUTS = {
    "CE": [("CE-W", "AN"), ("CE-E", "RN"), ("CE-S", ("IT", "PE"))],
    "GO": [("GO-N", ("IL", "BA")), ("GO-E", ("PS", "ES"))],
    "MA": [("MA-W", "ND"), ("MA-E", "AN"), ("MA-S", "IT"), ("MA-A", "PE")],
    "MG": [("MG-N", "PS"), ("MG-J", "IL"), ("MG-S", ("SV", "ST")), ("MG-W", None)],  # (None: west of the line)
    "PA": [("PA-E", "ND")],
    "PB": [("PB-N", "RN"), ("PB-S", "PE")],
    "PE": [("PE-N", "IT")],
    "PI": [("PI-M", "IT"), ("PI-N", ("AN", "CE"))],
    "PR": [("PR-E", "SV2")],
    "RJ": [("RJ-E", ("ST", "ES"))],
    "SE": [("SE-N", "PE")],
    "SP": [("SP-N", "ES"), ("SP-C", "SV"), ("SP-M", "SA"), ("SP-S", "SV2")],
    "TO": [("TO-A", "ND"), ("TO-N", "IT"), ("TO-P", "PE"), ("TO-S", ("BA", "IL"))],
}

# ----- lines by hand, to pick the municipalities on one side of them (the border then follows the municipalities' own) -----
# the watershed between the Uruguay's rivers and the Jacuí's: the line of 1777. The Missions lay west of it
_1777 = [(-53.85, -27.1), (-53.75, -27.6), (-53.6, -28.2), (-53.65, -28.65), (-53.85, -29.1), (-53.95, -29.55), (-54.2, -29.85),
         (-54.55, -30.25), (-54.2, -30.75), (-54.1, -31.3), (-53.7, -31.6), (-53.35, -31.85), (-52.9, -32.05), (-52.6, -32.6),
         (-52.3, -32.8), (-52.3, -34.2), (-58, -34.2), (-58, -27.1)]
# the Rio do Peixe, from the Uruguay to the Iguaçu: Paraná ran what lay west of it, and these towns further north
_PEIXE = [(-51.87, -27.60), (-51.80, -27.42), (-51.63, -27.35), (-51.52, -27.20), (-51.45, -27.12), (-51.30, -27.08), (-51.17, -27.02),
          (-51.07, -26.90), (-51.01, -26.78), (-51.05, -26.60), (-51.05, -26.45), (-51.08, -26.20), (-54.2, -26.0), (-54.2, -27.6)]
_PARANAS = {"Porto União", "Irineópolis", "Calmon", "Timbó Grande", "Três Barras", "Mafra", "Itaiópolis"}
# the edge of the highlands (the Serra do Mar and the Serra Geral)
_GERAL = [(-49.15, -26.0), (-49.3, -26.35), (-49.75, -26.6), (-50.1, -26.8), (-50.25, -27.2), (-49.95, -27.55), (-49.5, -27.85),
          (-49.35, -28.1), (-49.55, -28.35), (-49.9, -28.65), (-50.1, -29.2), (-50.2, -29.5), (-54.5, -29.5), (-54.5, -26.0)]
# Palmas: south of the Iguaçu and west of the Jangada, in Paraná; west of the Chapecó, in Santa Catarina
_IGUACU = [(-54.7, -25.62), (-54.0, -25.58), (-53.9, -25.50), (-53.6, -25.50), (-53.3, -25.53), (-53.0, -25.56), (-52.7, -25.62),
           (-52.35, -25.62), (-52.15, -25.78), (-51.9, -25.93), (-51.6, -26.0), (-51.3, -26.08), (-51.2, -26.2), (-51.2, -26.9), (-54.7, -26.9)]
_CHAPECO = [(-53.02, -27.3), (-53.0, -27.08), (-52.93, -27.0), (-52.84, -26.92), (-52.79, -26.8), (-52.68, -26.72), (-52.62, -26.62),
            (-52.5, -26.6), (-52.1, -26.6), (-52.0, -26.4), (-54.2, -26.0), (-54.2, -27.3)]
# Pirara: from the Rupununi's head down it to its bend, and north along the hills east of the Ireng
_RUPUNUNI = [(-60.6, 1.9), (-59.45, 2.05), (-59.42, 2.45), (-59.50, 2.82), (-59.52, 3.05), (-59.42, 3.3), (-59.36, 3.62), (-59.28, 3.78),
             (-59.10, 3.93), (-59.28, 4.15), (-59.42, 4.5), (-59.58, 4.82), (-59.85, 5.05), (-60.12, 5.28), (-61.2, 5.3)]


@functools.cache
def _parts():
    return tlkit.map_parts("br")


@functools.cache
def _munis():
    """{state: {name: shape}} of Brazil's 5,570 municipalities (the file doesn't say which state each is in, and names repeat)"""
    fc = json.loads((tlkit.ROOT / "tools" / "downloads" / "br" / "geoboundaries" / "BRA_ADM2.geojson").read_text(encoding="utf8"))
    geoms = shapely.coverage_simplify([tlkit.polygonal(shape(f["geometry"]).buffer(0)) for f in fc["features"]], 0.004)
    own = {k[3:]: g for k, g in _parts().items() if k.startswith("BR-")}
    ids = list(own)
    tree = shapely.STRtree([own[k] for k in ids])
    out = {k: {} for k in ids}
    for f, g in zip(fc["features"], geoms):
        k = ids[tree.query_nearest(shapely.point_on_surface(g))[0]]
        out[k][f["properties"]["shapeName"].strip()] = tlkit.polygonal(g.buffer(0))
    return out


def _side(state, area, also=()):
    """a state's municipalities whose middle is in an area (a list of points, or a shape), or that `also` names; and the rest"""
    area = Polygon(area) if isinstance(area, list) else area
    M = _munis()[state]
    if missing := set(also) - set(M):
        raise KeyError(f"{state}: no municipality {missing}")
    names = {n for n, g in M.items() if n in also or area.contains(shapely.point_on_surface(g))}
    return tlkit.union(*[M[n] for n in names]), tlkit.union(*[g for n, g in M.items() if n not in names])


def _river(name, *b):
    """a river's points in a box (tlkit.river10), from its south end"""
    line = tlkit.river10(name, *b)
    return line if line[0][1] < line[-1][1] else line[::-1]


@functools.cache
def _west_of_madeira():
    line = _river("Madeira", -67, -11, -58, -3)
    return Polygon([*line, (line[-1][0], 0), (-80, 0), (-80, line[0][1])]).buffer(0)


@functools.cache
def sub_shapes():
    own = {k[3:]: g for k, g in _parts().items() if k.startswith("BR-")}
    out = {}

    def cut(whole, name, bits):
        """`whole` cut into [(piece, shape), ...], in order: what's left is `name`, with any specks and thin slivers"""
        rest = whole
        for pid, g in bits:
            bit = tlkit.polygonal(rest.intersection(g))
            out[pid] = tlkit.union(*[p for p in getattr(bit, "geoms", [bit]) if not p.buffer(-0.02).is_empty])
            rest = tlkit.polygonal(rest.difference(out[pid]))
        out[name] = rest

    def halves(state, inside, outside):
        two = tlkit.split(own[state], {"in": inside, "out": outside}, reach=0.1)
        return two["in"], tlkit.union(two["out"], two[None])  # (None: far islands, and the lagoons' edges)

    strips = {k: g for k, g in STRIPS.items()} | {None: box(-80, -60, _LINE, 10)}
    of = lambda s: tlkit.union(*[strips[x] for x in (s if isinstance(s, tuple) else (s,))])  # noqa: E731
    for state, bits in CUTS.items():
        cut(own[state], state, [(pid, of(s)) for pid, s in bits])
    # Bahia: the São Francisco's west bank, and the strips on either side of it
    west = Polygon([*_river("São  Francisco", -46, -18.2, -36, -8), (-36.4, -5), (-50, -5), (-50, -18.3)]).buffer(0)
    left, right = halves("BA", *_side("BA", west))
    cut(left, "BA-W", [("BA-R", of("PE")), ("BA-C", of("IL"))])
    cut(right, "BA", [("BA-N", of("PE")), ("BA-S", of("IL")), ("BA-P", of(("PS", "ES")))])
    # Santa Catarina: Paraná's side, the highlands, the coast and its edge
    out["SC-W"], other = halves("SC", *_side("SC", _PEIXE, also=_PARANAS))
    cut(other, "SC", [("SC-H", _side("SC", _GERAL)[0]), ("SC-E", of("SN"))])
    out["RS-W"], out["RS"] = halves("RS", *_side("RS", _1777))
    # Amapá north of the Araguari (Natural Earth names the whole river after a tributary) and, above its head, Oiapoque
    line = _river("Amapari", -53, 0, -49, 3)[::-1]
    cut(own["AP"], "AP", [("AP-N", tlkit.union(Polygon([*line, (-49.0, 1.2), (-49.0, 6), (line[0][0], 6)]).buffer(0), _munis()["AP"]["Oiapoque"].buffer(0.02)))])
    cut(own["AM"], "AM", [("AM-S", _west_of_madeira().intersection(box(-80, -15, -50, -(7 + 38 / 60 + 45 / 3600))))])
    cut(own["RO"], "RO", [("RO-W", _west_of_madeira()), ("RO-N", box(-70, -8.80, -55, 0))])
    out |= {k: g for k, g in own.items() if k not in out}
    if set(out) != set(SUBS):
        raise SystemExit(f"br: pieces and shapes differ: {sorted(set(out) ^ set(SUBS))}")
    return out


@functools.cache
def lands():
    """{piece: shape} beyond today's borders, and the land claimed on either side of them"""
    from timelines import paraguay
    P, M = _parts(), _munis()
    brazil = tlkit.union(*[g for k, g in P.items() if k.startswith("BR-")]).buffer(0.004)
    abroad = lambda g: tlkit.polygonal(g.difference(brazil))  # noqa: E731
    palmas = tlkit.union(_side("PR", _IGUACU)[0], _side("SC", _CHAPECO, also=["Abelardo Luz"])[0]).buffer(0.03).buffer(-0.03)
    return {
        "colonia": abroad(shapely.Point(-57.80, -34.40).buffer(0.22).intersection(P["T-URY"])),
        "guiana": abroad(P["T-FRA"]),
        "cisplatina": abroad(P["T-URY"]),
        # (north of the line from the Beni's mouth to the Javari's source, and south of the Abunã)
        "abuna": abroad(P["T-BOL"].intersection(Polygon([(-65.40, -10.33), (-73.80, -7.12), (-73.8, -5), (-60, -5), (-60, -10.33)]))),
        "pirara": abroad(P["T-GUY"].intersection(Polygon(_RUPUNUNI))),
        "cotingo": tlkit.polygonal(P["BR-RR"].intersection(tlkit.union(M["RR"]["Uiramutã"], M["RR"]["Normandia"]).buffer(0.02))),
        "amapa": sub_shapes()["AP-N"],
        "palmas": tlkit.polygonal(tlkit.union(P["BR-PR"], P["BR-SC"]).intersection(palmas)),
        "apa": tlkit.polygonal(P["BR-MS"].intersection(paraguay._smooth(paraguay.NORTH))),
        "farrapos": P["BR-RS"],
    }


def pieces():
    L = lands()
    P = lambda pid, name, held, fr, **k: tlkit.piece(pid, name, L[pid], held, clip=False, tol=0.006, **{"from": fr}, **k)  # noqa: E731
    return [
        # (land in dispute: hatched until it was settled)
        P("amapa", "Between the Oyapock and Araguari rivers", [(1841, 1900)],
          "as Portugal's heir, by the Treaty of Utrecht of 1713, which France read differently. In 1841 the two agreed to leave the land to "
          "neither. Gold was found there in the 1890s, and on 15 May 1895 French marines and villagers fought at Amapá. Swiss judges gave Brazil "
          "all of it on 1 December 1900", gone=1, **{"as": "Claimed by Brazil"}),
        P("palmas", "Palmas and Chapecó", [(1881, 1895)],
          "Spain's surveyors had put the border further east, on the Chapecó and Jangada rivers, and Argentina took up their view in 1881. Almost "
          "everyone who had settled there was Brazilian. President Cleveland of the United States, asked to judge, ruled for Brazil on 5 February "
          "1895", gone=1, **{"as": "Claimed by Argentina too"}),
        P("apa", "North of the Apa River", [(1811, 1872)],
          "Paraguay claimed as far as the Blanco and Ivinhema rivers, by Spain's old border with Portugal as it read it. The land was thinly "
          "peopled, mostly by Indigenous peoples. Paraguay gave it up in the treaty of January 1872, two years after losing the war", gone=1,
          **{"as": "Claimed by Paraguay too"}),
        P("cotingo", "Between the Cotingo and Ireng rivers", [(1842, 1904)],
          "Robert Schomburgk, an explorer working for Britain, had marked a border here in 1841. Italy's king, asked to judge, left the land to "
          "Brazil in June 1904", gone=1, **{"as": "Claimed by Britain too"}),
        P("pirara", "Pirara, west of the Rupununi", [(1842, 1904)],
          "the land of the Macushi and other peoples, where Brazil had a post. In 1842 Brazil and Britain agreed to leave it neutral. Italy's "
          "king, asked to judge, gave it to British Guiana in June 1904", gone=1, **{"as": "Claimed by Brazil"}),
        P("farrapos", "Rio Grande do Sul", [(1836, 1845)],
          "a republic that rebel ranchers declared in September 1836. They held much of the countryside, but not Porto Alegre or the port of Rio "
          "Grande. They made peace on 1 March 1845, and were pardoned", gone=1, **{"as": "Claimed by rebels"}),
        # (land beyond today's borders)
        P("colonia", "Colônia do Sacramento", [(1680, 1705), (1716, 1762), (1763, 1777)],
          "founded by the Portuguese in January 1680, across the river from Buenos Aires. Spain took it in 1680, 1705 and 1762, gave it back each "
          "time, and then took it for good in 1777"),
        P("cisplatina", "Uruguay (the Cisplatina province)", [(1821, 1828)],
          "the Banda Oriental, once Spain's. Portugal's army took Montevideo in January 1817 and beat José Artigas's forces in 1820. It rose up in "
          "1825, with Argentina's help, and became independent by the treaty of 27 August 1828"),
        P("guiana", "French Guiana", [(1809, 1817)],
          "France, by troops from Pará with British ships, in January 1809, after Napoleon had invaded Portugal. Given back in November 1817",
          **{"as": "Occupied"}),
        P("abuna", "Between the Abunã and Madeira rivers", [(1867, 1903)],
          "Bolivia, by the treaty of 1867. Given back in 1903, as part of the price of Acre"),
    ]


def today():
    """Today's border of Brazil (the map's own outline), drawn dashed to compare with."""
    return tlkit.outline(tlkit.union(*[g for k, g in _parts().items() if k.startswith("BR-")]), 0.03, 0.01)


F = lambda *fl: {"f": [list(x) for x in fl]}  # noqa: E731
STOPS = [
    (1534, "On paper, Portugal grants 12 nobles strips of land, up to Spain's line", F(("pt-1521", "Portugal, 1534"))),
    (1549, "Salvador is founded, as the capital of all of Portuguese Brazil"),
    (1565, "Rio de Janeiro is founded, to drive out a French colony"),
    (1599, "Natal is founded: the crown now holds Paraíba, Sergipe and Rio Grande too"),
    (1616, "The French have been driven from São Luís. Belém is founded on the Amazon"),
    (1621, "The north becomes a colony of its own, the State of Maranhão"),
    (1630, "The Dutch take Recife and Olinda, for the sugar", F(("wic", "the Dutch West India Company"))),
    (1635, "Dutch rule reaches from Natal to the mouth of the São Francisco"),
    (1637, "Portugal claims Amapá, and Pedro Teixeira sets off up the Amazon to Quito"),
    (1654, "After 24 years, the Dutch give up their last forts, at Recife"),
    (1680, "Portugal founds Colônia do Sacramento, opposite Buenos Aires"),
    (1709, "Gold! A vast new captaincy, São Paulo and the Mines, goes far past the line"),
    (1710, "Portuguese troops drive Spain's missions from the upper Amazon"),
    (1718, "Small captaincies come under bigger ones: Espírito Santo under Bahia"),
    (1720, "Minas Gerais, with its gold mines, splits from São Paulo"),
    (1738, "Santa Catarina becomes a captaincy, with Rio Grande do Sul under it"),
    (1748, "Goiás and Mato Grosso split from São Paulo, after gold is found there"),
    (1750, "By treaty, Spain accepts Portugal's hold on the Amazon and the west"),
    (1760, "Rio Grande do Sul splits off. Paraíba is now under Pernambuco"),
    (1763, "Rio becomes the capital. Ilhéus and Porto Seguro are now part of Bahia"),
    (1777, "Spain takes Colônia for good, and by treaty keeps the Missions"),
    (1799, "Ceará and Paraíba split from Pernambuco"),
    (1801, "In a short war, men from Rio Grande do Sul seize the Missions from Spain"),
    (1809, "Portugal's court, in Rio since fleeing Napoleon in 1808, takes his Guiana"),
    (1810, "Espírito Santo splits from Bahia"),
    (1811, "Piauí splits from Maranhão"),
    (1815, "Brazil is raised to a kingdom, equal to Portugal", F(("pt-1815", "the United Kingdom of Portugal, Brazil and the Algarves"))),
    (1817, "After a revolt in Pernambuco, Alagoas and Rio Grande do Norte split off"),
    (1820, "Sergipe splits from Bahia, and the Lages highlands join Santa Catarina"),
    (1821, "Uruguay is annexed, as the Cisplatina province"),
    (1822, "Independence, with the Portuguese king's son as emperor", F(("br-1822", "the Empire of Brazil"))),
    (1824, "After a revolt, Pernambuco loses its land west of the São Francisco"),
    (1828, "After three years of war, Uruguay becomes independent"),
    (1836, "Rebels in Rio Grande do Sul declare a republic", F(("riograndense", "the Riograndense Republic"))),
    (1841, "France and Brazil leave north Amapá to neither, until they agree a border"),
    (1845, "The rebels of Rio Grande do Sul make peace, and are pardoned"),
    (1850, "Amazonas splits from Pará. Brazil bans the slave trade from Africa"),
    (1853, "Paraná splits from São Paulo", F(("br-1853", "the Empire of Brazil"))),
    (1867, "By treaty, Bolivia gives up its claim to the south of Amazonas"),
    (1872, "After a long war, Paraguay gives up its claim north of the Apa River"),
    (1889, "Soon after slavery ends, the empire falls: Brazil is now a republic", F(("br-1889", "the Republic of Brazil"))),
    (1895, "The US president, asked to judge, rejects Argentina's claim to Palmas"),
    (1900, "Swiss judges give Brazil all of Amapá"),
    (1903, "Brazil buys Acre from Bolivia, after its rubber tappers there rebelled"),
    (1904, "Italy's king, asked to judge, gives Pirara to British Guiana"),
    (1909, "Peru gives up its claim to Acre: the last big border dispute is over"),
    (1916, "Paraná and Santa Catarina share land both had claimed, after a rebellion"),
    (1943, "In wartime, today's Amapá, Roraima and Rondônia become territories"),
    (1960, "Brasília, the new capital, opens in a Federal District cut from Goiás"),
    (1962, "Acre becomes a state"),
    (1979, "Mato Grosso do Sul splits from Mato Grosso"),
    (1982, "Rondônia becomes a state"),
    (1988, "A new constitution: Tocantins, Amapá and Roraima become states"),
]
