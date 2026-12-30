"""Other names accepted for the Historical figures game (2026-11-29): the single names people are known by (Jesus,
Galileo, Elvis, Mao), common spellings (Ghandi, Geronimo) and titles (Princess Diana, Wellington). Written into
data/people.json as "also" (js/history.js accepts them, besides the full name and the last name).

tools/build_people.py calls this at the end of every build; run it by hand after editing ALSO:
    python tools/people_aliases.py
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "people.json"

# name in data/people.json: the other names accepted
ALSO = {
    "Jesus Christ": ["Jesus", "Jesus of Nazareth"],
    "Galileo Galilei": ["Galileo"],
    "Dante Alighieri": ["Dante"],
    "Leonardo da Vinci": ["Leonardo", "da Vinci"],
    "Vincent van Gogh": ["van Gogh"],
    "Charles de Gaulle": ["de Gaulle"],
    "Simone de Beauvoir": ["de Beauvoir"],
    "Marquis de Sade": ["de Sade"],
    "Elvis Presley": ["Elvis"],
    "Mao Zedong": ["Mao", "Chairman Mao", "Mao Tse-tung"],
    "Che Guevara": ["Che"],
    "Fidel Castro": ["Fidel"],
    "Mahatma Gandhi": ["Ghandi", "Mahatma Ghandi", "Mohandas Gandhi"],
    "Indira Gandhi": ["Ghandi"],
    "Rajiv Gandhi": ["Ghandi"],
    "Alexander the Great": ["Alexander"],
    "Constantine the Great": ["Constantine"],
    "Cyrus the Great": ["Cyrus"],
    "Sejong the Great": ["Sejong", "King Sejong"],
    "Suleiman the Magnificent": ["Suleiman"],
    "Cato the Elder": ["Cato"],
    "Pliny the Younger": ["Pliny"],
    "Genghis Khan": ["Genghis", "Chinggis Khan"],
    "Kublai Khan": ["Kublai"],
    "Timur": ["Tamerlane", "Tamburlaine"],
    "Catherine II of Russia": ["Catherine the Great"],
    "Frederick II of Prussia": ["Frederick the Great"],
    "Richard I of England": ["Richard the Lionheart"],
    "Louis XIV of France": ["the Sun King", "Sun King"],
    "Elizabeth II": ["Queen Elizabeth", "Queen Elizabeth II"],
    "Elizabeth I of England": ["Queen Elizabeth I"],
    "Victoria": ["Queen Victoria"],
    "Mary I": ["Mary Tudor", "Bloody Mary"],
    "Mary, Queen of Scots": ["Mary Queen of Scots"],
    "Diana, Princess of Wales": ["Princess Diana", "Lady Diana", "Princess Di"],
    "Prince Philip, Duke of Edinburgh": ["Prince Philip"],
    "Arthur Wellesley, 1st Duke of Wellington": ["Wellington", "Duke of Wellington"],
    "Armand-Jean du Plessis, duc de Richelieu": ["Richelieu", "Cardinal Richelieu"],
    "Robert Baden-Powell, 1st Baron Baden-Powell": ["Baden-Powell"],
    "Martin Luther King Jr.": ["Martin Luther King", "MLK"],
    "The Buddha": ["Buddha", "Gautama Buddha", "Siddhartha Gautama"],
    "Maimonides": ["Moshe ben Maimon"],
    "Augustine of Hippo": ["Saint Augustine", "St Augustine"],
    "Francis of Assisi": ["Saint Francis", "St Francis"],
    "Paul the Apostle": ["Saint Paul", "St Paul"],
    "Saint Peter": ["Peter", "St Peter"],
    "Saint Nicholas": ["St Nicholas"],
    "Teresa of Ávila": ["Saint Teresa"],
    "Thomas Aquinas": ["Aquinas"],
    "Joan of Arc": ["Jeanne d'Arc"],
    "Eva Perón": ["Evita"],
    "Tutankhamun": ["King Tut", "Tutankhamen"],
    "Moctezuma II": ["Montezuma", "Moctezuma"],
    "Túpac Amaru II": ["Tupac Amaru"],
    "Haile Selassie I": ["Haile Selassie"],
    "Menelik II": ["Menelik", "Menilek II"],
    "Kamehameha I": ["Kamehameha"],
    "Mehmed II": ["Mehmed the Conqueror"],
    "Ho Chi Minh": ["Uncle Ho"],
    "Archduke Franz Ferdinand": ["Franz Ferdinand"],
    "Baruch Spinoza": ["Spinoza", "Benedictus de Spinoza"],
    "Banjo Paterson": ["Andrew Barton Paterson"],
    "Dick Cheney": ["Richard Cheney"],
    "J. J. Thomson": ["Joseph John Thomson"],
    "Clement of Rome": ["Pope Clement I", "Clement"],
    "Miguel Hidalgo y Costilla": ["Miguel Hidalgo"],
    "Qin Shi Huang": ["Qin Shi Huangdi", "the First Emperor"],
    "Emperor Meiji": ["Meiji"],
    "Empress Dowager Cixi": ["Cixi"],
    "Tokugawa Ieyasu": ["Tokugawa"],
    "Murasaki Shikibu": ["Lady Murasaki"],
    "Li Bai": ["Li Po"],
    "Shaka Zulu": ["Shaka"],
    "Malcolm X": ["Malcolm"],
    "Julius Caesar": ["Caesar"],
    "Pope Francis": ["Francis"],
    "Mustafa Kemal Atatürk": ["Kemal Atatürk"],
    "Ludwig van Beethoven": ["Beethoven"],
    "Wolfgang Amadeus Mozart": ["Mozart"],
}


def apply(people=None):
    data = people if people is not None else json.loads(DATA.read_text(encoding="utf8"))
    names = {p["name"] for p in data}
    missing = [n for n in ALSO if n not in names]
    if missing:
        print("people_aliases: not in the data:", ", ".join(missing))
    for p in data:  # (added to any the build gives: tools/build_people.py's hand-added people)
        if p["name"] in ALSO:
            p["also"] = list(dict.fromkeys(p.get("also", []) + ALSO[p["name"]]))
    if people is None:
        DATA.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf8")
        print(f"people_aliases: {sum(1 for p in data if 'also' in p)} people with other names")
    return data


if __name__ == "__main__":
    apply()
