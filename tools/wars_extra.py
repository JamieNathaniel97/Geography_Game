"""The hand-checked wars for the war layer, war cards and war quizzes (Empires_and_wars.md, T3/T5), read by
tools/build_wars.py. Started in the evening run of 2026-12-11.

w(id, name, start, end, a, b, ...):
  a, b      the two sides' members, each "Name" or "Name@join..leave" (years, BC negative; either may be left out:
            "Italy@1915" joined in 1915, "Russia@..1917" left in 1917, "Macedonia@-215..-205"); the first member of a side
            is its leader for labels
  win       "a", "b", "draw" (status quo / stalemate), "inconclusive", or None for an ongoing war
  treaty    the peace treaty or the end ("Treaty of Versailles", "Armistice")
  deaths    (low, high): all deaths, soldiers and civilians, as the range most histories give; source in `src`
  src       where the range is from ("Wikipedia" = the war's English article and its sources, checked 2026-12-11;
            "UCDP" = UCDP battle-related deaths, best and high estimates)
  region    where it was fought (continents/regions, for filters)
  aka       other names, and the "part of" names the H2 battles use, so battles link to their war
  ongoing   still being fought; the card says "ongoing, as of December 2026" (end = None, win = None)
  featured  one of the first featured war stories (rule 4a of jobs/EVENING.md)
  check     True where a figure needs a second look (sources disagree a lot, or recent)
Plain facts only, no adjectives (Empires_and_wars.md, Sensitivity). Facts were checked against Wikipedia's articles;
post-1946 years against UCDP's conflict list; Correlates of War only as a reference (its terms allow no
redistribution: nothing from it is shipped).
"""

WARS = []


def w(id, name, start, end, a, b, win=None, treaty=None, deaths=None, src="Wikipedia", region="", aka=(), ongoing=False,
      featured=False, check=False, why="", changed=""):
    WARS.append(dict(id=id, name=name, start=start, end=end, a=list(a), b=list(b), win=win, treaty=treaty, deaths=deaths,
                     src=src, region=region, aka=list(aka), ongoing=ongoing, featured=featured, check=check, why=why,
                     changed=changed))


# ---------------- Ancient (to AD 500) ----------------
w("kadesh", "Egyptian–Hittite war", -1285, -1259, ["New Kingdom of Egypt"], ["Hittite Empire"], "draw",
  "Egyptian–Hittite peace treaty (the oldest surviving peace treaty)", region="Middle East", check=True,
  why="Control of Syria and the Levant.", changed="The border settled near Kadesh; the treaty was sealed with a royal marriage.")
w("assyria-israel", "Assyrian conquest of Israel", -732, -720, ["Neo-Assyrian Empire"], ["Kingdom of Israel (Samaria)"], "a",
  region="Middle East", why="Assyrian expansion into the Levant.", changed="The northern Kingdom of Israel ended; much of its population was deported.")
w("greco-persian", "Greco-Persian Wars", -499, -449, ["Athens", "Sparta", "Hellenic League"], ["Achaemenid Empire"], "a",
  "Peace of Callias (disputed)", (100000, 300000), region="Europe, Middle East", check=True,
  aka=["First Persian invasion of Greece", "Second Persian invasion of Greece", "Ionian Revolt"],
  why="The Ionian Greek cities' revolt against Persia, which Athens supported.", changed="Persia's advance into Europe stopped; Athens led the Delian League.")
w("peloponnesian", "Peloponnesian War", -431, -404, ["Sparta", "Peloponnesian League", "Achaemenid Empire@-412"], ["Athens", "Delian League"], "a",
  "Athens surrendered", region="Europe", why="Rivalry between Athens' empire and Sparta's alliance.",
  changed="Athens lost its empire and walls; Sparta led Greece for a time.")
w("alexander", "Wars of Alexander the Great", -336, -323, ["Macedonia", "League of Corinth"], ["Achaemenid Empire", "Indian kingdoms (Porus)"], "a",
  region="Europe, Middle East, Asia", aka=["Wars of Alexander the Great"], featured=False,
  why="Alexander's campaign to conquer the Persian Empire.", changed="The Achaemenid Empire fell; Alexander's empire reached the Indus.")
w("diadochi", "Wars of the Diadochi", -322, -275, ["Antigonids"], ["Ptolemies", "Seleucids", "Cassander", "Lysimachus"], "inconclusive",
  region="Europe, Middle East", why="Alexander's generals fought over his empire.", changed="The empire split into the Ptolemaic, Seleucid and Antigonid kingdoms.")
w("kalinga", "Kalinga War", -262, -261, ["Maurya Empire"], ["Kalinga"], "a", deaths=(100000, 250000), region="South Asia", check=True,
  why="Ashoka's conquest of Kalinga, the last large independent kingdom in eastern India.", changed="Ashoka took up Buddhism and renounced war, by his own edicts.")
w("first-punic", "First Punic War", -264, -241, ["Roman Republic"], ["Carthage"], "a", "Treaty of Lutatius", region="Europe, Africa",
  why="Control of Sicily.", changed="Sicily became Rome's first province; Carthage paid an indemnity.")
w("second-punic", "Second Punic War", -218, -201, ["Roman Republic", "Numidia@-206"], ["Carthage", "Macedonia@-215..-205"], "a",
  "Treaty of Zama", (770000, 1000000), region="Europe, Africa", check=True, aka=["Second Punic War"],
  why="Hannibal's invasion of Italy across the Alps.", changed="Carthage lost Spain and its navy; Rome ruled the western Mediterranean.")
w("third-punic", "Third Punic War", -149, -146, ["Roman Republic"], ["Carthage"], "a", "Carthage destroyed", region="Africa",
  why="Rome's decision to destroy Carthage.", changed="Carthage was razed; its land became the Roman province of Africa.")
w("qin-unification", "Qin's wars of unification", -230, -221, ["Qin"], ["Han (state)", "Zhao", "Wei", "Chu", "Yan", "Qi"], "a",
  region="East Asia", why="The last stage of the Warring States period.", changed="Qin Shi Huang unified China and became its first emperor.")
w("chu-han", "Chu–Han Contention", -206, -202, ["Han (Liu Bang)"], ["Western Chu (Xiang Yu)"], "a", region="East Asia",
  why="The struggle for power after the Qin dynasty collapsed.", changed="The Han dynasty was founded.")
w("gallic", "Gallic Wars", -58, -50, ["Roman Republic"], ["Gallic tribes", "Germanic tribes", "Britons"], "a",
  deaths=(1000000, 1000000), region="Europe", check=True, why="Julius Caesar's conquest of Gaul.",
  changed="Gaul became Roman; Caesar's power and wealth grew, leading to civil war.")
w("caesar-civil", "Caesar's Civil War", -49, -45, ["Julius Caesar (Populares)"], ["Pompey and the Optimates"], "a", region="Europe, Africa",
  aka=["Final War of the Roman Republic"], why="Caesar refused to give up his army and crossed the Rubicon.", changed="Caesar became dictator for life.")
w("final-republic", "Final War of the Roman Republic", -32, -30, ["Octavian (Rome)"], ["Mark Antony", "Ptolemaic Egypt"], "a", region="Europe, Africa",
  why="The rivalry between Octavian and Mark Antony with Cleopatra.", changed="Egypt became Roman; Octavian became Augustus, the first emperor.")
w("jewish-roman", "First Jewish–Roman War", 66, 73, ["Roman Empire"], ["Judean rebels"], "a", deaths=(250000, 1100000), region="Middle East", check=True,
  why="A revolt against Roman rule in Judea.", changed="Jerusalem and its Second Temple were destroyed in AD 70.")
w("dacian", "Trajan's Dacian Wars", 101, 106, ["Roman Empire"], ["Dacia"], "a", region="Europe",
  why="Trajan's campaigns against King Decebalus.", changed="Dacia became a Roman province; Rome reached its largest size soon after (117).")
w("three-kingdoms", "Wars of the Three Kingdoms (China)", 220, 280, ["Cao Wei", "Jin@266"], ["Shu Han@..263", "Eastern Wu@..280"], "a",
  region="East Asia", aka=["End of the Han dynasty"], why="The Han dynasty's fall split China into three states.", changed="The Jin dynasty reunited China in 280.")
w("roman-sasanian", "Roman–Sasanian wars", 230, 628, ["Roman Empire", "Eastern Roman Empire@395"], ["Sasanian Empire"], "draw",
  region="Middle East", why="Rivalry over Mesopotamia, Armenia and the Caucasus.", changed="Both empires were exhausted just before the Arab conquests.")
w("gothic-376", "Gothic War (376–382)", 376, 382, ["Goths"], ["Roman Empire"], "a", region="Europe",
  why="Goths let into the empire rebelled over their treatment.", changed="Emperor Valens was killed at Adrianople (378); Goths settled inside the empire.")
w("hunnic", "Hunnic invasions of Europe", 434, 453, ["Huns (Attila)"], ["Western Roman Empire", "Eastern Roman Empire", "Visigoths"], "b",
  region="Europe", why="Attila's raids across the Danube, into Gaul and Italy.", changed="The Hunnic empire collapsed after Attila's death in 453.")

# ---------------- Medieval (500–1500) ----------------
w("gothic-535", "Gothic War (535–554)", 535, 554, ["Eastern Roman Empire"], ["Ostrogothic Kingdom"], "a", region="Europe",
  why="Justinian's campaign to retake Italy.", changed="Italy returned to the empire, ruined; the Lombards invaded in 568.")
w("muslim-conquests", "Early Muslim conquests", 622, 750, ["Rashidun Caliphate", "Umayyad Caliphate@661"], ["Eastern Roman Empire", "Sasanian Empire@..651", "Visigothic Kingdom@711..718"], "a",
  region="Middle East, Africa, Europe, Asia", aka=["Muslim conquest of the Levant", "Muslim–Quraysh War", "Arab–Byzantine wars", "Umayyad invasion of Gaul", "Muslim conquest of Persia"],
  why="The expansion of the caliphate after Muhammad.", changed="The Sasanian Empire fell; the caliphate ran from Spain to the Indus.")
w("first-fitna", "First Fitna", 656, 661, ["Mu'awiya (Umayyads)"], ["Ali (Rashidun Caliphate)"], "a", region="Middle East", aka=["First Fitna"],
  why="A civil war over the succession to the caliphate.", changed="The Umayyad Caliphate was founded; the Sunni–Shia split began.")
w("talas", "Abbasid–Tang conflict (Battle of Talas)", 751, 751, ["Abbasid Caliphate", "Karluks"], ["Tang dynasty"], "a", region="Central Asia",
  why="Rivalry over Central Asia.", changed="Tang China's westward expansion stopped.")
w("charlemagne", "Saxon Wars", 772, 804, ["Frankish Kingdom (Charlemagne)"], ["Saxons"], "a", region="Europe",
  why="Charlemagne's conquest and forced conversion of the Saxons.", changed="Saxony became part of the Frankish empire.")
w("viking-britain", "Viking invasions of England", 793, 1066, ["Vikings", "Great Heathen Army@865..878", "Denmark"], ["Anglo-Saxon kingdoms", "Wessex"], "inconclusive",
  region="Europe", aka=["Viking activity in the British Isles"], why="Raids, then conquest and settlement.", changed="The Danelaw; a Danish king, Cnut, ruled England from 1016 to 1035.")
w("norman-conquest", "Norman conquest of England", 1066, 1071, ["Duchy of Normandy"], ["Kingdom of England"], "a", region="Europe", aka=["Norman conquest of England"],
  why="William of Normandy's claim to the English throne.", changed="A Norman king and nobility ruled England.")
w("byzantine-seljuk", "Byzantine–Seljuk wars", 1048, 1308, ["Seljuk Empire", "Sultanate of Rum"], ["Byzantine Empire"], "a", region="Middle East",
  aka=["Byzantine–Seljuq Wars"], why="Turkish expansion into Anatolia.", changed="After Manzikert (1071) most of Anatolia became Turkish.")
w("first-crusade", "First Crusade", 1096, 1099, ["Crusaders", "Byzantine Empire"], ["Seljuk Turks", "Fatimid Caliphate"], "a", region="Middle East",
  why="A papal call to retake Jerusalem.", changed="The crusader states, including the Kingdom of Jerusalem, were founded.")
w("third-crusade", "Third Crusade", 1189, 1192, ["England", "France", "Holy Roman Empire"], ["Ayyubid Sultanate (Saladin)"], "draw", "Treaty of Jaffa",
  region="Middle East", aka=["Crusader battles between 1149 and 1189"], why="Saladin had taken Jerusalem (1187).",
  changed="Jerusalem stayed Ayyubid, open to Christian pilgrims; the crusaders kept the coast.")
