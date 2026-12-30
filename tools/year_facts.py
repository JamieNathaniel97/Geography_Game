"""What the time machine's "What's happening" panel says of a year that no other file has (Empires_and_wars.md, T4; tools/build_years.py): written by hand,
every line checked against Wikipedia (tools/check_year_facts.py).
"""

# The biggest city, from each year until the next line's: (year, city or cities, thousands of people: the lowest and the highest estimate, or the same twice).
# The estimates of Ian Morris (2010), George Modelski (2003) and Tertius Chandler (1987), side by side in Wikipedia's "List of largest cities throughout history";
# two cities where they don't agree which it was. From 2018, the United Nations' World Urbanization Prospects of that year.
CITIES = [
    (-3000, "Uruk", 40, 45), (-2500, "Lagash", 60, 60), (-2300, "Girsu", 80, 80), (-2100, "Ur", 100, 100), (-2000, "Memphis or Ur", 60, 65), (-1800, "Mari", 60, 60), (-1770, "Babylon", 60, 60),
    (-1650, "Avaris", 50, 100), (-1500, "Thebes in Egypt or Uruk", 60, 75), (-1400, "Thebes in Egypt", 80, 100), (-1200, "Pi-Ramesses in Egypt or Babylon", 80, 160), (-1184, "Thebes in Egypt or Pi-Ramesses", 120, 120),
    (-1000, "Thebes in Egypt", 50, 120), (-900, "Haojing (Xi'an) or Thebes in Egypt", 50, 125), (-700, "Thebes in Egypt or Nineveh", 100, 100), (-668, "Nineveh", 100, 120), (-612, "Babylon", 100, 200),
    (-320, "Alexandria", 300, 300), (-300, "Carthage or Pataliputra (Patna)", 500, 500), (-200, "Alexandria", 300, 600), (-100, "Alexandria", 1000, 1000), (-25, "Rome", 800, 1000), (100, "Rome", 450, 1000), (200, "Rome", 800, 1200),
    (300, "Rome", 1000, 1000), (340, "Rome or Constantinople", 300, 800), (500, "Constantinople", 400, 500), (570, "Ctesiphon", 500, 500), (600, "Ctesiphon, Constantinople or Chang'an (Xi'an)", 500, 600), (637, "Chang'an (Xi'an)", 400, 400),
    (700, "Chang'an (Xi'an)", 800, 1000), (775, "Baghdad or Chang'an (Xi'an)", 600, 1000), (900, "Baghdad", 900, 1100), (1000, "Kaifeng or Baghdad", 400, 1200), (1127, "Constantinople", 200, 200), (1145, "Merv", 200, 200),
    (1153, "Constantinople", 200, 200), (1170, "Fez", 200, 200), (1180, "Hangzhou", 200, 1000), (1300, "Hangzhou", 430, 1500), (1315, "Cairo", 430, 500), (1348, "Hangzhou", 430, 430), (1358, "Nanjing", 470, 1000), (1425, "Beijing", 600, 1000),
    (1600, "Beijing", 700, 1000), (1650, "Constantinople", 700, 750), (1700, "Constantinople, Beijing or Ayutthaya", 650, 1000), (1710, "Beijing or Edo (Tokyo)", 650, 900), (1750, "Beijing", 900, 900), (1775, "Beijing", 1000, 1100), (1821, "Beijing", 1300, 1300),
    (1825, "London or Beijing", 1340, 1350), (1841, "London", 1900, 1900), (1850, "London", 2300, 2300), (1861, "London", 2800, 2800), (1875, "London", 4200, 4200), (1900, "London", 6500, 6500), (1914, "London", 7400, 7400),
    (1925, "New York", 7800, 7800), (1936, "New York", 10000, 10000), (1950, "New York", 12000, 12000), (1965, "Tokyo", 15000, 15000), (1975, "Tokyo", 20000, 20000), (2000, "Tokyo", 26000, 34000), (2018, "Tokyo", 37000, 37000),
]

# How many countries were in the United Nations at the end of the year, where the number changed
UN = [(1945, 51), (1946, 55), (1947, 57), (1948, 58), (1949, 59), (1950, 60), (1955, 76), (1956, 80), (1957, 82), (1958, 82), (1960, 99), (1961, 104), (1962, 110), (1963, 113), (1964, 115), (1965, 117), (1966, 122), (1967, 123), (1968, 126), (1970, 127),
      (1971, 132), (1973, 135), (1974, 138), (1975, 144), (1976, 147), (1977, 149), (1978, 151), (1979, 152), (1980, 154), (1981, 157), (1983, 158), (1984, 159), (1990, 159), (1991, 166), (1992, 179), (1993, 184), (1994, 185), (1999, 188), (2000, 189),
      (2002, 191), (2006, 192), (2011, 193)]

