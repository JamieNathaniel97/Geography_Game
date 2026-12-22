"""How the Philippines' regions formed (Timelines.md priority 2, the "A" half of "C + A": "regions created up to BARMM
2019"), on the Philippines' own map in Learning mode, 1972–2025, with the map's provinces moving between regions.

The regions were made in 1972 from whole provinces, and since then provinces have moved between them: the Cordillera was
made from provinces of Ilocos and Cagayan Valley, Aurora moved from Southern Tagalog to Central Luzon, the Negros
provinces came together twice, and Mindanao's regions were regrouped four times. So this timeline works province by
province (SUBS): each of the map's 87 provinces (geoBoundaries' ADM2, from which the map's 18 regions are made, with
Metro Manila's four districts as one) is in a region each year, and a border is drawn wherever two neighbouring
provinces were in different regions. A region of today lights up when any of its provinces moves, and its card says
where its provinces were. Provinces made later (Aurora 1979, Biliran and Guimaras 1992, Sarangani 1992, Kalinga and
Apayao 1995, Compostela Valley 1998, Zamboanga Sibugay 2001, Dinagat 2006, Davao Occidental 2013) are drawn as their land
was then: in the region of the province they came from. Cities that moved on their own (Marawi, Iligan) aren't shown;
Cotabato City and Isabela City, which the map has as units of their own, are.

Sources, read 2026-12-22 (Wikipedia in tools/downloads/ph/wiki/en/, the laws from the Lawphil Project): "Regions of the
Philippines" (its timeline: the 11 regions of Presidential Decree No. 1, 24 September 1972; Pangasinan, 22 June 1973;
Region XII, 7 July 1975; Metro Manila, 7 November 1975, a region from 23 January 1976; the Cordillera, 15 July 1987;
the ARMM, 1 August 1989; Caraga, 23 February 1995; the ARMM's growth in 2001; Calabarzon and Mimaropa and Aurora, 17 May
2002; Palawan, 23 May and 19 August 2005; the Negros Island Region, 29 May 2015 to 7 August 2017 and from 11 June 2024;
Bangsamoro, 25 January 2019; Sulu, 9 September 2024 and 30 July 2025); Executive Order No. 429 (12 October 1990: the
four Mindanao regions and the ARMM of the 1989 plebiscite, province by province); Republic Act No. 7901 (23 February
1995: Caraga, and Sultan Kudarat to Region XI); Republic Act No. 8744 (18 December 1998: Sultan Kudarat back to Region
XII "in accordance with Executive Order No. 429"); Executive Order No. 36 (19 September 2001: the four regions again,
with Basilan and Marawi in the ARMM); "Zamboanga Peninsula", "Soccsksargen", "Northern Mindanao", "Davao Region",
"Caraga", "Sultan Kudarat", "South Cotabato", "Sulu", "Bangsamoro" and "Negros Island Region". Where the regions'
articles disagree with the laws over 1990–2001 (see the review's Decisions), the laws are followed.
"""
import pathlib

import tlkit

TITLE = "How the Philippines' regions formed"
KIND = "parts"
MAP = "ph"
GROUP = "country"
SUBJECTS = ["PHL"]
MIN, MAX = 1972, 2025
WHO = "the Philippines"
TWO_LINE = True
CREDIT = ("Dates: \"Regions of the Philippines\" (Wikipedia) and the laws (Executive Orders 429 and 36, Republic Acts "
          "7901 and 8744). Provinces: geoBoundaries (NAMRIA, PSA and OCHA; CC BY 3.0 IGO).")
NOTE = "Today's provinces, each in its region of that year; cities that moved on their own aren't shown."
PREV, NEXT = "Previous change", "Next change"
PARTS = {}

