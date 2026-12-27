"""The Mughal Empire, 1526–1857 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's Mughal Empire (state 951; for 1526 its shape of 1529), its Sur Empire and Maratha Empire. Cliopatria gives the Mughals
Bengal from 1556, but Akbar took it in 1574–1576: left out before 1576. In 1540 only the Afghan land that Humayun's brothers held is
shown, with Kandahar, which Cliopatria also leaves to the Mughals after 1649, when Persia took it for good ("Kandahar"). From 1803 the emperor ruled little more than his palace in Delhi: a dot.

Facts: English Wikipedia, in my own words: "Mughal Empire", "Babur" (descended from Timur and Genghis Khan), "First Battle of Panipat" (21 April
1526), "Humayun" (driven out 1540, back 1555), "Akbar" (emperor at 13; the tax on non-Muslims ended), "Shah Jahan" (the Taj Mahal; the
capital moved to Delhi), "Aurangzeb" (the tax brought back 1679; died 1707), "Sack of Delhi", "Bahadur Shah Zafar" (exiled to Rangoon).
"""
import functools

import shapely

import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Mughal Empire, 1526–1857"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["mughal"]
MIN, MAX = 1526, 1858
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "mughal": {"n": "Mughal Empire", "short": "Mughal Empire", "col": colour(951), "years": "1526–1857", "cap": "Agra, Fatehpur Sikri, Lahore and Delhi in turn",
               "note": "Muslim emperors from Central Asia who ruled a mostly Hindu land. Local rulers kept many of their lands in return for tax and soldiers."},
    "sur": {"n": "Sur Empire", "short": "Sur Empire", "col": "#3e6fb0", "years": "1540–1556", "cap": "Sasaram, Delhi",
            "note": "Founded by Sher Shah Suri, an Afghan ruler from Bihar who drove out the Mughals."},
    "maratha": {"n": "Maratha Empire", "short": "Marathas", "col": "#d08a2e", "years": "1674–1818", "cap": "Raigad, Satara, Pune",
                "note": "Hindu rulers from the hills of western India. Shivaji was crowned their king in 1674."},
    "company": {"n": "Ruled by the East India Company", "short": "East India Company", "col": colour(4), "light": True, "years": "1757–1858", "cap": "Calcutta",
                "note": "A British trading company with its own army."},
}


@functools.cache
def pieces():
    m = lambda y: states((951, y))
    cut = lambda g, *b: tlkit.polygonal(g.intersection(tlkit.box(*b)))
    delhi = shapely.Point(77.23, 28.66).buffer(0.35)
    mar = lambda y: states((913, y))
    less = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    KANDAHAR, JHARKHAND = tlkit.admin1("AFG", ["Kandahar", "Hilmand", "Uruzgan", "Zabul"]), tlkit.admin1("IND", ["Jharkhand"])
    # (Ceylon was the Crown's, not the Company's, and Baluchistan its khan's; Kashmir's prince was under the Company from 1846, though Cliopatria leaves his land blank)
    kashmir = tlkit.union(tlkit.admin1("IND", ["Jammu and Kashmir", "Ladakh"]), tlkit.admin1("PAK", ["Azad Kashmir", "Northern Areas"]))
    co = lambda y: less(tlkit.union(states((143, y)), *([kashmir] if y > 1846 else [])), tlkit.country("LKA").buffer(0.2), tlkit.admin1("PAK", ["Baluchistan"]))
    return cells([
        (1526, {"mughal": m(1529)}), (1540.4, {"sur": states((1404, 1545)), "mughal": tlkit.union(cut(m(1556), 60, 28, 71.5, 40), KANDAHAR)}),
        (1556, {"mughal": cut(m(1556), 60, 25, 80, 40)}), (1576, {"mughal": less(m(1576), less(JHARKHAND, m(1605)))}), (1605, {"mughal": m(1605)}), (1648, {"mughal": m(1660)}),
        (1690, {"mughal": less(m(1690), KANDAHAR)}), (1707, {"mughal": less(m(1707), KANDAHAR)}), (1739, {"mughal": less(m(1740), KANDAHAR), "maratha": mar(1740)}),
        (1758, {"mughal": m(1760), "maratha": mar(1758)}), (1803.8, {"mughal": delhi, "company": co(1805), "maratha": mar(1805)}),
        (1857.4, {"mughal": delhi, "company": co(1856)}), (1858, {"company": co(1856)}),
    ], HOLDERS, tol=0.04)


V = tlkit.view
V_N = V(62, 20, 92, 38)
V_ALL = V(61, 7, 94, 38)
DELHI, AGRA = (77.23, 28.66), (78.02, 27.18)
STOPS = [
    stop(1526.3, "Babur, a prince from Central Asia descended from Timur and Genghis Khan, beats the Sultan of Delhi at Panipat in April 1526.", V_N,
         [battle("Battle of Panipat", "Panipat")]),
    stop(1540.4, "Babur's son Humayun loses it all to the Afghan ruler Sher Shah Suri (1540), and flees to Persia. He wins Delhi back in 1555.", V_N,
         [("capital", *DELHI, "Delhi")]),
    stop(1556.9, "Humayun falls down his library steps and dies. His son Akbar becomes emperor in 1556, aged 13.", V_N, [("capital", *DELHI, "Delhi")]),
    stop(1576.5, "Akbar conquers Gujarat, Bengal and most of the Rajput kingdoms. Mewar fights on after Haldighati (1576).", V_N,
         [battle("Battle of Haldighati", "Haldighati"), ("capital", *AGRA, "Agra")]),
    stop(1605, "Akbar dies in 1605. He had ended the tax on non-Muslims, and given Hindus high posts in his government and army.", V_ALL,
         [("capital", *AGRA, "Agra")]),
    stop(1648, "Shah Jahan builds the Taj Mahal in Agra as a tomb for his wife Mumtaz Mahal, and moves the capital to Delhi in 1648.", V_ALL,
         [("city", *AGRA, "Taj Mahal"), ("capital", *DELHI, "Delhi")]),
    stop(1690, "Aurangzeb conquers the Deccan. The empire is near its largest, about 4 million km², but he brings back the tax on non-Muslims.", V_ALL,
         [("city", 75.33, 19.88, "Aurangabad")]),
    stop(1707.2, "Aurangzeb dies in 1707 after 25 years of war in the south. Weak emperors follow, and governors start to rule for themselves.", V_ALL,
         [("city", 74.74, 19.1, "Ahmednagar")]),
    stop(1739.2, "Nadir Shah of Persia sacks Delhi in 1739. His soldiers kill tens of thousands, and carry off the Peacock Throne.", V_ALL,
         [("battle", *DELHI, "Delhi")]),
    stop(1758, "The Marathas now hold far more of India than the emperor does. In Bengal, a British company is taking over.", V_ALL,
         [battle("Battle of Plassey", "Plassey"), ("capital", *DELHI, "Delhi")]),
    stop(1803.8, "The East India Company takes Delhi in 1803. The emperor keeps his title and his palace, and gets a pension.", V_ALL,
         [("capital", *DELHI, "Delhi")]),
    stop(1857.4, "Indian soldiers who rebel in 1857 ask Bahadur Shah Zafar, aged 81, to be their emperor.", V_ALL, [("battle", *DELHI, "Delhi")]),
    stop(1858, "The British crush the rebellion, and send the last Mughal emperor away to Rangoon, in Burma. He dies there in 1862.", V_ALL,
         [("capital", *DELHI, "Delhi")]),
]