# Landmarks finished (or opened, or begun...): (its name in data/landmarks.json, year, the words if not "is finished"). ("built" in that file is often the year the work began.)
FINISHED = [
    ("Great Pyramid of Giza", -2566, "is finished, about now"), ("Parthenon", -432, "is finished, with its sculptures"), ("Colossus of Rhodes", -280), ("Colosseum", 80, "opens"), ("Hadrian's Wall", 122, "is begun"), ("Church of the Holy Sepulchre", 335, "is consecrated"),
    ("Hagia Sophia", 537), ("Dome of the Rock", 691), ("Leshan Giant Buddha", 803), ("Westminster Abbey", 1065, "is consecrated"), ("St Mark's Basilica", 1094, "is consecrated"), ("Notre-Dame de Paris", 1345), ("Leaning Tower of Pisa", 1372),
    ("Charles Bridge", 1402), ("Forbidden City", 1420), ("Florence Cathedral", 1436, "has its dome, and is consecrated"), ("Sistine Chapel", 1512, "has its ceiling painted by Michelangelo"), ("Saint Basil's Cathedral", 1561), ("Stari Most", 1566), ("Rialto Bridge", 1591),
    ("Himeji Castle", 1609, "takes the shape it has today"), ("Blue Mosque, Istanbul", 1617), ("St. Peter's Basilica", 1626, "is consecrated"), ("Red Fort", 1648), ("Taj Mahal", 1653), ("Trevi Fountain", 1762), ("Brandenburg Gate", 1791), ("Louvre", 1793, "opens as a museum"),
    ("Hawa Mahal", 1799), ("White House", 1800, "gets its first president, John Adams"), ("Arc de Triomphe", 1836), ("Big Ben", 1859, "begins to strike"), ("Clifton Suspension Bridge", 1864), ("Suez Canal", 1869, "opens"),
    ("Yellowstone National Park", 1872, "becomes a national park, the first"), ("Cologne Cathedral", 1880, "is finished, 632 years after it was begun"), ("Brooklyn Bridge", 1883), ("Washington Monument", 1884), ("Banff National Park", 1885, "is founded, Canada's first"),
    ("Statue of Liberty", 1886, "is unveiled"), ("Eiffel Tower", 1889), ("Yosemite National Park", 1890, "becomes a national park"), ("Château Frontenac", 1893, "opens"), ("Reichstag building", 1894), ("Tower Bridge", 1894, "opens"), ("Amazon Theatre", 1896, "opens"),
    ("The Little Mermaid", 1913, "is unveiled"), ("Panama Canal", 1914, "opens"), ("Lincoln Memorial", 1922), ("Hollywood Sign", 1923, "goes up"), ("Gateway of India", 1924), ("Virunga National Park", 1925, "becomes Africa's first national park"),
    ("Kruger National Park", 1926, "becomes a national park"), ("Menin Gate", 1927, "is unveiled"), ("Chrysler Building", 1930), ("Empire State Building", 1931), ("Christ the Redeemer", 1931), ("Sydney Harbour Bridge", 1932, "opens"), ("Palacio de Bellas Artes", 1934, "opens"),
    ("Hoover Dam", 1936), ("Obelisco de Buenos Aires", 1936), ("Golden Gate Bridge", 1937, "opens"), ("Mount Rushmore", 1941), ("The Pentagon", 1943), ("Howrah Bridge", 1943, "opens"), ("Maracanã Stadium", 1950, "opens"), ("Mackinac Bridge", 1957, "opens"),
    ("Tokyo Tower", 1958), ("Atomium", 1958), ("Kariba Dam", 1959), ("Space Needle", 1962, "opens"), ("Gateway Arch", 1965), ("The Motherland Calls", 1967), ("Cathedral of Brasília", 1970), ("Aswan High Dam", 1970), ("Sydney Opera House", 1973, "opens"),
    ("Willis Tower", 1974), ("CN Tower", 1976), ("Itaipu Dam", 1984, "makes its first electricity"), ("Lotus Temple", 1986), ("Hallgrímskirkja", 1986), ("Parliament House, Canberra", 1988, "opens"), ("Hassan II Mosque", 1993), ("Oriental Pearl Tower", 1994),
    ("Sky Tower", 1997, "opens"), ("Guggenheim Museum Bilbao", 1997, "opens"), ("Confederation Bridge", 1997, "opens"), ("Angel of the North", 1998), ("Petronas Towers", 1998), ("Burj Al Arab", 1999, "opens"), ("Øresund Bridge", 2000, "opens"), ("London Eye", 2000, "opens"),
    ("Taipei 101", 2004), ("Millau Viaduct", 2004, "opens"), ("Turning Torso", 2005), ("Three Gorges Dam", 2006, "has its great wall finished"), ("Sheikh Zayed Grand Mosque", 2007), ("Burj Khalifa", 2010, "opens"), ("Marina Bay Sands", 2010, "opens"), ("Canton Tower", 2010),
    ("Tokyo Skytree", 2012), ("Gardens by the Bay", 2012, "opens"), ("One World Trade Center", 2014, "opens"), ("Statue of Unity", 2018),
]

