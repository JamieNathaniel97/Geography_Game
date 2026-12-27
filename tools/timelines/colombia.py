"""Colombia and Panama, 1819–1904 (Timelines.md priority 2, kind C: "Gran Colombia 1819–31; New Granada; Panama leaves
1903"), a story on the time machine's world map.

Boyacá and Gran Colombia's founding at Angostura (1819); Carabobo and the congress of Cúcuta (1821); Panama's
independence from Spain (1821); Pichincha, and Quito and Guayaquil joining (1822); the union at its largest and Ayacucho
(1824); its strains and Bolívar's dictatorship (1826–1828); the war with Peru (1828–1829); the breakup (1830) and New
Granada (1831); the Free State of the Isthmus (1840–1841); the treaty of 1846 with the United States; the Panama Railway
and the State of Panama (1855); the United States of Colombia (1863); the French canal (1881–1889); the Republic of
1886; the Thousand Days' War (1899–1902); the treaty Colombia's Senate rejected, Panama's separation (1903) and the
Canal Zone (1904).

Shapes: the states are Cliopatria's (CC BY 4.0): Gran Colombia's parts are its New Granada, Venezuela and Ecuador of
1834–1840, and New Granada's south-eastern border moves in 1853, as Cliopatria has it. In the Amazon all of these were
claims, over land that hardly anyone from Bogotá, Quito or Lima had seen; they were settled much later. Panama is the
app's world map (its 1:50m coast, for the close views of the isthmus), with today's borders. The parts within a state are today's provinces (Natural Earth, public domain),
which only roughly follow the old ones:
- 1819, as Spain held it until 1820–1822: New Granada's coast (Bolívar, Atlántico, Magdalena, La Guajira, Cesar, Sucre
  and Córdoba), Popayán (Cauca) and Pasto (Nariño and Putumayo), and Venezuela but for the patriots' Guayana, Apure and
  Margarita (its states of Bolívar, Amazonas, Delta Amacuro, Apure and Nueva Esparta). Popayán and parts of Venezuela
  changed hands several times; the story has one date for each.
- Guayaquil's free province of 1820–1822: Ecuador's Guayas, Santa Elena, Manabí, Los Ríos and El Oro.
- What Peru's forces held in early 1829: Guayas, Santa Elena, El Oro and Loja.
- The Cauca, with Ecuador from 1830 to 1832: Nariño, Cauca and Valle del Cauca.
- The nine states of 1863: today's departments, joined.
Drawn by hand: the Canal Zone, 8 km (5 miles) each side of the canal's line, without Panama City and Colón. The land
between Quito and the Amazon that Cliopatria gives Gran Colombia to 1833 and Peru from 1834 is "Jaén and Maynas",
claimed by both sides: pale, hatched and flagless, as the app draws disputed land. The Essequibo, claimed by Gran
Colombia and then Venezuela against Britain, is blank in Cliopatria until 1885, and isn't drawn. All approximate.

Flags (Wikimedia Commons): Gran Colombia's of 1819 (Venezuela's own) and October 1821; New Granada's to 1834 and from
1834; Colombia's since November 1861; Guayaquil's of 1820–1822; Venezuela's and Ecuador's of 1830; Peru's of 1825;
Panama's first of November 1903 and today's, in use by December 1903; Spain's; the United States' of 1896–1908. The
State of Panama's (1855–1886) and the Free State's (1840–1841) have none: the ones on Commons give no source.

Facts from Wikipedia (English and Spanish, in tools/downloads/co/wiki, in my own words): "Spanish reconquest of New
Granada", "Battle of Boyacá", "Bolívar's campaign to liberate New Granada", "Congress of Angostura", "Gran Colombia",
"Battle of Carabobo", "Congress of Cúcuta", "Venezuelan War of Independence", "Colombian War of Independence", "Batalla
de Ciénaga", "Independence of Panama from Spain", "Battle of Pichincha", "Free Province of Guayaquil", "Provincia Libre
de Guayaquil", "Guayaquil Conference", "Departments of Gran Colombia", "Battle of Ayacucho", "La Cosiata", "Convention
of Ocaña", "Simón Bolívar", "Antonio José de Sucre", "Gran Colombia–Peru War", "Battle of Tarqui", "Dissolution of Gran
Colombia", "José Antonio Páez", "Juan José Flores", "Republic of New Granada", "Guerra del Cauca", "Tratado de Pasto",
"Colombia–Ecuador border", "José Domingo Espinar", "Estado del Istmo", "Estado Libre del Istmo", "Tomás Herrera", "War
of the Supremes", "Mallarino–Bidlack Treaty", "Panama Railroad", "Panama State", "Estado Soberano de Panamá", "Justo
Arosemena", "Granadine Confederation", "Colombian Civil War (1860–1862)", "Rionegro Constitution", "United States of
Colombia" and the nine states' own articles, "History of the Panama Canal", "Panama scandals", "Colombian Civil War
(1884–1885)", "Panama crisis of 1885", "Burning of Colón", "Colombian Constitution of 1886", "Regeneration (Colombia)",
"Thousand Days' War", "Hay–Herrán Treaty", "Separation of Panama from Colombia", "USS Nashville (PG-7)", "Manuel Amador
Guerrero", "Hay–Bunau-Varilla Treaty", "Panama Canal Zone", "Thomson–Urrutia Treaty", "Flag of Colombia", "Flag of Gran
Colombia", "Flag of Panama" and "Bandera de Panamá"; for Jaén and Maynas, "Ecuadorian–Peruvian territorial dispute".
"""
import functools

