"""Comanchería, about 1706–1875 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: drawn by hand (no dataset has one): the area the article "Comancheria" describes (the Balcones Fault, the Cross Timbers, the Arkansas and
Cimarron rivers, eastern New Mexico), smaller before 1786 and after 1867; and the reservation of 1867 (between the Red and Washita rivers,
west of 98° W). The Comanche were many bands, with no fixed borders.

Facts: English Wikipedia, in my own words: "Comancheria", "Comanche history", "Comanche", "Comanche–Mexico Wars", "Council House Fight", "Medicine Lodge Treaty",
"Red River War", "Quanah Parker".
"""
import functools

import shapely

import tlkit
from empirestory import CREDIT as _CREDIT, cells, stop

TITLE = "Comanchería, about 1706–1875"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["comanche"]
MIN, MAX = 1706, 2024
CREDIT = _CREDIT
NOTE = "The Comanche had no fixed borders: the shapes are a rough guess."

HOLDERS = {
    "comanche": {"n": "Comanchería", "short": "Comanche", "col": "#b5562f", "years": "about 1706–1875",
                 "note": "The land of the Comanche: many bands, with no single ruler. Historians now often call it an empire."},
    "nation": {"n": "Comanche Nation", "short": "Comanche Nation", "col": "#d08a4a", "years": "today", "cap": "Lawton, Oklahoma",
               "note": "The Comanche's own government. It shares this area, the reservation until 1901, with other peoples and towns."},
}


@functools.cache
def pieces():
    P = lambda *xy: tlkit.polygonal(shapely.Polygon(xy))
    first = P((-105.2, 36.4), (-104.9, 38.3), (-103.4, 38.6), (-102.2, 38.0), (-102.2, 36.8), (-103.4, 36.1))
    mid = P((-105.0, 35.6), (-105.2, 36.4), (-104.9, 38.3), (-103.4, 38.6), (-101.0, 38.1), (-99.2, 37.4), (-98.4, 36.0), (-98.3, 34.4), (-99.5, 33.4),
            (-102.0, 33.4), (-104.0, 34.0))
    full = P((-105.0, 35.6), (-105.2, 36.4), (-104.9, 38.3), (-103.4, 38.6), (-101.0, 38.1), (-99.2, 37.4), (-98.0, 36.0), (-97.5, 34.2), (-97.6, 32.4),
             (-97.9, 30.8), (-98.4, 29.75), (-99.6, 29.5), (-101.0, 29.9), (-102.4, 31.0), (-103.6, 32.2), (-104.3, 33.6), (-104.9, 34.8))
    y1851 = P((-104.2, 35.6), (-103.6, 37.2), (-101.5, 37.8), (-99.4, 37.2), (-98.6, 35.9), (-98.4, 34.2), (-99.2, 32.8), (-100.6, 31.8), (-102.4, 31.6),
              (-103.6, 32.6), (-104.2, 34.2))
    res = P((-98.3, 34.13), (-98.3, 35.08), (-98.9, 35.3), (-99.35, 35.2), (-99.4, 34.45), (-98.9, 34.2))
    plains = tlkit.union(res, P((-103.4, 35.4), (-101.0, 35.6), (-100.0, 35.3), (-99.6, 34.4), (-100.2, 33.2), (-102.0, 32.6), (-103.3, 33.4)))
    c = lambda g: {"comanche": g}
    return cells([(1706, c(first)), (1750, c(mid)), (1786, c(full)), (1851, c(y1851)), (1867.8, c(plains)), (1875.4, c(res)), (1950, {"nation": res})],
                 HOLDERS, tol=0.03)


V = tlkit.view
V_ALL = V(-107.5, 27.5, -94.5, 40)
V_MEX = V(-110, 20.5, -94, 40)
SAN = (-98.49, 29.42)
STOPS = [
    stop(1706.5, "The Comanche were once part of the Shoshone. With horses, they ride south to the Plains. The Spanish first write of them in 1706.", V_ALL,
         [("city", -105.57, 36.41, "Taos")]),
    stop(1750, "They drive out the Apache. They live by hunting bison, and by trading and raiding for horses, hides and captives.", V_ALL,
         [("city", -105.94, 35.69, "Santa Fe")]),
    stop(1786.3, "In 1786 they make peace with Spanish New Mexico. With perhaps 20,000 people in many bands, they are the strongest power for miles around.", V_ALL,
         [("treaty", -105.67, 35.58, "Pecos")]),
    stop(1835, "Comanche riders raid hundreds of kilometres into Mexico, for horses and captives. Over 2,600 Mexicans are killed in the raids.", V_MEX,
         [("battle", -104.66, 24.03, "Durango"), ("battle", -106.08, 28.63, "Chihuahua")]),
    stop(1840.25, "Chiefs come to San Antonio in March 1840 for peace talks with Texas. Soldiers try to seize them, and about 35 Comanche are killed.", V_ALL,
         [("battle", *SAN, "San Antonio")]),
    stop(1851, "Settlers and gold-seekers bring smallpox and cholera. By 1851, about 20,000 Comanche have become 12,000.", V_ALL, [("city", *SAN, "San Antonio")]),
    stop(1867.85, "In 1867, at Medicine Lodge, some chiefs sign away most of their land for a reservation in today's Oklahoma. Other bands stay out.", V_ALL,
         [("treaty", -98.58, 37.28, "Medicine Lodge")]),
    stop(1874.75, "White hunters slaughter the bison. In 1874 the US Army surprises a camp in Palo Duro Canyon, and destroys its food, tents and horses.", V_ALL,
         [("battle", -101.67, 34.94, "Palo Duro Canyon")]),
    stop(1875.45, "Hungry, the last free Comanche surrender at Fort Sill in June 1875. One of their leaders is Quanah Parker.", V_ALL, [("whiteflag", -98.4, 34.67, "Fort Sill")]),
    stop(2024, "The Comanche Nation has about 17,000 citizens today. In the Second World War, Comanche soldiers sent coded messages in their language.", V_ALL,
         [("star", -98.4, 34.6, "Lawton")]),
]
