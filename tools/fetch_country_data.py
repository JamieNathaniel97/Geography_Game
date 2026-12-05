"""Downloads the source data for new country maps into tools/downloads/<code>/ (git-ignored), ready for their build
scripts and plans (jobs/download_new_countries.md).

For each country:
  wikidata.json       every first- (and second-) level division with an ISO 3166-2 code (Wikidata): its kinds,
                      English and local Wikipedia titles, flag and coat of arms files, capital, and whether it's dissolved
  wiki/en/, wiki/<local>/   each division's Wikipedia article (raw wikitext), the sources for the Learning card facts
  wiki/lists/         the country's list articles (census figures, areas, capitals) as raw wikitext
  flags/, coats/      flags and coats of arms from Wikimedia Commons (500 px PNG renders: a standard thumbnail width)
  coast_f.geojson     full-resolution shoreline (GSHHG 2.3.7, level f, about 100 m): land (L1) and lakes (L2), clipped
                      to the country's windows. New country maps use it as standard (PLAN.md, "High-resolution coasts").

  python tools/fetch_country_data.py jp de fr it es ng ar     (all steps)
  python tools/fetch_country_data.py --coast-only mx br        (just the shoreline)
  python tools/fetch_country_data.py --extras jp de fr it es ng ar   (also the card-fact sources: extras.json and
      wiki/lists/, census articles, Nigeria's seals in seals/, the Japanese font in tools/downloads/fonts/)
Re-running skips files already downloaded.
"""
import argparse
import json
import pathlib
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
DL = ROOT / "tools" / "downloads"
UA = {"User-Agent": "GaiaQuestBuild/1.0 (map quiz data build)"}
GSHHG = DL / "uk" / "gshhg-shp-2.3.7.zip"

