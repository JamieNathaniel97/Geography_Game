"""Haiti's 10 departments (Haiti_plan.md): the config for tools/build_country.py and the Learning card facts. Navassa Island
(held by the US, claimed by Haiti) falls in the window: the disputes layer draws it and its card opens on a tap. The crisis
and gang control since 2021: a plain line on the country card.
Card fact fields: see tools/at_facts.py; Haiti's own three: revolution (the Revolution of 1791-1804 and its sites), art
(art or music), beach (beach or island). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/ht/wiki/); facts not found are left out.
Names: French, with and without accents, Haitian Creole and English.
Populations and areas: IHSI's estimates for 2015 (the departments' table in "Departments of Haiti"; the last census was in
2003, and later estimates by department weren't in the downloads); they add up to 10,911,819. No games 5 and 6 (the
departments have no flags).
"""

A3, A2 = "HTI", "HT"
WINDOW = (-76.0, 16.0, -70.0, 22.0)   # Haiti, Navassa and the Dominican border, with room for a tall phone screen
DETAIL = (-74.6, 17.9, -71.6, 20.2)   # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "IHSI, estimates for 2015", "2015", 10911819
FLAGS = "no-flags"
CAP_LL = {"Gonaïves": [-72.689, 19.447], "Hinche": [-72.017, 19.150], "Jérémie": [-74.117, 18.650], "Miragoâne": [-73.088, 18.446],
          "Cap-Haïtien": [-72.207, 19.757], "Fort-Liberté": [-71.838, 19.663], "Port-de-Paix": [-72.832, 19.939], "Port-au-Prince": [-72.335, 18.543],
          "Jacmel": [-72.535, 18.234], "Les Cayes": [-73.750, 18.193]}

K = "Department"
_ASCII = str.maketrans("éèêïôâÉ", "eeeioaE")


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    plain = name.translate(_ASCII)
    return dict(name=name, names=[n for n in dict.fromkeys([plain, f"{name} Department", f"Département du {name}", f"Département de l'{name}"] + list(names)) if n != name],
                capital=seat, capAlt=[c for c in dict.fromkeys([seat.translate(_ASCII)] + list(capAlt)) if c != seat], pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "OU": P("Ouest", "Port-au-Prince", 4029705, 4983, "West", "Lwès", capAlt=["Pòtoprens"]),
    "AR": P("Artibonite", "Gonaïves", 1727524, 4987, "L'Artibonite", "Latibonit", capAlt=["Gonayiv"]),
    "ND": P("Nord", "Cap-Haïtien", 1067177, 2115, "North", "Nò", capAlt=["Okap", "Cap Haitien"], notTypo=["Nord-Est", "Nord-Ouest"]),
    "SD": P("Sud", "Les Cayes", 774976, 2654, "South", "Sid", capAlt=["Cayes", "Okay"], notTypo=["Sud-Est"]),
    "CE": P("Centre", "Hinche", 746236, 3487, "Center", "Sant"),
    "NO": P("Nord-Ouest", "Port-de-Paix", 728807, 2103, "North-West", "Northwest", "Nòdwès", notTypo=["Nord", "Nord-Est"]),
    "SE": P("Sud-Est", "Jacmel", 632601, 2034, "South-East", "Southeast", "Sidès", capAlt=["Jakmèl"], notTypo=["Sud"]),
    "GA": P("Grand'Anse", "Jérémie", 468301, 1912, "Grand Anse", "Grandans", capAlt=["Jeremi"]),
    "NE": P("Nord-Est", "Fort-Liberté", 393967, 1623, "North-East", "Northeast", "Nòdès", notTypo=["Nord", "Nord-Ouest"]),
    "NI": P("Nippes", "Miragoâne", 342525, 1268, "Nip"),
}

