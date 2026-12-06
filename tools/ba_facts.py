"""Bosnia and Herzegovina's 10 cantons, Republika Srpska and Brčko District (Bosnia_and_Herzegovina_plan.md): the config
for tools/build_country.py and the Learning card facts. Decided by the user on 2026-12-02: 12 parts (the Federation's 10
cantons, Republika Srpska whole, Brčko District), with a region filter for the two entities (`groups`, on the card fact
`entity`). Card fact fields: see tools/at_facts.py; Bosnia's own three: entity (Federation or Republika Srpska), heritage
(Ottoman or Austro-Hungarian heritage), water (river, waterfall or bridge). Written from general knowledge and the
downloaded Wikipedia articles (tools/downloads/ba/wiki/); facts not found are left out.
Shapes: geoBoundaries BIH ADM2 (public domain): exactly the 12 parts.
Names: Bosnian, Croatian and Serbian (Latin and Cyrillic), with the cantons' Croatian "županija" names and their numbers
(Canton 10 is also Herzeg-Bosnia or Livno Canton).
Populations: the 2013 census, the last (Agency for Statistics of Bosnia and Herzegovina, BHAS): the cantons' final
figures (the table in "Cantons of the Federation"; they add up to the Federation's 2,219,220), Republika Srpska's BHAS
figure 1,228,423 (its own institute counts 1,170,342) and Brčko's 83,516; together the national total,
3,531,159. (Later estimates exist for Republika Srpska and Brčko, not for the cantons: one census keeps them comparable.)
Areas: the cantons' table, the entities' articles. No games 5 and 6 (several cantons' symbols were struck down in court;
Canton 10 has no flag): the flags and arms show on the cards.
"""

A3, A2 = "BIH", "BA"
WINDOW = (14.0, 39.5, 23.0, 48.5)     # Bosnia and Herzegovina and its neighbours, with room for a tall phone screen
DETAIL = (15.6, 42.5, 19.7, 45.3)     # where the high-resolution shoreline (Neum's coast, rivers and lakes) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Agency for Statistics of Bosnia and Herzegovina, 2013 census", "2013", 3531159
FLAGS = "flags"
CAP_LL = {"Bihać": [15.870, 44.817], "Orašje": [18.693, 45.037], "Tuzla": [18.676, 44.538], "Zenica": [17.907, 44.202],
          "Goražde": [18.976, 43.668], "Travnik": [17.666, 44.226], "Mostar": [17.808, 43.343], "Široki Brijeg": [17.594, 43.383],
          "Sarajevo": [18.413, 43.856], "Livno": [17.008, 43.827], "Brčko": [18.809, 44.873], "Banja Luka": [17.191, 44.772]}

SHAPES = dict(file="geoboundaries/BIH_ADM2.geojson", name="shapeName", groups={
    "01": ["Una-Sana Canton"], "02": ["Posavina Canton"], "03": ["Tuzla Canton"], "04": ["Zenica-Doboj Canton"],
    "05": ["Bosnian-Podrinje Canton Goražde"], "06": ["Central Bosnia Canton"], "07": ["Herzegovina-Neretva Canton"],
    "08": ["West Herzegovina Canton"], "09": ["Sarajevo Canton"], "10": ["Canton 10"], "BRC": ["Brcko District"], "SRP": ["Republika Srpska"]})

FED, RS, BRC = "Federation of Bosnia and Herzegovina", "Republika Srpska", "Brčko District (held jointly by both entities)"
K = "Canton"


