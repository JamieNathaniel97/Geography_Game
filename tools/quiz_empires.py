"""Name the empire (Empires_and_wars.md, T5e): other names to accept for the featured empires (data/empires.json), and more states of the time machine's map to ask about.

A name is also accepted without its "Empire", "dynasty", "Kingdom of"... (tools/build_quizzes.py, `core`), and with one typo (js/names.js), so only names that differ more are here.
"""

ALIASES = {
    "akkad": ["Akkad", "Sargon's empire"], "egypt-nk": ["Egypt", "Ancient Egypt", "New Kingdom"], "assyria": ["Assyria", "Assyrian Empire"],
    "achaemenid": ["Persia", "Persian Empire", "Achaemenids", "Achaemenid Persia", "First Persian Empire"], "macedon": ["Macedon", "Macedonia", "Macedonian Empire", "Empire of Alexander the Great"],
    "maurya": ["Mauryan Empire", "Mauryas"], "han": ["China", "Han China", "Han Empire"], "rome": ["Rome", "Romans"], "parthia": ["Parthia", "Parthians", "Persia", "Arsacid Empire"],
    "kushan": ["Kushans"], "sasanian": ["Sassanid Empire", "Sassanian Empire", "Sasanid Empire", "Sasanians", "Sassanids", "Persia", "Persian Empire"], "gupta": ["Guptas"],
    "byzantium": ["Byzantium", "Byzantines", "Eastern Roman Empire", "Eastern Rome"], "umayyad": ["Umayyads", "Ummayad Caliphate", "Omayyad Caliphate"], "abbasid": ["Abbasids"],
    "tang": ["China", "Tang China", "Tang Empire"], "carolingian": ["Carolingians", "Frankish Empire", "Franks", "Charlemagne's empire", "Kingdom of the Franks", "Francia"], "khmer": ["Khmers", "Angkor", "Cambodia"],
    "hre": ["HRE"], "srivijaya": ["Sriwijaya", "Shrivijaya"], "ghana": ["Wagadu", "Ancient Ghana"], "mali": [], "seljuk": ["Seljuks", "Great Seljuk Empire", "Seljuq Empire", "Seljuk Turks"],
    "mongol": ["Mongols", "Mongolia"], "timurid": ["Timurids", "Timur's empire", "Tamerlane's empire"], "ottoman": ["Ottomans", "Turkey", "Turkish Empire"], "songhai": ["Songhay Empire"],
    "aztec": ["Aztecs", "Mexica", "Triple Alliance", "Aztec Triple Alliance"], "inca": ["Incas", "Tawantinsuyu"], "ming": ["China", "Ming China", "Ming Empire"], "qing": ["China", "Qing China", "Qing Empire", "Manchu Empire", "Ch'ing dynasty"],
    "mughal": ["Mughals", "Mogul Empire", "Moghul Empire", "Mughal India"], "safavid": ["Safavids", "Safavid Empire", "Safavid Iran", "Persia", "Iran"], "spain": ["Spain"], "portugal": ["Portugal"], "russia": ["Russia", "Tsarist Russia", "Imperial Russia"],
    "ethiopia": ["Ethiopia", "Abyssinia"], "kongo": ["Kongo Kingdom"], "britain": ["Britain", "Great Britain", "United Kingdom", "UK"], "france": ["France", "French Empire"],
    "japan": ["Japan", "Japanese Empire", "Imperial Japan"], "hittite": ["Hittites", "Hatti"], "babylon": ["Babylon", "Babylonia", "Babylonian Empire", "Old Babylonia"], "neo-babylon": ["Babylon", "Babylonia", "Babylonian Empire", "Chaldean Empire"],
    "kush": ["Nubia", "Kushite Empire", "Cush"], "carthage": ["Carthaginian Empire", "Carthaginians"], "macedonia": ["Macedonia", "Macedon"], "seleucid": ["Seleucids", "Seleukid Empire"], "ptolemaic": ["Egypt", "Ptolemaic Kingdom", "Ptolemaic Empire", "Ptolemies"],
    "xiongnu": ["Hsiung-nu"], "qin": ["China", "Qin China", "Qin Empire", "Ch'in dynasty"], "rashidun": ["Rashidun Empire", "Rightly Guided Caliphate"], "gokturk": ["Gokturks", "Turkic Khaganate", "First Turkic Khaganate", "Göktürk Empire"], "tibet": ["Tibet"],
    "aksum": ["Axum", "Aksumite Empire", "Kingdom of Axum"], "bulgaria-empire": ["Bulgaria", "Bulgars", "First Bulgarian Empire"], "kievan-rus": ["Kievan Rus", "Kiev", "Kyiv", "Rus"], "fatimid": ["Fatimids"], "ayyubid": ["Ayyubids", "Saladin's empire", "Ayyubid Empire"],
    "mamluk": ["Mamluks", "Mamluk Egypt", "Mameluke Sultanate", "Egypt"], "almoravid": ["Almoravids", "Almoravid dynasty"], "almohad": ["Almohads", "Almohad Empire"], "delhi": ["Sultanate of Delhi"], "chola": ["Cholas", "Chola dynasty"],
    "song": ["China", "Song China", "Sung dynasty", "Song Empire"], "liao": ["Khitans", "Khitan Empire", "Liao Empire"], "jin-jurchen": ["Jin", "Jin dynasty", "Jurchen Jin", "Great Jin", "Jurchens"], "yuan": ["China", "Yuan China", "Yuan Empire", "Mongol China"],
    "golden-horde": ["Kipchak Khanate", "Ulus of Jochi"], "ilkhanate": ["Il-Khanate", "Ilkhanids", "Ilkhans"], "chagatai": ["Chagatai Horde"], "serbian-empire": ["Serbia"], "angevin": ["England", "Plantagenet Empire"],
    "north-sea": ["Denmark", "Cnut's empire", "Canute's empire", "Anglo-Scandinavian Empire"], "venice": ["Venetian Republic", "Venetian Empire"], "majapahit": ["Majapahit Empire"], "kanem-bornu": ["Bornu", "Kanem", "Bornu Empire", "Kanem-Bornu Empire"],
    "vijayanagara": ["Vijayanagar", "Vijayanagar Empire"], "ayutthaya": ["Ayutthaya", "Ayudhya", "Siam"], "poland-lithuania": ["Poland", "Polish-Lithuanian Commonwealth", "Commonwealth of Poland and Lithuania", "Polish-Lithuanian Union"],
    "sweden-empire": ["Sweden"], "netherlands-empire": ["Netherlands", "Holland", "Dutch colonial empire"], "maratha": ["Marathas", "Maratha Confederacy"], "durrani": ["Durranis", "Afghanistan", "Afghan Empire"], "sikh": ["Sikhs", "Punjab"],
    "ashanti": ["Ashanti Empire", "Ashanti", "Asante"], "oyo": ["Oyo"], "sokoto": ["Sokoto Empire", "Fulani Empire"], "zulu": ["Zululand", "Zulus", "Zulu Empire"], "joseon": ["Korea", "Joseon Korea", "Choson", "Yi dynasty"],
    "german-empire": ["Germany", "German Empire", "Imperial Germany"], "italy-empire": ["Italy", "Italian Empire"], "belgium-empire": ["Belgium", "Belgian Empire", "Belgian Congo"], "gran-colombia": ["Colombia", "Great Colombia"], "brazil-empire": ["Brazil", "Brazilian Empire"],
    "nazi-germany": ["Germany", "Third Reich", "German Reich"], "maya": ["Maya", "Mayans", "Mayan city-states", "Maya civilisation", "Maya civilization"], "toltec": ["Toltec Empire", "Toltec"], "haudenosaunee": ["Iroquois", "Iroquois Confederacy", "Haudenosaunee"],
    "napoleon": ["France", "French Empire", "First French Empire", "Napoleonic Empire", "Napoleonic France"], "austria-hungary": ["Austro-Hungarian Empire", "Austria-Hungary", "Austrian Empire", "Habsburg Empire"], "soviet": ["USSR", "Russia", "Soviet Russia", "Union of Soviet Socialist Republics"],
}
# (not asked: too like another of the list on the map, or drawn there as something much larger or smaller than itself)
SKIP = {"macedonia", "italy-empire", "angevin", "france"}