w("reconquista", "Reconquista", 718, 1492, ["Christian kingdoms of Iberia", "Castile", "Aragon", "Portugal"], ["Umayyad Caliphate", "Taifas", "Almoravids", "Almohads", "Emirate of Granada"], "a",
  region="Europe", why="The Christian kingdoms' wars to take Iberia from Muslim states.", changed="Granada fell in 1492; Spain was united under Ferdinand and Isabella.")
w("mongol-conquests", "Mongol invasions and conquests", 1206, 1368, ["Mongol Empire", "Golden Horde@1240", "Ilkhanate@1256", "Yuan dynasty@1271"],
  ["Jin dynasty@..1234", "Khwarazmian Empire@..1231", "Kievan Rus'@..1240", "Abbasid Caliphate@..1258", "Song dynasty@..1279", "Kingdom of Hungary@1241..1242", "Mamluk Sultanate@1260"], "a",
  (30000000, 60000000), region="Asia, Europe, Middle East", aka=["Mongol invasions and conquests", "Mongol invasion of Persia and Mesopotamia"], featured=True, check=True,
  why="Genghis Khan united the Mongol tribes (1206) and led them out of the steppe.",
  changed="The largest contiguous land empire in history, from Korea to Hungary; it split into four khanates after 1260.")
w("scottish-independence", "Wars of Scottish Independence", 1296, 1357, ["Kingdom of Scotland"], ["Kingdom of England"], "a", "Treaty of Berwick (1357)",
  region="Europe", aka=["Wars of Scottish Independence"], why="Edward I's attempt to rule Scotland.", changed="Scotland stayed independent.")
w("hundred-years", "Hundred Years' War", 1337, 1453, ["Kingdom of France", "Scotland"], ["Kingdom of England", "Burgundy@1419..1435"], "a",
  deaths=(2300000, 3500000), region="Europe", aka=["Hundred Years' War"], check=True,
  why="English kings' claims to the French throne and lands in France.", changed="England lost all of France but Calais.")
w("timur", "Conquests of Timur", 1370, 1405, ["Timurid Empire"], ["Golden Horde", "Delhi Sultanate", "Ottoman Empire", "Mamluk Sultanate"], "a",
  (8000000, 20000000), region="Asia, Middle East", aka=["Timurid invasion of the Ottoman Empire"], check=True,
  why="Timur's campaigns to rebuild the Mongol empire.", changed="Delhi sacked (1398); the Ottoman sultan Bayezid captured at Ankara (1402).")
w("polish-teutonic", "Polish–Lithuanian–Teutonic War", 1409, 1411, ["Kingdom of Poland", "Grand Duchy of Lithuania"], ["Teutonic Order"], "a",
  "Peace of Thorn (1411)", region="Europe", aka=["Polish-Lithuanian-Teutonic War"], why="Control of Samogitia and the Baltic coast.",
  changed="The Teutonic Order's power declined after Grunwald (1410).")
w("ottoman-byzantine", "Ottoman conquest of Constantinople", 1453, 1453, ["Ottoman Empire"], ["Byzantine Empire"], "a", region="Europe",
  why="Mehmed II's siege of the last Byzantine city.", changed="The Byzantine Empire ended; Constantinople became the Ottoman capital.")
w("roses", "Wars of the Roses", 1455, 1487, ["House of Lancaster", "House of Tudor@1485"], ["House of York"], "a", region="Europe",
  why="Rival branches of the royal family fought for the English throne.", changed="Henry VII founded the Tudor dynasty.")
w("aztec-expansion", "Aztec Triple Alliance wars", 1428, 1519, ["Aztec Triple Alliance"], ["Tlaxcala", "Purépecha", "other Mesoamerican states"], "inconclusive",
  region="North America", why="The Triple Alliance's expansion across central Mexico.", changed="An empire of tribute states; Tlaxcala stayed free and later sided with Spain.")
w("inca-expansion", "Inca expansion", 1438, 1527, ["Inca Empire"], ["Chanka", "Chimú", "other Andean states"], "a", region="South America",
  why="Pachacuti and his heirs' conquests.", changed="The largest empire in the Americas, along the Andes.")

# ---------------- Early modern (1500–1775) ----------------
w("spanish-aztec", "Spanish conquest of the Aztec Empire", 1519, 1521, ["Spain", "Tlaxcala", "other native allies"], ["Aztec Triple Alliance"], "a",
  region="North America", why="Hernán Cortés's expedition into Mexico.", changed="Tenochtitlan fell (1521) and became Mexico City, capital of New Spain.")
w("spanish-inca", "Spanish conquest of the Inca Empire", 1532, 1572, ["Spain", "native allies"], ["Inca Empire", "Neo-Inca State@1537"], "a",
  region="South America", why="Francisco Pizarro's expedition, during an Inca civil war.", changed="Peru became Spanish; the last Inca stronghold fell in 1572.")
w("italian-wars", "Italian Wars", 1494, 1559, ["Habsburg Spain", "Holy Roman Empire"], ["Kingdom of France", "Ottoman Empire@1536"], "a",
  "Peace of Cateau-Cambrésis", region="Europe", why="France and the Habsburgs fought over Italy.", changed="Spain dominated Italy.")
w("ottoman-habsburg", "Ottoman–Habsburg wars", 1526, 1791, ["Ottoman Empire"], ["Habsburg Monarchy", "Holy Roman Empire"], "b",
  region="Europe", aka=["Ottoman Wars in Europe", "Ottoman–Habsburg Wars", "Hungarian–Ottoman War"],
  why="Rivalry over Hungary and central Europe.", changed="The Ottomans reached Vienna twice (1529, 1683), then lost Hungary (1699).")
w("imjin", "Imjin War", 1592, 1598, ["Joseon", "Ming dynasty"], ["Japan (Toyotomi Hideyoshi)"], "a", deaths=(1000000, 2000000), region="East Asia", check=True,
  why="Hideyoshi's invasion of Korea, aiming at China.", changed="Japan withdrew after Hideyoshi's death; Korea was devastated.")
w("eighty-years", "Eighty Years' War", 1568, 1648, ["Dutch Republic"], ["Habsburg Spain"], "a", "Peace of Münster", region="Europe",
  why="The Dutch revolt against Spanish rule.", changed="The Dutch Republic was recognised as independent.")
w("anglo-spanish", "Anglo-Spanish War (1585–1604)", 1585, 1604, ["England", "Dutch Republic"], ["Spain"], "draw", "Treaty of London (1604)",
  region="Europe, Atlantic", why="Religious and colonial rivalry.", changed="The Spanish Armada failed (1588); the war ended without change.")
w("sekigahara", "Sengoku unification wars", 1560, 1615, ["Oda, Toyotomi, Tokugawa"], ["rival daimyo"], "a", region="East Asia",
  why="Japan's warlords fought for control.", changed="After Sekigahara (1600) the Tokugawa shogunate ruled Japan until 1868.")
w("thirty-years", "Thirty Years' War", 1618, 1648, ["Sweden@1630", "France@1635", "Dutch Republic", "Protestant German states", "Denmark–Norway@1625..1629", "Bohemia@1618..1620"],
  ["Holy Roman Empire (Habsburg)", "Spain", "Catholic League", "Bavaria"], "a", "Peace of Westphalia", (4500000, 8000000), region="Europe", check=True,
  why="A religious and political conflict inside the Holy Roman Empire that drew in most of Europe.",
  changed="The Peace of Westphalia: Swiss and Dutch independence recognised; the German states' sovereignty grew.")
w("english-civil", "Wars of the Three Kingdoms (English Civil War)", 1639, 1651, ["Parliamentarians", "Scottish Covenanters"], ["Royalists"], "a",
  deaths=(200000, 300000), region="Europe", check=True, why="Charles I's conflict with Parliament.", changed="Charles I was executed (1649); England was a republic until 1660.")
w("ming-qing", "Transition from Ming to Qing", 1618, 1683, ["Later Jin / Qing dynasty"], ["Ming dynasty", "Southern Ming", "Shun dynasty", "Kingdom of Tungning@1661..1683"], "a",
  (25000000, 25000000), region="East Asia", check=True, why="The Manchu conquest of China.", changed="The Qing dynasty ruled China until 1912.")
w("great-turkish", "Great Turkish War", 1683, 1699, ["Holy League (Habsburg Monarchy, Poland–Lithuania, Venice; Russia from 1686)"], ["Ottoman Empire"], "a", "Treaty of Karlowitz",
  region="Europe", why="The Ottoman siege of Vienna (1683).", changed="The Ottomans lost Hungary and Transylvania.")
w("great-northern", "Great Northern War", 1700, 1721, ["Russia", "Denmark–Norway", "Saxony", "Poland–Lithuania"], ["Sweden"], "a", "Treaty of Nystad",
  region="Europe", aka=["Great Northern War"], why="A coalition against Sweden's control of the Baltic.", changed="Russia became the great power of the Baltic; Sweden's empire ended.")
w("spanish-succession", "War of the Spanish Succession", 1701, 1714, ["Grand Alliance (Britain, Dutch Republic, Habsburg Monarchy)"], ["France", "Bourbon Spain"], "draw",
  "Treaties of Utrecht and Rastatt", (400000, 1250000), region="Europe, North America", check=True, why="Who would inherit the Spanish throne.",
  changed="A Bourbon king for Spain, never to unite with France; Britain gained Gibraltar and Minorca.")
w("austrian-succession", "War of the Austrian Succession", 1740, 1748, ["Habsburg Monarchy", "Great Britain", "Dutch Republic"], ["Prussia", "France", "Spain", "Bavaria"], "draw",
  "Treaty of Aix-la-Chapelle", region="Europe, India, North America", why="Maria Theresa's right to inherit the Habsburg lands.", changed="Prussia kept Silesia.")
w("seven-years", "Seven Years' War", 1756, 1763, ["Great Britain", "Prussia", "Portugal@1762", "Hanover"], ["France", "Habsburg Monarchy", "Russia@..1762", "Spain@1762", "Sweden"], "a",
  "Treaties of Paris and Hubertusburg", (868000, 1400000), region="Europe, North America, India, Africa", check=True,
  why="Colonial rivalry between Britain and France and the Austro-Prussian quarrel over Silesia.",
  changed="Britain took Canada and much of India from France; Prussia kept Silesia.")
w("plassey", "Carnatic Wars", 1746, 1763, ["British East India Company"], ["French East India Company", "Nawabs of Bengal and the Carnatic"], "a",
  region="South Asia", why="Anglo-French rivalry in India.", changed="The Company became the leading power in India after Plassey (1757).")

# ---------------- 1775–1914 ----------------
w("american-revolution", "American Revolutionary War", 1775, 1783, ["United States", "France@1778", "Spain@1779", "Dutch Republic@1780"], ["Great Britain", "German auxiliaries"], "a",
  "Treaty of Paris (1783)", (70000, 110000), region="North America", aka=["American Revolutionary War"], check=True,
  why="The Thirteen Colonies' revolt against British taxes and rule.", changed="The United States became independent.")
w("french-revolutionary", "French Revolutionary Wars", 1792, 1802, ["France"], ["First and Second Coalitions (Austria, Prussia, Britain, Russia, Spain...)"], "a",
  "Treaty of Amiens", region="Europe, Middle East", aka=["French invasion of Egypt and Syria"],
  why="Europe's monarchies against the French Revolution.", changed="France gained Belgium and the Rhineland and sister republics.")
w("haitian-revolution", "Haitian Revolution", 1791, 1804, ["Haitian revolutionaries"], ["France", "Britain@1793..1798", "Spain@1793..1795"], "a",
  deaths=(200000, 350000), region="Caribbean", check=True, why="A revolt of enslaved people in Saint-Domingue.",
  changed="Haiti became the first independent state founded by formerly enslaved people (1804).")
w("napoleonic", "Napoleonic Wars", 1803, 1815, ["United Kingdom", "Austria@1805..1809", "Austria@1813", "Russia@1805..1807", "Russia@1812", "Prussia@1806..1807", "Prussia@1813", "Spain@1808", "Portugal", "Sweden"],
  ["French Empire", "Confederation of the Rhine", "Kingdom of Italy", "Duchy of Warsaw", "Denmark–Norway"], "a",
  "Congress of Vienna", (3500000, 7000000), region="Europe", featured=True, check=True,
  aka=["Napoleonic Wars", "War of the Third Coalition", "French invasion of Russia", "German campaign of 1813", "Waterloo Campaign", "Trafalgar Campaign", "Peninsular War"],
  why="Coalitions of European powers against Napoleon's France.",
  changed="Napoleon was exiled; the Congress of Vienna redrew Europe; the Holy Roman Empire had ended (1806).")
