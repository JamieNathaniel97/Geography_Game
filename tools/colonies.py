"""Colonies, 1763–2002: which country ruled which land, and when, for the stories of the colonial empires, whose shapes in Cliopatria are often well out (it gives Britain a third of
Libya in 1920, Prussia's king Prague in 1740 and Spain's king Austria in 1545; and it leaves out Natal, Hanoi, West Sumatra and Suriname's border).

Built from today's countries (the app's world map) and their provinces (Natural Earth, public domain), as most colonial borders are today's; the few that aren't (Spain's zones in Morocco, the
British parts of Togo and Cameroon, Jubaland, Kandy) are by hand or from the stories that already draw them. Before about 1900 a colony's inland parts are added in the years when they were
taken, by province: approximate. Dates are the start of real rule (a conquest, a treaty with the ruler, a protectorate), not of a claim on a map: checked against English Wikipedia's articles
on each colony (their fact boxes, December 2026).

    held("britain", 1902.4)       the land it ruled then: britain france portugal spain germany italy belgium netherlands
    land("NGA:Lagos+Ogun @btogo -SWZ o3.4,6.5,0.3")    a shape: countries, provinces of one, the shapes named here, less what has a minus, and dots (lon, lat, radius)

Checked against about 300 towns and their rulers by year, and for land given to two powers at once (only the New Hebrides, which Britain and France ran together).
"""
import functools

import shapely
from shapely import Point, Polygon

import tlkit

C = lambda *a: tlkit.union(*map(tlkit.country, a))


@functools.cache
def A(iso, names):
    """Provinces of a country ("Lagos+Ogun"; _ for a space), out to its borders on the app's map"""
    where = C("SOM") if iso in ("SOM", "SOL") else C(iso)
    return tlkit.polygonal(tlkit.admin1(iso, [n.replace("_", " ") for n in names.split("+")]).intersection(where))


def _in(iso, *pts):
    return tlkit.polygonal(C(iso).intersection(Polygon(pts)))


def _in_any(isos, *pts):
    return tlkit.polygonal(C(*isos).intersection(Polygon(pts).buffer(0)))


# ----- the shapes that aren't today's countries or provinces -----

@functools.cache
def _morocco():
    from timelines import morocco
    return morocco.lands()


@functools.cache
def _south_africa():
    from timelines import southafrica
    return southafrica.lands()


sahara = lambda: _morocco()["ws"]
rio_de_oro = lambda: tlkit.polygonal(sahara().intersection(tlkit.box(-18, 20, -8, 26.13)))  # (Spain's protectorate of 1884–1885, from Cape Blanc to Cape Bojador: "Spanish Sahara")
french_morocco = lambda: _morocco()["french"]
spanish_north = lambda: tlkit.union(*[_morocco()[k] for k in ("north", "rif_core", "rif_west")])
tangier = lambda: _morocco()["tang"]
cape_juby = lambda: _morocco()["tarf"]
ifni = lambda: tlkit.union(_morocco()["ifni"], _morocco()["town"])
morocco = lambda: _morocco()["mor"]


def somalia():
    """Italian Somaliland (Natural Earth's Somalia, without Somaliland)"""
    from timelines import ethiopia
    return tlkit.polygonal(C("SOM").intersection(tlkit.admin1("SOM", ethiopia.SOMALIA)))


