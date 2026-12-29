"""A few words for each moment of each story, shown beside the year while its caption is folded away (js/timelines.js), so
the map can be seen whole: what changed, in at most about 45 characters. One line a moment, in the order of the story's STOPS;
tools/build_timelines.py stops if a story's count doesn't match."""

_T = {
    "britishempire": """
England claims Newfoundland
Jamestown, the first lasting colony
Sugar, tobacco and slavery
Canada won from France
The East India Company takes Bengal
The United States breaks away
Convicts sent to Australia
Britain rules the seas
Slavery abolished
Rebellion in India; the Raj begins
The Scramble for Africa
The largest empire in history
The dominions make their own laws
South Africa too
Australia and New Zealand
India and Pakistan independent
Suez, and Ghana's independence
Most of Africa is free
Independence in the Caribbean
Hong Kong returned to China
""",
    "spanishempire": """
Columbus reaches the Americas
Spain and Portugal divide the world
The Aztec Empire destroyed
Silver at Potosí
The Philippines colonised
Portugal joined to Spain
Epidemics empty the Americas
The empire at its largest
Spanish America rises up
Most of the Americas independent
Cuba and Puerto Rico lost
The Philippines and Guam lost
Only land in Africa left
Spain leaves the Sahara
""",
    "mughalempire": """
Babur wins at Panipat
Driven out by Sher Shah Suri
Akbar, emperor at 13
Akbar conquers the north
Akbar's tolerance
The Taj Mahal
Near its largest under Aurangzeb
Aurangzeb dies; governors break away
Nadir Shah sacks Delhi
The Marathas take over
The British take Delhi
The rebellion of 1857
The last emperor sent away
""",
    "achaemenid": """
Cyrus beats the Medes
Lydia conquered
Babylon taken
Cambyses conquers Egypt
Darius organises the empire
Beaten at Marathon
Xerxes invades Greece
Egypt breaks away
Egypt won back
Alexander invades
The empire falls
""",
    "hanempire": """
Liu Bang founds the Han
Emperor Wu's conquests
Along the Silk Road
A census: 57.7 million people
Wang Mang takes the throne
The Han restored
The west again; paper
The Yellow Turban rebellion
Cao Cao stopped at Red Cliffs
The Three Kingdoms
""",
    "tangempire": """
The Tang take over
Emperor Taizong
The Eastern Turks beaten
Far into Central Asia
Goguryeo conquered
Wu Zetian, emperor
A golden age
Beaten at Talas
An Lushan's rebellion
Huang Chao takes Chang'an
The Tang fall
""",
    "mingempire": """
The Mongols driven out
Zheng He's fleets
Beijing, the new capital
The emperor captured at Tumu
The Great Wall
Silver for silk
War in Korea
The Manchus rise
Rebels take Beijing
The Qing take over
The last Ming prince
""",
    "umayyad": """
Muawiya rules from Damascus
Husayn killed at Karbala
The Dome of the Rock
Into Spain and Sindh
Constantinople holds out
At its largest
Beaten at Tours
The Berbers rebel
The Abbasids take over
A prince escapes to Spain
""",
    "abbasid": """
The Abbasids take power
Tang China beaten at Talas
Baghdad founded
Harun al-Rashid
A centre of learning
Soldiers kill caliphs
A rival caliphate
The Buyids take Baghdad
The Seljuks take over
A small state again
The Mongols destroy Baghdad
""",
    "byzantium": """
The east on its own
Justinian wins back the west
At its largest; plague
War with Persia
Syria and Egypt lost
Constantinople holds out
Strong again under Basil II
Beaten at Manzikert
The First Crusade
Crusaders sack Constantinople
Constantinople won back
Surrounded by the Ottomans
Constantinople falls
""",
    "holyromanempire": """
Otto I crowned emperor
Canossa: emperor against pope
Barbarossa beaten at Legnano
No accepted king
Seven electors
Luther at Worms
The Thirty Years' War
The Peace of Westphalia
Austria against Prussia
The west bank lost to France
The empire ends
""",
    "carolingian": """
Charles Martel wins at Tours
Pepin becomes king
Italy conquered
War on the Saxons
Charlemagne crowned emperor
Charlemagne dies
Divided in three at Verdun
One empire again; Vikings
The empire breaks up
""",
    "ghanaempire": """
The land of gold
Gold for salt
The Almoravids take a trading town
A king dressed in gold
Conquered, or not?
The Sosso take over
Part of Mali
""",
    "maliempire": """
Sundiata founds Mali
Gold and salt
Mansa Musa's gold
Timbuktu, a centre of learning
Ibn Battuta's visit
On a map in Majorca
Timbuktu lost
Songhai rises
The capital looted
Defeat at Djenné
The empire breaks up
""",
    "songhaiempire": """
Sunni Ali, king at Gao
Timbuktu taken
Djenné falls
Askia Muhammad takes the throne
A pilgrimage to Mecca
Schools, books and trade
At its height
Moroccan guns win at Tondibi
The empire falls apart
""",
    "mauryaempire": """
Chandragupta takes power
Land for 500 elephants
Far to the south
Ashoka conquers Kalinga
Messages on rocks and pillars
Buddhism spreads
The empire shrinks
The last Maurya king killed
""",
    "guptaempire": """
A new power on the Ganges
Samudragupta's conquests
The time of Kalidasa
To the west coast
The Hunas driven back
Aryabhata: the Earth spins
The north-west lost
The end; numbers that last
""",
    "kushanempire": """
The Kushans unite the Yuezhi
Into northern India
King Kanishka
Buddhism reaches China
An art of many styles
The west lost to Persia
A small kingdom
The Kushans gone
""",
    "parthianempire": """
Arsaces takes Parthia
Persia and Babylonia
On the Silk Road
The Romans crushed at Carrhae
Through Syria to Jerusalem
Peace with Augustus
Trajan takes Ctesiphon
Ctesiphon looted; plague
The Sasanians take over
""",
    "sasanianempire": """
Ardashir takes over
A Roman emperor captured
Julian killed
Beaten by the Hephthalites
Khosrow I, the reformer
Yemen taken
Jerusalem and Egypt taken
All given back
Beaten by the Arabs
The last king murdered
""",
    "seljukempire": """
Victory at Dandanaqan
Tughril, sultan in Baghdad
Victory at Manzikert
At its largest
Divided; Jerusalem lost
Beaten at Qatwan
Sanjar captured
The end in Persia
""",
    "timuridempire": """
Timur takes power
Isfahan destroyed
Delhi looted
Victory at Ankara
Timur dies
Herat, and an observatory
Ulugh Beg killed
Herat's poets and painters
The Uzbeks take over
Babur founds a new empire
""",
    "safavidempire": """
Ismail, shah at 14
All of Persia, made Shia
Beaten at Chaldiran
Peace with the Ottomans
Abbas I gives up land
Isfahan, the new capital
Hormuz and Baghdad taken
A border that lasts
Isfahan starved out
Nader takes the throne
""",
    "khmerempire": """
Jayavarman II, king of kings
Angkor and its reservoirs
To the west
Angkor Wat
Jayavarman VII
A giant city
A visitor from China
Thai kingdoms rise
Angkor falls
""",
    "srivijaya": """
A monk's stop on the way
Ruling the Strait of Malacca
Borobudur
Rich from trade
The Cholas raid its ports
Power moves to Jambi
The end at Palembang
""",
    "portugueseempire": """
Ceuta taken
Round Africa to India
Goa and Malacca
Brazil
Japan and Macau
Under Spain's king; sugar
The Dutch attack
Gold in Brazil
The court sails to Rio
Brazil independent
Conquest inland in Africa
Goa lost; wars in Africa
Africa free
Macau handed over
""",
    "frenchempire": """
Québec founded
Claims, and Saint-Domingue
Canada lost
Trading posts left in India
Haiti free
Algeria invaded
French Indochina
Across West Africa
At its largest
Defeat at Dien Bien Phu
The Year of Africa
Algeria independent
Djibouti independent
""",
    "japaneseempire": """
The emperor back in power
Hokkaidō and Okinawa
Taiwan taken
Russia beaten
Korea annexed
Manchukuo, a puppet state
War on China
At its largest; Midway
Suffering under its rule
The atomic bombs
Japan surrenders
The empire ends
""",
    "ethiopianempire": """
A new dynasty
Amda Seyon's conquests
Adal's great invasion
Ahmad defeated
Gondar, the new capital
The Era of the Princes
Tewodros II at Magdala
Victory at Adwa
The borders fixed
Italy invades
Haile Selassie returns
Eritrea annexed
The last emperor removed
""",
    "kongoempire": """
Kongo begins
The Portuguese arrive
A Christian king
Afonso protests to Portugal
The Jaga, and Luanda
Defeat at Mbwila
Civil wars
Kimpa Vita is burnt
Divided by Europe
The last king loses his title
""",
    "beninempire": """
A city in the rainforest
Ewuare the Great
Trade with Portugal
The Benin Bronzes
At its height
Civil war and slave trade
A British party is attacked
The British take the city
A new oba
Some bronzes come home
""",
    "akkadianempire": """
Sargon becomes king
He rules all of Sumer
Up the Euphrates
Enheduanna, the first known author
Naram-Sin: at its largest
Break-up and drought
The Gutians take over
Ur rises
""",
    "newkingdomegypt": """
The Hyksos rule the north
Ahmose joins Egypt together
Hatshepsut, and the ships to Punt
Thutmose III: at its largest
Akhenaten and the Aten
Ramesses II at Kadesh
Peace with the Hittites
The Sea Peoples
The first strike on record
Egypt splits in two
""",
    "assyrianempire": """
A small kingdom on the Tigris
A new capital, Kalhu
A full-time army
Damascus and Babylon fall
The end of Israel
Sennacherib in Judah
Egypt conquered: at its largest
A library in Nineveh
Nineveh is destroyed
The end, at Harran
""",
    "comancheria": """
Horses, and a move south
They drive out the Apache
Peace with New Mexico
Raids into Mexico
The Council House Fight
Smallpox and cholera
A treaty and a reservation
Palo Duro Canyon
The last bands surrender
The Comanche Nation today
""",
    "scramble": """
Africa rules itself, mostly
Tunisia and Egypt taken
The Berlin Conference
Borders drawn from far away
Ethiopia beats Italy at Adwa
A race that meets at Fashoda
The Boer War
Genocide in South West Africa
The horror of Leopold's Congo
Libya and Morocco
Only two independent countries
""",
    "decolonisation": """
Empires at the end of the war
India and Pakistan
Indonesia, Burma, the Philippines
Indochina, and Bandung
Ghana leads the way
The Year of Africa
Algeria
Britain's African colonies
Islands in the Pacific
Britain leaves the Persian Gulf
Islands in the Caribbean
Portugal's colonies in Africa
Indonesia invades East Timor
Zimbabwe
Namibia
Hong Kong, Macau, and what's left
""",
    "exploration": """
Zheng He sails west
Seven voyages, as far as Africa
Dias rounds Africa
Columbus reaches the Americas
Cabot reaches Newfoundland
Da Gama reaches India
Magellan finds a strait
Across the Pacific
Round the world
Tasman in New Zealand
Cook maps the South Pacific
Cook in the far south
Cook in the north
One map, at a cost
""",
    "endofussr": """
Communist rule in 1989
Two million people hold hands
The Berlin Wall opens
Romania's revolution
Lithuania goes, Germany unites
Slovenia and Croatia leave
A coup fails in Moscow
The end of the Soviet Union
War in Bosnia
Czechoslovakia splits in peace
Srebrenica and Dayton
War in Kosovo
Montenegro and Kosovo
""",
    "coldwar": """
Two sides after the war
The Berlin airlift
NATO
China and Korea
The Warsaw Pact
The Berlin Wall
Neither side
Thirteen days in Cuba
Tanks in Prague
Vietnam
Afghanistan
The wall opens
The end of the Cold War
""",
    "spreadofislam": """
From Mecca to Medina
Arabia united
Syria, Egypt and Iraq
The end of old Persia
From Spain to the Indus
Talas, far to the east
Slowly, most people convert
Mansa Musa goes to Mecca
Across the Indian Ocean
""",
    "christianitybuddhism": """
The Buddha
Ashoka spreads Buddhism
The first Christians
Buddhism reaches China
Rome accepts Christianity
Christians far from Rome
Buddhism reaches Japan
Tibet and Java
Kyiv and the Norse
Changes where they began
To the Americas
The Philippines and Mongolia
Today
""",
    "blackdeath": """
By the Black Sea
Ships bring it to Europe
Italy, France, Egypt
England
Blamed for the plague
Germany and the north
Moscow, and 50 million dead
After the plague
""",
    "silkroads": """
The incense road
Zhang Qian goes west
Silk to Rome
Ships on the monsoon
The secret of silk
Sogdians and sailors
Mongol peace, Marco Polo
Ibn Battuta, and the plague
A new way by sea
""",
    "slavetrade": """
The first ships
Sugar in Brazil
Sugar in the Caribbean
The Middle Passage
The Zong
Haiti wins its freedom
Britain and the USA ban the trade
Against the law, but going on
12.5 million people
Slavery ends at last
""",
    "americas": """
Kings across the ocean
The United States
Haiti
Uprisings from Mexico to Argentina
San Martín frees Chile
Bolívar frees Colombia
1821: Mexico to Peru
Brazil has an emperor
Ayacucho, and Bolivia
New countries, old wrongs
Cuba, Spain and the USA
Cuba is independent
""",
    "westernrome": """
The Goths at the Danube
A Roman army destroyed
One empire becomes two
Across the Rhine
The sack of Rome
To Gaul and to Africa
Carthage is lost
Attila the Hun
Rome is robbed again
The last emperor in the west
""",
    "vikings": """
Lindisfarne
Dublin and Paris
Into the Mediterranean
East along the rivers
Iceland
The Danelaw
Kyiv and Constantinople
Normandy
The Danelaw won back
Greenland
North America
Cnut's three kingdoms
1066
""",
    "crusades": """
The pope's call
Murder in the Rhineland
The long march to Antioch
Jerusalem taken
The Second Crusade sets out
Beaten at Damascus
Saladin takes Jerusalem
The Third Crusade; Cyprus taken
Richard and Saladin
Constantinople looted
Jerusalem by treaty
Louis IX sails to Egypt
A king taken prisoner
The fall of Acre
""",
    "europe1919": """
Empires in 1914
The war ends
The Treaty of Versailles
Austria-Hungary is gone
Trianon
The Ottomans' Arab lands
Freedom from Russia
Turkey's new treaty
A new map, and new anger
""",
    "partitionofindia": """
Britain will leave
A plan, and ten weeks
Two new countries
A border through homes
A terrible autumn
Kashmir at war
Gandhi is killed
Hyderabad, and a ceasefire
Bangladesh
""",
    "polynesia": """
From Taiwan
To New Guinea
The Lapita people
A long pause
East again
Hawaii and Rapa Nui
New Zealand, the last big land
Sweet potatoes, and the Chathams
Hōkūleʻa shows how
""",
    "bantu": """
The homeland
Into the rainforest
Angola and the Great Lakes
Millet, cattle and iron
South Africa
Swahili towns, Great Zimbabwe
350 million speakers
""",
    "europeanunion": """
Coal, steel and peace
The Treaty of Rome
Britain, Ireland and Denmark
Greece
Greenland leaves
Spain and Portugal
The European Union
Borders without passports
The euro
Ten at once
28 members
Brexit
27 members
""",
    "nato": """
Twelve countries
Greece and Turkey
Two alliances
Spain
The Warsaw Pact ends
Three from the other side
11 September
Seven more
The Balkans
Finland and Sweden
""",
    "iberia": """
The Visigoths' kingdom
Tariq crosses from Morocco
Al-Andalus
Covadonga and Asturias
Córdoba's own state
The Franks take Barcelona
The caliphate of Córdoba
Many small kingdoms
Castile takes Toledo
The Almohads, and Lisbon
Las Navas de Tolosa
Only Granada is left
The last war
Granada surrenders
""",
    "napoleon": """
Napoleon takes power
Peace, and slavery again
Emperor
Trafalgar
He beats Austria and Prussia
Peace with Russia at Tilsit
War in Spain
The empire at its largest
To Moscow
The retreat
Leipzig
Paris falls; Elba
Waterloo
The new map of Vienna
""",
    "womensvote": """
New Zealand is first
Australia
Finland and Norway
Russia, Germany and Britain
The United States
Turkey, Brazil, Sri Lanka
France, Italy and eastern Europe
Japan
India
New countries of Africa and Asia
Switzerland
South Africa
Kuwait and Saudi Arabia
Today
""",
    "independencedays": """
The United States
Haiti
Latin America
Belgium and Greece
Canada
Serbia and Romania
After the First World War
India, Korea, Indonesia
The Year of Africa
Angola and Mozambique
The Soviet Union ends
Namibia, Eritrea, East Timor
South Sudan and Kosovo
Every country's year
""",
    "hittiteempire": """
Hattusa becomes the capital
The raid on Babylon
Rivals: Mitanni and Egypt
Suppiluliuma takes Syria
The battle of Kadesh
Peace with Egypt
Assyria grows
Hattusa is burnt
Small kingdoms live on
""",
    "babylonempire": """
Hammurabi becomes king
He takes the south
He turns on Mari
The laws of Hammurabi
The empire shrinks
The Hittites sack Babylon
The Kassite kings
""",
    "neobabylonempire": """
Babylon rebels
Nineveh is destroyed
Nebuchadnezzar wins Syria
Jerusalem is burnt
Babylon rebuilt
A king in the desert
Cyrus takes Babylon
""",
    "kushempire": """
Kings rise at Napata
Piye conquers Egypt
Taharqa's temples
Assyria drives them out
The move to Meroë
The pyramids of Meroë
A queen fights Rome
Aksum takes Meroë
""",
    "carthageempire": """
Founded from Tyre
A sea of traders
War with Rome over Sicily
A new empire in Spain
Hannibal crosses the Alps
Cannae
Beaten at Zama
Carthage is destroyed
""",
    "macedonkingdom": """
Philip becomes king
Long pikes and gold
Philip rules Greece
Philip is murdered
Alexander's empire
The Antigonid kings
Rome beats Macedon
The last king
A Roman province
""",
    "seleucidempire": """
Seleucus takes Babylon
An empire for elephants
Almost all of Asia
The east breaks away
Antiochus the Great
Rome beats Antiochus
The Maccabees rebel
Parthia takes Babylonia
Rome takes Syria
""",
    "ptolemaickingdom": """
Ptolemy takes Egypt
Alexandria's library
At its strongest
The Rosetta Stone
Rome steps in
Cleopatra
Actium
Egypt falls to Rome
""",
    "xiongnuempire": """
Modu takes over
China's emperor is trapped
Masters of the steppe
China strikes back
Huhanye bows to China
North and south
The north is beaten
""",
    "qinempire": """
Shang Yang's harsh laws
Rich land in Sichuan
The slaughter at Changping
The First Emperor
One script, one coin, one wall
The Terracotta Army
Qin falls to rebels
""",
    "rashiduncaliphate": """
The first caliph
Victory at the Yarmouk
Persia loses its capital
Egypt is taken
The end of old Persia
Uthman is killed
War among Muslims
The Umayyads take over
""",
    "gokturkkhaganate": """
Blacksmiths rebel
West to Central Asia
Envoys to Constantinople
East and west
China beats the east
China beats the west
Free again
The Orkhon stones
The Uyghurs take over
""",
    "tibetanempire": """
One king for Tibet
Lhasa becomes the capital
Fighting for the Silk Roads
Tibetans in China's capital
Tibet's first monastery
Peace, carved in stone
The empire falls apart
""",
    "aksumkingdom": """
A port on the Red Sea
One of four great powers
King Ezana's new religion
The great stones
Both sides of the sea
Persia takes Yemen
A home for refugees
Trade moves away
The end of Aksum
""",
    "bulgarianempire": """
A state on the Danube
Krum kills an emperor
A new faith and alphabet
Simeon, the first tsar
The blinded army
Under Byzantium
Two brothers rebel
The second empire's best years
A divided land
The Ottomans take Bulgaria
""",
    "kievanrus": """
Rurik comes to Novgorod
Oleg takes Kyiv
The Khazars are beaten
Kyiv is baptised
Yaroslav the Wise
A dozen rival princes
The Mongols destroy Kyiv
""",
    "fatimidcaliphate": """
A rival caliph
Cairo is founded
Rich and learned Cairo
The church in Jerusalem
Seven years of famine
Crusaders take Jerusalem
Child caliphs
Saladin ends it
""",
    "ayyubidsultanate": """
Saladin takes Egypt
Egypt and Syria together
Jerusalem is taken
Peace with Richard
Jerusalem given away
The Mamluks take over
The Mongols in Syria
""",
    "mamluksultanate": """
Slave soldiers take power
The Mongols are stopped
Baybars takes Antioch
The crusaders are gone
The spice trade
The Black Death
Timur in Syria
Portugal takes the trade
The Ottomans take Egypt
""",
    "almoravidempire": """
Herders and a preacher
Marrakesh is founded
Called to Spain
From Sahara to Spain
A rival in the mountains
The Almohads take over
""",
    "almohadcaliphate": """
A preacher in the mountains
Marrakesh is taken
All of the Maghreb
Averroes and the Giralda
Beaten in Spain
Córdoba and Seville are lost
The Marinids take over
""",
    "delhisultanate": """
A slave becomes sultan
Razia, a woman on the throne
The Mongols are kept out
Raids on the south
A new capital that failed
The south breaks away
Timur sacks Delhi
The Lodi sultans
Babur wins at Panipat
""",
    "cholaempire": """
A town by the Kaveri
Madurai is taken
A war fleet
The Great Temple
A raid across the ocean
Merchants and bronzes
The Pandyas strike back
The last Chola king
""",
    "songdynasty": """
A general becomes emperor
China together again
Peace, for a price
Printing, money, gunpowder
The north is lost
Forty years against the Mongols
The last boy emperor
""",
    "liaodynasty": """
Abaoji unites the Khitans
Balhae is conquered
The land around Beijing
Two ways to rule
Peace with the Song
The Jurchens rebel
The last emperor is caught
A new start in the west
""",
    "jindynasty": """
The Jurchens rebel
The Liao are beaten
They turn on China
Beijing becomes the capital
Genghis Khan burns Beijing
The end of the Jin
""",
    "yuandynasty": """
Kublai founds a dynasty
All of China conquered
Japan holds out
Marco Polo in China
Who comes first
The Red Turbans
The Ming drive them out
""",
    "goldenhorde": """
Batu settles by the Volga
War with their cousins
Öz Beg and Islam
Plague and murder
Moscow fights back
Timur burns Sarai
The Horde breaks up
The stand on the Ugra
Crimea ends the Horde
""",
    "ilkhanate": """
Hulegu comes west
Baghdad is destroyed
Stopped at Ain Jalut
Stargazers at Maragheh
Ghazan becomes a Muslim
The dome of Soltaniyeh
No heir
""",
    "chagataikhanate": """
Chagatai's share
War between cousins
West and east
Timur takes the west
Moghulistan
Khans of the oases
The last towns fall
""",
    "serbianempire": """
Dušan takes the throne
Emperor of Serbs and Greeks
Dušan's Code
The empire falls apart
The Battle of Kosovo
Fifty more years
The Ottomans take Serbia
""",
    "angevinempire": """
One man, many lands
Becket, and Ireland
Richard the Lionheart
Normandy is lost
Bouvines and Magna Carta
""",
    "northseaempire": """
Sweyn takes England
Cnut, king of England
Three kingdoms, one king
The king and the tide
The empire splits
Two years more
The end at a feast
""",
    "venetianrepublic": """
A city in the water
The coast of Dalmatia
The Fourth Crusade
Genoa is beaten
Venice at its height
Cyprus lost, Lepanto won
Crete is lost
Napoleon ends the republic
""",
    "majapahitempire": """
A trick on the Mongols
Gajah Mada's oath
A poem about an empire
War between princes
The ports become Muslim
Demak takes over
""",
    "kanembornu": """
A kingdom by Lake Chad
Kanem becomes Muslim
A new start in the west
A walled capital
Idris Alooma's muskets
Saved by a scholar
Rabih the warlord
Europe shares it out
""",
    "greatzimbabwe": """
Houses of stone
Walls without mortar
A new kingdom in the north
Gold on the Zambezi
Portugal picks the king
The Portuguese driven out
A country named after ruins
""",
    "vijayanagaraempire": """
Two brothers
The far south is won
A city like no other
Krishnadevaraya
The city is destroyed
The last kings
""",
    "ayutthayakingdom": """
A city on an island
Sukhothai has to obey
Angkor is sacked
Under Burma
The duel on elephants
Envoys to the Sun King
Burma burns Ayutthaya
Taksin starts again
""",
    "polandlithuania": """
A royal wedding
Beating the knights
One state, elected kings
A country of many peoples
The Deluge
Sobieski saves Vienna
The first slices
A constitution, crushed
Off the map
""",
    "swedishempire": """
A king aged 16
Into Germany
A colony in America
Ports in Germany
An army on the ice
Three against one
Poltava
Russia takes its place
""",
    "dutchempire": """
A company for spices
Nutmeg and killing in Banda
Sugar and slavery in Brazil
The only Europeans in Japan
New York for Suriname
The company goes bankrupt
What Britain kept
Forced to grow coffee
The long war in Aceh
Japan takes the islands
Indonesia wins its freedom
Six islands are left
""",
    "marathaempire": """
Shivaji is crowned
A Mughal emperor worn out
At the gates of Delhi
As far as the Indus
Disaster at Panipat
Masters of the emperor
Britain wins at Assaye
The last Peshwa
""",
    "durraniempire": """
A new king at Kandahar
Delhi is robbed
Victory at Panipat
Too many sons
The Punjab is lost
Brothers at war
A new family in Kabul
""",
    "sikhempire": """
A maharaja aged 18
The Golden Temple
Kashmir is taken
Peshawar
The death of Ranjit Singh
Kashmir is sold
A boy signs it all away
""",
    "asanteempire": """
The Golden Stool
Gold and good roads
Gold, guns and slaves
Five wars with Britain
Kumasi is burnt
Yaa Asantewaa's war
They never got the stool
""",
    "oyoempire": """
A prince of Ife
Beaten by horsemen
An empire on horseback
Dahomey has to pay
The council that could end a king
Ilorin rebels
The city is abandoned
""",
    "sokotocaliphate": """
A teacher against the kings
The Hausa kingdoms fall
Nana Asma'u, poet and teacher
More than 30 emirates
A million slaves
Britain takes Sokoto
""",
    "zulukingdom": """
Shaka's short spears
One kingdom
Shaka is killed
Blood River
Isandlwana
Under Britain
""",
    "joseonkingdom": """
General Yi takes the throne
King Sejong's alphabet
Admiral Yi saves Korea
The hermit kingdom
Scholars and slaves
Japan opens the ports
An empire, for 13 years
Japan takes Korea
""",
    "hawaiiankingdom": """
Kamehameha's cannon
One king for all the islands
Missionaries, and disease
Taken, and given back
A constitution at gunpoint
The queen is overthrown
The United States takes over
Pearl Harbor is attacked
Hawaii becomes the 50th state
""",
    "germanempire": """
A king crowns himself
Frederick takes Silesia
Poland is shared out
Napoleon takes half
Land on the Rhine
Austria beaten in seven weeks
An emperor at Versailles
Colonies in Africa
Genocide of the Herero and Nama
Into the First World War
The emperor flees
""",
    "italianempire": """
One small port
A treaty in two languages
Ethiopia wins at Adwa
The first bombs from planes
Camps in the desert
Poison gas in Ethiopia
Into the war with Hitler
The empire is lost
Ten more years in Somalia
Somalia is free
""",
    "belgianempire": """
A colony for one man
Rubber and terror
The king has to give it up
Rwanda and Burundi
Uranium for the first bombs
Lumumba
A king's regrets
""",
    "grancolombia": """
Over the icy Andes
Victory at Carabobo
A battle on a volcano
A country named after him
The liberator as dictator
Bolívar dies
One flag, three countries
""",
    "brazilempire": """
A king comes to Rio
A prince declares freedom
An emperor aged five
Coffee and slavery
War with Paraguay
Slavery ends at last
The emperor is sent away
""",
    "nazigermany": """
The end of democracy
Laws against Jewish people
Synagogues burn
The invasion of Poland
France falls
Murder in the east
The Holocaust
Stalingrad
D-Day
Defeat, and a trial
""",
    "mayacities": """
Pyramids in the forest
Writing, and a zero
Two great rivals
Millions of people
The cities empty
A snake made of light
A city behind a wall
Only four books are left
The last free city
Six million Maya today
""",
    "tiwanakuempire": """
A holy city in the sky
Fields that beat the frost
The Gate of the Sun
The city empties
Where the world began
""",
    "wariempire": """
A city in the mountains
Terraces and planned towns
Roads and knotted strings
A last feast at the brewery
What the Inca learned
""",
    "toltecempire": """
After Teotihuacan
The stone warriors
Twins, 1,100 km apart
The palace burns
Heroes of the Aztecs
""",
    "haudenosaunee": """
The Peacemaker
Clan mothers choose the chiefs
The beaver wars
As far as Illinois
The Great Peace of Montreal
Six nations
Washington burns 40 towns
A treaty that still holds
Still a nation
""",
    "russianempire": """
Peter the Great becomes emperor
Catherine the Great annexes Crimea
Poland divided up
Napoleon invades
Defeat in the Crimean War
The serfs freed; a Pacific coast
Alaska sold
Central Asia conquered
Japan wins; revolution at home
The First World War
The tsar falls
""",
    "alexander": """
Alexander becomes king at 20
Into Asia: victory at the Granicus
Darius beaten at Issus
The siege of Tyre
Alexandria founded in Egypt
Gaugamela: Persia's army broken
Persepolis burned
War in Central Asia
India, then the army turns back
Alexander dies in Babylon
Split into rival kingdoms
""",
    "incaempire": """
Pachacuti takes power in Cusco
An empire around Cusco
Topa Inca conquers Chimor
From Quito to central Chile
Disease and civil war
Pizarro captures Atahualpa
The Spanish take Cusco
A last Inca state at Vilcabamba
The last Inca ruler is executed
""",
    "aztecempire": """
Three cities form an alliance
South towards Oaxaca
To the Gulf coast
Tlaxcala and the Purépecha resist
The Great Temple is enlarged
As far as Soconusco
Cortés enters Tenochtitlan
Revolt, then smallpox
Tenochtitlan falls
""",
    "ottomanempire": """
Osman's small state
Bursa, the first capital
Victory at Kosovo
Timur's victory at Ankara
Constantinople falls
Syria, Egypt and the holy cities
Suleiman in Hungary
From Hungary to Yemen
The fleet destroyed at Lepanto
Defeat at Vienna
Hungary lost at Karlowitz
Greece independent, Algiers invaded
The Congress of Berlin
Almost all of Europe lost
War, and the Armenian genocide
Defeat: the Arab lands lost
The sultanate abolished
""",
    "qingempire": """
The Qing take Beijing
Conquest of the rest of China
Taiwan comes under Qing rule
Mongolia and Tibet under Qing rule
Xinjiang conquered: the largest extent
Britain takes Hong Kong Island
The Taiping take Nanjing
Russia takes land in the north-east
Xinjiang won back
Japan takes Taiwan
The Boxers
The last emperor abdicates
""",
    "mongolempire": """
Genghis Khan unites the Mongols
The Jin capital falls
Khwarazm and its cities destroyed
Genghis Khan dies
The Jin dynasty ends
Kyiv sacked
Victories in Poland and Hungary
Baghdad falls
The Mamluks win at Ain Jalut
Four khanates
Kublai conquers Song China
The Ilkhanate falls apart
The Ming drive the Yuan out
""",
    "romanempire": """
Augustus, the first emperor
Three legions lost in Germany
Claudius invades Britain
Jerusalem taken
The empire at its largest
Hadrian secures the borders
Citizenship for the freeborn
The empire splits in three
Aurelian reunites it
A new capital: Constantinople
Goths win at Adrianople
Divided into west and east
Visigoths sack Rome
Vandals take Carthage
Attila stopped in Gaul
The last western emperor falls
""",
    "austriahungary": """
Austria and Hungary become a dual monarchy
Occupies Bosnia and Herzegovina
Annexes Bosnia and Herzegovina
War, after the murder in Sarajevo
The empire breaks up
Saint-Germain: Austria loses most of its land
Trianon: Hungary loses most of its land
Burgenland joins Austria
Germany annexes Austria
Hungary regains land with German help
Germany occupies Hungary; Jews deported
Budapest and Vienna taken
Four occupation zones in Austria
Hungary becomes communist
Austria free again, and neutral
""",
    "china": """
The Qing take Beijing from the Ming
The Qing complete their conquest
Taiwan comes under Qing rule
The Khalkha Mongols submit to the Qing
Qing troops take Tibet
Xinjiang conquered: the Qing at their largest
Britain takes Hong Kong Island
The Taiping take Nanjing
Russia and Britain take land
The Taiping crushed; revolt in Xinjiang
The Qing retake Xinjiang
Japan takes Taiwan
Foreign powers lease ports
The Boxers; Russia occupies Manchuria
A republic; Mongolia and Tibet break away
The Nationalists reunite China
Japan seizes Manchuria
The Long March begins
Japan invades; massacre in Nanjing
Japan surrenders; Taiwan handed over
The Communists win the north
The People's Republic; Nationalists on Taiwan
China takes Hainan and Tibet
Tibetan uprising; famine across China
The Cultural Revolution
China opens its economy
Troops crush the Tiananmen protests
Hong Kong returns to China
Macau returns to China
""",
    "colombia": """
Bolívar wins at Boyacá and takes Bogotá
Venezuela and New Granada unite
Victory at Carabobo frees Venezuela
Panama leaves Spain and joins Colombia
Quito and Guayaquil join
Colombia at its largest
The union strains; Bolívar rules alone
War with Peru over Guayaquil
Venezuela and Ecuador leave
What is left becomes New Granada
Panama breaks away for 13 months
The US gets the right to cross Panama
A railway across Panama
The United States of Colombia: nine states
The French start a canal
The federation ends
The Thousand Days' War ends
Colombia rejects the canal treaty
Panama declares independence
The US gets the Canal Zone
""",
    "egypt": """
Britain occupies Egypt
The Mahdi's followers take Sudan
Britain and Egypt share Sudan
Sinai's border is fixed
Egypt becomes a British protectorate
The Ottomans attack the Suez Canal
Independent, but British troops stay
British troops keep only the Canal Zone
Rommel stopped at El Alamein
War with Israel; Egypt runs Gaza
Egypt becomes a republic
Nasser nationalises the Suez Canal
Israel, Britain and France invade
Egypt and Syria unite
Syria leaves the union
Israel takes Sinai and Gaza
Egypt attacks across the Canal
Israel pulls back; the Canal reopens
Peace: Israel leaves western Sinai
Israel leaves the rest of Sinai
""",
    "ethiopia": """
Menelik signs a treaty with Italy
Italy makes Eritrea its colony
Ethiopia defeats Italy at Adwa
Italy recognises Ethiopia's independence
Menelik conquers the south
Treaties set the borders
Italy invades
Italy takes Addis Ababa
Italy defeated; the emperor returns
Eritrea federated with Ethiopia
Eritrea's armed struggle begins
Ethiopia absorbs Eritrea
The Derg overthrows the emperor
The rebels win
Eritrea becomes independent
""",
    "germany": """
39 states in a German Confederation
A customs union without Austria
Schleswig and Holstein taken from Denmark
Prussia beats Austria and grows
The North German Confederation
War with France
The German Empire is proclaimed
The First World War begins
Versailles takes land from Germany
Hitler takes power
The Saar returns
Troops enter the Rhineland
Austria and the Sudetenland annexed
Germany invades Poland
Six countries fall, France among them
Invasion of the Soviet Union
Nazi Germany at its height
The Holocaust
Defeat at Stalingrad
The Allies land in Normandy
Defeat: four occupation zones
The Saar split off, under France
Two states: West and East Germany
The Saar joins West Germany
The Berlin Wall is built
The Berlin Wall opens
Germany reunited
""",
    "italy": """
Italy's states restored after Napoleon
Revolutions; Sardinia loses to Austria
Sardinia wins Lombardy
Central Italy joins; Savoy and Nice go
Garibaldi conquers the south
The Kingdom of Italy
Venetia joins
Rome taken
Trentino, South Tyrol, Trieste and Istria
Fiume annexed
Italy becomes a republic
Istria lost; Trieste a free territory
Trieste returns
""",
    "japan": """
The emperor takes back power
Hokkaidō annexed
The Kurils gained for Sakhalin
The Ryukyu Kingdom annexed
Taiwan taken from China
Southern Sakhalin taken from Russia
Korea annexed
Germany's Pacific islands gained
Manchuria seized
Full war with China
Pearl Harbor
The empire at its height
Pushed back, island by island
Iwo Jima and Okinawa fall
Atomic bombs on Hiroshima and Nagasaki
Japan surrenders and loses its empire
A new, peaceful constitution
Independent again
The bullet train; the Tokyo Olympics
The Ogasawara Islands return
Okinawa returns
Japanese goods sell worldwide
The bubble economy bursts
""",
    "korea": """
An empire under Japan's protection
Japan annexes Korea
Protests for independence crushed
Koreans forced to work for Japan's war
Split at the 38th parallel
Two states, North and South
North Korea invades the South
The South holds only the Pusan Perimeter
The UN pushes north
China drives the UN back
The front settles near the 38th parallel
An armistice, but no peace treaty
""",
    "morocco": """
French and Spanish protectorates
Rif fighters defeat Spain at Annual
Spain pulls back from the Rif
The Rif fights France; Tangier international
The Rif Republic ends
Spain occupies Ifni and the Sahara
Spain occupies Tangier
France exiles the sultan
Morocco becomes independent
Attacks on Ifni and Spanish Sahara
Spain hands over the Tarfaya strip
Spain hands over Ifni
The Green March into Spanish Sahara
Western Sahara divided; war begins
Mauritania pulls out
Morocco finishes its sand wall
A UN ceasefire; the wall still divides
""",
    "pakistan": """
British India, before partition
India and Pakistan: partition
Princely states join Pakistan
Kashmir divided by a ceasefire
Dhaka: the Bengali language protests
West Pakistan one province; a republic
Gwadar bought from Oman; a first coup
Border agreed with China
War with India over Kashmir
Four western provinces again
Cyclone and election in the east
Bangladesh declares independence
Pakistan surrenders in the east
Kashmir's Line of Control
Pakistan recognises Bangladesh
A coup in Bangladesh
General Zia takes power
Millions of Afghans flee to Pakistan
India takes the Siachen Glacier
Benazir Bhutto becomes prime minister
Elected rule returns to Bangladesh
Nuclear tests
Fighting at Kargil; a coup
Earthquake near Muzaffarabad
Benazir Bhutto assassinated
The NWFP becomes Khyber Pakhtunkhwa
India and Bangladesh swap enclaves
The tribal areas join Khyber Pakhtunkhwa
""",
    "philippines": """
Spain's first settlement, at Cebu
Spanish Manila founded
Spain rules most of Luzon and the Visayas
A Spanish fort at Zamboanga
Britain takes Manila for two years
Three priests executed after a mutiny
Spain pushes south; Sulu submits
The Katipunan rises against Spain
Aguinaldo declares independence
Spain sells the islands to the US
A republic, then war with the US
The US declares the war over
Self-rule: the Commonwealth
Japan invades
Bataan and Corregidor fall
A republic under Japan
US and Filipino forces land on Leyte
Manila retaken and ruined
Independence
""",
    "poland": """
Mieszko I is baptised
Poland's first king
Split among the king's sons
One kingdom again
One ruler with Lithuania
The Teutonic Knights beaten at Grunwald
Gdańsk and Royal Prussia gained
One Commonwealth with Lithuania
The Commonwealth at its largest
First Partition
Second Partition
Third Partition: Poland disappears
Napoleon's Duchy of Warsaw
Most of the duchy goes to the tsar
Poland is reborn
Its new borders are set
Invaded by Germany and the USSR
Poland moved west
""",
    "southafrica": """
A Dutch station at the Cape
Settler farmers push inland
The border reaches the Great Fish River
Britain seizes the Cape
Britain retakes the Cape
British settlers; the rise of the Zulu
The Cape frees its slaves
The Great Trek
The Natalia Republic
Britain annexes Natal
Britain pushes to the Vaal
Two Boer republics
Diamonds: Britain takes Griqualand West
Britain invades the Zulu Kingdom
The Transvaal wins back independence
Germany claims South West Africa
Gold on the Witwatersrand
The Second Boer War
The Boer republics become colonies
The Union of South Africa
Black South Africans barred from most land
South West Africa taken from Germany
Apartheid begins
The Sharpeville massacre
A republic, outside the Commonwealth
Mandela jailed for life
Lesotho and Swaziland independent
The Soweto uprising
Four homelands, recognised by no one else
Mandela freed; Namibia independent
Mandela president; the homelands rejoin
""",
    "spain": """
Muslim armies defeat the Visigoths
Asturias survives at Covadonga
The Emirate of Córdoba
The Franks take Barcelona
Asturias reaches the Douro
Córdoba's caliphate at its height
The caliphate breaks into taifas
Castile takes Toledo
The Almoravids take al-Andalus
Portugal takes Lisbon
The Almohads beaten at Las Navas
Córdoba, Seville and Valencia taken
Castile and Aragon ruled together
Granada, the last Muslim kingdom, falls
Navarre conquered
""",
    "balticstates": """
Independence declared, under German rule
Germany beaten; Latvia declares too
The Red Army invades
Peace treaties with Soviet Russia
Polish troops take Vilnius
Lithuania takes over Klaipėda
Three dictatorships
Germany takes Klaipėda back
Soviet bases; Vilnius returned
Annexed by the Soviet Union
Mass deportations
German occupation and the Holocaust
The Red Army returns
Land moved into Russia
Deportations again; partisans fight on
The Baltic Way
Free again, but not accepted
Independence recognised
""",
    "ireland": """
One United Kingdom, with one parliament
Catholics let into Parliament
The Great Famine
Home Rule refused, twice
Ulster's Protestants say no to Home Rule
The Easter Rising
Independence declared in Dublin
The war of independence
The island divided
A treaty with Britain
Civil war over the treaty
The Irish Free State begins
The border stays where it is
A new constitution, and the ports back
Neutral in the war; Belfast bombed
A republic
Peace in Northern Ireland
""",
    "tanzania": """
Carl Peters's treaties
A German protectorate
A line drawn on the map
The coast rises up
Britain and Germany make a deal
Heligoland, part of the deal
Mkwawa and the Hehe fight on
The shortest war on record
The Maji Maji revolt
The battle of the bees
The First World War, and its porters
The last Germans give up
Tanganyika, Ruanda-Urundi and Kionga
The great peanut failure
Nyerere's party wins
Tanganyika becomes independent
Zanzibar becomes independent
A revolution in Zanzibar
Two countries become Tanzania
""",
    "cameroon": """
A German treaty with Duala kings
Borders drawn as far as Lake Chad
Forced labour and massacres
New Cameroon, in return for Morocco
A king who fought with petitions
The First World War
France and Britain divide it
Two parts, two languages
Cameroon joins de Gaulle
A war for independence
The French part is independent
The British part votes
Two states, two stars
The federation ends
""",
    "somalia": """
Clans, camels and British treaties
Italy arrives
Land given away without asking
A poet starts a holy war
The Dervishes at their strongest
Planes against stone forts
Italy takes the east
Italian East Africa
Nearly all Somalis under one rule
Ten years until independence
Five days of the State of Somaliland
North and south unite
A bad start for the union
Siad Barre takes power
Somalia invades the Ogaden
The war is lost
The killing of the Isaaq
Somalia falls apart
War and famine
A government again
""",
    "libya": """
Italy wants the Ottomans' last African land
Italy attacks, and holds the ports
The Ottomans give Libya up
Italy's soldiers reach the desert oases
Italy is thrown back to a few ports
A republic in the west
Idris, Emir of the east
The Fascists send armies
One old teacher fights on
The camps, and al-Mukhtar's death
One colony, named Libya
Tobruk holds out
Italy is driven out
Three parts, or one country?
Independence, with a king
""",
    "algeriatunisia": """
A blow with a fly-whisk
France takes Algiers, and stays
Abdelkader builds a state
Burnt villages and caves
Part of France, without a vote
Kabylia falls
A third of the people rise
France takes Tunisia
Into the Sahara
The Second World War arrives
Killings at Sétif
The Algerian War begins
Tunisia is independent
Bombs, torture and camps
De Gaulle changes course
The fight for Bizerte
Algeria is independent
The settlers leave
""",
    "drcongo": """
King Leopold gets the Congo
Tippu Tip rules the east
Msiri killed; Katanga taken
War on the eastern traders
The rubber terror
The world finds out
A Belgian colony
The First World War: Tabora
Simon Kimbangu jailed for life
Copper and uranium
Independence
Katanga and South Kasai break away
Lumumba murdered
The UN ends Katanga's breakaway
The Simba rebellion
Mobutu's Zaire
Rwanda invades; the First Congo War
Kabila takes Kinshasa
Split in three: the Second Congo War
Peace, on paper
A peaceful handover
""",
    "mongolia": """
The Qing Empire's north
Independence under the Bogd Khan
Khovd taken; Barga breaks away
A ride into Inner Mongolia
Self-rule, but part of China
China's army takes over
Baron Ungern takes Urga
The Red Army and the revolution
Tuva, a republic of its own
The Mongolian People's Republic
A rising against the state
The purges
The battle of Khalkhin Gol
Tuva joins the Soviet Union
A vote for independence
Into the United Nations
Democracy
""",
    "centralasia": """
The great revolt of 1916
Kokand's Muslim government falls
Khiva and Bukhara fall
The Basmachi fight on
Moscow draws new republics
The Kazakhs get their name back
Tajikistan, a full republic
Famine on the Kazakh steppe
Five full republics
A place of exile
Atom bombs and a spaceport
The Aral Sea dries up
Five independent countries
New flags, and war in Tajikistan
""",
    "caucasus": """
Russia's revolution; its army goes home
One shared country, for five weeks
Three republics: Georgia, Armenia, Azerbaijan
Baku taken; massacres in March and September
The Ottomans go; the neighbours fight
The Red Army takes Baku and its oil
Turkey takes Kars; Armenia turns Soviet
Georgia turns Soviet; the border with Turkey
One Soviet republic; Karabakh in Azerbaijan
Three Soviet republics, and Stalin's terror
Karabakh votes to leave; Sumgait
Independence, and two wars
War in Abkhazia; Georgians driven out
A ceasefire in the war over Karabakh
Russia and Georgia at war for five days
Azerbaijan wins back land in 44 days
Azerbaijan takes Karabakh; Armenians flee
""",
    "israelpalestine": """
Britain takes Palestine, and makes a promise
Britain rules Palestine for the League
Jews flee to Palestine; Arabs rise up
After the Holocaust; Britain hands over
The UN's plan for two states, not carried out
Israel declared; Arab armies move in
The ceasefire lines, and 700,000 refugees
The Nakba; and Israel's population doubles
Israel in Sinai and Gaza for four months
The Six-Day War
Israeli settlements on occupied land
Peace with Egypt; Sinai handed back
Israel invades Lebanon
The First Intifada, a Palestinian uprising
The Oslo Accords; the Palestinian Authority
The Second Intifada, and a barrier
Israel leaves the Gaza Strip
Hamas takes Gaza; a blockade begins
Observer state; Jerusalem; new Arab ties
Four wars between Israel and Gaza
The attack of 7 October 2023
Israel's war in Gaza
War in Lebanon; Israel moves into Syria
A truce; then no aid, and war again
Famine; a UN finding that Israel rejects
The ceasefire of October 2025
War with Iran, and in Lebanon again
The West Bank since October 2023
The end of 2026: a shaky ceasefire
""",
    "cyprus": """
The sultan lets Britain run Cyprus
Britain annexes the island
A colony; the revolt for union with Greece
EOKA's fight against British rule
Independence, with power to be shared
Fighting, enclaves and UN peacekeepers
A coup, then Turkey's invasion
Turkey's army takes over a third
Two halves, with a buffer zone between
The north declares itself a state
A vote to join up fails; Cyprus in the EU
""",
    "france": """
The Bastille falls
Avignon joins France
A republic; the king is executed
The Terror, and war in the west
France reaches the Rhine
Napoleon crowns himself emperor
The empire at its height
Waterloo; the kings return
All men vote; a new Napoleon
Savoy and Nice join
Sedan; Alsace is lost
The Paris Commune
The Marne, and the trenches
Alsace and Lorraine come back
Defeat, and rule from Vichy
Jews deported; the south occupied
The Allies land; Paris is free
Tende, and today's borders
""",
    "belgiumluxembourg": """
One kingdom, under a Dutch king
Belgium breaks away
A king for Belgium, and a Dutch invasion
A French army takes Antwerp's citadel
Luxembourg and Limburg split in two
Luxembourg, nearly sold to France
Luxembourg gets its own grand duke
Germany invades both
Occupied, all but one corner
Luxembourg votes to stay independent
Eupen and Malmedy handed over
Two economies made one
Belgium's borders today
""",
    "ukraine": """
A Ukrainian republic is proclaimed
Germany backs a new ruler, the hetman
The republic returns; a second in the west
Five armies fight over Ukraine
With Poland's help, Kyiv is won and lost
Divided at Riga
Soviet Ukraine joins the Soviet Union
The Holodomor
The west joins Soviet Ukraine
Occupied by Germany; the Holocaust
Mass killings in Volhynia
The Crimean Tatars deported
The war's end, and a seat at the UN
Crimea moved from Russia to Ukraine
The Chernobyl disaster
Independence
Nuclear weapons given up
Two revolutions in Kyiv
Russia takes Crimea; war in the Donbas
Russia invades
Land won back; four regions claimed
The war goes on
""",
    "czechoslovakia": """
Czechs under Austria, Slovaks under Hungary
The Legion holds a railway across Siberia
Czechoslovakia proclaimed
Borders settled, with Masaryk as president
Hitler demands the Sudetenland
Munich: the Sudetenland given away
Southern Slovakia given to Hungary
Broken up by Hitler
The Holocaust
The village of Lidice destroyed
A rising in Slovakia
Freed, but without Subcarpathia
Most Germans driven out
The Communists take power
The Prague Spring
Soviet-led armies invade
The Velvet Revolution
A peaceful split
""",
    "sudan": """
The Mahdist army beaten at Omdurman
Britain and Egypt share Sudan
The Lado Enclave joins
Darfur annexed
The south run apart from the north
North and south to be one Sudan
Mutiny in the south: civil war begins
Independence
Peace: the south governs itself
Southern self-rule ends; war again
War in Darfur
Peace: the south rules itself again
South Sudan becomes independent
""",
    "turkey": """
Italy seizes Libya
Almost all of its Europe lost
Into the war on Germany's side
Allied landings at Gallipoli fail
The Armenian genocide
Baghdad, Jerusalem and the Hejaz lost
The Allies occupy Constantinople
Greek troops land at Smyrna
Sèvres plans to carve up Anatolia
The Greek army stopped near Ankara
Smyrna retaken; the Greek army leaves
The last sultan flees
Lausanne sets the borders
The Republic of Turkey
The caliphate abolished
Mosul goes to British-run Iraq
A new, Latin alphabet
Women win the vote
Control of the Straits regained
The Hatay State
Atatürk dies
Hatay joins Turkey
""",
    "ukireland": """
Wales joined to England by law
Henry VIII becomes King of Ireland
One king for Scotland and England
Great Britain: England and Scotland unite
The United Kingdom, with Ireland
The Irish Free State leaves the UK
The Free State becomes Éire
Ireland becomes a republic
Devolution
""",
    "ussr": """
The Soviet Union is founded
Lenin dies; Central Asia redrawn
Collective farms; the Tajik republic
Famine
Eleven republics
The Great Terror
The pact with Hitler; Poland divided
Land taken from Finland
The Katyn massacres
The Baltic states and Bessarabia taken
Germany invades
The Germans reach Stalingrad
Germany beaten at Kursk
Whole peoples deported
Almost all its land retaken
Tuva joins the Union
Victory over Germany
War on Japan: Manchuria invaded
Sakhalin and the Kurils taken from Japan
The first Soviet atomic bomb
Crimea moved from Russia to Ukraine
Khrushchev denounces Stalin
The first person in space
Invasion of Afghanistan
Gorbachev's reforms
The Chernobyl disaster
Nagorno-Karabakh; Armenia's earthquake
The Baltic Way
The Baltic states declare independence
Shootings in Vilnius; a vote on the Union
A failed coup; republics break away
The Baltic states recognised
Ukraine votes for independence
The Soviet Union is dissolved
""",
    "vietnam": """
France and Spain attack
France gains Saigon and three provinces
France completes Cochinchina
Annam and Tonkin become protectorates
French Indochina
Japanese troops move in
Japan overthrows the French
Ho Chi Minh declares independence
War with France begins
The French beaten at Điện Biên Phủ
Split at the 17th parallel
The Republic of Vietnam in the South
US Marines land
The Tet Offensive
The last US troops leave
North Vietnam takes Saigon
Vietnam reunified
""",
    "yemen": """
The north independent; Britain holds Aden
The Imam takes Hodeidah
War with Saudi Arabia: Asir given up
Aden becomes a Crown colony
The Imam killed; his son takes over
A republic in the north; civil war
Aden joins a federation; revolt begins
Britain leaves: South Yemen
The north's war ends; the South Marxist
Fighting in Aden
North and South unite
""",
    "yugoslavia": """
The South Slavs, divided
A kingdom of Serbs, Croats and Slovenes
Treaties set the borders
Renamed Yugoslavia
King Alexander assassinated
Croatia gets self-rule
Invaded and carved up
Murders and resistance
Italy surrenders; Germany moves in
Belgrade freed
The war ends
A communist federation of six republics
Istria, Rijeka and Zadar gained
Tito breaks with Stalin
Trieste's territory split with Italy
The Non-Aligned Movement
A new name; the Skopje earthquake
More power for the republics
Tito dies
Kosovo and Vojvodina lose autonomy
Slovenia and Croatia leave; war
Macedonia leaves
Vukovar falls
Bosnia independent; war
The Srebrenica genocide
Croatia retakes Serb-held land
Dayton: one Bosnia in two parts
NATO bombs; the UN takes over Kosovo
Protests bring down Milošević
Serbia and Montenegro: the name goes
Montenegro and Serbia part
Kosovo declares independence
Croatia joins the EU
North Macedonia
""",
}

BRIEFS = {k: v.strip().split("\n") for k, v in _T.items()}