w("latin-american-independence", "Spanish American wars of independence", 1808, 1833, ["Patriots (Bolívar, San Martín, Hidalgo...)"], ["Spain", "Royalists"], "a",
  deaths=(600000, 600000), region="South America, North America", aka=["Spanish American wars of independence"], check=True,
  why="Revolts in Spain's American colonies after Napoleon took Spain.", changed="Most of Spanish America became independent republics.")
w("1812", "War of 1812", 1812, 1815, ["United States"], ["United Kingdom", "Canadian colonies", "Tecumseh's Confederacy"], "draw", "Treaty of Ghent",
  (15000, 20000), region="North America", check=True, why="British trade restrictions and impressment of US sailors.", changed="Borders unchanged; Canada stayed British.")
w("greek-independence", "Greek War of Independence", 1821, 1829, ["Greek revolutionaries", "United Kingdom@1827", "France@1827", "Russia@1827"], ["Ottoman Empire", "Egypt"], "a",
  "Treaty of Adrianople, London Protocol", region="Europe", why="A revolt against Ottoman rule.", changed="Greece became independent (1830).")
w("texas", "Texas Revolution", 1835, 1836, ["Republic of Texas"], ["Mexico"], "a", "Treaties of Velasco", region="North America", aka=["Texas Revolution"],
  why="Texan settlers' revolt against Mexico's central government.", changed="The Republic of Texas, joined to the US in 1845.")
w("first-opium", "First Opium War", 1839, 1842, ["United Kingdom"], ["Qing dynasty"], "a", "Treaty of Nanking", region="East Asia",
  why="China's ban on the British opium trade.", changed="Hong Kong was ceded to Britain; five ports opened to trade.")
w("mexican-american", "Mexican–American War", 1846, 1848, ["United States"], ["Mexico"], "a", "Treaty of Guadalupe Hidalgo", (40000, 50000), region="North America", check=True,
  why="The US annexation of Texas and the disputed border.", changed="Mexico gave up about half its land, including California.")
w("crimean", "Crimean War", 1853, 1856, ["Ottoman Empire", "France", "United Kingdom", "Sardinia@1855"], ["Russia"], "a", "Treaty of Paris (1856)",
  (350000, 750000), region="Europe", check=True, why="Russian pressure on the Ottoman Empire.", changed="The Black Sea was neutralised; Russia's advance checked.")
w("taiping", "Taiping Rebellion", 1850, 1864, ["Qing dynasty"], ["Taiping Heavenly Kingdom"], "a", deaths=(20000000, 30000000), region="East Asia", check=True,
  why="A religious and political revolt led by Hong Xiuquan.", changed="Qing rule survived, weakened, with regional armies.")
w("indian-rebellion", "Indian Rebellion of 1857", 1857, 1858, ["British East India Company", "loyal princely states"], ["Indian rebels (sepoys, Mughal court, princes)"], "a",
  deaths=(800000, 800000), region="South Asia", check=True, why="A sepoy mutiny that spread into a wider revolt.",
  changed="The Company was abolished; the British Crown ruled India (the Raj); the Mughal dynasty ended.")
w("italian-unification", "Wars of Italian unification", 1848, 1871, ["Sardinia / Kingdom of Italy", "France@1859", "Prussia@1866"], ["Austrian Empire", "Kingdom of the Two Sicilies@..1861", "Papal States@..1870"], "a",
  region="Europe", why="The Risorgimento: making one Italian state.", changed="The Kingdom of Italy (1861), with Rome as capital from 1871.")
w("american-civil", "American Civil War", 1861, 1865, ["United States (Union)"], ["Confederate States"], "a", "Confederate surrender", (620000, 750000),
  region="North America", aka=["American Civil War"], check=True, why="The Southern states' secession over slavery.",
  changed="The Union was kept; slavery was abolished (13th Amendment).")
w("paraguayan", "Paraguayan War", 1864, 1870, ["Brazil", "Argentina", "Uruguay"], ["Paraguay"], "a", deaths=(150000, 500000), region="South America", check=True,
  why="Paraguay's intervention in Uruguay and attacks on Brazil and Argentina.", changed="Paraguay lost a large share of its people and some land.")
w("austro-prussian", "Austro-Prussian War", 1866, 1866, ["Prussia", "Italy"], ["Austrian Empire", "most German states"], "a", "Peace of Prague", region="Europe",
  why="Leadership of the German states.", changed="Austria was excluded from Germany; Prussia led the North German Confederation.")
w("franco-prussian", "Franco-Prussian War", 1870, 1871, ["Prussia", "North German Confederation", "South German states"], ["France"], "a", "Treaty of Frankfurt",
  (250000, 430000), region="Europe", aka=["Franco-Prussian War"], check=True, why="Rivalry over the Spanish throne and German unification.",
  changed="The German Empire was proclaimed at Versailles; France lost Alsace-Lorraine.")
w("zulu", "Anglo-Zulu War", 1879, 1879, ["United Kingdom"], ["Zulu Kingdom"], "a", region="Africa",
  why="British confederation plans for southern Africa.", changed="The Zulu kingdom was broken up after Ulundi.")
w("pacific-war-1879", "War of the Pacific", 1879, 1884, ["Chile"], ["Peru", "Bolivia"], "a", "Treaty of Ancón", region="South America",
  why="A dispute over nitrate taxes in the Atacama.", changed="Bolivia lost its coast; Chile gained the nitrate lands.")
w("first-sino-japanese", "First Sino-Japanese War", 1894, 1895, ["Japan"], ["Qing dynasty"], "a", "Treaty of Shimonoseki", region="East Asia",
  why="Influence over Korea.", changed="Taiwan was ceded to Japan; Korea left China's orbit.")
w("adwa", "First Italo-Ethiopian War", 1895, 1896, ["Ethiopian Empire"], ["Kingdom of Italy"], "a", "Treaty of Addis Ababa", region="Africa",
  why="Italy's claim to a protectorate over Ethiopia.", changed="Ethiopia stayed independent after Adwa (1896).")
w("spanish-american", "Spanish–American War", 1898, 1898, ["United States", "Cuban revolutionaries"], ["Spain"], "a", "Treaty of Paris (1898)", region="Caribbean, Asia",
  why="US intervention in the Cuban War of Independence.", changed="Spain lost Cuba, Puerto Rico, Guam and the Philippines.")
w("boer-second", "Second Boer War", 1899, 1902, ["United Kingdom"], ["South African Republic", "Orange Free State"], "a", "Treaty of Vereeniging",
  (75000, 75000), region="Africa", check=True, why="Control of the gold-rich Boer republics.", changed="The republics became British colonies, then part of South Africa (1910).")
w("russo-japanese", "Russo-Japanese War", 1904, 1905, ["Japan"], ["Russian Empire"], "a", "Treaty of Portsmouth", (100000, 150000), region="East Asia",
  aka=["Russo-Japanese War"], check=True, why="Rivalry over Manchuria and Korea.", changed="The first modern Asian victory over a European power; Korea under Japan.")
w("balkan", "Balkan Wars", 1912, 1913, ["Balkan League (Serbia, Greece, Bulgaria, Montenegro)"], ["Ottoman Empire"], "a", "Treaty of London (1913), Treaty of Bucharest",
  region="Europe", why="Driving the Ottomans out of the Balkans (then a second war over the spoils).", changed="The Ottomans lost almost all their European land; Albania became independent.")

# ---------------- 1914–1945 ----------------
w("ww1", "First World War", 1914, 1918,
  ["France", "United Kingdom", "Russian Empire@..1917", "Serbia", "Belgium", "Japan", "Italy@1915", "Romania@1916", "United States@1917", "Greece@1917", "Portugal@1916"],
  ["German Empire", "Austria-Hungary", "Ottoman Empire@1914", "Bulgaria@1915"], "a", "Treaty of Versailles (and others)", (15000000, 22000000),
  region="Europe, Middle East, Africa, Asia", featured=True, check=True,
  aka=["World War I", "Western Front", "Eastern Front", "Middle Eastern theater of World War I", "Gallipoli campaign"],
  why="The assassination of Archduke Franz Ferdinand in Sarajevo set off a war between Europe's two alliances.",
  changed="Four empires fell (German, Austro-Hungarian, Russian, Ottoman); new states appeared across Europe; the League of Nations.")
w("russian-civil", "Russian Civil War", 1917, 1922, ["Bolsheviks (Red Army)"], ["White movement", "Allied interventions@1918..1920", "independence movements"], "a",
  deaths=(7000000, 12000000), region="Europe, Asia", check=True, why="The struggle for power after the revolutions of 1917.", changed="The Soviet Union was founded (1922).")
w("polish-soviet", "Polish–Soviet War", 1919, 1921, ["Poland", "Ukrainian People's Republic"], ["Soviet Russia", "Soviet Ukraine"], "a", "Peace of Riga", region="Europe",
  why="The new states' borders after the First World War.", changed="Poland's eastern border was set until 1939.")
w("turkish-independence", "Turkish War of Independence", 1919, 1923, ["Turkish National Movement"], ["Greece", "Armenia", "France", "United Kingdom", "Italy"], "a", "Treaty of Lausanne",
  region="Europe, Middle East", why="Resistance to the partition of Anatolia after the First World War.", changed="The Republic of Turkey was founded (1923).")
w("chinese-civil", "Chinese Civil War", 1927, 1949, ["Chinese Communist Party"], ["Republic of China (Kuomintang)"], "a", region="East Asia", deaths=(7000000, 8000000), check=True,
  why="Struggle between the Nationalists and the Communists, paused during the war with Japan.",
  changed="The People's Republic of China (1949); the Republic of China retreated to Taiwan.")
w("chaco", "Chaco War", 1932, 1935, ["Paraguay"], ["Bolivia"], "a", "Chaco Peace Conference (1938)", (85000, 130000), region="South America", check=True,
  why="The Gran Chaco region, thought to hold oil.", changed="Paraguay gained most of the Chaco.")
w("second-italo-ethiopian", "Second Italo-Ethiopian War", 1935, 1937, ["Italy"], ["Ethiopian Empire"], "a", region="Africa",
  why="Mussolini's conquest of Ethiopia.", changed="Ethiopia was occupied until 1941.")
w("spanish-civil", "Spanish Civil War", 1936, 1939, ["Nationalists (Franco)", "Italy", "Germany"], ["Republicans", "International Brigades", "Soviet aid"], "a",
  deaths=(500000, 500000), region="Europe", check=True, why="A military coup against the Second Spanish Republic.", changed="Franco ruled Spain until 1975.")
w("second-sino-japanese", "Second Sino-Japanese War", 1937, 1945, ["Republic of China", "Chinese Communist Party", "United States@1941"], ["Empire of Japan"], "a",
  "Japanese surrender", (15000000, 22000000), region="East Asia", aka=["Second Sino-Japanese War"], check=True,
  why="Japan's invasion of China after the Marco Polo Bridge incident.", changed="Japan was defeated (merged into the Second World War in 1941).")
w("ww2", "Second World War", 1939, 1945,
  ["United Kingdom", "France@..1940", "France@1944", "Poland", "Soviet Union@1941", "United States@1941", "Republic of China", "Canada", "Australia", "India", "Netherlands", "Norway", "Yugoslavia@1941", "Greece@1940", "Brazil@1942"],
  ["Germany", "Italy@1940..1943", "Empire of Japan@1941", "Hungary@1941", "Romania@1941..1944", "Bulgaria@1941..1944", "Finland@1941..1944"], "a",
  "German and Japanese surrenders", (70000000, 85000000), region="Europe, Asia, Africa, Pacific, Atlantic", featured=True, check=True,
  aka=["World War II", "Pacific War", "Western Front", "Eastern Front", "Battle of France", "Operation Barbarossa", "Invasion of Normandy", "Battles of El Alamein",
       "New Guinea campaign", "Volcano and Ryukyu Islands campaign", "Operation U-Go", "South-East Asian theater of World War II", "Eastern European theatre of World War II"],
  why="Germany's invasion of Poland (1939), after years of German, Italian and Japanese expansion.",
  changed="Germany and Japan occupied; Europe divided; the United Nations; the start of the Cold War and of decolonisation. It included the Holocaust and the atomic bombs on Hiroshima and Nagasaki.")
w("winter", "Winter War", 1939, 1940, ["Soviet Union"], ["Finland"], "a", "Moscow Peace Treaty", (150000, 190000), region="Europe", check=True,
  why="Soviet demands for Finnish land near Leningrad.", changed="Finland stayed independent but lost Karelia.")