FACTS = {
    "OU": dict(local="Depatman Lwès", demonym="Haitian", dialect="Haitian Creole (Kreyòl), spoken by everyone, and French",
               dish="Griot (fried pork) with pikliz, and diri ak djon djon (black mushroom rice)", drink="Barbancourt rum and Prestige beer",
               festival="Kanaval, Port-au-Prince's carnival before Lent", club="Violette AC and Racing Club Haïtien", landmark="The Champ de Mars and the Marché en Fer (Iron Market)",
               historic="Port-au-Prince, the capital since 1770; struck by the 2010 earthquake", known="Port-au-Prince, the Gonâve island and the 2010 earthquake",
               company="Digicel Haiti and Barbancourt", revolution="The Champ de Mars's statues of the revolution's heroes (the Neg Mawon, the unknown runaway slave)",
               art="Haitian naïve painting and the Iron Market's crafts", beach="Île de la Gonâve and the Côte des Arcadins"),
    "ND": dict(local="Depatman Nò", landmark="The Citadelle Laferrière, the largest fortress in the Americas, and the Sans-Souci Palace", unesco="National History Park – Citadel, Sans Souci, Ramiers",
               historic="Cap-Français, the colonial capital; Henri Christophe's Kingdom of Haiti (1811-1820)", known="Cap-Haïtien, the Citadelle and Labadee's beaches", city="Cap-Haïtien",
               revolution="Bois Caïman, where the slave uprising began (August 1791), and Vertières, the last battle (1803)", art="Rara bands at Easter", beach="Labadee and Cormier beach"),
    "AR": dict(local="Depatman Latibonit", river="Artibonite, the longest river", known="Gonaïves, where independence was declared, and the Artibonite's rice", historic="Independence declared at Gonaïves (1 January 1804)",
               revolution="Gonaïves, where Dessalines declared independence (1 January 1804)", art="Vodou ceremonies of Souvenance and Soukri", beach="The Côte des Arcadins' north end"),
    "SE": dict(local="Depatman Sidès", landmark="Jacmel's old French quarter and Bassin Bleu's pools", known="Jacmel's carnival masks and papier-mâché, and its old town",
               festival="The Jacmel Carnival, with papier-mâché masks", art="Papier-mâché masks of Jacmel", beach="Ti Mouillage and Raymond-les-Bains", revolution="Jacmel, where Bolívar was helped by Pétion (1816)"),
    "SD": dict(local="Depatman Sid", wonder="Île-à-Vache and Pic Macaya National Park", known="Les Cayes, Port-Salut's beaches and Île-à-Vache", beach="Port-Salut and Île-à-Vache",
               revolution="The south's free colored generals (André Rigaud)", art="Les Cayes's rara and troubadour music"),
    "GA": dict(local="Depatman Grandans", known="Jérémie, 'the city of poets', and the wild western tip", wonder="Pic Macaya's cloud forest and Anse d'Azur", beach="Anse d'Azur and Abricots",
               person="Thomas-Alexandre Dumas (general, father of the novelist, born near Jérémie)", art="Jérémie's poets"),
    "NO": dict(local="Depatman Nòdwès", wonder="Tortuga island (Île de la Tortue)", known="Port-de-Paix and Tortuga, the pirates' island", historic="Tortuga, a buccaneer base in the 17th century",
               beach="Tortuga's beaches", revolution="Môle Saint-Nicolas, coveted by the US Navy"),
    "CE": dict(local="Depatman Sant", wonder="Saut-d'Eau's waterfall, a Vodou and Catholic pilgrimage site", known="The central plateau, Hinche and the Péligre dam",
               festival="The Saut-d'Eau pilgrimage (July)", art="Vodou pilgrimage at Saut-d'Eau", beach="Lake Péligre"),
    "NE": dict(local="Depatman Nòdès", landmark="Fort-Liberté's colonial forts", known="Fort-Liberté's bay and the border town of Ouanaminthe", revolution="Fort-Liberté, renamed at independence (from Fort-Dauphin)",
               beach="The bay of Fort-Liberté"),
    "NI": dict(local="Depatman Nip", known="The newest department (2003, from Grand'Anse) and the port of Miragoâne"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
