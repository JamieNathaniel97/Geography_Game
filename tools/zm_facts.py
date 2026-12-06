"""Zambia's 10 provinces (Zambia_plan.md): the config for tools/build_country.py and the Learning card facts.
Card fact fields: see tools/at_facts.py; Zambia's own three: mining (copper or other mining), lang (main language),
ceremony (traditional ceremony). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/zm/wiki/); facts not found are left out. Lake Kariba and Victoria Falls are shared with Zimbabwe.
Populations and areas: ZamStats, the 2022 census (the provinces' table in "Provinces of Zambia"); they add up to the
national total, 19,610,769. No games 5 and 6 (the provinces have no flags).
"""

A3, A2 = "ZMB", "ZM"
WINDOW = (19.5, -21.5, 36.5, -5.5)    # Zambia and its neighbours, with room for a tall phone screen
DETAIL = (21.9, -18.1, 33.8, -8.2)    # where the high-resolution shoreline (the lakes) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "ZamStats, 2022 census", "2022", 19610769
LANDLOCKED = True
FLAGS = "no-flags"
CAP_LL = {"Kabwe": [28.446, -14.447], "Ndola": [28.637, -12.959], "Chipata": [32.646, -13.633], "Mansa": [28.893, -11.200], "Lusaka": [28.283, -15.417],
          "Chinsali": [32.068, -10.551], "Kasama": [31.180, -10.213], "Solwezi": [26.398, -12.183], "Choma": [26.985, -16.807], "Mongu": [23.133, -15.278]}

K = "Province"


def P(name, seat, pop, area, *names, **kw):
    return dict(name=name, names=[f"{name} Province"] + list(names), capital=seat, pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "09": P("Lusaka", "Lusaka", 3079964, 21896, notTypo=[]),
    "08": P("Copperbelt", "Ndola", 2757539, 31328),
    "02": P("Central", "Kabwe", 2252483, 94394),
    "03": P("Eastern", "Chipata", 2454788, 51476),
    "04": P("Luapula", "Mansa", 1514011, 50567),
    "10": P("Muchinga", "Chinsali", 918296, 87806),
    "05": P("Northern", "Kasama", 1618412, 77650),
    "06": P("North-Western", "Solwezi", 1270028, 125826, "North Western", "Northwestern"),
    "07": P("Southern", "Choma", 2381728, 85283),
    "01": P("Western", "Mongu", 1363520, 126386, "Barotseland"),
}

FACTS = {
    "09": dict(local="Lusaka Province", demonym="Zambian", dish="Nshima (maize porridge) with relish (ifisashi)", drink="Mosi lager and munkoyo (a root brew)",
               club="Green Buffaloes and Zanaco", landmark="The Freedom Statue and the Kabwata Cultural Village", known="Lusaka, the capital and fastest-growing city, and the Lower Zambezi",
               company="Zambia National Commercial Bank and Zambeef", wonder="Lower Zambezi National Park",
               lang="Nyanja"),
    "08": dict(local="Copperbelt Province", landmark="The Chingola open-pit mine (Nchanga) and the Chimfunshi chimpanzee sanctuary",
               known="Africa's copper heartland: Ndola, Kitwe, Chingola and Mufulira", company="ZCCM, Konkola Copper Mines and Mopani", club="Power Dynamos and Nkana FC",
               mining="Copper and cobalt, Zambia's main export since the 1920s", lang="Bemba", city="Kitwe"),
    "02": dict(local="Central Province", wonder="Kasanka National Park's bat migration (10 million straw-coloured fruit bats)", landmark="Kabwe's old lead mine",
               known="Kabwe (Broken Hill), farming and the bats of Kasanka", historic="Broken Hill Man (Kabwe skull), found in 1921", mining="Kabwe's lead and zinc (closed 1994)",
               lang="Bemba and Lenje"),
    "03": dict(local="Eastern Province", wonder="South Luangwa National Park, the home of the walking safari", known="South Luangwa and the Luangwa valley, maize and tobacco",
               lang="Nyanja (Chewa) and Ngoni", ceremony="The Ncwala of the Ngoni (February) and the Kulamba of the Chewa"),
    "04": dict(local="Luapula Province", wonder="Lake Bangweulu's swamps, with shoebills and black lechwe, and Lake Mweru", known="Fishing on its lakes and the Luapula river's waterfalls",
               lang="Bemba (Luapula dialects)", ceremony="The Mutomboko of the Lunda (July)"),
    "10": dict(local="Muchinga Province", wonder="North Luangwa National Park", landmark="Shiwa Ng'andu, an English manor house in the bush",
               person="Kenneth Kaunda (first president, grew up in Chinsali)", known="Shiwa Ng'andu and the Muchinga escarpment",
               lang="Bemba"),
    "05": dict(local="Northern Province", wonder="Kalambo Falls (235 m, one of Africa's highest single drops) and Lake Tanganyika", known="Kasama's rock art, Lake Tanganyika and Mbala",
               lang="Bemba", ceremony="The Ukusefya pa Ng'wena of the Bemba (August)"),
    "06": dict(local="North-Western Province", river="Zambezi (its source)", wonder="The source of the Zambezi and Kafue's northern reaches",
               known="Copper at Kansanshi and Lumwana, and the Zambezi's source", company="Kansanshi and Lumwana copper mines (First Quantum, Barrick)",
               mining="Kansanshi, Africa's largest copper mine by output", lang="Lunda, Luvale and Kaonde", ceremony="The Likumbi lya Mize of the Luvale (Makishi masks)"),
    "07": dict(local="Southern Province", wonder="Victoria Falls (Mosi-oa-Tunya, 'the smoke that thunders') and Lake Kariba", landmark="Victoria Falls and the Victoria Falls Bridge",
               unesco="Mosi-oa-Tunya / Victoria Falls (shared with Zimbabwe)", known="Livingstone, Victoria Falls and the Kariba dam", city="Livingstone",
               lang="Tonga", ceremony="The Lwiindi of the Tonga", mining="Maamba coal"),
    "01": dict(local="Western Province (Barotseland)", river="Zambezi (the Barotse floodplain)", wonder="Liuwa Plain National Park's wildebeest migration",
               historic="The Barotse kingdom of the Lozi (Litunga)", known="The Barotse floodplain and the Kuomboka", lang="Lozi",
               ceremony="The Kuomboka, the Litunga's royal barge leaving the flooding plain (about March-April)"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
