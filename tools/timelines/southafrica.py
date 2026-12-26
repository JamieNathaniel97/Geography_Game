"""South Africa, 1652–1994 (Timelines.md priority 2, kind C; the provinces timeline, kind A, is za.py): a story on the
time machine's world map.

The Dutch East India Company's station at the Cape (1652) and its colony's spread inland; Britain's conquest (1795,
1806) and the eastern frontier with the Xhosa; the Zulu Kingdom; the Great Trek and the Boer republics (Natalia, the
South African Republic, the Orange Free State, the Nieuwe Republiek); Basutoland; the diamond and gold rushes; the
Anglo-Zulu War and both Boer wars; the Union (1910); South West Africa (1915–1990); apartheid, the homelands and the
end of apartheid (1994).

Shapes: the Dutch colony's growth, the Orange Free State, the South African Republic, Natal and Zululand are
Cliopatria's (the time machine's own data, CC BY 4.0). The Nieuwe Republiek is drawn by hand around Vryheid (Cliopatria
puts it by the coast, in the north-east of Zululand). Cliopatria draws the British Cape Colony reaching
the Kei and beyond by 1820, so the eastern frontier is drawn by hand: the Ceded Territory between the Great Fish and
Keiskamma rivers (1819), British Kaffraria between the Keiskamma and the Great Kei (1835–1836 as Queen Adelaide
Province, and from 1847) and the Transkei beyond the Kei (taken over in stages, 1879–1894: drawn from 1885, when most
of it had been). The Great Kei is Natural Earth's (1:10m rivers); the Fish and Keiskamma are hand-drawn. The northern
Karoo (around Colesberg) is the colony's from 1824 and Namaqualand and Bushmanland from 1847, when the Orange River
became the northern border (approximate dates); the north-east frontier (Albert, Aliwal North, Queenstown) from 1847.
The Orange Free State is today's Free State, whose borders were the republic's (Cliopatria's shape reached too far west, over
Kimberley, and left out the land by the Vaal), without the Conquered Territory west of the Caledon until 1869 (its edge is
Cliopatria's of 1856). Griqualand West is the difference between Cliopatria's Cape of 1871 and of 1856, with the land east of it
to the Free State's border: Kimberley and the diamond fields. British Bechuanaland (1885) is the rest
of today's Northern Cape and North West north of the Orange and Vaal. Lesotho, Eswatini and Namibia are today's
borders. Walvis Bay is a hand-drawn outline of the old enclave. Not drawn: the homelands (captions only, as
Timelines.md asks), the Griqua states, Stellaland and Goshen, and the African kingdoms that Cliopatria has no shapes for
(the Xhosa, Mpondo, Pedi, Venda and Tswana chiefdoms: the captions name them where they come in).

Flags (Wikimedia Commons): the Dutch East India Company's, the Batavian Republic's, Great Britain's and the United
Kingdom's, Natalia's, the Orange Free State's, the Nieuwe Republiek's (all public domain) and the South African
Republic's Vierkleur (CC BY-SA 3.0, credited on its card). The Union's official flag until 1928 was the Union Flag;
the orange, white and blue flag of 1928–1994 (the apartheid years) and today's flag (1994) are public domain. The flags
are dated and shown in context only, as the user decided (2026-12-18).

Facts from "Dutch Cape Colony", "Cape Colony", "History of South Africa", "Xhosa Wars", "British Kaffraria", "Great
Trek", "Battle of Blood River", "Natalia Republic", "Colony of Natal", "Orange River Sovereignty", "Orange Free State",
"Free State–Basotho Wars", "South African Republic", "Vierkleur", "Griqualand West", "Basutoland", "Moshoeshoe I", "Zulu Kingdom", "Anglo-Zulu
War", "First Boer War", "Nieuwe Republiek", "Witwatersrand Gold Rush", "Swaziland Protectorate", "Second Boer War",
"Union of South Africa", "Natives Land Act, 1913", "South West Africa", "Walvis Bay", "Apartheid", "Sharpeville
massacre", "1960 South African republic referendum", "Soweto uprising", "Bantustan", "Transkei", "Negotiations to end
apartheid in South Africa", "Provinces of South Africa" and "Flag of South Africa" (English Wikipedia, read
2026-12-19). Death tolls are given as ranges with their sources: Blood River (over 3,000 Zulu soldiers; "Battle of
Blood River"), the Boer War camps (about 26,000 Boer women and children and 20,000 or more Black Africans; "Second Boer
War"), Sharpeville (69 by the police count, at least 91 by later research; "Sharpeville massacre"), Soweto (176 on 16
June 1976, over 700 by the end of the year; "Soweto uprising") and political violence (14,000 deaths in 1990–1994, the
Truth and Reconciliation Commission; "Apartheid") and German South West Africa's genocide (40,000 to 80,000
Herero and about 10,000 Nama; "Herero and Nama genocide").
"""
import functools

import shapely
from shapely.geometry import LineString, Polygon

import tlkit

P = functools.partial(tlkit.piece, clip="110")  # (the time machine's 1:110m land)
P50 = functools.partial(tlkit.piece, clip="50")  # (a piece small enough to need the 1:50m coast: Walvis Bay)

