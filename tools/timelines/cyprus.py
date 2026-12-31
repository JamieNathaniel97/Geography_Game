"""Cyprus, 1878–2004 (Timelines.md priority 3, "Cyprus C 1878–1974, dispute rules"; carried on to 2004, so that the declaration of 1983 and the vote of 2004 are in it): a story on the time machine's world map: Britain gets the island to run (1878); annexes it (1914); a crown colony, and the revolt for union with Greece (1925, 1931); EOKA's
fight (1955–1959); independence (1960); the violence of 1963–1964 and the enclaves; the coup and Turkey's invasion (July 1974); the second advance (August 1974); two halves (1975); the north's declaration (1983); the vote on the UN's plan, and the EU (2004).

Shapes: the app's own island, and its own dispute shapes for the north and for the UN's buffer zone (data/disputes.json D-56 and D-22; Natural Earth); Britain's two bases from Natural Earth's 1:10m map; the Ottoman lands of 1880 and 1914 from Cliopatria, with today's countries' borders where they agree. By hand, approximate: the biggest
Turkish Cypriot enclave (Nicosia to Agirda, over the Kyrenia road), the others as circles of 2.5 km at the eleven places that Wikipedia lists; the land that Turkey's army held at the ceasefire of 22 July 1974 (Wikipedia: a narrow path between Kyrenia and Nicosia, 3% of the island; my shape: 3%). Not shown: Kokkina, the north's small
exclave, once the island is split; which enclaves Cyprus's National Guard took in July 1974 (they're drawn unchanged until August); the villages inside the buffer zone.

Colours: Britain red; the Republic of Cyprus gold; land held by Turkey's army hatched in Turkey's green; the enclaves, and Northern Cyprus after its declaration, hatched teal (as Abkhazia and South Ossetia are in the Caucasus story: self-declared, so hatched and with no flag). Names and notes are the app's own words for the dispute.

Facts from English Wikipedia, in my own words, read 2026-12-26: "Cyprus Convention" (4 June 1878), "British Cyprus", "Modern history of Cyprus" (73.9% Greeks and 24.4% Turks in 1881; annexed on 5 November 1914; the offer to Greece in 1915), "Cyprus problem" (the revolt of 1931: six civilians dead, Government House burnt, about 2,000
convicted; 78% and 18% in 1960), "1950 Cypriot enosis referendum", "Cyprus Emergency" (1 April 1955 to 1959), "Akrotiri and Dhekelia", "Turkish Cypriot enclaves" (364 Turkish and 174 Greek Cypriots killed; 25,000 to 30,000 refugees), "United Nations Buffer Zone in Cyprus" (346 km²), "1974 Cypriot coup d'état" (15 July), "Turkish invasion
of Cyprus" (20 July; 3% by the ceasefire of 22 July; 36 to 37% after 14–16 August; about 150,000 Greek Cypriots displaced, 140,000 to 200,000 by other counts; about 60,000 Turkish Cypriots moved north; casualties 4,500 to 6,000 and 1,500 to 3,500), "Northern Cyprus" (declared 15 November 1983, recognised only by Turkey; UN Security Council
resolution 541), "2004 Cypriot Annan Plan referendums" (65% yes, 76% no) and "Cyprus" (in the EU from 1 May 2004).
"""
import functools

import shapely

import tlkit
from timelines import ussr
from worldstory import cells, route, states, stop

TITLE = "Cyprus, 1878–2004"
KIND, MAP, GROUP = "story", "world", "country"
SUBJECTS = ["CYP"]
MIN, MAX = 1878, 2005
CREDIT = "Borders: the app's world map, Natural Earth and Cliopatria (CC BY 4.0); approximate. Flags: Wikimedia Commons."
NOTE = "The enclaves, and the land held in July 1974, are approximate."

