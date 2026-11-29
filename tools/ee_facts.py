"""Estonia's 15 counties (maakonnad) (Estonia_plan.md): the config for tools/build_country.py and the Learning card facts.
Card fact fields: see tools/at_facts.py; Estonia's own three: islands (islands or manor), song (song festival
tradition), tech (tech or e-government link). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/ee/wiki/); facts not found are left out.
Populations: Statistics Estonia, 1 January 2026 (table RV0240, its open API); the counties add up to the national total,
1,360,745. Areas: the counties' Wikipedia infoboxes (Statistics Estonia). Games 5 and 6 use the county flags (official).
Natural Earth has the county codes from before 2022 (EE-44 Ida-Viru...): NE_FIX gives the current ISO codes, which the
flags and the census use.
"""

A3, A2 = "EST", "EE"
WINDOW = (19.6, 56.4, 30.4, 60.6)     # Estonia and the Gulf of Finland, with room for a tall phone screen
DETAIL = (21.6, 57.4, 28.3, 59.8)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Statistics Estonia, 1 January 2026 (RV0240)", "2026", 1360745
CAP_LL = {"Kärdla": [22.749, 58.998], "Jõhvi": [27.414, 59.357], "Jõgeva": [26.394, 58.746], "Paide": [25.562, 58.886],
          "Rakvere": [26.355, 59.346], "Põlva": [27.069, 58.060], "Rapla": [24.793, 59.007], "Kuressaare": [22.485, 58.253],
          "Valga": [26.047, 57.778], "Võru": [27.006, 57.834]}
NE_FIX = {("EE-44", "Ida-Viru"): "45", ("EE-49", "Jõgeva"): "50", ("EE-51", "Järva"): "52", ("EE-57", "Lääne"): "56",
          ("EE-59", "Lääne-Viru"): "60", ("EE-65", "Põlva"): "64", ("EE-67", "Pärnu"): "68", ("EE-70", "Rapla"): "71",
          ("EE-78", "Tartu"): "79", ("EE-82", "Valga"): "81", ("EE-86", "Võru"): "87"}

C = "County"


def P(short, seat, pop, area, **kw):
    return dict(name=f"{short} County", names=[short, f"{short}maa", f"{short} maakond"], capital=seat, pop=pop, area=area, kind=C, **kw)


PARTS = {
    "37": P("Harju", "Tallinn", 644758, 4333),
    "39": P("Hiiu", "Kärdla", 8330, 1023),
    "45": P("Ida-Viru", "Jõhvi", 127909, 2972),
    "50": P("Jõgeva", "Jõgeva", 26526, 2604),
    "52": P("Järva", "Paide", 29573, 2460),
    "56": P("Lääne", "Haapsalu", 20200, 2383),
    "60": P("Lääne-Viru", "Rakvere", 58309, 3696),
    "64": P("Põlva", "Põlva", 23223, 2165),
    "68": P("Pärnu", "Pärnu", 87015, 4807),
    "71": P("Rapla", "Rapla", 33733, 2980),
    "74": P("Saare", "Kuressaare", 31521, 2922),
    "79": P("Tartu", "Tartu", 164825, 2993),
    "81": P("Valga", "Valga", 27034, 2044),
    "84": P("Viljandi", "Viljandi", 44598, 3422),
    "87": P("Võru", "Võru", 33191, 2305),
}

