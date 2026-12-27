"""Central Europe between the world wars (1919–1939), drawn for the stories that show it, where Cliopatria's shapes are well out:

  Poland (its state 1301): it gives Katowice, Rybnik, Bielsko, Działdowo, Lubawa and Rawicz to Germany, leaves Grodno, Kołomyja and the north-east to
      nobody, and gives Piła, Złotów, Człuchów and Wschowa to Poland.
  Germany (1529): it leaves out the Rhineland that the Allies occupied (Trier, Kaiserslautern, Aachen), which stayed German, until 1930.
  Germany in 1938 (975), and Hungary (741): the Sudetenland and the First Vienna Award are about half as large again as they were.

Built from today's countries (the app's world map), whose borders with Germany in the west and north are those of 1920. The lines across today's countries are by
hand, from the towns on either side (approximate, within about 5 km), after English Wikipedia's articles on the towns and on "Treaty of Versailles", "Upper Silesia
plebiscite" (divided in June 1922), "East Prussian plebiscite", "Posen-West Prussia", "Działdowo", "Peace of Riga", "Kresy", "Vilnius Region", "Munich
Agreement", "Protectorate of Bohemia and Moravia" and "First Vienna Award". Areas: Poland 392,000 km² (388,600 by its census of 1931), Germany 476,000 with its coastal
lagoons (468,800), the Sudetenland 29,700, or 38% of the Czech lands (the sources: 38%), the First Vienna Award 10,600 in Slovakia (10,400).

    poland(y)             Poland in 1920–1938 (before June 1922 without Upper Silesia; without the land it took from Czechoslovakia in 1938)
    germany(y)            Germany in 1920–1937, with the Saar (before June 1922 with all of Upper Silesia)
    german_east()         today's Polish land that was German between the wars;  danzig(), kaliningrad(), memel(), upper_silesia(), vilnius(), riga()
    germany38()           Germany after Munich: with Austria and the Sudetenland;  germany39(): with the Protectorate and Memel too
    sudetenland(), protectorate(), teschen(), award() (Hungary's, November 1938), ruthenia() and strip() (Hungary's, March 1939)
"""
import functools

from shapely import Polygon

import tlkit

# Germany's border with Poland, 1922–1939, from the Baltic to the Oder (Germany lies west of it): west of Wejherowo, Kartuzy, Chojnice, Kamień, Czarnków, Międzychód, Zbąszyń,
# Wolsztyn, Leszno, Rawicz, Odolanów, Ostrzeszów, Kępno, Praszka, Lubliniec, Tarnowskie Góry, Chorzów, Katowice and Rybnik; east of Lębork, Bytów, Człuchów, Złotów, Piła,
# Trzcianka, Międzyrzecz, Babimost, Wschowa, Góra, Milicz, Syców, Namysłów, Byczyna, Olesno, Bytom, Zabrze, Gliwice and Racibórz
WEST = [(18.08, 54.95), (18.08, 54.80), (18.02, 54.73), (17.97, 54.66), (17.93, 54.58), (17.90, 54.50), (17.84, 54.44), (17.74, 54.38), (17.66, 54.28), (17.60, 54.20), (17.62, 54.12), (17.66, 54.06), (17.55, 54.02),
        (17.42, 54.06), (17.30, 54.03), (17.28, 53.95), (17.33, 53.87), (17.36, 53.80), (17.42, 53.76), (17.45, 53.70), (17.44, 53.62), (17.38, 53.56), (17.37, 53.48), (17.33, 53.42), (17.28, 53.36), (17.20, 53.30),
        (17.10, 53.25), (16.98, 53.20), (16.88, 53.14), (16.80, 53.08), (16.72, 53.07), (16.62, 53.01), (16.52, 52.94), (16.40, 52.92), (16.28, 52.90), (16.15, 52.885), (16.03, 52.86), (15.92, 52.80), (15.87, 52.72),
        (15.80, 52.64), (15.76, 52.56), (15.83, 52.47), (15.88, 52.42), (15.89, 52.37), (15.86, 52.30), (15.87, 52.22), (15.93, 52.16), (15.95, 52.09), (16.00, 52.04), (16.08, 51.98), (16.17, 51.93), (16.28, 51.90),
        (16.38, 51.86), (16.42, 51.80), (16.48, 51.76), (16.60, 51.74), (16.70, 51.68), (16.76, 51.60), (16.83, 51.565), (16.95, 51.57), (17.08, 51.60), (17.20, 51.60), (17.32, 51.62), (17.45, 51.60), (17.53, 51.57),
        (17.60, 51.52), (17.70, 51.50), (17.78, 51.44), (17.80, 51.36), (17.84, 51.28), (17.82, 51.20), (17.78, 51.14), (17.88, 51.10), (18.00, 51.15), (18.10, 51.18), (18.17, 51.17), (18.28, 51.13), (18.36, 51.08),
        (18.435, 51.04), (18.50, 51.00), (18.58, 50.95), (18.66, 50.92), (18.66, 50.88), (18.72, 50.83), (18.74, 50.79), (18.66, 50.73), (18.58, 50.69), (18.56, 50.64), (18.62, 50.59), (18.68, 50.575), (18.76, 50.53),
        (18.79, 50.47), (18.80, 50.42), (18.85, 50.39), (18.88, 50.385), (18.93, 50.37), (18.955, 50.35), (18.93, 50.325), (18.87, 50.325), (18.85, 50.29), (18.80, 50.275), (18.74, 50.265), (18.68, 50.25), (18.60, 50.24),
        (18.52, 50.22), (18.44, 50.19), (18.38, 50.14), (18.35, 50.07), (18.33, 50.02), (18.36, 49.98), (18.36, 49.93), (18.30, 49.85)]
