"""North Macedonia's 8 statistical regions (North_Macedonia_plan.md): the config for tools/build_country.py and the
Learning card facts. North Macedonia has no level above its 80 municipalities and the City of Skopje, so the map has the
8 statistical regions (decided 2026-12-02; the municipalities are downloaded for later).
Card fact fields: see tools/at_facts.py; North Macedonia's own three: lake (lake or mountain), heritage (Ottoman or
Byzantine heritage), ethnic (main ethnic groups). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/mk/wiki/); facts not found are left out.
Shapes: Natural Earth's 84 municipalities (from before Kičevo absorbed four of them in 2013), merged into the regions
(MERGE) as the municipalities' ISO codes of 2020 group them (1xx Vardar, 2xx Eastern ... 8xx Skopje); Natural Earth's
"Skopje" (MK-85) is Petrovec. (geoBoundaries' MKD ADM1 has only 2 of the 8 regions, so it isn't used.)
Names: English, Macedonian (Cyrillic) and Albanian (official where a fifth of the people speak it).
Populations and areas: the 2021 census (State Statistical Office), the regions' table in "Statistical regions of North
Macedonia"; they add up to the national total, 1,836,713. The regions have no capitals: the capitals games use each
region's main town (as Slovenia's). No flag games (the regions have no symbols).
"""

A3, A2 = "MKD", "MK"
WINDOW = (17.5, 37.5, 26.0, 45.5)     # North Macedonia and its neighbours, with room for a tall phone screen
DETAIL = (20.4, 40.8, 23.1, 42.4)     # where the high-resolution shoreline (Lakes Ohrid, Prespa and Dojran) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "State Statistical Office, 2021 census", "2021", 1836713
LANDLOCKED = True
FLAGS = "no-flags"
CAP_LL = {"Skopje": [21.431, 41.996], "Štip": [22.195, 41.745], "Kumanovo": [21.714, 42.132], "Bitola": [21.334, 41.031],
          "Tetovo": [20.971, 42.010], "Strumica": [22.643, 41.437], "Ohrid": [20.802, 41.117], "Veles": [21.775, 41.716]}

MERGE = {
    "SK": ["MK-29", "MK-68", "MK-38", "MK-84", "MK-09", "MK-79", "MK-77", "MK-17", "MK-01", "MK-39", "MK-02", "MK-32", "MK-34", "MK-70",
           "MK-74", "MK-82", "MK-85"],
    "PO": ["MK-50", "MK-19", "MK-35", "MK-75", "MK-76", "MK-06", "MK-16", "MK-30", "MK-08"],
    "NE": ["MK-48", "MK-44", "MK-65", "MK-71", "MK-47", "MK-43"],
    "SW": ["MK-72", "MK-78", "MK-21", "MK-12", "MK-58", "MK-22", "MK-52", "MK-57", "MK-31", "MK-28", "MK-40", "MK-61", "MK-15"],
    "PE": ["MK-66", "MK-55", "MK-62", "MK-04", "MK-27", "MK-45", "MK-53", "MK-46", "MK-25"],
    "SE": ["MK-56", "MK-26", "MK-10", "MK-73", "MK-05", "MK-18", "MK-11", "MK-41", "MK-07", "MK-64"],
    "EA": ["MK-23", "MK-51", "MK-03", "MK-60", "MK-63", "MK-81", "MK-37", "MK-83", "MK-42", "MK-33", "MK-14"],
    "VA": ["MK-36", "MK-80", "MK-67", "MK-54", "MK-49", "MK-69", "MK-20", "MK-13", "MK-24"],
}
# (the builder keys Natural Earth's rows by the part of the ISO code after "MK-")
MERGE = {k: [c.split("-")[1] for c in v] for k, v in MERGE.items()}

K = "Statistical region"