YEAR = {"ethiopia": 1900}  # (its year on the map, where the one of its largest land isn't there)

# more to ask about: (its name in the question, the map's own name, the year, [other names], a line for after). Lines checked against each state's Wikipedia article, 31 December 2026.
MORE = [
    ("Median Kingdom", "Median Kingdom", -600, ["Medes", "Median Empire", "Media"], "The Medes, an Iranian people, helped to destroy Assyria; Cyrus of Persia took their kingdom about 550 BC."),
    ("Scythia", "Scythia", -500, ["Scythians", "Scythian Kingdom"], "Nomad horsemen of the steppe north of the Black Sea."),
    ("Nanda Empire", "Nanda Empire", -326, ["Nandas", "Magadha"], "It ruled the Ganges plain from Pataliputra until Chandragupta Maurya overthrew it."),
    ("Greco-Bactrian Kingdom", "Greco-Bactrian Kingdom", -180, ["Bactria", "Greek Bactria", "Greco-Bactria"], "A Greek kingdom in Central Asia; its governor broke away from the Seleucids about 250 BC."),
    ("Hunnic Empire", "Hunnic Empire", 450, ["Huns", "Attila's empire"], "At its strongest under Attila; it broke up soon after he died in 453."),
    ("Hephthalites", "Hephthalites", 500, ["White Huns", "Hephthalite Empire", "Hephthalite"], "Nomads who ruled Central Asia and fought Persia, whose king Peroz they killed in 484."),
    ("Visigothic Kingdom", "Visigothic Kingdom", 490, ["Visigoths", "Kingdom of Toulouse"], "Goths who settled in Gaul and then ruled Spain, until the Umayyad conquest of 711."),
    ("Ostrogothic Kingdom", "Ostrogothic Kingdom", 520, ["Ostrogoths", "Kingdom of the Ostrogoths"], "Theodoric the Great ruled it from Ravenna; Justinian's armies destroyed it by 553."),
    ("Avar Khaganate", "Avar Khaganate", 600, ["Avars", "Avar Empire"], "Nomads who ruled the Danube plain until Charlemagne's armies broke them in the 790s."),
    ("Sui dynasty", "Sui Dynasty", 610, ["China", "Sui China"], "It reunited China in 589 and built the Grand Canal."),
    ("Khazar Khaganate", "Khazaria", 760, ["Khazars", "Khazaria", "Khazar Empire"], "Traders between the Black Sea and the Caspian; its rulers are said to have taken up Judaism."),
    ("Uyghur Khaganate", "Uyghur Khaganate", 800, ["Uighur Khaganate", "Uyghurs", "Uighurs", "Uyghur Empire"], "It ruled the Mongolian steppe from 744 to 840."),
    ("Caliphate of Córdoba", "Caliphate of Córdoba", 990, ["Cordoba", "Umayyad Spain", "Al-Andalus", "Andalusia"], "Muslim Spain at its height; it broke into small kingdoms in 1031."),
    ("Samanid Empire", "Samanid Empire", 930, ["Samanids", "Samanid dynasty"], "A Persian dynasty that ruled from Bukhara."),
    ("Pala Empire", "Pala Empire", 825, ["Palas"], "Buddhist kings of Bengal and Bihar."),
    ("Rashtrakuta Empire", "Rashtrakuta Dynasty", 850, ["Rashtrakutas", "Rashtrakuta dynasty"], "Kings of the Deccan; the Kailasa temple at Ellora was cut from the rock for them."),
    ("Ghaznavid Empire", "Ghaznavid Empire", 1028, ["Ghaznavids", "Ghazni", "Ghaznavid dynasty"], "Mahmud of Ghazni raided India from it again and again."),
    ("Kara-Khitai", "Kara-Khitans", 1150, ["Qara Khitai", "Western Liao", "Kara Khitans", "Karakhitai"], "Founded by Khitans who fled west when the Jurchen took northern China."),
    ("Khwarazmian Empire", "Khwarezmid Empire", 1216, ["Khwarezmian Empire", "Khwarezm", "Khwarazm", "Khwarezmid Empire", "Khorezm"], "Genghis Khan destroyed it from 1219, after its shah had his envoys killed."),
    ("Novgorod Republic", "Novgorod Republic", 1400, ["Novgorod"], "A merchant republic in the north of Russia; Moscow took it in 1478."),
    ("Grand Duchy of Lithuania", "Grand Duchy of Lithuania", 1375, ["Lithuania"], "Then one of the largest states in Europe, and its last pagan one, until 1387."),
    ("Kalmar Union", "Kalmar Union", 1450, ["Denmark", "Union of Kalmar"], "Denmark, Norway and Sweden under one crown, from 1397 to 1523."),
    ("Toungoo Empire", "Toungoo Dynasty", 1579, ["Toungoo dynasty", "Taungoo dynasty", "Taungoo Empire", "Burma"], "Under Bayinnaung it was probably the largest empire in Southeast Asia's history."),
    ("Saadi Sultanate", "Saadi Sultanate", 1595, ["Saadi dynasty", "Saadians", "Morocco"], "Morocco's sultans, who sent an army across the Sahara to take Timbuktu in 1591."),
    ("Dzungar Khanate", "Dzungar Khanate", 1700, ["Dzungars", "Zunghar Khanate", "Dzungaria"], "The last great nomad empire; Qing China destroyed it in the 1750s."),
    ("Afsharid Iran", "Afsharid Iran", 1744, ["Persia", "Iran", "Afsharid dynasty", "Afsharid Empire", "Nader Shah's empire"], "Nader Shah's empire: he sacked Delhi in 1739 and was murdered in 1747."),
    ("Konbaung Burma", "Konbaung Dynasty", 1800, ["Burma", "Konbaung dynasty", "Myanmar", "Konbaung"], "Burma's last kings; Britain took it in three wars, the last in 1885."),
    ("Qajar Iran", "Qajar Dynasty", 1850, ["Persia", "Iran", "Qajar dynasty", "Qajar Empire"], "Its shahs lost the Caucasus to Russia and ruled until 1925."),
    ("Muhammad Ali's Egypt", "Muhammad Ali Dynasty", 1840, ["Egypt", "Muhammad Ali dynasty"], "An Ottoman governor who made Egypt his own and took Sudan and Syria."),
    ("Peru–Bolivian Confederation", "Peru-Bolivian Confederation", 1838, ["Peru-Bolivia", "Peru and Bolivia"], "It lasted three years, until Chile's army ended it in 1839."),
    ("First Mexican Empire", "First Mexican Empire", 1822, ["Mexico", "Mexican Empire"], "Agustín de Iturbide was its only emperor, for under a year."),
    ("Confederate States of America", "Confederate States of America", 1861, ["Confederacy", "Confederate States", "the South", "CSA"], "Eleven slave states that left the United States and lost the Civil War."),
    ("Mahdist State", "Mahdist State", 1890, ["Mahdists", "Sudan", "Mahdiyya"], "The Mahdi's followers took Khartoum in 1885; an Anglo-Egyptian army beat them at Omdurman in 1898."),
    ("Siam", "Rattanakosin Kingdom", 1885, ["Thailand", "Rattanakosin Kingdom", "Kingdom of Siam"], "Between British Burma and French Indochina, it was never a colony."),
    ("Denmark–Norway", "Denmark-Norway", 1700, ["Denmark", "Denmark and Norway"], "Two kingdoms under one king until 1814, with Iceland and Greenland."),
]
