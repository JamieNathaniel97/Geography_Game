"""The Cold War's alliances, 1945–1991 (Timelines.md, "C. World stories", 4): a story on the time machine's map.

Shapes: today's countries (data/story-world.json), so the Soviet Union, Yugoslavia and Czechoslovakia are drawn as today's countries in one colour; the two
Germanies, Yemens and Vietnams from their own stories. A country has one colour: its alliance (NATO, the Warsaw Pact) or, from the year it joined, the
Non-Aligned Movement, even where it was close to one side (Cuba and Vietnam to the Soviet Union, Saudi Arabia to the United States). Joining years: the
movement's summits. Not shown: other treaties (Japan, South Korea, Australia with the United States), NATO's part in French Algeria.

Facts: English Wikipedia, in my own words: "Cold War", "Berlin Blockade", "NATO", "Member states of NATO", "Korean War" (about a million soldiers and 1.5 to 3
million civilians dead), "Warsaw Pact", "Berlin Wall" (at least 140 deaths), "Non-Aligned Movement", "Cuban Missile Crisis", "Warsaw Pact invasion of
Czechoslovakia", "Vietnam War", "Soviet–Afghan War" and "Dissolution of the Soviet Union".
"""
import functools

import shapely

import tlkit
from worldstory import WORLD, merge, stop, whole

TITLE = "The Cold War, 1945–1991"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "world", []
MIN, MAX = 1945, 1992
CREDIT = WORLD
NOTE = "Countries are drawn with today's borders. Each has one colour, though some had friends on both sides."

HOLDERS = {
    "nato": {"n": "NATO (from 1949)", "short": "NATO", "col": "#3f6fc4", "note": "The United States and its allies: 12 countries in 1949, 16 by 1982."},
    "warsaw": {"n": "Soviet Union and its allies (the Warsaw Pact, 1955–1991)", "short": "Soviet Union and allies", "col": "#c0453f", "cap": "Moscow"},
    "communist": {"n": "Other countries under communist rule", "short": "Other communist states", "col": "#e09a8a"},
    "nam": {"n": "Non-Aligned Movement (from 1961)", "short": "Non-Aligned", "col": "#5aa865", "note": "Countries that wanted to join neither side, though some leaned one way."},
}
_61, _64, _70, _73, _76, _79, _83 = 1961.68, 1964.76, 1970.69, 1973.68, 1976.63, 1979.68, 1983.18


def _nam(y, codes):
    return whole("nam", codes, y)


_USSR = "RUS UKR BLR EST LVA LTU MDA GEO ARM AZE KAZ UZB TKM KGZ TJK"
ISO = merge(
    whole("nato", "USA CAN GBR FRA BEL NLD LUX DNK T-304 NOR ISL ITA PRT", 1949.26), whole("nato", "GRC TUR", 1952.13), whole("nato", "ESP", 1982.41),
    whole("warsaw", _USSR, 1945, 1991.98), # (each from when communists alone ruled it: Bulgaria's republic of September 1946, Poland's rigged election of January 1947, Hungary in October
    # and Romania in December 1947, Czechoslovakia's coup of February 1948; Yugoslavia was Stalin's ally until they split in June 1948)
    whole("warsaw", "BGR", 1946.7, 1991.5), whole("warsaw", "POL", 1947.05, 1991.5), whole("warsaw", "HUN", 1947.8, 1991.5), whole("warsaw", "ROU", 1947.99, 1991.5), whole("warsaw", "CZE SVK", 1948.15, 1991.5),
    {"ALB": [(1946.03, 1968.7, "warsaw"), (1968.7, 1991.25, "communist")]},
    whole("communist", "CHN", 1949.75), whole("communist", "MNG", 1945), whole("communist", "PRK", 1948.69, 1975.65), _nam(1975.65, "PRK"),
    whole("warsaw", "SRB HRV SVN BIH MKD MNE XKX", 1945.9, 1948.49), whole("communist", "SRB HRV SVN BIH MKD MNE XKX", 1948.49, _61), whole("nam", "SRB BIH MKD MNE XKX", _61), whole("nam", "HRV SVN", _61, 1991.48),
    _nam(_61, "AFG DZA MMR KHM LKA COD CUB CYP EGY ETH ERI GHA GIN IND IDN IRQ LBN MLI MAR NPL SAU SOM SDN SSD SYR TUN"),
    _nam(_64, "BEN BDI CMR CAF TCD LBR LBY KEN MWI MRT NGA COG SEN SLE TZA TGO UGA ZMB JOR KWT LAO"),
    _nam(_70, "BWA GNQ SWZ GAB LSO RWA MYS SGP GUY JAM TTO"), _nam(1971.7, "CHL"), _nam(1971.92, "ARE"),
    _nam(_73, "BFA GMB CIV MDG MUS NER BHR BGD BTN OMN QAT PER MLT"), whole("nam", "ARG", _73, 1991.7),
    _nam(_76, "AGO CPV COM GNB MOZ STP SYC MDV PAN"), _nam(_79, "IRN PAK BOL GRD NIC"), _nam(1980.29, "ZWE"), _nam(1981.72, "BLZ"),
    _nam(_83, "DJI BHS BRB COL ECU LCA SUR VUT"), _nam(1989.68, "VEN"), _nam(1990.22, "NAM"),
)


