"""Vietnam's 34 provinces and cities since the reform of 12 June 2025 (in force 1 July 2025) (Vietnam_plan.md): the config
for tools/build_country.py and the Learning card facts. Card fact fields: see tools/at_facts.py; Vietnam's own three: part
(North, Centre or South), dish (a famous dish), hist (a war or dynasty history site). Written from general knowledge and
the downloaded Wikipedia articles (tools/downloads/vn/wiki/); facts not found are left out.
Shapes: Natural Earth's 63 old provinces dissolved into the 34 (MERGE) by the merger list in the National Assembly's
Resolution 202/2025/QH15 (as in "2025 Vietnamese administrative reform", tools/downloads/vn/wiki/lists/): 11 unchanged and
23 merged, each keeping the name and ISO code of one of its members. The Paracel and Spratly Islands follow the disputes
layer (not parts).
Populations: the 2024 estimates given for the 34 new units (via Wikidata, from the General Statistics Office's figures
for the old provinces summed by the merger; Ho Chi Minh City's at the end of 2024); they add up to 99,759,498. Areas:
the new units' articles. No games 5 and 6: no provincial flags.
"""

A3, A2 = "VNM", "VN"
CONT = "Asia"
WINDOW = (98.0, 7.0, 115.5, 24.2)     # Vietnam and its neighbours, with room for a tall phone screen
DETAIL = (102.1, 8.4, 109.5, 23.4)    # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "General Statistics Office, 2024 estimates summed into the 34 units", "2024", 99759498
FLAGS = "no-flags"
MERGE = {"07": ["07", "03"], "02": ["02", "06"], "69": ["69", "53"], "68": ["68", "70", "14"], "56": ["56", "54"], "66": ["66", "20"],
         "HP": ["HP", "61"], "18": ["18", "63", "67"], "25": ["25", "24"], "DN": ["DN", "27"], "29": ["29", "28"], "30": ["30", "31"],
         "34": ["34", "36"], "35": ["35", "72", "40"], "33": ["33", "32"], "SG": ["SG", "57", "43"], "39": ["39", "58"], "37": ["37", "41"],
         "CT": ["CT", "52", "73"], "49": ["49", "50", "51"], "45": ["45", "46"], "59": ["59", "55"], "44": ["44", "47"]}
CAP_LL = {"Yên Bái": [104.874, 21.705], "Hoa Lư": [105.975, 20.254], "Đồng Hới": [106.600, 17.468], "Quy Nhơn": [109.219, 13.776],
          "Tân An": [106.413, 10.535], "Rạch Giá": [105.081, 10.012], "Mỹ Tho": [106.354, 10.360], "Bắc Giang": [106.194, 21.273],
          "Biên Hòa": [106.843, 10.957], "Buôn Ma Thuột": [108.038, 12.667], "Điện Biên Phủ": [103.016, 21.386], "Việt Trì": [105.402, 21.322],
          "Hạ Long": [107.084, 20.951], "Lai Châu": [103.458, 22.396], "Đà Lạt": [108.458, 11.940], "Hưng Yên": [106.051, 20.646]}

P_, M_ = "Province", "Centrally-run city"
TR = str.maketrans("ạảãàáâậầấẩẫăắằặẳẵđẹẻẽèéêệềếểễịỉĩìíọỏõòóôộồốổỗơờớợởỡụủũùúưựừứửữỵỷỹỳýĐ", "aaaaaaaaaaaaaaaaadeeeeeeeeeeeiiiiiooooooooooooooooouuuuuuuuuuuyyyyyD")


def P(name, seat, pop, area, *names, capAlt=(), kind=P_, **kw):
    plain = name.translate(TR)
    nm = [x for x in dict.fromkeys([plain] + ([f"{name} Province", f"{plain} Province"] if kind == P_ else [f"{name} City"]) + list(names)) if x != name]
    alt = [x for x in dict.fromkeys([seat.translate(TR)] + list(capAlt)) if x != seat]
    return dict(name=name, names=nm, capital=seat, capAlt=alt, pop=pop, area=area, kind=kind, **kw)


