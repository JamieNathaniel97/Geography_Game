"""The hand-picked landmarks for the landmarks games (World_features_games.md, F7), read by tools/build_landmarks.py.

Each entry: (English Wikipedia title, kind, extra sets). Kinds: building, religious, ruins, monument, statue, bridge,
castle, tower (towers and skyscrapers), wonder-site (a site with several buildings: a city, a park of ruins). The sets
"ancient7" (the Seven Wonders of the Ancient World, played at their sites; only the Great Pyramid stands) and "new7"
(New 7 Wonders of the World, 2007) are marked here; every landmark is also in "famous". Spread across every continent
on purpose (Wikipedia fame leans towards Europe). The builder prints titles it can't find: fix them here.
"""

ANCIENT7 = [
    ("Great Pyramid of Giza", "monument"),
    ("Hanging Gardens of Babylon", "ruins"),       # (its site is unknown; Wikidata places it at Babylon)
    ("Statue of Zeus at Olympia", "ruins"),
    ("Temple of Artemis", "ruins"),
    ("Mausoleum at Halicarnassus", "ruins"),
    ("Colossus of Rhodes", "ruins"),
    ("Lighthouse of Alexandria", "ruins"),
]
NEW7 = [
    ("Great Wall of China", "monument"),
    ("Petra", "wonder-site"),
    ("Christ the Redeemer (statue)", "statue"),
    ("Machu Picchu", "wonder-site"),
    ("Chichen Itza", "wonder-site"),
    ("Colosseum", "ruins"),
    ("Taj Mahal", "building"),
]
FAMOUS = [
    # Europe
    ("Eiffel Tower", "tower"), ("Louvre", "building"), ("Notre-Dame de Paris", "religious"), ("Arc de Triomphe", "monument"),
    ("Palace of Versailles", "castle"), ("Mont-Saint-Michel", "religious"), ("Big Ben", "tower"), ("Tower Bridge", "bridge"),
    ("Tower of London", "castle"), ("Stonehenge", "ruins"), ("Edinburgh Castle", "castle"), ("Buckingham Palace", "castle"),
    ("Giant's Causeway", "wonder-site"), ("Leaning Tower of Pisa", "tower"), ("St. Peter's Basilica", "religious"),
    ("Pantheon, Rome", "religious"), ("Trevi Fountain", "monument"), ("Pompeii", "ruins"), ("St Mark's Basilica", "religious"),
    ("Florence Cathedral", "religious"), ("Sagrada Família", "religious"), ("Alhambra", "castle"), ("Park Güell", "wonder-site"),
    ("Mosque–Cathedral of Córdoba", "religious"), ("Belém Tower", "tower"), ("Acropolis of Athens", "ruins"), ("Parthenon", "ruins"),
    ("Meteora", "religious"), ("Brandenburg Gate", "monument"), ("Cologne Cathedral", "religious"), ("Neuschwanstein Castle", "castle"),
    ("Reichstag building", "building"), ("Charles Bridge", "bridge"), ("Prague Castle", "castle"), ("Schönbrunn Palace", "castle"),
    ("Hungarian Parliament Building", "building"), ("Saint Basil's Cathedral", "religious"), ("Moscow Kremlin", "castle"),
    ("Winter Palace", "castle"), ("Atomium", "monument"), ("Manneken Pis", "statue"), ("Kinderdijk", "wonder-site"),
    ("The Little Mermaid (statue)", "statue"), ("Stari Most", "bridge"), ("Dubrovnik", "wonder-site"), ("Hagia Sophia", "religious"),
    ("Sultan Ahmed Mosque", "religious"), ("Ephesus", "ruins"), ("Wieliczka Salt Mine", "wonder-site"), ("Auschwitz concentration camp", "monument"),
    ("Hallgrímskirkja", "religious"), ("Rock of Cashel", "castle"), ("Tallinn Old Town", "wonder-site"), ("Bran Castle", "castle"),
    ("Matterhorn", "wonder-site"),
    # Asia
    ("Forbidden City", "castle"), ("Terracotta Army", "ruins"), ("Potala Palace", "castle"), ("Temple of Heaven", "religious"),
    ("Oriental Pearl Tower", "tower"), ("Mount Fuji", "wonder-site"), ("Fushimi Inari-taisha", "religious"), ("Himeji Castle", "castle"),
    ("Itsukushima Shrine", "religious"), ("Hiroshima Peace Memorial", "monument"), ("Tokyo Skytree", "tower"), ("Gyeongbokgung", "castle"),
    ("Angkor Wat", "religious"), ("Borobudur", "religious"), ("Prambanan", "religious"), ("Shwedagon Pagoda", "religious"), ("Bagan", "wonder-site"),
    ("Wat Arun", "religious"), ("Grand Palace", "castle"), ("Petronas Towers", "tower"), ("Marina Bay Sands", "building"),
    ("Banaue Rice Terraces", "wonder-site"), ("Hạ Long Bay", "wonder-site"), ("Golden Temple", "religious"), ("Red Fort", "castle"),
    ("Qutb Minar", "tower"), ("Gateway of India", "monument"), ("Hampi", "ruins"), ("Ajanta Caves", "religious"), ("Sigiriya", "ruins"),
    ("Boudhanath", "religious"), ("Tiger's Nest", "religious"), ("Registan", "wonder-site"), ("Persepolis", "ruins"),
    ("Naqsh-e Jahan Square", "wonder-site"), ("Burj Khalifa", "tower"), ("Sheikh Zayed Grand Mosque", "religious"), ("Kaaba", "religious"),
    ("Western Wall", "religious"), ("Dome of the Rock", "religious"), ("Baalbek", "ruins"), ("Palmyra", "ruins"), ("Göbekli Tepe", "ruins"),
    ("Cappadocia", "wonder-site"), ("Mohenjo-daro", "ruins"), ("Badshahi Mosque", "religious"), ("Bamiyan Valley", "ruins"),
    ("Taipei 101", "tower"), ("Victoria Harbour", "wonder-site"),
    # Africa
    ("Great Sphinx of Giza", "statue"), ("Abu Simbel", "religious"), ("Karnak", "religious"), ("Valley of the Kings", "ruins"),
    ("Leptis Magna", "ruins"), ("Carthage", "ruins"), ("Hassan II Mosque", "religious"), ("Ait Benhaddou", "wonder-site"),
    ("Great Mosque of Djenné", "religious"), ("Timbuktu", "wonder-site"), ("Rock-Hewn Churches, Lalibela", "religious"),
    ("Aksum", "ruins"), ("Great Zimbabwe", "ruins"), ("Victoria Falls", "wonder-site"), ("Table Mountain", "wonder-site"),
    ("Robben Island", "monument"), ("Mount Kilimanjaro", "wonder-site"), ("Stone Town", "wonder-site"), ("Meroë", "ruins"),
    ("Avenue of the Baobabs", "wonder-site"), ("Goree", "monument"), ("Fasil Ghebbi", "castle"), ("Lamu Old Town", "wonder-site"),
    # North America
    ("Statue of Liberty", "statue"), ("Empire State Building", "tower"), ("Golden Gate Bridge", "bridge"), ("Mount Rushmore", "monument"),
    ("White House", "building"), ("United States Capitol", "building"), ("Lincoln Memorial", "monument"), ("Brooklyn Bridge", "bridge"),
    ("Space Needle", "tower"), ("Gateway Arch", "monument"), ("Hoover Dam", "monument"), ("Alcatraz Island", "monument"),
    ("Hollywood Sign", "monument"), ("Times Square", "wonder-site"), ("Grand Canyon", "wonder-site"), ("Niagara Falls", "wonder-site"),
    ("CN Tower", "tower"), ("Château Frontenac", "building"), ("Teotihuacan", "ruins"), ("Palenque", "ruins"), ("Tulum", "ruins"),
    ("Metropolitan Cathedral, Mexico City", "religious"), ("Tikal", "ruins"), ("Panama Canal", "monument"), ("Old Havana", "wonder-site"),
    ("Citadelle Laferrière", "castle"), ("Mesa Verde National Park", "ruins"), ("Chaco Culture National Historical Park", "ruins"),
    # South America
    ("Sugarloaf Mountain", "wonder-site"), ("Iguazu Falls", "wonder-site"), ("Angel Falls", "wonder-site"), ("Cathedral of Brasília", "religious"),
    ("Ahu Tongariki", "statue"), ("Nazca lines", "ruins"), ("Sacsayhuamán", "ruins"), ("Cusco", "wonder-site"), ("Tiwanaku", "ruins"),
    ("Salar de Uyuni", "wonder-site"), ("Obelisco de Buenos Aires", "monument"), ("Perito Moreno Glacier", "wonder-site"),
    ("Las Lajas Sanctuary", "religious"), ("Ciudad Perdida", "ruins"), ("Galápagos Islands", "wonder-site"), ("Torres del Paine National Park", "wonder-site"),
    ("Caral", "ruins"), ("Teatro Amazonas", "building"),
    # Oceania
    ("Sydney Opera House", "building"), ("Sydney Harbour Bridge", "bridge"), ("Uluru", "wonder-site"), ("Great Barrier Reef", "wonder-site"),
    ("Twelve Apostles (Victoria)", "wonder-site"), ("Milford Sound", "wonder-site"), ("Sky Tower (Auckland)", "tower"), ("Nan Madol", "ruins"),
    ("Hobbiton Movie Set", "wonder-site"), ("Aoraki / Mount Cook", "wonder-site"),
    # Antarctica
    ("Amundsen–Scott South Pole Station", "building"),
]