def _of(story, ids):
    import importlib
    from shapely.geometry import shape
    return tlkit.union(*[tlkit.polygonal(shape(f["geometry"]).buffer(0)) for f in importlib.import_module("timelines." + story).pieces() if f["id"] in ids])


@functools.cache
def pieces():
    P = lambda i, n, g, held: tlkit.piece(i, n, g, held, clip="110", tol=0.03)
    north = tlkit.polygonal(tlkit.country("VNM").intersection(tlkit.box(100, 17.0, 112, 24)))
    south = tlkit.polygonal(tlkit.country("VNM").difference(tlkit.box(100, 17.0, 112, 24)))
    sy = tlkit.polygonal(_of("yemen", {"south"}).intersection(tlkit.country("YEM").buffer(0.05)))
    return [P("frg", "West Germany", _of("germany", {"saar", "z-uk", "z-us", "z-fr", "wberlin"}), [(1955.35, None, "nato")]),
            P("gdr", "East Germany", _of("germany", {"z-su", "eberlin"}), [(1945.5, 1990.75, "warsaw"), (1990.75, None, "nato")]),
            P("nvietnam", "North Vietnam", north, [(1954.55, _76, "communist"), (_76, None, "nam")]),
            P("svietnam", "South Vietnam", south, [(1975.33, _76, "communist"), (_76, None, "nam")]),
            P("nyemen", "North Yemen", tlkit.polygonal(tlkit.country("YEM").difference(sy)), [(_61, None, "nam")]),
            P("syemen", "South Yemen", sy, [(_70, None, "nam")])]


V = tlkit.view
V_EU = V(-10, 36, 42, 66)
V_ALL = V(-30, -30, 125, 65)
V_ATL = V(-125, 10, 45, 70)
STOPS = [
    stop(1947.2, "After the Second World War, the victors fall out. The Soviet army stays in eastern Europe. The United States promises to resist communism.", V_EU,
         [("capital", 37.62, 55.75, "Moscow"), ("city", 13.4, 52.5, "Berlin")]),
    stop(1948.6, "In June 1948 the Soviets close the roads to West Berlin. American and British planes feed the city for almost a year.", V_EU,
         [("battle", 13.4, 52.5, "Berlin")]),
    stop(1949.4, "In April 1949, 12 countries form NATO. An attack on one is an attack on all. In August the Soviet Union tests its first atomic bomb.", V_ATL,
         [("treaty", -77.04, 38.9, "Washington"), ("radiation", 78.0, 50.4, "Semipalatinsk")]),
    stop(1950.7, "China turns communist in 1949. In 1950 North Korea invades the South. The war kills millions, and ends in 1953 near where it began.", V(75, 5, 145, 55),
         [("capital", 116.4, 39.9, "Beijing"), ("battle", 127.0, 37.57, "Seoul")]),
    stop(1955.4, "West Germany joins NATO in May 1955. Days later the Soviet Union and seven allies sign the Warsaw Pact.", V_EU, [("treaty", 21.0, 52.23, "Warsaw")]),
    stop(1961.63, "So many people leave East Germany that it builds a wall through Berlin in August 1961. At least 140 people will die there.", V_EU, [("wall", 13.4, 52.5, "Berlin")]),
    stop(1961.7, "In September 1961, 25 countries that want to join neither side meet in Belgrade: the Non-Aligned Movement. Many have just become independent.", V_ALL,
         [("treaty", 20.46, 44.8, "Belgrade")]),
    stop(1962.81, "In October 1962 the United States finds Soviet nuclear missiles in Cuba. For 13 days the world is close to nuclear war. Then both sides step back.", V(-125, 5, -50, 52),
         [("radiation", -82.8, 22.7, "Cuba"), ("capital", -77.04, 38.9, "Washington")]),
    stop(1968.75, "In August 1968 Warsaw Pact armies crush reforms in Czechoslovakia, the 'Prague Spring'. Albania leaves the pact.", V_EU, [("battle", 14.42, 50.09, "Prague")]),
    stop(1975.4, "The superpowers fight through other people's wars. In Vietnam between one and three million people die before the communist North wins in 1975.", V(75, -10, 145, 45), [("battle", 106.7, 10.78, "Saigon")]),
    stop(1979.99, "In December 1979 the Soviet army enters Afghanistan. It stays for nine years. One to three million Afghans die.", V(35, 5, 95, 58), [("battle", 69.17, 34.53, "Kabul")]),
    stop(1989.9, "Mikhail Gorbachev, Soviet leader from 1985, reforms his country and lets eastern Europe go. In November 1989 the Berlin Wall opens.", V_EU, [("star", 13.4, 52.5, "Berlin")]),
    stop(1991.99, "The Warsaw Pact ends in July 1991, and the Soviet Union in December. The Cold War is over.", V_ALL, [("capital", 37.62, 55.75, "Moscow")]),
]