# ---------------- After 1945 ----------------
w("first-indochina", "First Indochina War", 1946, 1954, ["Viet Minh"], ["France", "State of Vietnam"], "a", "Geneva Accords", (400000, 840000), region="Southeast Asia",
  aka=["First Indochina War"], check=True, why="Vietnamese independence from France.", changed="Vietnam split at the 17th parallel; Laos and Cambodia independent.")
w("indo-pak-1947", "Indo-Pakistani War of 1947–1948", 1947, 1949, ["India"], ["Pakistan"], "inconclusive", "UN ceasefire", region="South Asia",
  why="The accession of Jammu and Kashmir after partition.", changed="Kashmir divided along the ceasefire line (later the Line of Control).")
w("arab-israeli-1948", "1948 Arab–Israeli War", 1948, 1949, ["Israel"], ["Egypt", "Jordan", "Syria", "Iraq", "Lebanon", "Arab Liberation Army"], "a", "1949 Armistice Agreements",
  region="Middle East", why="The end of the British Mandate and the founding of Israel.", changed="Israel held more land than the UN plan; about 700,000 Palestinians fled or were expelled.")
w("korean", "Korean War", 1950, 1953, ["South Korea", "United Nations (United States, UK and 14 others)"], ["North Korea", "China@1950", "Soviet Union (air support)"], "draw",
  "Korean Armistice Agreement", (2000000, 3000000), region="East Asia", featured=False, check=True,
  why="North Korea's invasion of the South.", changed="Korea stayed divided near the 38th parallel; no peace treaty was signed.")
w("algerian", "Algerian War", 1954, 1962, ["National Liberation Front (FLN)"], ["France"], "a", "Évian Accords", (400000, 1500000), region="Africa", check=True,
  why="Algerian independence from France.", changed="Algeria became independent (1962).")
w("suez", "Suez Crisis", 1956, 1957, ["Egypt"], ["Israel", "United Kingdom", "France"], "a", "UN-ordered withdrawal", region="Middle East",
  why="Egypt's nationalisation of the Suez Canal.", changed="Britain and France withdrew under US and Soviet pressure.")
w("vietnam", "Vietnam War", 1955, 1975, ["North Vietnam", "Viet Cong", "China (aid)", "Soviet Union (aid)"], ["South Vietnam", "United States@1965..1973", "South Korea", "Australia", "Thailand"], "a",
  "Fall of Saigon", (1300000, 3500000), region="Southeast Asia", aka=["Vietnam War"], check=True,
  why="The struggle to unite Vietnam under the North's communist government.", changed="Vietnam was united (1976); communist governments in Laos and Cambodia too.")
w("sino-indian", "Sino-Indian War", 1962, 1962, ["China"], ["India"], "a", "Chinese ceasefire", region="South Asia",
  why="The disputed Himalayan border.", changed="China kept Aksai Chin.")
w("angolan-independence", "Angolan War of Independence", 1961, 1974, ["MPLA", "FNLA", "UNITA"], ["Portugal"], "a", "Alvor Agreement", region="Africa",
  why="Independence from Portugal.", changed="Angola became independent in 1975; civil war followed.")
w("six-day", "Six-Day War", 1967, 1967, ["Israel"], ["Egypt", "Syria", "Jordan"], "a", "Ceasefire", region="Middle East",
  why="Rising tension and Egypt's blockade of the Straits of Tiran.", changed="Israel took Sinai, Gaza, the West Bank, East Jerusalem and the Golan Heights.")
w("biafra", "Nigerian Civil War", 1967, 1970, ["Nigeria"], ["Biafra"], "a", region="Africa", deaths=(1000000, 3000000), check=True,
  why="The secession of the south-east as Biafra.", changed="Nigeria stayed united; most deaths were from famine.")
w("bangladesh", "Bangladesh Liberation War", 1971, 1971, ["Mukti Bahini", "India"], ["Pakistan"], "a", "Pakistani surrender", (300000, 3000000), region="South Asia", check=True,
  why="East Pakistan's struggle for independence.", changed="Bangladesh became independent.")
w("yom-kippur", "Yom Kippur War", 1973, 1973, ["Egypt", "Syria"], ["Israel"], "b", "Ceasefire", region="Middle East",
  why="Egypt and Syria's attempt to retake land lost in 1967.", changed="Led to the Camp David Accords; Egypt regained Sinai (1982).")
w("soviet-afghan", "Soviet–Afghan War", 1979, 1989, ["Soviet Union", "Democratic Republic of Afghanistan"], ["Afghan mujahideen"], "b", "Geneva Accords (1988)",
  (1000000, 2000000), region="Central Asia", check=True, why="The Soviet intervention to support Afghanistan's communist government.", changed="Soviet withdrawal (1989); civil war continued.")
w("iran-iraq", "Iran–Iraq War", 1980, 1988, ["Iran"], ["Iraq"], "draw", "UN Security Council Resolution 598", (500000, 1000000), region="Middle East", check=True,
  why="Iraq's invasion of Iran.", changed="Borders unchanged.")
w("falklands", "Falklands War", 1982, 1982, ["United Kingdom"], ["Argentina"], "a", "Argentine surrender", (907, 907), region="South America",
  why="Argentina's invasion of the Falkland Islands.", changed="The islands stayed British.")
w("gulf", "Gulf War", 1990, 1991, ["United States", "United Kingdom", "Saudi Arabia", "Kuwait", "France", "Egypt", "Syria", "and others"], ["Iraq"], "a", "Ceasefire",
  (25000, 50000), region="Middle East", check=True, why="Iraq's invasion of Kuwait.", changed="Kuwait was freed.")
w("yugoslav", "Yugoslav Wars", 1991, 2001, ["Slovenia", "Croatia", "Bosnia and Herzegovina", "Kosovo Liberation Army", "NATO@1995", "NATO@1999"], ["Yugoslavia (Serbia and Montenegro)", "Republika Srpska", "Serbian Krajina"], "a",
  "Dayton Agreement and others", (130000, 140000), region="Europe", check=True, why="Yugoslavia's break-up.",
  changed="Slovenia, Croatia, Bosnia and Herzegovina and North Macedonia became independent; Kosovo under UN rule. It included the genocide at Srebrenica.")
w("first-congo", "First and Second Congo Wars", 1996, 2003, ["Rwanda", "Uganda", "Burundi", "rebel groups"], ["Zaire / DR Congo", "Angola", "Zimbabwe", "Namibia"], "inconclusive",
  "Sun City Agreement", (2500000, 5400000), region="Africa", check=True, why="The aftermath of the Rwandan genocide and the fall of Mobutu.",
  changed="Mobutu fell (1997); fighting in the east continued.")
w("afghanistan-2001", "War in Afghanistan", 2001, 2021, ["United States", "NATO (ISAF)", "Islamic Republic of Afghanistan"], ["Taliban", "al-Qaeda"], "b", "Doha Agreement, US withdrawal",
  (176000, 212000), src="Wikipedia (Watson Institute)", region="Central Asia", check=True, why="The 11 September 2001 attacks.", changed="The Taliban returned to power (2021).")
w("iraq-2003", "Iraq War", 2003, 2011, ["United States", "United Kingdom", "Iraq (new government)"], ["Ba'athist Iraq", "insurgents"], "a", "US withdrawal",
  (150000, 600000), region="Middle East", check=True, why="The US-led invasion over alleged weapons of mass destruction.", changed="Saddam Hussein was overthrown.")
w("syrian-civil", "Syrian civil war", 2011, 2024, ["Syrian opposition", "Hay'at Tahrir al-Sham", "Turkey (some)", "Kurdish-led SDF (against IS)"], ["Assad government", "Russia@2015", "Iran", "Hezbollah"], "a",
  "Fall of the Assad government (December 2024)", (500000, 620000), region="Middle East", check=True, why="The government's response to the 2011 protests.",
  changed="Bashar al-Assad fled in December 2024 after 13 years of war.")
w("yemen", "Yemeni civil war", 2014, None, ["Houthis (Ansar Allah)"], ["Yemeni government", "Saudi-led coalition@2015"], None, deaths=(150000, 380000), region="Middle East",
  ongoing=True, check=True, why="The Houthis took the capital, Sanaa.", changed="")
w("russo-ukrainian", "Russo-Ukrainian War", 2014, None, ["Russia", "Russian-backed separatists"], ["Ukraine"], None, deaths=(150000, 500000), region="Europe",
  ongoing=True, check=True, why="Russia's annexation of Crimea (2014) and full-scale invasion (February 2022).", changed="")
w("tigray", "Tigray War", 2020, 2022, ["Ethiopia", "Eritrea", "Amhara forces"], ["Tigray People's Liberation Front"], "draw", "Pretoria Agreement",
  (162000, 600000), region="Africa", check=True, why="A conflict between the federal government and Tigray's ruling party.", changed="A ceasefire; Tigray's interim administration.")
w("myanmar-civil", "Myanmar civil war", 2021, None, ["National Unity Government", "People's Defence Forces", "ethnic armed groups"], ["Myanmar military (Tatmadaw)"], None,
  region="Southeast Asia", ongoing=True, check=True, why="The military coup of February 2021.", changed="")
w("sudan-2023", "Sudanese civil war", 2023, None, ["Sudanese Armed Forces"], ["Rapid Support Forces"], None, deaths=(20000, 150000), region="Africa", ongoing=True, check=True,
  why="A power struggle between the army and the Rapid Support Forces.", changed="")
w("gaza-2023", "Gaza war", 2023, None, ["Israel"], ["Hamas", "Palestinian Islamic Jihad"], None, deaths=(76000, 77000),
  src="Gaza Health Ministry (about 74,800 Palestinians killed by late 2026, a count UN agencies cite as generally reliable) and Israeli figures (about 2,000 Israelis, including 7 October 2023)",
  region="Middle East", ongoing=True, check=True,
  why="The Hamas-led attack on Israel of 7 October 2023.",
  changed="A ceasefire from October 2025 under a 20-point plan, with near-daily Israeli strikes since; Israel holds about two thirds of the Strip (as of late 2026).")
w("israel-hezbollah-2023", "Israel–Hezbollah conflict", 2023, 2024, ["Israel"], ["Hezbollah"], "inconclusive", "Ceasefire of 27 November 2024",
  (4000, 5000), region="Middle East", check=True, why="Hezbollah began firing on Israel on 8 October 2023 in support of Hamas.",
  changed="Hezbollah's leadership was killed; Israeli troops entered southern Lebanon (2024).")
w("india-pakistan-2025", "India–Pakistan conflict", 2025, 2025, ["India"], ["Pakistan"], "inconclusive", "Ceasefire of 10 May 2025",
  region="South Asia", check=True, why="The Pahalgam attack in Kashmir (April 2025).", changed="Four days of missile, drone and air strikes, then a ceasefire.")
w("thailand-cambodia-2025", "Cambodia–Thailand border conflict", 2025, 2025, ["Thailand"], ["Cambodia"], "inconclusive", "Ceasefire of 28 July 2025",
  region="Southeast Asia", check=True, why="A dispute over the border and its temples.", changed="Five days of fighting along the border, then a ceasefire.")
w("twelve-day-war", "Twelve-Day War", 2025, 2025, ["Israel", "United States@2025"], ["Iran"], "inconclusive", "Ceasefire of 24 June 2025",
  (960, 1100), src="Iran's government (935–1,060 killed in Iran) and Israel (28 killed)", region="Middle East", check=True,
  why="Israel's strikes on Iran's nuclear programme (Operation Rising Lion).", changed="Iran's nuclear sites were bombed, including by the United States.")
w("iran-2026", "2026 Iran war", 2026, None, ["United States", "Israel"], ["Iran"], None, region="Middle East", ongoing=True, check=True,
  why="The United States and Israel attacked Iran on 28 February 2026, killing its Supreme Leader, Ali Khamenei.",
  changed="A ceasefire from April 2026 broke down in July; strikes have been traded since (as of December 2026).")
w("lebanon-2026", "2026 Lebanon war", 2026, None, ["Israel"], ["Hezbollah"], None, region="Middle East", ongoing=True, check=True,
  why="Hezbollah fired on Israel on 2 March 2026, during the Iran war.",
  changed="A temporary ceasefire from 16 April 2026, with Israeli strikes since; Israel holds parts of southern Lebanon.")
w("afghanistan-pakistan-2026", "Afghanistan–Pakistan war", 2026, None, ["Pakistan"], ["Afghanistan (Taliban government)"], None, region="South Asia",
  ongoing=True, check=True, why="Pakistan says the Taliban shelter the Pakistani Taliban (TTP); Pakistan declared \"open war\" on 27 February 2026.",
  changed="Border clashes and Pakistani air strikes, including on Kabul and Kandahar.")

