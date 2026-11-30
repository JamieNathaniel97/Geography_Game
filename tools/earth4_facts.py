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


# ----- the ice sheets of the last ice age (the Last Glacial Maximum, about 26,000-19,000 years ago), drawn by hand from the
# standard maps (Ehlers and Gibbard's compilations, Batchelor et al. 2019, Dyke 2004): general shapes, not measured, as
# the currents and winds are. [lon, lat] rings. Greenland, Antarctica and Iceland are today's outlines grown out to about
# the edge of their continental shelves (BUFFER, in degrees) in tools/build_earth4.py.
LGM = [
    dict(id="namerica", name="Laurentide and Cordilleran ice sheets", where="North America",
         thick="up to about 3-4 km thick", gone="mostly melted by about 7,000 years ago",
         note="Ice covered almost all of Canada and the northern United States, as far south as where New York, Chicago and Seattle are now. Its weight pressed the land down, and its melting left the Great Lakes, Hudson Bay and thousands of lakes on the Canadian Shield.",
         ring=[[-152, 58], [-145, 60.5], [-140, 60], [-134, 57], [-130, 53], [-127, 50], [-124, 48], [-122, 47], [-120, 48.5], [-116, 48.8], [-113, 49],
               [-111, 48.5], [-104, 48], [-98, 45.5], [-95, 43.5], [-93.5, 41.6], [-91, 42.5], [-89, 41], [-88, 39.5], [-85, 39.2], [-82, 40], [-80, 41.2],
               [-75.5, 41], [-73, 40.8], [-70, 41.3], [-66, 43], [-60, 43.5], [-53, 46.5], [-52, 50], [-57, 55], [-61, 58.5], [-64, 62], [-62, 66], [-66, 70],
               [-72, 74], [-78, 76], [-75, 79], [-70, 82.5], [-85, 82.5], [-100, 80.5], [-115, 78.5], [-123, 75], [-125, 71], [-130, 69.5], [-134, 68],
               [-138, 65], [-141, 62.5], [-148, 63], [-153, 61], [-156, 58.5], [-152, 58]]),
    dict(id="eurasia", name="Eurasian ice sheet", where="Northern Europe and the Barents and Kara Seas",
         thick="up to about 3 km thick over Scandinavia", gone="melted by about 10,000 years ago",
         note="The Scandinavian, British-Irish and Barents-Kara ice sheets joined into one, from Ireland to Siberia. It reached Berlin, Warsaw and Moscow's outskirts; Scandinavia is still rising back up, by up to about 1 cm a year, now the weight has gone.",
         ring=[[-11.5, 51.5], [-10, 55.5], [-9, 58.5], [-6, 61.5], [-2, 62], [3, 63], [8, 65], [12, 67.5], [14, 69.5], [17, 71], [22, 72.5], [15, 75],
               [10, 79.5], [18, 81.5], [32, 81.5], [45, 81.5], [60, 81.5], [70, 79], [80, 77.5], [90, 76.5], [100, 77.5], [104, 76], [95, 74.5], [86, 73.5],
               [72, 73], [65, 70.5], [58, 68], [53, 67.5], [45, 66.5], [40, 63.5], [37, 61], [35, 58.5], [32, 56], [28, 54.5], [24, 54], [20, 53.5],
               [16, 52.8], [12, 53.4], [9.5, 53.8], [8.5, 55], [8, 57.5], [4, 57], [1, 55.5], [0.5, 53.5], [-1.5, 52.6], [-3, 52], [-4.7, 51.6], [-6, 52],
               [-8, 51.4], [-10.5, 51.2], [-11.5, 51.5]]),
    dict(id="alps", name="Alpine ice cap", where="The Alps", thick="up to about 2 km thick in the valleys", gone="melted back by about 15,000 years ago",
         note="Glaciers filled the Alps' valleys and spread onto the plains; they carved the deep lakes at the mountains' feet: Geneva, Constance, Como, Garda.",
         ring=[[5.5, 45.5], [7, 44.5], [8.5, 45.7], [10.5, 45.5], [13, 46], [15, 47], [13.5, 47.9], [11, 47.9], [8.5, 47.8], [6.5, 47.2], [5.5, 45.5]]),
    dict(id="patagonia", name="Patagonian ice sheet", where="The southern Andes", thick="up to about 1.5 km thick", gone="shrank back by about 15,000 years ago",
         note="A long ice sheet along the Andes from about 38°S to Cape Horn; today's Patagonian ice fields are what's left of it.",
         ring=[[-75.5, -55], [-74.5, -50], [-73.8, -44], [-72.5, -39], [-71, -38.5], [-71, -44], [-71.3, -48], [-71.5, -52], [-68.5, -54], [-66.5, -55.2], [-70, -56], [-75.5, -55]]),
]
BUFFER = {"GRL": (2.0, dict(id="greenland", name="Greenland ice sheet (ice age)", where="Greenland", thick="about 3 km thick, as today",
                             gone="still there: it shrank back from the edge of the shelf",
                             note="Bigger than today: it reached out to the edge of the continental shelf, and may have touched the North American ice in the north.")),
          "ATA": (2.0, dict(id="antarctica", name="Antarctic ice sheet (ice age)", where="Antarctica", thick="up to about 4.8 km thick, as today",
                             gone="still there: it shrank back from the edge of the shelf",
                             note="Bigger than today, grounded out to near the edge of the continental shelf; together with Greenland it holds enough ice today to raise the sea by about 65 m.")),
          "ISL": (1.5, dict(id="iceland", name="Icelandic ice sheet", where="Iceland", thick="up to about 2 km thick", gone="melted by about 10,000 years ago",
                             note="Ice covered all of Iceland and reached out over its shelf."))}
