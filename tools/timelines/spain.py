"""Spain and Portugal, 711–1512: the story (Timelines.md priority 2, the "C" part of Spain's C + A; "to discuss" in
2026-11, built anyway as the queue says, and flagged in the review). The Umayyad conquest (711); Covadonga (722); the
Emirate of Córdoba (756); the Spanish March (801); León and the Douro (914); the caliphate at its height (1000) and its
fall into taifas (1031); Toledo (1085); the Almoravids (1086–1094) and El Cid's Valencia; Portugal and Lisbon (1147);
Las Navas de Tolosa (1212); Córdoba, Valencia and Seville (1236–1248); Ferdinand and Isabella (1479); Granada (1492);
Navarre (1512). Spain's autonomous communities, 1978–1995, are the parts timeline `es`.

Shapes: Spain's provinces and Portugal's districts from Natural Earth (1:10m), each shown with the kingdom that held most
of it; Huesca and Lleida are cut along the old frontier in the foothills of the Pyrenees, and Septimania and
Roussillon (the Visigoths' and then the Catalan counties' land north of the Pyrenees) are French départements. The
Duero valley and the land south of it, left empty between the kingdoms for two centuries, are drawn empty until they
were resettled. Approximate: frontiers moved year by year, and the provinces are only a guide to them.

Facts from "Reconquista", "Timeline of the Muslim presence in the Iberian Peninsula" and "Emirate of Granada"
(English Wikipedia, 2026-12-19). Dates as fractions of a year where it matters: Santarém (March 1147) and Lisbon
(October 1147), Seville (November 1248), El Cid's Valencia (June 1094 to May 1102).

No flags: the medieval kingdoms flew heraldic banners, and the ones on Wikimedia Commons are modern reconstructions.
"""
import functools

import tlkit

TITLE = "Spain and Portugal, 711–1512"
KIND = "story"
MAP = "world"
GROUP = "country"
SUBJECTS = ["ESP", "PRT"]
MIN, MAX = 711, 1512
CREDIT = "Borders: Natural Earth; approximate."
NOTE = "Borders are approximate: drawn with today's provinces."

GREEN, TEAL, OLIVE, DGREEN = "#3e9c5f", "#3e9c8f", "#8a9a3a", "#2f7d63"
GOLD, ROSE, PURPLE, ORANGE, YELLOW, SLATE, BLUE, VIOLET, BROWN = (
    "#d4a52e", "#b5485e", "#7b52ab", "#e07b39", "#e8c547", "#7f93b5", "#4c7cc2", "#8a7fd0", "#9c7b54")
