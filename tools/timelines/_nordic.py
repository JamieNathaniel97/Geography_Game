"""Old borders between Sweden, Finland and Russia, drawn by hand from the places on either side of them, for Sweden's and
Finland's timelines (se.py, fi.py). They're approximate, within about 10 km. Not a timeline itself.

The eastern border of Finnish Karelia from Lake Ladoga north was the same from the Treaty of Stolbovo (1617) to 1940. Across
the Karelian Isthmus it ran from the Sestra (Rajajoki) to Ladoga: Ingria to its south, Finland to its north.
"""
import shapely
from shapely.geometry import box

import tlkit

# the isthmus: from the Gulf of Finland at the Sestra's mouth to Lake Ladoga south of Taipale
ISTHMUS = [(29.93, 60.13), (29.98, 60.18), (30.08, 60.27), (30.27, 60.37), (30.5, 60.43), (30.72, 60.46), (31.0, 60.52)]
# from Ladoga's shore by Salmi, east of Suojärvi (Hyrsylä's bend), to Finland's easternmost point today, by Ilomantsi
EAST = [(31.6, 60.95), (32.05, 61.07), (32.02, 61.22), (32.16, 61.42), (32.24, 61.62), (32.34, 61.80), (32.62, 61.95), (32.88, 62.10), (32.78, 62.28), (32.45, 62.40), (32.2, 62.55), (31.92, 62.72),
        (31.72, 62.85), (31.55, 62.93)]
# what Russia took in 1721, and the Soviet Union in 1940: Finnish Karelia east of today's border (cut by the map's Russia)
KARELIA = shapely.Polygon(ISTHMUS + EAST + [(31.2, 62.8), (27.0, 62.4), (27.0, 60.3), (28.0, 60.05), (29.0, 60.02)])
# the older border of 1323 and 1595, inside it: Vyborg to the west (Swedish until 1721), Kexholm to the east (Russia's until 1617)
VYBORG = shapely.Polygon([(29.98, 60.18), (29.95, 60.4), (29.78, 60.62), (29.7, 60.85), (29.45, 61.02), (29.3, 61.25), (29.2, 61.45), (28.5, 61.6), (26.5, 61.2), (26.5, 60.0), (29.93, 60.0)])
# Ingria: from the Narva to the Lava, and the south of the isthmus
INGRIA = shapely.Polygon([(27.6, 59.6), (28.0, 59.47), (28.13, 59.38), (28.2, 59.3), (28.1, 59.18), (28.4, 59.08), (28.9, 59.08), (29.4, 59.17), (29.9, 59.2), (30.35, 59.28), (30.75, 59.42),
                          (31.05, 59.62), (31.35, 59.8), (31.6, 59.95), (31.3, 60.15), (31.0, 60.52)] + ISTHMUS[::-1][1:] + [(29.6, 60.05), (28.6, 60.0)])
# the land between the Kymi and today's border (Hamina, Lappeenranta, Savonlinna): ceded to Russia in 1743, back with Finland in 1812
OLD_FINLAND = shapely.Polygon([(26.45, 60.3), (26.46, 60.5), (26.6, 60.6), (26.8, 60.68), (26.72, 60.83), (26.65, 60.93), (26.82, 61.1), (27.2, 61.2), (27.55, 61.38), (28.05, 61.55), (28.45, 61.75),
                               (28.7, 61.95), (29.05, 62.0), (29.35, 61.88), (29.8, 61.8), (30.5, 61.5), (29.0, 60.0)])
# Salla (Kuolajärvi, Alakurtti) and the east of Kuusamo (Paanajärvi), ceded in 1940: east to the old border
SALLA = shapely.Polygon([(28.9, 68.2), (29.35, 68.08), (29.75, 67.95), (30.05, 67.68), (30.32, 67.35), (30.42, 67.1), (30.55, 66.92), (30.35, 66.72), (30.2, 66.55), (30.38, 66.35), (30.42, 66.12), (30.1, 65.98),
                         (29.72, 65.72), (28.4, 65.72), (28.4, 68.2)])
# Petsamo: from the Pasvik (Norway's border) to the Titovka, with the west of the Rybachy peninsula
PETSAMO = shapely.Polygon([(28.2, 68.15), (28.72, 68.18), (29.1, 68.25), (29.55, 68.42), (30.05, 68.6), (30.55, 68.8), (31.05, 69.0), (31.5, 69.2), (31.85, 69.4), (31.98, 69.56), (32.1, 69.7), (32.2, 69.85),
                           (32.3, 70.1), (30.5, 70.1), (30.0, 69.7), (28.6, 69.2)])
RYBACHY = shapely.Polygon([(31.35, 69.72), (31.72, 69.7), (32.1, 69.68), (32.45, 69.7), (32.45, 70.1), (31.35, 70.1)])
# East Karelia as Finland held it in 1941–1944: between the old border, the Svir, Lake Onega and the front by Medvezhyegorsk and Rugozero
EAST_KARELIA = shapely.Polygon([(32.0, 60.6), (32.9, 60.72), (33.5, 60.78), (34.2, 60.86), (35.1, 60.95), (35.6, 60.98), (35.6, 62.5), (34.9, 62.85), (34.55, 62.98), (34.1, 63.3), (33.5, 63.6), (33.0, 63.85),
                                (32.4, 64.1), (31.6, 64.35), (31.0, 64.65), (30.75, 65.0), (30.3, 65.2), (29.4, 65.2), (28.0, 64.0), (30.5, 63.0), (31.9, 61.5)])
# Repola and Porajärvi (Reboly and Porosozero), which chose Finland in 1918 and 1919, and went back to Russia in 1921
REPOLA = shapely.Polygon([(30.0, 63.3), (29.8, 63.8), (30.2, 64.2), (30.6, 64.25), (31.1, 64.3), (31.6, 64.05), (32.0, 63.6), (32.4, 63.1), (33.1, 62.9), (33.2, 62.5), (32.7, 62.3), (32.3, 62.5), (31.9, 62.75), (31.5, 62.95), (31.0, 63.2)])


def lake(*boxes):
    """Lakes Ladoga and Onega, which the map's Russia has as land"""
    return tlkit.union(*[tlkit.lakes10(*b) for b in boxes])