dodecanese = lambda: tlkit.polygonal(C("GRC").intersection(tlkit.box(26.2, 35.3, 28.4, 37.5)))
somaliland = lambda: tlkit.polygonal(C("SOM").difference(somalia()))
# (west of the river Juba: British until 1925, then Italian)
jubaland = lambda: _in("SOM", (40.8, -2.3), (42.0, -2.3), (42.85, -0.7), (42.6, -0.24), (42.72, 0.3), (42.75, 1.0), (42.55, 1.7), (42.28, 2.34), (42.2, 3.1), (42.55, 3.8), (42.07, 4.17), (40.8, 4.6))
# (German Togo's west: Ho, Hohoe, Kpandu, Kete Krachi, Bimbilla and Yendi were in it; Salaga, Tamale and Bawku weren't)
btogo = lambda: _in("GHA", (0.85, 6.15), (0.40, 6.32), (0.18, 6.70), (0.0, 7.3), (-0.2, 7.8), (-0.25, 8.6), (-0.35, 9.0), (-0.25, 9.6), (-0.15, 10.2), (-0.05, 10.55), (0.2, 10.65), (1.5, 10.65), (1.5, 6.15))
# (German Cameroon's edge in today's Nigeria: Mubi, Ganye, Gembu, Bama and Dikwa were in it; Yola, Jalingo and Maiduguri weren't)
kamnga = lambda: _in("NGA", (10.6, 7.05), (11.0, 7.35), (11.55, 8.0), (11.75, 8.6), (12.3, 8.65), (12.65, 9.0), (13.0, 9.4), (12.95, 10.0), (13.05, 10.45), (13.3, 10.9), (13.4, 11.6), (13.6, 12.2), (14.3, 12.7), (15, 12), (14, 7), (11, 6))
kandy = lambda: A("LKA", "Mahanuvara+Mātale+Nuvara_Ĕliya+Badulla+Mŏṇarāgala+Kægalla+Ratnapura+Kuruṇægala+Anurādhapura+Pŏḷŏnnaruva")
goa = lambda: A("IND", "Goa")
# (Cambodia's north-west, and its north, were Siam's until 1904–1907)
siamese_cambodia = lambda: _in("KHM", (102, 11.9), (102.9, 12.1), (103.6, 12.7), (104.3, 13.2), (105.0, 13.4), (105.9, 13.2), (106.6, 14.0), (106.6, 15), (102, 15))
papua = lambda: A("PNG", "Central+Gulf+Western+Milne_Bay+Northern+National_Capital_District+Southern_Highlands")
german_guinea = lambda: tlkit.polygonal(C("PNG").difference(papua()))
neukamerun = lambda: tlkit.polygonal(tlkit.polity(469, 1913).intersection(C("GAB", "COG", "CAF", "TCD")).difference(Point(9.5, 0.35).buffer(0.45)))
south_yemen = lambda: _yemen("south")
bechuanaland_south = lambda: tlkit.polygonal(C("BWA").intersection(tlkit.box(19, -28, 30, -22)))
# (the north of the regions of Kayes and Koulikoro, with Nioro: the Tukulor empire's until 1891; not the town of Kayes, on the Senegal)
nioro = lambda: tlkit.polygonal(A("MLI", "Kayes+Koulikoro").intersection(tlkit.box(-12.4, 14.62, -6, 16.5)))
_NILE = [(31.76, 5.22), (31.72, 5.11), (31.6, 4.81), (31.5, 4.58), (31.52, 4.24), (31.61, 4.05), (31.86, 3.8), (32.02, 3.61), (31.96, 3.56), (31.81, 3.52), (31.69, 3.49), (31.6, 3.33), (31.51, 3.12), (31.38, 2.9), (31.44, 2.75), (31.42, 2.62), (31.48, 2.4)]
# (the Lado Enclave, between the Nile, 5° 30′ N and 30° E, in today's South Sudan and Uganda: leased to King Leopold II of the Belgians for his lifetime)
lado = lambda: _in_any(("SSD", "UGA"), (30, 5.5), (31.76, 5.5), *_NILE, (31.3, 2.15), (30.9, 2.0), (30, 2.0))
# (the "Duck's Beak", between the Logone and the Chari: German until 1911, when France got it in return for Neukamerun)
ducks_beak = lambda: _in("TCD", (14.9, 12.13), (15.08, 12.08), (15.25, 11.7), (15.6, 11.2), (16.2, 10.85), (16.72, 10.5), (17.0, 10.0), (15.0, 10.0), (14.6, 11.0))
# (the Chittagong Hill Tracts: the East India Company had Chittagong itself from 1760, but took the hills in 1860)
hill_tracts = lambda: _in("BGD", (91.55, 23.05), (91.75, 22.95), (91.88, 22.85), (91.95, 22.7), (92.06, 22.6), (92.12, 22.45), (92.12, 22.3), (92.15, 22.1), (92.2, 21.9), (92.25, 21.2), (93, 21), (93, 24), (91.5, 24))
timbuktu_town = lambda: tlkit.polygonal(A("MLI", "Timbuktu").intersection(tlkit.box(-7, 14, 0, 17.6)))
algeria47 = lambda: tlkit.polygonal(tlkit.polity(443, 1847).intersection(C("DZA")))
algeria90 = lambda: tlkit.polygonal(tlkit.polity(442, 1890).intersection(C("DZA")))
algeria02 = lambda: tlkit.polygonal(tlkit.polity(442, 1902).intersection(C("DZA")))
# (Rupert's Land, the Hudson's Bay Company's by its charter of 1670: the land whose rivers run to the bay)
ruperts_land = lambda: _in("CAN", (-64.3, 60.6), (-65, 58.8), (-64.2, 55.2), (-67, 52.9), (-71, 52.4), (-74, 50.9), (-76, 49.2), (-79.5, 48.3), (-82.5, 48.2), (-85.5, 49.8), (-89, 49.7), (-90.6, 48.6), (-92.5, 48.2),
                                    (-95.2, 48.9), (-114, 48.9), (-114.7, 51), (-116.3, 52.4), (-113.5, 54), (-110, 54.6), (-107, 56), (-104, 57), (-101, 58.6), (-98, 60.2), (-96, 62.2), (-94, 64.5), (-90, 66.3), (-85, 66), (-79, 64), (-72, 63))


