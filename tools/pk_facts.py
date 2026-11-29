"""Pakistan's 4 provinces, Islamabad Capital Territory, Gilgit-Baltistan and Azad Kashmir (Pakistan_plan.md): the config
for tools/build_country.py and the Learning card facts. Card fact fields: see tools/at_facts.py; Pakistan's own three:
lang (main language), geo (a river or mountain range), site (an ancient site). Written from general knowledge and the
downloaded Wikipedia articles (tools/downloads/pk/wiki/); facts not found are left out. Local names in Urdu.
Shapes: Natural Earth's 8, with the former Federally Administered Tribal Areas merged into Khyber Pakhtunkhwa (2018).
Gilgit-Baltistan and Azad Kashmir are governed by Pakistan and claimed by India: parts (the governing side's map, as
Dokdo on South Korea's), with the dispute added to their cards and the Line of Control dotted by the disputes layer.
Populations: the 2023 census (Pakistan Bureau of Statistics; Gilgit-Baltistan and Azad Kashmir from the same census as
published by their governments); they add up to 247,541,947. Areas: the articles. Games 5 and 6 use the flags of the
four provinces and Azad Kashmir; Islamabad and Gilgit-Baltistan have none and sit those games out.
"""

A3, A2 = "PAK", "PK"
CONT = "Asia"
WINDOW = (55.0, 21.0, 82.0, 39.0)     # Pakistan and its neighbours, with room for a tall phone screen
DETAIL = (60.8, 23.6, 77.9, 37.1)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Pakistan Bureau of Statistics, 2023 census", "2023", 247541947
MERGE = {"KP": ["KP", "TA"]}          # the tribal areas, part of Khyber Pakhtunkhwa since 2018
CAP_LL = {"Muzaffarabad": [73.471, 34.370]}

PARTS = {
    "PB": dict(name="Punjab", names=["Punjab, Pakistan", "Panjab", "Punjab Province"], capital="Lahore", pop=127688922, area=205344, kind="Province"),
    "SD": dict(name="Sindh", names=["Sind", "Sindh Province"], capital="Karachi", pop=55696147, area=140914, kind="Province"),
    "KP": dict(name="Khyber Pakhtunkhwa", names=["KPK", "KP", "Khyber-Pakhtunkhwa", "North-West Frontier Province", "NWFP"], capital="Peshawar",
               pop=40856097, area=101741, kind="Province"),
    "BA": dict(name="Balochistan", names=["Baluchistan", "Balochistan Province"], capital="Quetta", pop=14894402, area=347190, kind="Province"),
    "IS": dict(name="Islamabad Capital Territory", names=["Islamabad", "ICT", "Federal Capital Territory"], capital="Islamabad", pop=2363863, area=907,
               kind="Federal territory"),
    "GB": dict(name="Gilgit-Baltistan", names=["Gilgit Baltistan", "Northern Areas", "GB"], capital="Gilgit", pop=1709049, area=72496,
               kind="Administrative territory (disputed)"),
    "JK": dict(name="Azad Kashmir", names=["Azad Jammu and Kashmir", "AJK", "Azad Jammu & Kashmir", "Pakistan-administered Kashmir"], capital="Muzaffarabad",
               pop=4333467, area=13297, kind="Self-governing territory (disputed)"),
}

FACTS = {
    "PB": dict(local="پنجاب", dialect="Punjabi and Saraiki", dish="Saag and makki di roti, and Lahori nihari", drink="Lassi", festival="Basant, the kite festival (Lahore)",
               river="The Indus and its five tributaries: the Jhelum, Chenab, Ravi, Sutlej and Beas ('Punjab' means five waters)",
               landmark="The Badshahi Mosque and Lahore Fort", unesco="Lahore Fort and the Shalimar Gardens; the Taxila ruins; Rohtas Fort",
               person="Allama Iqbal (poet, born in Sialkot)", known="Pakistan's most populous province: Lahore, wheat and cotton", company="Sialkot's footballs, made for World Cups",
               lang="Punjabi", geo="The Salt Range, with the Khewra salt mine", site="Harappa, a city of the Indus Valley Civilisation, and Taxila (Gandhara)"),
    "SD": dict(local="سندھ", dish="Sindhi biryani", festival="Sufi gatherings (urs) at Sehwan Sharif's shrine of Lal Shahbaz Qalandar", river="Indus",
               landmark="The Mazar-e-Quaid, Jinnah's mausoleum in Karachi", unesco="Mohenjo-daro; the Makli Necropolis at Thatta",
               person="Muhammad Ali Jinnah (Pakistan's founder, born in Karachi)", known="Karachi, Pakistan's largest city and port, and the Indus delta",
               company="Pakistan International Airlines and the Port of Karachi", city="Karachi", lang="Sindhi (and Urdu in Karachi)", geo="The Indus and the Thar Desert",
               site="Mohenjo-daro, the greatest city of the Indus Valley Civilisation"),
    "KP": dict(local="خیبر پختونخوا", dish="Chapli kebab (Peshawar)", drink="Kahwa (green tea)", river="Indus, Swat and Kabul rivers",
               high="Tirich Mir (7,708 m), the highest peak of the Hindu Kush", wonder="The Swat valley, 'the Switzerland of Asia'", landmark="The Khyber Pass",
               unesco="The Buddhist ruins of Takht-i-Bahi", person="Malala Yousafzai (Nobel Peace Prize laureate, born in Mingora, Swat)",
               known="The Khyber Pass, Pashtun culture and the Swat valley", lang="Pashto", geo="The Hindu Kush", site="Takht-i-Bahi and Gandhara's Buddhist monasteries"),
    "BA": dict(local="بلوچستان", dialect="Balochi, Brahui and Pashto", dish="Sajji (roast lamb)", wonder="Hingol National Park and the Princess of Hope rock",
               landmark="Gwadar port", known="Pakistan's largest and least populous province: deserts, gas and the Makran coast",
               company="Sui gas field (Pakistan's largest)", lang="Balochi", geo="The Makran coast and the Sulaiman Mountains",
               site="Mehrgarh, a farming village of 7000 BC, before the Indus Valley Civilisation"),
    "IS": dict(local="اسلام آباد", landmark="The Faisal Mosque, one of the world's largest", wonder="The Margalla Hills National Park",
               known="The planned capital since the 1960s, below the Margalla Hills", lang="Urdu", geo="The Margalla Hills"),
    "GB": dict(local="گلگت بلتستان", dialect="Shina, Balti, Burushaski and Wakhi", high="K2 (8,611 m), the world's second-highest mountain",
               wonder="K2, Nanga Parbat and the Hunza valley", landmark="Baltit Fort in Hunza and the Karakoram Highway",
               known="The meeting of the Karakoram, Himalaya and Hindu Kush, and Deosai's plains", lang="Shina and Balti",
               geo="The Karakoram, with K2 and the Baltoro Glacier", site="The Sacred Rock of Hunza's carvings and Buddhist rock art along the Karakoram Highway"),
    "JK": dict(local="آزاد جموں و کشمیر", dialect="Pahari-Pothwari and Kashmiri", wonder="The Neelum valley", landmark="Muzaffarabad's Red Fort",
               known="Green valleys along the Line of Control", lang="Pahari-Pothwari (and Urdu)", geo="The Jhelum and Neelum rivers and the Pir Panjal range"),
}
