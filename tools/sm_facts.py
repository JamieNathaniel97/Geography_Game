"""San Marino's 9 castelli (San_Marino_plan.md): the config for tools/build_country.py and the Learning card facts.
Card fact fields: see tools/at_facts.py; San Marino's own three: tower (tower or fortress), view (Monte Titano or a view),
tradition (old town or tradition). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/sm/wiki/); facts not found are left out.
Shapes: geoBoundaries SMR ADM1 (from OpenStreetMap: ODbL, credited), the 9; fitted to Natural Earth's outline (FILL_A3).
Natural Earth's 9 are misplaced (Borgo Maggiore's town falls in its Domagnano, the City's in its Borgo Maggiore): not used.
Names: Italian.
Populations: the Statistics Office (Ufficio Informatica, Tecnologia, Dati e Statistica), 31 December 2025 (via
citypopulation.de); they add up to 34,172, the national total. Areas: the same source (hectares, as km²).
Games 5 and 6 use the 9 castelli's coats of arms (all on Commons).
"""

A3, A2 = "SMR", "SM"
WINDOW = (12.36, 43.87, 12.56, 44.0)  # San Marino and its neighbours, with room for a tall phone screen
DETAIL = (12.39, 43.88, 12.53, 43.99) # where the high-resolution data was downloaded (landlocked)
POP_SOURCE, POP_YEAR, TOTAL = "Statistics Office, 31 December 2025", "2025", 34172
FLAGS, EMBLEMS = "coats", True
LANDLOCKED = True
FILL_A3 = True
SHAPES = dict(file="geoboundaries/SMR_ADM1.geojson", name="shapeName", groups={"01": ["Acquaviva"], "02": ["Chiesanuova"], "03": ["Domagnano"], "04": ["Faetano"],
              "05": ["Fiorentino"], "06": ["Borgo Maggiore"], "07": ["Città di San Marino"], "08": ["Montegiardino"], "09": ["Serravalle"]})
CAP_LL = {"Acquaviva": [12.418, 43.946], "Borgo Maggiore": [12.448, 43.942], "Chiesanuova": [12.421, 43.906], "San Marino": [12.447, 43.936], "Domagnano": [12.468, 43.948],
          "Faetano": [12.485, 43.937], "Fiorentino": [12.456, 43.910], "Montegiardino": [12.476, 43.915], "Serravalle": [12.468, 43.968]}

K = "Castello"


def P(name, pop, area, *names, seat=None, **kw):
    return dict(name=name, names=[f"Castello di {name}", f"{name} (castello)"] + list(names), capital=seat or name, capAlt=[], pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "09": P("Serravalle", 11265, 10.53, "Dogana"),
    "06": P("Borgo Maggiore", 7006, 9.01, "Borgo"),
    "07": P("City of San Marino", 4158, 7.09, "Città di San Marino", "San Marino", "Città", seat="San Marino", kind="Capital (castello)"),
    "03": P("Domagnano", 3613, 6.62),
    "05": P("Fiorentino", 2588, 6.57),
    "01": P("Acquaviva", 2147, 4.86),
    "04": P("Faetano", 1216, 7.75),
    "02": P("Chiesanuova", 1192, 5.46),
    "08": P("Montegiardino", 987, 3.31),
}

FACTS = {
    "07": dict(demonym="Sammarinese", dialect="Italian; the Romagnol dialect", dish="Torta Tre Monti (a layered wafer cake) and piadina", drink="Sangiovese and the Moscato of San Marino",
               club="SS Folgore Falciano and SP Tre Fiori", landmark="The Palazzo Pubblico, the government's seat", historic="Said to be the oldest republic, founded by St Marinus in 301",
               unesco="San Marino Historic Centre and Mount Titano", tower="Guaita and Cesta, the first and second of the Three Towers", view="Monte Titano's cliffs, 739 m",
               tradition="The Captains Regent, two heads of state chosen every six months (since 1243)", known="The City of San Marino on the top of Monte Titano", high="Monte Titano, 739 m"),
    "06": dict(known="Borgo Maggiore, the market town below the city", view="The cable car up to the City of San Marino", tradition="The Thursday market, held since the 13th century"),
    "09": dict(known="Serravalle and Dogana, the largest castello and business centre", club="The San Marino Stadium", landmark="The San Marino Stadium in Serravalle",
               tradition="Dogana, the main crossing from Italy"),
    "03": dict(known="Domagnano on the eastern slope", historic="The Domagnano treasure, Ostrogothic jewels of the 5th century"),
    "05": dict(known="Fiorentino in the south", tower="The ruins of the Montecerreto castle"),
    "01": dict(known="Acquaviva at the foot of Monte Cerreto", view="The Baldasserona cave of St Marinus"),
    "04": dict(known="Faetano, which joined San Marino in 1463", view="The Marano valley"),
    "02": dict(known="Chiesanuova, the westernmost castello", tradition="The Church of San Giovanni Battista"),
    "08": dict(known="Montegiardino, the smallest castello", tradition="Its walled medieval centre"),
}
for _c, _f in FACTS.items():
    _f["local"] = PARTS[_c]["names"][0]
    _f["lang"] = "Italian"
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
