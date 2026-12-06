"""Cameroon's 10 regions (Cameroon_plan.md): the config for tools/build_country.py and the Learning card facts.
The Anglophone crisis in the North-West and South-West regions since 2016: a plain line on those two cards. Bakassi
(Cameroon's since 2008, by the ICJ ruling): a line on South-West's card, nothing drawn.
Card fact fields: see tools/at_facts.py; Cameroon's own three: lang (Anglophone or Francophone), ethnic (main ethnic
group), kingdom (traditional kingdom or chiefdom). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/cm/wiki/); facts not found are left out.
Names: English and French, with and without accents.
Populations: the National Institute of Statistics' official projections for 1 January 2025 (from the 2005 census; the
regions' table on citypopulation.de, looked up at build time, since the downloads' figures were from 2007 or didn't add
up); they add up to 29,442,300. Areas: the same table. No games 5 and 6 (the regions have no flags).
"""

A3, A2 = "CMR", "CM"
WINDOW = (6.0, -0.5, 20.0, 15.5)      # Cameroon and its neighbours, with room for a tall phone screen
DETAIL = (8.4, 1.6, 16.3, 13.2)       # where the high-resolution shoreline (the coast, Lake Chad) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "INS, official projections for 1 January 2025 (from the 2005 census)", "2025", 29442300
FLAGS = "no-flags"
CAP_LL = {"Ngaoundéré": [13.584, 7.327], "Yaoundé": [11.502, 3.848], "Bertoua": [13.685, 4.578], "Maroua": [14.316, 10.591], "Douala": [9.704, 4.051],
          "Garoua": [13.399, 9.301], "Bamenda": [10.146, 5.960], "Ebolowa": [11.150, 2.900], "Buea": [9.241, 4.155], "Bafoussam": [10.418, 5.478]}

K = "Region"
_ASCII = str.maketrans("éèêÉ", "eeeE")


def P(name, fr, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[n for n in dict.fromkeys([f"{name} Region", fr, fr.translate(_ASCII), f"Région {fr}"] + list(names)) if n != name],
                capital=seat, capAlt=[c for c in dict.fromkeys([seat.translate(_ASCII)] + list(capAlt)) if c != seat], pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "CE": P("Centre", "Centre", "Yaoundé", 5487600, 68953, "Central", "Center"),
    "LT": P("Littoral", "Littoral", "Douala", 4498900, 20248),
    "AD": P("Adamawa", "Adamaoua", "Ngaoundéré", 1541800, 63701),
    "ES": P("East", "Est", "Bertoua", 1283800, 109002, "Eastern"),
    "EN": P("Far North", "Extrême-Nord", "Maroua", 5499100, 34263, "Extreme North", "Extreme-Nord"),
    "NO": P("North", "Nord", "Garoua", 3485900, 66090, "Northern"),
    "NW": P("North-West", "Nord-Ouest", "Bamenda", 2428200, 17300, "Northwest", "North West"),
    "OU": P("West", "Ouest", "Bafoussam", 2232800, 13892, "Western"),
    "SU": P("South", "Sud", "Ebolowa", 885700, 47191, "Southern"),
    "SW": P("South-West", "Sud-Ouest", "Buea", 2098500, 25410, "Southwest", "South West", capAlt=["Buéa"]),
}