# code: name, ISO 3166-2 prefix, local Wikipedia language, list articles, windows (lon/lat boxes) for the shoreline
COUNTRIES = {
    "jp": ("Japan", "JP-", "ja", ["Prefectures of Japan", "List of Japanese prefectures by population", "Regions of Japan"],
           [(122, 23.5, 154.5, 46)]),
    "de": ("Germany", "DE-", "de", ["States of Germany"], [(5, 47, 15.5, 55.2)]),
    "fr": ("France", "FR-", "fr", ["Regions of France", "Departments of France", "List of French departments by population"],
           [(-5.5, 41.2, 10, 51.2), (-61.9, 15.8, -60.9, 16.6), (-61.3, 14.3, -60.7, 15),
            (-54.7, 2, -51.5, 5.9), (55.1, -21.5, 56, -20.8), (44.9, -13.1, 45.4, -12.5)]),
    "it": ("Italy", "IT-", "it", ["Regions of Italy", "Provinces of Italy"], [(6.5, 35.4, 18.6, 47.1)]),
    "es": ("Spain", "ES-", "es", ["Autonomous communities of Spain", "Provinces of Spain"],
           [(-9.4, 35.1, 4.4, 43.9), (-18.3, 27.5, -13.3, 29.5)]),
    "ng": ("Nigeria", "NG-", None, ["States of Nigeria"], [(2.6, 4.2, 14.7, 13.9)]),
    "ar": ("Argentina", "AR-", "es", ["Provinces of Argentina"], [(-73.6, -55.1, -53.6, -21.7)]),
    # not built yet: high-resolution shoreline only (their other data was fetched before)
    "mx": ("Mexico", None, None, [], [(-118.5, 14.4, -86.6, 32.8)]),
    "br": ("Brazil", None, None, [], [(-74.1, -33.8, -28.6, 5.4)]),
    # overnight_v2 (2026-11-18); the local language can be a list (Belgium: Dutch and French)
    "at": ("Austria", "AT-", "de", ["States of Austria"], [(9.3, 46.3, 17.3, 49.1)]),
    "nl": ("Netherlands", "NL-", "nl", ["Provinces of the Netherlands"], [(3.1, 50.6, 7.4, 53.7)]),
    "pl": ("Poland", "PL-", "pl", ["Voivodeships of Poland"], [(13.9, 48.9, 24.3, 55.0)]),
    "cz": ("Czechia", "CZ-", "cs", ["Regions of the Czech Republic"], [(11.9, 48.5, 18.9, 51.1)]),
    "be": ("Belgium", "BE-", ["nl", "fr"], ["Provinces of Belgium", "Communities, regions and language areas of Belgium"],
           [(2.4, 49.4, 6.5, 51.6)]),
    # overnight_v3 (2026-11-18)
    "ch": ("Switzerland", "CH-", ["de", "fr", "it"], ["Cantons of Switzerland"], [(5.8, 45.7, 10.6, 47.9)]),
    "pt": ("Portugal", "PT-", "pt", ["Districts of Portugal"],
           [(-9.6, 36.8, -6.1, 42.2), (-31.4, 36.8, -24.9, 39.8), (-17.4, 32.3, -16.2, 33.2), (-16.2, 29.9, -15.8, 30.2)]),
    "se": ("Sweden", "SE-", "sv", ["Counties of Sweden"], [(10.8, 55.2, 24.3, 69.2)]),
    "za": ("South Africa", "ZA-", None, ["Provinces of South Africa"], [(16.3, -35.0, 33.0, -22.0)]),
    "nz": ("New Zealand", "NZ-", None, ["Regions of New Zealand"], [(166.0, -47.5, 178.8, -34.2), (-177.0, -44.5, -175.9, -43.5)]),
    "co": ("Colombia", "CO-", "es", ["Departments of Colombia"], [(-79.2, -4.3, -66.8, 12.6), (-81.8, 12.4, -81.3, 13.5)]),
    # overnight_v4 (2026-11-18)
    "cl": ("Chile", "CL-", "es", ["Regions of Chile"],
           [(-76.0, -56.2, -66.3, -17.4), (-109.5, -27.3, -109.2, -27.0), (-80.9, -34.0, -78.7, -33.5)]),
    "my": ("Malaysia", "MY-", "ms", ["States and federal territories of Malaysia"], [(99.5, 0.8, 119.5, 7.5)]),
    "kr": ("South Korea", "KR-", "ko", ["Provinces of South Korea", "Administrative divisions of South Korea"], [(124.5, 33.0, 132.0, 38.7)]),
    "pe": ("Peru", "PE-", "es", ["Regions of Peru"], [(-81.5, -18.5, -68.6, 0.1)]),
    "eg": ("Egypt", "EG-", "ar", ["Governorates of Egypt"], [(24.6, 21.5, 37.1, 31.8)]),
    # overnight_v5 (Nordic and Baltic)
    "no": ("Norway", "NO-", "no", ["Counties of Norway"], [(4.0, 57.8, 31.5, 71.3)]),
    "dk": ("Denmark", "DK-", "da", ["Regions of Denmark"], [(7.9, 54.5, 15.3, 57.8)]),
    "fi": ("Finland", "FI-", ["fi", "sv"], ["Regions of Finland"], [(19.0, 59.7, 31.7, 70.2)]),
    "is": ("Iceland", "IS-", "is", ["Regions of Iceland"], [(-24.6, 63.2, -13.4, 66.6)]),
    "ee": ("Estonia", "EE-", "et", ["Counties of Estonia"], [(21.7, 57.5, 28.3, 59.8)]),
    "lv": ("Latvia", "LV-", "lv", ["Planning regions of Latvia", "Administrative divisions of Latvia"], [(20.9, 55.6, 28.3, 58.1)]),
    "lt": ("Lithuania", "LT-", "lt", ["Counties of Lithuania"], [(20.9, 53.8, 26.9, 56.5)]),
    # overnight_v6 (Southern and Eastern Europe)
    "gr": ("Greece", "GR-", "el", ["Regions of Greece"], [(19.3, 34.7, 29.7, 41.8)]),
    "tr": ("Turkey", "TR-", "tr", ["Provinces of Turkey", "Statistical regions of Turkey", "Geographical regions of Turkey"], [(25.6, 35.8, 44.9, 42.2)]),
    "ua": ("Ukraine", "UA-", "uk", ["Oblasts of Ukraine", "Administrative divisions of Ukraine"], [(22.1, 44.3, 40.3, 52.4)]),
    "ro": ("Romania", "RO-", "ro", ["Counties of Romania"], [(20.2, 43.6, 29.8, 48.3)]),
    "hu": ("Hungary", "HU-", "hu", ["Counties of Hungary"], [(16.1, 45.7, 22.9, 48.6)]),
    # overnight_v7 (Asia)
    "vn": ("Vietnam", "VN-", "vi", ["Provinces of Vietnam", "2025 Vietnamese administrative reform"], [(102.1, 8.4, 109.5, 23.4)]),
    "th": ("Thailand", "TH-", "th", ["Provinces of Thailand", "Regions of Thailand"], [(97.3, 5.6, 105.7, 20.5)]),
    "ph": ("Philippines", "PH-", "tl", ["Regions of the Philippines", "Provinces of the Philippines"], [(116.9, 4.5, 126.7, 21.2)]),
    "id": ("Indonesia", "ID-", "id", ["Provinces of Indonesia"], [(94.9, -11.1, 141.1, 6.1)]),
    "pk": ("Pakistan", "PK-", "ur", ["Administrative units of Pakistan"], [(60.8, 23.6, 77.9, 37.1)]),
    # overnight_v8 (Africa and the Middle East)
    "ma": ("Morocco", "MA-", ["ar", "fr"], ["Regions of Morocco"], [(-17.2, 20.7, -0.9, 36.0)]),
    "ke": ("Kenya", "KE-", "sw", ["Counties of Kenya", "Provinces of Kenya"], [(33.8, -4.8, 42.0, 5.1)]),
    "et": ("Ethiopia", "ET-", "am", ["Regions of Ethiopia"], [(32.9, 3.3, 48.1, 15.0)]),
    "sa": ("Saudi Arabia", "SA-", "ar", ["Regions of Saudi Arabia"], [(34.4, 16.3, 55.7, 32.2)]),
    "ir": ("Iran", "IR-", "fa", ["Provinces of Iran"], [(44.0, 25.0, 63.4, 39.8)]),
    # overnight_v9 (Central Europe and the Balkans)
    "hr": ("Croatia", "HR-", "hr", ["Counties of Croatia"], [(13.4, 42.3, 19.5, 46.6)]),
    "rs": ("Serbia", "RS-", "sr", ["Administrative districts of Serbia", "Statistical regions of Serbia", "Kosovo"], [(18.8, 41.8, 23.1, 46.2)]),
    "bg": ("Bulgaria", "BG-", "bg", ["Provinces of Bulgaria"], [(22.3, 41.2, 28.7, 44.3)]),
    "sk": ("Slovakia", "SK-", "sk", ["Regions of Slovakia"], [(16.8, 47.7, 22.6, 49.7)]),
    "si": ("Slovenia", "SI-", "sl", ["Statistical regions of Slovenia", "Municipalities of Slovenia"], [(13.3, 45.4, 16.7, 46.9)]),
    # overnight_v10 (South America and the Caribbean)
    "ve": ("Venezuela", "VE-", "es", ["States of Venezuela", "Federal Dependencies of Venezuela", "Guayana Esequiba"],
           [(-73.4, 0.6, -59.7, 12.3), (-63.7, 15.6, -63.6, 15.7)]),
    "ec": ("Ecuador", "EC-", "es", ["Provinces of Ecuador"], [(-81.1, -5.1, -75.1, 1.5), (-92.1, -1.5, -89.2, 1.7)]),
    "bo": ("Bolivia", "BO-", "es", ["Departments of Bolivia"], [(-69.7, -23.0, -57.4, -9.6)]),
    "uy": ("Uruguay", "UY-", "es", ["Departments of Uruguay"], [(-58.5, -35.1, -53.0, -30.0)]),
    "cu": ("Cuba", "CU-", "es", ["Provinces of Cuba"], [(-85.5, 19.3, -73.6, 24.4)]),
    # overnight_v11 (South and Central Asia)
    "bd": ("Bangladesh", "BD-", "bn", ["Divisions of Bangladesh", "Districts of Bangladesh"], [(88.0, 20.6, 92.7, 26.7)]),
    "lk": ("Sri Lanka", "LK-", ["si", "ta"], ["Provinces of Sri Lanka", "Districts of Sri Lanka"], [(79.5, 5.9, 82.0, 9.9)]),
    "np": ("Nepal", "NP-", "ne", ["Provinces of Nepal"], [(80.0, 26.3, 88.3, 30.5)]),
    "kz": ("Kazakhstan", "KZ-", ["kk", "ru"], ["Regions of Kazakhstan"], [(46.4, 40.5, 87.4, 55.5)]),
    "uz": ("Uzbekistan", "UZ-", "uz", ["Regions of Uzbekistan"], [(55.9, 37.1, 73.2, 45.6)]),
    # overnight_v12 (Africa)
    "dz": ("Algeria", "DZ-", ["ar", "fr"], ["Provinces of Algeria"], [(-9.2, 18.4, 12.5, 38.0)]),
    "tn": ("Tunisia", "TN-", ["ar", "fr"], ["Governorates of Tunisia"], [(7.5, 30.2, 11.6, 37.6)]),
    "gh": ("Ghana", "GH-", None, ["Regions of Ghana"], [(-3.3, 4.7, 1.3, 11.2)]),
    "tz": ("Tanzania", "TZ-", "sw", ["Regions of Tanzania"], [(29.3, -11.8, 40.5, -0.9)]),
    "cd": ("DR Congo", "CD-", "fr", ["Provinces of the Democratic Republic of the Congo"], [(12.2, -13.5, 31.4, 5.4)]),
    # overnight_v13 (Eastern Europe and the Balkans, 2026-12-02)
    "ba": ("Bosnia and Herzegovina", "BA-", ["bs", "sr", "hr"], ["Cantons of the Federation of Bosnia and Herzegovina", "Political divisions of Bosnia and Herzegovina",
           "Republika Srpska", "Brčko District", "Municipalities of Bosnia and Herzegovina"], [(15.7, 42.5, 19.7, 45.3)]),
    "mk": ("North Macedonia", "MK-", ["mk", "sq"], ["Statistical regions of North Macedonia", "Municipalities of North Macedonia"], [(20.4, 40.8, 23.1, 42.4)]),
    "al": ("Albania", "AL-", "sq", ["Counties of Albania", "Municipalities of Albania"], [(19.2, 39.6, 21.1, 42.7)]),
    "md": ("Moldova", "MD-", ["ro", "ru"], ["Administrative divisions of Moldova", "Districts of Moldova", "Gagauzia", "Transnistria"], [(26.6, 45.4, 30.2, 48.5)]),
    "by": ("Belarus", "BY-", ["be", "ru"], ["Regions of Belarus"], [(23.1, 51.2, 32.8, 56.2)]),
    # overnight_v14 (the Caucasus and the Middle East)
    "ge": ("Georgia", "GE-", "ka", ["Administrative divisions of Georgia (country)", "Abkhazia", "South Ossetia"], [(39.9, 41.0, 46.8, 43.6)]),
    "am": ("Armenia", "AM-", "hy", ["Administrative divisions of Armenia"], [(43.4, 38.8, 46.7, 41.3)]),
    "az": ("Azerbaijan", "AZ-", "az", ["Economic regions of Azerbaijan", "Administrative divisions of Azerbaijan", "Nakhchivan Autonomous Republic"], [(44.7, 38.3, 50.7, 41.95)]),
    "iq": ("Iraq", "IQ-", ["ar", "ckb"], ["Governorates of Iraq", "Kurdistan Region", "Halabja Governorate", "Disputed territories of Northern Iraq"], [(38.7, 29.0, 48.7, 37.4)]),
    "jo": ("Jordan", "JO-", "ar", ["Governorates of Jordan"], [(34.9, 29.1, 39.4, 33.4)]),
    "ae": ("United Arab Emirates", "AE-", "ar", ["Emirates of the United Arab Emirates", "Abu Musa", "Greater and Lesser Tunbs"], [(51.5, 22.6, 56.4, 26.3)]),
    "om": ("Oman", "OM-", "ar", ["Governorates of Oman", "Musandam Governorate", "Madha"], [(51.9, 16.6, 59.9, 26.4)]),
    # overnight_v15 (Central America and the Caribbean)
    "gt": ("Guatemala", "GT-", "es", ["Departments of Guatemala"], [(-92.3, 13.7, -88.2, 17.9)]),
    "hn": ("Honduras", "HN-", "es", ["Departments of Honduras"], [(-89.4, 12.9, -83.1, 17.5)]),
    "cr": ("Costa Rica", "CR-", "es", ["Provinces of Costa Rica", "Cocos Island"], [(-86.0, 8.0, -82.5, 11.25), (-87.2, 5.4, -86.9, 5.65)]),
    "pa": ("Panama", "PA-", "es", ["Provinces of Panama", "Comarcas of Panama", "Naso Tjër Di Comarca"], [(-83.1, 7.1, -77.1, 9.7)]),
    "do": ("Dominican Republic", "DO-", "es", ["Provinces of the Dominican Republic", "Regions of the Dominican Republic"], [(-72.1, 17.4, -68.3, 20.0)]),
    # overnight_v16 (Africa and Asia)
    "ug": ("Uganda", "UG-", None, ["Regions of Uganda", "Districts of Uganda", "Traditional kingdoms of Uganda"], [(29.5, -1.5, 35.1, 4.3)]),
    "mz": ("Mozambique", "MZ-", "pt", ["Provinces of Mozambique"], [(30.2, -26.9, 41.0, -10.4)]),
    "ci": ("Côte d'Ivoire", "CI-", "fr", ["Districts of Ivory Coast", "Regions of Ivory Coast"], [(-8.7, 4.3, -2.4, 10.8)]),
    "mm": ("Myanmar", "MM-", "my", ["Administrative divisions of Myanmar", "States and regions of Myanmar"], [(92.1, 9.5, 101.2, 28.6)]),
    "mn": ("Mongolia", "MN-", "mn", ["Provinces of Mongolia"], [(87.7, 41.5, 119.95, 52.2)]),
    # overnight_v17 (Africa I, 2026-12-04)
    "ao": ("Angola", "AO-", "pt", ["Provinces of Angola", "Cabinda Province", "Icolo e Bengo Province", "Moxico Leste Province"], [(11.6, -18.1, 24.1, -4.3)]),
    "mg": ("Madagascar", "MG-", ["mg", "fr"], ["Regions of Madagascar", "Provinces of Madagascar"], [(43.1, -25.7, 50.6, -11.9)]),
    "zm": ("Zambia", "ZM-", None, ["Provinces of Zambia"], [(21.9, -18.1, 33.8, -8.2)]),
    "cm": ("Cameroon", "CM-", ["fr"], ["Regions of Cameroon", "Anglophone Crisis"], [(8.4, 1.6, 16.2, 13.1)]),
    "sn": ("Senegal", "SN-", ["fr", "wo"], ["Regions of Senegal", "Departments of Senegal", "Casamance"], [(-17.6, 12.2, -11.3, 16.8)]),
    # overnight_v18 (Asia)
    "af": ("Afghanistan", "AF-", ["ps", "fa"], ["Provinces of Afghanistan"], [(60.4, 29.3, 75.0, 38.5)]),
    "kh": ("Cambodia", "KH-", "km", ["Provinces of Cambodia"], [(102.3, 9.9, 107.7, 14.7)]),
    "la": ("Laos", "LA-", "lo", ["Provinces of Laos"], [(100.0, 13.9, 107.7, 22.6)]),
    "tw": ("Taiwan", "TW-", "zh", ["List of administrative divisions of Taiwan", "Kinmen", "Matsu Islands", "Penghu"], [(118.1, 21.8, 122.1, 26.4)]),
    "kg": ("Kyrgyzstan", "KG-", ["ky", "ru"], ["Regions of Kyrgyzstan", "Sokh District", "Shakhimardan", "Vorukh"], [(69.2, 39.1, 80.3, 43.3)]),
    # overnight_v19 (the Americas and Oceania)
    "py": ("Paraguay", "PY-", ["es", "gn"], ["Departments of Paraguay"], [(-62.7, -27.7, -54.2, -19.2)]),
    "ni": ("Nicaragua", "NI-", "es", ["Departments of Nicaragua", "Corn Islands"], [(-87.7, 10.7, -82.6, 15.1)]),
    "sv": ("El Salvador", "SV-", "es", ["Departments of El Salvador", "Municipalities of El Salvador"], [(-90.2, 13.1, -87.6, 14.5)]),
    "ht": ("Haiti", "HT-", ["fr", "ht"], ["Departments of Haiti", "Arrondissements of Haiti", "Navassa Island"], [(-75.1, 17.9, -71.6, 20.1)]),
    "pg": ("Papua New Guinea", "PG-", None, ["Provinces of Papua New Guinea", "Autonomous Region of Bougainville", "2019 Bougainvillean independence referendum"],
           [(140.8, -11.7, 156.0, -0.8)]),
    # overnight_v20 (Africa II)
    "zw": ("Zimbabwe", "ZW-", None, ["Provinces of Zimbabwe"], [(25.2, -22.5, 33.1, -15.6)]),
    "sd": ("Sudan", "SD-", "ar", ["States of Sudan", "Abyei", "Hala'ib Triangle"], [(21.8, 8.6, 38.7, 23.2)]),
    "ml": ("Mali", "ML-", "fr", ["Regions of Mali", "Taoudénit Region", "Ménaka Region"], [(-12.3, 10.1, 4.3, 25.1)]),
    "rw": ("Rwanda", "RW-", ["rw", "fr"], ["Provinces of Rwanda", "Districts of Rwanda"], [(28.8, -2.9, 30.95, -1.0)]),
    "na": ("Namibia", "NA-", None, ["Regions of Namibia"], [(11.7, -29.0, 25.3, -16.9)]),
    # overnight_v21..v33 (the last 80 countries, downloaded from 2026-12-05)
    "ly": ("Libya", "LY-", "ar", ["Districts of Libya"], [(9.3, 19.4, 25.2, 33.3)]),
    "td": ("Chad", "TD-", ["fr", "ar"], ["Provinces of Chad", "Aouzou Strip"], [(13.4, 7.4, 24.1, 23.5)]),
    "ne": ("Niger", "NE-", ["fr", "ha"], ["Regions of Niger"], [(0.1, 11.6, 16.0, 23.6)]),
    "bf": ("Burkina Faso", "BF-", "fr", ["Regions of Burkina Faso", "Provinces of Burkina Faso"], [(-5.6, 9.4, 2.5, 15.1)]),
    "mr": ("Mauritania", "MR-", ["ar", "fr"], ["Regions of Mauritania"], [(-17.1, 14.7, -4.8, 27.3)]),
    "gn": ("Guinea", "GN-", "fr", ["Regions of Guinea", "Prefectures of Guinea"], [(-15.1, 7.1, -7.6, 12.7)]),
    "sl": ("Sierra Leone", "SL-", "en", ["Provinces of Sierra Leone", "Districts of Sierra Leone"], [(-13.4, 6.9, -10.2, 10.0)]),
    "lr": ("Liberia", "LR-", "en", ["Counties of Liberia"], [(-11.5, 4.3, -7.3, 8.6)]),
    "bj": ("Benin", "BJ-", "fr", ["Departments of Benin"], [(0.7, 6.1, 3.9, 12.5)]),
    "tg": ("Togo", "TG-", "fr", ["Regions of Togo"], [(-0.2, 6.0, 1.9, 11.2)]),
    "gm": ("The Gambia", "GM-", "en", ["Subdivisions of the Gambia"], [(-16.9, 13.0, -13.7, 13.9)]),
    "gw": ("Guinea-Bissau", "GW-", "pt", ["Regions of Guinea-Bissau", "Bijagós Archipelago"], [(-16.8, 10.8, -13.6, 12.7)]),
    "cf": ("Central African Republic", "CF-", ["fr", "sg"], ["Prefectures of the Central African Republic"], [(14.4, 2.2, 27.5, 11.1)]),
    "cg": ("Republic of the Congo", "CG-", "fr", ["Departments of the Republic of the Congo"], [(11.1, -5.1, 18.7, 3.8)]),
    "ga": ("Gabon", "GA-", "fr", ["Provinces of Gabon"], [(8.6, -4.0, 14.6, 2.4)]),
    "gq": ("Equatorial Guinea", "GQ-", ["es", "fr"], ["Provinces of Equatorial Guinea", "Annobón"], [(8.3, 0.9, 11.4, 3.9), (5.5, -1.5, 5.7, -1.3)]),
    "bi": ("Burundi", "BI-", ["fr", "rn"], ["Provinces of Burundi"], [(28.9, -4.5, 30.9, -2.3)]),
    "ss": ("South Sudan", "SS-", "en", ["States of South Sudan", "Abyei", "Ilemi Triangle"], [(23.4, 3.4, 36.0, 12.3)]),
    "so": ("Somalia", "SO-", ["so", "ar"], ["Regions of Somalia", "Federal Member States of Somalia", "Somaliland"], [(40.9, -1.7, 51.5, 12.0)]),
    "er": ("Eritrea", "ER-", ["ti", "ar"], ["Regions of Eritrea", "Dahlak Archipelago"], [(36.4, 12.3, 43.2, 18.1)]),
    "dj": ("Djibouti", "DJ-", ["fr", "ar"], ["Regions of Djibouti"], [(41.7, 10.9, 43.5, 12.8)]),
    "mw": ("Malawi", "MW-", ["en", "ny"], ["Districts of Malawi", "Regions of Malawi"], [(32.6, -17.2, 35.95, -9.3)]),
    "bw": ("Botswana", "BW-", ["en", "tn"], ["Districts of Botswana"], [(19.9, -27.0, 29.4, -17.7)]),
    "ls": ("Lesotho", "LS-", ["en", "st"], ["Districts of Lesotho"], [(26.9, -30.7, 29.5, -28.5)]),
    "sz": ("Eswatini", "SZ-", ["en", "ss"], ["Regions of Eswatini"], [(30.7, -27.4, 32.2, -25.7)]),
    "cv": ("Cabo Verde", "CV-", "pt", ["Municipalities of Cape Verde", "List of islands of Cape Verde"], [(-25.4, 14.7, -22.6, 17.3)]),
    "st": ("São Tomé and Príncipe", "ST-", "pt", ["Districts of São Tomé and Príncipe", "Príncipe"], [(6.4, -0.1, 7.5, 1.8)]),
    "km": ("Comoros", "KM-", ["fr", "ar"], ["Autonomous islands of the Comoros", "Mayotte"], [(43.1, -12.5, 44.6, -11.3)]),
    "mu": ("Mauritius", "MU-", ["en", "fr"], ["Districts of Mauritius", "Rodrigues", "Agaléga", "Cargados Carajos", "Chagos Archipelago"], [(57.2, -20.6, 57.9, -19.9), (63.2, -19.8, 63.6, -19.6), (56.5, -10.5, 56.8, -10.3), (59.4, -16.9, 59.8, -16.2)]),
    "sc": ("Seychelles", "SC-", ["en", "fr"], ["Districts of Seychelles", "Outer Islands of Seychelles", "Aldabra"], [(55.2, -4.9, 56.0, -3.7), (46.1, -10.2, 56.3, -3.6)]),
    "sy": ("Syria", "SY-", "ar", ["Governorates of Syria", "Golan Heights"], [(35.6, 32.3, 42.4, 37.4)]),
    "lb": ("Lebanon", "LB-", ["ar", "fr"], ["Governorates of Lebanon", "Shebaa Farms"], [(35.0, 33.0, 36.7, 34.7)]),
    "il": ("Israel", "IL-", ["he", "ar"], ["Districts of Israel", "Israeli-occupied territories"], [(34.2, 29.4, 35.95, 33.4)]),
    "ps": ("Palestine", "PS-", "ar", ["Governorates of Palestine", "West Bank", "Gaza Strip"], [(34.2, 31.2, 35.6, 32.6)]),
    "ye": ("Yemen", "YE-", "ar", ["Governorates of Yemen", "Socotra"], [(41.8, 12.1, 54.6, 19.0)]),
    "kw": ("Kuwait", "KW-", "ar", ["Governorates of Kuwait"], [(46.5, 28.5, 48.5, 30.2)]),
    "tm": ("Turkmenistan", "TM-", ["tk", "ru"], ["Regions of Turkmenistan"], [(52.4, 35.1, 66.7, 42.8)]),
    "tj": ("Tajikistan", "TJ-", ["tg", "ru"], ["Regions of Tajikistan", "Gorno-Badakhshan Autonomous Region"], [(67.3, 36.6, 75.2, 41.1)]),
    "kp": ("North Korea", "KP-", "ko", ["Provinces of North Korea"], [(124.1, 37.6, 130.8, 43.1)]),
    "bt": ("Bhutan", "BT-", "dz", ["Districts of Bhutan", "Doklam"], [(88.7, 26.7, 92.2, 28.4)]),
    "tl": ("Timor-Leste", "TL-", ["pt", "tet"], ["Municipalities of East Timor", "Atauro", "Oecusse"], [(124.0, -9.6, 127.4, -8.1)]),
    "me": ("Montenegro", "ME-", ["sr", "sh"], ["Municipalities of Montenegro"], [(18.4, 41.8, 20.4, 43.6)]),
    "xk": ("Kosovo", None, ["sq", "sr"], ["Districts of Kosovo", "Municipalities of Kosovo"], [(20.0, 41.8, 21.8, 43.3)]),
    "cy": ("Cyprus", "CY-", ["el", "tr"], ["Districts of Cyprus", "Northern Cyprus", "Akrotiri and Dhekelia"], [(32.2, 34.5, 34.7, 35.75)]),
    "lu": ("Luxembourg", "LU-", ["lb", "fr", "de"], ["Cantons of Luxembourg", "Communes of Luxembourg"], [(5.7, 49.4, 6.6, 50.2)]),
    "mt": ("Malta", "MT-", "mt", ["Regions of Malta", "Local councils of Malta"], [(14.1, 35.75, 14.6, 36.1)]),
    "ad": ("Andorra", "AD-", "ca", ["Parishes of Andorra"], [(1.4, 42.4, 1.8, 42.7)]),
    "li": ("Liechtenstein", "LI-", "de", ["Municipalities of Liechtenstein"], [(9.45, 47.0, 9.65, 47.3)]),
    "sm": ("San Marino", "SM-", "it", ["Municipalities of San Marino"], [(12.4, 43.89, 12.52, 44.0)]),
    "mc": ("Monaco", "MC-", "fr", ["Wards of Monaco"], [(7.4, 43.72, 7.44, 43.76)]),
    "va": ("Vatican City", None, "it", ["Vatican City", "St. Peter's Basilica", "Vatican Museums", "Vatican Gardens"], [(12.44, 41.9, 12.46, 41.91)]),
    "qa": ("Qatar", "QA-", "ar", ["Municipalities of Qatar"], [(50.7, 24.4, 51.7, 26.2)]),
    "bh": ("Bahrain", "BH-", "ar", ["Governorates of Bahrain", "Hawar Islands"], [(50.3, 25.5, 50.9, 26.4)]),
    "sg": ("Singapore", "SG-", ["en", "zh", "ms", "ta"], ["Regions of Singapore", "Planning Areas of Singapore"], [(103.6, 1.15, 104.1, 1.48)]),
    "bn": ("Brunei", "BN-", "ms", ["Districts of Brunei"], [(114.0, 4.0, 115.4, 5.1)]),
    "mv": ("Maldives", "MV-", "dv", ["Administrative divisions of the Maldives"], [(72.6, -0.8, 73.8, 7.2)]),
    "jm": ("Jamaica", "JM-", "en", ["Parishes of Jamaica"], [(-78.4, 17.7, -76.2, 18.6)]),
    "bs": ("The Bahamas", "BS-", "en", ["Districts of the Bahamas"], [(-79.6, 20.9, -72.7, 27.3)]),
    "tt": ("Trinidad and Tobago", "TT-", "en", ["Regional corporations and municipalities of Trinidad and Tobago", "Tobago"], [(-61.95, 10.0, -60.5, 11.4)]),
    "bz": ("Belize", "BZ-", ["en", "es"], ["Districts of Belize"], [(-89.3, 15.8, -87.4, 18.5)]),
    "gy": ("Guyana", "GY-", "en", ["Regions of Guyana", "Guayana Esequiba"], [(-61.4, 1.1, -56.4, 8.6)]),
    "sr": ("Suriname", "SR-", "nl", ["Districts of Suriname"], [(-58.1, 1.8, -53.9, 6.1)]),
    "ag": ("Antigua and Barbuda", "AG-", "en", ["Parishes of Antigua and Barbuda", "Barbuda", "Redonda"], [(-62.4, 16.9, -61.6, 17.8)]),
    "bb": ("Barbados", "BB-", "en", ["Parishes of Barbados"], [(-59.7, 13.0, -59.4, 13.4)]),
    "dm": ("Dominica", "DM-", ["en", "fr"], ["Parishes of Dominica"], [(-61.5, 15.2, -61.2, 15.65)]),
    "gd": ("Grenada", "GD-", "en", ["Parishes of Grenada", "Carriacou and Petite Martinique"], [(-61.85, 11.95, -61.35, 12.55)]),
    "kn": ("Saint Kitts and Nevis", "KN-", "en", ["Parishes of Saint Kitts and Nevis"], [(-62.9, 17.05, -62.5, 17.45)]),
    "lc": ("Saint Lucia", "LC-", ["en", "fr"], ["Quarters of Saint Lucia"], [(-61.1, 13.7, -60.85, 14.15)]),
    "vc": ("Saint Vincent and the Grenadines", "VC-", "en", ["Parishes of Saint Vincent and the Grenadines", "Grenadines"], [(-61.5, 12.5, -61.1, 13.4)]),
    "fj": ("Fiji", "FJ-", ["en", "fj", "hif"], ["Provinces of Fiji", "Divisions of Fiji", "Rotuma"], [(176.8, -19.3, 180.0, -15.6), (-180.0, -19.3, -178.2, -15.6), (176.9, -12.6, 177.2, -12.4)]),
    "sb": ("Solomon Islands", "SB-", "en", ["Provinces of the Solomon Islands"], [(155.4, -12.4, 170.4, -6.5)]),
    "vu": ("Vanuatu", "VU-", ["en", "fr", "bi"], ["Provinces of Vanuatu"], [(166.5, -20.3, 170.3, -13.0)]),
    "ws": ("Samoa", "WS-", "sm", ["Districts of Samoa"], [(-172.85, -14.1, -171.35, -13.4)]),
    "to": ("Tonga", "TO-", "to", ["Administrative divisions of Tonga"], [(-176.3, -22.4, -173.6, -15.5)]),
    "ki": ("Kiribati", "KI-", ["en", "gil"], ["Islands of Kiribati", "Gilbert Islands", "Phoenix Islands", "Line Islands"], [(172.6, -2.7, 177.0, 3.4), (-175.0, -5.0, -170.6, -2.6), (-162.4, -11.5, -150.1, 6.0)]),
    "mh": ("Marshall Islands", "MH-", ["en", "mh"], ["Municipalities of the Marshall Islands", "Ratak Chain", "Ralik Chain"], [(160.7, 4.5, 172.2, 14.7)]),
    "fm": ("Micronesia", "FM-", "en", ["Administrative divisions of the Federated States of Micronesia"], [(137.3, 0.9, 163.1, 10.1)]),
    "nr": ("Nauru", "NR-", ["en", "na"], ["Districts of Nauru"], [(166.89, -0.56, 166.96, -0.49)]),
    "pw": ("Palau", "PW-", "en", ["States of Palau"], [(131.1, 2.9, 134.8, 8.2)]),
    "tv": ("Tuvalu", "TV-", "en", ["Islands of Tuvalu"], [(176.0, -10.8, 179.9, -5.6)]),
}