# East Prussia's border with Poland, 1920–1939, from the Nogat to Lithuania (East Prussia lies north of it): Malbork, Kwidzyn, Iława, Dąbrówno, Nidzica, Wielbark, Pisz, Ełk, Olecko and Gołdap in it;
# Gniew, Grudziądz, Łasin, Lubawa, Działdowo, Chorzele, Myszyniec, Kolno, Grajewo, Rajgród, Raczki, Filipów and Wiżajny Polish
PRUSSIA = [(19.30, 54.50), (19.25, 54.33), (19.10, 54.10), (18.98, 54.03), (18.93, 53.95), (18.87, 53.90), (18.85, 53.82), (18.86, 53.74), (18.82, 53.69), (18.88, 53.62), (18.95, 53.575), (19.08, 53.57), (19.20, 53.56),
           (19.30, 53.50), (19.33, 53.47), (19.42, 53.465), (19.50, 53.48), (19.58, 53.54), (19.70, 53.56), (19.82, 53.56), (19.90, 53.50), (19.93, 53.42), (19.95, 53.36), (20.08, 53.34), (20.20, 53.32), (20.30, 53.28),
           (20.38, 53.22), (20.50, 53.22), (20.60, 53.28), (20.62, 53.33), (20.72, 53.34), (20.85, 53.31), (20.98, 53.32), (21.10, 53.37), (21.20, 53.43), (21.30, 53.46), (21.42, 53.47), (21.55, 53.49), (21.70, 53.50),
           (21.85, 53.51), (22.00, 53.52), (22.15, 53.54), (22.25, 53.60), (22.36, 53.66), (22.43, 53.68), (22.55, 53.73), (22.62, 53.80), (22.66, 53.88), (22.70, 53.97), (22.65, 54.05), (22.58, 54.12), (22.55, 54.18),
           (22.58, 54.26), (22.66, 54.295), (22.72, 54.31), (22.78, 54.36), (22.79, 54.42)]
# The line of the Peace of Riga across today's Belarus (Poland west of it): Dzisna, Głębokie, Dokszyce, Radoszkowicze, Raków, Stołpce, Nieśwież, Mikaszewicze and Dawidgródek Polish; Połock, Lepel, Pleshchenitsy,
# Zasłaŭje, Minsk, Dzyarzhynsk, Kapyl, Slutsk, Zhytkavichy and Turaŭ Soviet
RIGA = [(27.45, 55.90), (27.45, 55.80), (27.6, 55.80), (27.8, 55.79), (27.95, 55.76), (28.1, 55.68), (28.24, 55.59), (28.32, 55.50), (28.42, 55.40), (28.35, 55.25), (28.28, 55.12), (28.10, 55.02), (28.0, 54.90), (27.95, 54.78),
        (27.85, 54.68), (27.75, 54.55), (27.60, 54.45), (27.50, 54.32), (27.40, 54.20), (27.30, 54.11), (27.18, 54.05), (27.12, 53.95), (27.0, 53.87), (26.97, 53.76), (26.93, 53.65), (26.88, 53.52), (26.95, 53.42),
        (26.93, 53.30), (26.90, 53.15), (26.92, 53.0), (27.05, 52.88), (27.15, 52.75), (27.22, 52.60), (27.28, 52.45), (27.45, 52.35), (27.62, 52.25), (27.58, 52.12), (27.45, 52.0), (27.45, 51.85), (27.40, 51.65), (27.35, 51.45)]