import shapely

import tlkit

P = functools.partial(tlkit.piece, clip="110")  # (the time machine's 1:110m land)
P50 = functools.partial(tlkit.piece, clip="50", tol=0.003, nd=3)  # (Panama: the 1:50m coast)

TITLE = "Colombia and Panama, 1819–1904"
KIND = "story"
MAP = "world"
GROUP = "country"
SUBJECTS = ["COL", "PAN"]
MIN, MAX = 1819, 1904
CREDIT = ("Borders: Cliopatria (CC BY 4.0), Natural Earth and the app's world map; approximate. Flags: Wikimedia "
          "Commons.")
NOTE = "Borders are approximate; in the Amazon they were claims, settled only later."

# ----- the moments: years with fractions for the month -----
BOYACA19 = 1819.6  # Boyacá, 7 August 1819
ANGOST19 = 1819.96  # the Republic of Colombia, 17 December 1819
GUAY20 = 1820.77  # Guayaquil free of Spain, 9 October 1820
COAST20 = 1820.86  # New Granada's coast: Santa Marta, 11 November 1820 (Cartagena held out to October 1821)
CARAB21 = 1821.48  # Carabobo, 24 June 1821
FLAG21 = 1821.76  # Colombia's own flag, 6 October 1821
PAN21 = 1821.91  # Panama independent, 28 November 1821
GUAY22F = 1822.0  # (Guayaquil's flag is shown at the moment that tells of it)
PICH22 = 1822.39  # Pichincha, 24 May 1822
QUITO22 = 1822.42  # the moment that tells of it, after Pasto's surrender (8 June)
GUAY22 = 1822.58  # Guayaquil taken into Colombia, 31 July 1822
AYAC24 = 1824.94  # Ayacucho, 9 December 1824
DICT28 = 1828.65  # Bolívar's dictatorship, 27 August 1828
GUAYOCC = 1829.05  # Guayaquil surrenders to Peru's navy, 19 January 1829
TARQUI29 = 1829.15  # Tarqui, 27 February 1829
GUAYFREE = 1829.55  # Peru leaves Guayaquil, 21 July 1829
SPLIT30 = 1830.37  # Venezuela and Ecuador leave, May 1830
BOLIVAR30 = 1830.96  # Bolívar dies, 17 December 1830
CAUCA30 = 1830.97  # Ecuador takes in the Cauca, 20 December 1830
NG31 = 1831.8  # New Granada, 20 October 1831
PASTO32 = 1832.94  # the Treaty of Pasto, 8 December 1832
CLIO34 = 1834.0  # (Cliopatria draws Gran Colombia to 1833: the pieces of its parts stay until then)
FLAG34 = 1834.35  # New Granada's second flag, 9 May 1834
ISTMO40 = 1840.88  # the Free State of the Isthmus, 18 November 1840
REJOIN41 = 1842.0  # back in New Granada, 31 December 1841
BIDLACK46 = 1846.95  # the Mallarino–Bidlack Treaty, 12 December 1846
CLIO53 = 1853.0  # (Cliopatria moves New Granada's border in the Amazon)
RAIL55 = 1855.16  # the State of Panama, 27 February 1855 (the railway opened on 28 January)
FLAG61 = 1861.9  # Colombia's flag, 26 November 1861
USC63 = 1863.35  # the constitution of Rionegro, 8 May 1863
CANAL81 = 1881.5  # the French canal, 1881–1889
REP86 = 1886.6  # the Republic of Colombia, 5 August 1886
WAR02 = 1902.89  # the peace of the Wisconsin, 21 November 1902
HERRAN03 = 1903.61  # the Senate rejects the Hay–Herrán Treaty, 12 August 1903
PAN03 = 1903.84  # Panama separates, 3 November 1903
ZONE04 = 1904.0  # the Canal Zone (the treaty of 18 November 1903; as 1904.0: a story's moments can't pass its MAX)

