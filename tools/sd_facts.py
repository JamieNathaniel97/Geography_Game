"""Sudan's 18 states (Sudan_plan.md): the config for tools/build_country.py and the Learning card facts. The Hala'ib Triangle
(governed by Egypt, claimed by Sudan) and Abyei (claimed by both Sudans, under a UN force) are grey, untappable as parts,
and open their dispute cards, drawn as governed (as Nepal's Kalapani): Hala'ib is Egypt's land in Natural Earth (and
outside OpenStreetMap's states); Abyei is cut out of West Kordofan with the disputes layer's shape (DISPUTED `dispute`,
`cut`). The war since 2023: a plain line on the Darfur states' and Khartoum's cards, no areas of control drawn.
Card fact fields: see tools/at_facts.py; Sudan's own three: nubia (ancient Nubian site), nile (the Nile: Blue, White or
joined), crop (gum arabic, cotton or other crop). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/sd/wiki/); facts not found are left out.
Shapes: OpenStreetMap's 18 (osm/admin4.geojson, ODbL: credited); fitted to Natural Earth's outline (FILL_A3).
Names: English with the other spellings (Kordofan / Kurdufan, Gedaref / Al Qadarif...); Arabic on the cards.
Populations: the Central Bureau of Statistics' projections as listed by state (the table in "States of Sudan", mostly for
2018, from the 2008 census, the last); they add up to 48,016,211. Areas: the same table. No games 5 and 6: all 18 state
emblems are on Commons, but whether they are official isn't confirmed (a judgement call: off; shown on the cards).
"""

A3, A2 = "SDN", "SD"
WINDOW = (19.5, 7.0, 41.0, 24.5)      # Sudan and its neighbours, with room for a tall phone screen
DETAIL = (21.8, 8.6, 38.6, 22.3)      # where the high-resolution shoreline (the Red Sea, the Nile) was downloaded
POP_SOURCE, POP_YEAR = "Central Bureau of Statistics, projections by state (mostly 2018, from the 2008 census)", "2018"
TOTAL = 48016211
FLAGS = "coats"
FILL_A3 = True
SHAPES = dict(file="osm/admin4.geojson", name="ISO3166-2", groups={c: [f"SD-{c}"] for c in
              ["DC", "DE", "DN", "DS", "DW", "GD", "GK", "GZ", "KA", "KH", "KN", "KS", "NB", "NO", "NR", "NW", "RS", "SI"]})
DISPUTED = [dict(dispute="D-02", grey="T-ABY", name="Abyei", cut=True)]
CAP_LL = {"Zalingei": [23.467, 12.900], "Ed Daein": [26.133, 11.467], "Al-Fashir": [25.350, 13.633], "Nyala": [24.883, 12.050], "El Geneina": [22.450, 13.450],
          "Al Qadarif": [35.383, 14.033], "Al-Fulah": [28.350, 11.733], "Wad Madani": [33.517, 14.400], "Kassala": [36.400, 15.450], "Khartoum": [32.533, 15.583],
          "El-Obeid": [30.217, 13.183], "Kadugli": [29.717, 11.017], "Ad-Damazin": [34.367, 11.783], "Dongola": [30.483, 19.167], "Ad-Damir": [33.983, 17.583],
          "Rabak": [32.733, 13.183], "Port Sudan": [37.217, 19.617], "Singa": [33.933, 13.150]}

K = "State"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} State"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "KH": P("Khartoum", "Khartoum", 7993900, 22142, "Al Khartum"),
    "GZ": P("Gezira", "Wad Madani", 5096920, 27549, "Al Jazirah", "Jazira"),
    "DS": P("South Darfur", "Nyala", 5353025, 81000, notTypo=["North Darfur"]),
    "KN": P("North Kordofan", "El-Obeid", 3174029, 185302, "North Kurdufan", capAlt=["El Obeid", "Al-Ubayyid"], notTypo=["South Kordofan", "West Kordofan"]),
    "KA": P("Kassala", "Kassala", 2519071, 52949),
    "DC": P("Central Darfur", "Zalingei", 2499000, 46729),
    "NW": P("White Nile", "Rabak", 2493880, 39701, "An Nil al Abyad", notTypo=["Blue Nile"]),
    "DN": P("North Darfur", "Al-Fashir", 2304950, 296420, capAlt=["El Fasher", "Al Fashir"], notTypo=["South Darfur"]),
    "GD": P("Al Qadarif", "Al Qadarif", 2208385, 75263, "Gedaref", "Qadarif", capAlt=["Gedaref"]),
    "KS": P("South Kordofan", "Kadugli", 2107623, 158355, "South Kurdufan", capAlt=["Kaduqli"], notTypo=["North Kordofan", "West Kordofan"]),
    "GK": P("West Kordofan", "Al-Fulah", 1945450, 111373, "West Kurdufan", capAlt=["Al Fula", "El Fula"], notTypo=["North Kordofan", "South Kordofan"]),
    "SI": P("Sennar", "Singa", 1918692, 37844, "Sinnar"),
    "DW": P("West Darfur", "El Geneina", 1775945, 23550, capAlt=["Geneina", "Al Junaynah"]),
    "DE": P("East Darfur", "Ed Daein", 1587200, 52867, capAlt=["Ad Du'ayn"]),
    "NR": P("River Nile", "Ad-Damir", 1511442, 122123, "Nahr an Nil", capAlt=["Ed Damer", "Al Damir"]),
    "RS": P("Red Sea", "Port Sudan", 1482053, 218887, "Al Bahr al Ahmar"),
    "NB": P("Blue Nile", "Ad-Damazin", 1108391, 45844, "An Nil al Azraq", capAlt=["Ed Damazin"], notTypo=["White Nile"]),
    "NO": P("Northern", "Dongola", 936255, 348765, "Ash Shamaliyah", "Northern State"),
}

