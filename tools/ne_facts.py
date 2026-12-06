"""Niger's 7 regions and Niamey (Niger_plan.md): the config for tools/build_country.py and the Learning card facts. The
2023 coup: the country card's government line ("Military junta"), nothing drawn.
Card fact fields: see tools/at_facts.py; Niger's own three: desert (desert or mountains), ethnic (main ethnic group), town
(trade or festival town). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/ne/wiki/);
facts not found are left out.
Shapes: OpenStreetMap's 8 (osm/admin4.geojson, ODbL: credited; geoBoundaries has only 6); fitted to Natural Earth's
outline (FILL_A3).
Names: French and English; Hausa on the cards (Yankin Agadez...).
Populations: INS Niger's 2020 estimates by region (the table in "Regions of Niger"; the census is 2012), the latest set
for all eight; they add up to 24,166,090. Areas: the same table. No games 5 and 6 (the regions have no flags).
"""

A3, A2 = "NER", "NE"
WINDOW = (-1.0, 9.5, 17.5, 25.0)      # Niger and its neighbours, with room for a tall phone screen
DETAIL = (0.1, 11.6, 16.1, 23.6)      # where the high-resolution shoreline (the Niger, Lake Chad) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "INS Niger, 2020 estimates by region (the census is 2012)", "2020", 24166090
LANDLOCKED = True
FLAGS = "no-flags"
FILL_A3 = True
CARVE = True   # (OpenStreetMap's Tillabéri region has no hole for Niamey: the capital is cut out of it)
SHAPES = dict(file="osm/admin4.geojson", name="ISO3166-2", groups={c: [f"NE-{c}"] for c in ["1", "2", "3", "4", "5", "6", "7", "8"]})
CAP_LL = {"Agadez": [7.991, 16.974], "Diffa": [12.611, 13.316], "Dosso": [3.194, 13.049], "Maradi": [7.102, 13.500], "Tahoua": [5.269, 14.889],
          "Tillabéri": [1.453, 14.212], "Zinder": [8.988, 13.805], "Niamey": [2.111, 13.512]}

K = "Region"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    plain = name.replace("é", "e")
    return dict(name=name, names=[n for n in dict.fromkeys([plain, f"{name} Region", f"Région de {name}", f"Yankin {name}"] + list(names)) if n != name],
                capital=seat, capAlt=[c for c in dict.fromkeys([seat.replace("é", "e")] + list(capAlt)) if c != seat], pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "8": dict(name="Niamey", names=["Niamey Capital District", "Communauté urbaine de Niamey"], capital="Niamey", pop=1447860, area=402, kind="Capital district"),
    "1": P("Agadez", "Agadez", 687540, 667799, capAlt=["Agades"]),
    "2": P("Diffa", "Diffa", 837290, 156906),
    "3": P("Dosso", "Dosso", 2873180, 33850),
    "4": P("Maradi", "Maradi", 4796950, 41796),
    "5": P("Tahoua", "Tahoua", 4692990, 113371),
    "6": P("Tillabéri", "Tillabéri", 3839210, 97251, "Tillaberi", "Tillabery"),
    "7": P("Zinder", "Zinder", 4991070, 155778),
}

FACTS = {
    "8": dict(local="Niamey", demonym="Nigerien", dialect="Zarma (Djerma) and Hausa; French", dish="Dambou (millet couscous with moringa) and kilishi (spiced dried meat)",
              drink="Bissap (hibiscus) and strong green tea", club="AS FAN and Sahel SC", landmark="The Grand Mosque and the National Museum (with the Tree of Ténéré's trunk)",
              historic="Niamey, a village made the colony's capital in 1926", known="The capital on the Niger river", river="Niger", ethnic="Zarma, with every group",
              town="The Grand Marché and the Petit Marché"),
    "1": dict(local="Yankin Agadez", unesco="Air and Ténéré Natural Reserves; Historic Centre of Agadez", landmark="The Grand Mosque of Agadez and its 27 m mud-brick minaret",
              high="Mont Idoukal-n-Taghès (2,022 m), Niger's highest", wonder="The Ténéré's dunes, where the Tree of Ténéré once stood alone",
              historic="The Sultanate of Agadez (from the 15th century), on the caravan routes", known="Agadez, the Aïr Mountains, the Ténéré and Arlit's uranium",
              company="The uranium mines at Arlit", desert="The Aïr Mountains and the Ténéré desert", ethnic="Tuareg", town="Agadez, gateway to the Sahara; the Cure Salée at In-Gall"),
    "2": dict(local="Yankin Diffa", known="Diffa, the Komadougou Yobé river and the Lake Chad basin; attacks by Boko Haram since 2015", river="Komadougou Yobé",
              company="The Agadem oil fields", ethnic="Kanuri, Fulani and Toubou", desert="The Sahara's southern edge"),
    "3": dict(local="Yankin Dosso", known="Dosso and its traditional ruler, the Djermakoye", historic="The Zarma chiefdom of Dosso, ruled by the Djermakoye", river="Niger",
              ethnic="Zarma", town="Gaya, the border market with Benin and Nigeria"),
    "4": dict(local="Yankin Maradi", known="Maradi, Niger's trading capital, linked to Kano in Nigeria", historic="Maradi, founded by Hausa rulers of Katsina in exile (19th century)",
              ethnic="Hausa", town="Maradi, the economic capital"),
    "5": dict(local="Yankin Tahoua", known="Tahoua and the farmland and herders of the Ader", ethnic="Hausa and Tuareg"),
    "6": dict(local="Yankin Tillabéri", unesco="W-Arly-Pendjari Complex (W National Park)", wonder="The last West African giraffes, at Kouré", river="Niger",
              known="Tillabéri, W National Park and the Kouré giraffes; attacks in the 'three borders' area", ethnic="Zarma and Songhai", town="Ayorou's Sunday market on the Niger"),
    "7": dict(local="Yankin Zinder", historic="Zinder, capital of the Sultanate of Damagaram and of the colony until 1926", landmark="The Sultan's Palace in Zinder's old quarter (Birni)",
              known="Zinder, the old capital, and its Birni and Zengou quarters", company="SORAZ, Niger's oil refinery", ethnic="Hausa and Kanuri", town="Zinder's Birni, the old walled town"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
