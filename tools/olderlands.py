"""Old states whose shapes in Cliopatria are wrong in the same places each time, put right once, for every story that uses them:

    russia(y)     Russia, 1450–1917: with Ukraine east of the Dnieper from 1667 (the Cossack Hetmanate and Sloboda Ukraine), without Courland before 1795, without
                  Azerbaijan before 1804 or Batumi before 1878, and in 1867–1872 without the parts of Central Asia that it took later; with Kamchatka from 1700, its line
                  of forts on the Irtysh (Pavlodar, Semey, Oskemen) from 1720, and Chukotka beyond the 180° line from 1778
    poland(y)     Poland–Lithuania, with its fief Courland to 1795
    habsburg(y)   the Habsburgs' lands, 1700–1805: with Milan only in 1714–1795, and without Tuscany (a branch of the family had
                  it), Modena, Genoa and the rest of Italy, which the source gives them; Parma theirs in 1735–1748
    austria(y)    Austria from 1806, without Venetia, Dalmatia and the Tyrol while Napoleon had them (1806–1813), and without Tuscany, Parma and Modena, which came back in 1814
                  as states of their own
    courland(), left_bank(), venetia(), tyrol(), other_italy()

Provinces: Natural Earth (public domain). Checked against the towns' rulers by year. Facts: English Wikipedia, "Truce of Andrusovo" (the left bank and Kyiv to Russia, 1667),
"Duchy of Courland and Semigallia" (a fief of Poland–Lithuania, 1561–1795), "Russian conquest of Central Asia" (Tashkent 1865, Khujand and Jizzakh 1866, Samarkand 1868, Khiva 1873, Kokand 1876),
"Peace of Pressburg" (Venetia, Istria, Dalmatia and the Tyrol, 26 December 1805), "Russo-Persian War (1804–1813)" (Ganja, January 1804), "Duchy of Milan" (Austria's 1714–1796),
"Grand Duchy of Tuscany" (the House of Lorraine's from 1737; restored in 1814), "Duchy of Parma" (Austria's 1735–1748; Marie Louise's from 1814), "Treaty of Campo Formio" (October 1797); "Kamchatka Peninsula" (Atlasov, 1697; forts from about 1700),
"Semey" (1718), "Pavlodar" and "Oskemen" (1720), "Batumi" (Ottoman until 1878), "Chukchi people" (peace with Russia, 1778).
"""
import functools

from shapely import Polygon

import tlkit
from empirestory import states

A = tlkit.admin1
_cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
# Stettin (Szczecin) and the mouths of the Oder: Swedish from 1648 to 1720 (Cliopatria gives them to Prussia, or to nobody); and Schleswig, a fief of the
# Danish crown and no part of Germany until 1864 (north of the Eider, with Fehmarn)
STETTIN = Polygon([(13.62, 53.62), (13.85, 53.45), (14.15, 53.4), (14.3, 53.2), (14.45, 53.2), (14.6, 53.3), (14.75, 53.4), (14.92, 53.55), (14.75, 53.75), (14.75, 53.95), (14.6, 54.05), (14.2, 54.05), (13.95, 53.8)])
SCHLESWIG = Polygon([(7.8, 54.33), (8.9, 54.31), (9.66, 54.31), (10.1, 54.34), (10.2, 54.42), (10.9, 54.42), (11.0, 54.4), (11.35, 54.38), (11.4, 54.55), (10.2, 55.12), (7.8, 55.12)])

LOMBARD = ["Varese", "Como", "Lecco", "Sondrio", "Milano", "Monza e Brianza", "Bergamo", "Brescia", "Pavia", "Lodi", "Cremona", "Mantova"]
VENETIAN = ["Udine", "Pordenone", "Treviso", "Vicenza", "Belluno", "Venezia", "Padova", "Verona", "Rovigo"]


@functools.cache
def left_bank():
    """Ukraine east of the Dnieper, with Kyiv"""
    return A("UKR", ["Sumy", "Kharkiv", "Poltava", "Chernihiv", "Kiev City"])


@functools.cache
def courland():
    """The duchy of Courland and Semigallia: Latvia west and south of the Daugava"""
    lva = tlkit.country("LVA")
    return _cut(tlkit.polity(1070, 1700).intersection(lva), tlkit.polity(1070, 1770).buffer(0.03).intersection(tlkit.box(25.6, 55.5, 29, 58)))


@functools.cache
def venetia():
    """Venice's old lands, and Ragusa: Austria's 1797–1805 (Ragusa's not), then Napoleon's to 1813"""
    return tlkit.union(A("ITA", VENETIAN),
                       A("HRV", ["Istarska", "Zadarska", "Šibensko-Kninska", "Splitsko-Dalmatinska", "Dubrovacko-Neretvanska"]))