FR, EN = "Francophone", "Anglophone (English-speaking, under the common-law tradition)"
FACTS = {
    "CE": dict(local="Région du Centre", dish="Ndolé (bitterleaf stew with peanuts) and plantains", drink="Castel and '33' Export beers, and palm wine",
               club="Canon Yaoundé and Tonnerre Yaoundé", landmark="The Reunification Monument and the Mvog-Betsi zoo", historic="Yaoundé, a German fort (1889), the capital since independence (1960)",
               known="Yaoundé, the capital on its seven hills", person="Roger Milla (footballer, born in Yaoundé)", lang=FR, ethnic="Beti (Ewondo, Eton, Bulu...)",
               kingdom="The Beti chiefdoms", company="Société Nationale des Hydrocarbures (SNH)"),
    "LT": dict(local="Région du Littoral", known="Douala, the largest city and main port, and makossa music, born there", club="Union Douala and Les Astres", company="Port of Douala",
               city="Douala", festival="The Ngondo of the Sawa peoples (December)", lang=FR, ethnic="Sawa (Duala)", kingdom="The Duala kings (Bell, Akwa, Deido)"),
    "AD": dict(local="Région de l'Adamaoua", wonder="The Adamawa plateau, the 'water tower' of Cameroon", known="Ngaoundéré, cattle herding and the railway's end", lang=FR,
               ethnic="Fulani (Fulbe) and Mbum", kingdom="The Lamidat of Ngaoundéré"),
    "ES": dict(local="Région de l'Est", wonder="Lobéké and Boumba-Bek national parks' forests", unesco="Sangha Trinational (Lobéké, shared) and Dja Faunal Reserve (with South)",
               known="The rainforest, timber and the Baka people", lang=FR, ethnic="Gbaya, Maka and the Baka (Pygmies)", kingdom="Gbaya chiefdoms"),
    "EN": dict(local="Région de l'Extrême-Nord", wonder="Waza National Park and the Mandara mountains", landmark="Rhumsiki's volcanic peaks and the Diy-Gid-Biy sites", unesco="Diy-Gid-Biy Cultural Landscape of the Mandara Mountains",
               known="Maroua, Waza's wildlife, the Lake Chad shore and Boko Haram's attacks", lang=FR, ethnic="Fulani, Kotoko and Mafa", kingdom="The sultanates of the Kotoko and the Lamidat of Maroua"),
    "NO": dict(local="Région du Nord", river="Benue", wonder="Bénoué and Faro national parks", known="Garoua, a Benue river port, cotton and cattle", lang=FR,
               ethnic="Fulani", kingdom="The Lamidats of Garoua and Rey Bouba", club="Cotonsport Garoua"),
    "NW": dict(local="North-West Region (the Grassfields)", dialect="Cameroonian Pidgin English and many Grassfields languages", wonder="The Ring Road's highlands and Lake Oku",
               known="Bamenda, the Grassfields' kingdoms, and the Anglophone crisis since 2016", lang=EN, ethnic="Grassfields peoples (Tikar, Nso...)",
               kingdom="The fondoms of Nso, Kom and Bafut (the Fon's palace at Bafut)"),
    "OU": dict(local="Région de l'Ouest", landmark="The Sultan's Palace in Foumban", historic="The Bamum kingdom, whose King Njoya invented a script (about 1896)",
               known="Foumban's palace and crafts, Bafoussam and Dschang's highlands", lang=FR, ethnic="Bamileke and Bamum", kingdom="The Bamum sultanate and the Bamileke chiefdoms (Bandjoun)"),
    "SU": dict(local="Région du Sud", wonder="Campo Ma'an National Park and Kribi's Lobé Falls, where a waterfall drops into the sea", unesco="Dja Faunal Reserve",
               known="Kribi's beaches, the deep-water port and the rainforest", person="Paul Biya (president since 1982, born in Mvomeka'a)", lang=FR, ethnic="Bulu and Fang",
               company="Kribi deep-water port"),
    "SW": dict(local="South-West Region", high="Mount Cameroon (4,040 m), West Africa's highest, still active", wonder="Mount Cameroon and Korup National Park",
               landmark="Limbe's botanical garden and black-sand beaches", historic="Buea, the capital of German Kamerun; Bakassi, Cameroon's since the ICJ ruling (2008)",
               known="Mount Cameroon's race, Limbe and tea and banana plantations; the Anglophone crisis since 2016", lang=EN, ethnic="Bakweri and others", kingdom="The Bakweri chiefdoms",
               festival="The Mount Cameroon Race of Hope", company="Cameroon Development Corporation (plantations)"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
