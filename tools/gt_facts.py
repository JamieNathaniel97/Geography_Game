"""Guatemala's 22 departments (Guatemala_plan.md): the config for tools/build_country.py and the Learning card facts.
Belize: Guatemala's claim is a whole-country dispute on the disputes layer (the ICJ case): on the country card, nothing
drawn here. Card fact fields: see tools/at_facts.py; Guatemala's own three: maya (Maya site), volcano (volcano or lake),
lang (Indigenous language spoken there). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/gt/wiki/); facts not found are left out.
Parts are keyed by Natural Earth's letter codes; the flags (and Wikidata) use the numeric ISO codes (flagIso).
Populations and areas: INE, the 2018 census (the departments' table in "Departments of Guatemala"); they add up to the
national total, 14,901,286. No games 5 and 6 (17 flags and 20 coats of arms of 22 on Commons; the flags on their cards).
"""

A3, A2 = "GTM", "GT"
WINDOW = (-94.5, 12.0, -86.0, 19.8)   # Guatemala and its neighbours, with room for a tall phone screen
DETAIL = (-92.3, 13.7, -88.2, 17.9)   # where the high-resolution shoreline (Atitlán, Izabal, Petén Itzá) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "INE, 2018 census", "2018", 14901286
FLAGS = "flags"
CAP_LL = {"Guatemala City": [-90.513, 14.641], "Guastatoya": [-90.068, 14.854], "Antigua Guatemala": [-90.734, 14.557], "Chimaltenango": [-90.819, 14.661],
          "Escuintla": [-90.785, 14.305], "Cuilapa": [-90.299, 14.276], "Sololá": [-91.183, 14.773], "Totonicapán": [-91.361, 14.911],
          "Quetzaltenango": [-91.518, 14.835], "Mazatenango": [-91.504, 14.534], "Retalhuleu": [-91.682, 14.536], "San Marcos": [-91.794, 14.963],
          "Huehuetenango": [-91.473, 15.320], "Santa Cruz del Quiché": [-91.150, 15.031], "Salamá": [-90.317, 15.103], "Cobán": [-90.371, 15.470],
          "Flores": [-89.893, 16.930], "Puerto Barrios": [-88.594, 15.728], "Zacapa": [-89.530, 14.973], "Chiquimula": [-89.545, 14.800],
          "Jalapa": [-89.989, 14.634], "Jutiapa": [-89.895, 14.293]}

K = "Department"
_ASCII = str.maketrans("áéíóúÁÉÍÓÚ", "aeiouAEIOU")


def P(name, iso, seat, pop, area, *names, capAlt=(), **kw):
    plain = name.translate(_ASCII)
    return dict(name=name, names=[n for n in dict.fromkeys([plain, f"{name} Department", f"Departamento de {name}"] + list(names)) if n != name],
                capital=seat, capAlt=[c for c in dict.fromkeys([seat.translate(_ASCII)] + list(capAlt)) if c != seat], pop=pop, area=area,
                flagIso=f"GT-{iso}", **{"kind": K, **kw})


PARTS = {
    "GU": P("Guatemala", "01", "Guatemala City", 3015081, 2126, capAlt=["Guatemala", "Ciudad de Guatemala", "Guate"], notTypo=[]),
    "PR": P("El Progreso", "02", "Guastatoya", 176632, 1922, "Progreso"),
    "SA": P("Sacatepéquez", "03", "Antigua Guatemala", 330469, 465, capAlt=["Antigua"]),
    "CM": P("Chimaltenango", "04", "Chimaltenango", 615776, 1979),
    "ES": P("Escuintla", "05", "Escuintla", 733181, 4384),
    "SR": P("Santa Rosa", "06", "Cuilapa", 396607, 2295),
    "SO": P("Sololá", "07", "Sololá", 421583, 1061),
    "TO": P("Totonicapán", "08", "Totonicapán", 418569, 1061),
    "QZ": P("Quetzaltenango", "09", "Quetzaltenango", 799101, 1951, "Quezaltenango", "Xelajú", capAlt=["Xela", "Xelajú", "Quezaltenango"]),
    "SU": P("Suchitepéquez", "10", "Mazatenango", 554695, 2510),
    "RE": P("Retalhuleu", "11", "Retalhuleu", 326828, 1856, "Retalhuléu"),
    "SM": P("San Marcos", "12", "San Marcos", 1032277, 2397),
    "HU": P("Huehuetenango", "13", "Huehuetenango", 1170669, 7403),
    "QC": P("Quiché", "14", "Santa Cruz del Quiché", 949261, 8378, "El Quiché"),
    "BV": P("Baja Verapaz", "15", "Salamá", 299476, 3124),
    "AV": P("Alta Verapaz", "16", "Cobán", 1215038, 8686),
    "PE": P("Petén", "17", "Flores", 545600, 35854, "El Petén"),
    "IZ": P("Izabal", "18", "Puerto Barrios", 408688, 9038),
    "ZA": P("Zacapa", "19", "Zacapa", 245374, 2690),
    "CQ": P("Chiquimula", "20", "Chiquimula", 415063, 2376),
    "JA": P("Jalapa", "21", "Jalapa", 342923, 2063),
    "JU": P("Jutiapa", "22", "Jutiapa", 488395, 3219),
}

