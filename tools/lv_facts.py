"""Latvia's 5 planning regions (plānošanas reģioni) (Latvia_plan.md): the config for tools/build_country.py and the Learning
card facts. Card fact fields: see tools/at_facts.py; Latvia's own three: land (historic land), amber (amber or coast),
dainas (folk song). Written from general knowledge and the downloaded Wikipedia articles; facts not found are left out.

Shapes: Natural Earth has Latvia's 119 municipalities from before 2021, so the regions are dissolved from geoBoundaries'
43 municipalities of 2021 (CC BY 4.0, Geoportal of Latvia) with the current membership (the region articles, 2025: Tukums
moved to Kurzeme, and Limbaži, Ogre and Saulkrasti to Vidzeme; Varakļāni joined Madona in July 2025, in Vidzeme).
Populations: 1 January 2026, the Central Statistical Bureau's figures per municipality (via Wikidata: the bureau's site
didn't answer), added up by region; they add up to the national total, 1,845,096. Areas: the region articles.
The regions have no capitals: the capitals games use each one's main city (the card says so). No flags.
"""

A3, A2 = "LVA", "LV"
WINDOW = (18.8, 54.6, 30.4, 59.2)     # Latvia and its neighbours, with room for a tall phone screen
DETAIL = (20.9, 55.6, 28.3, 58.1)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Central Statistical Bureau of Latvia, 1 January 2026 (by municipality, via Wikidata)", "2026", 1845096
CAP_LL = {"Liepāja": [21.011, 56.511], "Valmiera": [25.426, 57.538]}
SHAPES = dict(file="geoboundaries/LVA_ADM1.geojson", name="shapeName", groups={
    "R": ["Rīga", "Jūrmalas", "Ādažu novads", "Ķekavas novads", "Mārupes novads", "Olaines novads", "Ropažu novads", "Salaspils novads", "Siguldas novads"],
    "K": ["Liepājas", "Ventspils", "Dienvidkurzemes novads", "Kuldīgas novads", "Saldus novads", "Talsu novads", "Ventspils novads", "Tukuma novads"],
    "V": ["Alūksnes novads", "Cēsu novads", "Gulbenes novads", "Limbažu novads", "Madonas novads", "Varakļānu novads", "Ogres novads", "Saulkrastu novads",
          "Smiltenes novads", "Valkas novads", "Valmieras novads"],
    "L": ["Daugavpils", "Rēzeknes", "Augšdaugavas novads", "Balvu novads", "Krāslavas novads", "Ludzas novads", "Līvānu novads", "Preiļu novads", "Rēzeknes novads"],
    "Z": ["Jelgavas", "Jelgavas novads", "Aizkraukles novads", "Bauskas novads", "Dobeles novads", "Jēkabpils novads"]})

K = "Planning region"
NOTE = "the region's main city (planning regions have no capital)"
PARTS = {
    "R": dict(name="Riga", names=["Rīga", "Riga Region", "Riga Planning Region", "Rīgas plānošanas reģions"], capital="Riga", capAlt=["Rīga"], capNote=NOTE,
              pop=847841, area=3158, kind=K),
    "K": dict(name="Kurzeme", names=["Courland", "Kurzeme Region", "Kurzeme Planning Region"], capital="Liepāja", capNote=NOTE, pop=271669, area=16046, kind=K),
    "V": dict(name="Vidzeme", names=["Vidzeme Region", "Vidzeme Planning Region"], capital="Valmiera", capNote=NOTE, pop=271223, area=19770, kind=K),
    "L": dict(name="Latgale", names=["Latgalia", "Latgale Region", "Latgale Planning Region"], capital="Daugavpils", capNote=NOTE, pop=235172, area=14549, kind=K),
    "Z": dict(name="Zemgale", names=["Semigallia", "Zemgale Region", "Zemgale Planning Region"], capital="Jelgava", capNote=NOTE, pop=219191, area=10742, kind=K),
}

FACTS = {
    "R": dict(local="Rīgas plānošanas reģions", dish="Rye bread, and grey peas with bacon", drink="Riga Black Balsam", club="Riga FC and RFS",
              festival="The Latvian Song and Dance Festival in Riga's Mežaparks", river="Daugava", wonder="Gauja National Park, around Sigulda",
              landmark="Riga's Art Nouveau streets and the House of the Blackheads", unesco="The Historic Centre of Riga",
              person="Mikhail Baryshnikov (dancer, born in Riga)", known="The capital's Art Nouveau, and the beaches of Jūrmala",
              company="airBaltic and Latvijas Balzams", land="Vidzeme (Riga is its old capital)", amber="Jūrmala's 33 km of sandy beach",
              dainas="Krišjānis Barons's Cabinet of Folksongs (Dainu skapis), in Riga, on UNESCO's Memory of the World register"),
    "K": dict(local="Kurzemes plānošanas reģions", dialect="Livonian, a Finnic language, on the Livonian Coast", club="FK Liepāja",
              wonder="The Venta Rapid at Kuldīga, Europe's widest waterfall", historic="The Duchy of Courland (1561–1795), which had colonies on Tobago and in the Gambia",
              unesco="Kuldīga Old Town in the Venta valley", known="The Baltic coast, Liepāja's music and the ports of Ventspils and Liepāja",
              land="Kurzeme (Courland)", amber="Amber washed up on the beaches of Liepāja and Cape Kolka"),
    "V": dict(local="Vidzemes plānošanas reģions", high="Gaiziņkalns (312 m), Latvia's highest point", river="Gauja", landmark="Cēsis Castle",
              known="Hills, lakes and castles: Cēsis, Valmiera and the Vidzeme Upland", land="Vidzeme", amber="Vidzeme's rocky seaside, north of Riga"),
    "L": dict(local="Latgales plānošanas reģions", dialect="Latgalian, a recognised regional language", festival="The pilgrimage to Aglona on 15 August",
              river="Daugava", wonder="The Latgale lakeland ('the land of blue lakes'): Rāzna and Lubāns", historic="Inflanty (Polish Livonia), until 1772",
              landmark="Aglona Basilica, Latvia's main Catholic pilgrimage site", person="Mark Rothko (painter, born in Daugavpils)",
              known="Lakes, Catholic churches and Latgalian pottery", land="Latgale"),
    "Z": dict(local="Zemgales plānošanas reģions", festival="The Jelgava Ice Sculpture Festival", river="Lielupe",
              historic="Semigallia; Jelgava (Mitau) was the Duchy of Courland's capital", landmark="Rundāle Palace (by Rastrelli) and Bauska Castle",
              known="Latvia's breadbasket: flat, fertile farmland", land="Zemgale (Semigallia)"),
}