WAR = "the war since April 2023 between the army and the RSF"
FACTS = {
    "KH": dict(local="ولاية الخرطوم", demonym="Sudanese", dish="Ful medames (stewed beans) and kisra (sorghum flatbread)", drink="Karkadeh (hibiscus) and spiced coffee (jebena)",
               club="Al-Hilal and Al-Merrikh (Omdurman)", landmark="The confluence of the Blue and White Nile (al-Mogran) and Omdurman's Mahdi's Tomb",
               historic="Khartoum, founded by the Egyptians (1821); the siege of 1885 and Omdurman (1898)", known=f"The capital where the two Niles meet; ravaged in {WAR}",
               company="Sudatel and the Khartoum refinery", nile="The confluence of the Blue and White Nile", crop="Gezira's cotton passes through", city="Omdurman"),
    "NR": dict(local="ولاية نهر النيل", landmark="The Pyramids of Meroë", unesco="Archaeological Sites of the Island of Meroë", historic="Meroë, capital of the Kingdom of Kush (about 590 BC-350 AD)",
               known="Meroë's 200 pyramids and Atbara, the railway town", nubia="Meroë's pyramids, Naqa and Musawwarat es-Sufra", nile="The Nile and the Atbara river", city="Atbara"),
    "NO": dict(local="الولاية الشمالية", landmark="Jebel Barkal, the 'Holy Mountain'", unesco="Gebel Barkal and the Sites of the Napatan Region", historic="Napata and Kerma, the earliest Kushite capitals",
               known="Jebel Barkal, Kerma, Old Dongola and the Merowe Dam", nubia="Jebel Barkal, Nuri's pyramids, Kerma and Old Dongola", nile="The Nile's great bend and the Merowe Dam",
               crop="Dates and wheat on the Nile banks", company="Merowe Dam", dialect="Nubian languages (Dongolawi, Nobiin)"),
    "RS": dict(local="ولاية البحر الأحمر", landmark="Suakin's coral-stone ruins", unesco="Sanganeb Marine National Park and Dungonab Bay – Mukkawar Island", known="Port Sudan, Suakin and Red Sea reefs; the government's seat during the war",
               company="Port Sudan", nubia="", nile="", crop="", dialect="Beja (Bedawi)", historic="Suakin, an Ottoman Red Sea port"),
    "KA": dict(local="ولاية كسلا", landmark="The Taka Mountains", known="Kassala, its fruit gardens and the Taka mountains", crop="Fruit, sorghum and cotton (the Gash delta)", nile="The Gash and Atbara rivers", dialect="Beja and Tigre"),
    "GD": dict(local="ولاية القضارف", known="The sorghum granary of the east", crop="Sorghum and sesame, mechanised farming", nile="The Atbara and Rahad rivers"),
    "GZ": dict(local="ولاية الجزيرة", known=f"The Gezira Scheme, one of the world's largest irrigation projects; Wad Madani, fought over in {WAR}", crop="Cotton of the Gezira Scheme (since 1925)",
               nile="Between the Blue and White Nile"),
    "SI": dict(local="ولاية سنار", landmark="The Sennar Dam", historic="Sennar, capital of the Funj Sultanate (1504-1821)", known="The Sennar dam and the Funj Sultanate's old capital", nile="The Blue Nile",
               crop="Sugar (Kenana) and cotton", wonder="Dinder National Park"),
    "NB": dict(local="ولاية النيل الأزرق", landmark="The Roseires Dam", known="Ad-Damazin, the Roseires dam and the Ethiopian border", nile="The Blue Nile, just after it leaves Ethiopia", crop="Gum arabic and sorghum"),
    "NW": dict(local="ولاية النيل الأبيض", known="Kosti and Rabak, sugar and the White Nile", nile="The White Nile", crop="Sugar (Kenana, the world's largest integrated sugar estate)"),
    "KN": dict(local="ولاية شمال كردفان", known="El-Obeid and the gum arabic belt", crop="Gum arabic: Sudan grows most of the world's supply", nile=""),
    "KS": dict(local="ولاية جنوب كردفان", known="The Nuba Mountains", crop="Sorghum and gum arabic", dialect="Nuba languages (many)", historic="Conflict in the Nuba Mountains since 2011"),
    "GK": dict(local="ولاية غرب كردفان", known="Al-Fulah and the oil fields of the south; Abyei, on its border, is disputed with South Sudan", crop="Livestock and gum arabic",
               company="The Heglig and Balila oil fields"),
    "DN": dict(local="ولاية شمال دارفور", wonder="Jebel Marra's northern foothills and the Sahara", known=f"Al-Fashir, the Darfur conflict since 2003 and {WAR}", crop="Millet and livestock",
               historic="The Darfur Sultanate (to 1916), with Al-Fashir as capital"),
    "DS": dict(local="ولاية جنوب دارفور", known=f"Nyala, Darfur's biggest city, and {WAR}", crop="Livestock and gum arabic", historic="The Darfur conflict since 2003"),
    "DW": dict(local="ولاية غرب دارفور", known=f"El Geneina on the Chad border, the Masalit and {WAR}", historic="The Masalit Sultanate", crop="Millet and livestock"),
    "DC": dict(local="ولاية وسط دارفور", high="Jebel Marra (3,042 m), Sudan's highest, a volcanic massif", wonder="Jebel Marra's crater lakes", known=f"Jebel Marra and Zalingei; {WAR}", crop="Fruit from Jebel Marra"),
    "DE": dict(local="ولاية شرق دارفور", known=f"Ed Daein and the cattle-herding Rizeigat; {WAR}", crop="Livestock"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
