"""Greece's 13 regions (periféries) and Mount Athos (Greece_plan.md): the config for tools/build_country.py and the
Learning card facts. Card fact fields: see tools/at_facts.py; Greece's own three: myth (an ancient site or myth), isles (an
island group), food (olive oil, feta or wine). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/gr/wiki/); facts not found are left out.
Shapes: Natural Earth's 13 regions (the 2011 Kallikratis map) and Mount Athos, current. Mount Athos, a self-governing
monastic state under Greek sovereignty, is a 14th part: small enough to get the map's automatic circle.
Populations: Hellenic Statistical Authority (ELSTAT), 1 January 2025, via Eurostat (NUTS 2 = the regions); Mount Athos is
the 2021 census figure (1,746), taken out of Central Macedonia (whose NUTS figure includes it). They add up to the
national total, 10,372,335. Areas: the region articles. No games 5 and 6: the regions have no official flags.
"""

A3, A2 = "GRC", "GR"
WINDOW = (17.0, 33.5, 31.0, 43.0)     # Greece, its seas and its neighbours, with room for a tall phone screen
DETAIL = (19.3, 34.7, 29.7, 41.8)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "ELSTAT, 1 January 2025 (via Eurostat); Mount Athos: 2021 census", "2025", 10372335
FLAGS = "no-flags"
CAP_LL = {"Karyes": [24.243, 40.255], "Ermoupoli": [24.941, 37.444], "Mytilene": [26.555, 39.107], "Komotini": [25.406, 41.118],
          "Lamia": [22.434, 38.900], "Tripoli": [22.373, 37.510], "Corfu": [19.920, 39.624],
          "Kozani": [21.786, 40.301], "Patras": [21.735, 38.246], "Heraklion": [25.134, 35.339]}

K = "Region"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "A1": P("Attica", "Athens", 3764272, 3808, "Attiki", "Attikí", capAlt=["Athina", "Athína"]),
    "A": P("Eastern Macedonia and Thrace", "Komotini", 565195, 14158, "East Macedonia and Thrace", "Anatoliki Makedonia kai Thraki", "Thrace",
           capAlt=["Komotiní"]),
    "B": P("Central Macedonia", "Thessaloniki", 1770654, 18811, "Kentriki Makedonia", "Centre Macedonia", "Macedonia", capAlt=["Salonica", "Thessaloníki"],
           notTypo=["Western Macedonia"]),
    "C": P("Western Macedonia", "Kozani", 243575, 9451, "West Macedonia", "Dytiki Makedonia", notTypo=["Central Macedonia"]),
    "D": P("Epirus", "Ioannina", 324061, 9203, "Ipeiros", "Ípeiros", capAlt=["Ioánnina"]),
    "E": P("Thessaly", "Larissa", 676040, 14037, "Thessalia", "Thessalía", capAlt=["Larisa"]),
    "F": P("Ionian Islands", "Corfu", 198421, 2307, "Ionioi Nisoi", "Iónia Nisiá", "Ionia Nisia", capAlt=["Kerkyra", "Kérkyra"]),
    "G": P("Western Greece", "Patras", 635954, 11350, "West Greece", "Dytiki Ellada", capAlt=["Patra", "Pátra"]),
    "H": P("Central Greece", "Lamia", 507168, 15549, "Sterea Ellada", "Stereá Elláda", capAlt=["Lamía"]),
    "J": P("Peloponnese", "Tripoli", 529165, 15490, "Peloponnisos", "Pelopónnisos", "Peloponnesus", capAlt=["Trípoli", "Tripolis"]),
    "K": P("North Aegean", "Mytilene", 207927, 3836, "Voreio Aigaio", "Vóreio Aigaío", "Northern Aegean", capAlt=["Mytilini", "Mytilíni"],
           notTypo=["South Aegean"]),
    "L": P("South Aegean", "Ermoupoli", 327036, 5286, "Notio Aigaio", "Nótio Aigaío", "Southern Aegean", capAlt=["Ermoupolis", "Syros"],
           notTypo=["North Aegean"]),
    "M": P("Crete", "Heraklion", 621121, 8336, "Kriti", "Kríti", capAlt=["Iraklio", "Irakleio", "Iráklio"]),
    "69": P("Mount Athos", "Karyes", 1746, 336, "Athos", "Agion Oros", "Ayion Oros", "Holy Mountain", capAlt=["Karyés"],
            kind="Autonomous monastic state"),
}