def P(name, no, bs, hr, seat, pop, area, *names, capAlt=(), **kw):
    short = name.replace(" Canton", "")
    return dict(name=name, names=[short, f"Canton {no}", f"Kanton {no}", bs, hr] + list(names), capital=seat, capAlt=list(capAlt),
                pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "01": P("Una-Sana Canton", 1, "Unsko-sanski kanton", "Unsko-sanska županija", "Bihać", 273261, 4125, "Una-Sana", capAlt=["Bihac"]),
    "02": P("Posavina Canton", 2, "Kanton Posavina", "Posavska županija", "Orašje", 43453, 325, "Posavski kanton", capAlt=["Orasje"]),
    "03": P("Tuzla Canton", 3, "Tuzlanski kanton", "Tuzlanska županija", "Tuzla", 445028, 2649),
    "04": P("Zenica-Doboj Canton", 4, "Zeničko-dobojski kanton", "Zeničko-dobojska županija", "Zenica", 364433, 3334, "Zenica Doboj Canton",
            "Zenicko-dobojski kanton"),
    "05": P("Bosnian-Podrinje Canton Goražde", 5, "Bosansko-podrinjski kanton Goražde", "Bosansko-podrinjska županija Goražde", "Goražde", 23734, 505,
            "Bosnian-Podrinje Canton", "Bosnian Podrinje", "Goražde Canton", "Gorazde Canton", "Podrinje", capAlt=["Gorazde"]),
    "06": P("Central Bosnia Canton", 6, "Srednjobosanski kanton", "Županija Središnja Bosna", "Travnik", 254686, 3189, "Central Bosnia"),
    "07": P("Herzegovina-Neretva Canton", 7, "Hercegovačko-neretvanski kanton", "Hercegovačko-neretvanska županija", "Mostar", 222007, 4401,
            "Herzegovina Neretva Canton", "Hercegovacko-neretvanski kanton", "Neretva Canton"),
    "08": P("West Herzegovina Canton", 8, "Zapadnohercegovački kanton", "Županija Zapadnohercegovačka", "Široki Brijeg", 94898, 1362,
            "West Herzegovina", "Western Herzegovina", "Zapadnohercegovacki kanton", capAlt=["Siroki Brijeg"]),
    "09": P("Sarajevo Canton", 9, "Kanton Sarajevo", "Sarajevska županija", "Sarajevo", 413593, 1277, notTypo=[]),
    "10": P("Canton 10", 10, "Kanton 10", "Hercegbosanska županija", "Livno", 84127, 4935, "Herzeg-Bosnia Canton", "Livno Canton",
            "Hercegbosanski kanton", "Tenth Canton"),
    "SRP": dict(name="Republika Srpska", names=["Republic of Srpska", "Serb Republic", "Република Српска", "RS"], capital="Banja Luka",
                capAlt=["Бања Лука", "Banjaluka"], capNote="Banja Luka (the seat of its government; its constitution names Sarajevo)",
                pop=1228423, area=24641, kind="Entity"),
    "BRC": dict(name="Brčko District", names=["Brcko District", "Brčko", "Brcko", "Brčko distrikt", "Брчко дистрикт", "Distrikt Brčko"], capital="Brčko",
                capAlt=["Brcko", "Брчко"], pop=83516, area=493, kind="Self-governing district"),
}