AMBER, SAND, RUST, CLAY, GREEN, BLUE, PALE, TEAL, RED, PURPLE, GREY = (
    "#c9a227", "#dcc476", "#c0623a", "#d9a08a", "#4f8a4c", "#4a78b5", "#9db8d6", "#3f8f8a", "#a3483f", "#8e5ea2",
    "#8f9692")

HOLDERS = {
    "free": {"n": "Held by Bolívar's patriots", "short": "Patriots", "col": SAND, "years": "to 1819",
             "note": "While Spain held the rest, the patriots' bases were the plains of Apure and Casanare, Guayana on "
                     "the Orinoco, and Margarita island. Boyacá won them most of New Granada."},
    "gc": {"n": "The Republic of Colombia (Gran Colombia)", "short": "Colombia", "col": AMBER,
           "flags": [(MIN, "co-1819"), (FLAG21, "co-1821")], "years": "1819–1831", "cap": "Bogotá",
           "note": "One state of today's Colombia, Venezuela, Ecuador and Panama. Bolívar was its president until "
                   "1830; while he was away at war his vice-president, Santander, governed.",
           "flagNote": "Venezuela's flag of 1811 served first. Its own was set in October 1821."},
    "ng": {"n": "The Republic of New Granada", "short": "New Granada", "col": AMBER,
           "flags": [(MIN, "co-1831"), (FLAG34, "co-1834"), (FLAG61, "co")], "years": "1831–1858", "cap": "Bogotá",
           "note": "Today's Colombia and Panama, first led by Santander. It became the Granadine Confederation in "
                   "1858, and the United States of Colombia during the civil war that followed."},
    "usc": {"inner": True, "n": "The United States of Colombia", "short": "Colombia", "col": AMBER, "flags": [(MIN, "co")],
            "years": "1863–1886", "cap": "Bogotá",
            "note": "Nine states, each with its own government and laws; the president of the union served only two "
                    "years, and its army was cut to a small guard. Several civil wars were fought in it."},
    "col": {"n": "The Republic of Colombia", "short": "Colombia", "col": AMBER, "flags": [(MIN, "co")],
            "years": "since 1886", "cap": "Bogotá",
            "note": "Rafael Núñez, once a Liberal, and the Conservatives ended the federation: the states became "
                    "departments, run by governors whom the president chose."},
    "pst": {"n": "The State of Panama (self-governing)", "short": "State of Panama", "col": PALE, "years": "1855–1886",
            "cap": "Panama City",
            "note": "A state of New Granada, then of the Granadine Confederation and the United States of Colombia, "
                    "with a government and laws of its own. It was Justo Arosemena's idea, and he led it first."},
    "istmo": {"n": "The Free State of the Isthmus", "short": "Free State", "col": BLUE, "years": "1840–1841",
              "cap": "Panama City",
              "note": "The provinces of Panama and Veraguas, under Tomás Herrera. Costa Rica recognised it."},
    "pan": {"n": "The Republic of Panama", "short": "Panama", "col": BLUE, "flags": [(MIN, "pa-1903"), (ZONE04, "pa")],
            "years": "since 1903", "cap": "Panama City",
            "note": "Its first president, from February 1904, was Manuel Amador Guerrero, one of the leaders of the "
                    "separation.",
            "flagNote": "The first flag had its blue quarter at the top left. Today's order was in use by December "
                        "1903."},
    "zone": {"n": "The Panama Canal Zone, run by the US", "short": "Canal Zone", "col": RUST, "hatch": True,
             "flags": [(MIN, "us-1896")], "years": "1904–1979",
             "note": "The treaty let the US use, occupy and control it 'in perpetuity'. Panama City and Colón stayed "
                     "outside. New treaties ended the Zone in 1979, and Panama took over the canal at the end of "
                     "1999."},
    "ven": {"n": "Venezuela", "col": CLAY, "flags": [(MIN, "ve-1830")], "years": "since 1830", "cap": "Caracas",
            "note": "A congress at Valencia, from 6 May 1830, made it a separate state again, with José Antonio Páez "
                    "as president."},
    "ecu": {"n": "Ecuador", "col": GREEN, "flags": [(MIN, "ec-1830")], "years": "since 1830", "cap": "Quito",
            "note": "The old departments of the south, named after the equator. Its first president was Juan José "
                    "Flores, a general from Venezuela."},
    "cauca": {"n": "The Cauca, joined to Ecuador", "short": "Cauca", "col": GREEN, "hatch": True,
              "flags": [(MIN, "ec-1830")], "years": "1830–1832",
              "note": "Popayán, Pasto and Buenaventura declared for Ecuador in 1830. New Granada took them back in "
                      "1832, and a treaty signed at Pasto put the border on the Carchi river, where it still runs."},
    "gye": {"n": "The Free Province of Guayaquil", "short": "Free Province", "col": TEAL,
            "flags": [(GUAY22F, "guayaquil")], "years": "1820–1822", "cap": "Guayaquil",
            "note": "It threw out Spain on 9 October 1820 and governed itself, led by the poet José Joaquín de Olmedo. "
                    "Some there wanted to join Colombia, some Peru, and some neither."},
    "peru": {"n": "Held by Peru's army and navy", "short": "Peru", "col": RED, "hatch": True,
             "flags": [(MIN, "pe-1825")], "years": "November 1828 – July 1829",
             "note": "Peru's president, La Mar, who was born in Cuenca, led its army through Loja; its navy took "
                     "Guayaquil in January 1829, and left it on 21 July."},
    "maynas": {"n": "Jaén and Maynas: claimed by both sides", "short": "Jaén and Maynas", "col": GREY, "light": True,
               "hatch": True, "years": "from 1822",
               "note": "Claimed by Colombia, and after it by Ecuador, as part of the old lands of Quito; and by Peru, "
                       "by a royal order of 1802 and because Peru governed them. Settled only in 1942 and 1998."},
    "spain": {"n": "Under Spain", "short": "Spain", "col": PURPLE, "flags": [(MIN, "es-1785")], "years": "to 1822",
              "note": "The Viceroyalty of New Granada and the Captaincy General of Venezuela. Spain's last fortress "
                      "here, Puerto Cabello in Venezuela, gave up in late 1823."},
}