# Poland's side of the line of 1920–1939 in today's Lithuania: Turmantas, Ignalina, Švenčionys, Vilnius, Trakai, Varėna and Druskininkai;
# Zarasai, Utena, Molėtai, Širvintos, Vievis, Daugai and Merkinė stayed Lithuanian
VILNA = Polygon([(26.45, 55.75), (26.2, 55.62), (26.0, 55.5), (25.95, 55.38), (25.8, 55.28), (25.6, 55.15), (25.4, 55.05), (25.15, 54.98), (24.98, 54.92), (24.88, 54.78), (24.75, 54.65), (24.7, 54.52),
                 (24.72, 54.42), (24.6, 54.32), (24.42, 54.24), (24.3, 54.17), (24.1, 54.08), (23.9, 54.06), (23.75, 53.98), (23.7, 53.85), (24.5, 53.7), (26.0, 53.9), (27.0, 54.8), (27.0, 55.7)])
# the land west of the Protectorate's border of 1939 went to Germany in 1938 (clockwise from the west of Plzeň; east to Zaolzie, then along Slovakia)
ZAOLZIE = [(18.34, 49.89), (18.35, 49.85), (18.36, 49.81), (18.40, 49.79), (18.40, 49.77), (18.46, 49.74), (18.50, 49.70), (18.49, 49.66), (18.53, 49.62), (18.58, 49.57), (18.60, 49.52), (18.62, 49.45)]
PROT = Polygon([(13.30, 49.75), (13.30, 49.80), (13.33, 49.90), (13.36, 49.98), (13.42, 50.05), (13.53, 50.08), (13.60, 50.17), (13.62, 50.25), (13.66, 50.31), (13.74, 50.37), (13.83, 50.42), (13.95, 50.45), (14.04, 50.47),
                (14.10, 50.505), (14.16, 50.525), (14.20, 50.50), (14.28, 50.46), (14.36, 50.43), (14.44, 50.39), (14.53, 50.42), (14.60, 50.47), (14.72, 50.50), (14.80, 50.53), (14.90, 50.57), (14.97, 50.60), (15.06, 50.63),
                (15.13, 50.64), (15.20, 50.67), (15.29, 50.69), (15.38, 50.71), (15.45, 50.69), (15.52, 50.65), (15.56, 50.58), (15.64, 50.52), (15.72, 50.50), (15.83, 50.47), (15.93, 50.50), (16.00, 50.53), (16.08, 50.54),
                (16.17, 50.56), (16.27, 50.56), (16.30, 50.51), (16.5, 50.45), (16.5, 50.36), (16.36, 50.37), (16.30, 50.32), (16.31, 50.25), (16.37, 50.18), (16.42, 50.13), (16.50, 50.12), (16.60, 50.10), (16.66, 50.06),
                (16.65, 50.00), (16.60, 49.97), (16.53, 49.93), (16.50, 49.86), (16.42, 49.82), (16.32, 49.80), (16.22, 49.77), (16.17, 49.71), (16.22, 49.66), (16.33, 49.60), (16.45, 49.59), (16.62, 49.59), (16.70, 49.59),
                (16.80, 49.61), (16.80, 49.70), (16.90, 49.73), (17.02, 49.74), (17.12, 49.71), (17.22, 49.68), (17.33, 49.67), (17.42, 49.63), (17.55, 49.59), (17.68, 49.59), (17.80, 49.58), (17.90, 49.55), (17.97, 49.53),
                (18.08, 49.55), (18.16, 49.57), (18.21, 49.61), (18.19, 49.66), (18.15, 49.71), (18.18, 49.77), (18.24, 49.81), (18.25, 49.86), (18.28, 49.885), *ZAOLZIE, (18.7, 49.3), (18.2, 48.8), (17.4, 48.6), (16.98, 48.6),
                (16.97, 48.76), (16.92, 48.82), (16.87, 48.88), (16.86, 48.93), (16.80, 48.97), (16.70, 49.00), (16.60, 49.01), (16.47, 49.04), (16.38, 49.06), (16.28, 49.09), (16.17, 49.04), (16.08, 48.99), (15.93, 48.98),
                (15.78, 48.97), (15.57, 48.97), (15.50, 48.98), (15.47, 49.02), (15.40, 49.04), (15.28, 49.06), (15.15, 49.07), (15.03, 49.06), (14.96, 49.01), (14.90, 48.96), (14.83, 48.92), (14.80, 48.85), (14.74, 48.82),
                (14.62, 48.80), (14.52, 48.80), (14.42, 48.83), (14.37, 48.87), (14.25, 48.91), (14.13, 48.97), (14.05, 49.03), (13.97, 49.03), (13.87, 49.07), (13.76, 49.09), (13.66, 49.13), (13.58, 49.18), (13.48, 49.20),
                (13.38, 49.25), (13.28, 49.30), (13.18, 49.33), (13.08, 49.34), (12.95, 49.36), (12.80, 49.40), (12.78, 49.45), (12.80, 49.49), (12.90, 49.49), (13.05, 49.50), (13.18, 49.55), (13.27, 49.60), (13.33, 49.64), (13.31, 49.70)])
