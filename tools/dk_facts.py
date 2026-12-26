"""Denmark's 5 regions (regioner) (Denmark_plan.md): the config for tools/build_country.py and the Learning card facts.
Card fact fields: see tools/at_facts.py; Denmark's own three: islands (islands it includes), viking (a Viking heritage
site), design (a famous Danish design or brand from there). Written from general knowledge and the downloaded Wikipedia
articles (tools/downloads/dk/wiki/); facts not found are left out.
Populations: Statistics Denmark, 1 January 2026 (table FOLK1A, its open API); the regions add up to the national total,
6,025,603. Areas: the region articles. The Faroe Islands and Greenland are left off (not regions). Bornholm (part of the
Capital Region) is moved into a framed inset in the Kattegat, as it sits far east for a tall phone screen.
No games 5 and 6: the regions have logos, not flags or arms.
"""

A3, A2 = "DNK", "DK"
WINDOW = (5.5, 53.5, 15.5, 58.5)      # Denmark and its neighbours, with room for a tall phone screen
WIDE = (-25.5, 52.6, 33.0, 72.0)      # (Norway and Iceland, for its timeline: tools/timelines/dk.py)
DETAIL = (8.0, 54.5, 15.3, 57.8)      # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Statistics Denmark, 1 January 2026 (FOLK1A)", "2026", 6025603
FLAGS = "no-flags"                    # (the downloaded "flags" are the regions' logos: none shown)
INSETS = [dict(codes=["84"], box=(14.66, 54.92, 15.2, 55.32), to=(11.56, 57.02), part_box=True, pad=0.05)]  # (between Læsø and Anholt, clear of both, 2026-12-22)
CAP_LL = {"Hillerød": [12.300, 55.928], "Sorø": [11.561, 55.432], "Viborg": [9.402, 56.453], "Vejle": [9.533, 55.709]}

R = "Region"
PARTS = {
    "81": dict(name="North Denmark Region", names=["North Jutland", "North Jutland Region", "Nordjylland", "Region Nordjylland"], capital="Aalborg",
               capAlt=["Ålborg"], pop=593114, area=7933, kind=R),
    "82": dict(name="Central Denmark Region", names=["Central Jutland", "Midtjylland", "Region Midtjylland", "Mid Jutland"], capital="Viborg",
               pop=1383261, area=13053, kind=R),
    "83": dict(name="Region of Southern Denmark", names=["Southern Denmark", "Syddanmark", "Region Syddanmark", "South Denmark"], capital="Vejle",
               pop=1243914, area=12191, kind=R),
    "84": dict(name="Capital Region of Denmark", names=["Capital Region", "Hovedstaden", "Region Hovedstaden"], capital="Hillerød", capAlt=["Hillerod"],
               pop=1947212, area=2568, kind=R),
    "85": dict(name="Region Zealand", names=["Zealand", "Sjælland", "Sjaelland", "Region Sjælland"], capital="Sorø", capAlt=["Soro"], pop=858102, area=7223, kind=R),
}

FACTS = {
    "81": dict(local="Region Nordjylland", drink="Aalborg Akvavit", festival="The Aalborg Carnival", club="AaB (Aalborg Boldspilklub)",
               wonder="Råbjerg Mile, a dune that wanders across the land", landmark="Grenen at Skagen, where two seas meet",
               person="Anna Ancher (painter, born in Skagen)", known="Skagen's light and its painters, and the Limfjord",
               islands="Læsø, and Vendsyssel-Thy north of the Limfjord", viking="Lindholm Høje's Viking graves and the Fyrkat ring fortress"),
    "82": dict(local="Region Midtjylland", club="AGF Aarhus and FC Midtjylland", river="Gudenå, Denmark's longest river",
               high="Møllehøj (171 m), Denmark's highest natural point", landmark="ARoS art museum and its rainbow walkway in Aarhus",
               known="Aarhus, Denmark's second city, and the lakes round Silkeborg", company="Vestas (wind turbines, Aarhus)",
               city="Aarhus (the regional seat is Viborg)", design="Bang & Olufsen (Struer)"),
    "83": dict(local="Region Syddanmark", club="OB (Odense Boldklub)", landmark="Egeskov Castle on Funen",
               unesco="The Jelling mounds, runic stones and church; Christiansfeld; the Wadden Sea", person="Hans Christian Andersen (writer, born in Odense)",
               known="Funen, 'the garden of Denmark', LEGOLAND and the Wadden Sea", company="LEGO (Billund) and Danfoss",
               city="Odense (the regional seat is Vejle)", islands="Funen, Als, Ærø and Rømø",
               viking="Jelling: Harald Bluetooth's runestone, 'Denmark's birth certificate'", design="LEGO bricks (Billund)"),
    "84": dict(local="Region Hovedstaden", dish="Smørrebrød (open sandwiches)", drink="Carlsberg beer", festival="The Copenhagen Jazz Festival",
               club="FC Copenhagen and Brøndby IF", landmark="Tivoli Gardens, and Kronborg Castle (Hamlet's Elsinore)", unesco="Kronborg Castle",
               person="Søren Kierkegaard (philosopher, born in Copenhagen)", known="Copenhagen: the capital, Nyhavn's harbour and its cyclists",
               company="Carlsberg, Novo Nordisk and Maersk", city="Copenhagen (the regional seat is Hillerød)",
               islands="North Zealand, Amager and Bornholm (far out in the Baltic)",
               design="Arne Jacobsen's Egg chair, Georg Jensen silver and Royal Copenhagen porcelain"),
    "85": dict(local="Region Sjælland", festival="The Roskilde Festival", wonder="Møns Klint, white chalk cliffs above the Baltic",
               landmark="Roskilde Cathedral, where Denmark's kings and queens are buried", unesco="Roskilde Cathedral and Stevns Klint",
               known="Roskilde's festival and cathedral, and Møn's cliffs", city="Roskilde (the regional seat is Sorø)",
               islands="Most of Zealand, Lolland, Falster and Møn", viking="The Viking Ship Museum in Roskilde"),
}
