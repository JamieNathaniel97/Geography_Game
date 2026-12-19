"""Historical flags for the timelines and stories (Timelines.md "Historical flags and symbols"; the user, 2026-12-18).

Each polity shows the flag it actually used in the year on the slider, dated and in context (its card, the story's
legend, beside a caption): never as decoration, never on the splash, the icon or a menu. That includes Nazi Germany's
swastika flag, the Imperial Japanese Army's rising-sun war flag, the Soviet hammer and sickle and colonial flags, shown
for historical accuracy (see CREDITS.md: Germany's §86a exemption for historical and educational use).

FLAGS: key -> (Wikimedia Commons file, what it is). A story's holder lists its flags as [(from year, key), ...].
tools/fetch_hist_flags.py downloads each one (data/flags/hist/<key>.webp) with its licence (data/flags/hist/credits.json).
"""

FLAGS = {
    # ---- Germany
    "de-bwr": ("Flag of Germany (1867–1918).svg", "black, white and red: the North German Confederation and the German Empire (1867–1918), and again 1933–1935"),
    "de-brg-32": ("Flag of Germany (3-2).svg", "black, red and gold: the German Confederation (adopted 1848) and the Weimar Republic (1919–1933)"),
    "de-1933": ("Flag of Germany (1933–1935).svg", "black, white and red, a national flag again 1933–1935 (flown beside the Nazi Party's swastika flag)"),
    "de-1935": ("Flag of Germany (1935–1945).svg", "the swastika flag, Germany's only national flag 1935–1945"),
    "de": ("Flag of Germany.svg", "black, red and gold: West Germany from 1949, East Germany 1949–1959, Germany since 1990"),
    "gdr": ("Flag of the German Democratic Republic.svg", "East Germany, 1959–1990: hammer, compass and wreath"),
    "prussia-1803": ("Flag of the Kingdom of Prussia (1803-1892).svg", "the Kingdom of Prussia, 1803–1892"),
    "habsburg": ("Flag of the Habsburg Monarchy.svg", "black and yellow of the Habsburgs: the Austrian Empire"),
    "saar-1920": ("Flag of Saar 1920-1935.svg", "the Saar Basin under the League of Nations, 1920–1935"),
    "saar-1947": ("Flag of Saar (1947–1956).svg", "the Saar Protectorate, 1947–1956"),
    "danzig": ("Flag of the Free City of Danzig.svg", "the Free City of Danzig, 1920–1939"),
    "bohemia-moravia": ("Flag of the Protectorate of Bohemia and Moravia.svg", "the Protectorate of Bohemia and Moravia, 1939–1945"),
    # ---- the Allies
    "uk": ("Flag of the United Kingdom.svg", "the United Kingdom (the Union Flag)"),
    "fr": ("Flag of France.svg", "France"),
    "su-1936": ("Flag of the Soviet Union (1936 – 1955).svg", "the Soviet Union, 1936–1955"),
    "su": ("Flag of the Soviet Union.svg", "the Soviet Union, 1955–1991"),
    "us-1837": ("Flag of the United States (1837–1845).svg", "the United States, 26 stars (1837–1845)"),
    "us-1845": ("Flag of the United States (1845–1846).svg", "the United States, 27 stars (1845–1846)"),
    "us-1846": ("Flag of the United States (1846–1847).svg", "the United States, 28 stars (1846–1847)"),
    "us-1847": ("Flag of the United States (1847–1848).svg", "the United States, 29 stars (1847–1848)"),
    "us-1848": ("Flag of the United States (1848–1851).svg", "the United States, 30 stars (1848–1851)"),
    "us-1851": ("Flag of the United States (1851–1858).svg", "the United States, 31 stars (1851–1858)"),
    "us-1912": ("Flag of the United States (1912-1959).svg", "the United States, 48 stars (1912–1959)"),
    "us-1959": ("Flag of the United States (1959–1960).svg", "the United States, 49 stars (1959–1960)"),
    "us": ("Flag of the United States.svg", "the United States, 50 stars (since 1960)"),
    # ---- Japan and East Asia
    "jp-1870": ("Flag of Japan (1870–1999).svg", "Japan's Hinomaru, 1870–1999"),
    "jp-army": ("War flag of the Imperial Japanese Army (1868–1945).svg", "the rising-sun war flag of the Imperial Japanese Army, 1870–1945"),
    "manchukuo": ("Flag of Manchukuo.svg", "Manchukuo, Japan's puppet state in Manchuria, 1932–1945"),
    "korea-1899": ("Flag of Korea (1899).svg", "the Korean Empire, 1897–1910"),
    "qing-1889": ("Flag of China (1889–1912).svg", "the Qing dynasty's yellow dragon flag, 1889–1912"),
    "roc": ("Flag of the Republic of China.svg", "the Republic of China, since 1928"),
    # ---- Mexico and its neighbours
    "new-spain": ("Flag of Cross of Burgundy.svg", "Spain's Cross of Burgundy, flown in New Spain"),
    "mx-1821": ("Bandera del Primer Imperio Mexicano.svg", "the First Mexican Empire, 1821–1823"),
    "mx-1823": ("Bandera Histórica de la República Mexicana (1824-1918).svg", "the Mexican Republic, 1823–1864 and 1867–1893"),
    "mx-1864": ("Flag of the Second Mexican Empire.svg", "the Second Mexican Empire, 1864–1867"),
    "mx-1893": ("Flag of Mexico (1893–1916).svg", "Mexico, 1893–1916"),
    "mx-1916": ("Flag of Mexico (1916–1934).svg", "Mexico, 1916–1934"),
    "mx-1934": ("Flag of Mexico (1934-1968).svg", "Mexico, 1934–1968"),
    "mx": ("Flag of Mexico.svg", "Mexico, since 1968"),
    "texas-1836": ("Flag of the Republic of Texas (1836–1839).svg", "the Republic of Texas, 1836–1839"),
    "texas": ("Flag of Texas.svg", "the Lone Star flag: the Republic of Texas from 1839"),
    "fedca": ("Flag of the Federal Republic of Central America.svg", "the Federal Republic of Central America, 1823–1841"),
    "yucatan": ("Flag of the Republic of Yucatan.svg", "the Republic of Yucatán, 1841–1848"),
    # ---- Britain and Ireland
    "england": ("Flag of England.svg", "England: St George's Cross"),
    "scotland": ("Flag of Scotland.svg", "Scotland: the Saltire"),
    "gb-1707": ("Flag of Great Britain (1707–1800).svg", "the Kingdom of Great Britain, 1707–1800 (the first Union Flag)"),
    "ie": ("Flag of Ireland.svg", "Ireland's tricolour: the Irish Free State from 1922, Ireland's flag in its 1937 constitution"),
    # ---- Italy
    "sardinia-1848": ("Flag of the Kingdom of Sardinia (1848-1851).svg", "the Kingdom of Sardinia, 1848–1851"),
    "two-sicilies-1816": ("Flag of the Kingdom of the Two Sicilies (1816).svg", "the Kingdom of the Two Sicilies, 1816–1860"),
    "papal-1825": ("Flag of the Papal States (1825-1870).svg", "the Papal States, 1825–1870"),
    "it-1861": ("Flag of Italy (1861–1946).svg", "the Kingdom of Sardinia from 1851, then the Kingdom of Italy, 1861–1946"),
    "it": ("Flag of Italy.svg", "the Italian Republic, since 1946"),
    "yu-1946": ("Flag of Yugoslavia (1946-1992).svg", "Yugoslavia, 1946–1992"),
    # ---- Poland and its neighbours
    "teutonic": ("Flag of the Teutonic Order.svg", "the banner of the Teutonic Order"),
    "prussia-1750": ("Flag of the Kingdom of Prussia (1750-1801).svg", "the Kingdom of Prussia, 1750–1801"),
    "pl-1919": ("Flag of Poland (1919–1928).svg", "the Republic of Poland, 1919–1928"),
    "pl-1928": ("Flag of Poland (1928–1980).svg", "Poland, 1928–1980"),
    "lt-1918": ("Flag of Lithuania (1918–1940).svg", "Lithuania, 1918–1940"),
    "gr-1822": ("Flag of Greece (1822-1978).svg", "Greece's flag on land, 1822–1978 (except 1970–1975)"),
    "crete-1898": ("Flag of Cretan State.svg", "the Cretan State, 1898–1913"),
    "bg-1879": ("Flag of Bulgaria.svg", "Bulgaria, 1879–1946 (and again since 1990)"),
    "ottoman-1844": ("Flag of the Ottoman Empire (1844–1922).svg", "the Ottoman Empire, 1844–1922 (flown by Ankara's government too)"),
    "tr": ("Flag of Turkey.svg", "the Republic of Turkey (its design fixed in law in 1936)"),
    "hejaz-1917": ("Flag of Hejaz (1917).svg", "the Kingdom of Hejaz, 1917–1920"),
    "am-1918": ("Flag of Armenia (1918–1922).svg", "the First Republic of Armenia, 1918–1920"),
    "nejd-1921": ("Flag of the Sultanate of Nejd.svg", "the Sultanate of Nejd, 1921–1926"),
    "hejaznejd-1926": ("Flag of the Kingdom of Hejaz and Nejd.svg", "the Kingdom of Hejaz and Nejd, 1926–1932"),
    "sa-1932": ("Flag of Saudi Arabia (1932–1934).svg", "Saudi Arabia, 1932–1934"),
    "sa-1934": ("Flag of Saudi Arabia (1934–1938).svg", "Saudi Arabia, 1934–1938"),
    "sa-1938": ("Flag of Saudi Arabia (1938–1973).svg", "Saudi Arabia, 1938–1973"),
    "yemen-1927": ("Flag of the Mutawakkilite Kingdom of Yemen.svg", "the Kingdom of Yemen, 1927–1962"),
}