TITLE = "South Africa, 1652–1994"
KIND = "story"
MAP = "world"
GROUP = "country"
SUBJECTS = ["ZAF"]
MIN, MAX = 1652, 1994
CREDIT = "Borders: Cliopatria (CC BY 4.0) and Natural Earth; approximate. Flags: Wikimedia Commons."
NOTE = "Borders are approximate."

# ----- the moments: years with fractions for the month -----
CAPE = 1652.26  # Jan van Riebeeck lands, 6 April 1652
FISH = 1780.85  # the Great Fish River made the eastern border, November 1780
MUIZENBERG = 1795.71  # Britain takes the Cape, September 1795
AMIENS = 1803.14  # handed to the Batavian Republic, February 1803
BLAAUWBERG = 1806.05  # retaken, January 1806
CEDED = 1819.8  # the Keiskamma frontier, after the fifth frontier war (1819)
NORTH_KAROO = 1824.0  # the northern Karoo (around Colesberg) (approximate)
ADELAIDE, ADELAIDE_END = 1835.37, 1836.95  # Queen Adelaide Province
NATALIA = 1839.0  # the Natalia Republic (after Blood River, 16 December 1838)
NATAL = 1843.34  # the Colony of Natal, 4 May 1843
SMITH = 1847.97  # Harry Smith: British Kaffraria and the Orange River border, December 1847
SOVEREIGNTY = 1848.09  # the Orange River Sovereignty, 3 February 1848
SAND_RIVER = 1852.05  # the Sand River Convention, 17 January 1852
OFS = 1854.15  # the Orange Free State, 23 February 1854
BASUTO = 1868.19  # Basutoland British, 12 March 1868
CONQUERED = 1869.12  # the land west of the Caledon given to the Orange Free State (the Convention of Aliwal North), 12 February 1869
GRIQUALAND = 1871.82  # Griqualand West British, 27 October 1871
TRANSVAAL_BR = 1877.28  # Britain annexes the Transvaal, 12 April 1877
ZULU_SPLIT = 1879.67  # Zululand split into 13 chiefdoms after Ulundi (4 July 1879)
PRETORIA_CONV = 1881.59  # the Transvaal independent again (the Pretoria Convention, 3 August 1881)
GERMAN_SWA = 1884.31  # German protection for Lüderitz's land, April 1884
NIEUWE = 1884.62  # the Nieuwe Republiek, August 1884
TRANSKEI = 1885.0  # most of the Transkei under the Cape (1879–1894)
BECHUANALAND = 1885.75  # British Bechuanaland, September 1885
ZULULAND_BR = 1887.38  # British Zululand, May 1887
NIEUWE_END = 1888.55  # the Nieuwe Republiek joins the Transvaal, July 1888
SWAZI_ZAR = 1894.95  # Swaziland a South African Republic protectorate, December 1894
ZULULAND_NATAL = 1897.95  # Zululand joins Natal, December 1897
WAR = 1899.78  # the Second Boer War, 11 October 1899
ORC = 1900.41  # the Orange Free State annexed, 28 May 1900
TVC = 1900.67  # the Transvaal annexed, 1 September 1900
VEREENIGING = 1902.41  # peace, 31 May 1902
SWAZI_BR = 1903.0  # Swaziland a British protectorate
UNION = 1910.41  # the Union of South Africa, 31 May 1910
SWA = 1915.52  # German South West Africa surrenders, 9 July 1915
LESOTHO = 1966.76  # 4 October 1966
ESWATINI = 1968.68  # 6 September 1968
NAMIBIA = 1990.22  # 21 March 1990
WALVIS = 1994.0  # Walvis Bay to Namibia, 1 March 1994 (as 1994.0: a story's moments can't pass its MAX)
ELECTION = 1994.0  # the election, 26–29 April 1994 (as 1994.0, likewise)