# ---------------- added 2026-12-12 (evening run 2, N9): the wars of the H2 battles that weren't linked ----------------
# (written from the standard reference facts, every one marked check=True until checked against a source by hand)
w("boeotian", "Boeotian War", -378, -371, ["Thebes"], ["Sparta"], "a", region="Europe", check=True,
  why="Thebes and its allies against Spartan power in Greece.", changed="Thebes broke Sparta's army at Leuctra (371 BC) and led Greece for a decade.")
w("fourth-sacred", "Fourth Sacred War", -339, -338, ["Macedonia"], ["Athens", "Thebes"], "a", region="Europe", check=True,
  why="Philip II of Macedon's war with Athens and Thebes.", changed="Macedonia controlled Greece through the League of Corinth.")
w("warring-states", "Warring States period", -475, -221, ["Qin"], ["Zhao", "Chu", "Qi", "Wei", "Han", "Yan"], "a", region="East Asia", check=True,
  why="Seven states fought for supremacy as the Zhou kingdom weakened.", changed="Qin conquered the others and unified China in 221 BC.")
w("roman-parthian", "Roman–Parthian Wars", -66, 217, ["Roman Republic and Empire"], ["Parthian Empire"], "inconclusive", region="Middle East",
  aka=["Crassus' Parthian campaign"], check=True, why="Rome and Parthia competed for Armenia and Mesopotamia.",
  changed="The Euphrates stayed the border between Rome and Persia.")
w("germania", "Roman campaigns in Germania", -12, 16, ["Roman Empire"], ["Germanic tribes"], "b", region="Europe",
  aka=["Early Imperial campaigns in Germania"], check=True, why="Augustus tried to push the empire's border from the Rhine to the Elbe.",
  changed="After the Teutoburg Forest (AD 9), Rome gave up conquering Germany east of the Rhine.")
w("tetrarchy-civil", "Civil wars of the Tetrarchy", 306, 324, ["Constantine"], ["Maxentius@..312", "Licinius@313..324"], "a", region="Europe",
  aka=["Civil Wars of the Tetrarchy"], check=True, why="Rival emperors fought for the Roman Empire after the Tetrarchy broke down.",
  changed="Constantine ruled the whole empire from 324 and favoured Christianity.")
w("muslim-quraysh", "Muslim–Quraysh wars", 624, 630, ["Muslims of Medina"], ["Quraysh of Mecca", "Jewish tribes of Khaybar@628..628"], "a", region="Middle East",
  aka=["battles of Muhammad"], check=True, why="Muhammad's community in Medina against the Quraysh of Mecca.", changed="Mecca surrendered to Muhammad in 630.")
w("second-fitna", "Second Fitna", 680, 692, ["Umayyad Caliphate"], ["Husayn ibn Ali@680..680", "Zubayrids"], "a", region="Middle East", check=True,
  why="A civil war over the caliphate after Mu'awiya's death.", changed="Umayyad rule was restored; Husayn's death at Karbala (680) became central to Shia Islam.")
w("umayyad-hispania", "Umayyad conquest of Hispania", 711, 718, ["Umayyad Caliphate"], ["Visigothic Kingdom"], "a", region="Europe", check=True,
  why="Umayyad forces crossed from North Africa into Iberia.", changed="Most of Iberia came under Muslim rule as al-Andalus.")
w("hungarian-invasions", "Hungarian invasions of Europe", 899, 970, ["Hungarians"], ["East Francia and Germany", "Kingdom of Italy", "Byzantine Empire"], "b",
  region="Europe", check=True, why="Raids from the Carpathian Basin across Europe.", changed="Defeated at Lechfeld (955), the Hungarians settled and became a Christian kingdom.")
w("hattin-1187", "Saladin's conquest of the Kingdom of Jerusalem", 1187, 1187, ["Ayyubid Sultanate"], ["Kingdom of Jerusalem"], "a", region="Middle East",
  aka=["Crusader battles between 1149 and 1189"], check=True, why="Saladin's war on the crusader states.", changed="Saladin took Jerusalem; the Third Crusade followed.")
w("swedish-novgorod", "Swedish–Novgorodian Wars", 1142, 1448, ["Novgorod Republic"], ["Sweden"], "inconclusive", region="Europe", check=True,
  why="Control of Finland, Karelia and the trade routes to the Baltic.", changed="The Treaty of Nöteborg (1323) drew the first border between them.")
w("northern-crusades", "Northern Crusades", 1147, 1410, ["Teutonic Order", "Livonian Order", "Denmark", "Sweden"], ["Baltic and Finnic peoples", "Novgorod Republic"], "a",
  region="Europe", check=True, why="Crusades against the pagan peoples around the Baltic.", changed="The orders ruled Prussia and Livonia; Novgorod stopped them at Lake Peipus (1242).")
w("franco-flemish", "Franco-Flemish War", 1297, 1305, ["Kingdom of France"], ["County of Flanders"], "a", "Treaty of Athis-sur-Orge", region="Europe", check=True,
  why="France tried to take over Flanders.", changed="Flanders stayed a county under its own count but paid France heavily.")
w("ottoman-europe", "Ottoman wars in Europe", 1352, 1718, ["Ottoman Empire"], ["Byzantine Empire", "Serbia", "Hungary", "Venice", "Habsburg Monarchy", "Poland–Lithuania"],
  "inconclusive", region="Europe", aka=["Ottoman Wars in Europe", "Hungarian–Ottoman War", "Crusade of Varna", "Serbian–Ottoman Wars"], check=True,
  why="The Ottoman Empire's expansion into the Balkans and Central Europe.", changed="The Ottomans ruled the Balkans for some 500 years; they were stopped at Vienna (1529, 1683).")
w("ottoman-venetian-1570", "Fourth Ottoman–Venetian War", 1570, 1573, ["Ottoman Empire"], ["Holy League (Spain, Venice, the Papal States)"], "a", "Treaty of Constantinople (1573)",
  region="Europe", aka=["Ottoman–Spanish War"], check=True, why="The Ottoman invasion of Venetian Cyprus.",
  changed="The Holy League won at Lepanto (1571), but the Ottomans kept Cyprus.")
w("ottoman-safavid", "Ottoman–Safavid wars", 1514, 1639, ["Ottoman Empire"], ["Safavid Iran"], "a", "Treaty of Zuhab", region="Middle East",
  aka=["Ottoman–Persian wars"], check=True, why="Rival empires (Sunni and Shia) fought over Anatolia, the Caucasus and Mesopotamia.",
  changed="The Treaty of Zuhab (1639) drew a border close to today's Turkey–Iran and Iraq–Iran borders.")
w("mughal-delhi", "Mughal conquest of the Delhi Sultanate", 1526, 1526, ["Mughals (Babur)"], ["Delhi Sultanate (Lodi dynasty)"], "a", region="South Asia",
  aka=["Mughal Empire"], check=True, why="Babur invaded northern India from Kabul.", changed="Babur founded the Mughal Empire after Panipat (1526).")
w("jacobite", "Jacobite risings", 1689, 1746, ["Great Britain"], ["Jacobites"], "a", region="Europe", check=True,
  why="Supporters of the exiled Stuart kings tried to win back the throne.", changed="The Stuarts never returned; the Highland clans were broken up after Culloden (1746).")
w("anglo-maratha-2", "Second Anglo-Maratha War", 1803, 1805, ["East India Company"], ["Maratha Confederacy"], "a", region="South Asia", check=True,
  why="The East India Company against the Maratha chiefs.", changed="The Company took Delhi and much of central India.")
w("voortrekker-zulu", "Voortrekker–Zulu War", 1837, 1840, ["Voortrekkers"], ["Zulu Kingdom"], "a", region="Africa", aka=["Great Trek"], check=True,
  why="Boer settlers on the Great Trek moved into Zulu lands.", changed="The Boers founded the Natalia Republic after Blood River (1838).")
w("french-mexico", "Second French intervention in Mexico", 1861, 1867, ["France", "Second Mexican Empire@1864..1867"], ["Mexican Republic"], "b", region="North America",
  check=True, why="France invaded over Mexico's unpaid debts and set up Maximilian as emperor.", changed="The French left; Maximilian was executed in 1867.")
w("nz-wars", "New Zealand Wars", 1845, 1872, ["British and colonial forces"], ["Māori iwi"], "a", region="Oceania", check=True,
  why="Conflicts over land and sovereignty after the Treaty of Waitangi.", changed="Large areas of Māori land were confiscated.")
w("sioux-1876", "Great Sioux War of 1876", 1876, 1877, ["United States"], ["Lakota", "Northern Cheyenne"], "a", region="North America", check=True,
  why="The United States wanted the Black Hills after gold was found there.", changed="The Black Hills were taken and the Lakota moved onto reservations.")
w("satsuma", "Satsuma Rebellion", 1877, 1877, ["Empire of Japan"], ["Satsuma rebels (Saigō Takamori)"], "a", region="East Asia", check=True,
  why="Former samurai rose against the Meiji government's reforms.", changed="The last samurai revolt; the new conscript army won.")
w("mahdist", "Mahdist War", 1881, 1899, ["Egypt", "United Kingdom@1884"], ["Mahdist State"], "a", region="Africa", check=True,
  why="Muhammad Ahmad, the Mahdi, rose against Egyptian rule in Sudan.", changed="Sudan became Anglo-Egyptian Sudan after Omdurman (1898).")
w("soviet-japanese-border", "Soviet–Japanese border conflicts", 1932, 1939, ["Soviet Union", "Mongolia"], ["Empire of Japan", "Manchukuo"], "a", region="East Asia",
  check=True, why="Border clashes between the Soviet Union and Japan's Manchukuo.", changed="After Khalkhin Gol (1939) Japan turned south instead of north.")
w("bay-of-pigs", "Bay of Pigs invasion", 1961, 1961, ["Cuba"], ["Cuban exiles (Brigade 2506, backed by the United States)"], "a", region="North America",
  aka=["history of Cuba"], check=True, why="A CIA-backed attempt to overthrow Fidel Castro.", changed="Castro's hold strengthened; Cuba moved closer to the Soviet Union.")

# other names the battles use for wars already in the list (so they link), and a start year corrected to take in a battle
ALSO = {"alexander": ["Indian campaign of Alexander the Great"], "gallic": ["Gallic War"], "jewish-roman": ["First Jewish-Roman War"],
        "three-kingdoms": ["Three Kingdoms"], "gothic-376": ["Gothic War of 376–382"], "hunnic": ["fall of the western Roman Empire"],
        "talas": ["Muslim conquest of Transoxiana"], "reconquista": ["Almoravid conquest of al-Andalus", "Almohad wars in the Iberian Peninsula"],
        "mongol-conquests": ["Mongol invasion of Poland", "Mongol invasions of the Levant"], "ottoman-habsburg": ["Ottoman-Habsburg War"],
        "anglo-spanish": ["Anglo-Spanish War"], "imjin": ["Second Japanese Invasion of Korea"], "sekigahara": ["Sekigahara Campaign"],
        "thirty-years": ["Bohemian Revolt"], "english-civil": ["English Civil War"], "french-revolutionary": ["War of the First Coalition"],
        "napoleonic": ["War of the Fourth Coalition", "War of the Fifth Coalition"], "haitian-revolution": ["Saint-Domingue expedition"],
        "latin-american-independence": ["Chilean War of Independence", "Colombian War of Independence", "Venezuelan War of Independence",
                                        "Ecuadorian War of Independence"],
        "crimean": ["Siege of Sevastopol"], "italian-unification": ["Second Italian War of Independence"], "american-civil": ["Maryland Campaign"],
        "ww1": ["Battles of the Isonzo"], "ww2": ["American Theater", "World War II in the Balkans", "history of Sevastopol", "North West Europe Campaign",
                                                 "Italian Campaign", "Operation Overlord", "European Theater of World War II"],
        "korean": ["Second Phase Offensive"], "yugoslav": ["War in Bosnia and Herzegovina", "Croatian War of Independence"]}
START = {"three-kingdoms": 184}  # (the wars of the end of the Han dynasty: Red Cliffs, 208)
for _w in WARS:
    _w["aka"] += ALSO.get(_w["id"], [])
    _w["start"] = START.get(_w["id"], _w["start"])

# ---------------- added 2026-12-12 (N9, batch 2): gaps by region, Africa and the Americas ----------------
def q(id, name, start, end, a, b, win, region, why, changed, treaty=None, aka=()):
    """A war added in evening run 2: from the standard reference facts, marked to check."""
    w(id, name, start, end, a, b, win, treaty, region=region, aka=aka, check=True, why=why, changed=changed)


