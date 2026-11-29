"""Earth mode, stage 4 (jobs/STAGE4_OVERNIGHT.md): hand-written facts for tools/build_earth4.py, in my own words from
general reference knowledge; rounded, well-known figures (decisions to check in jobs/STAGE4_REVIEW.md).

RIVERS: the great rivers, keyed by their English name in Natural Earth's rivers (name_en, or name): display name,
length (km), average flow at the mouth (m³ a second), drainage basin (km²), where it ends, countries, a fact.
"""


def Rv(name, length, flow, basin, mouth, countries, fact=None):
    return dict(name=name, length=length, flow=flow, basin=basin, mouth=mouth, countries=countries, fact=fact)


RIVERS = {
    "Nile": Rv("Nile", 6650, 2800, 3250000, "the Mediterranean Sea", "11, from Burundi and Ethiopia to Egypt",
               "The longest river on Earth by most measurements (some measure the Amazon longer). Ancient Egypt grew up along its floods."),
    "Amazonas": Rv("Amazon", 6400, 209000, 7000000, "the Atlantic Ocean", "Peru, Colombia, Brazil",
                   "It carries about a fifth of all the river water reaching the oceans, more than the next seven rivers together."),
    "Yangtze": Rv("Yangtze", 6300, 30000, 1800000, "the East China Sea", "China",
                  "Asia's longest river; the Three Gorges Dam on it is the world's biggest power station."),
    "Mississippi": Rv("Mississippi", 3730, 16800, 3200000, "the Gulf of Mexico", "United States",
                      "With the Missouri it is about 6,300 km long, the fourth-longest river system on Earth."),
    "Missouri": Rv("Missouri", 3770, 2500, 1370000, "the Mississippi", "United States", "North America's longest river."),
    "Yenisey": Rv("Yenisei", 3490, 19600, 2580000, "the Kara Sea (Arctic Ocean)", "Mongolia, Russia",
                  "With the Angara and Selenga it drains Lake Baikal; it divides western Siberia's plains from the uplands to the east."),
    "Lena": Rv("Lena", 4400, 17000, 2490000, "the Laptev Sea (Arctic Ocean)", "Russia", "Frozen for about half the year; its delta is one of the largest in the world."),
    "Ob": Rv("Ob", 3650, 12500, 2990000, "the Gulf of Ob (Kara Sea)", "Russia", "With the Irtysh it is about 5,400 km long."),
    "Irtysh": Rv("Irtysh", 4250, 2800, 1640000, "the Ob", "China, Kazakhstan, Russia", "The world's longest tributary that flows into another river, not the sea."),
    "Congo": Rv("Congo", 4700, 41000, 4000000, "the Atlantic Ocean", "DR Congo, Republic of the Congo, Angola and more",
                "The deepest river on Earth (over 220 m), and the second-largest by flow; it crosses the Equator twice."),
    "Amur": Rv("Amur", 2820, 11400, 1860000, "the Strait of Tartary (Sea of Okhotsk)", "Russia, China, Mongolia", "Much of it forms the border between Russia and China."),
    "Paraná": Rv("Paraná", 4880, 17300, 2580000, "the Río de la Plata (Atlantic Ocean)", "Brazil, Paraguay, Argentina",
                 "The Itaipú Dam on it is one of the biggest power stations on Earth."),
    "Mekong": Rv("Mekong", 4900, 16000, 800000, "the South China Sea", "China, Myanmar, Laos, Thailand, Cambodia, Vietnam",
                 "Its fish feed tens of millions of people; in the wet season it pushes water backwards up into Cambodia's Tonlé Sap lake."),
    "Mackenzie": Rv("Mackenzie", 1740, 10300, 1800000, "the Beaufort Sea (Arctic Ocean)", "Canada", "Canada's longest river system, about 4,200 km from its farthest source."),
    "Niger": Rv("Niger", 4180, 5600, 2100000, "the Gulf of Guinea (Atlantic Ocean)", "Guinea, Mali, Niger, Nigeria and more",
                "It flows away from the sea towards the Sahara, spreads into a huge inland delta in Mali, then turns south to the Atlantic."),
    "Volga": Rv("Volga", 3530, 8000, 1360000, "the Caspian Sea", "Russia", "Europe's longest river; it ends in a sea with no outlet to the ocean."),
    "Danube": Rv("Danube", 2850, 6500, 800000, "the Black Sea", "Germany, Austria, Slovakia, Hungary, Croatia, Serbia, Romania, Bulgaria, Moldova, Ukraine",
                 "It flows through ten countries and four capitals, more than any other river."),
    "Zambezi": Rv("Zambezi", 2570, 3400, 1390000, "the Indian Ocean", "Zambia, Angola, Namibia, Botswana, Zimbabwe, Mozambique",
                  "Victoria Falls is on it, and two of the largest artificial lakes, Kariba and Cahora Bassa."),
    "Ganges": Rv("Ganges", 2525, 12000, 1080000, "the Bay of Bengal", "India, Bangladesh",
                 "Sacred to Hindus; with the Brahmaputra it builds the largest delta on Earth."),
    "Brahmaputra": Rv("Brahmaputra", 2900, 20000, 580000, "the Bay of Bengal (with the Ganges)", "China, India, Bangladesh",
                      "It rises in Tibet and cuts one of the deepest canyons on Earth through the Himalayas."),
    "Indus": Rv("Indus", 3180, 6600, 1170000, "the Arabian Sea", "China, India, Pakistan", "The Indus Valley civilisation grew along it about 5,000 years ago."),
    "Euphrates": Rv("Euphrates", 2800, 360, 500000, "the Persian Gulf (as the Shatt al-Arab, with the Tigris)", "Türkiye, Syria, Iraq",
                    "With the Tigris it watered Mesopotamia, where some of the first cities grew."),
    "Yellow": Rv("Yellow River (Huang He)", 5460, 2570, 750000, "the Bohai Sea", "China",
                 "Named for the yellow silt it carries; its floods made it 'China's sorrow' and its plains the cradle of Chinese civilisation."),
    "St. Lawrence": Rv("St Lawrence", 1200, 16800, 1340000, "the Gulf of St Lawrence (Atlantic Ocean)", "Canada, United States",
                       "It drains the Great Lakes, which hold about a fifth of the world's fresh surface water."),
    "Columbia": Rv("Columbia", 2000, 7500, 670000, "the Pacific Ocean", "Canada, United States", "Dams on it make more hydroelectric power than any other North American river."),
    "Yukon": Rv("Yukon", 3190, 6400, 830000, "the Bering Sea", "Canada, United States", "The route of the Klondike gold rush of the 1890s."),
    "Grande": Rv("Rio Grande", 3050, 160, 470000, "the Gulf of Mexico", "United States, Mexico",
                 "Much of it forms the border between the US and Mexico; so much water is taken out that it sometimes doesn't reach the sea."),
    "Orinoco": Rv("Orinoco", 2140, 33000, 880000, "the Atlantic Ocean", "Venezuela, Colombia", "Linked to the Amazon by a natural canal, the Casiquiare."),
    "Murray": Rv("Murray", 2510, 770, 1060000, "the Southern Ocean", "Australia", "Australia's longest river; with the Darling it drains a seventh of the continent."),
    "Darling": Rv("Darling", 1470, 100, 650000, "the Murray", "Australia", "In droughts it can stop flowing altogether."),
    "Rhine": Rv("Rhine", 1230, 2300, 185000, "the North Sea", "Switzerland, Liechtenstein, Austria, Germany, France, the Netherlands",
                "One of the busiest waterways in the world, with Europe's biggest port, Rotterdam, at its mouth."),
    "Thames": Rv("Thames", 346, 66, 13000, "the North Sea", "United Kingdom", "It flows through London; a flood barrier protects the city from storm surges."),
    "Tigris": Rv("Tigris", 1850, 1000, 375000, "the Persian Gulf (as the Shatt al-Arab, with the Euphrates)", "Türkiye, Syria, Iraq", "Baghdad stands on it."),
    "Angara": Rv("Angara", 1780, 4500, 1040000, "the Yenisei", "Russia", "The only river flowing out of Lake Baikal."),
}
# (other names for the same rivers in Natural Earth)
RIVERS["Huang"] = RIVERS["Yellow"]