ORANGE, RED, GREEN, GOLD, TEAL = "#e07b39", "#c0423a", "#3e9c5f", "#d4a52e", "#3e8c9c"
PURPLE, PLUM, BROWN, SLATE, SAGE, TAN = "#8e5ea2", "#a65468", "#a8673c", "#7f93b5", "#8fa77a", "#b9925a"
HOLDERS = {
    "dutch": {"n": "Dutch Cape Colony", "col": ORANGE, "flags": [(MIN, "voc"), (AMIENS, "batavia")],
              "years": "1652–1795 and 1803–1806", "cap": "Cape Town",
              "note": "Run by the Dutch East India Company, which brought in slaves from Asia, Madagascar and Mozambique, until 1795; then, in 1803–1806, by the Batavian Republic (the Netherlands of the time)."},
    "britain": {"inner": True, "n": "British colonies", "col": RED, "flags": [(MIN, "gb-1707"), (1801.0, "uk")], "years": "1795–1910",
                "cap": "Cape Town (the Cape Colony), Pietermaritzburg (Natal)",
                "note": "The Cape Colony (British from 1795, apart from 1803–1806; self-governing from 1872), Natal (from 1843) and the colonies around them. Basutoland and Swaziland stayed British until the 1960s."},
    "natalia": {"n": "Natalia Republic", "col": PURPLE, "flags": [(MIN, "natalia")], "years": "1839–1843", "cap": "Pietermaritzburg",
                "note": "The Voortrekkers' first republic, south of the Tugela River, founded after their victory over the Zulu at Blood River. Britain annexed it in 1843."},
    "ofs": {"n": "Orange Free State", "col": GOLD, "flags": [(MIN, None), (1857.14, "ofs")], "years": "1854–1902 (British from 1900)", "cap": "Bloemfontein",
            "note": "A Boer republic between the Orange and Vaal rivers, which took over from the British Orange River Sovereignty (1848–1854). It fought wars with the Basotho over land, and fought Britain beside the Transvaal in 1899–1902."},
    "zar": {"n": "South African Republic (the Transvaal)", "short": "Transvaal", "col": TEAL, "flags": [(MIN, None), (1857.0, "zar")],
            "years": "1852–1902 (British 1877–1881, and from 1900)", "cap": "Potchefstroom, then Pretoria from 1860",
            "note": "The Boer republic north of the Vaal, recognised by Britain in 1852. Its four-coloured flag, the Vierkleur, was first raised in 1857. Gold, found on the Witwatersrand in 1886, made it rich."},
    "nieuwe": {"n": "Nieuwe Republiek", "col": PLUM, "flags": [(MIN, "nieuwe")], "years": "1884–1888", "cap": "Vryheid",
               "note": "Founded on Zulu land by Boers who had helped Dinuzulu win the Zulu throne; it joined the South African Republic in 1888."},
    "zulu": {"n": "Zulu Kingdom", "col": BROWN, "years": "1816–1879", "cap": "Shaka's, then each king's royal homestead (such as Ulundi)",
             "note": "Built by Shaka from 1816 into the region's strongest power; its wars and the upheaval around them are known as the Mfecane. Britain invaded it in 1879."},
    "zulu13": {"n": "Zululand, split into chiefdoms", "short": "Zululand", "col": BROWN, "light": True, "years": "1879–1887",
               "note": "After the Anglo-Zulu War, Britain split the kingdom among 13 chiefs. Civil war followed; Britain annexed Zululand in 1887."},
    "basotho": {"n": "Basotho kingdom", "col": SLATE, "light": True, "years": "1822–1868", "cap": "Thaba Bosiu",
                "note": "Built by Moshoeshoe I from 1822. After wars with the Orange Free State over land, he asked for British protection (1868)."},
    "swazi": {"n": "Swazi kingdom", "short": "Swaziland", "col": TAN, "light": True, "years": "from the 1700s", "cap": "the king's royal homestead",
              "note": "A kingdom since the 18th century. It was a protectorate of the South African Republic (1894–1899) and of Britain (1903–1968), and became independent in 1968."},
    "zarprot": {"n": "Swaziland, protected by the Transvaal", "short": "Swaziland", "col": TEAL, "light": True, "hatch": True, "years": "1894–1899",
                "note": "A protectorate of the South African Republic under an 1894 convention, until the Boer War began in 1899."},
    "sa": {"inner": True, "n": "South Africa", "col": GREEN, "flags": [(UNION, "uk"), (1928.41, "za-1928"), (ELECTION, "za")], "years": "since 1910",
           "cap": "Pretoria (government), Cape Town (parliament)",
           "note": "The Union of South Africa (1910), a self-governing British dominion; a republic from 1961. Until 1994 power stayed with its white minority, entrenched from 1948 by apartheid.",
           "flagNote": "The Union Flag was the Union's official flag until 1928. The orange, white and blue flag of 1928–1994 was flown through the apartheid years; the new flag was raised on 27 April 1994."},
    "swa": {"n": "South West Africa, ruled by South Africa", "short": "South West Africa", "col": GREEN, "light": True, "hatch": True,
            "years": "1915–1990", "cap": "Windhoek",
            "note": "Taken from Germany in 1915 and ruled by South Africa as a League of Nations mandate from 1920. The UN ended the mandate in 1966, but South Africa stayed until Namibia's independence in 1990."},
    "germany": {"n": "German South West Africa", "col": SAGE, "light": True, "flags": [(MIN, "de-bwr")], "years": "1884–1915", "cap": "Windhoek",
                "note": "A German colony. In the genocide of 1904–1908, German troops and camps killed 40,000 to 80,000 Herero and about 10,000 Nama."},
    "lesotho": {"n": "Lesotho", "col": SAGE, "light": True, "years": "since 1966", "cap": "Maseru"},
    "eswatini": {"n": "Eswatini (Swaziland)", "short": "Eswatini", "col": SAGE, "light": True, "years": "since 1968", "cap": "Mbabane"},
    "namibia": {"n": "Namibia", "col": SAGE, "light": True, "years": "since 1990", "cap": "Windhoek"},
}

