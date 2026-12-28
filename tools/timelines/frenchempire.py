"""The French colonial empire, 1608–1977 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: France (with its overseas departments) from the world map. New France: Cliopatria's (state 985) is only a scatter of forts, so the St Lawrence valley and Acadia
are drawn from today's provinces, and the huge claims round the Great Lakes and the Mississippi by hand, hatched. From 1830 today's countries and provinces, with the dates they
were French (tools/colonies.py), and Cliopatria's Algeria (443, 442) until 1902: its French Africa and Indochina have Spain's Sahara and northern Morocco in them, and leave out
Hanoi. France itself is Cliopatria's until 1848 (Alsace, Franche-Comté and others came later than 1608;
in 1804 it had Belgium, the Rhine's left bank and Piedmont). Alsace and part of Lorraine were Germany's in 1871–1918.

Facts: English Wikipedia, in my own words: "French colonial empire", "List of largest empires" (11.5 million km² in 1920), "New France", "Haitian Revolution", "French conquest of
Algeria", "First Indochina War", "Battle of Dien Bien Phu", "Algerian War", "Year of Africa" (17 countries in 1960, 14 of them French).
"""
import functools

import shapely

import tlkit
from colonies import held, land
from empirestory import CREDIT as _CREDIT, battle, cells, colour, stop

TITLE = "The French colonial empire, 1608–1977"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["france"]
MIN, MAX = 1608, 1978
CREDIT = _CREDIT
NOTE = "Borders are approximate, and small ports are drawn larger than they were. Much of the land was claimed long before it was controlled."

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
    dot = lambda x, y, r=0.35: shapely.Point(x, y).buffer(r)
    less = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    FRA = C("FRA")
    home71 = less(FRA, A("FRA", ["Bas-Rhin", "Haute-Rhin", "Moselle"]))  # (without Alsace and the part of Lorraine that Germany took in 1871)
    quebec = tlkit.polygonal(tlkit.union(A("CAN", ["Québec"]), A("CAN", ["New Brunswick"])).intersection(tlkit.box(-75.5, 44.5, -64, 49.6)))
    # (Acadia: Port-Royal from 1605; England gave it back for the last time in 1697, and took the mainland for good in 1710. And Anticosti)
    acadia = tlkit.union(A("CAN", ["Nova Scotia", "Prince Edward Island"]), tlkit.polygonal(A("CAN", ["Québec"]).intersection(tlkit.box(-64.6, 49, -61.5, 50))))
    # (roughly the land round the Great Lakes and the Mississippi that France claimed)
    claim = shapely.Polygon([(-64, 50.4), (-72, 51), (-78, 50.5), (-85, 50), (-92, 49.5), (-98, 48.5), (-104, 47), (-105, 43), (-103, 38), (-99, 34), (-94, 32), (-93.8, 28.5),
                             (-88.6, 28.5), (-88.2, 33.5), (-85, 36), (-81, 39.5), (-79, 42), (-76, 44), (-74, 45), (-71, 45.3), (-69, 47.3), (-64, 47)]).buffer(1).buffer(-2).buffer(1)
    over = less(tlkit.union(tlkit.country("T-France overseas"), C("T-663")), tlkit.box(44.9, -13.1, 45.4, -12.6))  # (Guiana, Martinique, Guadeloupe, Réunion and St Martin; Mayotte only from 1841)
    BART = C("T-652")  # (St Barthélemy: Sweden's in 1784–1878)
    isles = less(over, tlkit.box(-56, 0, -50, 7))
    posts = tlkit.union(isles, dot(-52.4, 4.9, 0.5), land("o-16.3,16.1,0.3 o-17.2,14.8,0.25 o79.75,11.95,0.25"))  # (Cayenne, Saint-Louis and Gorée, Pondichéry)
    # (France in Europe as Cliopatria has it: without Alsace and Franche-Comté in 1608, with Belgium, the Rhine's left bank and Piedmont in 1804, without Savoy and Nice until 1860)
    fr = lambda no, y: tlkit.polygonal(tlkit.polity(no, y).intersection(tlkit.box(-6, 41, 12, 54)))
    LCA = C("LCA")  # (St Lucia, French until 1803)
    f = lambda y, *g: {"france": tlkit.union(*g, held("france", y))}
    return cells([
        (1608, {"france": fr(725, 1608), "claim": tlkit.union(quebec, acadia)}), (1697, {"france": tlkit.union(fr(725, 1700), quebec, acadia, C("HTI", "GRD"), posts, BART), "claim": less(claim, quebec, acadia)}),
        (1763.1, {"france": tlkit.union(fr(725, 1763), C("HTI", "MUS"), LCA, posts, BART, tlkit.country("T-666"))}), (1804, {"france": tlkit.union(fr(445, 1804), C("MUS"), posts, tlkit.country("T-666")), "haiti": C("HTI")}),
        (1815.9, {"france": tlkit.union(fr(135, 1816), posts, tlkit.country("T-666")), "haiti": C("HTI")}),
        (1848, f(1848.5, fr(454, 1848))), (1887.6, f(1887.8, home71)), (1900, f(1900.9, home71)), (1920, f(1921, FRA)), (1954.4, f(1954.4, FRA)), (1960.9, f(1960.92, FRA)), (1962.6, f(1962.6, FRA)), (1977.5, f(1977.5, FRA)),
    ], HOLDERS, tol=0.05, tiny=0.05, clip="110+")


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
    stop(1763.1, "Britain wins the Seven Years' War. In 1763 France loses Canada, and nearly all of its lands in North America.", V_ATL,
         [battle("Battle of the Plains of Abraham", "Quebec"), ("treaty", *PARIS, "Paris")]),
    stop(1763.2, "In India, France gets back its trading posts, such as Pondichéry. But Britain is now the stronger power there.", V(70, 6, 92, 27),
         [("star", 79.83, 11.93, "Pondichéry"), ("city", 75.53, 11.7, "Mahé"), ("city", 88.37, 22.87, "Chandernagor")]),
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