def indian_reserve():
    """The land from the thirteen colonies to the Mississippi (with the colonies themselves: take those away): Britain's by treaty in 1763, but kept for its Native nations by a royal proclamation"""
    from usalands import lands
    return lands(0.05)["orig"]


# (Portugal's Zambezi valley: Quelimane, Sena and Tete)
zambezi = lambda: _in("MOZ", (36.2, -18.4), (37.2, -18.0), (36.9, -17.5), (35.6, -17.3), (34.9, -16.9), (34.0, -15.8), (33.4, -15.6), (33.1, -16.2), (33.7, -16.9), (34.6, -17.6), (35.2, -18.2))


@functools.cache
def _yemen(which):
    from shapely.geometry import shape

    from timelines import yemen
    return tlkit.polygonal(C("YEM").intersection(tlkit.union(*[tlkit.polygonal(shape(f["geometry"]).buffer(0)) for f in yemen.pieces() if f["id"] == which])))


SHAPES = {k: v for k, v in list(globals().items()) if callable(v) and getattr(v, "__module__", "") == __name__ and k not in ("C", "A") and not k.startswith("_")}

ROWS = """
britain 1816-1889.6 o-16.6,13.45,0.25
britain 1889.6-1965.13 GMB
britain 1787.4-1896.65 o-13.1,8.4,0.3
britain 1896.65-1961.32 SLE
britain 1821-1874.56 o-1.25,5.15,0.3 o-0.2,5.6,0.3
britain 1874.56-1957.18 GHA:Central+Western+Eastern+Greater_Accra+Volta -@btogo
britain 1896.05-1957.18 GHA:Ashanti+Brong_Ahafo -@btogo
britain 1898-1957.18 GHA:Northern+Upper_East+Upper_West -@btogo
britain 1914.65-1957.18 @btogo
britain 1861.6-1960.75 NGA:Lagos
britain 1885.42-1960.75 NGA:Delta+Bayelsa+Rivers+Akwa_Ibom+Cross_River
britain 1886.5-1960.75 NGA:Anambra+Kogi
britain 1893-1960.75 NGA:Ogun+Oyo+Osun+Ondo+Ekiti
britain 1897.1-1960.75 NGA:Edo+Kwara+Niger
britain 1900-1960.75 NGA:Benue+Nassarawa+Federal_Capital_Territory+Abia+Imo+Enugu+Ebonyi+Plateau+Taraba+Adamawa -@kamnga
britain 1902.2-1960.75 NGA:Kaduna+Bauchi+Gombe
britain 1903.25-1960.75 NGA:Kano+Katsina+Kebbi+Sokoto+Zamfara+Jigawa+Borno+Yobe -@kamnga
britain 1916.2-1961.42 @kamnga
britain 1916.2-1961.75 CMR:Nord-Ouest+Sud-Ouest
britain 1882.7-1922.16 EGY
britain 1898.7-1956 SDN SSD -@lado%1898-1910.44
britain 1884.6-1960.49 @somaliland
britain 1888.7-1895.5 KEN:Coast
britain 1895.5-1963.95 KEN
britain 1894.5-1962.77 UGA -@lado%1894-1910.44
britain 1895.5-1925.5 @jubaland
britain 1890.85-1963.95 TZA:Kaskazini-Unguja+Zanzibar_South_and_Central+Zanzibar_West+Kaskazini-Pemba+Kusini-Pemba
britain 1916.7-1961.94 TZA
britain 1891.4-1964.51 MWI
britain 1891.4-1964.81 ZMB
britain 1890.7-1980.29 ZWE:Harare+Manicaland+Mashonaland_Central+Mashonaland_East+Mashonaland_West+Masvingo
britain 1893.9-1980.29 ZWE
britain 1885.24-1966.75 @bechuanaland_south
britain 1890.5-1966.75 BWA
britain 1868.2-1966.76 LSO
britain 1902.42-1968.68 SWZ
britain 1806.03-1910.41 sa:cape+cape1734+cape1769+cape1788
britain 1819.8-1910.41 sa:ceded
britain 1824-1910.41 sa:karoo
britain 1843.35-1910.41 sa:natal
britain 1847.96-1910.41 sa:kaffraria+ne+namaqua
britain 1871.8-1910.41 sa:griqualand
britain 1877.28-1881.59 sa:zar
britain 1879.7-1910.41 sa:transkei
britain 1885.24-1910.41 sa:bechuanaland
britain 1887.37-1910.41 sa:zululand
britain 1895.4-1910.41 sa:kznrest
britain 1900.4-1910.41 sa:ofs
britain 1900.67-1910.41 sa:zar+nieuwe
britain 1910.41-1931.94 ZAF
britain 1915.52-1931.94 NAM
britain 1878.2-1915.52 o14.55,-22.95,0.3
britain 1810.9-1968.19 MUS
britain 1810.9-1976.49 SYC
britain 1659-2003 T-654
britain 1878.53-1960.62 CYP
britain 1800.7-1964.72 MLT
britain 1839.05-1904 o45.0,12.9,0.35
britain 1904-1967.92 @south_yemen
britain 1899.06-1961.46 KWT
britain 1916.85-1971.67 QAT
britain 1892.2-1971.92 ARE
britain 1861.4-1971.62 BHR
britain 1918.9-1932.75 IRQ
britain 1920-1946.4 JOR
britain 1917.95-1948.37 PSE ISR
britain 1858.6-1947.62 IND BGD PAK:Punjab+Sind+K.P.+F.C.T.+Azad_Kashmir -@goa -IND:Nagaland+Manipur+Mizoram+Arunachal_Pradesh+Sikkim -@hill_tracts -o79.75,11.95,0.25
britain 1860-1947.62 BGD
britain 1876.9-1947.62 PAK:Baluchistan
britain 1887.96-1965.56 MDV
britain 1890.9-1947.62 IND PAK -@goa -o79.75,11.95,0.25
britain 1826.15-1948.01 MMR:Rakhine+Tanintharyi
britain 1852.97-1948.01 MMR:Ayeyarwady+Bago+Yangon+Mon+Kayin
britain 1886-1948.01 MMR
britain 1796.15-1815.2 LKA -@kandy
britain 1815.2-1948.09 LKA
britain 1819.1-1963.71 SGP
britain 1786.6-1957.66 MYS:Pulau_Pinang
britain 1824.3-1957.66 MYS:Melaka
britain 1874.1-1957.66 MYS:Perak+Selangor+Negeri_Sembilan+Kuala_Lumpur+Putrajaya
britain 1885.9-1957.66 MYS:Johor
britain 1888-1957.66 MYS:Pahang
britain 1909.52-1957.66 MYS:Kedah+Perlis+Kelantan+Terengganu
britain 1888.45-1963.71 MYS:Sarawak+Sabah+Labuan
britain 1888.7-1984 BRN
britain 1842.66-1997.5 T-344
britain 1898.5-1930.75 o122.1,37.4,0.3
britain 1829.4-1931.94 AUS
britain 1840.1-1931.94 NZL
britain 1884.85-1931.94 @papua
britain 1914.7-1931.94 PNG NRU
britain 1914.65-1931.94 WSM
britain 1874.78-1970.77 FJI
britain 1893.2-1978.52 SLB
britain 1906.8-1980.58 VUT
britain 1900.4-1970.42 TON
britain 1892.4-1979.53 KIR
britain 1870.55-1931.94 CAN
britain 1931.94-1949.25 CAN:Newfoundland_and_Labrador
britain 1801-1922.93 IRL
britain 1655.4-1962.6 JAM
britain 1670-1973.52 BHS
britain 1627-1966.92 BRB
britain 1763-1974.1 GRD
britain 1763-1979.82 VCT
britain 1763-1978.84 DMA
britain 1803.5-1979.14 LCA
britain 1632-1981.83 ATG
britain 1623-1983.72 KNA
britain 1797.1-1962.66 TTO
britain 1862.35-1981.72 BLZ
britain 1814-1870 @guiana_coast
britain 1870-1966.4 GUY
britain 1670-2003 T-660 T-500 T-092 T-136 T-796 T-060
britain 1833-2003 T-238
britain 1941.3-1952.7 ERI
britain 1943.1-1951.98 LBY -@fezzan
britain 1941.15-1950.25 @somalia

france 1659-1855 o-16.3,16.1,0.3 o-17.2,14.8,0.25
france 1855-1887 SEN:Dakar+Thiès+Louga+Saint-Louis+Matam
france 1887-1960.47 SEN
france 1904.8-1960.91 MRT
france 1885.5-1958.75 GIN:Boffa+Boke+Conakry+Coyah+Dubréka+Forécariah+Fria+Télimélé
france 1891.3-1958.75 GIN:Siguiri+Dinguiraye+Kouroussa+Kankan+Mandiana+Kérouané+Kissidougou+Faranah+Kindia
france 1896.9-1958.75 GIN:Dabola+Dalaba+Gaoual+Koubia+Koundara+Labé+Lélouma+Mali+Mamou+Pita+Tougué
france 1898.75-1958.75 GIN
france 1883.1-1891 MLI:Bamako+Koulikoro+Kayes -@nioro
france 1891-1960.47 MLI:Bamako+Koulikoro+Kayes
france 1890.3-1960.47 MLI:Ségou
france 1893.35-1960.47 MLI:Mopti
france 1894-1960.47 @timbuktu_town
france 1898.35-1960.47 MLI:Sikasso
france 1899-1960.47 MLI:Gao
france 1904.8-1960.47 MLI
france 1889-1960.6 CIV:Sud-Comoé+Lagunes+Sud-Bandama+Bas-Sassandra+Agnéby
france 1898.75-1960.6 CIV
france 1897.2-1960.6 BFA
france 1883.3-1960.58 BEN:Ouémé+Littoral+Plateau
france 1894-1960.58 BEN:Atlantique+Zou+Mono+Kouffo+Collines
france 1897.5-1960.58 BEN
france 1899.6-1960.59 NER:Dosso+Niamey+Tillabéri+Tahoua+Maradi+Zinder
france 1904.9-1960.59 NER
france 1900.3-1960.61 TCD:Barh_El_Gazel+Chari-Baguirmi+Guéra+Hadjer-Lamis+Kanem+Lac+Logone_Occidental+Logone_Oriental+Mandoul+Mayo-Kebbi_Est+Mayo-Kebbi_Ouest+Moyen-Chari+Tandjilé+Ville_de_N'Djamena -@neukamerun%1911.9-1914.7 -@ducks_beak%1900-1911.9
france 1909.45-1960.61 TCD:Ouaddaï+Sila+Wadi_Fira+Batha+Salamat
france 1913.9-1960.61 TCD:Borkou+Ennedi+Tibesti
france 1889.5-1960.62 CAF:Bangui+Ombella-M'Poko -@neukamerun%1911.9-1914.7
france 1894.6-1960.62 CAF -@neukamerun%1911.9-1914.7
france 1843-1885.15 o9.7,0.4,0.4
france 1885.15-1960.62 GAB COG:Bouenza+Brazzaville+Kouilou+Lékoumou+Niari+Plateaux+Pointe_Noire+Pool -@neukamerun%1911.9-1914.7
france 1891-1960.62 COG -@neukamerun%1911.9-1914.7
france 1916.2-1960 CMR -CMR:Nord-Ouest+Sud-Ouest
france 1914.65-1960.32 TGO
france 1895.75-1960.48 MDG
france 1884.5-1977.49 DJI
france 1886.4-1975.51 COM
france 1830.5-1839 o3.0,36.6,0.4 o-0.6,35.6,0.35 o7.6,36.8,0.3
france 1839-1857 @algeria47
france 1857-1900 @algeria90
france 1900-1902.4 @algeria02
france 1902.4-1962.51 DZA
france 1881.36-1956.22 TUN
france 1912.25-1956.17 @french_morocco
france 1920.56-1946.29 SYR
france 1920.56-1939.5 TUR:Hatay
france 1920.56-1943.9 LBN
france 1862.45-1954.55 @cochin_east
france 1867.5-1954.55 @cochin
france 1863.6-1953.86 KHM -@siamese_cambodia
france 1907.25-1953.86 KHM
france 1884.45-1954.55 VNM
france 1893.76-1953.81 LAO
france 1853.73-2003 T-540
france 1842.7-2003 T-258
france 1887-2003 T-876
france 1816-2003 T-666 T-663 T-652 T-France_overseas -T-652%1816-1878.2 -o45.15,-12.83,0.4%1816-1841.3
france 1816-1954.84 o79.75,11.95,0.25
france 1906.8-1980.58 VUT
france 1943.1-1951.98 @fezzan

portugal 1850-1885.15 AGO:Luanda+Bengo+Cuanza_Norte+Benguela+Namibe
portugal 1885.15-1975.86 AGO:Luanda+Bengo+Cuanza_Norte+Benguela+Namibe+Cabinda+Zaire+Uíge+Huíla+Cuanza_Sul
portugal 1890.9-1975.86 AGO:Huambo+Bié+Malanje
portugal 1891.4-1975.86 AGO:Lunda_Norte+Lunda_Sul
portugal 1904.9-1975.86 AGO
portugal 1531-1891.4 @zambezi o40.65,-15.05,0.5 o34.85,-19.9,0.35 o35.4,-23.85,0.35 o32.5,-25.9,0.35
portugal 1891.4-1975.48 MOZ:Zambezia+Tete+Sofala+Manica+Inhambane+Maputo+Nampula+Cabo_Delgado
portugal 1895.96-1975.48 MOZ
portugal 1588-1886.4 o-15.6,11.9,0.3
portugal 1886.4-1974.69 GNB
portugal 1462-1975.51 CPV
portugal 1470-1975.53 STP
portugal 1702-1975.93 TLS
portugal 1510.9-1961.97 @goa
portugal 1557-1999.97 T-446

spain 1511-1898.95 CUB T-630
spain 1861.2-1865.5 DOM
spain 1571-1898.95 PHL
spain 1858.4-1968.78 GNQ:Bioko_Norte+Bioko_Sur
spain 1900.5-1968.78 GNQ
spain 1884.99-1904.76 @rio_de_oro
spain 1904.76-1976.15 @sahara
spain 1912.9-1956.27 @spanish_north
spain 1940.45-1945.78 @tangier
spain 1916.57-1958.3 @cape_juby
spain 1934.26-1969.5 @ifni

germany 1884.52-1914.65 TGO @btogo
germany 1884.53-1889.9 CMR:Littoral+Sud-Ouest
germany 1889.9-1893.9 CMR:Littoral+Sud-Ouest+Sud+Ouest+Nord-Ouest+Centre
germany 1893.9-1916.2 CMR @kamnga
germany 1893.9-1911.9 @ducks_beak
germany 1911.9-1914.7 @neukamerun
germany 1884.65-1915.52 NAM -o14.55,-22.95,0.3
germany 1890.85-1916.7 TZA -TZA:Kaskazini-Unguja+Zanzibar_South_and_Central+Zanzibar_West+Kaskazini-Pemba+Kusini-Pemba
germany 1899-1916.4 RWA BDI
germany 1884.85-1914.7 @german_guinea
germany 1885.8-1914.75 MHL
germany 1888.75-1914.85 NRU
germany 1899.5-1914.78 FSM PLW
germany 1900.2-1914.65 WSM
germany 1898.2-1914.85 o120.2,36.2,0.35

belgium 1885.15-1960.5 COD
belgium 1897.13-1910.44 @lado
belgium 1916.4-1962.5 RWA BDI

italy 1882.5-1890 o42.7,13.0,0.35
italy 1885.1-1890 o39.4,15.6,0.4
italy 1890-1941.3 ERI
italy 1889.3-1941.15 SOM:Bari+Nugaal+Mudug+Galguduud
italy 1892.7-1941.15 SOM:Banaadir+Shabeellaha_Hoose+Shabeellaha_Dhexe+Jubbada_Hoose+Jubbada_Dhexe -@jubaland
italy 1908.3-1941.15 @somalia -@jubaland
italy 1925.5-1941.15 @jubaland
italy 1950.25-1960.5 @somalia
italy 1911.77-1912.8 o13.2,32.7,0.5 o14.25,32.5,0.35 o20.1,32.0,0.5 o22.6,32.7,0.35 o23.9,32.0,0.35
italy 1912.8-1914.9 LBY
italy 1914.9-1923 o13.2,32.7,0.6 o20.1,32.0,0.6 o14.3,32.5,0.4 o22.6,32.7,0.4
italy 1923-1931 LBY -LBY:Al_Kufrah
italy 1931-1943.1 LBY
italy 1936.35-1941.35 ETH
italy 1939.27-1943.7 ALB
italy 1940.62-1941.2 @somaliland
italy 1912.35-1943.7 @dodecanese

netherlands 1816.6-1942.18 IDN:Banten+Jakarta_Raya+Jawa_Barat+Jawa_Tengah+Jawa_Timur+Yogyakarta+Maluku+Maluku_Utara+Sulawesi_Utara+Bangka-Belitung @makassar @kupang
netherlands 1819.4-1942.18 o100.4,-0.95,0.4
netherlands 1822-1942.18 IDN:Kalimantan_Barat
netherlands 1823.8-1942.18 IDN:Sumatera_Selatan
netherlands 1825.2-1942.18 IDN:Bengkulu
netherlands 1830-1942.18 IDN:Kepulauan_Riau
netherlands 1837.7-1942.18 IDN:Sumatera_Barat
netherlands 1844.3-1942.18 IDN:Kalimantan_Timur
netherlands 1849.4-1942.18 @north_bali
netherlands 1856.8-1942.18 IDN:Lampung
netherlands 1858.1-1942.18 IDN:Riau+Jambi
netherlands 1859.3-1942.18 IDN:Nusa_Tenggara_Timur
netherlands 1860.45-1942.18 IDN:Kalimantan_Selatan+Kalimantan_Tengah
netherlands 1865-1942.18 IDN:Sumatera_Utara
netherlands 1874.1-1904 o95.4,5.5,0.35
netherlands 1894.9-1942.18 IDN:Nusa_Tenggara_Barat
netherlands 1898.5-1942.18 IDN:Papua+Papua_Barat
netherlands 1904-1942.18 IDN:Aceh
netherlands 1906-1942.18 IDN
netherlands 1945.9-1949.99 IDN:Banten+Jakarta_Raya+Jawa_Barat+Kalimantan_Barat+Kalimantan_Selatan+Kalimantan_Tengah+Kalimantan_Timur+Sulawesi_Barat+Sulawesi_Selatan+Sulawesi_Tengah+Sulawesi_Tenggara+Sulawesi_Utara+Gorontalo+Maluku+Maluku_Utara+Bali+Nusa_Tenggara_Barat+Nusa_Tenggara_Timur+Papua+Papua_Barat
netherlands 1949.99-1962.75 IDN:Papua+Papua_Barat
netherlands 1667.6-1799 @suriname
netherlands 1816.15-1975.9 SUR
netherlands 1636-2003 T-533 T-531 T-534 T-Caribbean_Netherlands
"""
guiana_coast = lambda: tlkit.polygonal(tlkit.polity(4, 1820).intersection(C("GUY")))
suriname = lambda: C("SUR")
makassar = lambda: tlkit.polygonal(A("IDN", "Sulawesi_Selatan").intersection(tlkit.box(119, -6, 120.6, -4.4)))
kupang = lambda: tlkit.polygonal(C("IDN").intersection(tlkit.box(123.3, -11.2, 125.3, -9)))
north_bali = lambda: tlkit.polygonal(A("IDN", "Bali").intersection(tlkit.box(114, -8.32, 116, -8)))
fezzan = lambda: tlkit.polygonal(A("LBY", "Sabha+Murzuq+Ghat+Wadi_al_Hayaa+Ash_Shati'+Ghadamis").difference(tlkit.box(9, 31.05, 12.3, 34)))  # (Nalut, in the north of today's Ghadamis, was Tripolitania's)