# the canal, from the Caribbean off Colón through Gatún and Gamboa and the Culebra Cut to Panama Bay
CANAL = [(-79.917, 9.40), (-79.923, 9.275), (-79.925, 9.20), (-79.84, 9.165), (-79.70, 9.117), (-79.612, 9.017),
         (-79.591, 8.996), (-79.565, 8.95), (-79.52, 8.88)]
COAST = ["Bolívar", "Atlántico", "Magdalena", "La Guajira", "Cesar", "Sucre", "Córdoba"]
GUAYANA = ["Bolívar", "Amazonas", "Delta Amacuro", "Apure", "Nueva Esparta"]
GUAYAS = ["Guayas", "Santa Elena", "Manabi", "Los Rios", "El Oro"]
OCC29 = ["Guayas", "Santa Elena", "El Oro", "Loja"]
CAUCA = ["Nariño", "Cauca", "Valle del Cauca"]
# the states of 1863 (id: name, today's departments), but for Panama; the rest of the country is the Cauca's
STATES = {
    "s_ant": ("Antioquia", ["Antioquia", "Caldas"]),
    "s_bol": ("Bolívar", ["Bolívar", "Atlántico", "Sucre", "Córdoba"]),
    "s_boy": ("Boyacá", ["Boyacá", "Casanare", "Arauca"]),
    "s_cun": ("Cundinamarca", ["Cundinamarca", "Bogota", "Meta", "Guaviare", "Vichada"]),
    "s_mag": ("Magdalena", ["Magdalena", "Cesar", "La Guajira"]),
    "s_san": ("Santander", ["Santander", "Norte de Santander"]),
    "s_tol": ("Tolima", ["Tolima", "Huila"]),
}


