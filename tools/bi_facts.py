"""Burundi's 5 provinces (Burundi_plan.md): the config for tools/build_country.py and the Learning card facts. **The count
built: 5**, the provinces of the 2025 reform (Buhumuza, Bujumbura, Burunga, Butanyerera, Gitega), which replaced the 18 in
July 2025; the 18 are downloaded for a second set later. Gitega is the political capital since 2019, Bujumbura the largest
city. Few parts (as Togo's 5).
Card fact fields: see tools/at_facts.py; Burundi's own three: lake (lake or river), drum (drum tradition), coffee (coffee or
tea). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/bi/wiki/); facts not found are
left out.
Shapes: tools/bi_provinces.py's provinces5.geojson, dissolved from geoBoundaries' communes of before 2025 (CC BY 4.0:
credited): approximate where the law moved pieces smaller than a commune (three zones, about 300 km², stay in Gitega).
Names: Kirundi names; the old provinces they cover on the cards.
Populations and areas: the 2024 census by the new provinces (the table in "Provinces of Burundi"); they add up to 12,332,788.
No games 5 and 6 (no flags).
"""

A3, A2 = "BDI", "BI"
WINDOW = (28.4, -5.2, 31.4, -2.0)     # Burundi and its neighbours, with room for a tall phone screen
DETAIL = (28.9, -4.5, 30.9, -2.3)     # where the high-resolution shoreline (Lake Tanganyika) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "ISTEEBU, 2024 census", "2024", 12332788
LANDLOCKED = True
FLAGS = "no-flags"
FILL_A3 = True
FIT_LIGHT = True   # (the communes reach into Lake Tanganyika: cut to the high-resolution land)
SHAPES = dict(file="provinces5.geojson", name="name", groups={"BH": ["Buhumuza"], "BJ": ["Bujumbura"], "BR": ["Burunga"], "BT": ["Butanyerera"], "GI": ["Gitega"]})
CAP_LL = {"Cankuzo": [30.552, -3.218], "Bujumbura": [29.361, -3.382], "Makamba": [29.804, -4.135], "Ngozi": [29.830, -2.908], "Gitega": [29.925, -3.427]}

K = "Province"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} Province"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "BJ": P("Bujumbura", "Bujumbura", 3353555, 3937),
    "BT": P("Butanyerera", "Ngozi", 2530206, 4480),
    "GI": P("Gitega", "Gitega", 2278215, 4546, kind="Province (the capital)"),
    "BR": P("Burunga", "Makamba", 2118551, 6206),
    "BH": P("Buhumuza", "Cankuzo", 2052261, 5931),
}

FACTS = {
    "GI": dict(demonym="Burundian", dialect="Kirundi, spoken by all; French and English", dish="Beans (ibiharage) with plantain or cassava, and goat brochettes",
               drink="Banana beer (urwarwa) and sorghum beer (impeke)", landmark="The National Museum of Gitega", historic="The heart of the old kingdom of Burundi",
               known="Gitega, the political capital since 2019; formerly the provinces of Gitega, Karuzi, Mwaro and Muramvya",
               drum="Gishora's drum sanctuary, home of the royal drummers (the ritual dance of the royal drum, UNESCO intangible heritage)",
               coffee="Coffee from the central highlands"),
    "BJ": dict(known="Bujumbura, the largest city and economic capital, on Lake Tanganyika; formerly Bubanza, Bujumbura Mairie, Bujumbura Rural and Cibitoke",
               club="Vital'O FC and Inter Star", wonder="Rusizi National Park's hippos and crocodiles", company="Brarudi (beer) and the port of Bujumbura",
               lake="Lake Tanganyika's beaches at Bujumbura"),
    "BR": dict(known="Makamba, Bururi and Rutana in the south; formerly Bururi, Makamba and Rutana, and most of Rumonge",
               wonder="The Karera waterfalls and the Nyakazu gorge", lake="The southernmost source of the Nile, at Kasumo near Rutana, and Lake Tanganyika's southern shore"),
    "BT": dict(known="Ngozi, Kayanza and Kirundo, the densely farmed north; formerly the provinces of those names", wonder="Kibira National Park's mountain forest",
               lake="The northern lakes of Kirundo (Rweru, Cohoha)", coffee="Coffee from Kayanza and Ngozi, Burundi's finest"),
    "BH": dict(known="Cankuzo, Ruyigi and Muyinga, the eastern plateau by Tanzania; formerly the provinces of those names", wonder="Ruvubu National Park",
               lake="The Ruvubu river"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
