"""The French colonial empire, 1608–1977 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: France (with its overseas departments) from the world map. New France: Cliopatria's (state 985) is only a scatter of forts, so the St Lawrence valley and Acadia
are drawn from today's provinces, and the huge claims round the Great Lakes and the Mississippi by hand, hatched. From 1830 Cliopatria's French Africa (442), Algeria (443) and
Indochina (451), with today's countries for the mandates and for 1920 to 1962. Napoleon's empire in Europe isn't part of this story.

Facts: English Wikipedia, in my own words: "French colonial empire", "List of largest empires" (11.5 million km² in 1920), "New France", "Haitian Revolution", "French conquest of
Algeria", "First Indochina War", "Battle of Dien Bien Phu", "Algerian War", "Year of Africa" (17 countries in 1960, 14 of them French).
"""
import functools

import shapely

import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The French colonial empire, 1608–1977"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["france"]
MIN, MAX = 1608, 1978
CREDIT = _CREDIT
NOTE = "Borders are approximate. Much of the land was claimed long before it was controlled."

HOLDERS = {
    "france": {"n": "France and its colonies", "short": "France", "col": colour(20), "years": "1608–1977", "cap": "Paris",
               "note": "Including protectorates such as Morocco and Tunisia, and lands run for the League of Nations and the UN after 1919."},
    "claim": {"n": "Claimed by France", "short": "Claimed by France", "col": colour(20), "light": True, "hatch": True, "years": "to 1763 (Louisiana again 1800–1803)",
              "note": "Home to many Native American nations. The French had only forts and trading posts here."},
    "haiti": {"n": "Haiti", "short": "Haiti", "col": "#a8343a", "years": "independent since 1804", "cap": "Port-au-Prince",
              "note": "France made Haiti pay a huge sum from 1825, for the property, including people, that slave owners had lost."},
}


@functools.cache
def pieces():
    C = lambda *a: tlkit.union(*map(tlkit.country, a))
    A = tlkit.admin1
    less = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    home = C("FRA")
    quebec = tlkit.polygonal(tlkit.union(A("CAN", ["Québec"]), A("CAN", ["New Brunswick"])).intersection(tlkit.box(-75.5, 44.5, -64, 49.6)))
    # (roughly the land round the Great Lakes and the Mississippi that France claimed)
    claim = shapely.Polygon([(-64, 50.4), (-72, 51), (-78, 50.5), (-85, 50), (-92, 49.5), (-98, 48.5), (-104, 47), (-105, 43), (-103, 38), (-99, 34), (-94, 32), (-93.8, 28.5),
                             (-88.6, 28.5), (-88.2, 33.5), (-85, 36), (-81, 39.5), (-79, 42), (-76, 44), (-74, 45), (-71, 45.3), (-69, 47.3), (-64, 47)]).buffer(1).buffer(-2).buffer(1)
    isles = C("HTI")
    af = lambda y: states((442, y))
    africa = C("DZA", "TUN", "MAR", "MRT", "SEN", "MLI", "GIN", "CIV", "BFA", "BEN", "NER", "TCD", "CAF", "COG", "GAB", "CMR", "TGO", "MDG", "DJI", "COM")
    freed60 = C("MRT", "SEN", "MLI", "CIV", "BFA", "BEN", "NER", "TCD", "CAF", "COG", "GAB", "CMR", "TGO", "MDG", "GIN", "MAR", "TUN")
    indo = tlkit.polygonal(states((451, 1941)).intersection(tlkit.box(99, 7, 112, 25)))
    mand = C("SYR", "LBN")
    return cells([
        (1608, {"france": home, "claim": quebec}), (1697, {"france": tlkit.union(home, quebec, isles), "claim": less(claim, quebec)}),
        (1763.1, {"france": tlkit.union(home, isles)}), (1804, {"france": home, "haiti": C("HTI")}),
        (1848, {"france": tlkit.union(home, states((443, 1847)))}), (1887, {"france": tlkit.union(home, af(1890), indo)}), (1900, {"france": tlkit.union(home, af(1902), indo)}),
        (1920, {"france": tlkit.union(home, africa, indo, mand)}), (1954.4, {"france": tlkit.union(home, africa, indo)}),
        (1960.9, {"france": tlkit.union(home, less(africa, freed60.buffer(0.02)))}), (1962.6, {"france": tlkit.union(home, C("DJI", "COM"))}), (1977.5, {"france": home}),
    ], HOLDERS, tol=0.05, tiny=0.05)