PARTS = {
    "HN": P("Hanoi", "Hanoi", 8717600, 3360, "Hà Nội", "Ha Noi", capAlt=["Hà Nội", "Ha Noi"], kind=M_),
    "SG": P("Ho Chi Minh City", "Ho Chi Minh City", 14002598, 6781, "Hồ Chí Minh", "Saigon", "HCMC", "Thành phố Hồ Chí Minh", capAlt=["Saigon", "HCMC"], kind=M_),
    "HP": P("Haiphong", "Haiphong", 2124500, 3195, "Hải Phòng", "Hai Phong", capAlt=["Hải Phòng", "Hai Phong"], kind=M_),
    "DN": P("Da Nang", "Da Nang", 2819900, 11860, "Đà Nẵng", capAlt=["Đà Nẵng"], kind=M_),
    "CT": P("Cần Thơ", "Cần Thơ", 3207000, 6361, kind=M_),
    "26": P("Huế", "Huế", 1178600, 4947, "Hue City", "Thừa Thiên Huế", "Thua Thien Hue", kind=M_),
    "01": P("Lai Châu", "Lai Châu", 495500, 9069),
    "02": P("Lào Cai", "Yên Bái", 1656600, 13257),
    "04": P("Cao Bằng", "Cao Bằng", 558500, 6700),
    "05": P("Sơn La", "Sơn La", 1330600, 14109),
    "07": P("Tuyên Quang", "Tuyên Quang", 1731700, 13796),
    "09": P("Lạng Sơn", "Lạng Sơn", 814000, 8310),
    "13": P("Quảng Ninh", "Hạ Long", 1396500, 6208, capAlt=["Ha Long"]),
    "18": P("Ninh Bình", "Hoa Lư", 3818700, 3943, capAlt=["Ninh Bình", "Ninh Binh"]),
    "21": P("Thanh Hóa", "Thanh Hóa", 3764200, 11115, "Thanh Hoá", notTypo=["Khánh Hòa", "Khanh Hoa", "Khánh Hoà", "Khánh Hòa Province", "Khanh Hoa Province"]),
    "22": P("Nghệ An", "Vinh", 3472300, 16486),
    "23": P("Hà Tĩnh", "Hà Tĩnh", 1329800, 5994),
    "25": P("Quảng Trị", "Đồng Hới", 1584000, 12700),
    "29": P("Quảng Ngãi", "Quảng Ngãi", 1861700, 14833),
    "30": P("Gia Lai", "Quy Nhơn", 3153400, 21577, capAlt=["Quy Nhon"]),
    "33": P("Đắk Lắk", "Buôn Ma Thuột", 2831400, 18096, "Dak Lak", "Daklak"),
    "34": P("Khánh Hòa", "Nha Trang", 1882000, 8556, "Khánh Hoà", notTypo=["Thanh Hóa", "Thanh Hoa", "Thanh Hoá", "Thanh Hóa Province", "Thanh Hoa Province"]),
    "35": P("Lâm Đồng", "Đà Lạt", 3324400, 24233, capAlt=["Dalat"]),
    "37": P("Tây Ninh", "Tân An", 2959000, 8536),
    "39": P("Đồng Nai", "Biên Hòa", 4427700, 12737, capAlt=["Bien Hoa"], notTypo=["Đồng Tháp"]),
    "44": P("An Giang", "Rạch Giá", 3679300, 9889),
    "45": P("Đồng Tháp", "Mỹ Tho", 3397200, 5939, notTypo=["Đồng Nai"]),
    "49": P("Vĩnh Long", "Vĩnh Long", 3367500, 6296),
    "56": P("Bắc Ninh", "Bắc Giang", 3509200, 4719),
    "59": P("Cà Mau", "Cà Mau", 2140700, 7942),
    "66": P("Hưng Yên", "Hưng Yên", 3208500, 2515),
    "68": P("Phú Thọ", "Việt Trì", 3663700, 9361),
    "69": P("Thái Nguyên", "Thái Nguyên", 1694500, 8375),
    "71": P("Điện Biên", "Điện Biên Phủ", 656700, 9540, capAlt=["Dien Bien Phu"]),
}