FACTS = {
    "A1": dict(local="Attikí (Αττική)", dish="Souvlaki and gyros", drink="Ouzo", club="Panathinaikos, AEK Athens and Olympiacos (Piraeus)",
               festival="The Athens Epidaurus Festival", landmark="The Acropolis and the Parthenon", unesco="The Acropolis, and Daphni Monastery",
               person="Socrates and Pericles (ancient Athenians)", known="Athens, the cradle of democracy, and Piraeus, Europe's busiest passenger port",
               company="Piraeus's shipping lines and Greece's banks", myth="Athena's contest with Poseidon for the city; Cape Sounion's Temple of Poseidon",
               isles="The Saronic Islands (Aegina, Hydra, Poros, Spetses)", food="Attica's retsina, made with pine resin"),
    "A": dict(local="Anatolikí Makedonía kai Thráki", dialect="Turkish, Pomak and Greek in Western Thrace", river="Evros, the border with Turkey",
              unesco="Philippi, the Roman city where St Paul preached", known="Thrace's Muslim minority, Kavala's old town and Thasos island",
              myth="Philippi, where Brutus and Cassius were defeated (42 BC)", isles="Thasos and Samothrace (the Winged Victory was found there)",
              food="Thasos olive oil and honey"),
    "B": dict(local="Kentrikí Makedonía", dish="Bougatsa (cream pie) in Thessaloniki", club="PAOK and Aris Thessaloniki", festival="Thessaloniki International Film Festival",
              high="Mount Olympus (2,918 m), Greece's highest point and home of the gods", landmark="The White Tower of Thessaloniki",
              unesco="Vergina (the tombs of the Macedonian kings) and Thessaloniki's Byzantine churches",
              person="Aristotle (philosopher, born in Stagira) and Alexander the Great (born in Pella)",
              known="Thessaloniki, Greece's second city, and the beaches of Chalkidiki", myth="Mount Olympus, home of Zeus and the twelve gods",
              isles="Chalkidiki's three peninsulas", food="Naoussa's Xinomavro red wine"),
    "C": dict(local="Dytikí Makedonía", wonder="The Prespa lakes", known="Lignite power stations, Kastoria's fur trade and Lake Kastoria",
              landmark="Kastoria's Byzantine churches", food="Amyntaio's wine and Kozani's saffron (krokos)"),
    "D": dict(local="Ípeiros", dish="Pites (pies), and Metsovone cheese", wonder="The Vikos Gorge, one of the world's deepest, and the Zagori villages",
              unesco="Zagori's cultural landscape", known="Mountains, stone villages and Ioannina's lake", myth="Dodona, the oldest oracle of Zeus",
              food="Feta from Epirus's sheep and goats"),
    "E": dict(local="Thessalía", wonder="The Meteora monasteries on their rock pillars", unesco="Meteora", landmark="Meteora",
              known="Meteora, the Thessalian plain and the Pelion mountain villages", myth="Mount Pelion, home of the centaurs; Jason sailed from Iolcos (Volos)",
              isles="The Sporades (Skiathos, Skopelos, Alonissos)", food="Tsipouro, a grape spirit, from Volos and Tyrnavos"),
    "F": dict(local="Iónia Nisiá", dish="Pastitsada (Corfu's spiced meat and pasta)", landmark="Navagio (Shipwreck) Beach on Zakynthos",
              unesco="The Old Town of Corfu", known="Corfu, Zakynthos's turtles and the islands the Venetians ruled (never Ottoman)",
              myth="Ithaca, home of Odysseus", isles="Corfu, Paxos, Lefkada, Ithaca, Kefalonia and Zakynthos", food="Kefalonia's Robola wine"),
    "G": dict(local="Dytikí Elláda", festival="The Patras Carnival, Greece's largest", landmark="The Rio–Antirrio Bridge",
              unesco="Olympia, birthplace of the Olympic Games", known="Patras, Olympia and the Missolonghi lagoon",
              myth="Olympia, where the Games were held for Zeus from 776 BC", food="Mavrodaphne sweet wine and Zante currants"),
    "H": dict(local="Stereá Elláda", wonder="Euboea, Greece's second-largest island", unesco="Delphi and Hosios Loukas Monastery",
              known="Delphi, Thermopylae and Euboea", myth="Delphi, the oracle of Apollo and 'the navel of the world'",
              historic="Thermopylae, where Leonidas's 300 Spartans fought the Persians (480 BC)", isles="Euboea and Skyros",
              food="Amfissa's olives"),
    "J": dict(local="Pelopónnisos", landmark="The Corinth Canal and Nafplio's Palamidi fortress", unesco="Mycenae, Epidaurus, Mystras and the Temple of Bassae",
              historic="Sparta, and Nafplio, Greece's first capital (1829–34)", known="Ancient sites, Mani's tower villages and Kalamata olives",
              myth="Mycenae, the city of Agamemnon", food="Kalamata olives and Nemea wine"),
    "K": dict(local="Vóreio Aigaío", unesco="Pythagoreion and the Heraion of Samos, and Chios's Nea Moni", person="Pythagoras (mathematician, born on Samos)",
              known="Lesbos, Chios's mastic and Samos's wine", myth="Sappho, the poet of Lesbos", isles="Lesbos, Chios, Samos, Ikaria and Lemnos",
              food="Chios mastic, Samos muscat wine and Lesbos ouzo (Plomari)"),
    "L": dict(local="Nótio Aigaío", landmark="Santorini's white villages over the caldera", unesco="Delos, Rhodes's medieval town and Patmos",
              known="The Cyclades (Santorini, Mykonos, Naxos) and the Dodecanese (Rhodes, Kos)", myth="Delos, birthplace of Apollo and Artemis",
              isles="The Cyclades and the Dodecanese", food="Santorini's Assyrtiko wine"),
    "M": dict(local="Kríti (Κρήτη)", dish="Dakos (barley rusk with tomato and cheese)", drink="Tsikoudia (raki)", wonder="The Samaria Gorge",
              landmark="The Palace of Knossos", known="Greece's largest island: Minoan palaces, beaches and its own dialect and music",
              person="Nikos Kazantzakis (writer of Zorba the Greek, born in Heraklion) and El Greco", myth="The Minotaur in the labyrinth of Knossos; Zeus born in a Cretan cave",
              isles="Crete, Gavdos (Europe's southernmost point) and Spinalonga", food="Cretan olive oil, among the world's most prized"),
    "69": dict(local="Ágion Óros (Άγιον Όρος), the Holy Mountain", unesco="Mount Athos", landmark="Its 20 monasteries, such as Great Lavra (963)",
               known="A self-governing monastic republic of Orthodox monks since the 10th century; women are not allowed in",
               historic="Governed by the Holy Community of its 20 monasteries, under Greek sovereignty", myth="Athos, the giant who threw the mountain at Poseidon",
               food="The monks' own wine and olive oil"),
}