FACTS = {
    "37": dict(local="Harju maakond", dialect="Northern Estonian, the basis of standard Estonian", dish="Kiluvõileib (sprat sandwich on black bread)",
               drink="Vana Tallinn liqueur", festival="The Song and Dance Celebration at the Tallinn Song Festival Grounds",
               club="FC Flora and FCI Levadia (Tallinn)", river="Pirita River", wonder="Jägala Waterfall, Estonia's widest natural waterfall",
               historic="Harjumaa, an ancient Estonian county", landmark="Tallinn's Old Town walls and Toompea Castle",
               unesco="The Historic Centre (Old Town) of Tallinn", person="Kaja Kallas (prime minister, then the EU's foreign policy chief)",
               known="The capital: a medieval Old Town and a busy tech start-up scene", company="Skype (built by Estonian engineers in Tallinn) and Bolt",
               islands="Naissaar, Aegna and Prangli", song="The Song Festival Grounds (Lauluväljak), where the Singing Revolution's crowds gathered",
               tech="Skype and Bolt; NATO's cyber defence centre (CCDCOE)"),
    "39": dict(local="Hiiu maakond", dialect="The Hiiumaa island dialect", landmark="Kõpu Lighthouse (1531), one of the oldest working lighthouses in the world",
               historic="Dagö, its old Swedish and German name", known="Estonia's second-largest island: forests, lighthouses and quiet beaches",
               islands="Hiiumaa, Estonia's second-largest island, and Kassari"),
    "45": dict(local="Ida-Viru maakond", dialect="Mostly Russian-speaking; north-eastern coastal Estonian", river="Narva River (the border with Russia)",
               wonder="Valaste waterfall, Estonia's highest (about 30 m), on the limestone cliff (klint)", historic="Virumaa, an ancient Estonian county",
               landmark="Narva Castle (Hermann Castle), facing Russia's Ivangorod across the river, and Pühtitsa Convent in Kuremäe",
               person="Paul Keres (chess grandmaster, born in Narva)", known="Oil shale mining and power stations; Estonia's Russian-speaking north-east",
               company="Eesti Energia's oil shale power plants near Narva", city="Narva (the county seat is Jõhvi)", club="JK Narva Trans"),
    "50": dict(local="Jõgeva maakond", river="Pedja River", wonder="Endla Nature Reserve (bogs and springs)",
               landmark="Palamuse, the village of Oskar Luts's novel Kevade (Spring)", person="Oskar Luts (writer, born in Palamuse)",
               known="Estonia's 'cold pole' (−43.5 °C in 1940) and the Old Believers' onion villages on Lake Peipus",
               dish="Peipus onions and smoked fish"),
    "52": dict(local="Järva maakond", festival="The Opinion Festival (Arvamusfestival) in Paide", club="Paide Linnameeskond",
               river="The Pärnu River (it rises here)", historic="Järvamaa, an ancient Estonian county", landmark="Paide castle hill (Vallimägi) and its tower",
               person="Arvo Pärt (composer, born in Paide)", known="Paide is called the 'heart of Estonia', at its centre"),
    "56": dict(local="Lääne maakond", festival="The White Lady Days in Haapsalu", wonder="Matsalu National Park, a stop for huge flocks of migrating birds",
               historic="Läänemaa, part of the medieval Bishopric of Ösel–Wiek", landmark="Haapsalu Episcopal Castle and its White Lady legend",
               person="Cyrillus Kreek (composer)", known="Haapsalu's healing mud spas, and the old Swedish villages of the coast",
               islands="Vormsi, once a Swedish-speaking island"),
    "60": dict(local="Lääne-Viru maakond", high="Emumägi (166 m), the top of the Pandivere Upland", wonder="Lahemaa National Park (shared with Harju)",
               historic="Virumaa, an ancient Estonian county", landmark="Rakvere Castle and the giant Tarvas (aurochs) statue",
               unesco="The Struve Geodetic Arc (its Simuna and Võivere points)", known="Lahemaa's manors and coast, and the Pandivere Upland",
               company="Rakvere Lihakombinaat (meat products)", islands="Palmse, Sagadi and Vihula manors in Lahemaa"),
    "64": dict(local="Põlva maakond", dialect="Võro (South Estonian)", river="Ahja River", wonder="The Taevaskoja sandstone cliffs on the Ahja River",
               historic="Part of Setomaa, the Seto people's land", landmark="The Piusa sand caves", known="Sandstone valleys, lakes and old farm villages"),
    "68": dict(local="Pärnu maakond", festival="Weekend Festival Baltic and the Pärnu Music Festival", club="Pärnu JK Vaprus", river="Pärnu River",
               wonder="Soomaa National Park, known for its flooded 'fifth season'", person="Lydia Koidula (poet, born in Vändra)",
               known="Pärnu, Estonia's summer capital: beaches and spa resorts", landmark="Pärnu's beach and the Tallinn Gate",
               islands="Kihnu, whose culture is on UNESCO's intangible heritage list", song="Lydia Koidula's poems became the first Song Festival's songs"),
    "71": dict(local="Rapla maakond", landmark="Rapla's twin-spired church", known="Farmland, quarries and old manor houses"),
    "74": dict(local="Saare maakond", drink="Saaremaa beer and Saaremaa vodka", festival="Saaremaa Opera Days in Kuressaare",
               wonder="The Kaali meteorite crater", historic="Ösel, once the heart of the Bishopric of Ösel–Wiek",
               landmark="Kuressaare Episcopal Castle, the best-preserved medieval castle in the Baltics", person="Ott Tänak (World Rally Champion, born on Saaremaa)",
               known="Windmills, juniper and dolomite on Estonia's biggest island", islands="Saaremaa, Estonia's largest island, and Muhu"),
    "79": dict(local="Tartu maakond", drink="A. Le Coq beer, brewed in Tartu", club="Tartu JK Tammeka", river="Emajõgi",
               historic="Tartumaa; Tartu (Dorpat) was a Hanseatic town", landmark="The Tartu Cathedral ruins on Toome Hill",
               unesco="The Struve Geodetic Arc, which starts at Tartu Observatory", person="Kerli (singer, born in Elva)",
               known="The University of Tartu (1632) and Estonia's student life; European Capital of Culture in 2024",
               company="A. Le Coq brewery", song="The first Estonian Song Festival was held in Tartu in 1869"),
    "81": dict(local="Valga maakond", wonder="The Otepää hills and lakes", festival="The Tartu Ski Marathon, which starts in Otepää",
               known="Valga, a town shared with Latvia's Valka, and Otepää, Estonia's winter capital"),
    "84": dict(local="Viljandi maakond", festival="The Viljandi Folk Music Festival", historic="Sakala, an ancient Estonian county",
               landmark="The Order castle ruins in Viljandi and their suspension bridge", wonder="Soomaa National Park (shared with Pärnu)",
               known="Folk music and the Estonian Traditional Music Centre"),
    "87": dict(local="Võru maakond", dialect="Võro (South Estonian), a language of its own", high="Suur Munamägi (318 m), the highest point in the Baltic states",
               historic="Setomaa, the Seto people's land", festival="Seto Kingdom Day", wonder="Haanja Nature Park",
               landmark="The observation tower on Suur Munamägi", unesco="The smoke sauna tradition of Võromaa (UNESCO intangible heritage)",
               person="Erki Nool (Olympic decathlon champion, born in Võru)", known="Smoke saunas, hills and lakes, and the Võro language"),
}
