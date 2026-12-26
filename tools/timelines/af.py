"""How Afghanistan's borders changed (Timelines.md priority 3, kind B: "1747–1919: Durrani Empire; Durand Line 1893; independence
1919"), on Afghanistan's own map: Ahmad Shah's empire (1747–1757), with the Punjab, Kashmir, Khorasan, Sindh and Kalat; its
break-up (1765–1834); Dost Mohammad's reunion of the country (1850–1863); the borders drawn by Britain, Russia and Persia (Sistan
1872, Gandamak 1879, Panjdeh 1885, the Durand Line 1893, the Pamirs 1895); Hazarajat and Kafiristan conquered (1892, 1896);
control of its own foreign policy (1919); and the last hundred years in a few captions.

Colours: the land of the king (later the emir) in Kandahar and then Kabul in the map's history colour; cities that other princes of the
ruling families held as states of their own in a second (TINTS "rival"); vassals, who kept their own rulers, in a third ("vassal").
Hatched: land the kings claimed while its own chiefs ruled it (Hazarajat to 1892, the hills beyond the Durand Line, Persian Sistan).

Shapes: Afghanistan's own map and the grey land round it, cut along today's districts of Afghanistan and Pakistan (geoBoundaries,
public domain) and Natural Earth's provinces of Iran, India and Pakistan. By hand: the vale of Kashmir (with Muzaffarabad), Persian
Sistan round Zabol, Panjdeh, and the north bank of the Panj from Rushan to the Wakhan; the Punjab and Sirhind meet at the Sutlej.

Judgement calls (in the review): Herat as a state of its own from 1801 (its prince was "effectively independent") to 1863, and
Kandahar from 1818 to 1839 and 1842 to 1855 (one article says 1856); Farah goes with Kandahar; the Mughal lands gained in 1752 are the
provinces' rough extent; the north lost in 1795 (to Bukhara) and won back in three steps; the tribal hills now in Pakistan are drawn as
claimed, not ruled, until 1893. Not drawn: the Sikhs' hold on Multan in 1772–1780, Persia's on Herat in 1856–1857, and the British
army's on Kabul and Kandahar in 1839–1842 and 1878–1881.

Facts from English Wikipedia, in my own words, all read 2026-12-26: "Ahmad Shah Durrani" (king near Kandahar in 1747; Herat late 1750;
the treaty of 3 April 1752 with the Mughal emperor; Kashmir and Balkh 1752; Mashhad submitted in December 1754, a protectorate from May
1755; Delhi robbed in January 1757, Sirhind annexed), "Durrani Empire", "Timur Shah Durrani" (died May 1793), "Afghan–Sikh Wars",
"Siege of Multan (1818)", "Derajat" and "Dera Ghazi Khan" (1819, 1821), "Peshawar", "Bahawalpur" (a state of its own from 1802),
"Khanate of Kalat", "Principality of Kandahar" (August 1818; Kalat's and Sindh's tribute ended in August 1826), "Emirate of Herat",
"Badakhshan" (Bukhara took Balkh and Kunduz in 1795), "Dost Mohammad Khan" (Kabul 1826; Balkh 1849–1850; Kandahar, November 1855; Herat,
27 May 1863, 13 days before his death), "Afghan Turkestan" (1850, 1855, 1859), "First Anglo-Afghan War", "1842 retreat from Kabul" (4,500
soldiers and about 12,000 civilians), "Sistan" (Goldsmid's line of 1872), "Treaty of Gandamak" (26 May 1879), "Panjdeh incident",
"Afghan Boundary Commission", "1888–1893 Uprisings of Hazaras", "Persecution of Hazaras" (half killed or driven out, by some
estimates; others say more; there was no census), "Durand Line" (12 November 1893; rejected by a grand council on 26 July 1949),
"Wakhan" (its last mir fled in 1883), "Shighnan" (annexed in 1883; the exchange with Darwaz in 1895), "Darvaz (region)", "Nuristan
Province" (conquered in 1895–1896), "Third Anglo-Afghan War" (8 August 1919), "Soviet–Afghan War" (one to three million Afghans dead),
"Taliban", "War in Afghanistan (2001–2021)", "Fall of Kabul (2021)" and "Flag of Afghanistan" (the older flags are uncertain, so none
is shown before 1919).
"""
import functools

import shapely
from shapely.geometry import box

import tlkit

