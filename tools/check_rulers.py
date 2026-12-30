"""Checks tools/rulers.py against Wikipedia: every ruler's name must stand in a row (or a line) of a list with the year they began and the year they ended, or
else those two years must stand in the box at the top of the ruler's own page. Prints the ones that don't, to be looked at by hand; KNOWN: the ones looked at.

Run: python tools/check_rulers.py FOLDER      (the pages are kept in FOLDER, so that a second run asks Wikipedia for nothing)
"""
import html
import json
import pathlib
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import rulers  # noqa: E402
import wikileads  # noqa: E402

PAGES = {  # the office's place in rulers.LINES -> the lists
    0: ["List of pharaohs"], 1: ["List of monarchs of Persia"], 2: ["List of ancient Macedonians", "Philip II of Macedon", "Alexander the Great"], 3: ["List of Maurya emperors", "Maurya Empire"],
    4: ["List of Roman emperors", "List of Byzantine emperors"], 5: ["List of Roman emperors"],
    6: ["List of emperors of the Han dynasty", "List of Chinese monarchs", "List of emperors of the Tang dynasty", "List of emperors of the Song dynasty", "List of emperors of the Yuan dynasty", "List of emperors of the Ming dynasty", "List of emperors of the Qing dynasty"],
    7: ["List of leaders of the People's Republic of China", "Paramount leader", "List of presidents of the Republic of China", "Yuan Shikai", "Chiang Kai-shek"], 8: ["List of popes"], 9: ["List of emperors of Japan"], 10: ["List of shoguns"],
    11: ["List of caliphs"], 12: ["Holy Roman Emperor", "List of German monarchs"], 13: ["List of French monarchs"], 14: ["List of heads of state of France"], 15: ["List of English monarchs", "List of British monarchs"],
    16: ["List of prime ministers of the United Kingdom"], 17: ["List of Mongol rulers"], 18: ["List of sultans of the Ottoman Empire"], 19: ["List of Russian monarchs", "List of leaders of the Soviet Union", "List of presidents of Russia"],
    20: ["List of Spanish monarchs", "List of heads of state of Spain"], 21: ["List of Mughal emperors", "Mughal emperors"], 22: ["List of monarchs of Persia", "Supreme Leader of Iran"], 23: ["List of presidents of the United States"],
    24: ["List of German monarchs", "List of presidents of Germany", "List of chancellors of Germany"], 25: ["List of presidents of Turkey"], 26: ["List of prime ministers of India"],
}