q("kush-egypt", "Kushite conquest of Egypt", -747, -716, ["Kingdom of Kush"], ["Egyptian kingdoms"], "a", "Africa",
  "Kush, in Nubia, expanded north into a divided Egypt.", "Kushite kings ruled Egypt as its 25th Dynasty.")
q("aksum-himyar", "Aksumite invasion of Himyar", 518, 525, ["Kingdom of Aksum"], ["Himyarite Kingdom"], "a", "Africa, Middle East",
  "Aksum crossed the Red Sea after the persecution of Christians in Himyar.", "Southern Arabia (Yemen) came under Aksumite rule.")
q("maghreb-conquest", "Muslim conquest of the Maghreb", 647, 709, ["Umayyad Caliphate"], ["Byzantine Empire", "Berber kingdoms"], "a", "Africa",
  "The early caliphate's expansion west from Egypt.", "North Africa became Muslim and Arabic-speaking over the following centuries.")
q("ethiopian-adal", "Ethiopian–Adal War", 1529, 1543, ["Ethiopian Empire", "Portugal@1541..1543"], ["Adal Sultanate", "Ottoman Empire@1541..1543"], "a", "Africa",
  "Imam Ahmad ibn Ibrahim of Adal invaded the Ethiopian highlands.", "Ethiopia survived after Ahmad was killed at Wayna Daga (1543).")
q("songhai-morocco", "Moroccan invasion of the Songhai Empire", 1590, 1591, ["Saadi Morocco"], ["Songhai Empire"], "a", "Africa",
  "Morocco wanted the gold trade of the Niger.", "Songhai fell after Tondibi (1591); its cities came under Moroccan pashas.")
q("anglo-ashanti", "Anglo-Ashanti wars", 1824, 1900, ["United Kingdom"], ["Ashanti Empire"], "a", "Africa",
  "Control of the Gold Coast's trade.", "Ashanti was annexed to the Gold Coast colony (1902).")
q("first-boer", "First Boer War", 1880, 1881, ["South African Republic (Transvaal)"], ["United Kingdom"], "a", "Africa",
  "The Transvaal Boers rose against British annexation.", "The Transvaal regained self-government (Pretoria Convention, 1881).", "Pretoria Convention")
q("herero-nama", "Herero and Nama War", 1904, 1908, ["German Empire"], ["Herero", "Nama"], "a", "Africa",
  "The Herero and Nama rose against German colonial rule in South West Africa.", "Most of the Herero and about half of the Nama died; Germany later called it a genocide (2021).")
q("maji-maji", "Maji Maji Rebellion", 1905, 1907, ["German Empire"], ["Maji Maji rebels"], "a", "Africa",
  "A rising against forced cotton growing in German East Africa.", "The rising was crushed; famine followed in the south of today's Tanzania.")
q("rif", "Rif War", 1921, 1926, ["Spain", "France@1925"], ["Republic of the Rif"], "a", "Africa",
  "The Berbers of the Rif rose against Spanish rule in northern Morocco.", "Abd el-Krim surrendered in 1926; the Rif stayed Spanish.")
q("mau-mau", "Mau Mau uprising", 1952, 1960, ["United Kingdom", "Kenya Colony"], ["Mau Mau (Kenya Land and Freedom Army)"], "a", "Africa",
  "A rising over land and colonial rule in Kenya.", "The rising was defeated, but Kenya became independent in 1963.")
q("mozambique-independence", "Mozambican War of Independence", 1964, 1974, ["FRELIMO"], ["Portugal"], "a", "Africa",
  "FRELIMO fought for independence from Portugal.", "Mozambique became independent in 1975 after Portugal's Carnation Revolution.")
q("rhodesian-bush", "Rhodesian Bush War", 1964, 1979, ["ZANU", "ZAPU"], ["Rhodesia"], "a", "Africa",
  "Black nationalist movements against white minority rule.", "Zimbabwe became independent in 1980.", "Lancaster House Agreement")
q("eritrean-independence", "Eritrean War of Independence", 1961, 1991, ["Eritrean People's Liberation Front"], ["Ethiopia"], "a", "Africa",
  "Eritreans fought Ethiopia's annexation.", "Eritrea became independent in 1993.")
q("ethiopian-civil", "Ethiopian Civil War", 1974, 1991, ["EPRDF", "EPLF"], ["Derg"], "a", "Africa",
  "Rebel movements against the Derg military government.", "The Derg fell in 1991.")
q("ogaden", "Ogaden War", 1977, 1978, ["Ethiopia", "Cuba", "Soviet Union"], ["Somalia"], "a", "Africa",
  "Somalia invaded Ethiopia's Ogaden, home to many Somalis.", "Somalia withdrew; its defeat weakened Siad Barre's government.")
q("angolan-civil", "Angolan Civil War", 1975, 2002, ["MPLA"], ["UNITA"], "a", "Africa",
  "Rival independence movements fought for Angola, backed by the Cold War powers.", "The MPLA government won after Jonas Savimbi was killed (2002).")
q("mozambican-civil", "Mozambican Civil War", 1977, 1992, ["FRELIMO government"], ["RENAMO"], "inconclusive", "Africa",
  "RENAMO, backed by Rhodesia and South Africa, against the FRELIMO government.", "A peace deal (Rome, 1992) and multi-party elections.", "Rome General Peace Accords")
q("uganda-tanzania", "Uganda–Tanzania War", 1978, 1979, ["Tanzania", "Ugandan exiles"], ["Uganda", "Libya"], "a", "Africa",
  "Idi Amin's Uganda invaded Tanzania's Kagera region.", "Tanzania took Kampala; Idi Amin fled.")
q("chad-libya", "Chadian–Libyan War", 1978, 1987, ["Chad", "France"], ["Libya"], "a", "Africa",
  "Libya intervened in Chad's civil war and held the Aouzou Strip.", "Chad drove Libya out in the 'Toyota War' (1987).")
q("rwandan-civil", "Rwandan Civil War", 1990, 1994, ["Rwandan Patriotic Front"], ["Rwandan government"], "a", "Africa",
  "The RPF, mostly Tutsi exiles, invaded from Uganda.", "The RPF took power in July 1994, ending the genocide against the Tutsi.")
q("sierra-leone", "Sierra Leone Civil War", 1991, 2002, ["Sierra Leone government", "ECOMOG", "United Kingdom@2000"], ["Revolutionary United Front"], "a", "Africa",
  "The RUF rebellion, fuelled by diamonds.", "The RUF was disarmed; a UN-backed court tried its leaders.")
q("liberian-civil", "Liberian civil wars", 1989, 2003, ["Rival armed factions"], ["Liberian governments"], "inconclusive", "Africa",
  "Charles Taylor's rising and the wars that followed.", "Taylor went into exile (2003) and was later convicted of war crimes.", "Accra Comprehensive Peace Agreement")
q("ethiopia-eritrea", "Eritrean–Ethiopian War", 1998, 2000, ["Ethiopia"], ["Eritrea"], "a", "Africa",
  "A border dispute around Badme.", "Ethiopia gained ground; a 2000 peace deal, then a long stand-off until 2018.", "Algiers Agreement")
q("second-sudanese", "Second Sudanese Civil War", 1983, 2005, ["Sudan People's Liberation Army"], ["Sudan"], "inconclusive", "Africa",
  "Southern Sudan against the government in Khartoum.", "A 2005 peace deal; South Sudan became independent in 2011.", "Comprehensive Peace Agreement")
q("darfur", "War in Darfur", 2003, 2020, ["Darfur rebel groups"], ["Sudan", "Janjaweed"], "inconclusive", "Africa",
  "Rebels in Darfur against the government, which armed the Janjaweed militias.", "A peace deal (Juba, 2020); fighting returned with the 2023 civil war.", "Juba Peace Agreement")
q("libyan-civil-2011", "Libyan civil war (2011)", 2011, 2011, ["National Transitional Council", "NATO"], ["Gaddafi government"], "a", "Africa",
  "The Arab Spring rising against Muammar Gaddafi.", "Gaddafi was killed in October 2011.")
q("south-sudan-civil", "South Sudanese Civil War", 2013, 2020, ["SPLM-IO and others"], ["South Sudan government"], "inconclusive", "Africa",
  "A split between President Kiir and Vice-President Machar.", "A unity government was formed in 2020.")
q("algerian-civil", "Algerian Civil War", 1991, 2002, ["Algerian government"], ["Islamist armed groups (GIA, AIS)"], "a", "Africa",
  "The army cancelled elections the Islamic Salvation Front was winning.", "The armed groups were defeated or disarmed.")
q("tikal-calakmul", "Tikal–Calakmul wars", 537, 695, ["Tikal"], ["Calakmul (Kaan dynasty)"], "a", "North America",
  "The two greatest Maya city-states fought for supremacy.", "Tikal defeated Calakmul in 695.")
q("aztec-tarascan", "Aztec–Tarascan War", 1476, 1477, ["Tarascan State"], ["Aztec Empire"], "a", "North America",
  "The Aztecs invaded the Tarascan kingdom to their west.", "The Tarascans won; the border held until the Spanish came.")
q("inca-civil", "Inca Civil War", 1529, 1532, ["Atahualpa"], ["Huáscar"], "a", "South America",
  "Two sons of the Inca Huayna Capac fought for the throne.", "Atahualpa won, just as the Spanish arrived.")
q("spanish-maya", "Spanish conquest of the Maya", 1524, 1697, ["Spain"], ["Maya states"], "a", "North America",
  "Spain's conquest of the Maya kingdoms of Yucatán and Guatemala.", "The last Maya kingdom, Nojpetén, fell in 1697.")
q("arauco", "Arauco War", 1536, 1818, ["Spain"], ["Mapuche"], "inconclusive", "South America",
  "Spain against the Mapuche in southern Chile.", "The Mapuche kept their land south of the Biobío.")
q("king-philip", "King Philip's War", 1675, 1676, ["New England colonies", "Mohegan and Pequot allies"], ["Wampanoag", "Narragansett", "Nipmuck"], "a", "North America",
  "Native peoples led by Metacom (King Philip) against English settlement.", "Native power in southern New England was broken.")
q("pueblo-revolt", "Pueblo Revolt", 1680, 1692, ["Spain"], ["Pueblo peoples"], "a", "North America",
  "The Pueblo peoples drove the Spanish out of New Mexico (1680).", "The Spanish returned in 1692.")
q("pontiac", "Pontiac's War", 1763, 1766, ["Great Britain"], ["Native nations of the Great Lakes"], "inconclusive", "North America",
  "Native nations against British rule after the Seven Years' War.", "Britain limited settlement west of the Appalachians (1763 Proclamation).")
q("tecumseh", "Tecumseh's War", 1810, 1813, ["United States"], ["Tecumseh's confederacy"], "a", "North America",
  "A Native confederacy against American settlement in the Northwest.", "Tecumseh was killed at the Thames (1813).")
q("seminole", "Seminole Wars", 1816, 1858, ["United States"], ["Seminole"], "a", "North America",
  "Wars over Florida and the removal of the Seminole.", "Most Seminole were moved west; some stayed in the Everglades.")
q("cuban-independence", "Cuban War of Independence", 1895, 1898, ["Cuban rebels", "United States@1898"], ["Spain"], "a", "Caribbean",
  "Cuba's last war for independence from Spain.", "Spain left Cuba after the Spanish–American War (1898).")
q("mexican-revolution", "Mexican Revolution", 1910, 1920, ["Revolutionaries (Madero, Carranza, Villa, Zapata)"], ["Federal governments (Díaz, Huerta)"], "a", "North America",
  "A revolt against Porfirio Díaz grew into a long civil war.", "The 1917 Constitution; the party that ruled Mexico until 2000 grew out of it.")
q("cristero", "Cristero War", 1926, 1929, ["Mexican government"], ["Cristeros"], "inconclusive", "North America",
  "Catholics rose against laws limiting the Church.", "A truce in 1929; the laws stayed but weren't enforced.")
q("leticia", "Colombia–Peru War", 1932, 1933, ["Colombia"], ["Peru"], "a", "South America",
  "A dispute over Leticia on the Amazon.", "Leticia went back to Colombia.")
q("ecuador-peru-1941", "Ecuadorian–Peruvian War", 1941, 1941, ["Peru"], ["Ecuador"], "a", "South America",
  "A long border dispute in the Amazon.", "The Rio Protocol (1942) gave Peru most of the disputed land.", "Rio Protocol")
q("cuban-revolution", "Cuban Revolution", 1953, 1959, ["26th of July Movement"], ["Batista government"], "a", "Caribbean",
  "Fidel Castro's rebels against the dictator Fulgencio Batista.", "Castro took power in January 1959.")