FACTS = {
    "GU": dict(local="Departamento de Guatemala", demonym="Chapín (all Guatemalans)", dish="Pepián (a spiced stew) and tamales", drink="Coffee and atol de elote",
               club="CSD Municipal and Comunicaciones", landmark="The National Palace and Kaminaljuyú's mounds", historic="Kaminaljuyú, a Maya city now under the capital",
               known="Guatemala City, Central America's largest city", company="Cementos Progreso and Pollo Campero", maya="Kaminaljuyú",
               volcano="Pacaya Volcano and Lake Amatitlán", lang="Spanish and Kaqchikel"),
    "SA": dict(local="Departamento de Sacatepéquez", landmark="Antigua Guatemala's ruined churches and the Arch of Santa Catalina", unesco="Antigua Guatemala",
               historic="Antigua, the colonial capital until the earthquakes of 1773", known="Antigua's Holy Week processions and coffee farms",
               festival="Holy Week in Antigua, with carpets of coloured sawdust (alfombras)", drink="Antigua coffee", volcano="Volcán de Agua, Fuego and Acatenango",
               lang="Kaqchikel"),
    "SO": dict(local="Departamento de Sololá", wonder="Lake Atitlán, ringed by three volcanoes", known="Lake Atitlán and its Maya towns (Panajachel, Santiago Atitlán)",
               volcano="Lake Atitlán and the Atitlán, Tolimán and San Pedro volcanoes", lang="Kaqchikel and Tz'utujil (K'iche' too)", maya="Lake Atitlán's sunken Samabaj"),
    "QZ": dict(local="Departamento de Quetzaltenango", landmark="Xela's Central Park and the Fuentes Georginas hot springs", known="Xela, the second city, its language schools and hot springs",
               club="Xelajú MC", city="Quetzaltenango", volcano="Santa María Volcano and the active Santiaguito dome", lang="K'iche' and Mam", maya="The K'iche' Xelajú"),
    "TO": dict(local="Departamento de Totonicapán", known="Weaving, pottery and wooden masks, and its K'iche' community government (the 48 Cantons)",
               lang="K'iche' (almost all)", volcano=""),
    "CM": dict(local="Departamento de Chimaltenango", landmark="Iximché, the Kaqchikel capital", historic="Iximché, Guatemala's first Spanish capital (1524)",
               known="Vegetables for export and the giant kites of Sumpango (1 November)", festival="Sumpango's giant kite festival (All Saints' Day)",
               maya="Iximché", volcano="Acatenango (shared)", lang="Kaqchikel"),
    "ES": dict(local="Departamento de Escuintla", known="Sugar cane, Puerto Quetzal and the Pacific beaches", company="Puerto Quetzal and the sugar mills",
               volcano="Fuego and Pacaya (shared)", maya="Monte Alto's pot-bellied stone heads", lang="Spanish"),
    "SR": dict(local="Departamento de Santa Rosa", known="Monterrico's black-sand beaches and sea turtles", volcano="Tecuamburro and Lake Ayarza", lang="Xinca heritage"),
    "SU": dict(local="Departamento de Suchitepéquez", known="Mazatenango's carnival and the Pacific coast's farms", festival="Mazatenango Carnival", lang="K'iche'"),
    "RE": dict(local="Departamento de Retalhuleu", landmark="Takalik Abaj and the Xocomil water park", unesco="National Archaeological Park Tak'alik Ab'aj",
               historic="Tak'alik Ab'aj, where Olmec and Maya styles meet", known="Tak'alik Ab'aj and Xetulul theme park", maya="Tak'alik Ab'aj", lang="K'iche' and Mam"),
    "SM": dict(local="Departamento de San Marcos", high="Volcán Tajumulco (4,220 m), Central America's highest", known="Tajumulco and the Mexican border at Tecún Umán",
               volcano="Tajumulco and Tacaná", lang="Mam"),
    "HU": dict(local="Departamento de Huehuetenango", landmark="Zaculeu, the Mam capital", known="The Cuchumatanes mountains, coffee and Todos Santos Cuchumatán's horse race",
               festival="Todos Santos Cuchumatán's horse race (1 November)", drink="Huehuetenango coffee", maya="Zaculeu", volcano="The Cuchumatanes, Central America's highest non-volcanic range",
               lang="Mam, Q'anjob'al, Chuj, Jakaltek and more"),
    "QC": dict(local="Departamento de Quiché", landmark="Chichicastenango's market and Santo Tomás church", historic="Q'umarkaj, the K'iche' capital; the Popol Vuh's homeland",
               known="Chichicastenango's market, the Ixil Triangle and the civil war's massacres", maya="Q'umarkaj (Utatlán)", lang="K'iche' and Ixil",
               person="Rigoberta Menchú (Nobel Peace Prize 1992, born in Uspantán)"),
    "BV": dict(local="Departamento de Baja Verapaz", known="Rabinal's Achí dance-drama and the quetzal reserve", festival="Rabinal Achí, a Maya dance-drama (UNESCO intangible heritage)",
               volcano="", lang="Achi and Poqomchi'"),
    "AV": dict(local="Departamento de Alta Verapaz", wonder="Semuc Champey's turquoise pools", known="Semuc Champey, cardamom and coffee, and Cobán's orchids",
               drink="Cobán coffee and cardamom", volcano="", lang="Q'eqchi' and Poqomchi'", maya="Cancuén",
               festival="Rabin Ajau, the Maya beauty pageant of Cobán"),
    "PE": dict(local="Departamento de Petén", wonder="The Maya Biosphere Reserve and Lake Petén Itzá", landmark="Tikal's temples", unesco="Tikal National Park",
               historic="Tikal, one of the greatest Maya cities; Flores, the Itza capital Nojpetén, the last Maya kingdom (1697)", known="Tikal, El Mirador and the rainforest",
               maya="Tikal, El Mirador, Uaxactún and Yaxhá", volcano="Lake Petén Itzá", lang="Q'eqchi' and Itza'"),
    "IZ": dict(local="Departamento de Izabal", dialect="Garifuna, spoken in Lívingston", wonder="Río Dulce's canyon and Lake Izabal", landmark="Quiriguá's stelae and the Castillo de San Felipe",
               unesco="Archaeological Park and Ruins of Quiriguá", known="Lívingston's Garifuna culture, Río Dulce and the banana port of Puerto Barrios",
               maya="Quiriguá, with the tallest Maya stelae", volcano="Lake Izabal, the largest lake", lang="Q'eqchi' and Garifuna"),
    "ZA": dict(local="Departamento de Zacapa", known="The dry Motagua valley, melons and Zacapa rum", drink="Ron Zacapa", lang="Spanish"),
    "CQ": dict(local="Departamento de Chiquimula", landmark="The Basilica of Esquipulas, home of the Black Christ", known="Esquipulas's pilgrimage (15 January)",
               festival="The Black Christ of Esquipulas pilgrimage", lang="Ch'orti'"),
    "JA": dict(local="Departamento de Jalapa", known="Cattle, dairy and the eastern highlands", lang="Poqomam and Xinca heritage"),
    "JU": dict(local="Departamento de Jutiapa", known="The border with El Salvador and its cattle farms", volcano="Lake Güija and the Chingo volcano", lang="Xinca heritage"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