TITLE = "How Afghanistan's borders changed"
KIND = "land"
MAP = "af"
GROUP = "country"
SUBJECTS = ["AFG"]
MIN, MAX = 1747, 2024
INTRO = "Drag back through Afghanistan's history"
WHO, WHOSE = "Afghanistan", "Afghanistan's"
WAS = (1826, "the Durrani Empire", "the Durrani Empire's")
NOTE = "Approximate: drawn along today's districts, and by hand. Kings held the towns and plains; many mountain tribes ruled themselves."
SPEED = 1100
TWO_LINE = True
BOX = ((57.8, 26.9), (76.9, 38.7))  # (Mashhad to Sirhind, and Sindh in the south)
CREDIT = "Borders: the map's own, Natural Earth and geoBoundaries; some by hand; approximate. Flags: Wikimedia Commons."
HOLDERS = {}
TINTS = {"rival": ("Ruled by rival princes", "#8a5cc7"), "vassal": ("Vassal states", "#3f8f86")}

# Afghanistan's districts
HAZARAJAT = ("Panjab, Waras, Yakawlang, Lal Wa Sarjangal, Dawlat Yar, Jaghuri, Malistan, Nawur, Ajristan, Markazi Bihsud, Hisa-I- Awali Bihsud, "
             "Day Mirdad, Khas Uruzgan, Balkhab")  # (and Daykundi)
WAKHAN = "Wakhan, Shighnan"
DARWAZ = "Darwaz, Darwazbala, Khwahan, Kuf Ab, Shaki"
# Pakistan's
PESHAWAR = "Peshawar, Charsadda, Nowshera, Mardan, Swabi, Kohat, Hangu, Karak"
DERAJAT = "Dera Ismail Khan, Tank, Bannu, Lakki Marwat, Dera Ghazi Khan, Rajanpur, Bhakkar, Layyah, Mianwali"
HAZARA = "Attock, Haripur, Abbottabad, Mansehra"
MULTAN = "Multan, Muzaffargarh, Khanewal, Lodhran, Vihari"
BAHAWALPUR = "Bahawalpur, Bahawalnagar, Rahim Yar Khan"
PISHIN = "Pishin, Qilla Abdullah, Sibi, Ziarat"
KURRAM = "Kurram, Khyber"
HILLS = ("North Waziristan, South Waziristan, Zhob, Qilla Saifullah, Loralai, Musakhel, Bajaur, Mohmand, Orakzai, Swat, Lower Dir, Upper Dir, Malakand, "
         "Buner, Shangla, Battagram")
# by hand
VALE = shapely.Polygon([(73.42, 34.55), (73.75, 34.7), (74.3, 34.85), (74.9, 34.62), (75.35, 34.3), (75.6, 33.85), (75.5, 33.5), (75.1, 33.42), (74.65, 33.65), (74.25, 33.98), (73.75, 34.05), (73.45, 34.15), (73.3, 34.3)])
SISTAN = shapely.Polygon([(60.85, 31.55), (61.95, 31.6), (61.95, 30.8), (61.1, 29.85), (60.8, 29.95), (60.95, 30.5), (60.8, 31.05)])
PANJDEH = shapely.Polygon([(62.0, 35.2), (62.12, 35.55), (62.3, 35.9), (62.45, 36.25), (62.65, 36.45), (62.85, 36.42), (62.98, 36.2), (63.12, 36.0), (63.22, 35.8), (63.2, 35.6), (62.7, 35.1)])
PAMIR = shapely.Polygon([(71.0, 38.12), (71.35, 38.28), (71.8, 38.4), (72.25, 38.38), (72.55, 38.15), (72.65, 37.85), (72.8, 37.6), (73.05, 37.45), (73.3, 37.48), (73.6, 37.4), (73.6, 36.6), (71.0, 36.6)])


@functools.cache
def _parts():
    return tlkit.map_parts("af")