q("guatemalan-civil", "Guatemalan Civil War", 1960, 1996, ["Guatemalan government"], ["Left-wing guerrillas (URNG)"], "inconclusive", "North America",
  "Left-wing rebels against military governments.", "Peace accords in 1996.", "Peace Accords")
q("colombian-conflict", "Colombian conflict (FARC)", 1964, 2016, ["Colombian government"], ["FARC", "ELN and others"], "inconclusive", "South America",
  "Left-wing guerrillas, paramilitaries and the state, fuelled by the drug trade.", "A peace deal with FARC (2016); other groups fight on.", "Peace agreement with FARC")
q("football-war", "Football War", 1969, 1969, ["El Salvador"], ["Honduras"], "inconclusive", "North America",
  "Tension over migration, sparked by World Cup qualifying matches.", "A ceasefire after four days.")
q("nicaraguan-revolution", "Nicaraguan Revolution", 1978, 1979, ["Sandinistas (FSLN)"], ["Somoza government"], "a", "North America",
  "The Sandinistas against the Somoza dictatorship.", "The Somozas fell in July 1979.")
q("salvadoran-civil", "Salvadoran Civil War", 1979, 1992, ["Salvadoran government"], ["FMLN"], "inconclusive", "North America",
  "Left-wing guerrillas against the military-led government.", "The Chapultepec Peace Accords (1992).", "Chapultepec Peace Accords")
q("contra", "Contra War", 1981, 1990, ["Sandinista government"], ["Contras (backed by the United States)"], "inconclusive", "North America",
  "US-backed rebels against Nicaragua's Sandinista government.", "Elections in 1990 that the Sandinistas lost.")
q("peru-internal", "Internal conflict in Peru", 1980, 2000, ["Peruvian government"], ["Shining Path", "MRTA"], "a", "South America",
  "The Maoist Shining Path's war on the state.", "Its leader Abimael Guzmán was captured in 1992.")
q("panama-1989", "United States invasion of Panama", 1989, 1990, ["United States"], ["Panama (Noriega)"], "a", "North America",
  "The United States removed Manuel Noriega.", "Noriega was taken to the United States for trial.")
q("cenepa", "Cenepa War", 1995, 1995, ["Ecuador"], ["Peru"], "inconclusive", "South America",
  "A border war in the Cordillera del Cóndor.", "A final border treaty in 1998.", "Brasília Presidential Act")
q("thousand-days", "Thousand Days' War", 1899, 1902, ["Colombian Conservative government"], ["Liberals"], "a", "South America",
  "Liberals rose against the Conservative government.", "Colombia was weakened; Panama broke away in 1903.")
q("acre", "Acre War", 1899, 1903, ["Brazil (Acre settlers)"], ["Bolivia"], "a", "South America",
  "Brazilian rubber tappers in Bolivian Acre.", "Bolivia sold Acre to Brazil (Treaty of Petrópolis, 1903).", "Treaty of Petrópolis")
q("guerra-grande", "Uruguayan Civil War (Guerra Grande)", 1839, 1851, ["Colorados", "Brazil", "France and Britain"], ["Blancos", "Argentina (Rosas)"], "a", "South America",
  "Uruguay's two parties, with Argentina and Brazil taking sides.", "Uruguay stayed independent; Rosas fell in Argentina soon after.")

# ---------------- added 2026-12-12 (N9, batch 3): gaps by region, Asia, the Pacific, Europe, the Middle East ----------------
q("maurya-seleucid", "Seleucid–Mauryan war", -305, -303, ["Maurya Empire"], ["Seleucid Empire"], "a", "South Asia",
  "Seleucus I tried to win back Alexander's Indian lands.", "The Mauryas gained the lands west of the Indus; Seleucus got 500 war elephants.")
q("an-lushan", "An Lushan Rebellion", 755, 763, ["Tang dynasty", "Uyghur Khaganate"], ["Yan (An Lushan and Shi Siming)"], "a", "East Asia",
  "A Tang general rose against the emperor.", "The Tang survived, much weakened.")
q("chola-srivijaya", "Chola invasion of Srivijaya", 1025, 1025, ["Chola dynasty"], ["Srivijaya"], "a", "Southeast Asia",
  "Rajendra I's naval raid across the Bay of Bengal.", "Srivijaya's power over the Strait of Malacca weakened.")
q("byzantine-bulgarian", "Byzantine–Bulgarian wars", 680, 1018, ["Byzantine Empire"], ["Bulgarian Empire"], "a", "Europe",
  "Centuries of war between Byzantium and Bulgaria.", "Basil II conquered Bulgaria in 1018.")
q("genpei", "Genpei War", 1180, 1185, ["Minamoto clan"], ["Taira clan"], "a", "East Asia",
  "Two warrior clans fought for control of Japan.", "Minamoto no Yoritomo founded the Kamakura shogunate.")
q("mongol-japan", "Mongol invasions of Japan", 1274, 1281, ["Kamakura shogunate"], ["Yuan dynasty", "Goryeo"], "a", "East Asia",
  "Kublai Khan sent two fleets against Japan.", "Both failed, the second wrecked by a typhoon (the 'kamikaze').")
q("khmer-cham", "Khmer–Cham wars", 1177, 1203, ["Khmer Empire"], ["Champa"], "a", "Southeast Asia",
  "Champa sacked Angkor (1177); Jayavarman VII struck back.", "Jayavarman VII conquered Champa (1203) and built Angkor Thom.")
q("second-crusade", "Second Crusade", 1147, 1149, ["Zengids", "Seljuks of Rum"], ["Crusaders (France, Germany)"], "a", "Middle East",
  "A crusade after the fall of Edessa (1144).", "It failed at Damascus (1148).")
q("fourth-crusade", "Fourth Crusade", 1202, 1204, ["Crusaders", "Venice"], ["Byzantine Empire"], "a", "Europe",
  "A crusade meant for Egypt turned on Constantinople.", "The crusaders sacked Constantinople and set up the Latin Empire.")
q("albigensian", "Albigensian Crusade", 1209, 1229, ["Kingdom of France", "Crusaders"], ["County of Toulouse", "Cathars"], "a", "Europe",
  "A crusade against the Cathars of southern France.", "Languedoc came under the French crown.", "Treaty of Paris (1229)")
q("hussite", "Hussite Wars", 1419, 1434, ["Utraquists and the Catholic allies"], ["Radical Hussites (Taborites)"], "a", "Europe",
  "The followers of Jan Hus against the Emperor and the Pope.", "The moderate Hussites won religious freedom in Bohemia (1436).")
q("onin", "Ōnin War", 1467, 1477, ["Hosokawa clan"], ["Yamana clan"], "inconclusive", "East Asia",
  "A fight over the shogun's succession.", "It began Japan's Sengoku (warring states) period.")
q("german-peasants", "German Peasants' War", 1524, 1525, ["Princes and the Swabian League"], ["Peasants"], "a", "Europe",
  "Peasants rose against lords and their dues.", "The rising was crushed; about 100,000 peasants died.")
q("livonian", "Livonian War", 1558, 1583, ["Poland–Lithuania", "Sweden", "Denmark"], ["Tsardom of Russia"], "a", "Europe",
  "Ivan the Terrible invaded Livonia for a way to the Baltic.", "Russia lost; Livonia was divided between Poland–Lithuania and Sweden.")
q("anglo-dutch", "Anglo-Dutch Wars", 1652, 1674, ["England"], ["Dutch Republic"], "inconclusive", "Europe",
  "Three wars over sea trade.", "England took New Amsterdam (New York) in 1664.")
q("nine-years", "Nine Years' War", 1688, 1697, ["Grand Alliance (England, the Dutch Republic, the Empire, Spain)"], ["France"], "inconclusive", "Europe",
  "Europe against Louis XIV's expansion.", "France kept Strasbourg but gave back most of its gains.", "Peace of Ryswick")
q("dzungar-qing", "Dzungar–Qing wars", 1687, 1757, ["Qing dynasty"], ["Dzungar Khanate"], "a", "Central Asia",
  "The Qing against the last great steppe empire.", "The Dzungars were destroyed; Xinjiang came under Qing rule.")
q("russo-circassian", "Russo-Circassian War", 1763, 1864, ["Russian Empire"], ["Circassia"], "a", "Europe",
  "Russia's conquest of the north-west Caucasus.", "Most Circassians were expelled to the Ottoman Empire (1864).")
q("anglo-mysore", "Anglo-Mysore Wars", 1767, 1799, ["East India Company"], ["Kingdom of Mysore"], "a", "South Asia",
  "The East India Company against Hyder Ali and Tipu Sultan.", "Tipu Sultan was killed at Seringapatam (1799).")
q("russo-turkish-1768", "Russo-Turkish War (1768–1774)", 1768, 1774, ["Russian Empire"], ["Ottoman Empire"], "a", "Europe",
  "Russia and the Ottomans over Poland and the Black Sea.", "Russia reached the Black Sea; Crimea left Ottoman rule.", "Treaty of Küçük Kaynarca")
q("burmese-siamese-1765", "Burmese–Siamese War (1765–1767)", 1765, 1767, ["Konbaung Burma"], ["Ayutthaya Kingdom"], "a", "Southeast Asia",
  "Burma invaded Siam.", "Ayutthaya was destroyed (1767); Siam rebuilt from Thonburi and then Bangkok.")
q("hawaii-unification", "Unification of Hawaii", 1782, 1810, ["Kamehameha I"], ["Rival Hawaiian chiefs"], "a", "Oceania",
  "Kamehameha's wars to unite the islands.", "The Kingdom of Hawaii (1810).")
q("musket-wars", "Musket Wars", 1807, 1845, ["Ngāpuhi and other iwi with muskets"], ["Other Māori iwi"], "inconclusive", "Oceania",
  "Wars between Māori iwi after muskets arrived.", "Tens of thousands died; many iwi were displaced.")
q("russo-swedish-1808", "Finnish War", 1808, 1809, ["Russian Empire"], ["Sweden"], "a", "Europe",
  "Russia attacked Sweden, an ally of Britain.", "Finland became a grand duchy under Russia.", "Treaty of Fredrikshamn")
q("anglo-burmese", "Anglo-Burmese Wars", 1824, 1885, ["United Kingdom (East India Company, then the Raj)"], ["Konbaung Burma"], "a", "Southeast Asia",
  "Three wars over Burma's border with British India.", "Burma was annexed to British India (1886).")
q("java-war", "Java War", 1825, 1830, ["Netherlands"], ["Prince Diponegoro's forces"], "a", "Southeast Asia",
  "Prince Diponegoro rose against Dutch rule in Java.", "Diponegoro was captured; Dutch control of Java tightened.")
q("russo-persian-1826", "Russo-Persian War (1826–1828)", 1826, 1828, ["Russian Empire"], ["Qajar Iran"], "a", "Middle East",
  "Persia tried to win back the Caucasus.", "Persia lost Yerevan and Nakhchivan.", "Treaty of Turkmenchay")
q("first-anglo-afghan", "First Anglo-Afghan War", 1839, 1842, ["Emirate of Afghanistan"], ["United Kingdom (East India Company)"], "a", "Central Asia",
  "Britain invaded to put its own candidate on the throne.", "The retreat from Kabul (1842): almost the whole British army was lost.")
q("russian-central-asia", "Russian conquest of Central Asia", 1839, 1895, ["Russian Empire"], ["Khanates of Khiva and Kokand", "Emirate of Bukhara", "Turkmen"], "a", "Central Asia",
  "Russia's advance into Central Asia (the 'Great Game' with Britain).", "Central Asia came under Russian rule.")
q("anglo-sikh", "Anglo-Sikh wars", 1845, 1849, ["East India Company"], ["Sikh Empire"], "a", "South Asia",
  "The East India Company against the Sikh Empire of the Punjab.", "The Punjab was annexed (1849).")
q("second-opium", "Second Opium War", 1856, 1860, ["United Kingdom", "France"], ["Qing dynasty"], "a", "East Asia",
  "Britain and France forced more trade on China.", "The Old Summer Palace burned; more treaty ports opened.", "Convention of Peking")
q("second-schleswig", "Second Schleswig War", 1864, 1864, ["Prussia", "Austria"], ["Denmark"], "a", "Europe",
  "A dispute over the duchies of Schleswig and Holstein.", "Denmark lost the duchies.", "Treaty of Vienna (1864)")
q("boshin", "Boshin War", 1868, 1869, ["Imperial forces (Satsuma, Chōshū)"], ["Tokugawa shogunate"], "a", "East Asia",
  "Supporters of the emperor against the shogunate.", "The Meiji Restoration: the emperor's rule was restored.")