TESCHEN = Polygon([(18.28, 49.895), *ZAOLZIE, (19.0, 49.4), (19.0, 50.0), (18.28, 50.0)])
# south of this line went to Hungary on 2 November 1938: Senec, Galanta, Šurany, Vráble, Levice, Lučenec, Rimavská Sobota, Rožňava, Košice, Uzhhorod and
# Mukachevo; Bratislava, Nitra, Krupina, Dobšiná, Medzev, Trebišov, Michalovce and Vynohradiv stayed
AWARD = Polygon([(17.17, 48.03), (17.18, 48.10), (17.20, 48.14), (17.28, 48.20), (17.38, 48.25), (17.50, 48.25), (17.62, 48.24), (17.72, 48.25), (17.83, 48.24), (17.95, 48.22), (18.07, 48.24), (18.17, 48.24), (18.30, 48.28),
                 (18.42, 48.28), (18.55, 48.28), (18.66, 48.26), (18.78, 48.21), (18.88, 48.16), (18.98, 48.13), (19.10, 48.13), (19.22, 48.14), (19.33, 48.17), (19.43, 48.22), (19.52, 48.31), (19.60, 48.37), (19.72, 48.39),
                 (19.83, 48.42), (19.95, 48.43), (20.05, 48.47), (20.15, 48.56), (20.18, 48.66), (20.30, 48.68), (20.42, 48.71), (20.53, 48.73), (20.66, 48.71), (20.80, 48.65), (20.92, 48.64), (21.03, 48.67), (21.13, 48.74),
                 (21.22, 48.80), (21.32, 48.79), (21.40, 48.72), (21.42, 48.62), (21.50, 48.53), (21.62, 48.47), (21.75, 48.48), (21.88, 48.51), (21.98, 48.57), (22.05, 48.62), (22.15, 48.65), (22.27, 48.66), (22.33, 48.64),
                 (22.37, 48.57), (22.50, 48.48), (22.62, 48.45), (22.70, 48.46), (22.78, 48.44), (22.79, 48.34), (22.77, 48.22), (22.80, 48.12), (22.80, 47.6), (17.1, 47.5)])
STRIP = Polygon([(22.05, 48.62), (22.08, 48.72), (22.10, 48.80), (22.17, 48.90), (22.20, 48.97), (22.15, 49.05), (22.10, 49.13), (22.10, 49.3), (22.8, 49.3), (22.8, 48.5)])
MEMEL = Polygon([(20.9, 55.893), (21.1, 55.893), (21.19, 55.872), (21.25, 55.845), (21.31, 55.81), (21.36, 55.74), (21.38, 55.69), (21.42, 55.62), (21.47, 55.55), (21.57, 55.485), (21.63, 55.42),
                 (21.67, 55.34), (21.8, 55.315), (21.92, 55.31), (22.1, 55.265), (22.2, 55.215), (22.65, 55.1), (22.65, 54.9), (20.9, 54.9)])  # the Klaipėda Region: from Nimmersatt to Smalininkai (Palanga, Kretinga, Gargždai, Švėkšna and Tauragė outside it)
# the part that Lithuania was given in October 1939: Vilnius, Trakai, Švenčionėliai and Varėna, without Švenčionys, Ignalina and Druskininkai
VILNA39 = Polygon([(26.02, 55.5), (26.05, 55.3), (26.0, 55.18), (25.85, 55.0), (25.8, 54.85), (25.72, 54.65), (25.55, 54.48), (25.3, 54.38), (25.0, 54.25), (24.8, 54.1), (24.55, 54.08), (24.3, 54.1),
                           (24.0, 54.3), (24.4, 55.2), (25.6, 55.6)])
UKRAINE = ["L'viv", "Ivano-Frankivs'k", "Ternopil'", "Volyn", "Rivne"]


