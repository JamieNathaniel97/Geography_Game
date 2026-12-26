"""How Venezuela's states formed (Timelines.md priority 3, "Venezuela", kind A: "states and territories becoming states (Amazonas, Delta Amacuro 1991–92; Vargas 1998)"), 1830–1998, on Venezuela's own map in Learning mode.

Independent Venezuela began with 11 provinces, and had 21 by 1856. The federalists' victory in the Federal War (1859–1863) made them states in 1864; they were merged into nine large ones in 1881, came back in 1899, were cut to 13 in 1904, and have hardly changed since 1909.

Drawn with today's states, which follow the provinces of 1856 closely. Not drawn: the small or short-lived federal territories inside today's states (Guajira 1864–1893, Colón, the islands, 1871–1908, Mariño, Maracay, Tucacas, Alto Orinoco, Yuruari, Caura, Armisticio, Cristóbal Colón), Nirgua (Yaracuy's
south-east, in Carabobo 1881–1899), Vargas's return to the Federal District before 1904, the State of Ribas (1898–99), and the land west of the Orinoco that Venezuela claimed until 1891. The Essequibo, claimed from Guyana, isn't part of this map's states either.

Facts and dates from Wikipedia, in my own words, read 2026-12-26: "Provinces of Venezuela" (English and Spanish; Trujillo belonged to Maracaibo in 1830), Spanish "Organización territorial de los Estados Unidos de Venezuela" (the states of 1864, 1881, 1891, 1901, 1904 and 1909, their old names, the federal
territories, the Federal District dissolved in 1868 and brought back smaller in 1872), "Anexo:Cronología de la organización territorial de Venezuela" (its table gives 1901 and 1904 each other's cells for the capital's region; its maps and the text have them right), "Estado Delta Amacuro" (27 February 1884,
21 October 1893, 26 April 1901; a state on 3 August 1991), "Territorio Federal Amazonas" (a state on 23 July 1992), "Estado La Guaira" (Vargas, 1998; renamed 14 June 2019), "Estado Guzmán Blanco", "Estado Zamora" and "Estado Bermúdez". The old states came back in 1898–1901; 1899 is when most did.
The 13 states of 1904, and Margarita's place in the Federal District then: the United States minister's report of 14 May 1904 (history.state.gov, Foreign Relations of the United States, 1904, document 949).
"""
TITLE = "How Venezuela's states formed"
KIND = "parts"
MAP = "ve"
GROUP = "country"
SUBJECTS = ["VEN"]
MIN, MAX = 1830, 1998
WHO = "Venezuela"
TWO_LINE = True