def P(name, mk, sq, seat, pop, area, *names, capAlt=(), **kw):
    short = name.replace(" Statistical Region", "")
    return dict(name=name, names=[short, f"{short} Region", mk, mk.replace(" регион", ""), sq] + list(names), capital=seat,
                capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "SK": P("Skopje Statistical Region", "Скопски регион", "Rajoni i Shkupit", "Skopje", 607007, 1812, "Skopski region", "Shkupi",
            capAlt=["Скопје", "Shkup", "Shkupi"]),
    "PO": P("Polog Statistical Region", "Полошки регион", "Rajoni i Pollogut", "Tetovo", 251552, 2416, "Poloshki region", "Pollogu",
            capAlt=["Тетово", "Tetova"]),
    "NE": P("Northeastern Statistical Region", "Североисточен регион", "Rajoni Verilindor", "Kumanovo", 152982, 2310, "North East",
            "North Eastern", "Severoistočen region", capAlt=["Куманово", "Kumanova"]),
    "SW": P("Southwestern Statistical Region", "Југозападен регион", "Rajoni Jugperëndimor", "Ohrid", 177398, 3340, "South West",
            "South Western", "Jugozapaden region", capAlt=["Охрид", "Ohri"]),
    "PE": P("Pelagonia Statistical Region", "Пелагониски регион", "Rajoni i Pellagonisë", "Bitola", 210431, 4717, "Pelagonija",
            "Pelagoniski region", capAlt=["Битола", "Manastir"]),
    "SE": P("Southeastern Statistical Region", "Југоисточен регион", "Rajoni Juglindor", "Strumica", 148387, 2739, "South East",
            "South Eastern", "Jugoistočen region", capAlt=["Струмица", "Strumitsa"]),
    "EA": P("Eastern Statistical Region", "Источен регион", "Rajoni Lindor", "Štip", 150234, 3537, "East", "Istočen region",
            capAlt=["Штип", "Stip", "Shtip"]),
    "VA": P("Vardar Statistical Region", "Вардарски регион", "Rajoni i Vardarit", "Veles", 138722, 4042, "Vardarski region",
            capAlt=["Велес", "Velesi"]),
}