# natural places in the lists above (they go in the "natural" kind, so a game can leave them out or play them alone;
# Earth mode's 44 wonders are a separate set)
NATURAL = {"Matterhorn", "Giant's Causeway", "Mount Fuji", "Hạ Long Bay", "Victoria Harbour", "Cappadocia", "Victoria Falls",
           "Table Mountain", "Mount Kilimanjaro", "Avenue of the Baobabs", "Grand Canyon", "Niagara Falls", "Sugarloaf Mountain",
           "Iguazu Falls", "Angel Falls", "Salar de Uyuni", "Perito Moreno Glacier", "Galápagos Islands",
           "Torres del Paine National Park", "Uluru", "Great Barrier Reef", "Twelve Apostles (Victoria)", "Milford Sound",
           "Aoraki / Mount Cook"}

# places whose sovereignty is disputed: listed under the country that controls them, with an asterisk and a note on
# the card (decided 2026-12-12: Jerusalem's Old City under Israel*)
JERUSALEM_NOTE = ("Jerusalem's Old City is under Israeli control; its status is disputed and most countries do not "
                  "recognise it as Israeli territory.")
DISPUTED = {"Western Wall": ("ISR", JERUSALEM_NOTE), "Dome of the Rock": ("ISR", JERUSALEM_NOTE),
            "Church of the Holy Sepulchre": ("ISR", JERUSALEM_NOTE)}

# big areas: a tap within this many km of the point counts as spot on (World_features_games.md F7: "scored like the
# big-area battles"), by title; rough radii of the area, 2026-12-12
BIG = {"Great Barrier Reef": 1000, "Great Wall of China": 1200, "Galápagos Islands": 200, "Grand Canyon": 150, "Salar de Uyuni": 60,
       "Hạ Long Bay": 30, "Cappadocia": 40, "Torres del Paine National Park": 40, "Mount Kilimanjaro": 25, "Panama Canal": 40,
       "Banaue Rice Terraces": 20, "Bagan": 15, "Perito Moreno Glacier": 15, "Milford Sound": 10, "The Twelve Apostles (Victoria)": 10,
       "Victoria Harbour": 8}