@functools.cache
def other_italy(but=()):
    """Italy without Lombardy, Venetia, Gorizia, Trieste and the South Tyrol; and without the provinces named in `but`"""
    return A("ITA", [n for n in tlkit.admin1_names("ITA") if n not in LOMBARD + VENETIAN + ["Gorizia", "Trieste", "Trento", "Bozen", *but]])


@functools.cache
def lombardy():
    return A("ITA", LOMBARD)


@functools.cache
def tyrol():
    return tlkit.union(A("AUT", ["Tirol", "Vorarlberg"]), A("ITA", ["Bozen", "Trento"]))


@functools.cache
def not_yet_1867():
    """What Cliopatria's Russia has from 1868 in Central Asia, and that Russia took later than 1867"""
    return tlkit.union(tlkit.country("TKM"), A("UZB", ["Samarkand", "Kashkadarya", "Surkhandarya", "Navoi", "Karakalpakstan", "Bukhoro", "Khorezm", "Namangan", "Ferghana", "Andijon"]),
                       A("TJK", ["Tadzhikistan Territories", "Dushanbe", "Khatlon", "Gorno-Badakhshan"]), A("KGZ", ["Batken", "Osh", "Jalal-Abad"]))


@functools.cache
def chukotka():
    """Siberia's end beyond the 180° line, which Cliopatria's Russia stops at (without Wrangel Island, claimed only in the 1900s)"""
    return tlkit.polygonal(tlkit.country("RUS").intersection(tlkit.box(-180, 60, -168.9, 70.5)))


@functools.cache
def kamchatka():
    return tlkit.polygonal(states((1260, 1735)).intersection(tlkit.box(154.5, 50.5, 165, 61.5)))


@functools.cache
def irtysh():
    """The right bank of the Irtysh between Omsk and the Altai, held by a line of forts"""
    return tlkit.polygonal(tlkit.union(tlkit.country("KAZ"), tlkit.country("RUS")).intersection(Polygon([
        (73.2, 55.1), (74.3, 54.3), (75.3, 53.5), (76.9, 52.2), (77.4, 51.75), (78.0, 51.15), (78.5, 50.7), (79.3, 50.5), (80.2, 50.33), (81.1, 50.2), (82.0, 49.95), (82.6, 49.88),
        (83.6, 50.3), (82.6, 51.3), (80.5, 51.6), (78.5, 53.2), (76.0, 54.6), (73.5, 55.3)])))


@functools.cache
def russia(y):
    g = states((1260 if y >= 1721 else 1475, y))
    if 1700 <= y < 1735:
        g = tlkit.union(g, kamchatka())
    if 1720 <= y < 1849:
        g = tlkit.union(g, irtysh())
    if y >= 1778:  # (the year of its peace with the Chukchi, never beaten in war)
        g = tlkit.union(g, chukotka())
    if 1667 <= y < 1783:
        g = tlkit.union(g, left_bank())
    if 1700 <= y < 1795:
        g = _cut(g, courland())
    if 1796 <= y < 1804:
        g = _cut(g, tlkit.country("AZE"), tlkit.polygonal(tlkit.country("AZE").buffer(0.1).intersection(tlkit.box(48.7, 38.3, 51, 41.7))))  # (with its shore)
    if 1801 <= y < 1829:
        g = _cut(g, A("GEO", ["Samtskhe-Javakheti"]))
    if 1801 <= y < 1878.5:
        g = _cut(g, A("GEO", ["Ajaria"]))
    if 1868 <= y < 1873:
        g = _cut(g, not_yet_1867())
    if 1800 <= y < 1869.87:  # (the Caspian's south-east coast: Krasnovodsk was founded in November 1869)
        g = _cut(g, tlkit.box(52.5, 37, 54.5, 42.2))
    return g


@functools.cache
def poland(y):
    g = states((1070, y))
    return tlkit.union(g, courland()) if 1700 <= y < 1795 else g


@functools.cache
def habsburg(y):
    g = _cut(states((524, y)), other_italy(("Parma", "Piacenza") if 1735 <= y < 1749 else ()))
    return g if 1714 <= y < 1796 else _cut(g, lombardy())


@functools.cache
def austria(y):
    g = states((90, y))
    if 1806 <= y < 1814:
        return _cut(g, venetia(), tyrol(), tlkit.country("MNE"))
    return _cut(g, other_italy()) if y < 1859 else g