OWN = {  # a name in rulers.py -> the ruler's own page, where that isn't the name itself
    "Khufu, who had the Great Pyramid built": "Khufu", "Suleiman the Magnificent": "Suleiman the Magnificent", "Abdülmecid I": "Abdulmejid I", "Abdülaziz": "Abdulaziz", "Emperor Wenzong": "Emperor Wenzong of Tang",
    "Emperor Jingzong": "Emperor Jingzong of Tang", "Emperor Zhongzong": "Emperor Zhongzong of Tang", "Boniface II": "Pope Boniface II", "Kublai Khan": "Kublai Khan", "Gegeen Khan": "Gegeen Khan", "Peter I, the Great, at first with Ivan V": "Peter the Great",
    "Catherine II, the Great": "Catherine the Great", "Ivan IV, the Terrible": "Ivan the Terrible", "Ivan III": "Ivan III of Russia", "Vasily III": "Vasili III of Russia", "Feodor I": "Feodor I of Russia", "Feodor II": "Feodor II of Russia",
    "False Dmitry": "False Dmitry I", "Vasily IV": "Vasili IV of Russia", "Michael I": "Michael of Russia", "Alexis": "Alexis of Russia", "Feodor III": "Feodor III of Russia", "Catherine I": "Catherine I of Russia", "Anna": "Anna of Russia",
    "Elizabeth": "Elizabeth of Russia", "Paul I": "Paul I of Russia", "Alexander I": "Alexander I of Russia", "Nicholas I": "Nicholas I of Russia", "Nicholas II": "Nicholas II", "Shah Jahan": "Shah Jahan", "Ismail I": "Ismail I",
    "Abbas II": "Abbas II of Persia", "Suleiman I": "Suleiman of Persia", "Fath-Ali Shah": "Fath-Ali Shah Qajar", "Mohammad Shah": "Mohammad Shah Qajar", "Naser al-Din Shah": "Naser al-Din Shah Qajar", "Mozaffar ad-Din Shah": "Mozaffar ad-Din Shah Qajar",
    "Mohammad Ali Shah": "Mohammad Ali Shah Qajar", "Ahmad Shah": "Ahmad Shah Qajar", "Mohammad Reza Shah": "Mohammad Reza Pahlavi", "Emperor Frederick III": "Frederick III, German Emperor", "Bindusara": "Bindusara", "Chandragupta": "Chandragupta Maurya",
    "Kinmei": "Emperor Kinmei", "Yōmei": "Emperor Yōmei", "Tenji": "Emperor Tenji", "Kōbun": "Emperor Kōbun", "Go-Komatsu": "Emperor Go-Komatsu", "Empress Jitō": "Empress Jitō", "Henry VI": "Henry VI, Holy Roman Emperor", "Frederick II": "Frederick II, Holy Roman Emperor",
    "Philip of Swabia and Otto IV, rivals": "Otto IV, Holy Roman Emperor", "Otto IV": "Otto IV, Holy Roman Emperor", "Rinchinbal": "Rinchinbal Khan", "Hormizd III": "Hormizd III", "Napoleon Bonaparte": "Napoleon", "Ptolemy I": "Ptolemy I Soter", "Ptolemy II": "Ptolemy II Philadelphus",
    "Ptolemy IV": "Ptolemy IV Philopator", "Carinus and Numerian": "Carinus", "The Tianshun Emperor (Zhengtong again)": "Emperor Yingzong of Ming", "The Zhengtong Emperor": "Emperor Yingzong of Ming",
    "Lord Wilmington": "Spencer Compton, 1st Earl of Wilmington", "Duke of Newcastle": "Thomas Pelham-Holles, 1st Duke of Newcastle", "Duke of Devonshire": "William Cavendish, 4th Duke of Devonshire", "Lord Bute": "John Stuart, 3rd Earl of Bute",
    "Lord Rockingham": "Charles Watson-Wentworth, 2nd Marquess of Rockingham", "Duke of Grafton": "Augustus FitzRoy, 3rd Duke of Grafton", "Lord North": "Frederick North, Lord North", "Lord Shelburne": "William Petty, 2nd Earl of Shelburne",
    "Duke of Portland": "William Cavendish-Bentinck, 3rd Duke of Portland", "Lord Grenville": "William Grenville, 1st Baron Grenville", "Lord Liverpool": "Robert Jenkinson, 2nd Earl of Liverpool", "Lord Goderich": "F. J. Robinson, 1st Viscount Goderich",
    "Duke of Wellington": "Arthur Wellesley, 1st Duke of Wellington", "Earl Grey": "Charles Grey, 2nd Earl Grey", "Lord Melbourne": "William Lamb, 2nd Viscount Melbourne", "Lord John Russell": "John Russell, 1st Earl Russell",
    "Lord Derby": "Edward Smith-Stanley, 14th Earl of Derby", "Lord Aberdeen": "George Hamilton-Gordon, 4th Earl of Aberdeen", "Lord Palmerston": "Henry John Temple, 3rd Viscount Palmerston", "Lord Salisbury": "Robert Gascoyne-Cecil, 3rd Marquess of Salisbury",
    "Lord Rosebery": "Archibald Primrose, 5th Earl of Rosebery",
}
KNOWN = {  # (name, first year): looked at; why it differs
    # Egypt before 664 BC: the traditional dates of most books, "about"; the pages give other scholars' too, some years or decades to either side
    **{k: "about" for k in [("Djedefre", -2566), ("Pepi II", -2278), ("Mentuhotep II", -2055), ("Amenemhat I", -1991), ("Senusret I", -1971), ("Amenemhat III", -1839), ("Thutmose I", -1504), ("Amenhotep III", -1390),
                            ("Akhenaten", -1352), ("Ay", -1323), ("Ramesses III", -1186)]},
    ("Ptolemy II", -282): "his father's co-ruler from 284",
    ("Henry VI", 1190): "king from his father's death; crowned emperor in 1191",
}


