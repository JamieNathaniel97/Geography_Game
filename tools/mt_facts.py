"""Malta's 6 regions (Malta_plan.md): the config for tools/build_country.py and the Learning card facts.
The 5 regions of the 2021 law (Northern, Port, Eastern, Southern, Western) and Gozo; the 68 local councils (the real local
level, but tiny) are downloaded for a close-up set later. Comino (part of Għajnsielem, in the Gozo region) gets an oval.
Card fact fields: see tools/at_facts.py; Malta's own three: temple (prehistoric temple or fortress), bay (bay, lagoon or
cliff), knights (Knights' or wartime heritage). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/mt/wiki/); facts not found are left out.
Shapes: geoBoundaries MLT ADM1 (public domain), the 68 local councils dissolved into the 6 regions by the councils' regions
in "Local councils of Malta" (tools/downloads/mt/wiki/lists/; geoBoundaries swaps the names of Xgħajra and Xagħra: corrected); fitted to Natural Earth's outline (FILL_A3).
Names: English, with the Maltese; Maltese on the cards.
Populations: the National Statistics Office, the 2021 census, by local council (the same table), summed by region; they add
up to 519,562, the census total. Areas: the councils' areas in the same table, summed. No games 5 and 6 (the regions have
no flags of their own on Commons; the councils' are for the close-up set).
"""

A3, A2 = "MLT", "MT"
WINDOW = (14.1, 35.75, 14.65, 36.12)  # Malta, Comino and Gozo, with room for a tall phone screen
DETAIL = (14.15, 35.78, 14.6, 36.1)   # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "National Statistics Office, 2021 census", "2021", 519562
FLAGS = "no-flags"
FILL_A3 = False   # (Natural Earth's outline is coarse at this scale; the councils' own coast is kept)
SHAPES = dict(file="geoboundaries/MLT_ADM1.geojson", name="shapeName", groups={
    "N": ["Attard", "Balzan", "Mellieħa", "Mġarr", "Mosta", "Mtarfa", "Naxxar", "Saint Paul's Bay", "Saint John"],
    "P": ["Birgu", "Bormla", "Fgura", "Floriana", "Kalkara", "Paola", "Isla", "Tarxien", "Valletta", "Xagħra", "Żabbar"],   # (geoBoundaries swaps the names of Xgħajra (Malta) and Xagħra (Gozo)),
    "E": ["Birkirkara", "Għargħur", "Gżira", "Iklin", "Lija", "Msida", "Pembroke", "Pietà", "Saint Julian's", "Sliema", "Swieqi", "Ta' Xbiex"],
    "S": ["Birżebbuġa", "Għaxaq", "Gudja", "Ħamrun", "Luqa", "Marsa", "Marsaskala", "Marsaxlokk", "Qormi", "Saint Lucia's", "Santa Venera", "Żejtun"],
    "W": ["Dingli", "Kirkop", "Mdina", "Mqabba", "Qrendi", "Rabat Malta", "Safi", "Siġġiewi", "Żebbuġ Malta", "Żurrieq"],
    "G": ["Fontana", "Ghajnsielem", "Gharb", "Ghasri", "Kerċem", "Munxar", "Nadur", "Qala", "Saint Lawerence", "Sannat", "Rabat Gozo", "Xgħajra", "Xewkija", "Żebbuġ Gozo"]})
ISLES = [("G", (14.336, 36.012), 0.022, 0.016)]   # Comino
CAP_LL = {"St. Paul's Bay": [14.401, 35.948], "Tarxien": [14.513, 35.866], "San Ġwann": [14.476, 35.909], "Qormi": [14.472, 35.876], "Rabat": [14.399, 35.882],
          "Victoria": [14.239, 36.044]}

K = "Region"


def P(name, seat, pop, area, mt, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} Region", mt] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw}), mt


_P = {
    "N": P("Northern", "St. Paul's Bay", 123866, 82.1, "Reġjun Tramuntana", "North", "Tramuntana", capAlt=["St Paul's Bay", "San Pawl il-Baħar"]),
    "E": P("Eastern", "San Ġwann", 115908, 20.3, "Reġjun Lvant", "East", "Lvant", capAlt=["San Gwann"], capNote="San Ġwann (just outside the region)"),
    "S": P("Southern", "Qormi", 106593, 50.1, "Reġjun Nofsinhar", "South", "Nofsinhar"),
    "P": P("Port", "Tarxien", 70675, 15.9, "Reġjun Port", "Harbour", "Port Region"),
    "W": P("Western", "Rabat", 63233, 83.2, "Reġjun Punent", "West", "Punent", capAlt=["Ir-Rabat"]),
    "G": P("Gozo", "Victoria", 39287, 68.7, "Reġjun Għawdex", "Gozo Region", "Għawdex", "Ghawdex", capAlt=["Rabat", "Ir-Rabat"], notTypo=["Western"]),
}
PARTS = {c: v[0] for c, v in _P.items()}

FACTS = {
    "P": dict(demonym="Maltese", dialect="Maltese and English (both official)", dish="Rabbit stew (stuffat tal-fenek) and pastizzi", drink="Kinnie (bitter orange soft drink) and Cisk lager",
              club="Valletta FC and Floriana FC", landmark="St John's Co-Cathedral, with Caravaggio's 'Beheading of St John'", unesco="The City of Valletta",
              known="Valletta, the capital, built by the Knights after 1565, and the Three Cities across the Grand Harbour",
              knights="The Great Siege of 1565, when the Knights held off the Ottomans", temple="Fort St Angelo in Birgu and Valletta's bastions",
              historic="The George Cross, awarded to the whole island for its siege in the Second World War (1942)", festival="The Malta Carnival"),
    "S": dict(known="Marsaxlokk's fishing harbour and the Freeport at Birżebbuġa", temple="Għar Dalam cave, with the earliest signs of people on Malta (about 5900 BC)",
              bay="Marsaxlokk Bay and St Peter's Pool", company="Malta Freeport"),
    "W": dict(known="Mdina, the old walled capital, and Rabat", temple="Ħaġar Qim and Mnajdra temples (about 3600 BC, UNESCO)", unesco="The Megalithic Temples of Malta",
              bay="The Dingli Cliffs and the Blue Grotto", knights="St Paul's Catacombs in Rabat", high="Ta' Dmejrek on the Dingli Cliffs, 253 m"),
    "N": dict(known="St Paul's Bay, Mellieħa and the Mosta Rotunda", bay="Golden Bay and Għajn Tuffieħa", knights="The Mosta Dome, hit by a bomb that didn't explode (1942)"),
    "E": dict(known="Sliema and St Julian's, the busiest seaside towns", company="The gaming and financial firms of the St Julian's area", bay="Balluta Bay and Spinola Bay"),
    "G": dict(known="Victoria (Rabat) and the quieter sister island", temple="Ġgantija, temples older than the pyramids (about 3600 BC, UNESCO)",
              knights="The Citadel of Victoria", bay="Comino's Blue Lagoon and Gozo's Wied il-Għasri", wonder="The Inland Sea at Dwejra (the Azure Window fell in 2017)"),
}
for _c, _f in FACTS.items():
    _f["local"] = _P[_c][1]
    _f["lang"] = "Maltese"
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