FACTS = {
    "SK": dict(local="Скопски регион (Skopski region)", demonym="Skopjan", dialect="Albanian, spoken by about a quarter (Čair, Saraj, Aračinovo)",
               dish="Tavče gravče (baked beans) and ajvar", drink="Skopsko beer and rakija", festival="Skopje Jazz Festival and Skopje Summer Festival",
               club="FK Vardar and Shkupi", river="Vardar and Treska", high="Mount Vodno's Krstovar (1,066 m) above the city; Jakupica's peaks to the south",
               wonder="Matka Canyon, with its lake and caves", historic="Scupi, a Roman colony; Skopje, capital of Tsar Dušan's empire (1346)",
               landmark="The Stone Bridge, Skopje Fortress (Kale) and the Old Bazaar", person="Mother Teresa (born in Skopje, 1910)",
               known="The capital, its 'Skopje 2014' statues and its Old Bazaar, rebuilt after the 1963 earthquake",
               company="Alkaloid (pharmaceuticals) and Makedonski Telekom", lake="Matka Lake and Mount Vodno",
               heritage="The Old Bazaar, Mustafa Pasha Mosque and Daut Pasha's baths (Ottoman); Saint Panteleimon at Gorno Nerezi (Byzantine frescoes)",
               ethnic="Macedonians, Albanians, Roma (Šuto Orizari, the only Roma-run municipality in Europe) and others"),
    "PO": dict(local="Полошки регион (Pološki region)", dialect="Albanian, spoken by most", river="Vardar (rises at Vrutok)",
               high="Titov Vrv (2,747 m), Šar Mountains", wonder="Mavrovo National Park and the Šar Mountains",
               landmark="The Painted Mosque of Tetovo and the Arabati Baba Tekke", known="Tetovo, Gostivar, Mavrovo's ski resort and the Šar Mountains",
               lake="Mavrovo Lake and the Šar Mountains", heritage="The Painted Mosque (Šarena Džamija) and the Arabati Baba Bektashi tekke, Tetovo",
               ethnic="Albanians (most), Macedonians and Turks", club="KF Shkëndija (Tetovo)", city="Tetovo",
               dish="Šar Mountain cheese (Šarplaninsko sirenje)"),
    "NE": dict(local="Североисточен регион (Severoistočen region)", dialect="Albanian, spoken by many (Lipkovo, Kumanovo); Serbian minority",
               river="Pčinja and Kriva Reka", wonder="Kokino, a Bronze Age observatory", landmark="Kokino observatory and Saint Joachim Osogovski Monastery",
               historic="The Battle of Kumanovo (1912), in the First Balkan War", known="Kumanovo, the Kokino observatory and Kratovo's volcano-crater town",
               lake="Kratovo, built in an old volcanic crater", heritage="Kratovo's medieval towers and bridges; Saint George's, Staro Nagoričane (Byzantine frescoes)",
               ethnic="Macedonians, Albanians, Serbs and Roma"),
    "SW": dict(local="Југозападен регион (Jugozapaden region)", dialect="Albanian (Struga, Debar, Kičevo) and Turkish",
               river="Black Drin (flowing out of Lake Ohrid)", high="Mount Galičica and the Jablanica range (Crn Kamen, 2,257 m)",
               wonder="Lake Ohrid, one of the world's oldest lakes, and Galičica National Park", festival="Ohrid Summer Festival and the Struga Poetry Evenings",
               landmark="Saint John at Kaneo, Samuel's Fortress and Saint Naum Monastery", unesco="The Natural and Cultural Heritage of the Ohrid region (shared with Albania)",
               historic="Ohrid, seat of Tsar Samuel's empire and of Saints Clement and Naum's school (9th century)",
               person="Saint Clement of Ohrid (scholar, a creator of the Cyrillic script, worked here)",
               known="Lake Ohrid, its churches and the Ohrid trout", dish="Ohrid trout (letnica)", lake="Lake Ohrid",
               heritage="Ohrid's Byzantine churches (Saint Sophia, Saint Clement's Plaošnik) and Struga's mosques",
               ethnic="Macedonians, Albanians and Turks"),
    "PE": dict(local="Пелагониски регион (Pelagoniski region)", river="Crna Reka", high="Pelister (2,601 m), Baba Mountain",
               wonder="Pelister National Park, with its Macedonian pines (molika)", historic="Heraclea Lynkestis, founded by Philip II of Macedon",
               landmark="Heraclea Lynkestis's mosaics, Marko's Towers (Prilep) and Treskavec Monastery", festival="Ilinden Days, Bitola, and Prilep's Beer Festival",
               known="Bitola's Širok Sokak street, Prilep's tobacco and Kruševo's Ilinden Uprising (1903)", city="Bitola",
               company="Tutunski Kombinat Prilep (tobacco) and the REK Bitola power station", lake="Lake Prespa (shared with Albania and Greece) and Pelister",
               heritage="Bitola's Ottoman bazaar and clock tower (old Manastir); Varoš and Treskavec monasteries (Byzantine)",
               ethnic="Macedonians, with Turks, Albanians, Vlachs (Kruševo) and Roma"),
    "SE": dict(local="Југоисточен регион (Jugoistočen region)", river="Vardar (to Greece) and Strumica", wonder="Lake Dojran and the Smolare Waterfall",
               landmark="Vodoča Monastery and the Holy Mother of God Eleusa at Veljusa", festival="Strumica Carnival",
               known="Strumica's early vegetables, Gevgelija's casinos and Lake Dojran", lake="Lake Dojran (shared with Greece)",
               heritage="The Eleusa Monastery at Veljusa and Vodoča (11th-century Byzantine)", ethnic="Macedonians, with Turks (Radoviš, Strumica) and Roma",
               drink="Tikveš and Bogdanci wines (Bogdanci's vineyards)"),
    "EA": dict(local="Источен регион (Istočen region)", river="Bregalnica", high="Ruen (2,252 m), Osogovo Mountains", wonder="Osogovo Mountains",
               landmark="Lesnovo Monastery and the ruins of Bargala", historic="Bargala and Astibo, the Roman towns of the Bregalnica",
               known="Štip, Kočani's rice and the Osogovo Mountains", dish="Kočani rice", lake="The Osogovo Mountains and Kalimanci Lake",
               heritage="Lesnovo Monastery (14th century, Byzantine frescoes) and Štip's Isar fortress", ethnic="Macedonians, with Turks, Vlachs (Štip) and Roma",
               company="Štip's textile factories"),
    "VA": dict(local="Вардарски регион (Vardarski region)", river="Vardar and Crna Reka", wonder="Demir Kapija gorge on the Vardar",
               historic="Stobi, a Roman city at the Vardar's meeting with the Crna", landmark="Stobi's ruins and the Tikveš wineries",
               known="Veles, Kavadarci and the Tikveš wine region, the country's biggest", drink="Tikveš wine (Vranec and Smederevka)",
               festival="Tikveš Grape Harvest (Kavadarci)", lake="Tikveš Lake", company="Tikveš Winery", person="Kočo Racin (poet, born in Veles)",
               heritage="Stobi (Roman and early Byzantine) and Veles's old town", ethnic="Macedonians, with Turks and Bosniaks"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