HOLDERS = {
    "visigoths": {"n": "Visigothic Kingdom", "col": BROWN, "years": "to 711", "cap": "Toledo",
                  "note": "A Germanic kingdom that had ruled Hispania since the fall of Rome; its king, Roderic, died fighting the invaders in 711."},
    "umayyad": {"n": "Umayyad Caliphate", "col": GREEN, "years": "711–756 in Iberia", "cap": "Damascus",
                "note": "Its province of al-Andalus was governed from Córdoba from 717."},
    "emirate": {"n": "Emirate of Córdoba", "col": GREEN, "years": "756–929", "cap": "Córdoba",
                "note": "Founded by Abd al-Rahman I, an Umayyad prince who escaped the Abbasids' massacre of his family."},
    "caliphate": {"n": "Caliphate of Córdoba", "col": GREEN, "years": "929–1031", "cap": "Córdoba",
                  "note": "Abd al-Rahman III declared himself caliph in 929. Córdoba was then one of the largest cities in Europe."},
    "taifas": {"n": "Taifa kingdoms", "col": GREEN, "light": True, "years": "1031–1091, and again as each empire fell",
               "note": "Rival Muslim kingdoms (Seville, Toledo, Zaragoza, Badajoz, Granada and others), often paying tribute to the Christian kings."},
    "almoravids": {"n": "Almoravids", "col": TEAL, "years": "1086–1147 in al-Andalus", "cap": "Marrakesh",
                   "note": "A Berber empire from Morocco, called in by the taifa kings after Toledo fell."},
    "almohads": {"n": "Almohads", "col": OLIVE, "years": "1147–1228 in al-Andalus", "cap": "Marrakesh (Seville in al-Andalus)",
                 "note": "A second Berber empire from Morocco, which replaced the Almoravids."},
    "granada": {"n": "Emirate of Granada", "col": DGREEN, "years": "1238–1492", "cap": "Granada",
                "note": "Ruled by the Nasrid dynasty, who built the Alhambra. It paid tribute to Castile for much of its life."},
    "asturias": {"n": "Kingdom of Asturias", "col": ROSE, "years": "718–910", "cap": "Oviedo",
                 "note": "Founded by Pelagius, a Visigothic noble, in the mountains of the north."},
    "leon": {"n": "Kingdom of León", "col": ROSE, "years": "910–1230", "cap": "León",
             "note": "Asturias's kings moved to León in 910. León was joined with Castile in 1037, apart again in 1157, and joined for good in 1230."},
    "leoncastile": {"n": "León and Castile", "col": GOLD, "years": "1037–1157", "cap": "León",
                    "note": "Joined under Ferdinand I in 1037 (and apart again in 1065–1072)."},
    "castile": {"n": "Castile", "col": GOLD, "years": "a kingdom from 1065; the Crown of Castile, with León, from 1230",
                "cap": "Burgos, Toledo and Valladolid",
                "note": "It began as a county on León's eastern frontier, and became the largest of the Christian kingdoms."},
    "navarre": {"n": "Kingdom of Navarre", "col": PURPLE, "years": "824–1512 here", "cap": "Pamplona",
                "note": "The Basque Kingdom of Pamplona. Its land north of the Pyrenees stayed a separate kingdom after 1512."},
    "aragonc": {"n": "County of Aragon", "col": ORANGE, "light": True, "years": "809–1035", "cap": "Jaca",
                "note": "A county in the Pyrenees, first under the Franks, then (from about 925) joined to Pamplona's kings."},
    "aragon": {"n": "Aragon", "col": ORANGE, "years": "a kingdom from 1035; the Crown of Aragon, with Barcelona, from 1137",
               "cap": "Zaragoza (from 1118)",
               "note": "Joined with the County of Barcelona in 1137, when Barcelona's count married Aragon's heiress, Petronilla."},
    "franks": {"n": "Frankish kingdom", "col": SLATE, "years": "the Spanish March, 785–988",
               "note": "Charlemagne's Franks took Girona (785) and Barcelona (801), a march (a border land) against al-Andalus."},
    "barcelona": {"n": "Catalan counties", "col": YELLOW, "years": "988–1137", "cap": "Barcelona",
                  "note": "Barcelona, Girona, Urgell and the other counties of the Spanish March, in practice independent of the Frankish kings from 988."},
    "cid": {"n": "Valencia under El Cid", "col": GOLD, "light": True, "years": "1094–1102", "cap": "Valencia",
            "note": "Rodrigo Díaz, El Cid, took Valencia in 1094 and ruled it until he died in 1099. His widow, Jimena, held it until 1102."},
    "portugal": {"n": "Portugal", "col": BLUE, "years": "ruled by Afonso Henriques from 1128; a kingdom from 1139",
                 "cap": "Coimbra, then Lisbon",
                 "note": "A county of León until Afonso Henriques took the title of king in 1139; León recognised it in 1143."},
    "france": {"n": "Kingdom of France", "col": VIOLET, "light": True, "years": "from 987",
               "note": "The Franks' western kingdom became the Kingdom of France."},
}


def held(*steps):
    """[(from, to, holder)] from steps [(from, holder or None), ...]: each holds until the next step (None: no one's,
    not drawn)."""
    out = []
    for (a, h), nxt in zip(steps, steps[1:] + ((None, None),)):
        if h:
            out.append((a, nxt[0], h))
    return out


