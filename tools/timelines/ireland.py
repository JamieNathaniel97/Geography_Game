"""Ireland, 1801–1998 (Timelines.md priority 3, "Ireland", kind C, 1801–1949): a story on the time machine's world map: the Union (1801); Catholics let into Parliament (1829); the Great
Famine (1845–1852); Home Rule and Ulster's Covenant (1912); the Easter Rising (1916); the war of independence and partition (1919–1921); the Free State and the Civil War (1922); the border kept (1925);
the constitution of 1937; the war years; the Republic (1949). One more moment, 1998, says how the claim to the whole island ended.

Shapes: today's countries (the app's world map; Northern Ireland is the United Kingdom's part of the island), and Ulster's nine counties from Natural Earth's counties. Not shown: the three naval ports that Britain kept until 1938 (markers show them), and the land the
two sides of the Civil War held.

Facts from English Wikipedia, in my own words, read 2026-12-26: "Acts of Union 1800", "Catholic emancipation" (O'Connell's election in Clare, 1828; the Relief Act of 1829), "Great Famine (Ireland)" (between 775,000 and 1.5 million dead, about one million by most counts; over a million more
emigrated; food was still exported), "Irish Land Acts" (97% of farmers were tenants in 1870), "Irish Home Rule movement" (the bills of 1886, 1893 and 1912), "Ulster Covenant" (471,414 signed), "Easter Rising" (24 to 29 April 1916; sixteen leaders executed), "1918 Irish general election" (73 of 105
seats), "Irish War of Independence" (2,346 dead), "Partition of Ireland" (3 May 1921), "Anglo-Irish Treaty" (6 December 1921), "Irish Civil War" (28 June 1922 to 24 May 1923; Collins killed in August 1922), "Irish Free State", "Irish Boundary Commission" (3 December
1925), "Constitution of Ireland" (29 December 1937; Articles 2 and 3), "Treaty Ports (Ireland)" (1938), "Irish neutrality during World War II" (at least 50,000 Irish citizens in the British Army), "Belfast Blitz" (987 dead), "Republic of Ireland Act 1948" (in force 18 April 1949), "The
Troubles" (more than 3,500 dead) and "Good Friday Agreement" (10 April 1998).
"""
import functools

import tlkit
from worldstory import cells, stop

TITLE = "Ireland, 1801–1998"
KIND, MAP, GROUP = "story", "world", "country"
SUBJECTS = ["IRL"]
MIN, MAX = 1801, 1999
CREDIT = "Borders: the app's world map (Natural Earth). Flags: Wikimedia Commons."

GREEN = "#3f9f5f"
HOLDERS = {
    "union": {"n": "Ireland, ruled from London", "short": "Ireland", "col": GREEN, "hatch": True, "inner": True, "years": "in the United Kingdom, 1801–1921", "note": "A viceroy in Dublin Castle ran it for the government in London, and it sent about 100 MPs to Parliament there."},
    "ulster": {"n": "Ulster, Ireland's northern province", "short": "Ulster", "col": "#d99a3a", "hatch": True, "inner": True, "note": "Nine counties. Protestants were a majority in the north-east, and Catholics in the south and west."},
    "gb": {"n": "Great Britain, in the United Kingdom", "short": "Great Britain", "col": "#4c7cc2", "flags": [(MIN, "uk")], "cap": "London"},
    "ni": {"n": "Northern Ireland, part of the United Kingdom", "short": "Northern Ireland", "col": "#4c7cc2", "flags": [(MIN, "uk")], "years": "since 1921", "cap": "Belfast", "note": "Six of Ulster's nine counties. It had its own parliament from 1921 to 1972."},
    "free": {"n": "The Irish Free State", "short": "Irish Free State", "col": GREEN, "flags": [(MIN, "ie")], "years": "1922–1937", "cap": "Dublin", "note": "It ruled itself within the British Empire, as Canada did."},
    "south": {"n": "The 26 counties that were to rule themselves", "short": "Ireland", "col": GREEN, "hatch": True, "inner": True, "years": "1921–1922", "note": "Britain called them Southern Ireland. The Dáil in Dublin called all of Ireland a republic."},
    "ie": {"n": "Ireland", "short": "Ireland", "col": GREEN, "flags": [(MIN, "ie")], "years": "under that name since 1937, a republic since 1949", "cap": "Dublin", "note": "Its constitution claimed Northern Ireland too, until 1999."},
}


@functools.cache
def pieces():
    ie, uk = tlkit.country("IRL"), tlkit.country("GBR")
    ni = max((p for p in uk.geoms if p.bounds[2] < -5 and p.bounds[1] < 55.1 and p.bounds[3] > 54.5), key=lambda p: p.area)
    ni = tlkit.polygonal(uk.intersection(ni.buffer(0.02)))
    gb = tlkit.polygonal(uk.difference(ni.buffer(0.02)))
    three = tlkit.polygonal(ie.intersection(tlkit.admin1("IRL", ["Donegal", "Cavan", "Monaghan"])))
    island = tlkit.union(ie, ni)
    return cells([
        (1801.0, {"union": island, "gb": gb}),
        (1912.6, {"ulster": tlkit.union(ni, three), "union": island, "gb": gb}),
        (1916.2, {"union": island, "gb": gb}),
        (1921.33, {"ni": ni, "south": ie, "gb": gb}),
        (1922.93, {"ni": ni, "free": ie, "gb": gb}),
        (1937.99, {"ni": ni, "ie": ie, "gb": gb}),
    ], HOLDERS, tol=0.012, tiny=0.01, clip="50")


