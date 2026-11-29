"""Iceland's 8 regions (landshlutar) (Iceland_plan.md): the config for tools/build_country.py and the Learning card facts.
Card fact fields: see tools/at_facts.py; Iceland's own three: volc (volcano or glacier), geo (geothermal or hot spring),
saga (a saga or Viking-age story). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/is/wiki/); facts not found are left out.
Shapes: Natural Earth's 8 regions, with Reykjavík (its own feature there) merged into the Capital Region.
Populations: Statistics Iceland, 1 January 2026 (table MAN02005, its open API), the municipalities added up by region
(a municipality's code starts with its region's digit); they add up to the national total, 394,324. Areas: the region
articles. The regions have no flags, and no official capitals: the capitals games use each region's main town.
"""

A3, A2 = "ISL", "IS"
WINDOW = (-30.5, 61.8, -6.5, 67.6)    # Iceland and the sea around it, with room for a tall phone screen
DETAIL = (-24.6, 63.2, -13.4, 66.6)   # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Statistics Iceland, 1 January 2026 (MAN02005)", "2026", 394324
MERGE = {"1": ["0", "1"]}             # Reykjavík into the Capital Region
CAP_LL = {"Keflavík": [-22.558, 64.002], "Borgarnes": [-21.921, 64.539], "Ísafjörður": [-23.124, 66.075],
          "Sauðárkrókur": [-19.640, 65.746], "Akureyri": [-18.090, 65.683], "Egilsstaðir": [-14.395, 65.264], "Selfoss": [-20.998, 63.934]}

K = "Region"
NOTE = "the region's main town (Iceland's regions have no official capital)"


def P(name, local, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[local] + list(names), capital=seat, capAlt=list(capAlt), capNote=NOTE, pop=pop, area=area, kind=K, **kw)


PARTS = {
    "1": P("Capital Region", "Höfuðborgarsvæðið", "Reykjavík", 251912, 1046, "Hofudborgarsvaedid", "Greater Reykjavík", "Reykjavík Region"),
    "2": P("Southern Peninsula", "Suðurnes", "Keflavík", 29644, 813, "Sudurnes", "Reykjanes", "Reykjanes Peninsula", capAlt=["Reykjanesbær", "Reykjanesbaer"]),
    "3": P("Western Region", "Vesturland", "Borgarnes", 17997, 9527, "West Iceland", "Western Iceland"),
    "4": P("Westfjords", "Vestfirðir", "Ísafjörður", 7341, 8842, "Vestfirdir", "West Fjords"),
    "5": P("Northwestern Region", "Norðurland vestra", "Sauðárkrókur", 7353, 13108, "Nordurland vestra", "Northwest Iceland", notTypo=["Northeastern Region"]),
    "6": P("Northeastern Region", "Norðurland eystra", "Akureyri", 32296, 22677, "Nordurland eystra", "Northeast Iceland", notTypo=["Northwestern Region"]),
    "7": P("Eastern Region", "Austurland", "Egilsstaðir", 11211, 15706, "East Iceland", "Eastern Iceland"),
    "8": P("Southern Region", "Suðurland", "Selfoss", 36570, 30983, "Sudurland", "South Iceland", "Southern Iceland"),
}

FACTS = {
    "1": dict(local="Höfuðborgarsvæðið", dish="Pylsur (hot dogs), Reykjavík's favourite snack", drink="Brennivín", club="KR Reykjavík",
              festival="Reykjavík Culture Night and the Iceland Airwaves music festival", landmark="Hallgrímskirkja and the Harpa concert hall",
              person="Björk (singer, born in Reykjavík)", known="Two-thirds of Iceland's people, in the world's northernmost capital",
              company="Icelandair and CCP Games (EVE Online)", geo="Hot water piped from the ground heats the whole city and its swimming pools",
              saga="Ingólfur Arnarson, Iceland's first settler, made his home at Reykjavík in 874"),
    "2": dict(local="Suðurnes", landmark="The Bridge Between Continents, across a rift of the Mid-Atlantic Ridge", known="Keflavík Airport and the Blue Lagoon",
              volc="The eruptions at Fagradalsfjall and near Grindavík (since 2021)", geo="The Blue Lagoon and the Svartsengi power station"),
    "3": dict(local="Vesturland", wonder="Snæfellsjökull National Park", landmark="Kirkjufell mountain", person="Snorri Sturluson (saga writer, lived at Reykholt)",
              known="The Snæfellsnes peninsula, 'Iceland in miniature'", volc="Snæfellsjökull, the volcano of Jules Verne's Journey to the Centre of the Earth",
              geo="Deildartunguhver, Europe's most powerful hot spring", saga="Egil's Saga (Borgarnes) and the Laxdæla saga"),
    "4": dict(local="Vestfirðir", wonder="Dynjandi waterfall and the Látrabjarg bird cliffs", known="Deep fjords, puffins and Látrabjarg, Europe's westernmost point",
              saga="Gísli Súrsson's saga"),
    "5": dict(local="Norðurland vestra", wonder="Hvítserkur, a sea stack shaped like a drinking troll", landmark="The Glaumbær turf farm",
              known="Horse breeding in Skagafjörður, and seals on Vatnsnes", saga="Grettir's Saga, of the outlaw Grettir the Strong"),
    "6": dict(local="Norðurland eystra", club="KA Akureyri", wonder="Lake Mývatn and Dettifoss, Europe's most powerful waterfall",
              landmark="Goðafoss, the waterfall of the gods", known="Akureyri, 'the capital of the north', and whale watching at Húsavík",
              volc="Krafla and the lava fields round Mývatn", geo="The Mývatn Nature Baths",
              saga="Goðafoss: the lawspeaker threw his pagan idols in when Iceland became Christian (1000)"),
    "7": dict(local="Austurland", river="Lagarfljót, the lake of the legendary Lagarfljót Worm", landmark="Seyðisfjörður's rainbow street and blue church",
              known="East fjords, wild reindeer and the Kárahnjúkar dam", company="Alcoa's Fjarðaál aluminium smelter"),
    "8": dict(local="Suðurland", wonder="The Golden Circle: Gullfoss, Geysir and Þingvellir", historic="Þingvellir: the Althing met here from 930, one of the oldest parliaments",
              landmark="Seljalandsfoss and Skógafoss waterfalls, and Reynisfjara's black beach", unesco="Þingvellir National Park, Surtsey, and Vatnajökull National Park (shared)",
              known="Waterfalls, black-sand beaches and volcanoes", volc="Hekla, Katla and Eyjafjallajökull (which closed Europe's skies in 2010)",
              geo="Geysir, which gave all geysers their name, and Strokkur", saga="Njáls saga, set in the south"),
}