FACTS = {
    "09": dict(entity=FED, local="Kanton Sarajevo", demonym="Sarajlija (Sarajevan)", dish="Ćevapi in somun bread and burek", drink="Bosnian coffee",
               festival="Sarajevo Film Festival", club="FK Sarajevo and FK Željezničar", river="Miljacka and Bosna (whose spring, Vrelo Bosne, is here)",
               high="Mount Bjelašnica (2,067 m), an Olympic venue of 1984", wonder="Vrelo Bosne park and the Olympic mountains Igman, Bjelašnica and Trebević",
               landmark="Baščaršija, the Gazi Husrev-beg Mosque and the Latin Bridge", historic="Sarajevo, founded by the Ottomans in the 1460s",
               person="Emir Kusturica (film director, born in Sarajevo)",
               known="The 1914 assassination of Archduke Franz Ferdinand, the 1984 Winter Olympics and the siege of 1992-1996",
               company="BH Telecom and Bosnalijek", heritage="Baščaršija's Ottoman bazaar and the Austro-Hungarian City Hall (Vijećnica)",
               water="The Latin Bridge, where Franz Ferdinand was shot"),
    "07": dict(entity=FED, local="Hercegovačko-neretvanski kanton", dialect="Bosnian and Croatian (Mostar is divided east and west)",
               drink="Žilavka and Blatina wines", club="HŠK Zrinjski and FK Velež (Mostar)", river="Neretva", high="Prenj's Zelena Glava (2,155 m)",
               wonder="The Neretva's canyon, Blidinje and the Buna spring at Blagaj", landmark="Stari Most and the Blagaj Tekke",
               unesco="The Old Bridge Area of the Old City of Mostar", historic="Herzegovina, the duchy of Herceg Stjepan Vukčić (15th century)",
               known="Mostar's Old Bridge and its divers, Međugorje's pilgrims and Neum, the country's only coast",
               company="Aluminij Mostar", heritage="Stari Most (1566), the Blagaj Tekke and Počitelj (Ottoman)", city="Mostar",
               water="Stari Most over the Neretva, rebuilt in 2004"),
    "03": dict(entity=FED, local="Tuzlanski kanton", river="Jala and Spreča", wonder="Pannonian salt lakes in the heart of Tuzla",
               landmark="The Pannonian Lakes and Srebrenik Fortress", historic="Usora and Soli, medieval Bosnian lands; Tuzla means 'salt' in Turkish",
               known="Salt, coal and its Pannonian salt lakes, the country's third city", company="Sisecam Soda Lukavac and the Tuzla power station",
               club="FK Sloboda Tuzla", heritage="Srebrenik Fortress and the Turalibeg Mosque", water="The Pannonian salt lakes"),
    "04": dict(entity=FED, local="Zeničko-dobojski kanton", river="Bosna", landmark="Vranduk Fortress and the Tešanj Fortress",
               historic="Visoko and Bobovac, centres of the medieval Bosnian kingdom", known="Zenica's steelworks, Visoko's 'pyramids' and Vranduk",
               company="ArcelorMittal Zenica", club="NK Čelik Zenica", heritage="Vranduk, Tešanj and Maglaj's Ottoman fortresses", water="The Bosna's gorge at Vranduk"),
    "01": dict(entity=FED, local="Unsko-sanski kanton", river="Una and Sana", wonder="Una National Park and the Štrbački Buk falls",
               landmark="Ostrožac Castle and Bihać's Captain's Tower", historic="The Bosnian Krajina, frontier of the Ottoman and Habsburg empires",
               known="The Una's rafting, Štrbački Buk and the Bihać pocket of the war", heritage="Ostrožac Castle and Bihać's Fethija Mosque (a converted Gothic church)",
               water="Štrbački Buk, the Una's great waterfall"),
    "06": dict(entity=FED, local="Srednjobosanski kanton", dialect="Bosnian and Croatian", river="Vrbas and Lašva", wonder="The Pliva lakes and Jajce's waterfall",
               landmark="Jajce's citadel and waterfall; the Travnik painted mosque", historic="Jajce, the last seat of the Bosnian kings (1463)",
               person="Ivo Andrić (Nobel Prize in Literature, born in Travnik)", known="Jajce's waterfall, Travnik's viziers and Kraljeva Sutjeska's monastery",
               heritage="Travnik, the Ottoman viziers' seat, and Jajce's Ottoman and medieval town", dish="Travnik cheese (travnički sir)",
               water="The Pliva waterfall in the middle of Jajce", unesco="The Stećci medieval tombstones (several sites, shared)"),
    "05": dict(entity=FED, local="Bosansko-podrinjski kanton Goražde", river="Drina", known="Goražde on the Drina, a UN 'safe area' in the war", water="The Drina at Goražde"),
    "08": dict(entity=FED, local="Županija Zapadnohercegovačka", dialect="Croatian, the language of almost all", river="Lištica and Trebižat",
               wonder="Kravica Waterfall (on the border with Herzegovina-Neretva)", known="Široki Brijeg's Franciscan monastery, Kravica and Herzegovinian wine",
               drink="Žilavka wine and travarica (herb brandy)", club="NK Široki Brijeg", heritage="The Franciscan monastery of Široki Brijeg",
               water="Kravica Waterfall on the Trebižat"),
    "02": dict(entity=FED, local="Posavska županija", dialect="Croatian, the language of most", river="Sava (the border with Croatia)",
               known="The smallest canton, in two pieces along the Sava", water="The Sava at Orašje"),
    "10": dict(entity=FED, local="Hercegbosanska županija", dialect="Croatian, the language of most", river="Cetina's sources and the Buško lake",
               high="Mount Cincar and Vran (2,074 m)", wonder="Livno's wild horses on Cincar and Buško Blato lake",
               known="Livno cheese, Livno's wild horses and the vast karst fields", dish="Livanjski sir (Livno cheese)", heritage="Livno's Ottoman mosques and its Franciscan Gorica",
               water="Buško Blato, one of Europe's largest reservoirs"),
    "SRP": dict(entity=RS, local="Република Српска (Republika Srpska)", dialect="Serbian (Cyrillic and Latin)",
                dish="Ćevapi of Banja Luka (in squares)", drink="Šljivovica (plum brandy) and Nektar beer", festival="Kočićev zbor and Banja Luka's Demofest",
                club="FK Borac Banja Luka", river="Drina, Vrbas and Sava", high="Maglić (2,386 m), Bosnia and Herzegovina's highest point",
                wonder="Sutjeska National Park with Perućica, one of Europe's last primeval forests", landmark="Višegrad's bridge and Banja Luka's Ferhadija Mosque",
                unesco="The Mehmed Paša Sokolović Bridge in Višegrad", historic="The 1995 Dayton Agreement made it one of the two entities",
                person="Petar Kočić (writer, born near Banja Luka)", known="Banja Luka, Višegrad's bridge, Trebinje and the Drina",
                company="Telekom Srpske and Elektroprivreda RS", heritage="The Ferhadija Mosque (rebuilt 2016) and Višegrad's Ottoman bridge",
                water="The Mehmed Paša Sokolović Bridge over the Drina (1577)"),
    "BRC": dict(entity=BRC, local="Brčko distrikt / Брчко дистрикт", dialect="Bosnian, Serbian and Croatian (no group a majority)", river="Sava (the border with Croatia)",
                historic="Arbitration in 1999 made it a district held by both entities, under international supervision until 2012",
                known="A multi-ethnic, self-governing town on the Sava, and the Arizona Market", heritage="Brčko's Austro-Hungarian town hall", water="The Sava at Brčko"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