# Earthquakes and eruptions before the lists begin, and the famous eruptions since: ("quake" or "eruption", year, month, day, name, longitude, latitude, what it did, the Wikipedia article)
NATURE = [
    ("eruption", -1600, 0, 0, "Thera (Santorini)", 25.4, 36.4, "One of the greatest eruptions of history; about 1600 BC.", "Minoan eruption"),
    ("quake", -226, 0, 0, "Rhodes", 28.2, 36.4, "It brought down the Colossus.", "226 BC Rhodes earthquake"),
    ("eruption", 79, 0, 0, "Vesuvius", 14.43, 40.82, "It buried Pompeii and Herculaneum.", "Eruption of Mount Vesuvius in 79 AD"),
    ("quake", 365, 7, 21, "Crete", 23, 35, "Its tsunami struck Alexandria.", "365 Crete earthquake"),
    ("quake", 526, 5, 0, "Antioch", 36.2, 36.2, "About 250,000 people are said to have died.", "526 Antioch earthquake"),
    ("quake", 1138, 10, 11, "Aleppo", 37.2, 36.2, "One of the deadliest ever: old writers say 230,000 died.", "1138 Aleppo earthquake"),
    ("eruption", 1257, 0, 0, "Samalas, on Lombok", 116.4, -8.4, "One of the largest of the last few thousand years; it cooled the world.", "1257 Samalas eruption"),
    ("quake", 1356, 10, 18, "Basel", 7.6, 47.5, "The strongest known in central Europe.", "1356 Basel earthquake"),
    ("quake", 1509, 9, 10, "Constantinople", 28.7, 40.9, "The Ottomans called it the Lesser Judgment Day.", "1509 Constantinople earthquake"),
    ("quake", 1556, 1, 23, "Shaanxi", 109.7, 34.5, "The deadliest known: old records say 830,000 died.", "1556 Shaanxi earthquake"),
    ("eruption", 1600, 2, 19, "Huaynaputina, Peru", -70.85, -16.61, "South America's largest in history; famine followed in Russia.", "Huaynaputina"),
    ("quake", 1692, 6, 7, "Port Royal, Jamaica", -76.84, 17.94, "Most of the pirates' town slid into the sea.", "1692 Jamaica earthquake"),
    ("quake", 1693, 1, 11, "Sicily", 15.0, 37.1, "About 60,000 died; towns were rebuilt in the baroque style.", "1693 Sicily earthquake"),
    ("quake", 1700, 1, 26, "Cascadia, North America", -125, 45, "Known from Japan, where its tsunami arrived.", "1700 Cascadia earthquake"),
    ("quake", 1755, 11, 1, "Lisbon", -9.5, 36.5, "Shaking, tsunami and fire destroyed the city on All Saints' Day.", "1755 Lisbon earthquake"),
    ("quake", 1783, 2, 5, "Calabria", 15.97, 38.3, "The first of five; 30,000 to 50,000 died.", "1783 Calabrian earthquakes"),
    ("eruption", 1783, 6, 8, "Laki, Iceland", -18.23, 64.07, "Eight months of lava and poison gas: a fifth or more of Iceland's people died in the famine.", "Laki"),
    ("eruption", 1792, 5, 21, "Unzen, Japan", 130.3, 32.76, "A mountainside fell into the sea: about 15,000 died.", "1792 Unzen landslide and tsunami"),
    ("quake", 1811, 12, 16, "New Madrid, United States", -90.4, 36.6, "The first of a series that shook half the country.", "1811–1812 New Madrid earthquakes"),
    ("eruption", 1815, 4, 10, "Tambora, Indonesia", 118, -8.25, "The largest in recorded history; 1816 was a \"year without a summer\".", "1815 eruption of Mount Tambora"),
    ("quake", 1868, 8, 13, "Arica, then in Peru", -70.4, -18.5, "Its tsunami crossed the Pacific.", "1868 Arica earthquake"),
    ("eruption", 1883, 8, 27, "Krakatoa, Indonesia", 105.42, -6.1, "Heard 4,800 km away; over 36,000 died, most in the tsunamis.", "1883 eruption of Krakatoa"),
    ("quake", 1896, 6, 15, "Sanriku, Japan", 144, 39.5, "Its tsunami killed about 22,000.", "1896 Sanriku earthquake"),
    ("eruption", 1902, 5, 8, "Mount Pelée, Martinique", -61.17, 14.82, "It wiped out the town of Saint-Pierre in minutes: about 28,000 died.", "1902 eruption of Mount Pelée"),
    ("quake", 1908, 12, 28, "Messina, Italy", 15.69, 38.15, "75,000 or more died, Europe's deadliest.", "1908 Messina earthquake"),
    ("eruption", 1912, 6, 6, "Novarupta, Alaska", -155.16, 58.27, "The largest of the 20th century.", "Novarupta"),
    ("eruption", 1943, 2, 20, "Parícutin, Mexico", -102.25, 19.49, "A new volcano, born in a farmer's cornfield.", "Parícutin"),
    ("eruption", 1963, 11, 14, "Surtsey, Iceland", -20.6, 63.3, "A new island, born from the sea.", "Surtsey"),
    ("eruption", 1980, 5, 18, "Mount St Helens, United States", -122.19, 46.2, "The whole north side slid away; 57 died.", "1980 eruption of Mount St. Helens"),
    ("eruption", 1985, 11, 13, "Nevado del Ruiz, Colombia", -75.32, 4.89, "Mud flows buried the town of Armero: about 23,000 died.", "Armero tragedy"),
    ("eruption", 1991, 6, 15, "Pinatubo, the Philippines", 120.35, 15.13, "It cooled the whole world by about half a degree.", "1991 eruption of Mount Pinatubo"),
    ("eruption", 1995, 7, 18, "Soufrière Hills, Montserrat", -62.18, 16.72, "The capital, Plymouth, was buried and left for good.", "Soufrière Hills"),
    ("eruption", 2002, 1, 17, "Nyiragongo, DR Congo", 29.25, -1.52, "Lava ran through the city of Goma.", "Mount Nyiragongo"),
    ("eruption", 2010, 4, 14, "Eyjafjallajökull, Iceland", -19.62, 63.63, "Its ash stopped Europe's flights for days.", "2010 eruptions of Eyjafjallajökull"),
    ("eruption", 2018, 6, 3, "Volcán de Fuego, Guatemala", -90.88, 14.47, "Hot clouds of ash and gas ran down on villages; hundreds died or went missing.", "2018 Volcán de Fuego eruption"),
    ("eruption", 2022, 1, 15, "Hunga Tonga", -175.39, -20.55, "Its shock wave went round the world.", "2022 Hunga Tonga–Hunga Haʻapai eruption and tsunami"),
]
# the famous quakes of data/earth/quakes.json have the day by Greenwich's clock; the day it was there, where that's another
QUAKE_DAYS = {"2011 Christchurch earthquake": (2, 22), "1995 Kobe earthquake": (1, 17), "1989 Loma Prieta earthquake": (10, 17), "1976 Tangshan earthquake": (7, 28), "1999 Chi-Chi earthquake": (9, 21), "2016 Kaikōura earthquake": (11, 14),
              "1952 Kamchatka earthquake": (11, 5), "1964 Great Alaska earthquake": (3, 27)}