UNITS = {
    "I": "Region I (Ilocos)",
    "II": "Region II (Cagayan Valley)",
    "III": "Region III (Central Luzon)",
    "IV": "Region IV (Southern Tagalog)",
    "IVA": "Region IV-A (Calabarzon)",
    "IVB": "Region IV-B (Mimaropa)",
    "V": "Region V (Bicol)",
    "VI": "Region VI (Western Visayas)",
    "VII": "Region VII (Central Visayas)",
    "VIII": "Region VIII (Eastern Visayas)",
    "IX": "Region IX (Western Mindanao, the Zamboanga Peninsula from 2001)",
    "X": "Region X (Northern Mindanao)",
    "XI": "Region XI (Southern Mindanao, the Davao Region from 2001)",
    "XII": "Region XII (Central Mindanao, Soccsksargen from 2001)",
    "XIII": "Region XIII (Caraga)",
    "NCR": "Metro Manila, the National Capital Region",
    "CAR": "the Cordillera Administrative Region",
    "ARMM": "the Autonomous Region in Muslim Mindanao (ARMM)",
    "BARMM": "Bangsamoro (BARMM)",
    "NIR": "the Negros Island Region",
    "SULU": "no region (out of Bangsamoro by a Supreme Court ruling in September 2024, until July 2025)",
}
# the region each part of the map is today (no card note while all its provinces are in it)
SELF = {"PH-00": "NCR", "PH-15": "CAR", "PH-01": "I", "PH-02": "II", "PH-03": "III", "PH-40": "IVA", "PH-41": "IVB",
        "PH-05": "V", "PH-06": "VI", "PH-18": "NIR", "PH-07": "VII", "PH-08": "VIII", "PH-09": "IX", "PH-10": "X",
        "PH-11": "XI", "PH-12": "XII", "PH-13": "XIII", "PH-14": "BARMM"}


def _same(*names, part, ch):
    return {n: (part, n, ch) for n in names}


SUBS = {
    # ---- Luzon
    **_same("Metro Manila", part="PH-00", ch=[(1972, "IV"), (1976, "NCR")]),
    **_same("Abra", "Benguet", "Mountain Province", part="PH-15", ch=[(1972, "I"), (1987, "CAR")]),
    **_same("Apayao", "Ifugao", "Kalinga", part="PH-15", ch=[(1972, "II"), (1987, "CAR")]),
    **_same("Ilocos Norte", "Ilocos Sur", "La Union", part="PH-01", ch=[(1972, "I")]),
    **_same("Pangasinan", part="PH-01", ch=[(1972, "III"), (1973, "I")]),
    **_same("Batanes", "Cagayan", "Isabela", "Nueva Vizcaya", "Quirino", part="PH-02", ch=[(1972, "II")]),
    **_same("Bataan", "Bulacan", "Nueva Ecija", "Pampanga", "Tarlac", "Zambales", part="PH-03", ch=[(1972, "III")]),
    **_same("Aurora", part="PH-03", ch=[(1972, "IV"), (2002, "III")]),
    **_same("Batangas", "Cavite", "Laguna", "Quezon", "Rizal", part="PH-40", ch=[(1972, "IV"), (2002, "IVA")]),
    **_same("Marinduque", "Occidental Mindoro", "Oriental Mindoro", "Palawan", "Romblon", part="PH-41",
            ch=[(1972, "IV"), (2002, "IVB")]),
    **_same("Albay", "Camarines Norte", "Camarines Sur", "Catanduanes", "Masbate", "Sorsogon", part="PH-05", ch=[(1972, "V")]),
    # ---- the Visayas
    **_same("Aklan", "Antique", "Capiz", "Guimaras", "Iloilo", part="PH-06", ch=[(1972, "VI")]),
    **_same("Negros Occidental", part="PH-18", ch=[(1972, "VI"), (2015, "NIR"), (2017, "VI"), (2024, "NIR")]),
    **_same("Negros Oriental", part="PH-18", ch=[(1972, "VII"), (2015, "NIR"), (2017, "VII"), (2024, "NIR")]),
    **_same("Siquijor", part="PH-18", ch=[(1972, "VII"), (2024, "NIR")]),
    **_same("Bohol", "Cebu", part="PH-07", ch=[(1972, "VII")]),
    **_same("Biliran", "Eastern Samar", "Leyte", "Northern Samar", "Samar", "Southern Leyte", part="PH-08", ch=[(1972, "VIII")]),
    # ---- Mindanao
    **_same("Zamboanga del Norte", "Zamboanga del Sur", "Zamboanga Sibugay", "Isabela City", part="PH-09", ch=[(1972, "IX")]),
    **_same("Sulu", part="PH-09", ch=[(1972, "IX"), (1989, "ARMM"), (2019, "BARMM"), (2024, "SULU"), (2025, "IX")]),
    **_same("Bukidnon", "Camiguin", "Misamis Oriental", part="PH-10", ch=[(1972, "X")]),
    **_same("Misamis Occidental", part="PH-10", ch=[(1972, "X"), (1990, "IX"), (2001, "X")]),
    **_same("Lanao del Norte", part="PH-10", ch=[(1972, "X"), (1975, "XII"), (1990, "IX"), (2001, "X")]),
    **_same("Davao de Oro", "Davao del Norte", "Davao del Sur", "Davao Occidental", "Davao Oriental", part="PH-11",
            ch=[(1972, "XI")]),
    **_same("South Cotabato", "Sarangani", part="PH-12", ch=[(1972, "XI"), (1990, "XII")]),
    **_same("Cotabato", part="PH-12", ch=[(1972, "XI"), (1975, "XII")]),
    **_same("Sultan Kudarat", part="PH-12", ch=[(1972, "XI"), (1975, "XII"), (1995, "XI"), (1998, "XII")]),
    **_same("Agusan del Norte", "Agusan del Sur", "Surigao del Norte", "Dinagat Islands", part="PH-13",
            ch=[(1972, "X"), (1995, "XIII")]),
    **_same("Surigao del Sur", part="PH-13", ch=[(1972, "X"), (1990, "XI"), (1995, "XIII")]),
    **_same("Basilan", part="PH-14", ch=[(1972, "IX"), (2001, "ARMM"), (2019, "BARMM")]),
    **_same("Tawi-Tawi", part="PH-14", ch=[(1972, "IX"), (1989, "ARMM"), (2019, "BARMM")]),
    **_same("Lanao del Sur", part="PH-14", ch=[(1972, "X"), (1975, "XII"), (1989, "ARMM"), (2019, "BARMM")]),
    **_same("Maguindanao", part="PH-14", ch=[(1972, "XI"), (1975, "XII"), (1989, "ARMM"), (2019, "BARMM")]),
    **_same("Cotabato City", part="PH-14", ch=[(1972, "XI"), (1975, "XII"), (2019, "BARMM")]),
}