CYP, BRIT, TUR, TC, GREY, EGY = "#d4a52e", "#c8506e", "#3f9f5f", "#2fa79a", "#8b8f98", "#a8673c"
IN = {"hatch": True}
BACK = {"light": True}
HOLDERS = {
    "cyo": {"n": "Cyprus, run by Britain; the sultan's on paper", "short": "Cyprus (Britain)", "col": BRIT, **IN, "flags": [(MIN, "uk")], "years": "1878–1914", "cap": "Nicosia", "note": "Britain paid the Ottoman sultan a yearly sum for it, out of the islanders' taxes."},
    "cyb": {"n": "British Cyprus", "short": "Cyprus (Britain)", "col": BRIT, "flags": [(MIN, "uk"), (1922, "cy-1922")], "years": "1914–1960", "cap": "Nicosia", "note": "Annexed on 5 November 1914; a crown colony from 1925."},
    "ott": {"n": "The Ottoman Empire", "short": "Ottoman Empire", "col": TUR, **BACK, "years": "until 1922", "cap": "Constantinople", "note": "It had taken Cyprus from Venice in 1571."},
    "egy": {"n": "Egypt", "col": EGY, **BACK, "years": "the sultan's on paper until December 1914", "cap": "Cairo", "note": "With the Suez Canal, the short way to British India. Britain's army held it from 1882."},
    "tur": {"n": "Turkey", "col": TUR, **BACK, "years": "a republic since 1923", "cap": "Ankara", "note": "It gave up all claim to Cyprus in 1923, in the Treaty of Lausanne."},
    "cyr": {"n": "The Republic of Cyprus", "short": "Cyprus", "col": CYP, "flags": [(MIN, "cy-1960")], "years": "since 16 August 1960", "cap": "Nicosia", "note": "In 1960 about 78% of its people were Greek and 18% Turkish Cypriots. Britain, Greece and Turkey promised to protect its independence."},
    "base": {"n": "Akrotiri and Dhekelia, Britain's two bases", "short": "British bases", "col": BRIT, "flags": [(MIN, "uk")], "years": "since 1960", "note": "British land, not Cypriot: about 250 km² that Britain kept when Cyprus became independent."},
    "enc": {"n": "Turkish Cypriot enclaves", "short": "Turkish Cypriot enclaves", "col": TC, **IN, "years": "1964–1974", "note": "Run by the Turkish Cypriots themselves. The government kept fuel and building goods out, and checked who came and went; it eased this from 1967."},
    "tocc": {"n": "Northern Cyprus, held by Turkey's army; claimed by Cyprus", "short": "Held by Turkey's army", "col": TUR, **IN, "flags": [(MIN, "tr")], "years": "1974–1983", "note": "Estimated casualties of the summer of 1974, soldiers and civilians: 4,500 to 6,000 on the Greek side, 1,500 to 3,500 on the Turkish side."},
    "trnc": {"n": "The Turkish Republic of Northern Cyprus (recognised only by Turkey); claimed by Cyprus", "short": "Northern Cyprus", "col": TC, **IN, "years": "since 15 November 1983", "cap": "Nicosia (its northern part)", "note": "Divided from the south since Turkey's 1974 invasion; the UN treats it as part of the Republic of Cyprus."},
    "buf": {"n": "The UN's buffer zone, the 'Green Line'", "short": "UN buffer zone", "col": GREY, **IN, "years": "since 1974", "note": "UN peacekeepers have been in Cyprus since March 1964. The zone is 180 km long and runs through Nicosia."},
}

P = shapely.Polygon
NICOSIA_AGIRDA = P([(33.285, 35.185), (33.33, 35.178), (33.385, 35.182), (33.395, 35.205), (33.36, 35.235), (33.325, 35.262), (33.305, 35.30), (33.295, 35.322), (33.265, 35.32), (33.245, 35.295), (33.255, 35.25), (33.27, 35.215)])
ENCLAVES = [(32.612, 35.175), (32.738, 35.16), (32.851, 35.113), (32.915, 35.165), (33.601, 35.252), (34.302, 35.523), (33.392, 34.826), (33.465, 35.009), (33.70, 35.045), (32.425, 34.775), (33.625, 34.925), (33.935, 35.125)]
# (Kokkina, Limnitis, Lefka, Kazivera with Angolemi, Chatos, Galinoporni, Kofinou, Louroujina, Pergamos; and in the towns of Paphos, Larnaca and Famagusta)
JULY74 = P([(33.215, 35.42), (33.22, 35.34), (33.235, 35.30), (33.24, 35.25), (33.275, 35.19), (33.33, 35.178), (33.385, 35.182), (33.40, 35.21), (33.385, 35.26), (33.385, 35.31), (33.40, 35.35), (33.41, 35.42)])