@functools.cache
def lands():
    P = _parts()
    own = tlkit.union(*[g for k, g in P.items() if k.startswith("AF-")])
    A = lambda names: tlkit.districts("af", "ADM2", names)
    K = lambda names: tlkit.districts("pk", "ADM2", names)
    U = lambda *ids: tlkit.union(*[P["AF-" + i] for i in ids])
    out = tlkit.split(own, {
        "hazarajat": tlkit.union(P["AF-DAY"], A(HAZARAJAT)),
        "nuristan": P["AF-NUR"],
        "wakhan": A(WAKHAN),
        "darwaz": A(DARWAZ),
        "kunduz": U("KDZ", "BGL", "TAK", "BDS"),
        "balkh": U("BAL", "SAM"),
        "west": U("JOW", "SAR", "FYB"),
        "herat": U("HER", "BDG", "GHO"),
        "kandahar": U("KAN", "HEL", "ZAB", "URU", "NIM", "FRA"),
        "kabul": U("KAB", "KAP", "PAR", "PAN", "WAR", "LOG", "NAN", "LAG", "KNR", "PIA", "PKA", "KHO", "GHA", "BAM"),
    }, reach=0.1)
    out.pop(None)
    pk = tlkit.split(P["T-PAK"], {
        "peshawar": K(PESHAWAR), "derajat": K(DERAJAT), "hazara": K(HAZARA), "multan": K(MULTAN), "bahawalpur": K(BAHAWALPUR), "pishin": K(PISHIN),
        "kurram": K(KURRAM), "hills": K(HILLS), "lahore": tlkit.admin1("PAK", ["Punjab", "F.C.T."], grow=0), "sindh": tlkit.admin1("PAK", ["Sind"], grow=0),
        "kalat": tlkit.admin1("PAK", ["Baluchistan"], grow=0)}, reach=0.15)
    pk.pop(None)
    out.update(pk)
    # India's Punjab: Lahore's land to the River Sutlej, and Sirhind south of it, to Panipat
    sutlej = tlkit.river10("Sutlej", 73.5, 29.5, 76.8, 31.6)
    north = shapely.Polygon([*sutlej, (77.0, 31.5), (77.0, 33.5), (73.5, 33.5)]).buffer(0)
    punjab = P["T-IND"].intersection(tlkit.admin1("IND", ["Punjab"], grow=0.03))
    out["lahore"] = tlkit.union(out["lahore"], punjab.intersection(north))
    out["sirhind"] = tlkit.union(punjab, P["T-IND"].intersection(tlkit.admin1("IND", ["Haryana", "Chandigarh"], grow=0)).intersection(box(74, 29.35, 77.6, 31.2))).difference(north)
    out["kashmir"] = tlkit.union(P["T-IND"], P["T-PAK"]).intersection(VALE).difference(tlkit.union(out["hazara"], out["hills"], out["lahore"]))
    out["khorasan"] = P["T-IRN"].intersection(tlkit.admin1("IRN", ["Razavi Khorasan"], grow=0.02))
    out["sistan"] = P["T-IRN"].intersection(SISTAN)
    out["panjdeh"] = P["T-TKM"].intersection(PANJDEH)
    out["shughnan"] = P["T-TJK"].intersection(PAMIR)
    out = {k: tlkit.polygonal(g) for k, g in out.items()}
    # (all at once, so that shared borders stay shared: no seams)
    return dict(zip(out, [tlkit.polygonal(g) for g in shapely.coverage_simplify(list(out.values()), 0.006)]))


BASE = ("hazarajat", "nuristan", "wakhan", "darwaz", "kunduz", "balkh", "west", "herat", "kandahar", "kabul")
MUGHAL = "the Mughal emperor, by the treaty of 1752"