upto = lambda seq, end: tuple(s for s in seq if s[0] < end)
VIS = ((711, "visigoths"),)
# al-Andalus, region by region: its rulers until a Christian kingdom took each part
WEST = ((712, "umayyad"), (756, "emirate"), (929, "caliphate"), (1031, "taifas"), (1091, "almoravids"), (1148, "almohads"),
        (1228, "taifas"))
EAST = ((712, "umayyad"), (756, "emirate"), (929, "caliphate"), (1031, "taifas"), (1092, "almoravids"), (1147, "taifas"),
        (1172, "almohads"), (1228, "taifas"))
EBRO = ((714, "umayyad"), (756, "emirate"), (929, "caliphate"), (1031, "taifas"), (1110, "almoravids"), (1145, "taifas"))
CENTRE = ((712, "umayyad"), (756, "emirate"), (929, "caliphate"), (1031, "taifas"))
BALEARIC = ((903, "emirate"), (929, "caliphate"), (1031, "taifas"), (1116, "almoravids"), (1203, "almohads"))
NASRID = lambda end: VIS + upto(WEST, 1238) + ((1238, "granada"), (end, "castile"))
LEON_LINE = ((910, "leon"), (1037, "leoncastile"))  # (then León's or Castile's from 1157)
PORTUGAL_N = ((868, "asturias"), (910, "leon"), (1037, "leoncastile"), (1128, "portugal"))
EMPTY = (740, None)  # (the Duero valley, emptied by Alfonso I's raids and the Berber revolt of the 740s)