@functools.cache
def lands():
    U, poly = tlkit.union, tlkit.polygonal
    cut = lambda a, b: poly(a.intersection(b))
    less = lambda a, *b: poly(a.difference(U(*b)))
    # a province's shape, grown well out to sea and over the border (each is then cut to its state)
    prov = lambda a3, names: tlkit.admin1(a3, names, grow=0.3)
    pan = tlkit.country("PAN")
    isthmus = U(pan, tlkit.country("PAN", "110m"), tlkit.box(-84.0, 6.9, -77.9, 10.0))
    darien = tlkit.box(-78.2, 6.9, -76.8, 9.0)

    def mainland(no, year):  # a state of Cliopatria's without Panama, up to Panama's border as the world map draws it
        g = U(less(tlkit.polity(no, year), isthmus),
              less(cut(U(tlkit.country("COL"), tlkit.country("COL", "110m")), darien), pan))
        return U([p for p in getattr(g, "geoms", [g]) if p.area > 0.1])
    ng, col = mainland(1212, 1840), mainland(1182, 1900)
    gc = tlkit.polity(491, 1825)
    ven = tlkit.polity(1516, 1840)
    ecu = less(tlkit.polity(1189, 1840), tlkit.box(-92.5, -2.0, -88.5, 1.0))  # (the Galápagos: Ecuador's from 1832)
    maynas = cut(less(gc, ng, ven, ecu, isthmus), tlkit.box(-80.0, -6.5, -68.0, 0.2))
    maynas = max(getattr(maynas, "geoms", [maynas]), key=lambda p: p.area)
    coast = cut(ng, prov("COL", COAST))
    popayan = less(cut(ng, prov("COL", ["Cauca"])), coast)
    pasto = less(cut(ng, prov("COL", ["Nariño", "Putumayo"])), popayan, coast)
    guayana = cut(ven, prov("VEN", GUAYANA))
    guayas = cut(ecu, prov("ECU", GUAYAS))
    occ = cut(ecu, prov("ECU", OCC29))
    cauca = cut(ng, prov("COL", CAUCA))
    S, rest = {}, col
    for k, (_, names) in STATES.items():
        S[k] = cut(rest, prov("COL", names))
        rest = less(rest, S[k])
    S["s_cau"] = rest
    zone = shapely.LineString(CANAL).buffer(0.073, cap_style="flat")
    zone = less(cut(zone, pan), tlkit.box(-79.545, 8.93, -79.4, 9.02), tlkit.box(-79.91, 9.33, -79.86, 9.42))
    return {"ng": ng, "col": col, "ven": ven, "ecu": ecu, "maynas": maynas, "coast": coast, "popayan": popayan,
            "pasto": pasto, "ngfree": less(ng, coast, popayan, pasto), "ngnorth": less(ng, pasto), "guayana": guayana,
            "caracas": less(ven, guayana), "guayas": guayas, "quito": less(ecu, guayas), "occ": occ,
            "ecu29": less(ecu, occ), "cauca": cauca, "ngrest": less(ng, cauca), "pan": pan, "zone": zone,
            "panout": less(pan, zone), **S}


# the cards' "This land", in words: most pieces are cut for one moment, and their own years are only that moment's
SINCE = ("New Granada 1831–1858, the Granadine Confederation 1858–1863, the United States of Colombia 1863–1886, and "
         "the Republic of Colombia since")
COL_LAND = "Part of Gran Colombia 1819–1831, " + SINCE
VEN_LAND = "Under Spain until 1819–1823; in Gran Colombia to 1830; Venezuela since"
ECU_LAND = "Under Spain until 1822; in Gran Colombia 1822–1830; Ecuador since"
PAN_LAND = ("Under Spain to 1821; with Gran Colombia, New Granada and Colombia 1821–1903 (apart from them for months "
            "in 1830 and 1831, and in 1840–1841); independent since 1903")


# (Margarita, free from 1816, with Guayana; San Andrés and Providencia, far off, which joined Gran Colombia in June 1822)
ISLANDS = {(-64.5, 10.7, -63.7, 11.2): ["guayana", "venezuela"], (-81.9, 12.3, -81.2, 13.5): ["coast", "newgranada", "ngrest", "colombia", "s_bol"]}


