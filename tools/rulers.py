"""Who ruled, year by year: the rulers on the time machine's "What's happening" panel (Empires_and_wars.md, T4; tools/build_years.py).

LINES: one per office, in the order the panel shows them. Each: (state, office, the last year or None, "year name; year name; ..."). A name starts in its year
and lasts until the next one's; "-" is nobody (a gap, or a ruler who went in one year and was followed in the next); a year with several names shows them all, in order. A state's name may change on the way: ">Name" before
a year. "(about)" in the office's name: the dates are approximate, and the panel says so.

Written by hand and checked, every name and year, against Wikipedia's lists or the ruler's own page (tools/check_rulers.py). Where they differ on purpose, KNOWN
there says why. A Chinese emperor begins when he came to the throne, not with the first year of his era's name.
"""

LINES = [
    ("Egypt", "pharaoh (about)", -30, """
-2589 Khufu, who had the Great Pyramid built; -2566 Djedefre; -2558 Khafre; -2532 Menkaure; -2503 -; -2278 Pepi II; -2184 -;
-2055 Mentuhotep II; -2004 -; -1991 Amenemhat I; -1971 Senusret I; -1926 -; -1878 Senusret III; -1839 Amenemhat III; -1814 -;
-1550 Ahmose I; -1525 Amenhotep I; -1504 Thutmose I; -1492 Thutmose II; -1479 Hatshepsut; -1458 Thutmose III; -1425 Amenhotep II; -1400 Thutmose IV;
-1390 Amenhotep III; -1352 Akhenaten; -1336 -; -1332 Tutankhamun; -1323 Ay; -1319 Horemheb; -1292 Ramesses I; -1290 Seti I; -1279 Ramesses II; -1213 Merneptah;
-1203 -; -1186 Ramesses III; -1155 -; -664 Psamtik I; -610 Necho II; -595 Psamtik II; -589 Apries; -570 Amasis II; -526 Psamtik III; -525 -;
-305 Ptolemy I; -282 Ptolemy II; -246 Ptolemy III; -221 Ptolemy IV; -204 Ptolemy V; -180 Ptolemy VI; -145 Ptolemy VIII; -116 Ptolemy IX; -107 Ptolemy X; -88 Ptolemy IX;
-80 Ptolemy XII; -51 Cleopatra VII"""),
    ("Persia", "king of kings", 651, """
-550 Cyrus the Great; -530 Cambyses II; -522 Darius I; -486 Xerxes I; -465 Artaxerxes I; -424 -; -423 Darius II; -404 Artaxerxes II; -358 Artaxerxes III; -338 Arses; -336 Darius III;
-330 -; 224 Ardashir I; 240 Shapur I; 270 Hormizd I; 271 Bahram I; 274 Bahram II; 293 Bahram III; 293 Narseh; 303 Hormizd II; 309 Shapur II; 379 Ardashir II; 383 Shapur III;
388 Bahram IV; 399 Yazdegerd I; 420 Bahram V; 438 Yazdegerd II; 457 Hormizd III; 459 Peroz I; 484 Balash; 488 Kavad I; 496 Jamasp; 498 Kavad I; 531 Khosrow I; 579 Hormizd IV;
590 Khosrow II; 628 Kavad II; 628 Ardashir III; 630 Boran; 632 Yazdegerd III"""),
    ("Macedon", "king", -323, "-359 Philip II; -336 Alexander the Great"),
    ("The Maurya Empire", "emperor (about)", -232, "-322 Chandragupta; -297 Bindusara; -273 -; -268 Ashoka"),
    ("The Roman Empire", "emperor", 1453, """
-27 Augustus; 14 Tiberius; 37 Caligula; 41 Claudius; 54 Nero; 68 Galba; 69 Otho; 69 Vitellius; 69 Vespasian; 79 Titus; 81 Domitian; 96 Nerva; 98 Trajan; 117 Hadrian;
138 Antoninus Pius; 161 Marcus Aurelius; 180 Commodus; 192 -; 193 Pertinax; 193 Didius Julianus; 193 Septimius Severus; 211 Caracalla; 217 Macrinus; 218 Elagabalus;
222 Severus Alexander; 235 Maximinus Thrax; 238 Gordian III; 244 Philip the Arab; 249 Decius; 251 Trebonianus Gallus; 253 Valerian; 260 Gallienus; 268 Claudius II; 270 Aurelian;
275 Tacitus; 276 Probus; 282 Carus; 283 Carinus and Numerian; 284 Diocletian; 305 Constantius I and Galerius; 306 Constantine the Great, at first with rivals; 337 Constantius II, at first with his brothers; 361 Julian; 363 Jovian;
364 Valentinian I and Valens; 375 Valens and Gratian; 379 Theodosius I, at first with others;
395 >The Eastern Roman Empire; 395 Arcadius; 408 Theodosius II; 450 Marcian; 457 Leo I; 474 Leo II; 474 Zeno; 475 Basiliscus; 476 Zeno; 491 Anastasius I; 518 Justin I; 527 Justinian I;
565 Justin II; 578 Tiberius II; 582 Maurice; 602 Phocas; 610 Heraclius;
641 >The Byzantine Empire; 641 Constans II; 668 Constantine IV; 685 Justinian II; 695 Leontius; 698 Tiberius III; 705 Justinian II; 711 Philippicus; 713 Anastasius II; 715 Theodosius III;
717 Leo III; 741 Constantine V; 775 Leo IV; 780 Constantine VI; 797 Irene; 802 Nikephoros I; 811 Michael I; 813 Leo V; 820 Michael II; 829 Theophilos; 842 Michael III; 867 Basil I; 886 Leo VI;
912 Alexander; 913 Constantine VII; 959 Romanos II; 963 Nikephoros II; 969 John I Tzimiskes; 976 Basil II; 1025 Constantine VIII; 1028 Romanos III; 1034 Michael IV; 1041 Michael V;
1042 Constantine IX; 1055 Theodora; 1056 Michael VI; 1057 Isaac I; 1059 Constantine X; 1068 Romanos IV; 1071 Michael VII; 1078 Nikephoros III; 1081 Alexios I; 1118 John II; 1143 Manuel I;
1180 Alexios II; 1183 Andronikos I; 1185 Isaac II; 1195 Alexios III; 1203 Isaac II and Alexios IV; 1204 Alexios V; 1204 -; 1261 Michael VIII; 1282 Andronikos II; 1328 Andronikos III; 1341 John V;
1376 Andronikos IV; 1379 John V; 1391 Manuel II; 1425 John VIII; 1448 -; 1449 Constantine XI"""),
    ("The Western Roman Empire", "emperor", 476, """
395 Honorius; 423 Joannes; 425 Valentinian III; 455 Petronius Maximus; 455 Avitus; 457 Majorian; 461 Libius Severus; 465 -; 467 Anthemius; 472 Olybrius; 472 -; 473 Glycerius; 474 Julius Nepos; 475 Romulus Augustulus"""),
    ("China", "emperor", 1912, """
-221 >China (Qin); -221 Qin Shi Huang, the First Emperor; -210 Qin Er Shi; -207 -;
-202 >China (Han); -202 Emperor Gaozu; -195 Emperor Hui; -188 Empress Lü; -180 Emperor Wen; -157 Emperor Jing; -141 Emperor Wu; -87 Emperor Zhao; -74 Emperor Xuan; -48 Emperor Yuan; -33 Emperor Cheng;
-7 Emperor Ai; -1 Emperor Ping; 6 Wang Mang, as regent; 9 >China (Xin); 9 Wang Mang; 23 -;
25 >China (Han); 25 Emperor Guangwu; 57 Emperor Ming; 75 Emperor Zhang; 88 Emperor He; 106 Emperor An; 125 Emperor Shun; 144 Emperor Chong; 145 Emperor Zhi; 146 Emperor Huan; 168 Emperor Ling; 189 Emperor Xian;
220 >China (three kingdoms); 220 -; 266 >China (Jin); 266 Emperor Wu; 290 Emperor Hui; 307 Emperor Huai; 313 Emperor Min; 316 -;
581 >China (Sui); 581 Emperor Wen; 604 Emperor Yang; 618 >China (Tang); 618 Emperor Gaozu; 626 Emperor Taizong; 649 Emperor Gaozong; 683 -; 684 Emperor Zhongzong; 684 Emperor Ruizong;
690 Wu Zetian, China's only ruling empress; 705 Emperor Zhongzong; 710 Emperor Ruizong; 712 Emperor Xuanzong; 756 Emperor Suzong; 762 Emperor Daizong; 779 Emperor Dezong; 805 Emperor Shunzong;
805 Emperor Xianzong; 820 Emperor Muzong; 824 Emperor Jingzong; 827 Emperor Wenzong; 840 Emperor Wuzong; 846 Emperor Xuanzong (II); 859 Emperor Yizong; 873 Emperor Xizong; 888 Emperor Zhaozong; 904 Emperor Ai; 907 -;
960 >China (Song); 960 Emperor Taizu; 976 Emperor Taizong; 997 Emperor Zhenzong; 1022 Emperor Renzong; 1063 Emperor Yingzong; 1067 Emperor Shenzong; 1085 Emperor Zhezong; 1100 Emperor Huizong; 1126 Emperor Qinzong;
1127 >Southern China (Song); 1127 Emperor Gaozong; 1162 Emperor Xiaozong; 1189 Emperor Guangzong; 1194 Emperor Ningzong; 1224 Emperor Lizong; 1264 Emperor Duzong; 1274 Emperor Gong; 1276 Emperor Duanzong; 1278 Zhao Bing;
1279 >China (Yuan); 1279 Kublai Khan; 1294 Temür Khan; 1307 Külüg Khan; 1311 Ayurbarwada; 1320 Gegeen Khan; 1323 Yesün Temür; 1328 Tugh Temür; 1332 Rinchinbal; 1332 -; 1333 Toghon Temür;
1368 >China (Ming); 1368 The Hongwu Emperor; 1398 The Jianwen Emperor; 1402 The Yongle Emperor; 1424 The Hongxi Emperor; 1425 The Xuande Emperor; 1435 The Zhengtong Emperor; 1449 The Jingtai Emperor;
1457 The Tianshun Emperor (Zhengtong again); 1464 The Chenghua Emperor; 1487 The Hongzhi Emperor; 1505 The Zhengde Emperor; 1521 The Jiajing Emperor; 1567 The Longqing Emperor; 1572 The Wanli Emperor;
1620 The Taichang Emperor; 1620 The Tianqi Emperor; 1627 The Chongzhen Emperor;
1644 >China (Qing); 1644 The Shunzhi Emperor; 1661 The Kangxi Emperor; 1722 The Yongzheng Emperor; 1735 The Qianlong Emperor; 1796 The Jiaqing Emperor; 1820 The Daoguang Emperor; 1850 The Xianfeng Emperor;
1861 The Tongzhi Emperor; 1875 The Guangxu Emperor; 1908 Puyi, the Xuantong Emperor"""),
    ("China", "leader", None, """
1912 Yuan Shikai; 1916 -; 1928 Chiang Kai-shek; 1949 Mao Zedong; 1976 Hua Guofeng; 1978 Deng Xiaoping; 1989 Jiang Zemin; 2002 Hu Jintao; 2012 Xi Jinping"""),
    ("The papacy", "pope", None, """
440 Leo I; 461 Hilarius; 468 Simplicius; 483 Felix III; 492 Gelasius I; 496 Anastasius II; 498 Symmachus; 514 Hormisdas; 523 John I; 526 Felix IV; 530 Boniface II; 532 -; 533 John II;
535 Agapetus I; 536 Silverius; 537 Vigilius; 555 -; 556 Pelagius I; 561 John III; 574 -; 575 Benedict I; 579 Pelagius II; 590 Gregory I; 604 Sabinian; 606 -; 607 Boniface III; 607 -; 608 Boniface IV; 615 Adeodatus I; 618 -;
619 Boniface V; 625 Honorius I; 638 -; 640 Severinus; 640 John IV; 642 Theodore I; 649 Martin I; 654 Eugene I; 657 Vitalian; 672 Adeodatus II; 676 Donus; 678 Agatho; 681 -; 682 Leo II; 683 -; 684 Benedict II; 685 John V; 686 Conon;
687 Sergius I; 701 John VI; 705 John VII; 707 -; 708 Sisinnius; 708 Constantine; 715 Gregory II; 731 Gregory III; 741 Zachary; 752 Stephen II; 757 Paul I; 767 -; 768 Stephen III; 772 Adrian I; 795 Leo III;
816 Stephen IV; 817 Paschal I; 824 Eugene II; 827 Valentine; 827 Gregory IV; 844 Sergius II; 847 Leo IV; 855 Benedict III; 858 Nicholas I; 867 Adrian II; 872 John VIII; 882 Marinus I; 884 Adrian III; 885 Stephen V;
891 Formosus; 896 Boniface VI; 896 Stephen VI; 897 Romanus; 897 Theodore II; 897 -; 898 John IX; 900 Benedict IV; 903 Leo V; 904 Sergius III; 911 Anastasius III; 913 Lando; 914 John X; 928 Leo VI; 929 Stephen VII; 931 John XI; 935 -;
936 Leo VII; 939 Stephen VIII; 942 Marinus II; 946 Agapetus II; 955 John XII; 963 Leo VIII; 964 Benedict V; 964 Leo VIII; 965 John XIII; 972 -; 973 Benedict VI; 974 Benedict VII; 983 John XIV; 984 -; 985 John XV; 996 Gregory V;
999 Sylvester II; 1003 John XVII; 1003 John XVIII; 1009 Sergius IV; 1012 Benedict VIII; 1024 John XIX; 1032 Benedict IX; 1044 -; 1045 Sylvester III; 1045 Benedict IX; 1045 Gregory VI; 1046 Clement II; 1047 Benedict IX; 1048 Damasus II; 1048 -;
1049 Leo IX; 1054 -; 1055 Victor II; 1057 Stephen IX; 1058 Nicholas II; 1061 Alexander II; 1073 Gregory VII; 1085 -; 1086 Victor III; 1087 -; 1088 Urban II; 1099 Paschal II; 1118 Gelasius II; 1119 Callixtus II; 1124 Honorius II;
1130 Innocent II; 1143 Celestine II; 1144 Lucius II; 1145 Eugene III; 1153 Anastasius IV; 1154 Adrian IV; 1159 Alexander III; 1181 Lucius III; 1185 Urban III; 1187 Gregory VIII; 1187 Clement III; 1191 Celestine III; 1198 Innocent III;
1216 Honorius III; 1227 Gregory IX; 1241 Celestine IV; 1241 -; 1243 Innocent IV; 1254 Alexander IV; 1261 Urban IV; 1264 -; 1265 Clement IV; 1268 -; 1271 Gregory X; 1276 Innocent V; 1276 Adrian V; 1276 John XXI; 1277 Nicholas III; 1280 -; 1281 Martin IV;
1285 Honorius IV; 1287 -; 1288 Nicholas IV; 1292 -; 1294 Celestine V; 1294 Boniface VIII; 1303 Benedict XI; 1304 -; 1305 Clement V; 1314 -; 1316 John XXII; 1334 Benedict XII; 1342 Clement VI; 1352 Innocent VI; 1362 Urban V; 1370 Gregory XI;
1378 Urban VI; 1389 Boniface IX; 1404 Innocent VII; 1406 Gregory XII; 1415 -; 1417 Martin V; 1431 Eugene IV; 1447 Nicholas V; 1455 Callixtus III; 1458 Pius II; 1464 Paul II; 1471 Sixtus IV; 1484 Innocent VIII; 1492 Alexander VI;
1503 Pius III; 1503 Julius II; 1513 Leo X; 1521 -; 1522 Adrian VI; 1523 Clement VII; 1534 Paul III; 1549 -; 1550 Julius III; 1555 Marcellus II; 1555 Paul IV; 1559 Pius IV; 1565 -; 1566 Pius V; 1572 Gregory XIII; 1585 Sixtus V; 1590 Urban VII; 1590 Gregory XIV;
1591 Innocent IX; 1591 -; 1592 Clement VIII; 1605 Leo XI; 1605 Paul V; 1621 Gregory XV; 1623 Urban VIII; 1644 Innocent X; 1655 Alexander VII; 1667 Clement IX; 1669 -; 1670 Clement X; 1676 Innocent XI; 1689 Alexander VIII; 1691 Innocent XII;
1700 Clement XI; 1721 Innocent XIII; 1724 Benedict XIII; 1730 Clement XII; 1740 Benedict XIV; 1758 Clement XIII; 1769 Clement XIV; 1774 -; 1775 Pius VI; 1799 -; 1800 Pius VII; 1823 Leo XII; 1829 Pius VIII; 1830 -; 1831 Gregory XVI; 1846 Pius IX;
1878 Leo XIII; 1903 Pius X; 1914 Benedict XV; 1922 Pius XI; 1939 Pius XII; 1958 John XXIII; 1963 Paul VI; 1978 John Paul I; 1978 John Paul II; 2005 Benedict XVI; 2013 Francis; 2025 Leo XIV"""),
    ("Japan", "emperor", None, """
539 Kinmei; 571 -; 572 Bidatsu; 585 Yōmei; 587 Sushun; 592 -; 593 Empress Suiko; 629 Jomei; 641 -; 642 Empress Kōgyoku; 645 Kōtoku; 654 -; 655 Empress Saimei; 661 Tenji; 672 Kōbun; 672 -; 673 Tenmu; 686 Empress Jitō; 697 Monmu; 707 Empress Genmei;
715 Empress Genshō; 724 Shōmu; 749 Empress Kōken; 758 Junnin; 764 Empress Shōtoku; 770 Kōnin; 781 Kanmu; 806 Heizei; 809 Saga; 823 Junna; 833 Ninmyō; 850 Montoku; 858 Seiwa; 876 Yōzei; 884 Kōkō; 887 Uda; 897 Daigo;
930 Suzaku; 946 Murakami; 967 Reizei; 969 En'yū; 984 Kazan; 986 Ichijō; 1011 Sanjō; 1016 Go-Ichijō; 1036 Go-Suzaku; 1045 Go-Reizei; 1068 Go-Sanjō; 1073 Shirakawa; 1087 Horikawa; 1107 Toba; 1123 Sutoku; 1142 Konoe;
1155 Go-Shirakawa; 1158 Nijō; 1165 Rokujō; 1168 Takakura; 1180 Antoku; 1183 Go-Toba; 1198 Tsuchimikado; 1210 Juntoku; 1221 Chūkyō; 1221 Go-Horikawa; 1232 Shijō; 1242 Go-Saga; 1246 Go-Fukakusa; 1260 Kameyama; 1274 Go-Uda;
1287 Fushimi; 1298 Go-Fushimi; 1301 Go-Nijō; 1308 Hanazono; 1318 Go-Daigo; 1339 Go-Murakami; 1368 Chōkei; 1383 Go-Kameyama; 1392 Go-Komatsu; 1412 Shōkō; 1428 Go-Hanazono; 1464 Go-Tsuchimikado; 1500 Go-Kashiwabara;
1526 Go-Nara; 1557 Ōgimachi; 1586 Go-Yōzei; 1611 Go-Mizunoo; 1629 Empress Meishō; 1643 Go-Kōmyō; 1654 -; 1655 Go-Sai; 1663 Reigen; 1687 Higashiyama; 1709 Nakamikado; 1735 Sakuramachi; 1747 Momozono; 1762 Empress Go-Sakuramachi;
1771 Go-Momozono; 1779 Kōkaku; 1817 Ninkō; 1846 Kōmei; 1867 Meiji; 1912 Taishō; 1926 Shōwa (Hirohito); 1989 Akihito; 2019 Naruhito"""),
    ("Japan", "shogun, in power", 1867, """
1603 Tokugawa Ieyasu; 1605 Tokugawa Hidetada; 1623 Tokugawa Iemitsu; 1651 Tokugawa Ietsuna; 1680 Tokugawa Tsunayoshi; 1709 Tokugawa Ienobu; 1712 -; 1713 Tokugawa Ietsugu; 1716 Tokugawa Yoshimune; 1745 Tokugawa Ieshige;
1760 Tokugawa Ieharu; 1786 -; 1787 Tokugawa Ienari; 1837 Tokugawa Ieyoshi; 1853 Tokugawa Iesada; 1858 Tokugawa Iemochi; 1866 Tokugawa Yoshinobu"""),
    ("The Caliphate", "caliph", 1258, """
632 Abu Bakr; 634 Umar; 644 Uthman; 656 Ali; 661 Mu'awiya I; 680 Yazid I; 683 Mu'awiya II; 684 Marwan I; 685 Abd al-Malik; 705 Al-Walid I; 715 Sulayman; 717 Umar II; 720 Yazid II; 724 Hisham;
743 Al-Walid II; 744 Yazid III; 744 Ibrahim; 744 Marwan II; 750 Al-Saffah; 754 Al-Mansur; 775 Al-Mahdi; 785 Al-Hadi; 786 Harun al-Rashid; 809 Al-Amin; 813 Al-Ma'mun; 833 Al-Mu'tasim; 842 Al-Wathiq;
847 Al-Mutawakkil; 861 Al-Muntasir; 862 Al-Musta'in; 866 Al-Mu'tazz; 869 Al-Muhtadi; 870 Al-Mu'tamid; 892 Al-Mu'tadid; 902 Al-Muktafi; 908 Al-Muqtadir; 932 Al-Qahir; 934 Al-Radi; 940 Al-Muttaqi; 944 Al-Mustakfi;
946 Al-Muti'; 974 Al-Ta'i'; 991 Al-Qadir; 1031 Al-Qa'im; 1075 Al-Muqtadi; 1094 Al-Mustazhir; 1118 Al-Mustarshid; 1135 Al-Rashid; 1136 Al-Muqtafi; 1160 Al-Mustanjid; 1170 Al-Mustadi; 1180 Al-Nasir; 1225 Al-Zahir;
1226 Al-Mustansir; 1242 Al-Musta'sim"""),
    ("The Holy Roman Empire", "emperor or king", 1806, """
800 >The Frankish Empire; 800 Charlemagne; 814 Louis the Pious; 840 Lothair I; 855 Louis II; 875 Charles the Bald; 877 -; 881 Charles the Fat; 888 -;
962 >The Holy Roman Empire; 962 Otto I; 973 Otto II; 983 Otto III; 1002 Henry II; 1024 Conrad II; 1039 Henry III; 1056 Henry IV; 1105 Henry V; 1125 Lothair III; 1137 -; 1138 Conrad III; 1152 Frederick Barbarossa;
1190 Henry VI; 1197 -; 1198 Philip of Swabia and Otto IV, rivals; 1208 Otto IV; 1215 Frederick II; 1250 -; 1273 Rudolf I; 1291 -; 1292 Adolf; 1298 Albert I; 1308 Henry VII; 1313 -; 1314 Louis IV; 1347 Charles IV; 1378 Wenceslaus; 1400 Rupert; 1410 -; 1411 Sigismund;
1437 -; 1438 Albert II; 1439 -; 1440 Frederick III; 1493 Maximilian I; 1519 Charles V; 1556 Ferdinand I; 1564 Maximilian II; 1576 Rudolf II; 1612 Matthias; 1619 Ferdinand II; 1637 Ferdinand III; 1657 -; 1658 Leopold I;
1705 Joseph I; 1711 Charles VI; 1740 -; 1742 Charles VII; 1745 Francis I; 1765 Joseph II; 1790 Leopold II; 1792 Francis II"""),
    ("France", "king", 1792, """
987 Hugh Capet; 996 Robert II; 1031 Henry I; 1060 Philip I; 1108 Louis VI; 1137 Louis VII; 1180 Philip II; 1223 Louis VIII; 1226 Louis IX; 1270 Philip III; 1285 Philip IV; 1314 Louis X; 1316 John I; 1316 Philip V;
1322 Charles IV; 1328 Philip VI; 1350 John II; 1364 Charles V; 1380 Charles VI; 1422 Charles VII; 1461 Louis XI; 1483 Charles VIII; 1498 Louis XII; 1515 Francis I; 1547 Henry II; 1559 Francis II; 1560 Charles IX;
1574 Henry III; 1589 Henry IV; 1610 Louis XIII; 1643 Louis XIV; 1715 Louis XV; 1774 Louis XVI"""),
    ("France", "ruler", None, """
1792 -; 1799 Napoleon Bonaparte; 1814 Louis XVIII; 1815 Napoleon, for a hundred days; 1815 Louis XVIII; 1824 Charles X; 1830 Louis-Philippe I; 1848 Louis-Napoléon Bonaparte; 1852 Emperor Napoleon III; 1870 -;
1871 Adolphe Thiers; 1873 Patrice de MacMahon; 1879 Jules Grévy; 1887 Sadi Carnot; 1894 Jean Casimir-Perier; 1895 Félix Faure; 1899 Émile Loubet; 1906 Armand Fallières; 1913 Raymond Poincaré; 1920 Paul Deschanel;
1920 Alexandre Millerand; 1924 Gaston Doumergue; 1931 Paul Doumer; 1932 Albert Lebrun; 1940 Philippe Pétain; 1944 Charles de Gaulle; 1946 -; 1947 Vincent Auriol; 1954 René Coty; 1959 Charles de Gaulle; 1969 Georges Pompidou;
1974 Valéry Giscard d'Estaing; 1981 François Mitterrand; 1995 Jacques Chirac; 2007 Nicolas Sarkozy; 2012 François Hollande; 2017 Emmanuel Macron"""),
    ("England", "king or queen", None, """
927 Æthelstan; 939 Edmund I; 946 Eadred; 955 Eadwig; 959 Edgar; 975 Edward the Martyr; 978 Æthelred the Unready; 1013 Sweyn Forkbeard; 1014 Æthelred the Unready; 1016 Edmund Ironside; 1016 Cnut; 1035 Harold Harefoot; 1040 Harthacnut;
1042 Edward the Confessor; 1066 Harold II; 1066 William I, the Conqueror; 1087 William II; 1100 Henry I; 1135 Stephen; 1154 Henry II; 1189 Richard I; 1199 John; 1216 Henry III; 1272 Edward I; 1307 Edward II; 1327 Edward III;
1377 Richard II; 1399 Henry IV; 1413 Henry V; 1422 Henry VI; 1461 Edward IV; 1470 Henry VI; 1471 Edward IV; 1483 Edward V; 1483 Richard III; 1485 Henry VII; 1509 Henry VIII; 1547 Edward VI; 1553 Mary I; 1558 Elizabeth I;
1603 >England and Scotland; 1603 James I; 1625 Charles I; 1649 -; 1653 Oliver Cromwell, Lord Protector; 1658 Richard Cromwell, Lord Protector; 1659 -; 1660 Charles II; 1685 James II; 1688 -; 1689 William III and Mary II; 1694 William III; 1702 Anne;
1707 >Great Britain; 1714 George I; 1727 George II; 1760 George III; 1801 >The United Kingdom; 1820 George IV; 1830 William IV; 1837 Victoria; 1901 Edward VII; 1910 George V; 1936 Edward VIII; 1936 George VI; 1952 Elizabeth II; 2022 Charles III"""),
    ("Britain", "prime minister", None, """
1721 Robert Walpole; 1742 Lord Wilmington; 1743 Henry Pelham; 1754 Duke of Newcastle; 1756 Duke of Devonshire; 1757 Duke of Newcastle; 1762 Lord Bute; 1763 George Grenville; 1765 Lord Rockingham; 1766 William Pitt the Elder;
1768 Duke of Grafton; 1770 Lord North; 1782 Lord Rockingham; 1782 Lord Shelburne; 1783 Duke of Portland; 1783 William Pitt the Younger; 1801 Henry Addington; 1804 William Pitt the Younger; 1806 Lord Grenville; 1807 Duke of Portland;
1809 Spencer Perceval; 1812 Lord Liverpool; 1827 George Canning; 1827 Lord Goderich; 1828 Duke of Wellington; 1830 Earl Grey; 1834 Lord Melbourne; 1834 Duke of Wellington; 1834 Robert Peel; 1835 Lord Melbourne; 1841 Robert Peel; 1846 Lord John Russell;
1852 Lord Derby; 1852 Lord Aberdeen; 1855 Lord Palmerston; 1858 Lord Derby; 1859 Lord Palmerston; 1865 Lord John Russell; 1866 Lord Derby; 1868 Benjamin Disraeli; 1868 William Gladstone; 1874 Benjamin Disraeli; 1880 William Gladstone;
1885 Lord Salisbury; 1886 William Gladstone; 1886 Lord Salisbury; 1892 William Gladstone; 1894 Lord Rosebery; 1895 Lord Salisbury; 1902 Arthur Balfour; 1905 Henry Campbell-Bannerman; 1908 H. H. Asquith; 1916 David Lloyd George; 1922 Bonar Law;
1923 Stanley Baldwin; 1924 Ramsay MacDonald; 1924 Stanley Baldwin; 1929 Ramsay MacDonald; 1935 Stanley Baldwin; 1937 Neville Chamberlain; 1940 Winston Churchill; 1945 Clement Attlee; 1951 Winston Churchill; 1955 Anthony Eden; 1957 Harold Macmillan;
1963 Alec Douglas-Home; 1964 Harold Wilson; 1970 Edward Heath; 1974 Harold Wilson; 1976 James Callaghan; 1979 Margaret Thatcher; 1990 John Major; 1997 Tony Blair; 2007 Gordon Brown; 2010 David Cameron; 2016 Theresa May; 2019 Boris Johnson;
2022 Liz Truss; 2022 Rishi Sunak; 2024 Keir Starmer"""),
    ("The Mongol Empire", "great khan", 1279, "1206 Genghis Khan; 1227 -; 1229 Ögedei Khan; 1241 -; 1246 Güyük Khan; 1248 -; 1251 Möngke Khan; 1259 -; 1260 Kublai Khan"),
    ("The Ottoman Empire", "sultan", 1922, """
1299 Osman I; 1324 Orhan; 1362 Murad I; 1389 Bayezid I; 1402 -; 1413 Mehmed I; 1421 Murad II; 1444 Mehmed II; 1446 Murad II; 1451 Mehmed II, the Conqueror; 1481 Bayezid II; 1512 Selim I; 1520 Suleiman the Magnificent; 1566 Selim II;
1574 Murad III; 1595 Mehmed III; 1603 Ahmed I; 1617 Mustafa I; 1618 Osman II; 1622 Mustafa I; 1623 Murad IV; 1640 Ibrahim; 1648 Mehmed IV; 1687 Suleiman II; 1691 Ahmed II; 1695 Mustafa II; 1703 Ahmed III; 1730 Mahmud I;
1754 Osman III; 1757 Mustafa III; 1774 Abdul Hamid I; 1789 Selim III; 1807 Mustafa IV; 1808 Mahmud II; 1839 Abdülmecid I; 1861 Abdülaziz; 1876 Murad V; 1876 Abdul Hamid II; 1909 Mehmed V; 1918 Mehmed VI"""),
    ("Russia", "ruler", None, """
1462 >Moscow; 1462 Ivan III; 1505 Vasily III; 1533 Ivan IV, the Terrible; 1547 >Russia; 1584 Feodor I; 1598 Boris Godunov; 1605 Feodor II; 1605 False Dmitry; 1606 Vasily IV; 1610 -; 1613 Michael I; 1645 Alexis; 1676 Feodor III;
1682 Peter I, the Great, at first with Ivan V; 1725 Catherine I; 1727 Peter II; 1730 Anna; 1740 Ivan VI; 1741 Elizabeth; 1762 Peter III; 1762 Catherine II, the Great; 1796 Paul I; 1801 Alexander I; 1825 Nicholas I; 1855 Alexander II;
1881 Alexander III; 1894 Nicholas II; 1917 Alexander Kerensky; 1917 Vladimir Lenin; 1922 >The Soviet Union; 1924 Joseph Stalin; 1953 Nikita Khrushchev; 1964 Leonid Brezhnev; 1982 Yuri Andropov; 1984 Konstantin Chernenko; 1985 Mikhail Gorbachev;
1991 >Russia; 1991 Boris Yeltsin; 1999 Vladimir Putin; 2008 Dmitry Medvedev; 2012 Vladimir Putin"""),
    ("Spain", "ruler", None, """
1479 Isabella I and Ferdinand II; 1504 Joanna and Ferdinand II; 1516 Charles I; 1556 Philip II; 1598 Philip III; 1621 Philip IV; 1665 Charles II; 1700 Philip V; 1724 Louis I; 1724 Philip V; 1746 Ferdinand VI; 1759 Charles III;
1788 Charles IV; 1808 Joseph Bonaparte; 1813 Ferdinand VII; 1833 Isabella II; 1868 -; 1870 Amadeo I; 1873 -; 1874 Alfonso XII; 1885 -; 1886 Alfonso XIII; 1931 -; 1939 Francisco Franco; 1975 Juan Carlos I; 2014 Felipe VI"""),
    ("The Mughal Empire", "emperor", 1857, """
1526 Babur; 1530 Humayun; 1540 -; 1555 Humayun; 1556 Akbar; 1605 Jahangir; 1627 -; 1628 Shah Jahan; 1658 Aurangzeb; 1707 Bahadur Shah I; 1712 Jahandar Shah; 1713 Farrukhsiyar; 1719 Muhammad Shah; 1748 Ahmad Shah; 1754 Alamgir II;
1759 Shah Alam II; 1806 Akbar II; 1837 Bahadur Shah II"""),
    ("Iran", "ruler", None, """
1501 >Persia; 1501 Ismail I; 1524 Tahmasp I; 1576 Ismail II; 1578 Mohammad Khodabanda; 1587 Abbas the Great; 1629 Safi; 1642 Abbas II; 1666 Suleiman I; 1694 Soltan Hoseyn; 1722 -; 1736 Nader Shah; 1747 -; 1751 Karim Khan Zand; 1779 -;
1789 Agha Mohammad Khan; 1797 Fath-Ali Shah; 1834 Mohammad Shah; 1848 Naser al-Din Shah; 1896 Mozaffar ad-Din Shah; 1907 Mohammad Ali Shah; 1909 Ahmad Shah; 1925 Reza Shah; 1935 >Iran; 1941 Mohammad Reza Shah;
1979 Ruhollah Khomeini; 1989 Ali Khamenei"""),
    ("The United States", "president", None, """
1789 George Washington; 1797 John Adams; 1801 Thomas Jefferson; 1809 James Madison; 1817 James Monroe; 1825 John Quincy Adams; 1829 Andrew Jackson; 1837 Martin Van Buren; 1841 William Henry Harrison; 1841 John Tyler; 1845 James K. Polk;
1849 Zachary Taylor; 1850 Millard Fillmore; 1853 Franklin Pierce; 1857 James Buchanan; 1861 Abraham Lincoln; 1865 Andrew Johnson; 1869 Ulysses S. Grant; 1877 Rutherford B. Hayes; 1881 James A. Garfield; 1881 Chester A. Arthur;
1885 Grover Cleveland; 1889 Benjamin Harrison; 1893 Grover Cleveland; 1897 William McKinley; 1901 Theodore Roosevelt; 1909 William Howard Taft; 1913 Woodrow Wilson; 1921 Warren G. Harding; 1923 Calvin Coolidge; 1929 Herbert Hoover;
1933 Franklin D. Roosevelt; 1945 Harry S. Truman; 1953 Dwight D. Eisenhower; 1961 John F. Kennedy; 1963 Lyndon B. Johnson; 1969 Richard Nixon; 1974 Gerald Ford; 1977 Jimmy Carter; 1981 Ronald Reagan; 1989 George H. W. Bush;
1993 Bill Clinton; 2001 George W. Bush; 2009 Barack Obama; 2017 Donald Trump; 2021 Joe Biden; 2025 Donald Trump"""),
    ("Germany", "ruler", None, """
1871 Emperor Wilhelm I; 1888 Emperor Frederick III; 1888 Emperor Wilhelm II; 1918 Friedrich Ebert; 1925 Paul von Hindenburg; 1933 Adolf Hitler; 1945 -; 1949 >West Germany; 1949 Konrad Adenauer; 1963 Ludwig Erhard; 1966 Kurt Georg Kiesinger;
1969 Willy Brandt; 1974 Helmut Schmidt; 1982 Helmut Kohl; 1990 >Germany; 1998 Gerhard Schröder; 2005 Angela Merkel; 2021 Olaf Scholz; 2025 Friedrich Merz"""),
    ("Turkey", "president", None, """
1923 Mustafa Kemal Atatürk; 1938 İsmet İnönü; 1950 Celâl Bayar; 1960 Cemal Gürsel; 1966 Cevdet Sunay; 1973 Fahri Korutürk; 1980 Kenan Evren; 1989 Turgut Özal; 1993 Süleyman Demirel; 2000 Ahmet Necdet Sezer; 2007 Abdullah Gül;
2014 Recep Tayyip Erdoğan"""),
    ("India", "prime minister", None, """
1947 Jawaharlal Nehru; 1964 Gulzarilal Nanda; 1964 Lal Bahadur Shastri; 1966 Gulzarilal Nanda; 1966 Indira Gandhi; 1977 Morarji Desai; 1979 Charan Singh; 1980 Indira Gandhi; 1984 Rajiv Gandhi; 1989 V. P. Singh; 1990 Chandra Shekhar;
1991 P. V. Narasimha Rao; 1996 Atal Bihari Vajpayee; 1996 H. D. Deve Gowda; 1997 Inder Kumar Gujral; 1998 Atal Bihari Vajpayee; 2004 Manmohan Singh; 2014 Narendra Modi"""),
]


def parse():
    """[(office, last year or None, [(year, state, name or None)])], in order; stops at a line out of order."""
    out = []
    for state, office, last, text in LINES:
        rows = []
        for part in filter(None, (p.strip() for p in text.split(";"))):
            y, name = part.split(None, 1)
            y = int(y)
            if name.startswith(">"):
                state = name[1:]
                if rows and rows[-1][0] < y and rows[-1][2]:  # (the state's name changes, the ruler doesn't)
                    rows.append((y, state, rows[-1][2]))
                continue
            if rows and rows[-1][0] == y and rows[-1][1] == state and rows[-1][2] and len(rows) > 1 and rows[-2][2] == rows[-1][2]:
                rows.pop()  # (a new ruler in the very year of the new name)
            if rows and y < rows[-1][0]:
                raise SystemExit(f"tools/rulers.py: {state}: {y} {name} comes after {rows[-1][0]}")
            rows.append((y, state, None if name == "-" else name))
        out.append((office, last, rows))
    return out