# (id, name, today's provinces, steps)
P_ESP = [
    ("galicia", "Galicia", ["La Coruña", "Lugo", "Pontevedra", "Orense"],
     VIS + ((712, "umayyad"), (740, "asturias")) + LEON_LINE + ((1157, "leon"), (1230, "castile"))),
    ("asturias", "Asturias", ["Asturias"], VIS + ((712, "umayyad"), (722, "asturias")) + LEON_LINE + ((1157, "leon"), (1230, "castile"))),
    ("cantabria", "Cantabria", ["Cantabria"], VIS + ((712, "umayyad"), (740, "asturias")) + LEON_LINE + ((1157, "castile"),)),
    ("leon", "León", ["León"], VIS + ((712, "umayyad"), EMPTY, (856, "asturias")) + LEON_LINE + ((1157, "leon"), (1230, "castile"))),
    ("zamora", "Zamora", ["Zamora"], VIS + ((712, "umayyad"), EMPTY, (893, "asturias")) + LEON_LINE + ((1157, "leon"), (1230, "castile"))),
    ("valladolid", "Valladolid and Palencia", ["Valladolid", "Palencia"],
     VIS + ((712, "umayyad"), EMPTY, (880, "asturias")) + LEON_LINE + ((1157, "castile"),)),
    ("burgos", "Burgos (old Castile)", ["Burgos"], VIS + ((712, "umayyad"), EMPTY, (860, "asturias")) + LEON_LINE + ((1157, "castile"),)),
    ("bizkaia", "Biscay", ["Bizkaia"], VIS + ((712, "umayyad"), (740, "asturias")) + LEON_LINE + ((1157, "castile"),)),
    ("alava", "Álava", ["Álava"], VIS + ((712, "umayyad"), (740, "asturias"), (910, "leon"), (1029, "navarre"), (1076, "leoncastile"),
                                       (1123, "navarre"), (1200, "castile"))),
    ("gipuzkoa", "Gipuzkoa", ["Gipuzkoa"], VIS + ((712, "umayyad"), EMPTY, (824, "navarre"), (1200, "castile"))),
    ("navarra", "Navarre", ["Navarra"], VIS + ((714, "umayyad"), (806, "franks"), (824, "navarre"), (1512, "castile"))),
    ("rioja", "La Rioja", ["La Rioja"], VIS + ((714, "umayyad"), (756, "emirate"), (923, "navarre"), (1076, "leoncastile"), (1157, "castile"))),
    ("soria", "Soria", ["Soria"], VIS + upto(CENTRE, 1104) + ((1104, "leoncastile"), (1157, "castile"))),
    ("segovia", "Segovia and Ávila", ["Segovia", "Ávila"], VIS + ((712, "umayyad"), EMPTY, (1085, "leoncastile"), (1157, "castile"))),
    ("salamanca", "Salamanca", ["Salamanca"], VIS + ((712, "umayyad"), EMPTY, (1085, "leoncastile"), (1157, "leon"), (1230, "castile"))),
    ("toledo", "Toledo, Madrid and Guadalajara", ["Toledo", "Madrid", "Guadalajara"],
     VIS + CENTRE + ((1085.4, "leoncastile"), (1157, "castile"))),
    ("cuenca", "Cuenca", ["Cuenca"], VIS + upto(EAST, 1177) + ((1177, "castile"),)),
    ("ciudadreal", "Ciudad Real (La Mancha)", ["Ciudad Real"], VIS + upto(WEST, 1212) + ((1212.6, "castile"),)),
    ("caceres", "Cáceres", ["Cáceres"], VIS + upto(WEST, 1229) + ((1229, "leon"), (1230, "castile"))),
    ("badajoz", "Badajoz", ["Badajoz"], VIS + upto(WEST, 1230) + ((1230, "castile"),)),
    ("cordoba", "Córdoba", ["Córdoba"], VIS + upto(WEST, 1236) + ((1236, "castile"),)),
    ("jaen", "Jaén", ["Jaén"], NASRID(1246)),
    ("sevilla", "Seville", ["Sevilla"], VIS + upto(WEST, 1248.9) + ((1248.9, "castile"),)),
    ("huelva", "Huelva and Cádiz", ["Huelva", "Cádiz"], VIS + upto(WEST, 1262) + ((1262, "castile"),)),
    ("malaga", "Málaga", ["Málaga"], NASRID(1487)),
    ("almeria", "Almería", ["Almería"], NASRID(1489)),
    ("granada", "Granada", ["Granada"], NASRID(1492)),
    ("murcia", "Murcia and Albacete", ["Murcia", "Albacete"], VIS + upto(EAST, 1243) + ((1243, "castile"),)),
    ("alicante", "Alicante", ["Alicante"], VIS + upto(EAST, 1248) + ((1248, "castile"), (1296, "aragon"))),
    ("valencia", "Valencia", ["Valencia"],
     VIS + upto(EAST, 1094.5) + ((1094.5, "cid"), (1102.4, "almoravids")) + tuple(s for s in EAST if 1102.4 < s[0] < 1238) + ((1238, "aragon"),)),
    ("castellon", "Castellón", ["Castellón"], VIS + upto(EAST, 1233) + ((1233, "aragon"),)),
    ("teruel", "Teruel", ["Teruel"], VIS + upto(EBRO, 1171) + ((1171, "aragon"),)),
    ("zaragoza", "Zaragoza", ["Zaragoza"], VIS + upto(EBRO, 1118) + ((1118, "aragon"),)),
    ("huesca_s", "Huesca and Barbastro", None, VIS + upto(EBRO, 1096) + ((1096, "aragon"),)),
    ("huesca_n", "The Pyrenees of Aragon (Jaca, Sobrarbe, Ribagorza)", None,
     VIS + ((714, "umayyad"), (756, "emirate"), (800, "franks"), (820, "aragonc"), (1035, "aragon"))),
    ("lerida_s", "Lleida", None, VIS + upto(EBRO, 1149) + ((1149, "aragon"),)),
    ("lerida_n", "Urgell and Pallars", None, VIS + ((714, "umayyad"), (800, "franks"), (988, "barcelona"), (1137, "aragon"))),
    ("gerona", "Girona", ["Gerona"], VIS + ((718, "umayyad"), (785, "franks"), (988, "barcelona"), (1137, "aragon"))),
    ("barcelona", "Barcelona", ["Barcelona"], VIS + ((718, "umayyad"), (801, "franks"), (988, "barcelona"), (1137, "aragon"))),
    ("tarragona", "Tarragona and Tortosa", ["Tarragona"], VIS + upto(EBRO, 1148) + ((1148, "aragon"),)),
    ("baleares", "The Balearic Islands", ["Baleares"], upto(BALEARIC, 1229) + ((1229, "aragon"),)),
]
P_PRT = [
    ("minho", "Northern Portugal (Porto and Braga)", ["Viana do Castelo", "Braga", "Porto", "Vila Real", "Bragança"],
     VIS + ((714, "umayyad"), EMPTY) + PORTUGAL_N),
    ("beira", "Coimbra, Aveiro and Viseu", ["Aveiro", "Coimbra", "Viseu"],
     VIS + ((714, "umayyad"), (756, "emirate"), (878, "asturias"), (910, "leon"), (987, "caliphate"), (1031, "taifas"),
            (1064, "leoncastile"), (1128, "portugal"))),
    ("guarda", "Guarda", ["Guarda"], VIS + ((714, "umayyad"), EMPTY, (1064, "leoncastile"), (1128, "portugal"))),
    ("leiria", "Leiria", ["Leiria"], VIS + upto(WEST, 1135) + ((1135, "portugal"),)),
    ("santarem", "Santarém", ["Santarém"], VIS + upto(WEST, 1147.2) + ((1147.2, "portugal"),)),
    ("lisboa", "Lisbon", ["Lisboa"], VIS + upto(WEST, 1147.8) + ((1147.8, "portugal"),)),
    ("setubal", "Setúbal (Alcácer do Sal)", ["Setúbal"], VIS + upto(WEST, 1217) + ((1217, "portugal"),)),
    ("alentejo", "Évora, Portalegre and Castelo Branco", ["Évora", "Portalegre", "Castelo Branco"],
     VIS + upto(WEST, 1165) + ((1165, "portugal"),)),
    ("beja", "Beja", ["Beja"], VIS + upto(WEST, 1234) + ((1234, "portugal"),)),
    ("faro", "The Algarve", ["Faro"], VIS + upto(WEST, 1249) + ((1249, "portugal"),)),
]
P_FRA = [
    ("septimania", "Septimania (Narbonne)", ["Aude", "Hérault", "Gard"], VIS + ((720, "umayyad"), (759, "franks"), (987, "france"))),
    ("roussillon", "Roussillon", ["Pyrénées-Orientales"],
     VIS + ((720, "umayyad"), (759, "franks"), (988, "barcelona"), (1172, "aragon"))),
]
HUESCA_N, LERIDA_N = 42.28, 41.9  # (the frontier in the foothills, about 1000: north of these, Christian counties)


