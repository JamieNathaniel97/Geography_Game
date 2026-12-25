"""The Qing dynasty, 1644–1912 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes, holders and flags: those of China's story (china.py, "China, 1644–1999"), up to 1912; here Tibet, as a protectorate, keeps its lighter
shade. (Cliopatria's own Qing leaves Tibet out until the 19th century, and gives it Manchuria's far north too late.)

Facts: English Wikipedia, in my own words: "Qing dynasty" (Beijing 1644; Taiwan 1683; the fourth-largest empire in history by 1790; over 426 million
people in 1907; Shandong and Korea; the Boxers; the abdication in February 1912), "Kangxi Emperor" (61 years, 1661–1722), "Qianlong Emperor",
"Taiping Rebellion" (20 to 30 million, up to 70 million), "Treaty of Nanking" (1842), "1911 Revolution" (10 October 1911; 12 February 1912), "Dzungar genocide";
the figures of the dead are those the user approved for China's story.
"""
import copy

import tlkit
from empirestory import battle, stop  # noqa: F401
from timelines import china

TITLE = "The Qing dynasty, 1644–1912"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["qing"]
MIN, MAX = 1644, 1912.12
CREDIT, NOTE = china.CREDIT, china.NOTE
ISLANDS = {}
for _k, _v in china.ISLANDS.items():
    ISLANDS[_k] = _v

_END = 1912.12


def pieces():
    out = []
    for f in china.pieces():
        f = copy.deepcopy(f)
        held = [[a, (None if b is None or b >= _END else b), h] for a, b, h in f["properties"]["held"] if a < _END]
        f["properties"]["held"] = held
        if held:
            out.append(f)
    ids = {f["id"] for f in out}
    for k, v in list(ISLANDS.items()):  # (the islands' pieces of later years aren't in this story)
        ISLANDS[k] = [i for i in v if i in ids] if isinstance(v, (list, tuple)) else (v if v in ids else None)
    return out


_USED = {"qing", "ming", "shun", "tungning", "khalkha", "qingtibet", "taiping", "revolt", "mongolia", "jcolony", "russia", "rocc", "britain", "portugal"}
HOLDERS = {k: v for k, v in china.HOLDERS.items() if k in _USED}

V = tlkit.view
V_ALL, V_EAST = china.V_CHINA, china.V_EAST
BEIJING = (116.4, 39.9)
STOPS = [
    stop(1644.45, "The Manchus, from north-east of the Great Wall, already rule a state called the Qing. In 1644 they take Beijing as the Ming dynasty collapses.",
         V_EAST, [("capital", *BEIJING, "Beijing")]),
    stop(1662.45, "It takes them almost 20 years to conquer the rest of China. Men must shave their foreheads and wear a long plait, the Manchu way, or die.",
         V_EAST, [("capital", *BEIJING, "Beijing")]),
    stop(1683.7, "The Kangxi Emperor, who reigns for 61 years, ends the last resistance and takes Taiwan (1683).", V_EAST,
         [("battle", 119.6, 23.55, "Penghu")]),
    stop(1720.75, "Outer Mongolia submits in 1691, and in 1720 Qing troops enter Lhasa. Tibet comes under Qing protection.", V_ALL,
         [("capital", *BEIJING, "Beijing"), ("city", 91.13, 29.65, "Lhasa")]),
    stop(1759.5, "Under the Qianlong Emperor the Qing destroy the Dzungars and conquer Xinjiang: an estimated 420,000 to 800,000 Dzungars die. The empire is at its largest.",
         V_ALL, [("capital", *BEIJING, "Beijing")]),
    stop(1842.66, "Britain, whose merchants sell opium in China, wins the First Opium War. The Treaty of Nanking (1842) gives it Hong Kong Island and opens five ports.",
         V_EAST, [("treaty", 118.8, 32.06, "Nanking"), ("city", 114.17, 22.28, "Hong Kong")]),
    stop(1853.2, "The Taiping rebels take Nanjing (1853). Their war with the Qing kills an estimated 20 to 70 million people.", V_EAST,
         [("battle", 118.8, 32.06, "Nanjing")]),
    stop(1860.88, "British and French troops burn the emperor's Summer Palace in 1860. Russia takes the land beyond the Amur and Ussuri rivers.", V_ALL,
         [("battle", *BEIJING, "Beijing"), ("city", 131.9, 43.12, "Vladivostok")]),
    stop(1877.95, "The Taiping were crushed in 1864. In 1877 Qing armies win back Xinjiang from rebel states.", V_ALL, [("capital", *BEIJING, "Beijing")]),
    stop(1895.3, "Japan, newly modernised, defeats China (1894–1895), and takes Taiwan. Korea is no longer under Qing influence.", V_EAST,
         [("city", 121.5, 25.05, "Taipei"), ("capital", *BEIJING, "Beijing")]),
    stop(1900.75, "The Boxers attack foreigners and Christians and besiege Beijing's foreign quarter (1900). Eight countries send an army and make China pay.", V_EAST,
         [("battle", *BEIJING, "Beijing")]),
    stop(1912.12, "A revolution begins at Wuchang on 10 October 1911. On 12 February 1912 the six-year-old emperor Puyi abdicates, ending more than 2,000 years of imperial rule.",
         V_ALL, [("battle", 114.3, 30.55, "Wuchang"), ("capital", *BEIJING, "Beijing")]),
]
