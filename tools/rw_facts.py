"""Rwanda's 4 provinces and Kigali City (Rwanda_plan.md): the config for tools/build_country.py and the Learning card facts.
Decided by the user on 2026-12-04: 5 parts (the 30 districts are downloaded for later).
Card fact fields: see tools/at_facts.py; Rwanda's own three: lake (lake or volcano), memorial (genocide memorial), coffee
(coffee or tea). The memorial only where there's a main one (the user, 2026-12-04): Kigali (Gisozi), Southern (Murambi),
Eastern (Nyamata and Ntarama), Western (Bisesero); Northern's card leaves it out. No repeats: those four memorials are also
the World Heritage site (2023), so the UNESCO fact names another site where there is one (Nyungwe, Western) and is left
out otherwise. Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/rw/wiki/); facts not
found are left out.
Shapes: geoBoundaries RWA ADM1 (CC BY 4.0: credited), the 5; fitted to Natural Earth's outline (FILL_A3).
Names: English, Kinyarwanda and French.
Populations: NISR, the 2022 census (via Wikidata); they add up to the national total, 13,246,394. Areas: the provinces'
articles. No games 5 and 6 (the provinces have no flags).
"""

A3, A2 = "RWA", "RW"
WINDOW = (27.5, -4.5, 32.0, 0.5)      # Rwanda and its neighbours, with room for a tall phone screen
DETAIL = (28.8, -2.9, 30.9, -1.0)     # where the high-resolution shoreline (Lake Kivu and the lakes) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "NISR, 2022 census (via Wikidata)", "2022", 13246394
LANDLOCKED = True
FLAGS = "no-flags"
FILL_A3 = True
FIT_LIGHT = True   # (the provinces cover Lake Kivu's edge and the Akagera lakes: cut to the high-resolution land)
SHAPES = dict(file="geoboundaries/RWA_ADM1.geojson", name="shapeISO", groups={c: [f"RW-{c}"] for c in ["01", "02", "03", "04", "05"]})
CAP_LL = {"Kigali": [30.059, -1.944], "Rwamagana": [30.435, -1.949], "Byumba": [30.067, -1.578], "Karongi": [29.348, -2.060], "Nyanza": [29.750, -2.350]}

K = "Province"

PARTS = {
    "01": dict(name="Kigali", names=["Kigali City", "City of Kigali", "Umujyi wa Kigali", "Ville de Kigali"], capital="Kigali", pop=1745555, area=730,
               kind="City (the capital)"),
    "02": dict(name="Eastern Province", names=["Eastern", "East", "Intara y'Iburasirazuba", "Iburasirazuba", "Province de l'Est"], capital="Rwamagana",
               pop=3563145, area=9813, kind=K),
    "03": dict(name="Northern Province", names=["Northern", "North", "Intara y'Amajyaruguru", "Amajyaruguru", "Province du Nord"], capital="Byumba",
               capAlt=["Gicumbi"], pop=2038511, area=3276, kind=K),
    "04": dict(name="Western Province", names=["Western", "West", "Intara y'Iburengerazuba", "Iburengerazuba", "Province de l'Ouest"], capital="Karongi",
               capAlt=["Kibuye"], pop=2896484, area=5883, kind=K),
    "05": dict(name="Southern Province", names=["Southern", "South", "Intara y'Amajyepfo", "Amajyepfo", "Province du Sud"], capital="Nyanza",
               pop=3002699, area=5963, kind=K),
}

FACTS = {
    "01": dict(local="Umujyi wa Kigali", demonym="Rwandan (Umunyarwanda)", dialect="Kinyarwanda, spoken by all; English and French", dish="Brochettes (goat skewers) and isombe (cassava leaves)",
               drink="Rwandan coffee and urwagwa (banana beer)", festival="Umuganda, the monthly community clean-up day",
               club="APR FC and Rayon Sports", landmark="The Kigali Convention Centre and the Inema Arts Centre", historic="Kigali, the capital since independence (1962)",
               known="The clean, hilly capital", company="RwandAir and MTN Rwanda",
               memorial="Kigali Genocide Memorial at Gisozi, where over 250,000 victims are buried", coffee="Kigali's coffee shops (Question Coffee) and exports"),
    "02": dict(local="Intara y'Iburasirazuba", wonder="Akagera National Park, Rwanda's savanna with the Big Five", known="Akagera's wildlife, lakes and cattle country",
               lake="Lakes Ihema and Muhazi, and the Akagera river", memorial="Nyamata and Ntarama churches, where thousands were killed"),
    "03": dict(local="Intara y'Amajyaruguru", high="Mount Karisimbi (4,507 m), Rwanda's highest", wonder="Volcanoes National Park, home of mountain gorillas",
               known="Musanze, the Virunga volcanoes and the mountain gorillas", festival="Kwita Izina, the baby gorilla naming ceremony", lake="The Virunga volcanoes and Lakes Burera and Ruhondo",
               coffee="Tea plantations and Irish potatoes"),
    "04": dict(local="Intara y'Iburengerazuba", wonder="Lake Kivu and Nyungwe Forest's chimpanzees", unesco="Nyungwe National Park (2023)", known="Lake Kivu's shore (Rubavu, Karongi, Rusizi) and Nyungwe Forest",
               lake="Lake Kivu", memorial="Bisesero, where Tutsi resisted on the hills", coffee="Lake Kivu's coffee and Nyungwe's tea"),
    "05": dict(local="Intara y'Amajyepfo", landmark="The King's Palace at Nyanza and the Ethnographic Museum in Huye", historic="Nyanza, the royal capital of the Kingdom of Rwanda",
               known="Huye (Butare), the university town, Nyanza's royal palace and Nyungwe's east", lake="The Nyungwe highlands' sources of the Nile",
               memorial="Murambi, a former school where some 50,000 were killed", coffee="Huye's coffee washing stations, among the finest in Africa"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