@functools.cache
def shapes():
    esp = lambda names: tlkit.admin1("ESP", names, grow=0)
    north = lambda g, lat: g.intersection(tlkit.box(-2, lat, 4, 44))
    south = lambda g, lat: g.difference(tlkit.box(-2, lat, 4, 44))
    hu, ll = esp(["Huesca"]), esp(["Lérida"])
    G = {pid: esp(names) for pid, _, names, _ in P_ESP if names}
    G.update(huesca_n=north(hu, HUESCA_N), huesca_s=south(hu, HUESCA_N), lerida_n=north(ll, LERIDA_N), lerida_s=south(ll, LERIDA_N))
    G.update({pid: tlkit.admin1("PRT", names, grow=0) for pid, _, names, _ in P_PRT})
    G.update({pid: tlkit.admin1("FRA", names, grow=0) for pid, _, names, _ in P_FRA})
    return G


def pieces():
    G = shapes()
    P = functools.partial(tlkit.piece, clip="50", tol=0.012)
    out = []
    for pid, name, _, steps in P_ESP + P_PRT + P_FRA:
        out.append(P(pid, name, G[pid], held(*steps), **({"isl": 1} if pid == "baleares" else {})))
    return out


V = tlkit.view
V_IB = V(-9.6, 36.0, 4.4, 44.0)  # Iberia, with Septimania
S = lambda y, t, v, m=(), **k: {"y": y, "t": t, "v": list(v), "m": [list(x) for x in m], **k}
CORDOBA, TOLEDO, LEON, BARCELONA = (-4.78, 37.88), (-4.02, 39.86), (-5.57, 42.6), (2.17, 41.39)
SEVILLE, VALENCIA, GRANADA, LISBON, PAMPLONA = (-5.98, 37.39), (-0.38, 39.47), (-3.6, 37.18), (-9.14, 38.72), (-1.64, 42.82)
EMPTY_LABEL = ("label", -4.9, 41.0, "Empty borderland")
STOPS = [
    S(711.3, "Umayyad armies cross from Africa and defeat the Visigoths.", V_IB,
      [("ship", -5.35, 36.14, "Tariq crosses"), ("battle", -5.8, 36.65, "Guadalete")]),
    S(722, "Pelagius defeats a Muslim force at Covadonga: Asturias survives.", V_IB,
      [("battle", -5.06, 43.31, "Covadonga"), ("capital", *CORDOBA, "Córdoba")]),
    S(756, "Abd al-Rahman I, an Umayyad prince, founds the Emirate of Córdoba.", V_IB,
      [("capital", *CORDOBA, "Córdoba"), EMPTY_LABEL]),
    S(801, "Charlemagne's Franks take Barcelona: the Spanish March.", V_IB,
      [("city", *BARCELONA, "Barcelona"), EMPTY_LABEL]),
    S(914, "Asturias's kings move to León, and their kingdom reaches the Douro.", V_IB,
      [("capital", *LEON, "León"), ("label", -1.64, 43.25, "Pamplona")]),
    S(1000, "Córdoba's caliphate at its height: al-Mansur raids as far as Santiago.", V_IB,
      [("capital", *CORDOBA, "Córdoba"), ("battle", -8.54, 42.88, "Santiago, 997"), EMPTY_LABEL]),
    S(1031, "The caliphate breaks up into rival taifa kingdoms.", V_IB,
      [("city", *CORDOBA, "Córdoba"), ("city", -5.98, 37.39, "Seville"), ("city", -0.88, 41.65, "Zaragoza")]),
    S(1085.4, "Alfonso VI of León and Castile takes Toledo.", V_IB,
      [("city", *TOLEDO, "Toledo")]),
    S(1094.5, "The Almoravids win at Sagrajas and take al-Andalus; El Cid holds Valencia.", V_IB,
      [("battle", -6.93, 38.93, "Sagrajas, 1086"), ("city", *VALENCIA, "Valencia")]),
    S(1147.8, "Portugal, a kingdom since 1139, takes Lisbon with crusaders' help.", V_IB,
      [("ship", *LISBON, "Lisbon")]),
    S(1212.6, "Las Navas de Tolosa: Castile, Aragon and Navarre defeat the Almohads.", V_IB,
      [("battle", -3.57, 38.33, "Las Navas de Tolosa")]),
    S(1248.9, "Castile takes Córdoba and Seville; Aragon takes Valencia and Majorca.", V_IB,
      [("city", *CORDOBA, "Córdoba"), ("city", *SEVILLE, "Seville"), ("city", *VALENCIA, "Valencia")]),
    S(1479, "Ferdinand becomes King of Aragon: he and Isabella of Castile rule both crowns.", V_IB,
      [("crown", -4.72, 41.65, "Valladolid, wed 1469")]),
    S(1492, "Granada surrenders: the last Muslim kingdom in Iberia falls.", V_IB,
      [("whiteflag", *GRANADA, "Granada")]),
    S(1512, "Ferdinand conquers Navarre south of the Pyrenees.", V_IB,
      [("city", *PAMPLONA, "Pamplona")]),
]