def pieces():
    L = lands()

    def P(pid, name, held, fr, shape=None, **k):
        base = {"base": 1} if pid in BASE else {}
        return tlkit.piece(pid, name, L[shape or pid], held, clip=False, tol=0, **base, **{"from": fr}, **k)

    rival = {"as": "Ruled by rival princes", "tint": "rival", "gone": 1}
    vassal = {"as": "A vassal state of the Durrani Empire", "tint": "vassal"}
    return [
        P("kabul", "Kabul, Ghazni and the east", [(MIN, None)], "the Mughal Empire until Nader Shah of Persia took it in 1738; after his murder in 1747, Ahmad Shah's"),
        P("kandahar", "Kandahar and the south", [(MIN, 1818), (1839, 1842), (1855, None)],
          "Nader Shah of Persia, who took it in 1738; Ahmad Shah was chosen king there in 1747. A state of its own from 1818, but for the years of the British army", gone=1),
        P("kandahar2", "Kandahar and the south", [(1818, 1839), (1842, 1855)],
          "the Durrani king: five Barakzai brothers made it a state of their own in 1818. Their half-brother Dost Mohammad of Kabul took it in 1855", shape="kandahar", **rival),
        P("herat", "Herat and the west", [(1750, 1801), (1863, None)], "Persia: Ahmad Shah took it late in 1750, after a long siege. A state of its own from 1801, until Dost Mohammad took it in 1863", gone=1),
        P("herat2", "Herat and the west", [(1801, 1863)],
          "the Durrani king, whose brother ruled it as his own from 1801. Persia attacked it again and again, and held it in 1856–1857", shape="herat", **rival),
        P("balkh", "Balkh and Samangan", [(1752, 1795), (1850, None)], "Uzbek khans (1752); lost to Bukhara in 1795, and won back in 1849–1850"),
        P("west", "Maymana, Sheberghan and Sar-e Pol", [(1752, 1795), (1855, None)], "Uzbek khans (1752); on their own, or under Bukhara, from about 1795, and won back in 1855. Britain and Russia agreed in 1873 that they were Afghan"),
        P("kunduz", "Kunduz and Badakhshan", [(1752, 1795), (1859, None)], "Uzbek and Tajik princes (1752); lost to Bukhara and Kunduz's own khans from 1795, and won back in 1859"),
        P("hazarajat", "Hazarajat, the Hazaras' land", [(MIN, None)], "the Hazaras, who ruled themselves until the emir's wars of 1888–1893. Many thousands were killed, enslaved or driven out",
          **{"as": "Claimed by the Afghan kings", "as_to": 1892}),
        P("nuristan", "Nuristan, once Kafiristan", [(1896, None)], "its own peoples, who kept an ancient religion until the emir conquered them in 1895–1896 and made them become Muslims"),
        P("wakhan", "The Wakhan and Shighnan", [(1883, None)], "their own princes, the mirs: the emir took both in 1883. The corridor to China was fixed by Britain and Russia in 1895"),
        P("darwaz", "Darwaz, south of the River Panj", [(1895, None)], "Bukhara, which was under Russia: given to Afghanistan in 1895, in exchange for its land north of the river"),
        P("peshawar", "Peshawar", [(MIN, 1834)],
          "Nader Shah of Persia, who took it from the Mughals in 1738. The kings' winter capital, then held by Barakzai brothers who paid the Sikhs tribute from 1823, and lost to the Sikhs in 1834",
          **{"as": "Ruled by rival princes", "tint": "rival", "as_from": 1823, "as_to": 1834}),
        P("derajat", "The Derajat: the Indus's west bank", [(MIN, 1819)], "Nader Shah of Persia, who took it from the Mughals in 1739. The Sikhs took Dera Ghazi Khan in 1819 and Dera Ismail Khan in 1821"),
        P("hazara", "Attock and Hazara", [(1752, 1819)], MUGHAL + ". The Sikhs took the fort of Attock in 1813, and the hills after it"),
        P("kashmir", "The vale of Kashmir", [(1752, 1819)], "the Mughal Empire: Ahmad Shah's army took it in 1752. The Sikhs won it in 1819, at Shopian"),
        P("multan", "Multan", [(1752, 1818)], MUGHAL + ". The Sikhs held it from 1772 to 1780, and took it for good in 1818"),
        P("lahore", "Lahore and the Punjab", [(1752, 1765)], MUGHAL + ". The Sikhs, whom his army had massacred in 1762, took it bit by bit, and Lahore in 1765"),
        P("sirhind", "Sirhind, south of the Sutlej", [(1757, 1764)], "the Mughal Empire, in 1757; the Sikhs won it in January 1764"),
        P("pishin", "Pishin and Sibi", [(MIN, 1818), (1839, 1842)], "Nader Shah of Persia (1747); Kandahar's princes held it from 1818", gone=1),
        P("pishin2", "Pishin and Sibi", [(1818, 1839), (1842, 1855)], "the Durrani king: the brothers who ruled Kandahar held it", shape="pishin", **rival),
        P("pishin3", "Pishin and Sibi", [(1855, 1879)], "Kandahar's princes, whom Dost Mohammad drove out in 1855; given up to Britain by the Treaty of Gandamak (1879)", shape="pishin"),
        P("kurram", "The Kurram valley and the Khyber Pass", [(MIN, 1879)], "Nader Shah of Persia (1747); given up to Britain by the Treaty of Gandamak (1879)"),
        P("hills", "The hills from Swat to Zhob", [(MIN, 1893)],
          "Pashtun tribes, who mostly ruled themselves. In the agreement of 1893 the emir gave up Swat, Bajaur and Waziristan to Britain's side of the Durand Line, now Pakistan's border. Afghanistan rejected the line in 1949",
          **{"as": "Claimed by the Afghan kings", "as_to": 1893}),
        P("sistan", "Sistan, round Zabol", [(MIN, 1872)], "Nader Shah of Persia (1747). Persia and Afghanistan both claimed it, until a British officer drew a line in 1872",
          **{"as": "Claimed by both Afghanistan and Persia", "as_to": 1872}),
        P("panjdeh", "Panjdeh", [(1863, 1885)], "Herat, in 1863. Its Turkmens called themselves the emir's subjects; Russia took it in March 1885, in a battle that nearly led to war with Britain"),
        P("shughnan", "Shughnan and Rushan, north of the River Panj", [(1883, 1895)], "their own princes, the mirs (1883); given up to Russia's side in 1895, in exchange for Darwaz south of the river"),
        P("khorasan", "Khorasan, round Mashhad", [(1755, 1796)], "Persia: Nader Shah's blind grandson ruled it, under Ahmad Shah's protection. The Qajar shah of Persia took it in 1796", **vassal),
        P("kalat", "Kalat (Baluchistan)", [(MIN, 1826)], "Nader Shah of Persia (1747): the khan of Kalat kept his land, and sent soldiers to the Durrani king", **vassal),
        P("sindh", "Sindh", [(MIN, 1826)], "Nader Shah of Persia (1747): its rulers paid the Durrani king when they had to", **vassal),
        P("bahawalpur", "Bahawalpur", [(1752, 1802)], "the Mughal Empire (1752): its nawab paid the Durrani king when he had to", **vassal),
    ]