N, C, S = "North", "Centre", "South"
FACTS = {
    "HN": dict(local="Hà Nội", part=N, dish="Phở bò and bún chả", landmark="Hoàn Kiếm Lake, the Temple of Literature and the Old Quarter",
               unesco="The Imperial Citadel of Thăng Long", river="Red River (Sông Hồng)", known="The capital: the Old Quarter's 36 streets, lakes and the Hồ Chí Minh Mausoleum",
               hist="The Imperial Citadel of Thăng Long, seat of the Lý, Trần and Lê dynasties", club="Hà Nội FC", company="Viettel and Vietnam Airlines"),
    "SG": dict(local="Thành phố Hồ Chí Minh", part=S, dish="Bánh mì and cơm tấm (broken rice)", landmark="The Notre-Dame Cathedral, the Central Post Office and Bến Thành Market",
               known="Vietnam's largest city and business centre, now including Bình Dương and Vũng Tàu", hist="The Independence Palace, where the war ended on 30 April 1975, and the Củ Chi tunnels",
               company="Vinamilk and VietJet Air", club="Hồ Chí Minh City FC", river="Saigon River"),
    "HP": dict(local="Hải Phòng", part=N, dish="Bánh đa cua (crab noodle soup)", wonder="Cát Bà Island and Lan Hạ Bay", known="Northern Vietnam's main port, and now Hải Dương's lychees",
               hist="Bạch Đằng River, where Ngô Quyền (938) and Trần Hưng Đạo (1288) sank invading fleets on stakes", company="VinFast's car factory"),
    "DN": dict(local="Đà Nẵng", part=C, dish="Mì Quảng (Quảng noodles)", landmark="The Dragon Bridge and the Golden Bridge held up by giant hands",
               unesco="Hội An Ancient Town and the Mỹ Sơn temples (from Quảng Nam)", known="Beaches, the Marble Mountains, and Hội An's lantern-lit old town",
               hist="Mỹ Sơn, the Champa kingdom's temple valley"),
    "CT": dict(local="Cần Thơ", part=S, dish="Bánh xèo and hủ tiếu", landmark="The Cái Răng floating market", river="Hậu River (Mekong)",
               known="The Mekong Delta's biggest city and floating markets", hist="Sóc Trăng's Khmer pagodas (the Bat Pagoda)"),
    "26": dict(local="Huế", part=C, dish="Bún bò Huế (spicy beef noodle soup)", landmark="The Imperial City and the tombs of the Nguyễn emperors",
               unesco="The Complex of Huế Monuments", known="Vietnam's imperial capital (1802–1945) on the Perfume River", hist="The Imperial City of the Nguyễn dynasty",
               river="Perfume River (Sông Hương)"),
    "01": dict(local="Lai Châu", part=N, high="Pu Si Lung and the Hoàng Liên Sơn range", known="Mountains, tea and ethnic minorities on the Chinese border"),
    "02": dict(local="Lào Cai", part=N, high="Fansipan (3,143 m), the 'roof of Indochina'", wonder="Sa Pa's rice terraces", known="Sa Pa, Fansipan and Mù Cang Chải's terraced fields",
               dish="Thắng cố (Hmong horse stew)"),
    "04": dict(local="Cao Bằng", part=N, wonder="Bản Giốc Waterfall on the Chinese border", hist="Pác Bó cave, where Hồ Chí Minh returned in 1941", known="Bản Giốc falls and Pác Bó"),
    "05": dict(local="Sơn La", part=N, wonder="The Mộc Châu plateau", hist="Sơn La Prison, a French colonial jail", known="Mộc Châu's tea and dairy, and the Sơn La dam"),
    "07": dict(local="Tuyên Quang", part=N, wonder="The Hà Giang Loop and the Đồng Văn Karst Plateau", hist="Tân Trào, the Việt Minh's base in 1945",
               known="The Hà Giang Loop's mountain passes and Tân Trào"),
    "09": dict(local="Lạng Sơn", part=N, hist="Chi Lăng pass, where invading armies were beaten", known="The Hữu Nghị border gate to China", dish="Roast duck with mắc mật leaves"),
    "13": dict(local="Quảng Ninh", part=N, wonder="Hạ Long Bay's limestone islands", unesco="Hạ Long Bay", known="Hạ Long Bay and coal mining",
               hist="Yên Tử, the Trần dynasty's Buddhist mountain"),
    "18": dict(local="Ninh Bình", part=N, wonder="Tràng An and Tam Cốc's river caves", unesco="The Tràng An Landscape Complex", hist="Hoa Lư, Vietnam's capital under the Đinh and early Lê dynasties (968–1010)",
               known="'Hạ Long Bay on land', Bái Đính pagoda, and now Nam Định and Hà Nam", dish="Cơm cháy (crispy rice) and goat meat"),
    "21": dict(local="Thanh Hóa", part=N, unesco="The Citadel of the Hồ Dynasty", hist="Lam Kinh, the Later Lê dynasty's homeland", known="Sầm Sơn beach and the Hồ citadel",
               dish="Nem chua Thanh Hóa (fermented pork)"),
    "22": dict(local="Nghệ An", part=N, person="Hồ Chí Minh (born in Kim Liên)", hist="Kim Liên, Hồ Chí Minh's home village", known="Hồ Chí Minh's birthplace and Cửa Lò beach",
               dish="Lươn (eel) soup"),
    "23": dict(local="Hà Tĩnh", part=N, person="Nguyễn Du (poet of The Tale of Kiều, born here)", hist="Đồng Lộc junction, bombed in the war", known="Nguyễn Du's home and the Vũng Áng steelworks"),
    "25": dict(local="Quảng Trị", part=C, wonder="Phong Nha-Kẻ Bàng and Sơn Đoòng, the world's largest cave", unesco="Phong Nha-Kẻ Bàng National Park",
               hist="The DMZ (17th parallel), the Vịnh Mốc tunnels and Quảng Trị Citadel", known="The old demilitarised zone and, since 2025, Quảng Bình's caves"),
    "29": dict(local="Quảng Ngãi", part=C, wonder="Lý Sơn island, a volcanic island of garlic fields", hist="Sơn Mỹ (Mỹ Lai), site of the 1968 massacre",
               known="Lý Sơn, sugar, and now Kon Tum's highlands"),
    "30": dict(local="Gia Lai", part=C, wonder="Biển Hồ crater lake", known="Coffee, pepper and Quy Nhơn's beaches", hist="Tây Sơn, the home of the Tây Sơn brothers' rebellion",
               dish="Bánh xèo tôm nhảy (Quy Nhơn)"),
    "33": dict(local="Đắk Lắk", part=C, drink="Coffee: Buôn Ma Thuột is Vietnam's coffee capital", festival="The Buôn Ma Thuột Coffee Festival", wonder="Lake Lắk and Gành Đá Đĩa's basalt columns",
               known="Coffee, elephants and Ede longhouses, and now Phú Yên's coast", hist="The Battle of Buôn Ma Thuột (1975), opening the fall of the South"),
    "34": dict(local="Khánh Hòa", part=C, wonder="Nha Trang Bay's islands", known="Nha Trang's beaches, bird's nests and Cam Ranh Bay", hist="The Po Nagar Cham towers",
               dish="Bún chả cá (fish cake noodle soup)"),
    "35": dict(local="Lâm Đồng", part=C, wonder="Đà Lạt's pine hills and waterfalls, and Mũi Né's sand dunes", known="Đà Lạt, the 'city of eternal spring': flowers, strawberries and coffee",
               hist="Bảo Đại's summer palace", dish="Bánh tráng nướng ('Vietnamese pizza')"),
    "37": dict(local="Tây Ninh", part=S, landmark="The Cao Đài Holy See", high="Bà Đen Mountain", known="The Cao Đài religion's Holy See and Bà Đen mountain", hist="The Cao Đài Holy See"),
    "39": dict(local="Đồng Nai", part=S, wonder="Cát Tiên National Park", known="Factories round Biên Hòa and the new Long Thành airport", hist="Biên Hòa, an old southern citadel"),
    "44": dict(local="An Giang", part=S, wonder="Phú Quốc island and the Sam Mountain", known="Phú Quốc, Châu Đốc's pilgrimages and floating villages", hist="Óc Eo, the Funan kingdom's port",
               dish="Phú Quốc fish sauce"),
    "45": dict(local="Đồng Tháp", part=S, wonder="Tràm Chim's cranes and lotus fields", known="Lotuses, Sa Đéc's flower villages, and now Mỹ Tho", dish="Hủ tiếu Mỹ Tho"),
    "49": dict(local="Vĩnh Long", part=S, known="Mekong orchards and Bến Tre's coconuts", dish="Coconut candy (Bến Tre)", hist="Đồng Khởi, the 1960 uprising in Bến Tre"),
    "56": dict(local="Bắc Ninh", part=N, festival="Quan họ folk singing (UNESCO)", known="Quan họ singing, Samsung's factories and Bắc Giang's lychees", hist="The Lý dynasty's homeland (Đền Đô)"),
    "59": dict(local="Cà Mau", part=S, wonder="The Cà Mau Cape, Vietnam's southernmost point, and the U Minh forest", known="Mangroves, shrimp farms and Bạc Liêu's salt", hist="Bạc Liêu's 'Prince Bạc Liêu' house"),
    "66": dict(local="Hưng Yên", part=N, known="Longans, Phố Hiến's old port, and now Thái Bình's rice", hist="Phố Hiến, a 17th-century trading port", dish="Longan"),
    "68": dict(local="Phú Thọ", part=N, festival="The Hùng Kings' Temple Festival", hist="The Hùng Kings' Temple, the legendary founders of Vietnam", known="The Hùng Kings and now Hòa Bình's Mường villages",
               unesco="Xoan singing (intangible heritage)"),
    "69": dict(local="Thái Nguyên", part=N, drink="Thái Nguyên green tea", wonder="Ba Bể Lake", hist="ATK Định Hóa, the Việt Minh's safe zone", known="Tea, Samsung phones and Ba Bể lake"),
    "71": dict(local="Điện Biên", part=N, hist="Điện Biên Phủ, where the Việt Minh defeated France in 1954", known="The 1954 battlefield and the Mường Thanh valley"),
}
