"""Paraguay's 17 departments and Asunción (Paraguay_plan.md): the config for tools/build_country.py and the Learning card
facts. Card fact fields: see tools/at_facts.py; Paraguay's own three: guarani (the Guaraní name and what it means), mission
(Jesuit mission or colonial heritage), chaco (the Chaco, a river or a wetland). Written from general knowledge and the
downloaded Wikipedia articles (tools/downloads/py/wiki/); facts not found are left out.
Names: Spanish, with and without accents, and Guaraní (Wikidata's, Tetãvore ...) on the cards.
Populations and areas: INE, the 2022 census's final results (the departments' table in "Departments of Paraguay"; Wikidata's
figures are the preliminary ones); they add up to the national total, 6,109,903. Games 5 and 6 use the flags (all 18).
"""
import json as _json, pathlib as _pl

A3, A2 = "PRY", "PY"
WINDOW = (-64.5, -29.5, -52.5, -17.5)  # Paraguay and its neighbours, with room for a tall phone screen
DETAIL = (-62.7, -27.7, -54.2, -19.2)  # where the high-resolution shoreline (the rivers and Itaipú) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "INE, 2022 census (final results)", "2022", 6109903
LANDLOCKED = True
FLAGS = "flags"
CAP_LL = {"Asunción": [-57.636, -25.282], "Concepción": [-57.433, -23.400], "San Pedro de Ycuamandiyú": [-57.083, -24.083], "Caacupé": [-57.150, -25.383],
          "Villarrica": [-56.433, -25.750], "Coronel Oviedo": [-56.433, -25.450], "Caazapá": [-56.367, -26.200], "Encarnación": [-55.867, -27.333],
          "San Juan Bautista": [-57.150, -26.667], "Paraguarí": [-57.150, -25.617], "Ciudad del Este": [-54.611, -25.516], "Areguá": [-57.385, -25.312],
          "Pilar": [-58.300, -26.867], "Pedro Juan Caballero": [-55.733, -22.550], "Salto del Guairá": [-54.283, -24.067], "Villa Hayes": [-57.567, -25.100],
          "Fuerte Olimpo": [-57.867, -21.050], "Filadelfia": [-60.033, -22.350]}

K = "Department"
_ASCII = str.maketrans("áéíóúñÁÉÍÓÚÑ", "aeiounAEIOUN")


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    plain = name.translate(_ASCII)
    return dict(name=name, names=[n for n in dict.fromkeys([plain, f"{name} Department", f"Departamento de {name}"] + list(names)) if n != name],
                capital=seat, capAlt=[c for c in dict.fromkeys([seat.translate(_ASCII)] + list(capAlt)) if c != seat], pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "ASU": dict(name="Asunción", names=["Asuncion", "Distrito Capital", "Capital District"], capital="Asunción", capAlt=["Asuncion"],
                pop=462241, area=117, kind="Capital district", notTypo=["Central"]),
    "11": P("Central", "Areguá", 1883927, 2465, capAlt=["Aregua"], notTypo=["Asunción"]),
    "1": P("Concepción", "Concepción", 206181, 18051),
    "2": P("San Pedro", "San Pedro de Ycuamandiyú", 355175, 20002, capAlt=["San Pedro"]),
    "3": P("Cordillera", "Caacupé", 268037, 4948),
    "4": P("Guairá", "Villarrica", 179555, 3846),
    "5": P("Caaguazú", "Coronel Oviedo", 431519, 11474),
    "6": P("Caazapá", "Caazapá", 139479, 9496),
    "7": P("Itapúa", "Encarnación", 449642, 16525),
    "8": P("Misiones", "San Juan Bautista", 111142, 9556),
    "9": P("Paraguarí", "Paraguarí", 200472, 8705),
    "10": P("Alto Paraná", "Ciudad del Este", 763702, 14895),
    "12": P("Ñeembucú", "Pilar", 76719, 12147),
    "13": P("Amambay", "Pedro Juan Caballero", 179412, 12933),
    "14": P("Canindeyú", "Salto del Guairá", 191114, 14667, capAlt=["Saltos del Guairá"]),
    "15": P("Presidente Hayes", "Villa Hayes", 123313, 72907),
    "16": P("Alto Paraguay", "Fuerte Olimpo", 17195, 82349),
    "19": P("Boquerón", "Filadelfia", 71078, 91669),
}

_wd = _json.loads((_pl.Path(__file__).resolve().parent / "downloads" / "py" / "wikidata.json").read_text(encoding="utf8"))