def get_json(url, tries=6):
    for a in range(tries):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120))
        except Exception as e:
            print("   retry", str(e)[:80])
            time.sleep(20 * (a + 1))
    raise SystemExit("gave up: " + url[:120])


# Countries whose current parts have no ISO 3166-2 codes: the parts are picked by their Wikidata class instead, keyed by
# the prefix and their Wikidata id. Madagascar: ISO still lists the 6 provinces abolished in 2009, not the 23 regions.
WD_CLASS = {"MG-": "Q971831"}


def wikidata(prefix):
    sel = (f'?item wdt:P31 wd:{WD_CLASS[prefix]} . OPTIONAL {{ ?item wdt:P300 ?iso0 }} BIND(CONCAT("{prefix}", STRAFTER(STR(?item), "entity/")) AS ?iso)'
           if prefix in WD_CLASS else f'?item wdt:P300 ?iso . FILTER(STRSTARTS(?iso, "{prefix}"))')
    q = f'''SELECT ?item ?iso ?label ?kindLabel ?en ?local ?flag ?coa ?capLabel ?end WHERE {{
      {sel}
      OPTIONAL {{ ?item wdt:P31 ?kind }} OPTIONAL {{ ?item wdt:P41 ?flag }} OPTIONAL {{ ?item wdt:P94 ?coa }}
      OPTIONAL {{ ?item wdt:P36 ?cap }} OPTIONAL {{ ?item wdt:P576 ?end }}
      OPTIONAL {{ ?en schema:about ?item ; schema:isPartOf <https://en.wikipedia.org/> }}
      OPTIONAL {{ ?local schema:about ?item ; schema:isPartOf ?site . ?site wikibase:wikiGroup "wikipedia" .
                 FILTER(?site != <https://en.wikipedia.org/>) }}
      ?item rdfs:label ?label . FILTER(LANG(?label) = "en")
      SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en". }}
    }}'''
    rows = get_json("https://query.wikidata.org/sparql?format=json&query=" + urllib.parse.quote(q))["results"]["bindings"]
    out = {}
    for r in rows:
        v = lambda k: r[k]["value"] if k in r else None
        d = out.setdefault(v("iso"), {"iso": v("iso"), "qid": v("item").rsplit("/", 1)[1], "name": v("label"), "kinds": set(),
                                      "en": None, "local": {}, "flag": None, "coa": None, "capital": set(), "dissolved": False})
        if v("kindLabel"): d["kinds"].add(v("kindLabel"))
        if v("en"): d["en"] = urllib.parse.unquote(v("en").rsplit("/wiki/", 1)[1]).replace("_", " ")
        if v("local"):
            host = urllib.parse.urlparse(v("local")).netloc.split(".")[0]
            d["local"][host] = urllib.parse.unquote(v("local").rsplit("/wiki/", 1)[1]).replace("_", " ")
        if v("flag") and not d["flag"]: d["flag"] = urllib.parse.unquote(v("flag").rsplit("/", 1)[1])
        if v("coa") and not d["coa"]: d["coa"] = urllib.parse.unquote(v("coa").rsplit("/", 1)[1])
        if v("capLabel"): d["capital"].add(v("capLabel"))
        if v("end"): d["dissolved"] = True
    for d in out.values():
        d["kinds"] = sorted(d["kinds"]); d["capital"] = sorted(d["capital"])
    return dict(sorted(out.items()))