# ----- hand-drawn lines (approximate) -----
# the Keiskamma, from its mouth up to the Amatola mountains
KEISKAMMA = [(27.50, -33.28), (27.20, -33.00), (27.00, -32.70), (26.95, -32.45)]
# the Ceded Territory: from the Great Fish River's mouth up the Fish, along the hills to the Keiskamma, and down it
CEDED_POLY = [(27.13, -33.49), (26.62, -33.13), (26.40, -32.85), (26.50, -32.50), (26.95, -32.45)] + KEISKAMMA[::-1][1:] + [(27.70, -33.50), (27.25, -33.75)]
# from the Keiskamma's head to the Great Kei (where the White Kei and Black Kei meet)
KEI_HEAD = (27.36, -32.16)
# beyond the Kei's head, the Transkei's north-west edge up to the Drakensberg (Lesotho's border)
TRANSKEI_NW = [KEI_HEAD, (27.55, -31.75), (27.75, -31.30), (27.85, -30.95), (27.95, -30.60), (28.10, -30.30)]
# the Nieuwe Republiek (13,600 km²) around Vryheid, on the Mfolozi rivers (Cliopatria puts it in the north-east of
# Zululand, by the coast: wrong)
NIEUWE_POLY = [(30.10, -27.80), (30.15, -27.45), (30.80, -27.30), (31.35, -27.40), (31.45, -27.85), (31.20, -28.25), (30.70, -28.40),
               (30.30, -28.20)]
# Walvis Bay's enclave (about 1,100 km²), from the Swakop River to Sandwich Harbour
WALVIS_POLY = [(14.40, -22.67), (14.56, -22.69), (14.66, -22.80), (14.70, -22.97), (14.66, -23.15), (14.55, -23.30), (14.45, -23.37), (14.30, -23.37), (14.30, -22.67)]


@functools.cache
def _kei():
    """The Great Kei from KEI_HEAD down to its mouth (Natural Earth's line, which runs on up the Black Kei)."""
    import geopandas as gpd
    shp = next((tlkit.ROOT / "tools" / "downloads" / "features" / "ne_10m_rivers_lake_centerlines").glob("*.shp"))
    r = gpd.read_file(shp)
    g = shapely.line_merge(shapely.unary_union(list(r[r["name"] == "Great Kei"].geometry)))
    pts = [p for p in g.coords if p[0] >= KEI_HEAD[0]]
    return pts if pts[0][0] < pts[-1][0] else pts[::-1]  # (west to east: from the head to the mouth)


def prov(*names):
    return tlkit.admin1("ZAF", list(names))


