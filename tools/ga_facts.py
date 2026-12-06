"""Gabon's 9 provinces (Gabon_plan.md): the config for tools/build_country.py and the Learning card facts. All 9 province
coats of arms are on Commons: games 5 and 6 with coats of arms. The 2023 coup: nothing drawn (the country card's
government line). Mbanié (the International Court of Justice gave it to Equatorial Guinea in 2025; on the disputes
layer): a line on Estuaire's card.
Card fact fields: see tools/at_facts.py; Gabon's own three: park (national park or wildlife), ethnic (main ethnic group),
resource (oil, manganese or timber). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/ga/wiki/); facts not found are left out.
Shapes: Natural Earth's 9 (public domain; geoBoundaries' are CC BY-SA, not used).
Names: French, with and without accents, and English.
Populations: the 2013 census (RGPL) by province: they add up to its national total, 1,811,079. The 2026 census (3,518,621,
validated by the Constitutional Court on 27 August 2026) has been published only nationally and for Estuaire (2,184,908)
so far: to update when its provincial table appears. Areas: the standard figures, adding up to 267,667 km².
"""

A3, A2 = "GAB", "GA"
WINDOW = (7.5, -5.0, 15.5, 3.5)       # Gabon and its neighbours, with room for a tall phone screen
DETAIL = (8.6, -4.0, 14.6, 2.4)       # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "2013 census (RGPL), by province", "2013", 1811079
FLAGS, EMBLEMS = "coats", True
NE_FIX = {("GA-9", "Wouleu-Ntem"): "9"}
CAP_LL = {"Libreville": [9.454, 0.390], "Franceville": [13.583, -1.633], "Lambaréné": [10.240, -0.700], "Mouila": [11.057, -1.868], "Tchibanga": [11.033, -2.850],
          "Makokou": [12.864, 0.571], "Koulamoutou": [12.474, -1.135], "Port-Gentil": [8.781, -0.717], "Oyem": [11.579, 1.599]}

K = "Province"
_ASCII = str.maketrans("éÉ", "eE")


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    plain = name.translate(_ASCII)
    return dict(name=name, names=[n for n in dict.fromkeys([plain, f"{name} Province"] + list(names)) if n != name], capital=seat,
                capAlt=[c for c in dict.fromkeys([seat.translate(_ASCII)] + list(capAlt)) if c != seat], pop=pop, area=area, **{"kind": K, **kw})


OG = ["Ogooué-Ivindo", "Ogooué-Lolo", "Ogooué-Maritime", "Haut-Ogooué", "Moyen-Ogooué"]
PARTS = {
    "1": P("Estuaire", "Libreville", 895689, 20740, "Estuary"),
    "2": P("Haut-Ogooué", "Franceville", 250799, 36547, "Upper Ogooué", notTypo=[o for o in OG if o != "Haut-Ogooué"]),
    "3": P("Moyen-Ogooué", "Lambaréné", 69287, 18535, "Middle Ogooué", notTypo=[o for o in OG if o != "Moyen-Ogooué"]),
    "4": P("Ngounié", "Mouila", 100838, 37750),
    "5": P("Nyanga", "Tchibanga", 52854, 21285),
    "6": P("Ogooué-Ivindo", "Makokou", 63293, 46075, notTypo=[o for o in OG if o != "Ogooué-Ivindo"]),
    "7": P("Ogooué-Lolo", "Koulamoutou", 65771, 25380, notTypo=[o for o in OG if o != "Ogooué-Lolo"]),
    "8": P("Ogooué-Maritime", "Port-Gentil", 157562, 22890, notTypo=[o for o in OG if o != "Ogooué-Maritime"], capAlt=["Port Gentil"]),
    "9": P("Woleu-Ntem", "Oyem", 154986, 38465, "Wouleu-Ntem"),
}

FACTS = {
    "1": dict(demonym="Gabonese", dialect="Fang and Myene; French", dish="Poulet nyembwe (chicken in palm-nut sauce)", drink="Régab beer and palm wine", club="FC 105 Libreville",
              landmark="The church of St Michael at Nkembo, with its carved wooden columns", historic="Libreville, founded in 1849 by freed slaves",
              known="Libreville, the capital; offshore, Mbanié island, which the International Court of Justice gave to Equatorial Guinea in 2025",
              park="Akanda and Pongara National Parks, on the estuary's mangroves", ethnic="Fang and Mpongwe", resource="The port of Owendo, shipping manganese and timber"),
    "2": dict(known="Franceville and Moanda, the manganese town", wonder="Oklo, where natural nuclear reactors ran 2 billion years ago", park="Batéké Plateau National Park",
              person="Omar Bongo, president from 1967 to 2009, born in the province", ethnic="Téké and Obamba", resource="Manganese at Moanda, one of the world's biggest mines"),
    "3": dict(landmark="Albert Schweitzer's hospital at Lambaréné (1913)", known="Lambaréné on the Ogooué and its lakes", person="Albert Schweitzer, Nobel Peace Prize winner, who ran the hospital",
              river="Ogooué", ethnic="Galwa (Myene) and Fang"),
    "4": dict(known="Mouila and its Lac Bleu", river="Ngounié", park="Waka National Park", ethnic="Punu, Eshira and Nzebi"),
    "5": dict(known="Tchibanga and Mayumba's beaches", wonder="Mayumba National Park, where leatherback turtles nest", park="Moukalaba-Doudou National Park's gorillas", ethnic="Punu and Lumbu"),
    "6": dict(unesco="Ecosystem and Relict Cultural Landscape of Lopé-Okanda; Ivindo National Park", known="Makokou and the deep forest", park="Lopé's mandrills and Ivindo's Kongou Falls",
              ethnic="Kota and Fang", resource="Iron ore at Belinga"),
    "7": dict(known="Koulamoutou and the forests of the centre", ethnic="Nzebi"),
    "8": dict(known="Port-Gentil, the oil capital, on an island of the Ogooué delta", park="Loango National Park, where hippos surf and elephants walk the beaches",
              ethnic="Myene (Orungu) and Nkomi", resource="Oil, pumped round Port-Gentil since the 1950s"),
    "9": dict(known="Oyem and the Fang heartland, by Cameroon and Equatorial Guinea", park="Minkébé National Park's forest elephants", ethnic="Fang", resource="Timber, cocoa and coffee"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