q("aceh", "Aceh War", 1873, 1904, ["Netherlands"], ["Aceh Sultanate"], "a", "Southeast Asia",
  "The Dutch against the sultanate of northern Sumatra.", "Aceh was conquered after 30 years.")
q("russo-turkish-1877", "Russo-Turkish War (1877–1878)", 1877, 1878, ["Russian Empire", "Romania", "Serbia", "Montenegro"], ["Ottoman Empire"], "a", "Europe",
  "Russia backed Balkan risings against Ottoman rule.", "Romania, Serbia and Montenegro became independent; Bulgaria autonomous.", "Treaty of Berlin")
q("second-anglo-afghan", "Second Anglo-Afghan War", 1878, 1880, ["United Kingdom"], ["Emirate of Afghanistan"], "a", "Central Asia",
  "Britain invaded over Russian influence in Kabul.", "Britain controlled Afghanistan's foreign policy.", "Treaty of Gandamak")
q("sino-french", "Sino-French War", 1884, 1885, ["France"], ["Qing dynasty"], "a", "East Asia",
  "France and China over Tonkin (northern Vietnam).", "China gave up its claim to Vietnam.", "Treaty of Tientsin (1885)")
q("philippine-revolution", "Philippine Revolution", 1896, 1898, ["Katipunan and the Philippine Republic"], ["Spain"], "a", "Southeast Asia",
  "Filipinos rose against Spanish rule.", "Spain was out by 1898, but the islands went to the United States.")
q("philippine-american", "Philippine–American War", 1899, 1902, ["United States"], ["First Philippine Republic"], "a", "Southeast Asia",
  "Filipinos resisted American rule.", "The Philippines became a US territory (independent in 1946).")
q("boxer", "Boxer Rebellion", 1899, 1901, ["Eight-Nation Alliance"], ["Boxers", "Qing dynasty@1900"], "a", "East Asia",
  "An anti-foreign rising in northern China.", "Foreign troops took Beijing; China paid huge indemnities.", "Boxer Protocol")
q("irish-independence", "Irish War of Independence", 1919, 1921, ["Irish Republican Army"], ["United Kingdom"], "a", "Europe",
  "Irish republicans fought British rule.", "The Irish Free State (1922); Northern Ireland stayed in the UK.", "Anglo-Irish Treaty")
q("third-anglo-afghan", "Third Anglo-Afghan War", 1919, 1919, ["Afghanistan"], ["United Kingdom"], "a", "Central Asia",
  "Afghanistan's new emir attacked British India.", "Afghanistan won control of its foreign policy: full independence.", "Treaty of Rawalpindi")
q("basmachi", "Basmachi movement", 1916, 1934, ["Soviet Russia"], ["Basmachi rebels"], "a", "Central Asia",
  "Muslim rebels in Central Asia against Russian and then Soviet rule.", "Soviet rule was established across Central Asia.")
q("indonesian-revolution", "Indonesian National Revolution", 1945, 1949, ["Indonesia"], ["Netherlands"], "a", "Southeast Asia",
  "Indonesia fought for independence after Japan's surrender.", "The Netherlands recognised Indonesia's independence (1949).")
q("malayan-emergency", "Malayan Emergency", 1948, 1960, ["Commonwealth forces", "Federation of Malaya"], ["Malayan National Liberation Army"], "a", "Southeast Asia",
  "Communist guerrillas against British rule and then independent Malaya.", "The guerrillas were defeated.")
q("north-yemen-civil", "North Yemen Civil War", 1962, 1970, ["Yemen Arab Republic", "Egypt"], ["Kingdom of Yemen (royalists)", "Saudi Arabia"], "a", "Middle East",
  "Republicans overthrew the imam.", "The republic survived.")
q("dhofar", "Dhofar Rebellion", 1963, 1976, ["Oman", "United Kingdom", "Iran"], ["Dhofar rebels (PFLO)"], "a", "Middle East",
  "A left-wing rising in southern Oman.", "The rebels were defeated.")
q("indo-pak-1965", "Indo-Pakistani War of 1965", 1965, 1965, ["India"], ["Pakistan"], "inconclusive", "South Asia",
  "A war over Kashmir.", "A ceasefire and the Tashkent Declaration (1966).", "Tashkent Declaration")
q("cambodian-civil", "Cambodian Civil War", 1967, 1975, ["Khmer Rouge", "North Vietnam"], ["Khmer Republic", "United States"], "a", "Southeast Asia",
  "Communist Khmer Rouge against the government.", "The Khmer Rouge took Phnom Penh in April 1975.")
q("lebanese-civil", "Lebanese Civil War", 1975, 1990, ["Many factions"], ["Many factions"], "inconclusive", "Middle East",
  "Lebanon's religious communities and their militias, with Syria, Israel and the PLO involved.", "The Taif Agreement (1989) shared power.", "Taif Agreement")
q("cambodian-vietnamese", "Cambodian–Vietnamese War", 1978, 1989, ["Vietnam", "Khmer anti-Khmer Rouge forces"], ["Democratic Kampuchea (Khmer Rouge)"], "a", "Southeast Asia",
  "Vietnam invaded after Khmer Rouge border attacks.", "The Khmer Rouge fell in January 1979; Vietnam left in 1989.")
q("sino-vietnamese", "Sino-Vietnamese War", 1979, 1979, ["China"], ["Vietnam"], "inconclusive", "Southeast Asia",
  "China attacked after Vietnam invaded Cambodia.", "China withdrew after a month; both claimed victory.")
q("sri-lankan-civil", "Sri Lankan Civil War", 1983, 2009, ["Sri Lanka"], ["Liberation Tigers of Tamil Eelam"], "a", "South Asia",
  "The Tamil Tigers fought for an independent Tamil state.", "The Tigers were defeated in May 2009.")
q("bougainville", "Bougainville conflict", 1988, 1998, ["Papua New Guinea"], ["Bougainville Revolutionary Army"], "inconclusive", "Oceania",
  "A rising over a copper mine and independence.", "A peace deal and autonomy; a 2019 vote chose independence.")
q("karabakh-1", "First Nagorno-Karabakh War", 1988, 1994, ["Armenia", "Republic of Artsakh"], ["Azerbaijan"], "a", "Europe, Asia",
  "Armenians of Nagorno-Karabakh broke away from Azerbaijan.", "Armenian forces held Karabakh and the land around it until 2020.")
q("tajik-civil", "Tajikistan Civil War", 1992, 1997, ["Tajik government"], ["United Tajik Opposition"], "inconclusive", "Central Asia",
  "A war after the Soviet Union's collapse.", "A peace deal shared power (1997).")
q("afghan-civil-1992", "Afghan Civil War (1992–1996)", 1992, 1996, ["Taliban@1994"], ["Islamic State of Afghanistan and other factions"], "a", "Central Asia",
  "Mujahideen factions fought for Kabul after the communist government fell.", "The Taliban took Kabul in 1996.")
q("first-chechen", "First Chechen War", 1994, 1996, ["Chechen Republic of Ichkeria"], ["Russia"], "a", "Europe",
  "Russia tried to stop Chechnya breaking away.", "Russia withdrew (Khasavyurt Accord).", "Khasavyurt Accord")
q("nepal-civil", "Nepalese Civil War", 1996, 2006, ["Nepal government"], ["Communist Party of Nepal (Maoist)"], "inconclusive", "South Asia",
  "A Maoist insurgency.", "A peace deal; Nepal's monarchy ended in 2008.", "Comprehensive Peace Accord")
q("kosovo", "Kosovo War", 1998, 1999, ["Kosovo Liberation Army", "NATO@1999"], ["FR Yugoslavia"], "a", "Europe",
  "Kosovo Albanians against Serbian rule; NATO bombed Yugoslavia.", "Yugoslav forces left Kosovo; it declared independence in 2008.")
q("kargil", "Kargil War", 1999, 1999, ["India"], ["Pakistan"], "a", "South Asia",
  "Pakistani forces crossed the Line of Control in Kashmir.", "India took back the heights.")
q("second-chechen", "Second Chechen War", 1999, 2009, ["Russia"], ["Chechen Republic of Ichkeria", "Islamist fighters"], "a", "Europe",
  "Russia invaded after raids into Dagestan and apartment bombings.", "Chechnya came back under Moscow's rule.")
q("russo-georgian", "Russo-Georgian War", 2008, 2008, ["Russia", "South Ossetia", "Abkhazia"], ["Georgia"], "a", "Europe, Asia",
  "A war over South Ossetia.", "Russia recognised South Ossetia and Abkhazia; its troops stayed.")
q("isis-war", "War against the Islamic State", 2014, 2019, ["Iraq", "Syrian Democratic Forces", "US-led coalition", "Iran", "Russia"], ["Islamic State"], "a", "Middle East",
  "The Islamic State took much of Iraq and Syria (2014).", "Its last territory, Baghouz, fell in March 2019.")
q("karabakh-2", "Second Nagorno-Karabakh War", 2020, 2020, ["Azerbaijan"], ["Armenia", "Republic of Artsakh"], "a", "Europe, Asia",
  "Azerbaijan attacked to take back Karabakh.", "Azerbaijan took much of the area; it took the rest in 2023.")
q("khmelnytsky", "Khmelnytsky Uprising", 1648, 1657, ["Zaporozhian Cossacks", "Crimean Khanate@1648..1654", "Tsardom of Russia@1654"], ["Polish–Lithuanian Commonwealth"], "a", "Europe",
  "A Cossack rising led by Bohdan Khmelnytsky.", "The Cossack Hetmanate; it turned to Russia (Pereiaslav, 1654).")
q("russo-persian-1804", "Russo-Persian War (1804–1813)", 1804, 1813, ["Russian Empire"], ["Qajar Iran"], "a", "Middle East",
  "Russia and Persia over Georgia and the Caucasus.", "Persia lost Dagestan, eastern Georgia and much of Azerbaijan.", "Treaty of Gulistan")
q("anglo-egyptian-1882", "Anglo-Egyptian War", 1882, 1882, ["United Kingdom"], ["Egypt (Urabi's government)"], "a", "Africa",
  "Britain intervened against Ahmed Urabi's nationalist government.", "Britain occupied Egypt until 1956.")
q("greco-turkish-1897", "Greco-Turkish War (1897)", 1897, 1897, ["Ottoman Empire"], ["Greece"], "a", "Europe",
  "A war over Crete.", "Greece lost; Crete became autonomous (1898).")
q("italo-turkish", "Italo-Turkish War", 1911, 1912, ["Italy"], ["Ottoman Empire"], "a", "Africa, Europe",
  "Italy invaded Ottoman Libya.", "Italy took Libya and the Dodecanese islands.", "Treaty of Ouchy")
q("finnish-civil", "Finnish Civil War", 1918, 1918, ["Whites", "German Empire"], ["Reds"], "a", "Europe",
  "A civil war after Finland's independence from Russia.", "The Whites won; Finland became a republic (1919).")
q("irish-civil", "Irish Civil War", 1922, 1923, ["Irish Free State"], ["Anti-Treaty IRA"], "a", "Europe",
  "A split over the Anglo-Irish Treaty.", "The Free State government won.")
q("greek-civil", "Greek Civil War", 1946, 1949, ["Greek government", "United Kingdom", "United States"], ["Democratic Army of Greece (communists)"], "a", "Europe",
  "Communists against the government after the German occupation.", "The government won; Greece stayed in the Western camp.")
q("hungary-1956", "Hungarian Revolution of 1956", 1956, 1956, ["Soviet Union"], ["Hungarian revolutionaries"], "a", "Europe",
  "A rising against the Soviet-backed government.", "Soviet troops crushed it in November 1956.")
q("czechoslovakia-1968", "Warsaw Pact invasion of Czechoslovakia", 1968, 1968, ["Soviet Union and Warsaw Pact allies"], ["Czechoslovakia"], "a", "Europe",
  "The Prague Spring's reforms alarmed Moscow.", "The reforms ended; Soviet troops stayed until 1991.")
q("troubles", "The Troubles", 1968, 1998, ["United Kingdom", "Loyalist paramilitaries"], ["Irish republican paramilitaries (IRA)"], "inconclusive", "Europe",
  "A conflict over Northern Ireland's place in the UK.", "The Good Friday Agreement (1998) shared power.", "Good Friday Agreement")
q("cyprus-1974", "Turkish invasion of Cyprus", 1974, 1974, ["Turkey"], ["Cyprus", "Greek junta-backed forces"], "a", "Europe",
  "Turkey invaded after a Greek-backed coup.", "The island was divided; the north is held by Turkey.")