FACTS = {
    "ASU": dict(demonym="Asunceño", dish="Sopa paraguaya (a solid corn bread) and chipa", drink="Tereré (iced yerba mate) and mate",
                festival="San Juan's night fire festival (June)", club="Olimpia and Cerro Porteño", river="Paraguay", landmark="The Palacio de los López and the National Pantheon of the Heroes",
                historic="Asunción, founded in 1537, 'the mother of cities' of the Río de la Plata", known="The capital on the Paraguay river and its bay",
                company="Banco Nacional de Fomento and Tigo Paraguay", guarani="Paraguay: the country's Guaraní name for its capital", mission="The Cathedral and the Casa de la Independencia",
                chaco="The Paraguay river and the Bay of Asunción"),
    "11": dict(known="The capital's suburbs: San Lorenzo, Luque, Capiatá, and Areguá's strawberries", landmark="Areguá's pottery and Lake Ypacaraí", festival="Areguá's Strawberry Festival",
               chaco="Lake Ypacaraí", city="San Lorenzo"),
    "10": dict(landmark="The Itaipú Dam on the Paraná, shared with Brazil", known="Ciudad del Este's free-trade shops, Itaipú and the Triple Frontier", company="Itaipú Binacional",
               city="Ciudad del Este", wonder="The Monday Falls (Saltos del Monday)", guarani="Paraná, 'like the sea'", chaco="The Paraná river and Itaipú's lake"),
    "7": dict(landmark="The Jesuit missions of Trinidad and Jesús", unesco="Jesuit Missions of La Santísima Trinidad de Paraná and Jesús de Tavarangue",
              known="Encarnación's carnival and beaches on the Paraná, and the Jesuit ruins", festival="The Encarnación Carnival", city="Encarnación",
              mission="La Santísima Trinidad de Paraná and Jesús de Tavarangue (18th century)", chaco="The Paraná river"),
    "8": dict(known="San Ignacio Guazú, the first Jesuit reduction, and its museum", mission="San Ignacio Guazú (1609) and Santa María de Fe", chaco="The Tebicuary river"),
    "19": dict(wonder="The Gran Chaco's dry forest", known="Filadelfia and the Mennonite colonies of the Chaco, and the Chaco War's battlefields", historic="The Chaco War with Bolivia (1932-1935)",
               dialect="Plautdietsch (Mennonite Low German) and Indigenous languages", chaco="The Dry Chaco", guarani="Boquerón, a Chaco War fort"),
    "16": dict(wonder="The Pantanal and the Chaco", known="The emptiest department, Fuerte Olimpo and the Pantanal", chaco="The Paraguayan Pantanal and the Paraguay river"),
    "15": dict(known="The Lower Chaco's cattle ranches and Villa Hayes, named after a US president who arbitrated the Chaco", historic="US President Rutherford Hayes's arbitration (1878)",
               chaco="The Humid Chaco and its palm savannas"),
    "1": dict(known="Concepción, a river port and gateway to the north", chaco="The Paraguay river and the Aquidabán", mission="Concepción's old port"),
    "2": dict(known="San Pedro's farms and the Paraguay river's east bank", chaco="The Jejuí and Paraguay rivers"),
    "3": dict(landmark="The Basilica of Caacupé", known="Caacupé's Virgin, Paraguay's patroness, and San Bernardino by Lake Ypacaraí", festival="The Caacupé pilgrimage (8 December)",
              mission="Caacupé's basilica", chaco="Lake Ypacaraí's north shore"),
    "4": dict(known="Villarrica, the 'city of poets', and Ybytyruzú's hills", mission="Villarrica's colonial church", chaco="The Ybytyruzú hills' streams"),
    "5": dict(known="Coronel Oviedo, a crossroads, and soy and cotton farms", chaco="The Tebicuary's sources"),
    "6": dict(known="Caazapá's Franciscan towns", mission="The Franciscan reductions of Caazapá and Yuty", chaco="The Tebicuary river"),
    "9": dict(known="Paraguarí's hills and Yaguarón's colonial church", mission="The Church of San Buenaventura de Yaguarón (18th century)", chaco="The Cordillera de los Altos"),
    "12": dict(known="Pilar and the wetlands of the south; Humaitá's ruined church from the Paraguayan War", historic="Humaitá's fortress in the War of the Triple Alliance (1864-1870)",
               chaco="The Ñeembucú wetlands", guarani="Ñeembucú, 'long murmur'"),
    "13": dict(known="Pedro Juan Caballero, twinned across the street with Brazil's Ponta Porã", wonder="Cerro Corá National Park", historic="Cerro Corá, where Francisco Solano López died (1870)",
               chaco="The Amambay hills"),
    "14": dict(known="Salto del Guairá, on the Brazilian border, and soy farms", wonder="Mbaracayú Forest Nature Reserve", chaco="The Paraná and the Mbaracayú forest"),
}
for _c, _f in FACTS.items():
    _gn = _wd.get(f"PY-{_c}", {}).get("local", {}).get("gn") if _c != "ASU" else "Paraguay"
    if _gn:
        _f["local"] = _gn
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
