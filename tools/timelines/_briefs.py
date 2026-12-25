"""A few words for each moment of each story, shown beside the year while its caption is folded away (js/timelines.js), so
the map can be seen whole: what changed, in at most about 45 characters. One line a moment, in the order of the story's STOPS;
tools/build_timelines.py stops if a story's count doesn't match."""

_T = {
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
Victory over Germany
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
Macedonia leaves; Vukovar falls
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