V = tlkit.view
V_IE = V(-11.0, 51.2, -5.0, 55.6)
V_BOTH = V(-11.0, 49.7, 2.2, 58.9)
V_N = V(-9.0, 53.5, -5.2, 55.5)
DUBLIN, BELFAST, CORK, LONDON = (-6.26, 53.35), (-5.93, 54.6), (-8.47, 51.9), (-0.12, 51.5)
STOPS = [
    stop(1801.0, "On 1 January 1801 Ireland and Britain become one United Kingdom. Dublin loses its parliament. Most Irish people are Catholic, and no Catholic may be an MP.", V_BOTH,
         [("city", *DUBLIN, "Dublin"), ("capital", *LONDON, "London")]),
    stop(1829.3, "In 1828 the voters of Clare elect Daniel O'Connell, a Catholic, who can't take his seat. London fears a civil war. In 1829 it lets Catholics into Parliament.", V_IE,
         [("star", -8.98, 52.84, "Ennis, Clare"), ("city", *DUBLIN, "Dublin")]),
    stop(1847.0, "From 1845 disease ruins the potatoes that the poor live on. By 1852 about a million people have died, and a million more have left. Ships still take food to Britain.", V_BOTH,
         [("city", -9.27, 51.55, "Skibbereen"), ("ship", -4.6, 53.62, ""), ("city", -2.98, 53.41, "Liverpool")]),
    stop(1886.45, "Nearly all farmers rent their land, until new laws help them to buy it. Irish MPs ask for Home Rule, a parliament in Dublin. London says no in 1886, and in 1893.", V_BOTH,
         [("city", *DUBLIN, "Dublin"), ("capital", *LONDON, "London")]),
    stop(1912.74, "In 1912 a third Home Rule bill looks sure to pass. In Ulster many Protestants fear a Catholic parliament in Dublin. Nearly 500,000 people sign a pledge against it.", V_IE,
         [("city", *BELFAST, "Belfast"), ("city", *DUBLIN, "Dublin")]),
    stop(1916.32, "The bill passes, but the First World War puts it off. At Easter 1916 rebels seize the middle of Dublin and proclaim a republic. Britain has 16 leaders executed.", V_IE,
         [("battle", *DUBLIN, "Dublin")]),
    stop(1919.06, "Many are shocked. In 1918 Sinn Féin, which wants a republic, wins 73 of Ireland's 105 seats. Its MPs meet in Dublin, not London, and declare independence.", V_IE,
         [("star", *DUBLIN, "Dublin")]),
    stop(1920.95, "The IRA attacks police and soldiers. Britain sends the \"Black and Tans\", who take revenge on ordinary people. By the truce of July 1921 over 2,300 have died.", V_IE,
         [("battle", *CORK, "Cork"), ("battle", *DUBLIN, "Dublin")]),
    stop(1921.36, "In May 1921 Britain divides the island. Six counties in the north-east, with a Protestant majority, become Northern Ireland, with a parliament in Belfast.", V_IE,
         [("capital", *BELFAST, "Belfast"), ("city", *DUBLIN, "Dublin")]),
    stop(1921.94, "In December Michael Collins and others sign a treaty in London. The rest of Ireland will rule itself, but in the British Empire, with an oath to its king.", V_BOTH,
         [("treaty", *LONDON, "London"), ("city", *DUBLIN, "Dublin")]),
    stop(1922.65, "The Dáil, Dublin's parliament, accepts it by 64 votes to 57. From June 1922 the two sides fight a civil war. Collins is shot dead. His side wins in 1923.", V_IE,
         [("battle", *DUBLIN, "Dublin"), ("battle", -8.86, 51.81, "Béal na Bláth")]),
    stop(1922.95, "On 6 December 1922 the Irish Free State begins. Northern Ireland may join it, but chooses to stay in the United Kingdom.", V_IE,
         [("capital", *DUBLIN, "Dublin"), ("capital", *BELFAST, "Belfast")]),
    stop(1925.93, "Many expect the border to move. A commission draws a new line, but the plan leaks to a newspaper. In December 1925 all sides agree to leave it as it is.", V_N,
         [("city", -7.32, 55.0, "Derry"), ("city", -6.34, 54.18, "Newry"), ("capital", *BELFAST, "Belfast")]),
    stop(1938.5, "On 29 December 1937 a new constitution names the country Ireland, or Éire, and claims the whole island. In 1938 Britain hands back three naval ports.", V_IE,
         [("ship", -7.5, 55.13, "Lough Swilly"), ("ship", -9.85, 51.65, "Berehaven"), ("ship", -8.3, 51.83, "Cobh")]),
    stop(1941.35, "Ireland stays out of the Second World War, though at least 50,000 of its people join Britain's army. In 1941 German bombs kill nearly 1,000 people in Belfast.", V_IE,
         [("battle", *BELFAST, "Belfast"), ("capital", *DUBLIN, "Dublin")]),
    stop(1949.3, "On Easter Monday, 18 April 1949, Ireland becomes a republic, and leaves the Commonwealth. Northern Ireland stays in the United Kingdom.", V_BOTH,
         [("star", *DUBLIN, "Dublin"), ("capital", *BELFAST, "Belfast")]),
    stop(1998.3, "In Northern Ireland over 3,500 people die in the Troubles, from the late 1960s. In 1998 both parts vote for peace: Ireland will unite only if both choose it.", V_IE,
         [("treaty", *BELFAST, "Belfast"), ("capital", *DUBLIN, "Dublin")]),
]