@functools.cache
def _vietnam(*ids):
    from shapely.geometry import shape

    from timelines import vietnam
    return tlkit.union(*[tlkit.polygonal(shape(f["geometry"]).buffer(0)) for f in vietnam.pieces() if f["id"] in ids])


# (the French took the east of Cochinchina, with Saigon, in 1862, and the west in 1867)
cochin = lambda: tlkit.polygonal(C("VNM").intersection(tlkit.box(103, 8, 107.6, 12.0)).difference(tlkit.box(107.2, 11.3, 109, 13)))
cochin_east = lambda: tlkit.polygonal(cochin().intersection(Polygon([(106.0, 12.2), (106.2, 11.0), (106.3, 10.3), (106.8, 9.9), (108, 10), (108, 12.2)])))
SHAPES.update({k: v for k, v in list(globals().items()) if callable(v) and getattr(v, "__name__", "") == "<lambda>" and k != "C"})
SHAPES["somalia"] = somalia


@functools.cache
def token(t):
    if t.startswith("@"):
        return SHAPES[t[1:]]()
    if t.startswith("o"):
        x, y, r = map(float, t[1:].split(","))
        return Point(x, y).buffer(r)
    if t.startswith("sa:"):
        return tlkit.polygonal(tlkit.union(*[_south_africa()[k] for k in t[3:].split("+")]).intersection(C("ZAF")))
    if ":" in t:
        return A(*t.split(":", 1))
    return C(t.replace("_", " "))


@functools.cache
def land(spec, y=None):
    """A shape: see the top. (-@neukamerun%1911.9-1914.7: taken away only in those years)"""
    plus, minus = [], []
    for t in spec.split():
        less, t = t.startswith("-"), t.lstrip("-")
        t, _, when = t.partition("%")
        if when and not (y is not None and float(when.split("-")[0]) <= y < float(when.split("-")[1])):
            continue
        (minus if less else plus).append(token(t))
    g = tlkit.union(*plus)
    return tlkit.polygonal(g.difference(tlkit.union(*minus))) if minus else g


def rows():
    for line in ROWS.strip().splitlines():
        if line:
            who, when, spec = line.split(" ", 2)
            a, b = when.split("-")
            yield who, float(a), float(b), spec


@functools.cache
def held(who, y):
    """The colonies that `who` ruled in year y (a decimal: 1902.4), as one shape. Its own country isn't in it."""
    got = [land(spec, y if "%" in spec else None) for w, a, b, spec in rows() if w == who and a <= y < b]
    return tlkit.union(*got) if got else Polygon()
