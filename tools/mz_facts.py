"""Mozambique's 10 provinces and Maputo City (Mozambique_plan.md): the config for tools/build_country.py and the Learning card
facts. Card fact fields: see tools/at_facts.py; Mozambique's own three: beach (beach, island or coral reef), heritage
(Portuguese heritage), lang (main language besides Portuguese). Written from general knowledge and the downloaded
Wikipedia articles (tools/downloads/mz/wiki/); facts not found are left out. The insurgency in Cabo Delgado: a plain line
on its card.
Shapes: Natural Earth's 11 (current); it gives Maputo City and Maputo Province the same code, so the small one is the city
(NE_FIX).
Names: Portuguese, with and without accents, and English.
Populations and areas: INE, the 2017 census (the provinces' table in "Provinces of Mozambique"; Wikidata's Tete figure
differs, so the table is used throughout); they add up to 28,861,863. No games 5 and 6 (4 flags of 11 on Commons).
"""

A3, A2 = "MOZ", "MZ"
WINDOW = (27.0, -28.5, 44.0, -9.0)    # Mozambique and its neighbours, with room for a tall phone screen
DETAIL = (30.2, -26.9, 41.0, -10.4)   # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "INE, 2017 census", "2017", 28861863
FLAGS = "flags"
NE_FIX = {("MZ-L", "Maputo"): lambda r: "MPM" if r.geometry.area < 0.05 else "L"}
CAP_LL = {"Pemba": [40.517, -12.974], "Xai-Xai": [33.644, -25.052], "Inhambane": [35.383, -23.865], "Chimoio": [33.483, -19.116],
          "Maputo": [32.589, -25.966], "Matola": [32.459, -25.962], "Nampula": [39.267, -15.117], "Lichinga": [35.242, -13.313],
          "Beira": [34.839, -19.844], "Tete": [33.587, -16.157], "Quelimane": [36.888, -17.878]}

K = "Province"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} Province", f"Província de {name}"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area,
                **{"kind": K, **kw})


PARTS = {
    "MPM": dict(name="Maputo City", names=["Maputo", "Cidade de Maputo", "City of Maputo", "Lourenço Marques"], capital="Maputo", capAlt=["Lourenço Marques"],
                pop=1101170, area=347, kind="Capital city", notTypo=["Maputo Province"]),
    "L": P("Maputo Province", "Matola", 2507098, 26011, notTypo=["Maputo City"]),
    "P": P("Cabo Delgado", "Pemba", 2333278, 86625, "Cape Delgado"),
    "G": P("Gaza", "Xai-Xai", 1446654, 75709),
    "I": P("Inhambane", "Inhambane", 1496824, 68615),
    "B": P("Manica", "Chimoio", 1911237, 61661),
    "N": P("Nampula", "Nampula", 6102867, 81606),
    "A": P("Niassa", "Lichinga", 1865976, 129056),
    "S": P("Sofala", "Beira", 2221803, 68018),
    "T": P("Tete", "Tete", 2764169, 100724),
    "Q": P("Zambezia", "Quelimane", 5110787, 105008, "Zambézia"),
}
PARTS["L"]["names"] = ["Província de Maputo", "Maputo Provincia"]