UNITS = {
    # the provinces, 1830–1864
    "P-CC": "Caracas Province",
    "P-CB": "Carabobo Province",
    "P-BQ": "Barquisimeto Province",
    "P-BA": "Barinas Province",
    "P-MR": "Maracaibo Province",
    "P-ME": "Mérida Province",
    "P-CU": "Cumaná Province",
    "P-GU": "Guayana Province",
    "P-CO": "Coro Province (Falcón's old name)",
    "P-BC": "Barcelona Province (Anzoátegui's old name)",
    "P-MG": "Margarita Province (Nueva Esparta's old name)",
    "P-MT": "Maturín Province (Monagas's old name)",
    "P-ZA": "Zamora Province",
    # states with other names, 1864–1909
    "BO": "Bolívar State, as the land around Caracas was called then",
    "GU": "Guayana State",
    "S-FA": "Coro State (called Falcón from 1874)",
    "S-LA": "Barquisimeto State, Lara's old name",
    "S-BC": "Barcelona State, Anzoátegui's old name",
    "S-CU": "Cumaná State, Sucre's old name",
    "S-MT": "Maturín State, Monagas's old name",
    "S-ZA": "Zamora State, Barinas's old name",
    # the large states of 1881, and 1904's
    "GB": "Guzmán Blanco State (Miranda from 1889)",
    "OR": "Oriente State (Bermúdez from 1891)",
    "SO": "Sur de Occidente State (Zamora from 1891)",
    "NO": "Norte de Occidente State (Lara from 1891)",
    "AN": "Los Andes State",
    "FZ": "Falcón Zulia State",
    "BV": "Bolívar State",
    "MI": "Miranda State",
    "BE": "Bermúdez State",
    "ZA": "Zamora State",
    "LA": "Lara State",
    "DF": "the Federal District",
    "TA": "the Federal Territory of Amazonas",
    "TD": "the Federal Territory of Delta Amacuro",
}
PARTS = {
    "VE-A": [(1830, "P-CC"), (1864, "DF"), (1868, "BO"), (1872, "DF"), (1998, "@")],  # Caracas
    "VE-X": [(1830, "P-CC"), (1864, "DF"), (1868, "BO"), (1881, "GB"), (1899, "MI"), (1904, "DF"), (1998, "@")],  # Vargas, La Guaira since 2019
    "VE-M": [(1830, "P-CC"), (1864, "BO"), (1881, "GB"), (1899, "MI"), (1904, "@")],
    "VE-D": [(1830, "P-CC"), (1848, "@"), (1881, "GB"), (1899, "@")],
    "VE-J": [(1830, "P-CC"), (1848, "@"), (1881, "GB"), (1899, "@")],
    "VE-G": [(1830, "P-CB"), (1856, "@")],
    "VE-H": [(1830, "P-CB"), (1856, "@"), (1881, "SO"), (1899, "@"), (1904, "ZA"), (1909, "@")],
    "VE-K": [(1830, "P-CB"), (1832, "P-BQ"), (1864, "S-LA"), (1881, "NO"), (1899, "@"), (1904, "LA"), (1909, "@")],
    "VE-U": [(1830, "P-CB"), (1832, "P-BQ"), (1856, "@"), (1881, "NO"), (1899, "@"), (1904, "LA"), (1909, "@")],
    "VE-E": [(1830, "P-BA"), (1856, "@"), (1862, "P-ZA"), (1864, "S-ZA"), (1881, "SO"), (1899, "S-ZA"), (1904, "ZA"), (1909, "S-ZA")],
    "VE-P": [(1830, "P-BA"), (1856, "@"), (1881, "SO"), (1899, "@"), (1904, "ZA"), (1909, "@")],
    "VE-C": [(1830, "@"), (1862, "P-ZA"), (1864, "@"), (1881, "BV"), (1899, "@"), (1904, "BV"), (1909, "@")],
    "VE-I": [(1830, "P-CO"), (1864, "S-FA"), (1881, "FZ"), (1890, "@")],
    "VE-V": [(1830, "P-MR"), (1864, "@"), (1881, "FZ"), (1890, "@")],
    "VE-T": [(1830, "P-MR"), (1831, "@"), (1881, "AN"), (1899, "@")],
    "VE-L": [(1830, "P-ME"), (1856, "@"), (1881, "AN"), (1899, "@")],
    "VE-S": [(1830, "P-ME"), (1856, "@"), (1881, "AN"), (1899, "@")],
    "VE-B": [(1830, "P-BC"), (1864, "S-BC"), (1881, "OR"), (1899, "S-BC"), (1904, "BE"), (1909, "@")],
    "VE-R": [(1830, "P-CU"), (1864, "S-CU"), (1881, "OR"), (1899, "@"), (1904, "BE"), (1909, "@")],
    "VE-N": [(1830, "P-CU"), (1856, "P-MT"), (1864, "S-MT"), (1881, "OR"), (1899, "S-MT"), (1904, "BE"), (1909, "@")],
    "VE-O": [(1830, "P-MG"), (1864, "@"), (1881, "GB"), (1899, "@"), (1904, "DF"), (1909, "@")],
    "VE-F": [(1830, "P-GU"), (1864, "GU"), (1881, "BV"), (1909, "@")],
    "VE-Y": [(1830, "P-GU"), (1864, "GU"), (1881, "BV"), (1884, "TD"), (1893, "BV"), (1901, "TD"), (1991, "@")],
    "VE-Z": [(1830, "P-GU"), (1856, "@"), (1860, "P-GU"), (1864, "TA"), (1992, "@")],
}
PAIRS = True  # (the map's file has no border pairs of its own)
STOPS = [
    (1830, "Venezuela leaves Gran Colombia: a country of its own, with 11 provinces"),
    (1831, "Trujillo splits from Maracaibo"),
    (1832, "Barquisimeto splits from Carabobo"),
    (1848, "Aragua and Guárico split from Caracas"),
    (1856, "A new law makes six more provinces, 21 in all"),
    (1860, "A civil war over the provinces' powers. Amazonas goes back into Guayana"),
    (1862, "Still at war: Apure and Barinas are joined for two years, as Zamora"),
    (1864, "The federalists have won: 20 states, and a Federal District around Caracas"),
    (1868, "The Federal District is dissolved into the state around it"),
    (1872, "The Federal District returns, but only as the city of Caracas"),
    (1881, "The 20 states are merged into nine large ones, soon eight"),
    (1884, "The Orinoco delta becomes a federal territory, like Amazonas"),
    (1890, "Falcón and Zulia, joined since 1881, split again"),
    (1893, "The Orinoco delta goes back into Bolívar State"),
    (1899, "The large states break up, and the old 20 return"),
    (1901, "The Orinoco delta becomes a federal territory again"),
    (1904, "A new constitution leaves only 13 states"),
    (1909, "Another brings back 20 states, nearly as they are today"),
    (1991, "Delta Amacuro, in the Orinoco delta, becomes a state"),
    (1992, "Amazonas becomes a state too"),
    (1998, "Vargas leaves the Federal District. It has been called La Guaira since 2019"),
]
CREDIT = "Dates: Wikipedia. Drawn with today's states."
NOTE = "Approximate: drawn with today's borders."
PREV, NEXT = "Previous change", "Next change"
