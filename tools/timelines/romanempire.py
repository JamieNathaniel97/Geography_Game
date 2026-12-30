"""The Roman Empire, 27 BC–AD 476 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's Roman Empire, its Gallic and Palmyrene empires (265), and the Western and Eastern empires from 395.
Cliopatria leaves out Britain and Gaul in 275, when Aurelian had them back (274): they are added here. In 451 the west is its shape
of 455 (that of 451 has strips of land along the Rhine).

Facts: English Wikipedia, in my own words: "Roman Empire" (Augustus 27 BC; about 5 million km2 under Trajan; 55–60 million people
by the traditional estimate, some modern ones higher; citizenship 212; Constantinople 330; 476), "Augustus" (Teutoburg, three
legions), "Roman conquest of Britain" (43), "Trajan" (Dacia, Armenia, Mesopotamia), "Hadrian's Wall" (begun 122), "Crisis of the
Third Century" (Valerian captured 260; three states by 268; reunited by late 274), "Fall of the Western Roman Empire" (Adrianople,
the division of 395, Carthage 439, Odoacer), "Sack of Rome (410)" (24 August; the first time in almost 800 years).
"""
import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Roman Empire, 27 BC–AD 476"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["rome"]
MIN, MAX = -27, 476
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "rome": {"n": "Roman Empire", "short": "Roman Empire", "col": colour(1254), "years": "27 BC–AD 395 (then two halves)", "cap": "Rome",
             "note": "Augustus became the first emperor in 27 BC, but Rome had conquered much of the Mediterranean before that, as a "
                     "republic."},
    "west": {"n": "Western Roman Empire", "short": "Western Empire", "col": colour(1254), "years": "395–476",
             "cap": "Milan, then Ravenna (from 402)", "note": "The western half after 395. Its last emperor in Italy was deposed in 476."},
    "east": {"n": "Eastern Roman Empire", "short": "Eastern Empire", "col": "#3e6fb0", "years": "395–1453", "cap": "Constantinople",
             "note": "The eastern half after 395, later called the Byzantine Empire. It lasted until 1453."},
    "gaul": {"n": "Gallic Empire", "short": "Gallic Empire", "col": "#c0623a", "years": "260–274",
             "note": "Gaul, Britain and, for a time, Hispania broke away under their own emperors in 260."},
    "palmyra": {"n": "Palmyrene Empire", "short": "Palmyra", "col": "#c9a227", "years": "about 267–272", "cap": "Palmyra",
                "note": "The rich trading city of Palmyra ruled the Roman east for a few years, under Queen Zenobia from about 267."},
}


# (Malta, near Sicily's coast, went with the west in 395: "History of Malta")
ISLES = {"sets": "malta", "own": {"malta": [(-30, 395, "rome"), (395, 476, "west")]}}


def pieces():
    r = lambda y: {"rome": states((1254, y))}
    two = lambda y: {"west": states((1540, y)), "east": states((362, y))}
    return cells([
        (-27, r(-27)), (9.7, r(10)), (43.5, r(45)), (70.6, r(70)), (117, r(117)), (122, r(130)), (212, r(212)),
        (268, {"rome": states((1254, 265)), "gaul": states((462, 265)), "palmyra": states((1039, 265))}),
        (274, {"rome": states((1254, 275), (462, 265))}), (330.4, r(330)), (378.6, r(379)), (395, two(395)), (410.6, two(412)), (439.8, two(441)), (451.5, two(455)),
        (476, {"east": states((362, 480))}),
    ], HOLDERS, tol=0.04)


V = tlkit.view
V_ALL = V(-10, 24, 44, 56)
V_EU = V(-9, 35, 28, 57)
V_EAST = V(12, 24, 48, 48)
ROME, CONST = (12.5, 41.9), (28.95, 41.01)
STOPS = [
    stop(-26.5, "Rome already rules most of the Mediterranean. In 27 BC the Senate gives Octavian the title Augustus: he is the first "
                "emperor.", V_ALL, [("capital", *ROME, "Rome")]),
    stop(9.7, "German tribes led by Arminius destroy three Roman legions in the Teutoburg Forest (AD 9). Rome gives up conquering "
              "Germany beyond the Rhine.", V_EU, [battle("Battle of the Teutoburg Forest", "Teutoburg")]),
    stop(43.5, "Emperor Claudius invades Britain in AD 43.", V_EU, [("battle", 0.9, 51.89, "Colchester")]),
    stop(70.6, "Judaea has rebelled. In AD 70 a Roman army takes Jerusalem and destroys the Jewish Temple.", V_EAST,
         [battle("Siege of Jerusalem", "Jerusalem")]),
    stop(117, "The empire at its largest under Trajan, conqueror of Dacia, Armenia and Mesopotamia: about 5 million km².", V_ALL,
         [("capital", *ROME, "Rome")]),
    stop(122, "Hadrian gives up Mesopotamia and secures the borders. In Britain he has a wall built from coast to coast, begun in 122.",
         V_ALL, [("wall", -2.3, 55.02, "Hadrian's Wall")]),
    stop(212, "Emperor Caracalla makes all freeborn people of the empire Roman citizens (212).", V_ALL, [("capital", *ROME, "Rome")]),
    stop(268, "War, plague and rival emperors: by 268 the empire has split in three, with a Gallic Empire in the west and Palmyra "
              "ruling the east.", V_ALL, [("city", 38.27, 34.55, "Palmyra"), ("capital", *ROME, "Rome")]),
    stop(274, "Emperor Aurelian defeats both, and by late 274 the empire is one again.", V_ALL, [("capital", *ROME, "Rome")]),
    stop(330.4, "Constantine, the first Christian emperor, moves the capital to Byzantium in 330. It becomes Constantinople.", V_ALL,
         [("capital", *CONST, "Constantinople")]),
    stop(378.6, "Goths fleeing the Huns were let into the empire, and mistreated. They rebel, and kill Emperor Valens at "
                "Adrianople (378).", V_EAST, [battle("Battle of Adrianople", "Adrianople")]),
    stop(395, "Theodosius I dies in 395. His two sons divide the empire into west and east, this time for good.", V_ALL,
         [("capital", *CONST, "Constantinople"), ("capital", 9.19, 45.46, "Milan")]),
    stop(410.6, "Rome leaves Britain to defend itself. In August 410 Alaric's Visigoths sack Rome, its first fall to an enemy in "
                "almost 800 years.", V_EU, [("battle", *ROME, "Rome")]),
    stop(439.8, "The Vandals take Carthage (439), and with it the grain and taxes of North Africa.", V_ALL,
         [("battle", 10.33, 36.85, "Carthage")]),
    stop(451.5, "Romans and Visigoths together stop Attila the Hun in Gaul (451), but the west controls less land every year.", V_EU,
         [battle("Battle of the Catalaunian Plains", "Catalaunian Plains")]),
    stop(476, "In 476 the general Odoacer deposes the young Romulus Augustulus, the last western emperor in Italy. The east lives on "
                "until 1453.", V_ALL, [("capital", *CONST, "Constantinople"), ("city", 12.2, 44.42, "Ravenna")]),
]