def today():
    """Today's border of Afghanistan, drawn dashed to compare with."""
    return tlkit.outline(tlkit.union(*[v for k, v in _parts().items() if k.startswith("AF-")]), 0.03, 0.01)


F = lambda *fl: {"f": [list(x) for x in fl]}
TALIBAN = ("taliban", "the Taliban, 1997–2001 and since 2021")
STOPS = [
    (1747, "Ahmad Shah is chosen king at Kandahar, and takes Kabul and Peshawar"),
    (1752, "The Mughals give up the Punjab; he takes Kashmir, Herat and the north"),
    (1757, "He robs Delhi, and takes Sirhind; Khorasan, in Persia, is his vassal"),
    (1765, "The Sikhs win the Punjab from him, and Lahore"),
    (1796, "King Timur's sons fight for the throne; the north and Khorasan are lost"),
    (1802, "Brother fights brother; Herat and Bahawalpur go their own ways"),
    (1819, "The Sikhs take Multan and Kashmir, and Kandahar breaks away"),
    (1826, "Dost Mohammad takes Kabul; his brothers hold Kandahar and Peshawar"),
    (1834, "The Sikhs take Peshawar, once the kings' winter capital"),
    (1839, "A British army marches in, to put an old king back on the throne"),
    (1842, "Kabul rises, and the British flee: about 16,000 soldiers and civilians are lost"),
    (1850, "Dost Mohammad begins to win back the north, from Balkh"),
    (1855, "He takes Kandahar, and the khanates of the north-west"),
    (1859, "He takes Kunduz, and Badakhshan accepts his rule"),
    (1863, "He takes Herat, and dies two weeks later: the country is one again"),
    (1872, "A British officer divides Sistan between Afghanistan and Persia"),
    (1879, "Britain invades again, and gains land and control of foreign policy"),
    (1885, "Russia takes Panjdeh; the northern border is marked out"),
    (1892, "The emir crushes the Hazaras; by some estimates, half die or are driven out"),
    (1893, "Britain and the emir agree on the Durand Line, through the Pashtuns' land"),
    (1895, "Britain and Russia leave a thin Afghan strip between them: the Wakhan"),
    (1896, "The emir conquers Kafiristan, and forces its people to become Muslims"),
    (1919, "After a third war, Afghanistan is free to run its own foreign policy", F(("af-1919", "Afghanistan, 1919–1921"))),
    (1949, "It rejects the Durand Line; Pakistan, its new neighbour, holds to it", F(("af-1931", "Afghanistan, 1931–1973"))),
    (1979, "The Soviet Union invades, to keep a communist government in power", F(("af-1978", "Afghanistan, 1978–1980"))),
    (1989, "The Soviet army leaves; one to three million Afghans have died", F(("af-1987", "Afghanistan, 1987–1992"))),
    (1996, "After years of civil war, the Taliban take Kabul", F(TALIBAN)),
    (2001, "US-led forces oust the Taliban, after the 11 September attacks", F(("af-2013", "the republic of 2004–2021"))),
    (2021, "US troops leave, and the Taliban take the country again", F(TALIBAN, ("af-2013", "the republic, still used at the United Nations"))),
]