V = tlkit.view
V_ATL = V(-98, 0, 10, 58)
V_NA = V(-100, 14, -52, 54)
V_AFR = V(-20, -28, 56, 52)
V_ALL = V(-20, -28, 112, 52)
V_IND = V(95, 5, 113, 25)
PARIS = (2.35, 48.86)
STOPS = [
    stop(1608.5, "Samuel de Champlain founds Québec in 1608. The French trade furs with Native nations such as the Huron and the Algonquin.", V_ATL,
         [("city", -71.2, 46.81, "Québec"), ("capital", *PARIS, "Paris")]),
    stop(1697, "France claims a vast part of North America. But its richest colony is Saint-Domingue, today's Haiti: sugar, grown by enslaved Africans.", V_NA,
         [("city", -71.2, 46.81, "Québec"), ("city", -90.07, 29.95, "New Orleans (1718)"), ("city", -72.2, 19.76, "Saint-Domingue")]),
    stop(1763.1, "Britain wins the Seven Years' War. In 1763 France loses Canada, and nearly all of its lands in North America and India.", V_ATL,
         [battle("Battle of the Plains of Abraham", "Quebec"), ("treaty", *PARIS, "Paris")]),
    stop(1804, "The enslaved people of Saint-Domingue rise up in 1791, and beat Napoleon's army. In 1804 they declare the free country of Haiti.", V(-82, 9, -60, 29),
         [battle("Battle of Vertières", "Vertières")]),
    stop(1848, "France invades Algiers in 1830. The conquest of Algeria takes decades, and kills hundreds of thousands. Slavery ends in the colonies in 1848.", V_AFR,
         [("battle", 3.06, 36.75, "Algiers"), ("capital", *PARIS, "Paris")]),
    stop(1887.8, "In Asia France conquers Vietnam and Cambodia piece by piece. In 1887 it joins them as French Indochina, adding Laos in 1893.", V_IND,
         [("capital", 106.7, 10.78, "Saigon"), ("city", 105.85, 21.03, "Hanoi")]),
    stop(1900, "In the 'Scramble for Africa' it takes most of the west and centre, and Madagascar. African states and peoples fight back for years.", V_AFR,
         [("city", -17.45, 14.69, "Dakar"), ("battle", 15.8, 11.7, "Kousséri"), ("city", 47.52, -18.91, "Antananarivo")]),
    stop(1920, "The empire at its largest: some 11.5 million km², with Syria and Lebanon. Few of its people have the rights of French citizens.", V_ALL,
         [("capital", *PARIS, "Paris"), ("city", 36.3, 33.51, "Damascus")]),
    stop(1954.4, "Vietnam's independence fighters win at Dien Bien Phu in May 1954, and France leaves Indochina.", V_IND, [battle("Battle of Dien Bien Phu", "Dien Bien Phu")]),
    stop(1960.9, "Morocco, Tunisia and Guinea are free by 1958. In 1960, the 'Year of Africa', 14 more French colonies there become independent.", V_AFR,
         [("city", -17.45, 14.69, "Dakar"), ("city", 47.52, -18.91, "Antananarivo")]),
    stop(1962.6, "Algeria wins independence in July 1962, after nearly eight years of war with torture and terror. Hundreds of thousands were killed.", V_AFR,
         [battle("Battle of Algiers", "Algiers")]),
    stop(1977.5, "Djibouti, the last French colony in Africa, is free in 1977. France still has lands overseas, from Guiana to Réunion.", V_ALL,
         [("capital", 43.15, 11.59, "Djibouti"), ("capital", *PARIS, "Paris")]),
]
