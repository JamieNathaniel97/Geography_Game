"""The Ming dynasty, 1368–1662 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's Ming (state 937; it starts in 1375, so its shape of 1380 without the far north and north-west stands for 1368), Later Jin
(852), Qing (1155) and Southern Ming (1349). Cliopatria's Ming in 1425 reaches the Pacific through a loose hold on Manchuria's tribes.
What the source gets wrong is put right in tools/chinalands.py.

Facts: English Wikipedia, in my own words: "Ming dynasty", "Hongwu Emperor" (a poor peasant's son), "Yongle Emperor", "Zheng He" (seven voyages,
1405–1433), "Tumu Crisis" (1449), "Great Wall of China", "Transition from Ming to Qing" (1644; the last claimant killed in 1662).
"""
import functools

import chinalands
import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Ming dynasty, 1368–1662"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["ming"]
MIN, MAX = 1368, 1663
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "ming": {"n": "Ming dynasty", "short": "Ming", "col": colour(937), "years": "1368–1644 (in the south to 1662)", "cap": "Nanjing, then Beijing from 1421",
             "note": "Chinese rulers between two dynasties from the north: the Mongol Yuan and the Manchu Qing."},
    "manchu": {"n": "The Manchus (the Qing dynasty from 1636)", "short": "Manchus", "col": colour(1155), "years": "1616–1912", "cap": "Shenyang, then Beijing from 1644",
               "note": "The Jurchen of the north-east, united by Nurhaci. They took the name Manchu in 1635."},
    "shun": {"n": "Li Zicheng's rebels (the Shun dynasty)", "short": "Shun", "col": "#c9a227", "years": "1644–1645", "cap": "Xi'an",
             "note": "Li Zicheng, once a post-station worker, led the revolt that took Beijing."},
}


# Taipa and Coloane, off Macau, go with the mainland (the source has them only until 1571)
ISLANDS = {(113.5, 22.05, 113.65, 22.18): (113.3, 22.5)}


@functools.cache
def pieces():
    m = lambda y: tlkit.polygonal(chinalands.ming(y).difference(tlkit.box(113.5, 22.05, 113.65, 22.17)))  # (Macau's own islands: ISLANDS)
    one = lambda y: {"ming": m(y)}
    rebels = tlkit.union(states((1320, 1644)), tlkit.admin1("CHN", ["Shanxi", "Shaanxi"]), tlkit.polygonal(m(1643).intersection(tlkit.admin1("CHN", ["Hebei", "Beijing", "Tianjin"]))))  # (Shanxi fell on their way to Beijing)
    return cells([
        (1368, one(1368)), (1405, one(1405)), (1421, one(1425)), (1449.8, one(1450)),
        (1500, one(1500)), (1571, one(1600)), (1592.6, one(1600)), (1621.6, {"manchu": tlkit.union(chinalands.manchu(1622), chinalands.liaodong()), "ming": m(1625)}),
        (1644.3, {"manchu": chinalands.manchu(1643), "shun": rebels, "ming": m(1643)}),
        (1645.6, {"manchu": states((1155, 1646)), "ming": states((1349, 1650))}), (1662.4, {"manchu": states((1155, 1665))}),
    ], HOLDERS, tol=0.05)


V = tlkit.view
V_CH = V(95, 17, 130, 45)
V_ALL = V(86, 14, 144, 56)
V_SEA = V(36, -12, 128, 42)
NANJING, BEIJING = (118.78, 32.06), (116.4, 39.9)
STOPS = [
    stop(1368.7, "Zhu Yuanzhang, a poor peasant's son, drives the Mongols out of China. He founds the Ming in 1368, ruling from Nanjing.", V_CH,
         [("capital", *NANJING, "Nanjing")]),
    stop(1405.6, "Admiral Zheng He leads seven great fleets across the Indian Ocean (1405–1433), as far as East Africa.", V_SEA,
         [("capital", *NANJING, "Nanjing"), ("ship", 75.78, 11.26, "Calicut"), ("ship", 40.12, -3.22, "Malindi")]),
    stop(1421.1, "The Yongle Emperor moves the capital to Beijing in 1421, and to his new palace there, the Forbidden City.", V_ALL,
         [("capital", *BEIJING, "Beijing")]),
    stop(1449.8, "Mongols beat a huge Ming army at Tumu in 1449, and capture the emperor.", V_CH, [("battle", 115.6, 40.38, "Tumu")]),
    stop(1500, "The Ming build walls along the northern border. Most of the Great Wall we see today is theirs.", V_CH,
         [("wall", 116.57, 40.43, "Great Wall")]),
    stop(1571, "The Portuguese trade from Macau from 1557. Silver from Japan and Spanish America pours in to pay for silk and porcelain.", V_ALL,
         [("ship", 113.55, 22.2, "Macau"), ("ship", 120.97, 14.59, "Manila")]),
    stop(1592.6, "Japan invades Korea in 1592. Ming armies help the Koreans to push it back, at great cost.", V_ALL,
         [battle("Battle of Myeongnyang", "Myeongnyang")]),
    stop(1621.6, "In the north-east Nurhaci has united the Jurchen, later called the Manchus. They take Ming land from 1618.", V_ALL,
         [("capital", 123.43, 41.8, "Shenyang")]),
    stop(1644.3, "Cold years, hunger and unpaid soldiers bring revolt. Rebels take Beijing in April 1644, and the last Ming emperor in Beijing hangs himself.", V_CH,
         [("battle", *BEIJING, "Beijing")]),
    stop(1645.6, "A Ming general lets the Manchus through the Great Wall. They take Beijing for their Qing dynasty, and then Nanjing in 1645.", V_ALL,
         [("wall", 119.75, 40.0, "Shanhai Pass"), ("battle", *NANJING, "Nanjing")]),
    stop(1662.4, "Ming princes hold out in the south until the last is killed in 1662.", V_ALL, [("capital", *BEIJING, "Beijing"), ("city", 102.7, 25.04, "Kunming")]),
]