@functools.cache
def lands():
    import geopandas as gpd
    c, U, box = tlkit.country, tlkit.union, tlkit.box
    both = lambda a, b: tlkit.polygonal(a.intersection(b))
    cut = lambda a, *b: tlkit.polygonal(a.difference(U(*b)))
    D, cyp = ussr._disputes(), c("CYP")
    g = gpd.read_file(tlkit.NE10 / "ne_10m_admin_0_countries.geojson")
    base = both(cyp, U(*[tlkit.polygonal(shapely.make_valid(r.geometry)).buffer(0.002) for _, r in g.iterrows() if "Sovereign Base" in str(r.ADMIN)]))
    north, buf = both(cyp, D["Northern Cyprus"]), both(cyp, D["Cyprus UN buffer zone"])
    dot = lambda x, y: shapely.transform(shapely.Point(0, 0).buffer(1, quad_segs=6), lambda q: q * [0.0275, 0.0225] + [x, y])
    levant = U(c("TUR"), c("SYR"), c("LBN"), c("ISR"), c("PSE"), c("JOR"))
    # (Kars and Batumi, Russia's from 1878 to 1918, aren't the Ottomans': only the part of today's Turkey west of 41° E)
    near = U(both(c("TUR"), box(25.5, 35.5, 41.0, 42.5)), *[c(k) for k in ("SYR", "LBN", "ISR", "PSE", "JOR")])
    return {"cyp": cyp, "north": cut(north, buf), "buf": cut(buf, base), "base": base, "enc": cut(both(cyp, U(NICOSIA_AGIRDA, *[dot(*p) for p in ENCLAVES])), base), "july": both(cyp, JULY74), "tur": c("TUR"), "egy": c("EGY"), "levant": levant,
            "ott1880": cut(U(states((1030, 1880)), near), c("EGY"), cyp), "ott1914": cut(U(states((1030, 1914)), near), c("EGY"), cyp)}


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "aegean ionian", "ottoman": "ott", "samos": "ott"}


@functools.cache
def pieces():
    L = lands()
    tur, base, cyp = {"tur": L["tur"]}, {"base": L["base"]}, L["cyp"]
    split = {**base, "buf": L["buf"]}
    return cells([
        (1878.42, {"cyo": cyp, "egy": L["egy"], "ott": L["ott1880"]}),
        (1914.85, {"cyb": cyp, "egy": L["egy"], "ott": L["ott1914"]}),
        (1923.56, {"cyb": cyp, "tur": tlkit.polygonal(L["tur"].difference(tlkit.admin1("TUR", ["Hatay"])))}), (1939.5, {"cyb": cyp, **tur}),  # (Hatay was part of French Syria until 1939)
        (1960.62, {**base, "cyr": cyp, **tur}),
        (1964.0, {**base, "enc": L["enc"], "cyr": cyp, **tur}),
        (1974.55, {**base, "tocc": L["july"], "enc": L["enc"], "cyr": cyp, **tur}),
        (1974.62, {**split, "tocc": L["north"], "cyr": cyp, **tur}),
        (1983.87, {**split, "trnc": L["north"], "cyr": cyp, **tur}),
    ], HOLDERS, tol=0.004, tiny=0.0004, clip="50")