@functools.cache
def lands():
    """{name: shape} of the story's base units: none overlaps another."""
    L = {}
    za = tlkit.country("ZAF")
    ls, sz = tlkit.country("LSO"), tlkit.country("SWZ")
    wc, ec, nc = prov("Western Cape"), prov("Eastern Cape"), prov("Northern Cape")
    cape_now = tlkit.union(wc, ec, nc)
    kei = _kei()
    # the Dutch colony's growth (Cliopatria's rows; its rows of 1677 and 1721 are the same as 1653's)
    rows = {y: tlkit.polity(336, y).intersection(cape_now) for y in (1653, 1734, 1769, 1788)}
    L["cape"] = rows[1653]
    L["cape1734"] = rows[1734].difference(rows[1653])
    L["cape1769"] = rows[1769].difference(rows[1734])
    L["cape1788"] = rows[1788].difference(rows[1769])
    dutch = rows[1788]
    # the eastern frontier, drawn by hand
    L["ceded"] = Polygon(CEDED_POLY).buffer(0).intersection(ec).difference(dutch)
    kaff = Polygon(KEISKAMMA + [(27.10, -32.25), KEI_HEAD] + kei[1:] + [(28.60, -32.90), (27.90, -33.50)]).buffer(0)
    L["kaffraria"] = kaff.intersection(ec).difference(dutch).difference(L["ceded"])
    trans = Polygon(kei[::-1] + TRANSKEI_NW[1:] + [(30.50, -29.80), (30.80, -31.50), (29.50, -33.00), (28.60, -32.90)]).buffer(0)
    L["transkei"] = trans.intersection(ec).difference(dutch).difference(L["kaffraria"])
    # the rest of today's Cape provinces south of the Orange (Cliopatria's Cape of 1856 marks the Orange as the border)
    south = tlkit.polity(140, 1856).intersection(cape_now)
    rest = south.difference(tlkit.union(dutch, L["ceded"], L["kaffraria"], L["transkei"]))
    L["ne"] = rest.intersection(tlkit.box(26.20, -32.60, 30.0, -29.5))  # Albert, Aliwal North, Queenstown
    rest = rest.difference(L["ne"])
    L["karoo"] = rest.intersection(tlkit.box(21.80, -33.0, 26.20, -29.0))  # the northern Karoo, around Colesberg
    L["namaqua"] = rest.difference(L["karoo"])  # Namaqualand and Bushmanland
    # north of the Orange and Vaal
    nieuwe = Polygon(NIEUWE_POLY).intersection(za)
    fs, old = prov("Free State").intersection(za), tlkit.polity(440, 1856)
    L["conquered"] = tlkit.polygonal(fs.difference(old).intersection(tlkit.box(26.85, -30.75, 27.95, -28.85)))
    L["ofs"] = fs.difference(L["conquered"])
    L["zar"] = tlkit.union(tlkit.polity(1344, 1856), tlkit.polygonal(old.difference(fs)).intersection(tlkit.box(26, -28, 30.5, -26))).intersection(za).difference(tlkit.union(sz, ls, nieuwe, fs, nc))
    # (between Cliopatria's Griqualand West and the Free State: Kimberley; south of the Orange, by Petrusville, it's the Cape's)
    east = tlkit.polygonal(nc.intersection(tlkit.box(24.0, -31.2, 26, -27.6)).difference(tlkit.union(south, fs)))
    orange = Polygon(tlkit.river10("Orange", 23.6, -31.2, 26.0, -29.0) + [(26.5, -30.5), (26.5, -32), (23.6, -32)]).buffer(0)
    L["karoo"] = tlkit.union(L["karoo"], tlkit.polygonal(east.intersection(orange)))
    L["griqualand"] = tlkit.union(tlkit.polity(140, 1871).difference(tlkit.polity(140, 1856)).intersection(za), east.difference(orange)).difference(tlkit.union(fs, L["zar"], L["karoo"]))
    north = tlkit.union(nc, prov("North West")).intersection(za)
    L["bechuanaland"] = north.difference(tlkit.union(south, L["griqualand"], L["zar"], fs, L["karoo"]))
    # Natal and Zululand
    L["natal"] = tlkit.union(tlkit.polity(970, 1840), tlkit.polity(200, 1846)).intersection(za).difference(tlkit.union(ls, L["zar"], L["ofs"]))
    L["nieuwe"] = nieuwe.difference(tlkit.union(L["zar"], L["natal"], sz))
    # (with the land Cliopatria calls the Nieuwe Republiek's, in the north-east: Zulu land until 1887)
    zulu = tlkit.union(tlkit.polity(1589, 1820), tlkit.polity(996, 1885))
    L["zululand"] = zulu.intersection(za).difference(tlkit.union(L["natal"], L["nieuwe"], L["zar"], sz))
    kzn = prov("KwaZulu-Natal")
    L["kznrest"] = kzn.difference(tlkit.union(L["natal"], L["nieuwe"], L["zululand"], L["zar"], L["ofs"], L["transkei"], ls, sz))
    # (what the sources' different borders leave uncovered goes with the unit it touches most: the Lebombo's foot to the Transvaal, the Orange's south bank to the Cape)
    left = tlkit.polygonal(za.difference(tlkit.union(ls, sz, *L.values())))
    for bit in getattr(left, "geoms", [left]):
        if bit.area > 1e-5 and bit.bounds[0] < 34:  # (not Prince Edward Island)
            k = max(L, key=lambda k: L[k].intersection(bit.buffer(0.03)).area)
            L[k] = L[k].union(bit)
    # the neighbours
    L["lesotho"], L["swaziland"] = ls, sz
    wb = Polygon(WALVIS_POLY).intersection(tlkit.country("NAM"))
    L["walvis"] = wb
    L["swa"] = tlkit.country("NAM").difference(wb.buffer(0.005))
    # the Union's four provinces (1910): the shapes above, with the slivers between them given to the province each
    # touches most
    groups = {"capeprov": ["cape", "cape1734", "cape1769", "cape1788", "ceded", "kaffraria", "transkei", "ne", "karoo", "namaqua",
                           "griqualand", "bechuanaland"],
              "natalprov": ["natal", "nieuwe", "zululand", "kznrest"], "transvaalprov": ["zar"], "ofsprov": ["ofs", "conquered"]}
    prv = {k: tlkit.union(*(L[i] for i in ids)) for k, ids in groups.items()}
    left = za.difference(tlkit.union(*prv.values())).difference(tlkit.union(ls, sz))
    for bit in getattr(left, "geoms", [left]):
        if bit.area < 1e-6:
            continue
        k = max(prv, key=lambda k: prv[k].intersection(bit.buffer(0.02)).area)
        prv[k] = prv[k].union(bit)
    L.update(prv)
    return L


