"""Al-Andalus and the Reconquista, 711–1492 (Timelines.md, "C. World stories", 21): a story on the time machine's map.

Shapes: Cliopatria's, one reference year for each moment, cut to Spain and Portugal, with Narbonne until 759. Each Christian kingdom has one colour with those it grew from:
Asturias, León and Castile; the Frankish counties, Barcelona and Aragon. The Balearic Islands are drawn from 902. Muslim-ruled land has one colour under all its dynasties.

Facts: English Wikipedia, in my own words: "Al-Andalus" (Guadalete, 19 July 711; a seven-year campaign), "Reconquista" (the word is a modern one: 19th century), "Battle of Covadonga" (718 or 722),
"Caliphate of Córdoba", "Siege of Toledo (1085)", "Battle of Las Navas de Tolosa" (16 July 1212), "Emirate of Granada", "Granada War" (surrender on 2 January 1492), "Alhambra Decree"
(31 March 1492), "Expulsion of the Moriscos" (1609–1614).
"""
import functools

import tlkit
from worldstory import cells, route, states, stop

TITLE = "Muslim and Christian Spain, 711–1492"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "world", []
MIN, MAX = 710, 1493
CREDIT = "Borders: Cliopatria (CC BY 4.0) and the app's world map; approximate."
NOTE = "Borders are approximate. The word Reconquista is modern: from the 19th century."

HOLDERS = {
    "muslim": {"n": "Al-Andalus: land ruled by Muslims", "short": "Muslim-ruled (al-Andalus)", "col": "#3f9e63", "years": "711–1492",
               "note": "Ruled by the Umayyads of Córdoba (756–1031), many small kingdoms, the Almoravids and Almohads from Morocco, and at last Granada. Christians and Jews lived here too."},
    "visigoth": {"n": "Visigothic Kingdom", "short": "Visigoths", "col": "#a8804a", "years": "5th century to 711", "cap": "Toledo", "note": "Christian kings of Germanic origin, who ruled after Rome."},
    "castile": {"n": "Asturias, then León and Castile", "short": "Asturias, León, Castile", "col": "#d9b13a", "note": "One kingdom, then two (León and Castile), and one again from 1230."},
    "aragon": {"n": "Barcelona and Aragon", "short": "Barcelona, Aragon", "col": "#c8506e", "note": "Counties set up by the Franks, and the kingdom of Aragon. United in one crown from 1137."},
    "portugal": {"n": "Portugal", "short": "Portugal", "col": "#4d6fc4", "years": "since 1143", "note": "A county of León until 1143."},
    "navarre": {"n": "Navarre", "short": "Navarre", "col": "#8a63b8", "cap": "Pamplona"},
}


@functools.cache
def pieces():
    both = tlkit.union(tlkit.country("ESP"), tlkit.country("PRT")).buffer(0.05).intersection(tlkit.box(-10, 35.95, 5, 44))
    islands = tlkit.polygonal(both.intersection(tlkit.box(1.0, 38.4, 5, 40.2)))  # the Balearics: Byzantine (left out) until 902, then Muslim-ruled until 1229 (Mallorca)
    iberia = tlkit.polygonal(both.difference(islands))
    s = lambda y, *nos: tlkit.polygonal(states(*[(n, y) for n in nos]).intersection(iberia))
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    narbonne = tlkit.polygonal(states((1491, 720)).intersection(tlkit.box(1.6, 42.3, 4.6, 43.9)))
    # (along today's provinces, which mostly follow the mountains)
    north = tlkit.admin1("ESP", ["Asturias", "Cantabria", "Bizkaia", "Gipuzkoa"])
    asturias = tlkit.polygonal(iberia.intersection(tlkit.admin1("ESP", ["Asturias"])))
    m718 = cut(tlkit.union(s(720, 1491), narbonne), north)
    south = tlkit.polygonal(iberia.intersection(tlkit.admin1("ESP", ["Cádiz", "Málaga", "Sevilla", "Córdoba"])))
    counties = lambda y, *more: s(y, *[n for n in (219, 220, 234, 236, 247, 213, 233) + more if not tlkit.polity(n, y).is_empty])
    lleida, denia = tlkit.polygonal(iberia.intersection(tlkit.box(0.2, 41.3, 1.5, 42.2))), tlkit.polygonal(iberia.intersection(tlkit.box(-0.6, 38.3, 0.4, 39)))  # (gaps in the source: Lleida was taken in 1149, Dénia in 1244)
    balearics = tlkit.piece("balearics", "Balearic Islands", islands, [(902, 1229.99, "muslim"), (1229.99, None, "aragon")], clip=False, tol=0.03)
    return [balearics] + cells([
        (710, {"visigoth": s(711, 1521)}),
        (711.6, {"muslim": south, "visigoth": s(711, 1521)}),
        (718, {"muslim": m718}),
        (722.4, {"castile": asturias, "muslim": m718}),
        (756.4, {"castile": s(756, 690), "muslim": tlkit.union(s(790, 380), narbonne)}),
        (801.3, {"castile": s(814, 690), "aragon": s(814, 827), "muslim": s(814, 380)}),
        (929.1, {"castile": s(1000, 762, 706), "navarre": s(1000, 240), "aragon": counties(1000), "muslim": s(1000, 157)}),
        (1031.9, {"castile": s(1050, 706), "navarre": s(1050, 240), "aragon": counties(1050, 687), "muslim": tlkit.union(s(1050, 40), lleida)}),
        (1085.4, {"castile": s(1086, 706), "aragon": counties(1086, 687), "muslim": tlkit.union(s(1086, 40), lleida)}),
        (1147.8, {"castile": s(1150, 706), "portugal": s(1150, 793), "navarre": s(1150, 779), "aragon": tlkit.union(counties(1150, 687), lleida), "muslim": s(1150, 40, 59, 60)}),
        (1212.5, {"castile": s(1212, 706, 762), "portugal": s(1212, 793), "navarre": s(1212, 779), "aragon": s(1212, 252, 220, 247, 213), "muslim": s(1212, 59)}),
        (1248.9, {"castile": s(1250, 253), "portugal": s(1250, 793), "navarre": s(1250, 779), "muslim": s(1250, 382), "aragon": tlkit.union(s(1250, 252, 213), denia)}),
        (1482.2, {"castile": s(1480, 253), "portugal": s(1480, 793), "navarre": s(1400, 779), "aragon": s(1480, 252), "muslim": s(1480, 382)}),
        (1492.0, {"castile": tlkit.union(s(1480, 253), s(1480, 382)), "portugal": s(1480, 793), "navarre": s(1400, 779), "aragon": s(1480, 252)}),
    ], HOLDERS)