def articles(host, titles, folder):
    folder.mkdir(parents=True, exist_ok=True)
    todo = [t for t in titles if t and not (folder / (t.replace("/", "_").replace(":", "_") + ".wiki")).exists()]
    for i in range(0, len(todo), 20):
        q = urllib.parse.urlencode({"action": "query", "prop": "revisions", "rvprop": "content", "rvslots": "main", "format": "json",
                                    "redirects": 1, "titles": "|".join(todo[i:i + 20])})
        data = get_json(f"https://{host}/w/api.php?" + q)["query"]
        back = {}
        for n in data.get("normalized", []) + data.get("redirects", []):
            back[n["to"]] = back.get(n["from"], n["from"])
        for p in data.get("pages", {}).values():
            if "revisions" in p:
                t = back.get(p["title"], p["title"])
                (folder / (t.replace("/", "_").replace(":", "_") + ".wiki")).write_text(p["revisions"][0]["slots"]["main"]["*"], encoding="utf8")
        time.sleep(3)
    return len(list(folder.glob("*.wiki")))


def image(fname, dest):
    """A Commons file as a 500 px render (a standard thumbnail width: others are refused). Paced at one every 2.5 s;
    a 429 (too many requests) waits as long as Commons' Retry-After header says (usually 10 minutes), then tries again."""
    if dest.exists():
        return True
    url = "https://commons.wikimedia.org/wiki/Special:FilePath/" + urllib.parse.quote(fname.replace(" ", "_")) + "?width=500"
    for a in range(3):
        try:
            data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
            time.sleep(2.5)
            return True
        except urllib.error.HTTPError as e:
            if e.code == 404:
                print("   missing on Commons:", fname)
                return False
            if e.code == 429:
                wait = min(int(e.headers.get("Retry-After") or 600), 900) + 5
                print(f"   Commons asks to wait {wait} s")
                time.sleep(wait)
            else:
                time.sleep(10 * (a + 1))
        except Exception:
            time.sleep(10 * (a + 1))
    print("   FAILED", fname)
    return False


