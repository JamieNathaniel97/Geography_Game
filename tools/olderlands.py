"""Old states whose shapes in Cliopatria are wrong in the same places each time, put right once, for every story that uses them:

    russia(y)     Russia, 1450–1917: with Ukraine east of the Dnieper from 1667 (the Cossack Hetmanate and Sloboda Ukraine), without Courland before 1795, without
                  Azerbaijan before 1804, and in 1867–1872 without the parts of Central Asia that it took later
    poland(y)     Poland–Lithuania, with its fief Courland to 1795
    austria(y)    Austria from 1806, without Venetia, Dalmatia and the Tyrol while Napoleon had them (1806–1813)
    courland(), left_bank(), venetia(), tyrol()

Provinces: Natural Earth (public domain). Checked against the towns' rulers by year. Facts: English Wikipedia, "Truce of Andrusovo" (the left bank and Kyiv to Russia, 1667),
"Duchy of Courland and Semigallia" (a fief of Poland–Lithuania, 1561–1795), "Russian conquest of Central Asia" (Tashkent 1865, Khujand and Jizzakh 1866, Samarkand 1868, Khiva 1873, Kokand 1876),
"Peace of Pressburg" (Venetia, Istria, Dalmatia and the Tyrol, 26 December 1805), "Russo-Persian War (1804–1813)" (Ganja, January 1804).
"""
import functools

import tlkit
from empirestory import states

A = tlkit.admin1
_cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))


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
    return tlkit.union(A("ITA", ["Udine", "Pordenone", "Treviso", "Vicenza", "Belluno", "Venezia", "Padova", "Verona", "Rovigo"]),
                       A("HRV", ["Istarska", "Zadarska", "Šibensko-Kninska", "Splitsko-Dalmatinska", "Dubrovacko-Neretvanska"]))


@functools.cache
def tyrol():
    return tlkit.union(A("AUT", ["Tirol", "Vorarlberg"]), A("ITA", ["Bozen", "Trento"]))


@functools.cache
def not_yet_1867():
    """What Cliopatria's Russia has from 1868 in Central Asia, and that Russia took later than 1867"""
    return tlkit.union(tlkit.country("TKM"), A("UZB", ["Samarkand", "Kashkadarya", "Surkhandarya", "Navoi", "Karakalpakstan", "Bukhoro", "Khorezm", "Namangan", "Ferghana", "Andijon"]),
                       A("TJK", ["Tadzhikistan Territories", "Dushanbe", "Khatlon", "Gorno-Badakhshan"]), A("KGZ", ["Batken", "Osh", "Jalal-Abad"]))


@functools.cache
def russia(y):
    g = states((1260 if y >= 1721 else 1475, y))
    if 1667 <= y < 1783:
        g = tlkit.union(g, left_bank())
    if 1700 <= y < 1795:
        g = _cut(g, courland())
    if 1796 <= y < 1804:
        g = _cut(g, tlkit.country("AZE"))
    if 1801 <= y < 1829:
        g = _cut(g, A("GEO", ["Samtskhe-Javakheti"]))
    if 1868 <= y < 1873:
        g = _cut(g, not_yet_1867())
    return g


@functools.cache
def poland(y):
    g = states((1070, y))
    return tlkit.union(g, courland()) if 1700 <= y < 1795 else g


@functools.cache
def austria(y):
    g = states((90, y))
    return _cut(g, venetia(), tyrol()) if 1806 <= y < 1814 else g