# the day a ship of data/wrecks.json was lost: (month, day); the others by year only
WRECKS = {
    "RMS Titanic": (4, 15), "Bismarck": (5, 27), "Moskva": (4, 14), "Costa Concordia": (1, 13), "HMS Hood": (5, 24), "USS Yorktown": (6, 7), "MS Estonia": (9, 28), "USS Maine": (2, 15), "Queen Anne's Revenge": (6, 10), "German cruiser Karlsruhe": (4, 9),
    "HMS Indefatigable": (5, 31), "MS Herald of Free Enterprise": (3, 6), "SS Sultana": (4, 27), "Kronan": (6, 1), "USS Gambier Bay": (10, 25), "Nuestra Señora de Atocha": (9, 6), "SS President Coolidge": (10, 26), "RMS Lusitania": (5, 7),
    "HMHS Britannic": (11, 21), "SS Edmund Fitzgerald": (11, 10), "Mary Rose": (7, 19), "Vasa": (8, 10), "Batavia": (6, 4), "Endurance": (11, 21), "H. L. Hunley": (2, 17), "HMS Bounty": (1, 23), "HMS Royal George": (8, 29), "HMS Victory (1737)": (10, 5),
    "Yamato": (4, 7), "MV Le Joola": (9, 26), "MV Sewol": (4, 16), "MV Wilhelm Gustloff": (1, 30), "RMS Empress of Ireland": (5, 29), "RMS Tayleur": (1, 21), "Royal Charter": (10, 26), "Kursk": (8, 12), "SS Admiral Nakhimov": (8, 31),
    "SS Andrea Doria": (7, 26), "SS Central America": (9, 12), "SS Eastland": (7, 24), "SS Thistlegorm": (10, 6), "SS Yongala": (3, 23), "Tek Sing": (2, 6), "USS Arizona": (12, 7), "USS Indianapolis": (7, 30), "USS Monitor": (12, 31),
    "Whydah Gally": (4, 26), "ARA San Juan": (11, 15),
}