def pieces():
    L = lands()
    big = dict(tol=0.03)
    out = [
        # 1819–1822: the parts of New Granada, Venezuela and Quito as each was won from Spain
        P("ngfree", "New Granada's interior", L["ngfree"], [(MIN, ANGOST19, "free"), (ANGOST19, COAST20, "gc")], **big,
          land="Retaken by Spain in 1816, and won by Bolívar's army in 1819. " + COL_LAND),
        P("coast", "New Granada's Caribbean coast", L["coast"], [(MIN, COAST20, "spain")],
          **big, land="Under Spain until 1820–1821 (Cartagena held out to October 1821). " + COL_LAND),
        P("popayan", "Popayán", L["popayan"], [(MIN, COAST20, "spain")], **big,
          land="Under Spain, and fought over from 1819 to 1821. " + COL_LAND),
        P("ngnorth", "New Granada north of Pasto", L["ngnorth"], [(COAST20, PICH22, "gc")], **big,
          land="Won from Spain in 1819–1821. " + COL_LAND),
        P("pasto", "Pasto", L["pasto"], [(MIN, PICH22, "spain")], **big,
          land="Loyal to Spain's king until June 1822, and in revolt again until 1824. " + COL_LAND),
        P("guayana", "Guayana, Apure and Margarita", L["guayana"], [(MIN, ANGOST19, "free"), (ANGOST19, CARAB21, "gc")],
          **big, land="Won by the patriots in 1816–1818; in Gran Colombia 1819–1830; Venezuela since"),
        P("caracas", "Caracas and northern Venezuela", L["caracas"], [(MIN, CARAB21, "spain")], **big, land=VEN_LAND),
        P("venezuela", "Venezuela", L["ven"], [(CARAB21, SPLIT30, "gc"), (SPLIT30, CLIO34, "ven")], **big,
          land=VEN_LAND),
        P("quito", "Quito and Cuenca", L["quito"], [(MIN, PICH22, "spain"), (PICH22, GUAY22, "gc")], **big,
          land=ECU_LAND),
        P("guayaquil", "Guayaquil and the coast", L["guayas"], [
            (MIN, GUAY20, "spain"), (GUAY20, GUAY22, "gye")], **big,
          land="Under Spain until 1820; a free province 1820–1822; in Gran Colombia 1822–1830; Ecuador since"),
        # 1822–1834: the south, with the war of 1829
        P("ecuador", "Quito, Guayaquil and Cuenca (today's Ecuador)", L["ecu"], [
            (GUAY22, GUAYOCC, "gc"), (GUAYFREE, SPLIT30, "gc"), (SPLIT30, CLIO34, "ecu")], **big, land=ECU_LAND),
        P("ecu29", "Quito and Cuenca", L["ecu29"], [(GUAYOCC, GUAYFREE, "gc")], **big, land=ECU_LAND),
        P("occ29", "Guayaquil and Loja", L["occ"], [(GUAYOCC, GUAYFREE, "peru")], **big,
          land=ECU_LAND + ". Held by Peru's forces for months in 1828–1829"),
        P("maynas", "Jaén and Maynas", L["maynas"], [(PICH22, CLIO34, "maynas")], **big,
          land="Claimed by Colombia, then Ecuador, and by Peru, which governed them; today mostly in Peru"),
        # New Granada and Colombia, without Panama
        P("newgranada", "New Granada (today's Colombia)", L["ng"], [
            (PICH22, CAUCA30, "gc"), (PASTO32, CLIO53, "ng")], **big, land=COL_LAND),
        P("ngrest", "New Granada but for the Cauca", L["ngrest"], [(CAUCA30, NG31, "gc"), (NG31, PASTO32, "ng")], **big,
          land=COL_LAND),
        P("cauca", "The Cauca: Popayán, Pasto and Buenaventura", L["cauca"], [(CAUCA30, PASTO32, "cauca")], **big,
          land="Part of Gran Colombia; with Ecuador 1830–1832; " + SINCE),
        P("colombia", "Colombia without Panama", L["col"], [(CLIO53, USC63, "ng"), (REP86, None, "col")], **big,
          land=COL_LAND),
    ]
    # the states of 1863–1886
    names = {k: n for k, (n, _) in STATES.items()} | {"s_cau": "Cauca, with the Amazon"}
    out += [P(k, "The State of " + n, L[k], [(USC63, REP86, "usc")], tol=0.02,
              land="A state of the Granadine Confederation, then of the United States of Colombia (to 1886)")
            for k, n in names.items()]
    # Panama, at a finer coast
    out += [
        P50("panama", "Panama", L["pan"], [
            (MIN, PAN21, "spain"), (PAN21, NG31, "gc"), (NG31, ISTMO40, "ng"), (ISTMO40, REJOIN41, "istmo"),
            (REJOIN41, RAIL55, "ng"), (RAIL55, REP86, "pst"), (REP86, PAN03, "col"), (PAN03, ZONE04, "pan")],
            land=PAN_LAND),
        P50("panout", "Panama outside the Canal Zone", L["panout"], [(ZONE04, None, "pan")], land=PAN_LAND),
        P50("canalzone", "The Panama Canal Zone", L["zone"], [(ZONE04, None, "zone")],
            land="Part of Panama; run by the United States 1904–1979, and the canal itself until the end of 1999"),
    ]
    return out