FACTS = {
    "MPM": dict(local="Cidade de Maputo", demonym="Maputense", dish="Matapa (cassava leaves with peanuts and coconut) and piri-piri prawns", drink="2M and Laurentina beers",
                festival="Marrabenta Festival", club="Ferroviário de Maputo and Costa do Sol", landmark="The Iron House (Casa de Ferro), the railway station and the Fortress",
                historic="Lourenço Marques, the Portuguese colonial capital, renamed in 1976", known="The capital: avenues of acacias and jacarandas, marrabenta music and the seafood market",
                person="Eusébio (footballer, born in Maputo)", company="CFM (ports and railways) and Mcel", beach="Costa do Sol beach and Inhaca Island across the bay",
                heritage="The railway station (1910) and the Fortress of Our Lady of the Conception", lang="Changana (Tsonga)"),
    "L": dict(local="Província de Maputo", known="Matola's industry, the Maputo Special Reserve and Ponta do Ouro's diving", company="Mozal aluminium smelter",
              beach="Ponta do Ouro and the Maputo Special Reserve's coast", lang="Changana and Ronga", wonder="Maputo Special Reserve's elephants"),
    "G": dict(local="Província de Gaza", river="Limpopo", wonder="Limpopo National Park (part of the Great Limpopo Transfrontier Park)", known="The Limpopo valley's farms and Bilene's lagoon",
              beach="Bilene's lagoon and Xai-Xai's beaches", lang="Changana", person="Samora Machel (first president, born in Chilembene)"),
    "I": dict(local="Província de Inhambane", wonder="The Bazaruto Archipelago and Tofo's whale sharks", landmark="Inhambane's old town and its cathedral",
              known="Tofo, Vilanculos and the Bazaruto islands, and its coconut palms", beach="Tofo and the Bazaruto Archipelago (dugongs)",
              heritage="Inhambane's 18th-century cathedral, one of the oldest towns", lang="Tsonga, Chopi and Bitonga", festival="The timbila xylophone orchestras of the Chopi (UNESCO intangible heritage)"),
    "S": dict(local="Província de Sofala", river="Zambezi (south bank) and Púnguè", wonder="Gorongosa National Park", known="Beira, the second city and port, Gorongosa, and Cyclone Idai (2019)",
              city="Beira", company="Port of Beira", beach="Beira's beaches", heritage="Sofala, the old gold-trading port of the Swahili and the Portuguese", lang="Sena and Ndau"),
    "B": dict(local="Província de Manica", high="Monte Binga (2,436 m), Mozambique's highest", wonder="The Chimanimani mountains", known="Chimoio, the Beira Corridor and the Chimanimani mountains",
              lang="Shona (Manyika and Ndau)", heritage="Gold mining since Great Zimbabwe's time"),
    "T": dict(local="Província de Tete", river="Zambezi", landmark="The Cahora Bassa dam and its lake", known="Coal at Moatize, Cahora Bassa's hydropower and the Tete bridge",
              company="Hidroeléctrica de Cahora Bassa and the Moatize coal mines", lang="Nyungwe", heritage="Tete, a Portuguese trading post on the Zambezi (1531)",
              beach="Lake Cahora Bassa"),
    "Q": dict(local="Província da Zambézia", river="Zambezi (north bank)", known="Quelimane, coconuts and tea at Gurúè, and the Zambezi delta", lang="Lomwe and Chuabo",
              drink="Gurúè tea", beach="Zalala beach", heritage="Quelimane, where Vasco da Gama landed (1498)"),
    "N": dict(local="Província de Nampula", landmark="The Island of Mozambique's fortress of São Sebastião", unesco="Island of Mozambique",
              historic="The Island of Mozambique, the Portuguese capital of East Africa until 1898", known="The most populous province, the Island of Mozambique and Nacala's port",
              beach="The Island of Mozambique and Nacala's bay", heritage="The Island of Mozambique's stone town", lang="Makhuwa", company="Nacala port"),
    "P": dict(local="Província de Cabo Delgado", wonder="The Quirimbas Archipelago and National Park", known="The Quirimbas, Ibo Island, the Rovuma gas fields and an insurgency since 2017",
              beach="The Quirimbas Archipelago", heritage="Ibo Island's Portuguese fort (São João Baptista)", lang="Makonde and Makhuwa (and Mwani on the coast)",
              company="The Rovuma basin's liquefied natural gas projects"),
    "A": dict(local="Província do Niassa", wonder="Lake Niassa (Malawi) and the Niassa Special Reserve, one of Africa's largest", known="The largest and emptiest province, its lake and wild reserve",
              beach="Lake Niassa's shores", lang="Yao and Nyanja"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