V = tlkit.view
V_EAST = V(28.6, 30.6, 36.9, 37.6)
V_ISLE = V(32.2, 34.5, 34.65, 35.75)
NICOSIA, KYRENIA, FAMAGUSTA, LIMASSOL, LARNACA, PAPHOS = (33.365, 35.172), (33.319, 35.34), (33.942, 35.125), (33.044, 34.675), (33.633, 34.917), (32.417, 34.767)
INV, GC, TCY = "#ffd27a", "#ffe9b0", "#a8f0e4"
R = lambda pts, a, b, col, name, **k: route(pts, [(a, 1), (b, len(pts))], col, name, kind="arrow", slim=True, sea=False, **k)
ROUTES = {
    "inv": R([(33.72, 36.0), (33.55, 35.72), (33.34, 35.42)], 1974.548, 1974.556, INV, "Turkey's invasion, 20 July 1974", over=True),
    "gc_w": R([(33.15, 35.27), (33.12, 35.12), (33.08, 34.93)], 1974.625, 1974.65, GC, "Greek Cypriots, 1974"),
    "gc_e": R([(33.85, 35.25), (33.78, 35.08), (33.66, 34.96)], 1974.625, 1974.65, GC, None),
    "tc_w": R([(32.6, 34.8), (32.8, 35.02), (33.05, 35.24)], 1975.3, 1975.65, TCY, "Turkish Cypriots, 1974–1975"),
    "tc_e": R([(33.35, 34.82), (33.52, 35.05), (33.68, 35.25)], 1975.3, 1975.65, TCY, None),
}
STOPS = [
    stop(1878.6, "In 1878 the Ottoman sultan lets Britain run Cyprus; in return Britain promises to help him against Russia. On paper it stays his. About 3 in 4 people are Greek, 1 in 4 Turkish.", V_EAST,
         [("capital", *NICOSIA, "Nicosia"), ("city", 32.31, 31.26, "Port Said, Suez Canal")]),
    stop(1914.9, "In November 1914 the Ottomans join the war on Germany's side, and Britain annexes Cyprus. In 1915 it offers the island to Greece as the price of joining the war. Greece says no.", V_EAST,
         [("capital", *NICOSIA, "Nicosia")]),
    stop(1931.85, "In 1925 Cyprus becomes a British colony. Many Greek Cypriots want 'enosis', union with Greece. In 1931 they revolt and burn the governor's house; harsh British rule follows.", V_ISLE,
         [("battle", *NICOSIA, "Nicosia"), ("city", *LIMASSOL, "Limassol"), ("city", *FAMAGUSTA, "Famagusta")]),
    stop(1955.4, "From April 1955 a Greek Cypriot armed group, EOKA, fights the British for union with Greece. Turkish Cypriots are against it: their own group, TMT, wants the island split in two.", V_ISLE,
         [("capital", *NICOSIA, "Nicosia"), ("city", *LIMASSOL, "Limassol"), ("city", *FAMAGUSTA, "Famagusta"), ("city", *PAPHOS, "Paphos")]),
    stop(1960.65, "On 16 August 1960 Cyprus becomes a country of its own, neither joined to Greece nor split. Greek and Turkish Cypriots are to share power. Britain keeps two bases.", V_ISLE,
         [("capital", *NICOSIA, "Nicosia"), ("city", *LARNACA, "Larnaca"), ("city", *PAPHOS, "Paphos")]),
    stop(1964.3, "Power-sharing fails. Fighting starts in December 1963: 364 Turkish and 174 Greek Cypriots are killed, 25,000 Turkish Cypriots flee into enclaves, and the UN sends soldiers.", V_ISLE,
         [("battle", *NICOSIA, "Nicosia"), ("city", *FAMAGUSTA, "Famagusta"), ("city", *LIMASSOL, "Limassol")]),
    stop(1974.56, "On 15 July 1974 Greece's military rulers have Cyprus's president overthrown, to join it to Greece. On 20 July Turkey invades: to protect the Turkish Cypriots, it says.", V(32.2, 34.5, 34.65, 36.0),
         [("battle", *KYRENIA, "Kyrenia"), ("battle", *NICOSIA, "Nicosia"), ("city", *LIMASSOL, "Limassol")]),
    stop(1974.66, "The coup collapses, but peace talks fail too. In August Turkey's army takes over a third of the island. About 150,000 Greek Cypriots flee to the south or are driven out.", V_ISLE,
         [("battle", *FAMAGUSTA, "Famagusta"), ("city", *NICOSIA, "Nicosia"), ("city", *KYRENIA, "Kyrenia"), ("city", *LIMASSOL, "Limassol")]),
    stop(1975.7, "By 1975 some 60,000 Turkish Cypriots have moved to the north. People who lived side by side are now apart, with UN soldiers between them. Settlers come to the north from Turkey.", V_ISLE,
         [("capital", *NICOSIA, "Nicosia"), ("city", *PAPHOS, "Paphos"), ("city", *FAMAGUSTA, "Famagusta")]),
    stop(1983.9, "On 15 November 1983 the north declares itself a state, the Turkish Republic of Northern Cyprus. Only Turkey recognises it; the UN calls it invalid and asks all others not to.", V_ISLE,
         [("capital", *NICOSIA, "Nicosia"), ("city", *KYRENIA, "Kyrenia"), ("city", *LARNACA, "Larnaca")]),
    stop(2004.4, "In April 2004 both sides vote on a UN plan to join up again: 65% of Turkish Cypriots say yes, 76% of Greek Cypriots no. In May Cyprus enters the EU, still divided.", V_ISLE,
         [("capital", *NICOSIA, "Nicosia"), ("city", *LIMASSOL, "Limassol"), ("city", *FAMAGUSTA, "Famagusta")]),
]