ROUTES = {
    "tariq": route([(-5.8, 35.75), (-5.35, 36.15), (-5.9, 36.6), (-4.8, 37.85), (-4.03, 39.86)], [(711.3, 1), (711.6, 4), (718, 5)], "#fff0a0", "Tariq's army, 711", kind="arrow", slim=True),
    "almohads": route([(-5.4, 34.2), (-5.35, 36.1), (-5.98, 37.38)], [(1146, 1), (1147.8, 3)], "#fff0a0", "The Almohads, 1147", kind="arrow", slim=True),
}

V = tlkit.view
V_ALL = V(-9.6, 35.6, 4.2, 44)
V_N = V(-9.6, 39.5, 4.2, 44)
V_S = V(-7.6, 35.8, -1.2, 39.4)
STOPS = [
    stop(710, "In 710 most of today's Spain and Portugal is one Christian kingdom, ruled by the Visigoths from Toledo.", V_ALL, [("capital", -4.03, 39.86, "Toledo")]),
    stop(711.6, "In 711 an army of Berbers and Arabs, led by Tariq, crosses from Morocco. It beats the Visigoths' king, Roderic, in July.", V_ALL, [("battle", -5.95, 36.6, "Guadalete")]),
    stop(718, "Within about seven years Muslims rule nearly all of it. They call it al-Andalus. Most people are still Christians, and there are Jews too.", V_ALL, [("capital", -4.78, 37.88, "Córdoba")]),
    stop(722.4, "In the mountains of the north, a local leader, Pelagius, wins a small battle in about 722. The Christian kingdom of Asturias starts here.", V_N, [("battle", -5.06, 43.31, "Covadonga")]),
    stop(756.4, "In 756 a prince of the Umayyad family, who escaped from Syria, makes Córdoba the capital of his own state.", V_ALL, [("capital", -4.78, 37.88, "Córdoba")]),
    stop(801.3, "The Franks take Barcelona in 801. Christian counties grow along the Pyrenees.", V_N, [("battle", 2.17, 41.39, "Barcelona")]),
    stop(929.1, "In 929 its ruler calls himself caliph. Córdoba is one of the world's biggest cities, famous for its libraries. By about 1000 most people are Muslims.", V_ALL, [("capital", -4.78, 37.88, "Córdoba")]),
    stop(1031.9, "The caliphate breaks up into small kingdoms by 1031. They fight each other, and often pay the Christian kings, or ally with them.", V_ALL),
    stop(1085.4, "In 1085 Alfonso VI of León and Castile takes Toledo. Scholars there later put Arabic books of science into Latin.", V_ALL, [("battle", -4.03, 39.86, "Toledo")]),
    stop(1147.8, "Two Berber empires from Morocco, the Almoravids and then the Almohads, rule the south. In 1147 Portugal takes Lisbon, helped by crusaders.", V(-9.6, 34.0, 4.2, 44), [("battle", -9.14, 38.71, "Lisbon"), ("capital", -5.99, 37.39, "Seville")]),
    stop(1212.5, "On 16 July 1212 the kings of Castile, Aragon and Navarre together beat the Almohads. It's a turning point.", V_ALL, [("battle", -3.55, 38.28, "Las Navas de Tolosa")]),
    stop(1248.9, "Castile takes Córdoba in 1236 and Seville in 1248. Only Granada is left, and it pays Castile to be left alone. Its rulers build the Alhambra.", V_ALL, [("capital", -3.59, 37.18, "Granada")]),
    stop(1482.2, "Isabella of Castile and Ferdinand of Aragon are married, so their kingdoms act together. In 1482 they start a ten-year war on Granada.", V_S, [("capital", -3.59, 37.18, "Granada")]),
    stop(1492.0, "Granada surrenders on 2 January 1492. That year Spain's Jews must become Christians or leave. Muslims are made to convert later, and expelled from 1609.", V_ALL, [("star", -3.59, 37.18, "Granada")]),
]