# geoBoundaries' names for the map's provinces, where they differ from the names above
NCR = ["NCR, City of Manila, First District", "NCR, Second District", "NCR, Third District", "NCR, Fourth District"]
RENAME = {"Compostela Valley": "Davao de Oro", "City of Isabela": "Isabela City", **{n: "Metro Manila" for n in NCR}}


def sub_shapes():
    import ph_facts
    groups = {f"PH-{k}": v for k, v in ph_facts.SHAPES["groups"].items()}
    path = pathlib.Path(tlkit.ROOT) / "tools" / "downloads" / "ph" / ph_facts.SHAPES["file"]
    cut = tlkit.cut_subparts("ph", path, ph_facts.SHAPES["name"], groups)
    out = {}
    for n, g in cut.items():
        k = RENAME.get(n, n)
        out[k] = tlkit.union(out[k], g) if k in out else g
    missing = sorted(set(SUBS) ^ set(out))
    if missing:
        raise SystemExit(f"ph: sub-parts and shapes differ: {missing}")
    return out


STOPS = [
    (1972, "Marcos's first decree under martial law groups the provinces into 11 regions"),
    (1973, "Pangasinan moves from Central Luzon to the Ilocos Region"),
    (1975, "Central Mindanao, Region XII, is formed; Metro Manila is created"),
    (1976, "Metro Manila becomes a region of its own"),
    (1987, "The Cordillera Administrative Region is formed from Ilocos and Cagayan Valley"),
    (1989, "Four provinces vote to form the Autonomous Region in Muslim Mindanao"),
    (1990, "Mindanao's other regions are regrouped around the autonomous region"),
    (1995, "Caraga, Region XIII, is formed; Sultan Kudarat moves to Region XI"),
    (1998, "Sultan Kudarat returns to Region XII"),
    (2001, "Basilan joins the ARMM; Mindanao's regions are regrouped and renamed"),
    (2002, "Southern Tagalog splits into Calabarzon and Mimaropa; Aurora joins Central Luzon"),
    (2005, "Palawan is moved to Western Visayas, but the move is put on hold"),
    (2015, "The two Negros provinces form the Negros Island Region"),
    (2017, "The Negros Island Region is abolished"),
    (2019, "Bangsamoro replaces the ARMM, with Cotabato City"),
    (2024, "Negros Island Region returns, with Siquijor; Sulu is ruled out of Bangsamoro"),
    (2025, "Sulu rejoins the Zamboanga Peninsula, Region IX"),
]