def pieces():
    L = lands()
    sa = [(UNION, None, "sa")]  # (the Union's provinces)

    def cape(frm):  # (the Dutch colony's land: Dutch, British, Dutch again, British; from 1910 the Union's provinces)
        return [(frm, MUIZENBERG, "dutch"), (MUIZENBERG, AMIENS, "britain"), (AMIENS, BLAAUWBERG, "dutch"), (BLAAUWBERG, UNION, "britain")]

    def br(frm):  # (land the British took)
        return [(frm, UNION, "britain")]

    zulu = [(1816.5, ZULU_SPLIT, "zulu"), (ZULU_SPLIT, ZULULAND_BR, "zulu13")]
    return [
        P("cape", "Cape Town and the south-west", L["cape"], cape(CAPE), tol=0.02, from_="The grazing lands of Khoikhoi herders."),
        P("cape1734", "The western Cape", L["cape1734"], cape(1734.0), tol=0.02, from_="The lands of Khoikhoi herders and San hunters."),
        P("cape1769", "The Karoo and the southern coast", L["cape1769"], cape(1769.0), tol=0.02, from_="The lands of Khoikhoi herders and San hunters."),
        P("cape1788", "The eastern districts (Graaff-Reinet)", L["cape1788"], cape(FISH), tol=0.02,
          from_="Khoikhoi and San lands, and Xhosa land west of the Great Fish River."),
        P("ceded", "The Ceded Territory (between the Fish and Keiskamma rivers)", L["ceded"], br(CEDED), tol=0.01, from_="Xhosa land."),
        P("kaffraria", "British Kaffraria (between the Keiskamma and Great Kei rivers)", L["kaffraria"],
          [(ADELAIDE, ADELAIDE_END, "britain"), (SMITH, UNION, "britain")], tol=0.01,
          from_="Xhosa land: annexed as Queen Adelaide Province in 1835–1836, then as British Kaffraria from 1847 (part of the Cape from 1866)."),
        P("transkei", "The Transkei (beyond the Great Kei)", L["transkei"], br(TRANSKEI), tol=0.02,
          from_="Xhosa, Thembu, Mpondo and other chiefdoms, taken over by the Cape Colony in stages from 1879 to 1894."),
        P("ne", "The north-east (Albert, Aliwal North and Queenstown)", L["ne"], br(SMITH), tol=0.02, from_="Xhosa, Thembu and other lands."),
        P("karoo", "The northern Karoo (around Colesberg)", L["karoo"], br(NORTH_KAROO), tol=0.02, from_="San and Griqua lands."),
        P("namaqua", "Namaqualand and Bushmanland", L["namaqua"], br(SMITH), tol=0.02, from_="Nama and San lands."),
        P("griqualand", "Griqualand West (the diamond fields)", L["griqualand"], br(GRIQUALAND), tol=0.02,
          from_="The Griqua chief Nicolaas Waterboer's land, also claimed by the Orange Free State and the Transvaal."),
        P("bechuanaland", "British Bechuanaland and the Kalahari", L["bechuanaland"], br(BECHUANALAND), tol=0.02,
          from_="Tswana chiefdoms, and the Boer mini-republics of Stellaland and Goshen (1882–1885)."),
        P("ofs", "The Orange Free State", L["ofs"],
          [(SOVEREIGNTY, OFS, "britain"), (OFS, ORC, "ofs"), (ORC, UNION, "britain")], tol=0.02,
          from_="Transorangia: Griqua, Sotho and Tswana lands, settled by Boers from the 1820s and 1830s."),
        P("conquered", "The Conquered Territory (west of the Caledon)", L["conquered"], [(1822.0, CONQUERED, "basotho"), (CONQUERED, ORC, "ofs"), (ORC, UNION, "britain")], tol=0.02,
          from_="Land of the Basotho, given up to the Orange Free State after the wars of 1865–1868."),
        P("zar", "The Transvaal", L["zar"],
          [(SAND_RIVER, TRANSVAAL_BR, "zar"), (TRANSVAAL_BR, PRETORIA_CONV, "britain"), (PRETORIA_CONV, TVC, "zar"), (TVC, UNION, "britain")], tol=0.02,
          from_="Pedi, Venda, Tswana, Ndebele and other lands; Voortrekker settlements from 1838."),
        P("natal", "Natal", L["natal"], [(NATALIA, NATAL, "natalia"), (NATAL, UNION, "britain")], tol=0.02,
          from_="Land the Zulu kings controlled, with a small British trading post at Port Natal (Durban) from 1824."),
        P("zululand", "Zululand", L["zululand"], zulu + [(ZULULAND_BR, UNION, "britain")], tol=0.02),
        P("nieuwe", "Vryheid (the Nieuwe Republiek)", L["nieuwe"],
          zulu[:1] + [(ZULU_SPLIT, NIEUWE, "zulu13"), (NIEUWE, NIEUWE_END, "nieuwe"), (NIEUWE_END, TVC, "zar"), (TVC, UNION, "britain")], tol=0.02),
        P("kznrest", "Maputaland (Tongaland)", L["kznrest"], br(ZULULAND_NATAL), tol=0.02,
          from_="The Tsonga chiefdoms of Tongaland, annexed by Britain in 1895."),
        P("lesotho", "Lesotho (Basutoland)", L["lesotho"], [(1822.0, BASUTO, "basotho"), (BASUTO, LESOTHO, "britain"), (LESOTHO, None, "lesotho")], tol=0.02),
        P("swaziland", "Eswatini (Swaziland)", L["swaziland"],
          [(1745.0, SWAZI_ZAR, "swazi"), (SWAZI_ZAR, WAR, "zarprot"), (WAR, SWAZI_BR, "swazi"), (SWAZI_BR, ESWATINI, "britain"), (ESWATINI, None, "eswatini")], tol=0.02),
        P("swa", "Namibia (South West Africa)", L["swa"], [(GERMAN_SWA, SWA, "germany"), (SWA, NAMIBIA, "swa"), (NAMIBIA, None, "namibia")], tol=0.03,
          from_="Herero, Nama, Ovambo and other peoples' lands."),
        P50("walvis", "Walvis Bay", L["walvis"], [(1878.19, UNION, "britain"), (UNION, WALVIS, "sa"), (WALVIS, None, "namibia")], tol=0.005,
            from_="Annexed by Britain in 1878 and joined to the Cape in 1884; South Africa's until 1994."),
        # the Union's provinces (1910–1994), in place of the shapes above
        P("capeprov", "Cape Province", L["capeprov"], sa, tol=0.02),
        P("natalprov", "Natal", L["natalprov"], sa, tol=0.02),
        P("transvaalprov", "Transvaal", L["transvaalprov"], sa, tol=0.02),
        P("ofsprov", "Orange Free State", L["ofsprov"], sa, tol=0.02),
    ]