@functools.cache
def danzig():
    """The Free City of Danzig: from the Baltic to the Vistula and the Nogat; Tczew, Kartuzy and Gdynia outside it"""
    line = [(18.53, 54.47), (18.45, 54.43), (18.42, 54.36), (18.36, 54.29), (18.40, 54.20), (18.50, 54.15), (18.62, 54.15), (18.72, 54.11), (18.82, 54.12), (18.86, 54.05), (18.93, 53.97), (18.98, 54.03), (19.10, 54.10), (19.25, 54.33), (19.30, 54.50)]
    return tlkit.polygonal(tlkit.country("POL").intersection(Polygon(line)))


@functools.cache
def german_east():
    pol = tlkit.country("POL")
    west, east = Polygon(WEST + [(14.0, 49.85), (14.0, 54.95)]), Polygon(PRUSSIA + [(22.79, 54.7), (19.30, 54.7)])
    return tlkit.polygonal(pol.intersection(tlkit.union(west, east)).difference(danzig()))


@functools.cache
def riga():
    """What Poland held of today's Belarus"""
    return tlkit.polygonal(tlkit.country("BLR").intersection(Polygon(RIGA + [(23.0, 51.3), (23.0, 55.9)])))


@functools.cache
def vilnius():
    return tlkit.polygonal(tlkit.country("LTU").intersection(VILNA))


@functools.cache
def _poland():
    own = tlkit.country("POL").difference(tlkit.union(german_east(), danzig()))
    return tlkit.polygonal(tlkit.union(own, riga(), tlkit.admin1("UKR", UKRAINE), vilnius()))


@functools.cache
def upper_silesia():
    """The part of Upper Silesia that Poland got in June 1922 (Katowice, Rybnik, Pszczyna, Tarnowskie Góry and Lubliniec): 3,200 km²"""
    old = Polygon([(18.2, 50.95), (18.72, 50.83), (18.80, 50.80), (18.93, 50.74), (19.03, 50.67), (19.10, 50.55), (19.05, 50.45), (19.07, 50.38), (19.09, 50.30), (19.11, 50.25), (19.16, 50.21), (19.17, 50.16), (19.14, 50.10), (19.11, 50.02), (19.0, 49.94),
                   (18.88, 49.92), (18.75, 49.93), (18.60, 49.95), (18.45, 49.93), (18.2, 49.9)])  # (its old border with Russia's Poland and with Austria: the Liswarta, the Brynica, the Przemsza and the Vistula)
    return tlkit.polygonal(_poland().intersection(old))


def poland(y=1925):
    return _poland() if y >= 1922.45 else tlkit.polygonal(_poland().difference(upper_silesia()))


@functools.cache
def kaliningrad():
    return tlkit.admin1("RUS", ["Kaliningrad"])


@functools.cache
def memel():
    """The Klaipėda (Memel) Region: Germany's until 1920 and from March 1939 to 1945, the Allies' until 1923, then Lithuania's"""
    return tlkit.polygonal(tlkit.country("LTU").intersection(MEMEL))


@functools.cache
def _germany():
    return tlkit.polygonal(tlkit.union(tlkit.country("DEU"), german_east(), kaliningrad()))


def germany(y=1925):
    return _germany() if y >= 1922.45 else tlkit.polygonal(tlkit.union(_germany(), upper_silesia()))


@functools.cache
def protectorate():
    return tlkit.polygonal(tlkit.country("CZE").intersection(PROT))


@functools.cache
def teschen():
    """The land across the Olza from Teschen that Poland took in October 1938 (Karviná, Třinec, Bohumín, Jablunkov)"""
    return tlkit.polygonal(tlkit.country("CZE").intersection(TESCHEN).difference(protectorate()))


@functools.cache
def sudetenland():
    return tlkit.polygonal(tlkit.country("CZE").difference(tlkit.union(protectorate(), teschen())))


@functools.cache
def germany38():
    return tlkit.polygonal(tlkit.union(_germany(), tlkit.country("AUT"), sudetenland()))


@functools.cache
def germany39():
    return tlkit.polygonal(tlkit.union(germany38(), protectorate(), memel()))


@functools.cache
def award():
    """What Hungary got by the First Vienna Award: (the south of Slovakia, the south-west of Transcarpathia)"""
    return tuple(tlkit.polygonal(g.intersection(AWARD)) for g in (tlkit.country("SVK"), ruthenia()))


@functools.cache
def ruthenia():
    return tlkit.polygonal(tlkit.admin1("UKR", ["Transcarpathia"]).difference(tlkit.country("SVK")))


@functools.cache
def strip():
    return tlkit.polygonal(tlkit.country("SVK").intersection(STRIP).difference(AWARD))