# the cameras: tlkit.view fits a box (w, s, e, n) above the caption
V = tlkit.view
low = tlkit.view_low  # (for a caption with a legend of three or more holders)
# (the map's buttons cover the top right: Gran Colombia, which would reach under them, sits lower)
down = lambda v, d: (v[0], round(v[1] + d, 2), *v[2:])
UNION = (-83.0, -5.2, -59.9, 12.5)
V_UNION, V_UNION2 = down(low(*UNION), 4.6), down(V(*UNION), 1.0)  # Gran Colombia
V_SPLIT = down(low(*UNION), 3.4)
V_SOUTH = low(-82.0, -5.6, -74.4, 1.8)  # Quito and Guayaquil
V_PERU = V(-83.0, -14.6, -60.0, 12.5)  # Gran Colombia and Peru's highlands
V_NG = V(-83.2, -4.3, -66.0, 12.6)  # New Granada
V_NG3 = down(low(-83.2, -5.2, -65.0, 12.6), 1.6)
V_ISTHMUS = V(-83.1, 7.1, -77.0, 9.8)  # Panama
V_CANAL = V(-80.35, 8.72, -79.25, 9.5)  # the canal
V_ZONE = low(-80.35, 8.72, -79.25, 9.5)
S = lambda y, t, v, m=(), **k: {"y": y, "t": t, "v": list(v), "m": [list(x) for x in m], **k}
BOGOTA, CARACAS, PANAMA, COLON = (-74.08, 4.61), (-66.9, 10.5), (-79.53, 8.96), (-79.9, 9.36)
QUITO, GUAYAQUIL, POPAYAN, CARTAGENA = (-78.5, -0.22), (-79.9, -2.19), (-76.6, 2.44), (-75.5, 10.4)
STOPS = [
    S(BOYACA19, "Spain has held New Granada again since 1816. Simón Bolívar leads an army from Venezuela's plains over "
                "the Andes, beats Spain's at Boyacá (7 August 1819) and enters Bogotá.",
      V_UNION, [("battle", -73.43, 5.45, "Boyacá"), ("capital", *BOGOTA, "Bogotá"), ("city", *CARACAS, "Caracas")]),
    S(ANGOST19, "At Angostura, Venezuela and New Granada unite as the Republic of Colombia (17 December 1819), with "
                "Quito to follow once it is free. To tell it from today's, historians call it Gran Colombia.",
      V_UNION, [("star", -63.55, 8.12, "Angostura"), ("capital", *BOGOTA, "Bogotá")]),
    S(CARAB21, "Victory at Carabobo (24 June 1821) frees most of Venezuela. At Cúcuta a congress writes a constitution "
               "for one state, ruled from Bogotá, with Bolívar as its president.",
      V_UNION, [("battle", -68.1, 10.0, "Carabobo"), ("star", -72.48, 7.85, "Cúcuta"),
                ("capital", *BOGOTA, "Bogotá")]),
    S(PAN21, "Spain's governor leaves Panama to fight in Quito. Panama's leading men bribe his garrison to desert, "
             "declare independence without a battle (28 November 1821) and choose to join Colombia.",
      V_ISTHMUS, [("star", *PANAMA, "Panama City")]),
    S(QUITO22, "Sucre beats the Spanish on the slopes of Pichincha (24 May 1822), and Quito joins Colombia. In July "
               "Bolívar takes over Guayaquil, an independent province since 1820, against its leaders' wishes.",
      V_SOUTH, [("battle", -78.6, -0.17, "Pichincha"), ("city", *GUAYAQUIL, "Guayaquil")]),
    S(AYAC24, "Colombia at its largest: twelve departments, from the Orinoco to the Pacific. Its army goes on to help "
              "free Peru, where Sucre beats the royalists' last big army at Ayacucho (9 December 1824).",
      V_PERU, [("capital", *BOGOTA, "Bogotá"), ("battle", -74.3, -13.1, "Ayacucho")]),
    S(DICT28, "The union strains. Venezuela's General Páez rebels (30 April 1826), and a convention at Ocaña breaks up "
              "in June 1828. Bolívar rules as dictator from 27 August, and escapes assassins in September.",
      V_UNION2, [("star", -68.0, 10.18, "Valencia"), ("city", -73.35, 8.24, "Ocaña"), ("capital", *BOGOTA, "Bogotá")]),
    S(TARQUI29, "Colombia and Peru go to war over Guayaquil, Jaén and Maynas. Peru's navy takes Guayaquil (January "
                "1829), but Sucre beats its army at Tarqui (27 February). The peace leaves the border vague.",
      V_SOUTH, [("battle", -79.05, -3.0, "Tarqui"), ("ship", *GUAYAQUIL, "Guayaquil"), ("city", *QUITO, "Quito")]),
    S(BOLIVAR30, "Venezuela, under Páez, and Ecuador, under Flores, leave the union (May 1830). Sucre is murdered in "
                 "June, and Bolívar, who has resigned, dies at Santa Marta on 17 December.",
      V_SPLIT, [("city", -74.2, 11.24, "Santa Marta"), ("capital", *BOGOTA, "Bogotá"), ("capital", *QUITO, "Quito")]),
    S(NG31, "What is left becomes New Granada (20 October 1831). Panama has broken away twice, in 1830 and 1831, and "
            "come back. The Cauca, which joined Ecuador in 1830, is won back in a war in 1832.",
      V_NG3, [("capital", *BOGOTA, "Bogotá"), ("city", *POPAYAN, "Popayán"), ("city", *PANAMA, "Panama City")]),
    S(ISTMO40, "During a civil war Panama declares itself independent (18 November 1840) under Colonel Tomás Herrera: "
               "the Free State of the Isthmus. After 13 months it rejoins New Granada (31 December 1841).",
      V_ISTHMUS, [("star", *PANAMA, "Panama City")]),
    S(BIDLACK46, "By the Mallarino–Bidlack Treaty (12 December 1846) New Granada lets the United States cross the "
                 "isthmus freely. In return, the US guarantees the route's neutrality and New Granada's rule over "
                 "Panama.",
      V_NG, [("treaty", *BOGOTA, "Bogotá"), ("city", *PANAMA, "Panama City")]),
    S(RAIL55, "California's gold rush brings a US-built railway across Panama (opened 28 January 1855); building it "
              "cost 5,000–10,000 workers their lives. A month later Panama becomes a self-governing state.",
      V_ISTHMUS, [("city", *COLON, "Colón"), ("star", *PANAMA, "Panama City")]),
    S(USC63, "After a civil war (1860–1862) the Liberals make a constitution at Rionegro (8 May 1863): the United "
             "States of Colombia, nine states, Panama among them, that run their own affairs.",
      V_NG, [("label", -75.2, 9.0, "Bolívar"), ("label", -73.6, 10.4, "Magdalena"), ("label", -76.0, 6.8, "Antioquia"),
             ("label", -72.4, 7.3, "Santander"), ("label", -71.6, 5.6, "Boyacá"), ("label", -71.5, 3.7, "Cundinamarca"),
             ("label", -75.5, 3.5, "Tolima"), ("label", -77.2, 2.0, "Cauca")]),
    S(CANAL81, "A French company under Ferdinand de Lesseps, who built the Suez Canal, begins digging a canal (1881). "
               "Disease and accidents kill about 22,000 workers, and in 1889 it goes bankrupt.",
      V_CANAL, [("city", *COLON, "Colón"), ("label", -79.65, 9.05, "Culebra"), ("city", *PANAMA, "Panama City")]),
    S(REP86, "Rebels take Colón and Panama City in a civil war (1885); Colón burns down, and US marines land. The "
             "victors end the federation: in the Republic of Colombia (1886), Panama is a mere department.",
      V_NG, [("capital", *BOGOTA, "Bogotá"), ("battle", *COLON, "Colón")]),
    S(WAR02, "The Thousand Days' War between Liberals and Conservatives (1899–1902) kills an estimated 100,000–180,000 "
             "people. It ends with a peace signed off Panama on a US warship, the Wisconsin.",
      V_NG, [("battle", -73.2, 7.2, "Palonegro"), ("treaty", -79.5, 8.7, "Wisconsin"), ("capital", *BOGOTA, "Bogotá")]),
    S(HERRAN03, "The US wants to finish the canal. Colombia's Senate rejects a treaty that would lease it a strip "
                "across Panama for $10 million and $250,000 a year (12 August 1903).",
      V_NG, [("treaty", *BOGOTA, "Bogotá"), ("ship", -79.7, 9.15, "the canal")]),
    # (474 of Colombia's soldiers landed at Colón, and were kept from crossing to Panama City: "History of Panama")
    S(PAN03, "Panama declares independence (3 November 1903), backed by the US: its warships keep Colombia from "
             "retaking it, and it recognises the new republic within days.",
      V_ISTHMUS, [("star", *PANAMA, "Panama City"), ("ship", -79.93, 9.6, "USS Nashville")]),
    S(ZONE04, "By a treaty signed for Panama by a Frenchman, Bunau-Varilla (18 November 1903), the US gets a canal "
              "zone 16 km wide. It opens the canal in 1914. Colombia recognises Panama in 1921, for $25 million.",
      V_ZONE, [("city", *COLON, "Colón"), ("capital", *PANAMA, "Panama City")]),
]