# the cameras: tlkit.view fits a box (w, s, e, n) above the caption
V = tlkit.view
V_SA = V(15.5, -35.2, 33.5, -21.8)  # today's South Africa, with Lesotho and Eswatini
V_CAPE = V(16.5, -35.2, 28.5, -29.0)  # the Cape
V_FRONTIER = V(16.5, -35.2, 31.5, -28.0)  # the Cape and the eastern frontier
V_NATAL = V(26.8, -31.6, 33.2, -25.2)  # Natal and Zululand
V_ZULU = V(28.8, -30.2, 33.0, -26.2)  # Zululand, close up (Isandlwana and Ulundi are 75 km apart)
V_REGION = V(11.0, -35.2, 34.0, -16.8)  # with Namibia
S = lambda y, t, v, m=(), **k: {"y": y, "t": t, "v": list(v), "m": [list(x) for x in m], **k}
CAPE_TOWN, PRETORIA, BLOEMFONTEIN = (18.42, -33.92), (28.19, -25.75), (26.21, -29.12)
STOPS = [
    S(CAPE, "The Dutch East India Company sets up a station at the Cape of Good Hope, under Jan van Riebeeck, to supply its ships on the way to Asia. The Khoikhoi, who grazed their herds there, are pushed out.",
      V_CAPE, [("ship", 18.0, -33.6, ""), ("city", *CAPE_TOWN, "Cape Town")]),
    S(1745.0, "Settler farmers, the trekboers, push inland with their herds, and a magistrate is posted at Swellendam (1745). Smallpox, in 1713 and again in 1755, devastates the Khoikhoi.",
      V_CAPE, [("city", 20.44, -34.02, "Swellendam")]),
    S(FISH, "The Company makes the Great Fish River the colony's eastern border. Beyond it lie the lands of the Xhosa, and the first of nine frontier wars with them began in 1779.",
      V_FRONTIER, [("label", 27.45, -33.1, "Great Fish River"), ("city", 24.54, -32.25, "Graaff-Reinet")]),
    S(MUIZENBERG, "Britain seizes the Cape after the Battle of Muizenberg, to keep it from France, which had overrun the Netherlands.",
      V_CAPE, [("battle", 18.47, -34.11, "Muizenberg")]),
    S(BLAAUWBERG, "Britain handed the Cape back to the Dutch (the Batavian Republic) in 1803, but retakes it at the Battle of Blaauwberg. The Dutch cede it for good in 1814.",
      V_CAPE, [("battle", 18.45, -33.77, "Blaauwberg")]),
    S(1820.3, "About 5,000 British settlers arrive on the eastern frontier, where the border has moved to the Keiskamma River. In the east, Shaka is building the Zulu Kingdom into the region's strongest power.",
      V_SA, [("city", 26.53, -33.31, "Grahamstown"), ("label", 31.2, -28.0, "Zulu Kingdom")]),
    S(1834.92, "The Cape Colony frees its slaves, who by 1800 outnumbered the colony's settlers.",
      V_CAPE, [("city", *CAPE_TOWN, "Cape Town")]),
    S(1836.5, "The Great Trek: about 12,000 Boers, the Voortrekkers, leave the Cape Colony with their wagons for the interior, to escape British rule.",
      V_SA, [("label", 26.6, -28.6, "The Great Trek")]),
    S(1839.1, "Voortrekkers defeat a Zulu army at Blood River (December 1838): over 3,000 Zulu soldiers are killed. They found the Natalia Republic, south of the Tugela River.",
      V_NATAL, [("battle", 30.54, -28.10, "Blood River"), ("capital", 30.38, -29.60, "Pietermaritzburg")]),
    S(NATAL, "Britain annexes Natalia as the Colony of Natal. Most of the Voortrekkers move on, back over the Drakensberg mountains.",
      V_NATAL, [("city", 31.03, -29.86, "Durban")]),
    S(1848.1, "Governor Harry Smith pushes British rule outward: British Kaffraria in the east (1847), and the land between the Orange and Vaal rivers (1848).",
      V_SA, [("label", 27.4, -32.75, "British Kaffraria"), ("capital", *BLOEMFONTEIN, "Bloemfontein")]),
    S(1854.2, "Britain recognises two Boer republics: the South African Republic (the Transvaal) in 1852, and the Orange Free State in 1854.",
      V_SA, [("capital", 27.10, -26.71, "Potchefstroom"), ("capital", *BLOEMFONTEIN, "Bloemfontein")]),
    S(GRIQUALAND, "Diamonds are found near the Orange River (1867), then at Kimberley; Britain annexes the diamond fields as Griqualand West. Basutoland has been British since 1868, at King Moshoeshoe's request.",
      V_SA, [("city", 24.76, -28.74, "Kimberley"), ("city", 27.68, -29.35, "Thaba Bosiu")]),
    S(1879.7, "Britain, which annexed the Transvaal in 1877, invades the Zulu Kingdom. The Zulu win at Isandlwana but are beaten at Ulundi, and Britain splits the kingdom among 13 chiefs.",
      V_ZULU, [("battle", 30.65, -28.36, ""), ("label", 30.55, -28.62, "Isandlwana"), ("battle", 31.42, -28.31, "Ulundi")]),
    S(PRETORIA_CONV, "The First Boer War: the Transvaal's Boers beat the British at Majuba (February 1881) and win back their independence.",
      V_NATAL, [("battle", 29.87, -27.45, "Majuba")]),
    S(NIEUWE, "Germany claims South West Africa. In Zululand, Boers who helped Dinuzulu win the throne take about half of it as farms and found the Nieuwe Republiek.",
      V_REGION, [("city", 15.16, -26.65, "Lüderitz"), ("capital", 30.79, -27.77, "Vryheid")]),
    S(1886.6, "Gold is found on the Witwatersrand, and Johannesburg grows from a mining camp into the region's biggest city. Britain has taken Bechuanaland (1885) and the Transkei.",
      V_SA, [("city", 28.05, -26.20, "Johannesburg")]),
    S(WAR, "The Second Boer War: the Transvaal and the Orange Free State fight Britain. Boer forces besiege Ladysmith, Kimberley and Mafeking.",
      V_SA, [("battle", 29.78, -28.56, "Ladysmith"), ("battle", 24.76, -28.74, "Kimberley"), ("battle", 25.64, -25.85, "Mafeking")]),
    S(VEREENIGING, "Peace at Vereeniging: both republics become British colonies. In British concentration camps, about 26,000 Boer women and children and 20,000 or more Black Africans died.",
      V_SA, [("treaty", 27.93, -26.67, "Vereeniging")]),
    S(UNION, "The four colonies unite as the Union of South Africa, a self-governing British dominion. Outside the Cape, only white men can vote.",
      V_SA, [("capital", *PRETORIA, "Pretoria"), ("capital", *CAPE_TOWN, "Cape Town")]),
    S(1913.47, "The Natives Land Act bars Black South Africans from buying land outside reserves that cover about 7% of the country.",
      V_SA, [("capital", *CAPE_TOWN, "Cape Town")]),
    S(SWA, "In the First World War, South Africa takes German South West Africa. From 1920 it rules it as a League of Nations mandate.",
      V_REGION, [("city", 17.08, -22.56, "Windhoek")]),
    S(1948.4, "The National Party wins the election and brings in apartheid: laws that class every person by race and keep the races apart.",
      V_SA, [("capital", *PRETORIA, "Pretoria")]),
    S(1960.22, "Police fire on a crowd protesting against the pass laws at Sharpeville, killing 69 by the police count (at least 91, later research found). The ANC is banned.",
      V_SA, [("label", 27.87, -26.69, "Sharpeville")]),
    S(1961.41, "After a whites-only referendum, South Africa becomes a republic and leaves the Commonwealth.",
      V_SA, [("capital", *PRETORIA, "Pretoria")]),
    S(1964.45, "Nelson Mandela and other ANC leaders are jailed for life at the Rivonia Trial.",
      V_SA, [("city", 18.37, -33.81, "Robben Island")]),
    S(ESWATINI, "Lesotho (1966) and Swaziland (1968) win independence from Britain. The UN ends South Africa's mandate in South West Africa (1966), but South Africa stays.",
      V_REGION, [("capital", 27.48, -29.31, "Maseru"), ("capital", 31.13, -26.31, "Mbabane")]),
    S(1976.46, "Police open fire on schoolchildren in Soweto marching against lessons in Afrikaans: 176 die that day, and over 700 in the unrest by the end of 1976.",
      V_SA, [("label", 27.86, -26.27, "Soweto")]),
    S(1981.92, "Four homelands are declared independent: Transkei (1976), Bophuthatswana (1977), Venda (1979) and Ciskei (1981). Only South Africa recognises them; their people lose South African citizenship.",
      V_SA, [("city", 28.78, -31.59, "Umtata"), ("city", 25.63, -25.84, "Mmabatho"), ("city", 30.48, -22.95, "Thohoyandou"), ("city", 27.44, -32.85, "Bisho")]),
    S(NAMIBIA, "The ANC is unbanned and Nelson Mandela is freed after 27 years in prison; talks to end apartheid begin. Namibia becomes independent.",
      V_REGION, [("label", *CAPE_TOWN, "Cape Town"), ("capital", 17.08, -22.56, "Windhoek")]),
    S(ELECTION, "In South Africa's first election open to all races, Mandela's ANC wins and he becomes president. The homelands rejoin South Africa; some 14,000 people died in political violence in 1990–1994.",
      V_SA, [("capital", *PRETORIA, "Pretoria")]),
]