def coast(code, windows):
    import geopandas as gpd
    import pandas as pd
    out = DL / code / "coast_f.geojson"
    if out.exists():
        return
    parts = []
    for level in ("L1", "L2"):
        for w in windows:
            g = gpd.read_file(f"zip://{GSHHG}!GSHHS_shp/f/GSHHS_f_{level}.shp", bbox=w)
            if len(g):
                g = g.clip(w)
                g["level"] = {"L1": "land", "L2": "lake"}[level]
                parts.append(g[["level", "geometry"]])
    out.parent.mkdir(parents=True, exist_ok=True)
    gpd.GeoDataFrame(pd.concat(parts, ignore_index=True), crs=4326).to_file(out, driver="GeoJSON")
    print(f"   coast: {out.relative_to(ROOT)} ({out.stat().st_size // 1024} KB)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("codes", nargs="+")
    ap.add_argument("--coast-only", action="store_true")
    ap.add_argument("--extras", action="store_true", help="also the card-fact sources, census articles, Nigeria's seals, the Japanese font")
    ap.add_argument("--no-images", action="store_true", help="skip the flags and coats of arms (fetch them later: Commons throttles)")
    ap.add_argument("--census", action="store_true", help="only census.json: every dated population of each part and the country (Wikidata)")
    a = ap.parse_args()
    for code in a.codes:
        name, prefix, lang, lists, windows = COUNTRIES[code]
        print(f"== {name}")
        if a.census:
            census(code)
            continue
        coast(code, windows)
        if a.coast_only or not prefix:
            continue
        d = DL / code
        wd_file = d / "wikidata.json"
        if wd_file.exists():
            parts = json.loads(wd_file.read_text(encoding="utf8"))
        else:
            parts = wikidata(prefix)
            wd_file.write_text(json.dumps(parts, ensure_ascii=False, indent=1), encoding="utf8")
        live = [p for p in parts.values() if not p["dissolved"]]
        print(f"   {len(parts)} divisions with ISO codes ({len(live)} current)")
        articles("en.wikipedia.org", lists, d / "wiki" / "lists")
        n_en = articles("en.wikipedia.org", [p["en"] for p in live], d / "wiki" / "en")
        msg = f"   articles: {n_en} English"
        for lg in ([lang] if isinstance(lang, str) else lang or []):
            n_loc = articles(f"{lg}.wikipedia.org", [p["local"].get(lg) for p in live], d / "wiki" / lg)
            msg += f", {n_loc} {lg}"
        print(msg)
        if not a.no_images:
            nf = sum(image(p["flag"], d / "flags" / f'{p["iso"]}.png') for p in live if p["flag"])
            nc = sum(image(p["coa"], d / "coats" / f'{p["iso"]}.png') for p in live if p["coa"])
            print(f"   images: {nf} flags, {nc} coats of arms")
        if a.extras:
            extras(code, live)


# ----- census: every dated population figure (P1082 with its P585 date) of each current part and of the country, from
# Wikidata, which records the statistics office's figures. The build picks the newest date every part has and checks
# that the parts add up to the country's figure for that date.
COUNTRY_QID = {"at": "Q40", "nl": "Q55", "pl": "Q36", "cz": "Q213", "be": "Q31",
               "ch": "Q39", "pt": "Q45", "se": "Q34", "za": "Q258", "nz": "Q664", "co": "Q739",
               "cl": "Q298", "my": "Q833", "kr": "Q884", "pe": "Q419", "eg": "Q79",
               "no": "Q20", "dk": "Q35", "fi": "Q33", "is": "Q189", "ee": "Q191", "lv": "Q211", "lt": "Q37",
               "gr": "Q41", "tr": "Q43", "ua": "Q212", "ro": "Q218", "hu": "Q28",
               "vn": "Q881", "th": "Q869", "ph": "Q928", "id": "Q252", "pk": "Q843",
               "ma": "Q1028", "ke": "Q114", "et": "Q115", "sa": "Q851", "ir": "Q794",
               "hr": "Q224", "rs": "Q403", "bg": "Q219", "sk": "Q214", "si": "Q215",
               "ve": "Q717", "ec": "Q736", "bo": "Q750", "uy": "Q77", "cu": "Q241",
               "bd": "Q902", "lk": "Q854", "np": "Q837", "kz": "Q232", "uz": "Q265",
               "dz": "Q262", "tn": "Q948", "gh": "Q117", "tz": "Q924", "cd": "Q974",
               "ba": "Q225", "mk": "Q221", "al": "Q222", "md": "Q217", "by": "Q184",
               "ge": "Q230", "am": "Q399", "az": "Q227", "iq": "Q796", "jo": "Q810", "ae": "Q878", "om": "Q842",
               "gt": "Q774", "hn": "Q783", "cr": "Q800", "pa": "Q804", "do": "Q786",
               "ug": "Q1036", "mz": "Q1029", "ci": "Q1008", "mm": "Q836", "mn": "Q711",
               "ao": "Q916", "mg": "Q1019", "zm": "Q953", "cm": "Q1009", "sn": "Q1041",
               "af": "Q889", "kh": "Q424", "la": "Q819", "tw": "Q865", "kg": "Q813",
               "py": "Q733", "ni": "Q811", "sv": "Q792", "ht": "Q790", "pg": "Q691",
               "zw": "Q954", "sd": "Q1049", "ml": "Q912", "rw": "Q1037", "na": "Q1030",
               "ly": "Q1016", "td": "Q657", "ne": "Q1032", "bf": "Q965", "mr": "Q1025", "gn": "Q1006", "sl": "Q1044", "lr": "Q1014", "bj": "Q962", "tg": "Q945", "gm": "Q1005", "gw": "Q1007", "cf": "Q929", "cg": "Q971", "ga": "Q1000", "gq": "Q983", "bi": "Q967", "ss": "Q958", "so": "Q1045", "er": "Q986", "dj": "Q977", "mw": "Q1020", "bw": "Q963", "ls": "Q1013", "sz": "Q1050", "cv": "Q1011", "st": "Q1039", "km": "Q970", "mu": "Q1027", "sc": "Q1042", "sy": "Q858", "lb": "Q822", "il": "Q801", "ps": "Q219060", "ye": "Q805", "kw": "Q817", "tm": "Q874", "tj": "Q863", "kp": "Q423", "bt": "Q917", "tl": "Q574", "me": "Q236", "xk": "Q1246", "cy": "Q229", "lu": "Q32", "mt": "Q233", "ad": "Q228", "li": "Q347", "sm": "Q238", "mc": "Q235", "va": "Q237", "qa": "Q846", "bh": "Q398", "sg": "Q334", "bn": "Q921", "mv": "Q826", "jm": "Q766", "bs": "Q778", "tt": "Q754", "bz": "Q242", "gy": "Q734", "sr": "Q730", "ag": "Q781", "bb": "Q244", "dm": "Q784", "gd": "Q769", "kn": "Q763", "lc": "Q760", "vc": "Q757", "fj": "Q712", "sb": "Q685", "vu": "Q686", "ws": "Q683", "to": "Q678", "ki": "Q710", "mh": "Q709", "fm": "Q702", "nr": "Q697", "pw": "Q695", "tv": "Q672"}


def census(code):
    d = DL / code
    if not (d / "wikidata.json").exists():  # (no ISO subdivision codes: Kosovo, the Vatican; the build finds its figures)
        print("   census: no parts list (no ISO codes): skipped"); return
    parts = json.loads((d / "wikidata.json").read_text(encoding="utf8"))
    qids = {p["qid"]: iso for iso, p in parts.items() if not p["dissolved"]}
    qids[COUNTRY_QID[code]] = "total"
    vals = " ".join("wd:" + q for q in qids)
    q = f"""SELECT ?item ?pop ?date ?methodLabel WHERE {{ VALUES ?item {{ {vals} }}
      ?item p:P1082 ?st . ?st ps:P1082 ?pop . OPTIONAL {{ ?st pq:P585 ?date }} OPTIONAL {{ ?st pq:P459 ?method }}
      SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en". }} }}"""
    rows = get_json("https://query.wikidata.org/sparql?format=json&query=" + urllib.parse.quote(q))["results"]["bindings"]
    out = {}
    for r in rows:
        iso = qids[r["item"]["value"].rsplit("/", 1)[1]]
        date = r.get("date", {}).get("value", "")[:10]
        out.setdefault(iso, {})[date] = {"pop": int(float(r["pop"]["value"])), "method": r.get("methodLabel", {}).get("value", "")}
    (d / "census.json").write_text(json.dumps(out, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf8")
    print(f"   census: {len(out)} items with population figures")


# ----- extras: the sources for the chosen card facts (jobs/download_new_countries.md, "Still to fetch") -----
# Each entry is a search: the best-matching English Wikipedia article is saved in wiki/lists/ (titles move; a search
# finds the current one). The census entry is the article with the national total for the census year used.
EXTRAS = {
    "jp": ["Demographics of Japan", "Prefectural symbols of Japan", "Yuru-chara", "Provinces of Japan", "Onsen",
           "Meibutsu", "Traditional crafts of Japan", "Japanese dialects", "List of castles in Japan"],
    "de": ["2022 German census", "German dialects", "List of castles in Germany", "States of the Weimar Republic",
           "List of German football champions", "German wine"],
    "fr": ["Demographics of France", "Provinces of France", "List of French cheeses", "French wine",
           "Languages of France", "2016 reform of regions of France"],
    "it": ["2021 Italian census", "List of Italian products with protected designation of origin", "Italian wine",
           "Italian unification", "Languages of Italy", "Regions of Italy"],
    "es": ["Demographics of Spain", "Languages of Spain", "Spanish cuisine", "Fiestas of Spain", "Crown of Castile",
           "Al-Andalus", "Valencian language", "Basque language", "Galician language"],
    "ng": ["2006 Nigerian census", "List of Nigerian state nicknames", "Traditional rulers of Nigeria",
           "Ethnic groups in Nigeria", "Nigerian cuisine"],
    "ar": ["2022 Argentina census", "Regions of Argentina", "List of football clubs in Argentina",
           "Indigenous peoples in Argentina", "Argentine cuisine"],
    "at": ["Demographics of Austria", "List of ski resorts in Austria", "Austrian cuisine", "Austrian wine",
           "Austrian German", "List of castles in Austria", "List of World Heritage Sites in Austria"],
    "nl": ["Demographics of the Netherlands", "Land reclamation in the Netherlands", "Flevoland", "Dutch cuisine",
           "Dutch Low Saxon", "West Frisian language", "Limburgish", "List of World Heritage Sites in the Netherlands"],
    "pl": ["2021 Polish census", "Partitions of Poland", "Polish cuisine", "Silesian language", "Kashubian language",
           "List of castles in Poland", "List of World Heritage Sites in Poland"],
    "cz": ["2021 Czech census", "Bohemia", "Moravia", "Czech Silesia", "Czech cuisine", "Moravian dialects",
           "List of castles in the Czech Republic", "List of World Heritage Sites in the Czech Republic"],
    "be": ["Demographics of Belgium", "Communities, regions and language areas of Belgium", "Belgian cuisine",
           "Beer in Belgium", "Walloon language", "List of castles in Belgium", "List of World Heritage Sites in Belgium"],
    "ch": ["Demographics of Switzerland", "Cantons of Switzerland", "Swiss cheeses and dairy products", "Swiss chocolate",
           "Languages of Switzerland", "List of World Heritage Sites in Switzerland", "Swiss cuisine"],
    "pt": ["2021 Portuguese census", "Wine regions of Portugal", "Provinces of Portugal", "Portuguese discoveries",
           "Portuguese cuisine", "List of World Heritage Sites in Portugal"],
    "se": ["Demographics of Sweden", "Provinces of Sweden", "Lands of Sweden", "Sápmi", "List of Swedish inventions",
           "Swedish cuisine", "List of World Heritage Sites in Sweden"],
    "za": ["2022 South African census", "Languages of South Africa", "Bantustan", "Provinces of South Africa",
           "List of national parks of South Africa", "South African cuisine", "List of World Heritage Sites in South Africa"],
    "nz": ["2023 New Zealand census", "Iwi", "List of Lord of the Rings filming locations", "Regions of New Zealand",
           "New Zealand cuisine", "List of World Heritage Sites in New Zealand"],
    "co": ["2018 Colombian census", "Natural regions of Colombia", "Music of Colombia", "Colombian cuisine",
           "Coffee production in Colombia", "List of World Heritage Sites in Colombia"],
    "cl": ["Climate of Chile", "Mapuche", "Chilean wine", "Mining in Chile", "Chilean cuisine", "List of World Heritage Sites in Chile"],
    "my": ["Malay rulers", "Demographics of Malaysia", "Malaysian cuisine", "List of World Heritage Sites in Malaysia"],
    "kr": ["Three Kingdoms of Korea", "Korean cuisine", "Kimchi", "Korean dialects", "List of World Heritage Sites in South Korea"],
    "pe": ["Inca Empire", "Quechuan languages", "Peruvian cuisine", "Geography of Peru", "List of World Heritage Sites in Peru"],
    "eg": ["Upper and Lower Egypt", "Egyptian cuisine", "List of World Heritage Sites in Egypt", "Hala'ib Triangle", "Bir Tawil"],
    "no": ["Demographics of Norway", "Fjords of Norway", "Sámi people", "Norwegian cuisine", "List of World Heritage Sites in Norway"],
    "dk": ["Demographics of Denmark", "Viking ship", "Danish design", "Danish cuisine", "List of World Heritage Sites in Denmark"],
    "fi": ["Demographics of Finland", "Finnish sauna", "Sisu", "Finnish cuisine", "Languages of Finland", "List of World Heritage Sites in Finland"],
    "is": ["Demographics of Iceland", "Volcanism of Iceland", "Sagas of Icelanders", "Icelandic cuisine", "List of World Heritage Sites in Iceland"],
    "ee": ["Demographics of Estonia", "Estonian Song Festival", "e-Estonia", "Estonian cuisine", "List of World Heritage Sites in Estonia"],
    "lv": ["Demographics of Latvia", "Dainas", "Historical Latvian lands", "Latvian cuisine", "List of World Heritage Sites in Latvia"],
    "lt": ["Demographics of Lithuania", "Ethnographic regions of Lithuania", "Hill forts in Lithuania", "Lithuanian cuisine", "List of World Heritage Sites in Lithuania"],
    "gr": ["Demographics of Greece", "Greek mythology", "Greek islands", "Greek cuisine", "Mount Athos", "List of World Heritage Sites in Greece"],
    "tr": ["Demographics of Turkey", "Geographical regions of Turkey", "Hittites", "Turkish cuisine", "List of World Heritage Sites in Turkey"],
    "ua": ["Demographics of Ukraine", "Historical regions of Ukraine", "Ukrainian cuisine", "Russian-occupied territories of Ukraine", "List of World Heritage Sites in Ukraine"],
    "ro": ["Demographics of Romania", "Historical regions of Romania", "Painted churches of northern Moldavia", "Romanian cuisine", "List of World Heritage Sites in Romania"],
    "hu": ["Demographics of Hungary", "Wine regions of Hungary", "Thermal baths in Hungary", "Hungarian cuisine", "List of World Heritage Sites in Hungary"],
    "vn": ["Demographics of Vietnam", "Vietnamese cuisine", "Regions of Vietnam", "List of World Heritage Sites in Vietnam"],
    "th": ["Demographics of Thailand", "Regions of Thailand", "Loy Krathong", "Thai cuisine", "List of World Heritage Sites in Thailand"],
    "ph": ["Demographics of the Philippines", "Island groups of the Philippines", "Languages of the Philippines", "Filipino cuisine", "List of World Heritage Sites in the Philippines"],
    "id": ["Demographics of Indonesia", "Ethnic groups in Indonesia", "Batik", "Indonesian cuisine", "List of World Heritage Sites in Indonesia"],
    "pk": ["Demographics of Pakistan", "Languages of Pakistan", "Indus Valley Civilisation", "Gandhara", "Pakistani cuisine", "List of World Heritage Sites in Pakistan"],
    "ma": ["Demographics of Morocco", "Berbers", "Moroccan cuisine", "Western Sahara", "Moroccan Western Sahara Wall", "List of World Heritage Sites in Morocco"],
    "ke": ["Demographics of Kenya", "Ethnic groups in Kenya", "National parks of Kenya", "Provinces of Kenya", "Kenyan cuisine"],
    "et": ["Demographics of Ethiopia", "Ethnic groups in Ethiopia", "Kingdom of Aksum", "Coffee production in Ethiopia", "Ethiopian cuisine", "List of World Heritage Sites in Ethiopia"],
    "sa": ["Demographics of Saudi Arabia", "Holiest sites in Islam", "Saudi Arabian cuisine", "List of World Heritage Sites in Saudi Arabia"],
    "ir": ["Demographics of Iran", "Ethnicities in Iran", "Persepolis", "Persian carpet", "Iranian cuisine", "List of World Heritage Sites in Iran"],
    "hr": ["Demographics of Croatia", "Dalmatia", "Croatian islands", "Plitvice Lakes National Park", "Croatian cuisine", "List of World Heritage Sites in Croatia"],
    "rs": ["Demographics of Serbia", "Vojvodina", "Šumadija", "Serbian Orthodox monasteries", "Serbian cuisine", "List of World Heritage Sites in Serbia"],
    "bg": ["Demographics of Bulgaria", "Bulgarian rose oil", "Rila Monastery", "Thrace", "Bulgarian cuisine", "List of World Heritage Sites in Bulgaria"],
    "sk": ["Demographics of Slovakia", "Castles in Slovakia", "High Tatras", "Slovak cuisine", "List of World Heritage Sites in Slovakia"],
    "si": ["Demographics of Slovenia", "Traditional regions of Slovenia", "Postojna Cave", "Wine regions of Slovenia", "Slovenian cuisine", "List of World Heritage Sites in Slovenia"],
    "ve": ["Demographics of Venezuela", "Angel Falls", "Tepui", "Llanos", "Venezuelan cuisine", "List of World Heritage Sites in Venezuela"],
    "ec": ["Demographics of Ecuador", "Galápagos Islands", "List of volcanoes in Ecuador", "Indigenous peoples in Ecuador", "Ecuadorian cuisine", "List of World Heritage Sites in Ecuador"],
    "bo": ["Demographics of Bolivia", "Salar de Uyuni", "Lake Titicaca", "Languages of Bolivia", "Bolivian cuisine", "List of World Heritage Sites in Bolivia"],
    "uy": ["Demographics of Uruguay", "Candombe", "Uruguayan cuisine", "Gaucho", "List of World Heritage Sites in Uruguay"],
    "cu": ["Demographics of Cuba", "Music of Cuba", "Cuban cigar", "Cuban Revolution", "Guantanamo Bay Naval Base", "Cuban cuisine", "List of World Heritage Sites in Cuba"],
    "bd": ["Demographics of Bangladesh", "List of rivers of Bangladesh", "Sundarbans", "Textile industry in Bangladesh", "Bangladeshi cuisine", "List of World Heritage Sites in Bangladesh"],
    "lk": ["Demographics of Sri Lanka", "Tea production in Sri Lanka", "Ancient cities of Sri Lanka", "Sinhala language", "Sri Lankan cuisine", "List of World Heritage Sites in Sri Lanka"],
    "np": ["Demographics of Nepal", "List of mountains in Nepal", "Ethnic groups in Nepal", "Kalapani territory", "Nepalese cuisine", "List of World Heritage Sites in Nepal"],
    "kz": ["Demographics of Kazakhstan", "Kazakh Steppe", "Mining industry of Kazakhstan", "Baikonur Cosmodrome", "Kazakh cuisine", "List of World Heritage Sites in Kazakhstan"],
    "uz": ["Demographics of Uzbekistan", "Silk Road", "Khanate of Khiva", "Suzani", "Uzbek cuisine", "List of World Heritage Sites in Uzbekistan"],
    "dz": ["Demographics of Algeria", "Kabylia", "Tassili n'Ajjer", "Algerian cuisine", "List of World Heritage Sites in Algeria"],
    "tn": ["Demographics of Tunisia", "Carthage", "Tunisian cuisine", "Olive oil in Tunisia", "List of World Heritage Sites in Tunisia"],
    "gh": ["Demographics of Ghana", "Ashanti Empire", "Cocoa production in Ghana", "Ethnic groups in Ghana", "Ghanaian cuisine", "List of World Heritage Sites in Ghana"],
    "tz": ["Demographics of Tanzania", "Mount Kilimanjaro", "Serengeti National Park", "Zanzibar", "Tanzanian cuisine", "List of World Heritage Sites in Tanzania"],
    "cd": ["Demographics of the Democratic Republic of the Congo", "Languages of the Democratic Republic of the Congo",
           "Mining industry of the Democratic Republic of the Congo", "Congo River", "List of World Heritage Sites in the Democratic Republic of the Congo"],
    "ba": ["Demographics of Bosnia and Herzegovina", "Stari Most", "Mehmed Paša Sokolović Bridge", "Una National Park", "Kravica Waterfall",
           "Ottoman architecture in Bosnia and Herzegovina", "Bosnian cuisine", "List of World Heritage Sites in Bosnia and Herzegovina"],
    "mk": ["Demographics of North Macedonia", "Lake Ohrid", "Macedonian cuisine", "Albanians in North Macedonia", "List of World Heritage Sites in North Macedonia"],
    "al": ["Demographics of Albania", "Albanian Riviera", "Butrint", "Bunkers in Albania", "Albanian cuisine", "List of World Heritage Sites in Albania"],
    "md": ["Demographics of Moldova", "Moldovan wine", "Cricova (winery)", "Gagauz people", "Orheiul Vechi", "Moldovan cuisine"],
    "by": ["Demographics of Belarus", "Białowieża Forest", "Mir Castle Complex", "Brest Fortress", "Belarusian cuisine", "List of World Heritage Sites in Belarus"],
    "ge": ["Demographics of Georgia (country)", "Georgian wine", "Svaneti", "Georgian Orthodox Church", "Georgian cuisine", "List of World Heritage Sites in Georgia"],
    "am": ["Demographics of Armenia", "Mount Ararat", "Lake Sevan", "Khachkar", "Armenian Apostolic Church", "Armenian cuisine", "List of World Heritage Sites in Armenia"],
    "az": ["Demographics of Azerbaijan", "Gobustan National Park", "Mud volcanoes in Azerbaijan", "Mugham", "Azerbaijani rug", "Azerbaijani cuisine",
           "Nagorno-Karabakh", "List of World Heritage Sites in Azerbaijan"],
    "iq": ["Demographics of Iraq", "Mesopotamian Marshes", "Babylon", "Ur", "Iraqi Kurdistan", "Iraqi cuisine", "List of World Heritage Sites in Iraq"],
    "jo": ["Demographics of Jordan", "Petra", "Wadi Rum", "Dead Sea", "Bedouin", "Jordanian cuisine", "List of World Heritage Sites in Jordan"],
    "ae": ["Demographics of the United Arab Emirates", "Burj Khalifa", "Pearl hunting", "Trucial States", "Emirati cuisine", "List of World Heritage Sites in the United Arab Emirates"],
    "om": ["Demographics of Oman", "Frankincense", "Dhow", "Forts of Oman", "Omani cuisine", "List of World Heritage Sites in Oman"],
    "gt": ["Demographics of Guatemala", "Tikal", "Lake Atitlán", "Mayan languages", "Coffee production in Guatemala", "Guatemalan cuisine", "List of World Heritage Sites in Guatemala"],
    "hn": ["Demographics of Honduras", "Copán", "Garifuna", "Bay Islands Department", "Banana republic", "Honduran cuisine", "List of World Heritage Sites in Honduras"],
    "cr": ["Demographics of Costa Rica", "Biodiversity of Costa Rica", "Arenal Volcano", "Coffee production in Costa Rica", "Costa Rican cuisine", "List of World Heritage Sites in Costa Rica"],
    "pa": ["Demographics of Panama", "Panama Canal", "Darién Gap", "Guna people", "Ngäbe", "Panamanian cuisine", "List of World Heritage Sites in Panama"],
    "do": ["Demographics of the Dominican Republic", "Ciudad Colonial (Santo Domingo)", "Merengue music", "Baseball in the Dominican Republic", "Punta Cana",
           "Dominican Republic cuisine", "List of World Heritage Sites in the Dominican Republic"],
    "ug": ["Demographics of Uganda", "Kingdom of Buganda", "Bwindi Impenetrable National Park", "Source of the Nile", "Ethnic groups in Uganda", "Ugandan cuisine",
           "List of World Heritage Sites in Uganda"],
    "mz": ["Demographics of Mozambique", "Island of Mozambique", "Bazaruto Archipelago", "Languages of Mozambique", "Mozambican cuisine", "List of World Heritage Sites in Mozambique"],
    "ci": ["Demographics of Ivory Coast", "Basilica of Our Lady of Peace of Yamoussoukro", "Cocoa production in Ivory Coast", "Ethnic groups in Ivory Coast",
           "Coupé-décalé", "Ivorian cuisine", "List of World Heritage Sites in Ivory Coast"],
    "mm": ["Demographics of Myanmar", "Bagan", "Shwedagon Pagoda", "Inle Lake", "Ethnic groups in Myanmar", "Burmese cuisine", "List of World Heritage Sites in Myanmar"],
    "mn": ["Demographics of Mongolia", "Gobi Desert", "Naadam", "Yurt", "Mongolian cuisine", "List of World Heritage Sites in Mongolia"],
    "ao": ["Demographics of Angola", "Kalandula Falls", "Tundavala Gap", "Kizomba", "Semba", "Petroleum industry in Angola", "Angolan cuisine", "List of World Heritage Sites in Angola"],
    "mg": ["Demographics of Madagascar", "Avenue of the Baobabs", "Tsingy de Bemaraha National Park", "Lemur", "Vanilla production in Madagascar", "Malagasy cuisine", "Ethnic groups of Madagascar", "List of World Heritage Sites in Madagascar"],
    "zm": ["Demographics of Zambia", "Victoria Falls", "Copperbelt Province", "Kuomboka", "Languages of Zambia", "Zambian cuisine", "List of World Heritage Sites in Zambia"],
    "cm": ["Demographics of Cameroon", "Mount Cameroon", "Bamum Kingdom", "Foumban", "Makossa", "Cameroonian cuisine", "Bakassi", "List of World Heritage Sites in Cameroon"],
    "sn": ["Demographics of Senegal", "Gorée", "Lake Retba", "Touba, Senegal", "Senegalese wrestling", "Mbalax", "Senegalese cuisine", "List of World Heritage Sites in Senegal"],
    "af": ["Demographics of Afghanistan", "Band-e Amir National Park", "Buddhas of Bamiyan", "Minaret of Jam", "Wakhan Corridor", "Hindu Kush", "Afghan cuisine", "Ethnic groups in Afghanistan", "List of World Heritage Sites in Afghanistan"],
    "kh": ["Demographics of Cambodia", "Angkor Wat", "Tonlé Sap", "Khmer Empire", "Cambodian cuisine", "Preah Vihear Temple", "List of World Heritage Sites in Cambodia"],
    "la": ["Demographics of Laos", "Plain of Jars", "Luang Prabang", "Vat Phou", "Khone Phapheng Falls", "Unexploded ordnance in Laos", "Lao cuisine", "Ethnic groups in Laos", "List of World Heritage Sites in Laos"],
    "tw": ["Demographics of Taiwan", "Taipei 101", "Taroko National Park", "Yushan", "Taiwanese indigenous peoples", "Night markets in Taiwan", "Taiwanese cuisine", "Sun Moon Lake"],
    "kg": ["Demographics of Kyrgyzstan", "Issyk-Kul", "Kok-boru", "Sulaiman-Too", "Tash Rabat", "Kyrgyz cuisine", "List of World Heritage Sites in Kyrgyzstan"],
    "py": ["Demographics of Paraguay", "Jesuit Missions of La Santísima Trinidad de Paraná and Jesús de Tavarangue", "Itaipu Dam", "Gran Chaco", "Guaraní language", "Paraguayan cuisine", "List of World Heritage Sites in Paraguay"],
    "ni": ["Demographics of Nicaragua", "Lake Nicaragua", "Ometepe", "Masaya Volcano", "Granada, Nicaragua", "Miskito people", "Nicaraguan cuisine", "List of World Heritage Sites in Nicaragua"],
    "sv": ["Demographics of El Salvador", "Joya de Cerén", "Ruta de las Flores", "Lake Ilopango", "Coffee production in El Salvador", "Salvadoran cuisine", "List of World Heritage Sites in El Salvador"],
    "ht": ["Demographics of Haiti", "Citadelle Laferrière", "Haitian Revolution", "Kompa", "Haitian art", "Haitian cuisine", "List of World Heritage Sites in Haiti"],
    "pg": ["Demographics of Papua New Guinea", "Kokoda Track", "Goroka Show", "Bird-of-paradise", "Sepik River", "Languages of Papua New Guinea", "Papua New Guinean cuisine", "List of World Heritage Sites in Papua New Guinea"],
    "zw": ["Demographics of Zimbabwe", "Great Zimbabwe", "Victoria Falls", "Matobo National Park", "Hwange National Park", "Zimbabwean cuisine", "List of World Heritage Sites in Zimbabwe"],
    "sd": ["Demographics of Sudan", "Meroë", "Jebel Barkal", "Suakin", "Gum arabic", "Sudanese cuisine", "War in Sudan (2023–present)", "List of World Heritage Sites in Sudan"],
    "ml": ["Demographics of Mali", "Timbuktu", "Great Mosque of Djenné", "Bandiagara Escarpment", "Mali Empire", "Music of Mali", "Malian cuisine", "List of World Heritage Sites in Mali"],
    "rw": ["Demographics of Rwanda", "Lake Kivu", "Volcanoes National Park", "Kigali Genocide Memorial", "Coffee production in Rwanda", "Rwandan cuisine", "List of World Heritage Sites in Rwanda"],
    'ly': ['Demographics of Libya', 'Leptis Magna', 'Ghadames', 'Tadrart Acacus', 'Ubari Lakes', 'Libyan cuisine'],
    'td': ['Demographics of Chad', 'Lake Chad', 'Ennedi Plateau', 'Zakouma National Park', 'Tibesti Mountains'],
    'ne': ['Demographics of Niger', 'Agadez', 'Aïr Mountains', 'Ténéré', 'W National Park'],
    'bf': ['Demographics of Burkina Faso', 'FESPACO', 'Ruins of Loropéni', 'Mogho Naba', 'Mossi people'],
    'mr': ['Demographics of Mauritania', 'Chinguetti', "Banc d'Arguin National Park", 'Richat Structure', 'Ouadane'],
    'gn': ['Demographics of Guinea', 'Mount Nimba', 'Fouta Djallon', 'Îles de Los'],
    'sl': ['Demographics of Sierra Leone', 'Bunce Island', 'Tiwai Island', 'Freetown', 'Sierra Leone Civil War'],
    'lr': ['Demographics of Liberia', 'Sapo National Park', 'Providence Island (Liberia)', 'Americo-Liberians'],
    'bj': ['Demographics of Benin', 'Royal Palaces of Abomey', 'Ganvie', 'Pendjari National Park', 'Kingdom of Dahomey'],
    'tg': ['Demographics of Togo', 'Koutammakou', 'Lake Togo', 'Akodessewa Fetish Market'],
    'gm': ['Demographics of Gambia', 'Kunta Kinteh Island', 'Janjanbureh', 'Gambia River'],
    'gw': ['Demographics of Guinea-Bissau', 'Bijagós Archipelago', 'Bolama'],
    'cf': ['Demographics of the Central African Republic', 'Dzanga-Sangha Special Reserve', 'Boali Falls', 'Manovo-Gounda St. Floris National Park'],
    'cg': ['Demographics of the Republic of the Congo', 'Odzala-Kokoua National Park', 'Congo River', 'Brazzaville'],
    'ga': ['Demographics of Gabon', 'Lopé National Park', 'Loango National Park', 'Albert Schweitzer Hospital'],
    'gq': ['Demographics of Equatorial Guinea', 'Bioko', 'Pico Basilé', 'Annobón', 'Ciudad de la Paz'],
    'bi': ['Demographics of Burundi', 'Lake Tanganyika', 'Royal drummers of Burundi', 'Gishora drum sanctuary'],
    'ss': ['Demographics of South Sudan', 'Sudd', 'Boma National Park', 'South Sudanese Civil War'],
    'so': ['Demographics of Somalia', 'Laas Geel', 'Mogadishu', 'Somaliland', 'Zeila'],
    'er': ['Demographics of Eritrea', 'Asmara', 'Dahlak Archipelago', 'Adulis'],
    'dj': ['Demographics of Djibouti', 'Lake Assal (Djibouti)', 'Lake Abbe', 'Gulf of Tadjoura'],
    'mw': ['Demographics of Malawi', 'Lake Malawi National Park', 'Mount Mulanje', 'Zomba Plateau', 'Likoma Island'],
    'bw': ['Demographics of Botswana', 'Okavango Delta', 'Makgadikgadi Pan', 'Tsodilo', 'Central Kalahari Game Reserve'],
    'ls': ['Demographics of Lesotho', 'Maletsunyane Falls', 'Thaba Bosiu', 'Sani Pass', 'Thabana Ntlenyana'],
    'sz': ['Demographics of Eswatini', 'Umhlanga (ceremony)', 'Incwala', 'Mlilwane Wildlife Sanctuary'],
    'cv': ['Demographics of Cabo Verde', 'Fogo (Cape Verde)', 'Morna (music)', 'Cesária Évora'],
    'st': ['Demographics of São Tomé and Príncipe', 'Pico Cão Grande', 'Obô Natural Park'],
    'km': ['Demographics of Comoros', 'Mount Karthala', 'Ylang-ylang'],
    'mu': ['Demographics of Mauritius', 'Le Morne Brabant', 'Aapravasi Ghat', 'Dodo'],
    'sc': ['Demographics of Seychelles', 'Aldabra', 'Vallée de Mai', 'Lodoicea'],
    'sy': ['Demographics of Syria', 'Palmyra', 'Krak des Chevaliers', 'Ancient City of Aleppo', 'Umayyad Mosque'],
    'lb': ['Demographics of Lebanon', 'Baalbek', 'Byblos', 'Jeita Grotto', 'Cedars of God'],
    'il': ['Demographics of Israel', 'Dead Sea', 'Masada', 'Old City of Jerusalem', "Bahá'í World Centre"],
    'ps': ['Demographics of Palestine', 'Church of the Nativity', 'Jericho', 'Hebron', 'Gaza war (2023–present)'],
    'ye': ['Demographics of Yemen', 'Old City of Sanaa', 'Shibam', 'Socotra'],
    'kw': ['Demographics of Kuwait', 'Failaka Island', 'Kuwait Towers'],
    'tm': ['Demographics of Turkmenistan', 'Darvaza gas crater', 'Merv', 'Nisa, Turkmenistan', 'Akhal-Teke'],
    'tj': ['Demographics of Tajikistan', 'Pamir Mountains', 'Pamir Highway', 'Iskanderkul'],
    'kp': ['Demographics of North Korea', 'Paektu Mountain', 'Kumgangsan', 'Kaesong', 'Arirang Mass Games'],
    'bt': ['Demographics of Bhutan', 'Paro Taktsang', 'Punakha Dzong', 'Gross National Happiness'],
    'tl': ['Demographics of Timor-Leste', 'Atauro Island', 'Cristo Rei of Dili', 'Jaco Island'],
    'me': ['Demographics of Montenegro', 'Bay of Kotor', 'Durmitor', 'Sveti Stefan', 'Ostrog Monastery', 'Lake Skadar'],
    'xk': ['Demographics of Kosovo', 'Prizren', 'Gračanica Monastery', 'Visoki Dečani', 'Rugova Canyon'],
    'cy': ['Demographics of Cyprus', 'Kourion', 'Troodos Mountains', 'Paphos', 'Kyrenia Castle', 'United Nations Buffer Zone in Cyprus'],
    'lu': ['Demographics of Luxembourg', 'Vianden Castle', 'Mullerthal', 'Schengen, Luxembourg'],
    'mt': ['Demographics of Malta', 'Megalithic Temples of Malta', 'Mdina', 'Blue Lagoon (Malta)'],
    'ad': ['Demographics of Andorra', 'Casa de la Vall', 'Grandvalira'],
    'li': ['Demographics of Liechtenstein', 'Vaduz Castle', 'Gutenberg Castle'],
    'sm': ['Demographics of San Marino', 'Three Towers of San Marino', 'Monte Titano'],
    'mc': ['Demographics of Monaco', 'Monte Carlo Casino', "Prince's Palace of Monaco", 'Circuit de Monaco'],
    'va': ['Demographics of Vatican City', 'Sistine Chapel', 'Apostolic Palace', 'Pietà (Michelangelo)'],
    'qa': ['Demographics of Qatar', 'Museum of Islamic Art, Doha', 'Khor Al Adaid'],
    'bh': ['Demographics of Bahrain', "Qal'at al-Bahrain", 'Tree of Life (Bahrain)', 'Dilmun Burial Mounds'],
    'sg': ['Demographics of Singapore', 'Gardens by the Bay', 'Marina Bay Sands', 'Hawker centre'],
    'bn': ['Demographics of Brunei', 'Sultan Omar Ali Saifuddien Mosque', 'Kampong Ayer', 'Ulu Temburong National Park'],
    'mv': ['Demographics of the Maldives', 'Malé', 'Coral reefs of the Maldives', 'Boduberu'],
    'jm': ['Demographics of Jamaica', 'Blue Mountains (Jamaica)', "Dunn's River Falls", 'Port Royal', 'Reggae'],
    'bs': ['Demographics of Bahamas', 'Exuma', 'Andros, Bahamas', "Dean's Blue Hole"],
    'tt': ['Demographics of Trinidad and Tobago', 'Pitch Lake', 'Trinidad and Tobago Carnival', 'Steelpan'],
    'bz': ['Demographics of Belize', 'Belize Barrier Reef', 'Great Blue Hole', 'Caracol (archaeological site)'],
    'gy': ['Demographics of Guyana', 'Kaieteur Falls', 'Iwokrama Forest', 'Rupununi'],
    'sr': ['Demographics of Suriname', 'Central Suriname Nature Reserve', 'Inner City of Paramaribo'],
    'ag': ['Demographics of Antigua and Barbuda', "Nelson's Dockyard", 'Shirley Heights'],
    'bb': ['Demographics of Barbados', "Harrison's Cave", 'Historic Bridgetown and its Garrison', 'Crop Over'],
    'dm': ['Demographics of Dominica', 'Boiling Lake', 'Morne Trois Pitons National Park', 'Kalinago'],
    'gd': ['Demographics of Grenada', 'Grand Anse Beach (Grenada)', 'Molinere Underwater Sculpture Park'],
    'kn': ['Demographics of Saint Kitts and Nevis', 'Brimstone Hill Fortress National Park'],
    'lc': ['Demographics of Saint Lucia', 'Pitons (Saint Lucia)', 'Sulphur Springs (Saint Lucia)'],
    'vc': ['Demographics of Saint Vincent and the Grenadines', 'La Soufrière (volcano)', 'Tobago Cays', 'Mustique'],
    'fj': ['Demographics of Fiji', 'Mamanuca Islands', 'Yasawa Islands', 'Levuka', 'Sigatoka Sand Dunes'],
    'sb': ['Demographics of the Solomon Islands', 'Guadalcanal campaign', 'Marovo Lagoon', 'East Rennell'],
    'vu': ['Demographics of Vanuatu', 'Mount Yasur', 'Land diving', 'Champagne Beach'],
    'ws': ['Demographics of Samoa', 'To Sua Ocean Trench', 'Robert Louis Stevenson Museum'],
    'to': ['Demographics of Tonga', "Ha'amonga 'a Maui", "Hunga Tonga–Hunga Ha'apai"],
    'ki': ['Demographics of Kiribati', 'Kiritimati', 'Phoenix Islands Protected Area', 'Tarawa'],
    'mh': ['Demographics of the Marshall Islands', 'Bikini Atoll', 'Kwajalein Atoll', 'Majuro'],
    'fm': ['Demographics of Micronesia', 'Nan Madol', 'Chuuk Lagoon', 'Rai stones', 'Lelu Island'],
    'nr': ['Demographics of Nauru', 'Phosphate mining in Nauru'],
    'pw': ['Demographics of Palau', 'Rock Islands', 'Jellyfish Lake'],
    'tv': ['Demographics of Tuvalu', 'Funafuti', 'Tuvalu and climate change'],
    "na": ["Demographics of Namibia", "Sossusvlei", "Etosha National Park", "Fish River Canyon", "Skeleton Coast", "Himba people", "Namibian cuisine", "List of World Heritage Sites in Namibia"],
}
FONTS = {"kr": ("NotoSansKR.ttf", "https://github.com/google/fonts/raw/main/ofl/notosanskr/NotoSansKR%5Bwght%5D.ttf"),
         "eg": ("NotoSansArabic.ttf", "https://github.com/google/fonts/raw/main/ofl/notosansarabic/NotoSansArabic%5Bwdth%2Cwght%5D.ttf"),
         "th": ("NotoSansThai.ttf", "https://github.com/google/fonts/raw/main/ofl/notosansthai/NotoSansThai%5Bwdth%2Cwght%5D.ttf"),
         "ma": ("NotoSansTifinagh.ttf", "https://github.com/google/fonts/raw/main/ofl/notosanstifinagh/NotoSansTifinagh-Regular.ttf"),
         "et": ("NotoSansEthiopic.ttf", "https://github.com/google/fonts/raw/main/ofl/notosansethiopic/NotoSansEthiopic%5Bwdth%2Cwght%5D.ttf"),
         "bd": ("NotoSansBengali.ttf", "https://github.com/google/fonts/raw/main/ofl/notosansbengali/NotoSansBengali%5Bwdth%2Cwght%5D.ttf"),
         "lk": [("NotoSansSinhala.ttf", "https://github.com/google/fonts/raw/main/ofl/notosanssinhala/NotoSansSinhala%5Bwdth%2Cwght%5D.ttf"),
                ("NotoSansTamil.ttf", "https://github.com/google/fonts/raw/main/ofl/notosanstamil/NotoSansTamil%5Bwdth%2Cwght%5D.ttf")],
         "np": ("NotoSansDevanagari.ttf", "https://github.com/google/fonts/raw/main/ofl/notosansdevanagari/NotoSansDevanagari%5Bwdth%2Cwght%5D.ttf"),
         "dz": ("NotoSansTifinagh.ttf", "https://github.com/google/fonts/raw/main/ofl/notosanstifinagh/NotoSansTifinagh-Regular.ttf"),
         "ge": ("NotoSansGeorgian.ttf", "https://github.com/google/fonts/raw/main/ofl/notosansgeorgian/NotoSansGeorgian%5Bwdth%2Cwght%5D.ttf"),
         "am": ("NotoSansArmenian.ttf", "https://github.com/google/fonts/raw/main/ofl/notosansarmenian/NotoSansArmenian%5Bwdth%2Cwght%5D.ttf"),
         "mm": ("NotoSansMyanmar.ttf", "https://github.com/google/fonts/raw/main/ofl/notosansmyanmar/NotoSansMyanmar%5Bwdth%2Cwght%5D.ttf"),
         "kh": ("NotoSansKhmer.ttf", "https://github.com/google/fonts/raw/main/ofl/notosanskhmer/NotoSansKhmer%5Bwdth%2Cwght%5D.ttf"),
         "la": ("NotoSansLao.ttf", "https://github.com/google/fonts/raw/main/ofl/notosanslao/NotoSansLao%5Bwdth%2Cwght%5D.ttf"),
         "tw": ("NotoSansTC.ttf", "https://github.com/google/fonts/raw/main/ofl/notosanstc/NotoSansTC%5Bwght%5D.ttf"),
         "il": ("NotoSansHebrew.ttf", "https://github.com/google/fonts/raw/main/ofl/notosanshebrew/NotoSansHebrew%5Bwdth%2Cwght%5D.ttf"),
         "bt": ("NotoSerifTibetan.ttf", "https://github.com/google/fonts/raw/main/ofl/notoseriftibetan/NotoSerifTibetan%5Bwght%5D.ttf"),
         "mv": ("NotoSansThaana.ttf", "https://github.com/google/fonts/raw/main/ofl/notosansthaana/NotoSansThaana%5Bwght%5D.ttf")}
NOTO_JP = "https://github.com/google/fonts/raw/main/ofl/notosansjp/NotoSansJP%5Bwght%5D.ttf"


def search_title(q):
    # a title starting with the words first; else the best full-text match
    url = "https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode({"action": "opensearch", "search": q, "limit": 1, "format": "json"})
    r = get_json(url)
    if r[1]:
        return r[1][0]
    url = "https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode({"action": "query", "list": "search", "srsearch": q, "srlimit": 1, "format": "json"})
    hits = get_json(url)["query"]["search"]
    return hits[0]["title"] if hits else None


def extras(code, live):
    d = DL / code
    found = {}
    for q in EXTRAS.get(code, []):
        t = search_title(q)
        found[q] = t
        time.sleep(1)
    titles = [t for t in found.values() if t]
    articles("en.wikipedia.org", titles, d / "wiki" / "lists")
    (d / "extras.json").write_text(json.dumps(found, ensure_ascii=False, indent=1), encoding="utf8")
    print(f"   extras: {len(titles)} of {len(found)} list articles", [q for q, t in found.items() if not t] or "")
    if code == "ng":  # seals and coats of arms from the state articles' infoboxes (Wikidata has few)
        import re
        got, missing = 0, []
        for p in live:
            f = d / "wiki" / "en" / (p["en"].replace("/", "_").replace(":", "_") + ".wiki")
            text = f.read_text(encoding="utf8") if f.exists() else ""
            m = re.search(r"\|\s*(?:image_seal|image_shield|image_coat_of_arms|seal|coat_of_arms)\s*=\s*([^\n|]+\.(?:svg|png|jpe?g|gif))", text, re.I)
            if m and image(m.group(1).strip().replace("File:", ""), d / "seals" / f'{p["iso"]}.png'):
                got += 1
            else:
                missing.append(p["name"])
        print(f"   seals: {got} of {len(live)}; none for", missing)
    fonts = FONTS.get(code, [])
    for name, url in ([fonts] if isinstance(fonts, tuple) else fonts):  # the script fonts for the card's native names (subset by tools/build_fonts.py)
        font = DL / "fonts" / name
        if not font.exists():
            font.write_bytes(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180).read())
        print(f"   font: {font.relative_to(ROOT)} ({font.stat().st_size // 1024} KB)")
    if code == "jp":
        font = DL / "fonts" / "NotoSansJP.ttf"
        if not font.exists():
            font.write_bytes(urllib.request.urlopen(urllib.request.Request(NOTO_JP, headers=UA), timeout=180).read())
        print(f"   font: {font.relative_to(ROOT)} ({font.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