def plain(s):
    s = unicodedata.normalize("NFKD", s.replace("ı", "i").replace("ø", "o").replace("æ", "ae").replace("Æ", "Ae"))
    return re.sub(r"[^a-z0-9 ]", "", re.sub(r"[-–—/]", " ", "".join(c for c in s if not unicodedata.combining(c)).lower()))


def page(title, folder):
    f = folder / (re.sub(r"\W+", "_", title) + ".html")
    if not f.exists():
        u = "https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(dict(action="parse", page=title, prop="text", redirects=1, format="json", formatversion=2))
        for _ in range(6):
            try:
                r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "map-facts-checker/1.0"}), timeout=40))
                break
            except urllib.error.HTTPError as e:
                if e.code != 429:
                    raise
                time.sleep(int(e.headers.get("Retry-After") or 20))
        else:
            raise SystemExit(f"{title}: Wikipedia is busy; try again later")
        f.write_text(r["parse"]["text"] if "parse" in r else "", encoding="utf-8")
        if "parse" not in r:
            print("no such page:", title)
        time.sleep(3)
    return re.sub(r"<(style|script|sup)\b.*?</\1>", " ", f.read_text(encoding="utf-8"), flags=re.S)


def words_of(x):
    return " " + re.sub(r"\s+", " ", plain(html.unescape(re.sub(r"<[^>]+>", " ", x)))) + " "


def rows(title, folder):
    t = page(title, folder)
    out = []
    for x in re.split(r"<(?:tr|li|p|h\d)\b", t):
        out.append(words_of(x))
    return out


def main(folder):
    folder.mkdir(parents=True, exist_ok=True)
    n, left = 0, []
    has = lambda r, v: v is None or f" {abs(v)} " in r or any(f" {abs(v)}{s} " in r for s in ("bc", "ad"))
    for k, (office, last, rs) in enumerate(rulers.parse()):
        lines = [r for t in PAGES[k] for r in rows(t, folder)]
        for i, (y, state, name) in enumerate(rs):
            if not name or (i and rs[i - 1][2] == name and rs[i - 1][1] != state):
                continue
            j = i + 1
            while j < len(rs) and rs[j][2] == name:
                j += 1
            end = rs[j][0] if j < len(rs) else last
            n += 1
            core = re.sub(r"\(.*?\)|,.*| and .*", "", name)
            words = [w for w in plain(core).split() if w not in ("the", "emperor", "empress", "lord", "duke", "of", "earl", "khan")]
            if any(all(f" {w} " in r for w in words) and has(r, y) and has(r, end) for r in lines):
                continue
            left.append((state, name, y, end, OWN.get(name) or re.sub(r"^The (?=.* Emperor$)", "", re.sub(r"\(.*?\)|, .*", "", name)).strip()))
    # those the lists don't settle: the box at the top of the ruler's own page
    pages = wikileads.leads([t for *_, t in left], folder / "own")
    bad = known = 0
    for state, name, y, end, title in left:
        box = " " + re.sub(r"\s+", " ", plain(re.sub(r"<ref.*?(</ref>|/>)|[|{}=<>]", " ", pages[title], flags=re.S))) + " "
        if has(box, y) and has(box, end):
            continue
        if (name, y) in KNOWN:
            known += 1
            continue
        when = re.findall(r"\|\s*(?:reign\S*|reign-type|term_\w+|office\w*|began|ended)\s*=\s*([^\n]*)", pages[title])
        print(f"{state}: {name} {y}–{end}: {title}: {' / '.join(when)[:160] or ('no such page' if not pages[title] else 'no reign in its box')}")
        bad += 1
    print(f"{n} rulers: {n - len(left)} as in a list, {len(left) - known - bad} as on their own page, {known} known to differ, {bad} to look at")


if __name__ == "__main__":
    main(pathlib.Path(sys.argv[1]))
