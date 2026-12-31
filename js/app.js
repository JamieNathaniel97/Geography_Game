// Game logic and screen wiring. Build 1: game 1 (Find the country) for the whole world, one continent
// or the Caribbean, plus Free tap. Game modes and regions are kept separate so more can be added (PLAN.md).
(function () {
  const GG = window.GG;
  const $ = id => document.getElementById(id);

  // data: "world" (countries), or a country map: "us" (US states, build 3), "ca" (Canada's provinces and territories),
  // "uk" / "ukc" (Britain and Ireland's historic or ceremonial counties, build 4). cd: Crown Dependencies in UK games.
  const S = { mode: "find", region: "world", magnify: false, data: "world", cd: false };
  let geoWorld = null;
  const geos = {}; // each country map's data once it's loaded, by dataset ("us", "uk", "at"...): see `once`
  const geoAP = {}; // airport sets, by dataset key
  let apCodes = [], apRegion = "world"; // the airports in this airport game (a random pick: startAirports), and its region
  let lkIds = []; // the lakes (or seas, islands, regions) in this World features game (World_features_games.md, F1, F4–F6)
  let hcYear = 1914; // the Countries of YEAR games' year (Empires_and_wars.md, T5f)
  const apShown = new Set(); // airports whose dot the hint has shown (Location dots off)
  const apTries = new Map(); // Name the code: wrong tries per airport (two allowed)
  // each country map: what its parts are called, its region key and map style, and how its data loads
  // a map's loader: the first call loads it, later ones give the same data
  const once = (d, load) => async () => (geos[d] = geos[d] || await load());
  const DATASETS = {
    world: { noun: "country", nouns: "countries", Nouns: "Countries" },
    us: { noun: "state", nouns: "states", Nouns: "States", region: "usa", style: "usa", count: 50,
      load: once("us", () => GG.loadUS()) },
    ca: { noun: "province or territory", nouns: "provinces and territories", Nouns: "Provinces & territories",
      region: "canada", style: "canada", count: 13, load: once("ca", () => GG.loadCA(geoWorld.lakes)) },
    // India: 28 states and 8 union territories (a toggle leaves the UTs out); no flags, so no flag games
    in: { noun: "state or union territory", nouns: "states and union territories", Nouns: "States & UTs", region: "india",
      style: "india", count: 36, noFlags: true, load: once("in", () => GG.loadIN(geoWorld.lakes)) },
    // China: 22 provinces, 5 autonomous regions, 4 municipalities and 2 SARs (Taiwan is grey); only Hong Kong and Macau
    // have flags, so no flag games
    cn: { noun: "province", nouns: "provinces", Nouns: "Provinces", region: "china", style: "china", count: 33, noFlags: true,
      load: once("cn", () => GG.loadCN(geoWorld.lakes)) },
    // Russia: 83 federal subjects (all called "oblasts" in the menus; the card shows each one's real kind), every one with a flag
    // Mexico: 31 states and Mexico City; games 5 and 6 use the coats of arms (most states have no official flag)
    mx: { noun: "state", nouns: "states", Nouns: "States", region: "mexico", style: "mexico", count: 32, emblem: "coat of arms",
      emblems: "coats of arms", load: once("mx", () => GG.loadMX(geoWorld.lakes)) },
    // Airport codes (Misc_games.md): the world map with a dot per airport, the airports a random pick from a pot (the
    // airport options: Easy, Hard or Capitals, and the region); `world` (not a country map: globe and flat, continents
    // as regions); `prompted` Name games ask one airport at a time. name = code, capital = city.
    ap: { noun: "airport", nouns: "airports", Nouns: "Airports", world: true, prompted: true, noFlags: true, count: 0,
      cap: "city", caps: "cities", load: async () => {
        const A = await GG.airportData();
        return (geoAP.ap = await GG.loadAirports(geoWorld, apCodes, code => apPlace(A, code, apRegion)));
      } },
    // Lakes (World_features_games.md, F1): the world map with the chosen set of lakes as the parts; `world` like the
    // airports (globe and flat, continents as regions), but shapes, not dots
    // (key "lakes", not "lk": that is Sri Lanka's map)
    lakes: { noun: "lake", nouns: "lakes", Nouns: "Lakes", world: true, noFlags: true, count: 0,
      load: async () => (geoAP.lakes = await GG.loadFeatures(geoWorld, "lakes", lkIds)) },
    // the other World features (F4, F5, F6; tools/build_features_game.py), played like the lakes; the regions' noun is
    // the set's ("desert", "peninsula": FEATS, below)
    seas: { noun: "sea", nouns: "seas", Nouns: "Seas", world: true, noFlags: true, count: 0,
      load: async () => (geoAP.seas = await GG.loadFeatures(geoWorld, "seas", lkIds)) },
    islands: { noun: "island", nouns: "islands", Nouns: "Islands", world: true, noFlags: true, count: 0,
      load: async () => (geoAP.islands = await GG.loadFeatures(geoWorld, "islands", lkIds)) },
    regions: { noun: "region", nouns: "regions", Nouns: "Regions", world: true, noFlags: true, count: 0,
      load: async () => (geoAP.regions = await GG.loadFeatures(geoWorld, "regions", lkIds)) },
    straits: { noun: "strait", nouns: "straits", Nouns: "Straits", world: true, noFlags: true, count: 0,
      load: async () => (geoAP.straits = await GG.loadFeatures(geoWorld, "straits", lkIds)) },
    rivers: { noun: "river", nouns: "rivers", Nouns: "Rivers", world: true, noFlags: true, count: 0,
      load: async () => (geoAP.rivers = await GG.loadFeatures(geoWorld, "rivers", lkIds)) },
    // the Countries of 1914 / 1938 / 1960 (Empires_and_wars.md, T5f): that year's sovereign states on the world map, each
    // with its colonies as one part (a colony counts as its ruler: decided 2026-12-12)
    hc: { noun: "country", nouns: "countries", Nouns: "Countries", world: true, noFlags: true, count: 0,
      load: async () => (geoAP.hc = await GG.loadHistCountries(geoWorld, hcYear)) },
    // Argentina: 23 provinces and the City of Buenos Aires, all with flags (no Falklands)
    ar: { noun: "province", nouns: "provinces", Nouns: "Provinces", region: "argentina", style: "argentina", count: 24,
      load: once("ar", () => GG.loadAR(geoWorld.lakes)) },
    // Nigeria: 36 states and the Federal Capital Territory; no flag games (state flags are mostly unofficial; seals shelved)
    ng: { noun: "state", nouns: "states", Nouns: "States", region: "nigeria", style: "nigeria", count: 37, noFlags: true,
      load: once("ng", () => GG.loadNG(geoWorld.lakes)) },
    // Spain: two sets, like the UK's: the communities (17 and the 2 cities, with flags) and the provinces (50 and the 2 cities)
    es: { noun: "community", nouns: "communities", Nouns: "Communities", region: "spain", style: "spain", count: 19,
      load: once("es", () => GG.loadES(geoWorld.lakes)) },
    esp: { noun: "province", nouns: "provinces", Nouns: "Provinces", region: "spainp", style: "spain", count: 52, noFlags: true,
      load: once("esp", () => GG.loadESP(geoWorld.lakes)) },
    // Italy: 20 regions, all with flags; Vatican City and San Marino as circles in Learning mode only
    it: { noun: "region", nouns: "regions", Nouns: "Regions", region: "italy", style: "italy", count: 20,
      load: once("it", () => GG.loadIT(geoWorld.lakes)) },
    // France: the 13 metropolitan regions; no flag games (most regions have only a logo)
    fr: { noun: "region", nouns: "regions", Nouns: "Regions", region: "france", style: "france", count: 13, noFlags: true,
      load: once("fr", () => GG.loadFR(geoWorld.lakes)) },
    // Japan: 47 prefectures, all with flags
    jp: { noun: "prefecture", nouns: "prefectures", Nouns: "Prefectures", region: "japan", style: "japan", count: 47,
      load: once("jp", () => GG.loadJP(geoWorld.lakes)) },
    // Germany: 16 states, all with flags
    de: { noun: "state", nouns: "states", Nouns: "States", region: "germany", style: "germany", count: 16,
      load: once("de", () => GG.loadDE(geoWorld.lakes)) },
    // Brazil: 26 states and the Federal District, all with flags
    br: { noun: "state", nouns: "states", Nouns: "States", region: "brazil", style: "brazil", count: 27,
      load: once("br", () => GG.loadBR(geoWorld.lakes)) },
    // Australia: 6 states, 2 mainland territories and Jervis Bay (no capital and no flag: left out of those games)
    au: { noun: "state or territory", nouns: "states and territories", Nouns: "States & territories", region: "australia",
      style: "australia", count: 9, load: once("au", () => GG.loadAU(geoWorld.lakes)) },
    ru: { noun: "oblast", nouns: "oblasts", Nouns: "Oblasts", region: "russia", style: "russia", count: 83,
      load: once("ru", () => GG.loadRU(geoWorld.lakes)) },
    // Britain and Ireland: the parts are counties, and county towns stand in for capitals
    uk: { noun: "county", nouns: "counties", Nouns: "Counties", cap: "county town", caps: "county towns", region: "uk", style: "uk",
      set: "Historic", load: once("uk", () => GG.loadUK("historic", geoWorld.lakes)) },
    ukc: { noun: "county", nouns: "counties", Nouns: "Counties", cap: "county town", caps: "county towns", region: "ukc", style: "uk",
      set: "Ceremonial", load: once("ukc", () => GG.loadUK("ceremonial", geoWorld.lakes)) },
    // Learning mode's view of the UK and Ireland: just the five countries, each with a card and "Focus on ..." to its counties
    ukn: { noun: "country", nouns: "countries", Nouns: "Countries", region: "ukn", style: "uk",
      load: once("ukn", () => GG.loadUKNations(geoWorld.lakes)) },
  };
  // The country maps built by tools/build_country.py (jobs/overnight_v2.md): one row each, one loader
  // (GG.loadCountry) and one Learning card (showCountryCard). `credit`: a line on the map for a source whose licence asks
  // for it (Latvia's geoBoundaries shapes). `special`: the card's country-specific fact (`specials`: several, [label, fact key]); `set`: the
  // dataset that's the other set of the same country (Belgium's provinces and regions); `sub`: a second set, not
  // listed on its own in the Countries tab.
  const NEW_MAPS = {
    at: { a3: "AUT", name: "Austria", noun: "state", nouns: "states", Nouns: "States", style: "austria", count: 9, lang: "German", special: "Ski resorts and peaks" },
    cz: { a3: "CZE", name: "Czechia", noun: "region", nouns: "regions", Nouns: "Regions", style: "czechia", count: 14, lang: "Czech", special: "Historic land" },
    pl: { a3: "POL", name: "Poland", noun: "voivodeship", nouns: "voivodeships", Nouns: "Voivodeships", style: "poland", count: 16, lang: "Polish", special: "Before 1918" },
    // the Netherlands: land areas (the provinces' totals include the IJsselmeer and the Wadden Sea)
    nl: { a3: "NLD", name: "Netherlands", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "netherlands", count: 12, lang: "Dutch",
      landArea: true, special: "Land from the sea" },
    // Belgium: two sets, like Spain's: the 10 provinces and Brussels, and the 3 regions (flags in data/flags/be/)
    be: { a3: "BEL", name: "Belgium", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "belgium", count: 11,
      special: "Language community", set: "ber" },
    ber: { a3: "BEL", name: "Belgium", noun: "region", nouns: "regions", Nouns: "Regions", style: "belgium", region: "belgiumr", count: 3,
      special: "Language community", set: "be", sub: true, flagDir: "be" },
    // Sweden: games 5 and 6 use the county coats of arms
    se: { a3: "SWE", name: "Sweden", noun: "county", nouns: "counties", Nouns: "Counties", style: "sweden", count: 21, lang: "Swedish", emblems: true,
      specials: [["Historic land", "land"], ["Sámi area", "sami"], ["Swedish invention", "invention"]] },
    // South Africa: no flag games (no official provincial flags); Lesotho and Eswatini drawn in their own colours, in Learning mode
    za: { a3: "ZAF", name: "South Africa", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "southafrica", count: 9, cont: "Africa",
      noFlags: true, lang: "the main local language", specials: [["Home languages", "langs"], ["Wildlife", "wildlife"], ["Before 1994", "before"]] },
    // New Zealand: the 16 regions and the Chatham Islands (moved across the date line, with an oval); no flag games
    nz: { a3: "NZL", name: "New Zealand", noun: "region", nouns: "regions", Nouns: "Regions", style: "newzealand", count: 17, cont: "Oceania",
      noFlags: true, lang: "Māori", specials: [["Māori name and iwi", "maori"], ["Island", "island"], ["Film location", "film"]] },
    // Portugal: 18 districts and the Azores and Madeira (in insets); no games 5 and 6 (the districts have no arms of their own)
    pt: { a3: "PRT", name: "Portugal", noun: "district", nouns: "districts", Nouns: "Districts", style: "portugal", count: 20, noFlags: true,
      lang: "Portuguese", specials: [["Wine region", "wine"], ["Historic province", "province"], ["Age of Discovery", "discovery"]] },
    // Colombia: 32 departments and Bogotá (a circle); San Andrés in an inset; flag games
    co: { a3: "COL", name: "Colombia", noun: "department", nouns: "departments", Nouns: "Departments", style: "colombia", count: 33, cont: "South America",
      lang: "Spanish", specials: [["Natural region", "region"], ["Famous crop", "crop"], ["Music", "music"]] },
    // Switzerland: 26 cantons, flag games; circles for Basel-Stadt, Appenzell Innerrhoden and Zug
    ch: { a3: "CHE", name: "Switzerland", noun: "canton", nouns: "cantons", Nouns: "Cantons", style: "switzerland", count: 26,
      lang: "the local language", specials: [["Language", "language"], ["Joined the Confederation", "joined"], ["Cheese or chocolate", "cheese"]] },
    // Chile: 16 regions, flag games; Easter Island (enlarged) and the Juan Fernández Islands in insets
    cl: { a3: "CHL", name: "Chile", noun: "region", nouns: "regions", Nouns: "Regions", style: "chile", count: 16, cont: "South America",
      lang: "Spanish", specials: [["Climate", "climate"], ["Wine valley or mine", "valley"], ["Indigenous peoples", "peoples"]] },
    // Malaysia: 13 states and 3 federal territories; East Malaysia in an inset below the peninsula; flag games
    my: { a3: "MYS", name: "Malaysia", noun: "state", nouns: "states and territories", Nouns: "States", style: "malaysia", count: 16, cont: "Asia",
      lang: "Malay", specials: [["Ruler", "ruler"], ["Main ethnic groups", "ethnic"], ["Peninsula or Borneo", "half"]] },
    // South Korea: 16 divisions (Gwangju and South Jeolla merged in July 2026); Hangul names on the cards; Dokdo dotted
    kr: { a3: "KOR", name: "South Korea", noun: "province", nouns: "provinces and cities", Nouns: "Provinces & cities", style: "southkorea", count: 16,
      cont: "Asia", lang: "Korean (Hangul)", specials: [["Famous food", "food"], ["Historic kingdom", "kingdom"]] },
    // Peru: 24 departments, Lima Province and Callao (circles for both); flag games
    pe: { a3: "PER", name: "Peru", noun: "department", nouns: "departments", Nouns: "Departments", style: "peru", count: 26, cont: "South America",
      lang: "Spanish", specials: [["Natural region", "region"], ["Ancient civilisation", "civ"], ["Quechua or Aymara", "quechua"]] },
    // Egypt: 27 governorates; games 5 and 6 use flags, or the emblem where there is no flag; Arabic names; Hala'ib dotted, Bir Tawil grey
    eg: { a3: "EGY", name: "Egypt", noun: "governorate", nouns: "governorates", Nouns: "Governorates", style: "egypt", count: 27, cont: "Africa",
      emblem: "flag or emblem", emblems: "flags and emblems", lang: "Arabic", specials: [["Part of Egypt", "part"], ["Ancient sites", "sites"]] },
    // Estonia: 15 counties; flag games
    ee: { a3: "EST", name: "Estonia", noun: "county", nouns: "counties", Nouns: "Counties", style: "estonia", count: 15, lang: "Estonian",
      specials: [["Islands or manor", "islands"], ["Song festival", "song"], ["Tech", "tech"]] },
    // Lithuania: 10 counties; flag games
    lt: { a3: "LTU", name: "Lithuania", noun: "county", nouns: "counties", Nouns: "Counties", style: "lithuania", count: 10, lang: "Lithuanian",
      specials: [["Ethnographic region", "eth"], ["Basketball club", "basket"], ["Hill fort or castle", "fort"]] },
    // Latvia: the 5 planning regions (dissolved from geoBoundaries' municipalities); no flag games (no regional flags)
    lv: { a3: "LVA", name: "Latvia", noun: "region", nouns: "regions", Nouns: "Regions", style: "latvia", count: 5, noFlags: true, lang: "Latvian",
      specials: [["Historic land", "land"], ["Amber or coast", "amber"], ["Folk song (dainas)", "dainas"]],
      credit: "Regions: geoBoundaries (Geoportal of Latvia), CC BY 4.0." },
    // Iceland: 8 regions (Reykjavík merged into the Capital Region); no flag games (no regional flags)
    is: { a3: "ISL", name: "Iceland", noun: "region", nouns: "regions", Nouns: "Regions", style: "iceland", count: 8, noFlags: true, lang: "Icelandic",
      specials: [["Volcano or glacier", "volc"], ["Geothermal", "geo"], ["Saga", "saga"]] },
    // Denmark: 5 regions, Bornholm in an inset; no flag games (the regions have logos, not flags)
    dk: { a3: "DNK", name: "Denmark", noun: "region", nouns: "regions", Nouns: "Regions", style: "denmark", count: 5, noFlags: true, lang: "Danish",
      specials: [["Islands", "islands"], ["Viking heritage", "viking"], ["Danish design", "design"]] },
    // Finland: 19 regions, Åland included; games 5 and 6 use the coats of arms
    fi: { a3: "FIN", name: "Finland", noun: "region", nouns: "regions", Nouns: "Regions", style: "finland", count: 19, lang: "Finnish", emblems: true,
      specials: [["Lakes and forest", "lakes"], ["Language", "lang"], ["Sauna and sisu", "sauna"]] },
    // Norway: the 15 counties of 2024 (Svalbard and Jan Mayen left off); games 5 and 6 use the coats of arms
    no: { a3: "NOR", name: "Norway", noun: "county", nouns: "counties", Nouns: "Counties", style: "norway", count: 15, lang: "Norwegian", emblems: true,
      specials: [["Fjord or glacier", "fjord"], ["Sámi area", "sami"], ["Oil, fish and power", "resource"]] },
    // Hungary: 19 counties and Budapest; games 5 and 6 use the coats of arms
    hu: { a3: "HUN", name: "Hungary", noun: "county", nouns: "counties", Nouns: "Counties", style: "hungary", count: 20, lang: "Hungarian", emblems: true,
      specials: [["Historic region", "region"], ["Wine region", "wine"], ["Thermal bath", "bath"]] },
    // Romania: 41 counties and Bucharest; games 5 and 6 use the coats of arms
    ro: { a3: "ROU", name: "Romania", noun: "county", nouns: "counties", Nouns: "Counties", style: "romania", count: 42, lang: "Romanian", emblems: true,
      specials: [["Historic province", "prov"], ["Castle or monastery", "castle"], ["Mountains and Delta", "nature"]] },
    // Greece: 13 regions and Mount Athos (a circle); no flag games (the regions have no official flags)
    gr: { a3: "GRC", name: "Greece", noun: "region", nouns: "regions", Nouns: "Regions", style: "greece", count: 14, noFlags: true, lang: "Greek",
      specials: [["Ancient site or myth", "myth"], ["Island group", "isles"], ["Olive oil, feta or wine", "food"]] },
    // Ukraine: 24 oblasts, Kyiv, Crimea and Sevastopol (the recognised borders; the occupied areas dotted from the disputes layer)
    ua: { a3: "UKR", name: "Ukraine", noun: "region", nouns: "regions", Nouns: "Regions", style: "ukraine", count: 27, lang: "Ukrainian",
      specials: [["Historic region", "hist"], ["Occupied?", "occ"], ["Famous dish", "dish"]] },
    // Turkey: 81 provinces, with its 7 geographic regions as a region filter; listed in Europe and Asia; no flag games (the provinces have logos)
    tr: { a3: "TUR", name: "Turkey", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "turkey", count: 81, noFlags: true, lang: "Turkish",
      cont: ["Europe", "Asia"], groups: [["mar", "Marmara"], ["aeg", "Aegean"], ["med", "Mediterranean"], ["cen", "Central Anatolia"], ["blk", "Black Sea"],
      ["eas", "Eastern Anatolia"], ["sea", "Southeastern Anatolia"]],
      specials: [["Region", "region"], ["Ancient civilisation", "civ"], ["Kebab or sweet", "food"]] },
    // Pakistan: 4 provinces, Islamabad, Gilgit-Baltistan and Azad Kashmir (disputed, on their cards); flags for five (Islamabad and Gilgit-Baltistan sit the flag games out)
    pk: { a3: "PAK", name: "Pakistan", noun: "region", nouns: "regions", Nouns: "Regions", style: "pakistan", count: 7, lang: "Urdu", cont: "Asia",
      specials: [["Main language", "lang"], ["River or mountains", "geo"], ["Ancient site", "site"]] },
    // Thailand: 76 provinces and Bangkok, with the 6 regions as a region filter; no flag games (the seals' licences aren't checked yet)
    th: { a3: "THA", name: "Thailand", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "thailand", count: 77, noFlags: true, lang: "Thai", cont: "Asia",
      groups: [["n", "North"], ["ne", "Northeast (Isan)"], ["c", "Central"], ["e", "East"], ["w", "West"], ["s", "South"]],
      specials: [["Region", "region"], ["Temple or mosque", "temple"], ["Festival", "festival"]] },
    // Vietnam: the 34 provinces and cities of the 2025 reform; no flag games
    vn: { a3: "VNM", name: "Vietnam", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "vietnam", count: 34, noFlags: true, lang: "Vietnamese", cont: "Asia",
      specials: [["North, Centre or South", "part"], ["Famous dish", "dish"], ["History site", "hist"]] },
    // the Philippines: 18 regions (from geoBoundaries' provinces, credited); no flag games
    ph: { a3: "PHL", name: "Philippines", focus: "the Philippines", noun: "region", nouns: "regions", Nouns: "Regions", style: "philippines", count: 18, noFlags: true, lang: "Filipino", cont: "Asia",
      credit: "Regions: geoBoundaries (NAMRIA, PSA, OCHA), CC BY 3.0 IGO.",
      specials: [["Island group", "group"], ["Main language", "lang"], ["Volcano or beach", "volc"]] },
    // Indonesia: the 38 provinces since the Papua splits (from geoBoundaries' regencies, credited); no flag games
    id: { a3: "IDN", name: "Indonesia", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "indonesia", count: 38, noFlags: true, lang: "Indonesian", cont: "Asia",
      credit: "Provinces: geoBoundaries (BPS, WFP, OCHA), CC BY 3.0 IGO.",
      specials: [["Island", "island"], ["Main ethnic group", "ethnic"], ["Dance or craft", "dance"]] },
    // Saudi Arabia: 13 regions; no flag games
    sa: { a3: "SAU", name: "Saudi Arabia", noun: "region", nouns: "regions", Nouns: "Regions", style: "saudi", count: 13, noFlags: true, lang: "Arabic", cont: "Asia",
      specials: [["Holy site or old town", "holy"], ["Desert or mountains", "terrain"], ["Famous dish", "dish"]] },
    // Iran: 31 provinces; no flag games
    ir: { a3: "IRN", name: "Iran", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "iran", count: 31, noFlags: true, lang: "Persian", cont: "Asia",
      specials: [["Main ethnic group", "ethnic"], ["Ancient site", "site"], ["Carpet or craft", "craft"]] },
    // Ethiopia: 12 regions and 2 chartered cities (2023; the old Southern Nations region split with OpenStreetMap-derived woredas, credited); flags
    et: { a3: "ETH", name: "Ethiopia", noun: "region", nouns: "regions", Nouns: "Regions", style: "ethiopia", count: 14, lang: "Amharic", cont: "Africa",
      credit: "Southern regions: geoBoundaries woredas, © OpenStreetMap contributors (ODbL).",
      specials: [["People and language", "ethnic"], ["Kingdom or church", "kingdom"], ["Coffee", "coffee"]] },
    // Kenya: 47 counties (geoBoundaries, public domain); no flag games
    ke: { a3: "KEN", name: "Kenya", noun: "county", nouns: "counties", Nouns: "Counties", style: "kenya", count: 47, noFlags: true, lang: "Swahili", cont: "Africa",
      specials: [["Main ethnic group", "ethnic"], ["Wildlife park", "park"], ["Former province", "prov"]] },
    // Morocco: its regions north of Western Sahara (11, cut at 27°40'N); Western Sahara disputed grey in two shades; no flag games
    ma: { a3: "MAR", name: "Morocco", noun: "region", nouns: "regions", Nouns: "Regions", style: "morocco", count: 11, noFlags: true, lang: "Arabic and Tamazight", cont: "Africa",
      credit: "Regions: geoBoundaries, © OpenStreetMap contributors (ODbL).",
      specials: [["Amazigh area", "amazigh"], ["Medina or kasbah", "medina"], ["Famous dish", "dish"]] },
    // Slovakia: 8 self-governing regions; games 5 and 6 use the coats of arms
    sk: { a3: "SVK", name: "Slovakia", noun: "region", nouns: "regions", Nouns: "Regions", style: "slovakia", count: 8, lang: "Slovak", emblems: true,
      specials: [["Historic region", "region"], ["Castle", "castle"], ["Tatras, mountains or caves", "tatras"]] },
    // Slovenia: the 12 statistical regions (dissolved from Natural Earth's municipalities); no flag games
    si: { a3: "SVN", name: "Slovenia", noun: "region", nouns: "regions", Nouns: "Regions", style: "slovenia", count: 12, noFlags: true, lang: "Slovene",
      specials: [["Historic region", "region"], ["Caves or Alps", "caves"], ["Wine region", "wine"]] },
    // Bulgaria: 28 provinces (Sofia City and Sofia Province apart); no flag games (4 of 28 coats of arms on Commons, shown on their cards)
    bg: { a3: "BGR", name: "Bulgaria", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "bulgaria", count: 28, noFlags: true, lang: "Bulgarian",
      specials: [["Historic region", "region"], ["Orthodox monastery", "monastery"], ["Rose oil, yoghurt or wine", "rose"]] },
    // Croatia: 20 counties and the City of Zagreb; games 5 and 6 use the coats of arms
    hr: { a3: "HRV", name: "Croatia", noun: "county", nouns: "counties", Nouns: "Counties", style: "croatia", count: 21, lang: "Croatian", emblems: true,
      specials: [["Historic region", "region"], ["Island or beach", "island"], ["Roman or Venetian heritage", "heritage"]] },
    // Serbia: 24 districts outside Kosovo and the City of Belgrade; Kosovo grey, its whole-country dispute tappable on this map; no flag games
    rs: { a3: "SRB", name: "Serbia", noun: "district", nouns: "districts", Nouns: "Districts", style: "serbia", count: 25, noFlags: true, lang: "Serbian", disputes: { XKX: "T-KOS" },
      specials: [["Historic region", "region"], ["Monastery", "monastery"], ["Danube or river site", "rsite"]] },
    // Uruguay: 19 departments; no flag games (17 of 19 flags on Commons, shown on their cards)
    uy: { a3: "URY", name: "Uruguay", noun: "department", nouns: "departments", Nouns: "Departments", style: "uruguay", count: 19, noFlags: true, lang: "Spanish", cont: "South America",
      specials: [["Coast or interior", "zone"], ["Beach or port", "beach"], ["Gaucho, mate or asado", "gaucho"]] },
    // Bolivia: 9 departments; flags
    bo: { a3: "BOL", name: "Bolivia", noun: "department", nouns: "departments", Nouns: "Departments", style: "bolivia", count: 9, lang: "Quechua and Aymara", cont: "South America",
      specials: [["Altiplano, valleys or lowlands", "zone"], ["Indigenous language", "lang"], ["Salt flat, lake or mine", "salt"]] },
    // Cuba: 15 provinces and Isla de la Juventud; Guantánamo Bay from the disputes layer; no flag games (10 coats of arms, on their cards)
    cu: { a3: "CUB", name: "Cuba", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "cuba", count: 16, noFlags: true, lang: "Spanish", cont: "North America",
      specials: [["Music or dance", "music"], ["Cigars, sugar or rum", "cigar"], ["Revolution site", "revolution"]] },
    // Ecuador: 24 provinces, the Galápagos in a framed inset; flags
    ec: { a3: "ECU", name: "Ecuador", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "ecuador", count: 24, lang: "Spanish", cont: "South America",
      specials: [["Region", "region"], ["Volcano", "volcano"], ["Indigenous people", "people"]] },
    // Venezuela: 23 states and the Capital District (the Federal Dependencies left off); Guayana Esequiba from the disputes layer; flags
    ve: { a3: "VEN", name: "Venezuela", noun: "state", nouns: "states", Nouns: "States", style: "venezuela", count: 24, lang: "Spanish", cont: "South America",
      specials: [["Region", "region"], ["Oil or mining", "oil"], ["Waterfall, tepui or lake", "falls"]] },
    // Sri Lanka: 9 provinces (merged from Natural Earth's 25 districts); flags
    lk: { a3: "LKA", name: "Sri Lanka", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "srilanka", count: 9, lang: "Sinhala and Tamil", cont: "Asia",
      specials: [["Main language", "language"], ["Tea", "tea"], ["Ancient city or temple", "ancient"]] },
    // Bangladesh: 8 divisions (geoBoundaries, CC0); no flag games
    bd: { a3: "BGD", name: "Bangladesh", noun: "division", nouns: "divisions", Nouns: "Divisions", style: "bangladesh", count: 8, noFlags: true, lang: "Bengali", cont: "Asia",
      specials: [["Big river", "river"], ["Textiles, jute or tea", "textile"], ["Mangroves, hills or beach", "nature"]] },
    // Nepal: 7 provinces (geoBoundaries, Survey Department of Nepal, credited); Kalapani from the disputes layer; no flag games
    np: { a3: "NPL", name: "Nepal", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "nepal", count: 7, noFlags: true, lang: "Nepali", cont: "Asia",
      credit: "Provinces: geoBoundaries (Survey Department of Nepal), CC BY 3.0 IGO.",
      specials: [["Himalayan peak", "peak"], ["Main ethnic group", "ethnic"], ["Temple or stupa", "temple"]] },
    // Uzbekistan: 12 regions, Karakalpakstan and Tashkent city; no flag games
    uz: { a3: "UZB", name: "Uzbekistan", noun: "region", nouns: "regions", Nouns: "Regions", style: "uzbekistan", count: 14, noFlags: true, lang: "Uzbek", cont: "Asia",
      specials: [["Silk Road city", "silk"], ["Craft", "craft"], ["Khanate or empire", "khanate"]] },
    // Kazakhstan: 17 regions (the 2022 map, from OpenStreetMap, credited) and 3 cities; no flag games
    kz: { a3: "KAZ", name: "Kazakhstan", noun: "region", nouns: "regions", Nouns: "Regions", style: "kazakhstan", count: 20, noFlags: true, lang: "Kazakh", cont: "Asia",
      credit: "Regions: © OpenStreetMap contributors (ODbL).",
      specials: [["Steppe, desert or mountains", "land"], ["Mineral resource", "mineral"], ["Nomadic heritage or space", "heritage"]] },
    // Tunisia: 24 governorates (OpenStreetMap, credited: Natural Earth has 23); no flag games
    tn: { a3: "TUN", name: "Tunisia", noun: "governorate", nouns: "governorates", Nouns: "Governorates", style: "tunisia", count: 24, noFlags: true, lang: "Arabic", cont: "Africa",
      credit: "Governorates: © OpenStreetMap contributors (ODbL).",
      specials: [["Coast, interior or Sahara", "zone"], ["Carthage, Roman or Islamic site", "site"], ["Olive oil or dates", "olive"]] },
    // Ghana: 16 regions since 2019 (dissolved from geoBoundaries' districts, credited); no flag games
    gh: { a3: "GHA", name: "Ghana", noun: "region", nouns: "regions", Nouns: "Regions", style: "ghana", count: 16, noFlags: true, lang: "the main local language", cont: "Africa",
      credit: "Regions: geoBoundaries districts (USAID, Ghana Statistical Service), CC BY 4.0.",
      specials: [["Main ethnic group", "ethnic"], ["Traditional kingdom", "kingdom"], ["Cocoa or gold", "cocoa"]] },
    // Tanzania: 31 regions (geoBoundaries, NBS, credited), Zanzibar's 5 in island ovals; Lake Malawi from the disputes layer; no flag games
    tz: { a3: "TZA", name: "Tanzania", noun: "region", nouns: "regions", Nouns: "Regions", style: "tanzania", count: 31, noFlags: true, lang: "Swahili", cont: "Africa",
      credit: "Regions: geoBoundaries (National Bureau of Statistics), CC BY 4.0.",
      specials: [["Safari park or mountain", "park"], ["Main ethnic group", "ethnic"], ["Swahili coast or spice island", "coast"]] },
    // DR Congo: 26 provinces since 2015 (geoBoundaries, OpenStreetMap-derived, credited); no flag games
    cd: { a3: "COD", name: "DR Congo", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "drcongo", count: 26, noFlags: true, lang: "French", cont: "Africa",
      credit: "Provinces: geoBoundaries, © OpenStreetMap contributors (ODbL).",
      specials: [["Main language", "lang"], ["Mineral", "mineral"], ["River or rainforest", "rforest"]] },
    // Algeria: the 69 wilayas since the 2025 law (OpenStreetMap, credited; El Aricha from its daïras); no flag games
    dz: { a3: "DZA", name: "Algeria", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "algeria", count: 69, noFlags: true, lang: "Arabic and Tamazight", cont: "Africa",
      credit: "Wilayas: © OpenStreetMap contributors (ODbL).",
      specials: [["Region", "region"], ["Amazigh area", "amazigh"], ["Roman or ancient ruins", "ruins"]] },
    // Belarus: 6 regions and Minsk City; games 5 and 6 use the coats of arms
    by: { a3: "BLR", name: "Belarus", noun: "region", nouns: "regions", Nouns: "Regions", style: "belarus", count: 7, lang: "Belarusian and Russian", emblems: true,
      specials: [["Forest or nature reserve", "forest"], ["Castle", "castle"], ["World War II memorial", "ww2"]] },
    // North Macedonia: the 8 statistical regions (merged from Natural Earth's municipalities); no flag games
    mk: { a3: "MKD", name: "North Macedonia", noun: "region", nouns: "regions", Nouns: "Regions", style: "macedonia", count: 8, noFlags: true, lang: "Macedonian and Albanian",
      specials: [["Lake or mountain", "lake"], ["Ottoman or Byzantine heritage", "heritage"], ["Main ethnic groups", "ethnic"]] },
    // Albania: 12 counties; games 5 and 6 use the coats of arms
    al: { a3: "ALB", name: "Albania", noun: "county", nouns: "counties", Nouns: "Counties", style: "albania", count: 12, lang: "Albanian", emblems: true,
      specials: [["Beach or coast", "beach"], ["Ottoman or ancient heritage", "heritage"], ["Castle", "castle"]] },
    // Moldova: 32 districts, Chișinău, Bălți, Bender and Gagauzia; Transnistria disputed grey (its dispute card from the disputes layer); no flag games (34 of 36 flags, on their cards)
    md: { a3: "MDA", name: "Moldova", noun: "district", nouns: "districts", Nouns: "Districts", style: "moldova", count: 36, noFlags: true, lang: "Romanian",
      specials: [["Wine or cellar", "wine"], ["Monastery", "monastery"], ["Ethnic and language mix", "mix"]] },
    // Bosnia and Herzegovina: the Federation's 10 cantons, Republika Srpska and Brčko District, with the two entities as a region filter; no flag games (disputed symbols; flags and arms on the cards)
    ba: { a3: "BIH", name: "Bosnia and Herzegovina", noun: "part", nouns: "parts", Nouns: "Cantons and entities", style: "bosnia", count: 12, noFlags: true, lang: "Bosnian, Croatian and Serbian",
      groupField: "entity", groups: [["fbih", "Federation of Bosnia and Herzegovina"], ["rs", "Republika Srpska"]],
      specials: [["Entity", "entity"], ["Ottoman or Austro-Hungarian heritage", "heritage"], ["River, waterfall or bridge", "water"]] },
    // Armenia: 10 provinces and Yerevan; Armenian script on the cards; no flag games (1 flag, 4 coats of arms)
    am: { a3: "ARM", name: "Armenia", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "armenia", count: 11, noFlags: true, lang: "Armenian", cont: "Asia",
      specials: [["Monastery or church", "monastery"], ["Mount Ararat or Lake Sevan", "ararat"], ["Khachkar or script heritage", "khachkar"]] },
    // Jordan: 12 governorates; no flag games
    jo: { a3: "JOR", name: "Jordan", noun: "governorate", nouns: "governorates", Nouns: "Governorates", style: "jordan", count: 12, noFlags: true, lang: "Arabic", cont: "Asia",
      specials: [["Ancient site", "site"], ["Desert or the Dead Sea", "desert"], ["Bedouin heritage", "bedouin"]] },
    // Georgia: 9 regions, Adjara and Tbilisi; Abkhazia and South Ossetia disputed grey (their dispute cards from the disputes layer); Georgian script on the cards; no flag games
    ge: { a3: "GEO", name: "Georgia", noun: "region", nouns: "regions", Nouns: "Regions", style: "georgia", count: 11, noFlags: true, lang: "Georgian", cont: ["Europe", "Asia"],
      specials: [["Wine region or grape", "wine"], ["Monastery or church", "church"], ["Mountains", "mountains"]] },
    // Azerbaijan: the 14 economic regions of 2021 (dissolved from Natural Earth's districts); no flag games
    az: { a3: "AZE", name: "Azerbaijan", noun: "region", nouns: "regions", Nouns: "Economic regions", style: "azerbaijan", count: 14, noFlags: true, lang: "Azerbaijani", cont: ["Europe", "Asia"],
      specials: [["Oil or gas", "oil"], ["Mud volcanoes or nature", "nature"], ["Carpet or mugham", "carpet"]] },
    // Iraq: 19 governorates (Halabja since 2025, cut from Sulaymaniyah with OpenStreetMap's district, credited), the Kurdistan Region as a region filter; no flag games
    iq: { a3: "IRQ", name: "Iraq", noun: "governorate", nouns: "governorates", Nouns: "Governorates", style: "iraq", count: 19, noFlags: true, lang: "Arabic and Kurdish", cont: "Asia",
      credit: "Halabja: © OpenStreetMap contributors (ODbL).", groupField: "krd", groups: [["krd", "Kurdistan Region"], ["fed", "Federal Iraq"]],
      specials: [["Ancient site", "site"], ["Tigris, Euphrates or marshes", "river"], ["Kurdistan Region or Federal Iraq", "krd"]] },
    // the United Arab Emirates: 7 emirates with their exclaves; games 5 and 6 use their flags
    ae: { a3: "ARE", name: "United Arab Emirates", focus: "the United Arab Emirates", noun: "emirate", nouns: "emirates", Nouns: "Emirates", style: "uae", count: 7, lang: "Arabic", cont: "Asia",
      specials: [["Landmark tower or island", "tower"], ["Pearling or oil history", "pearl"], ["Joined the federation", "joined"]] },
    // Oman: 11 governorates (Musandam and Madha where they are); no flag games
    om: { a3: "OMN", name: "Oman", noun: "governorate", nouns: "governorates", Nouns: "Governorates", style: "oman", count: 11, noFlags: true, lang: "Arabic", cont: "Asia",
      specials: [["Fort", "fort"], ["Frankincense or dhows", "frankincense"], ["Wadi or mountain", "wadi"]] },
    // Costa Rica: 7 provinces, Cocos Island in a framed inset; games 5 and 6 use the flags
    cr: { a3: "CRI", name: "Costa Rica", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "costarica", count: 7, lang: "Spanish", cont: "North America",
      specials: [["National park or volcano", "park"], ["Wildlife", "wildlife"], ["Coffee or ecotourism", "coffee"]] },
    // Honduras: 18 departments, the Bay Islands in an oval; no flag games (7 flags of 18, on their cards)
    hn: { a3: "HND", name: "Honduras", noun: "department", nouns: "departments", Nouns: "Departments", style: "honduras", count: 18, noFlags: true, lang: "Spanish", cont: "North America",
      specials: [["Maya site or Garifuna heritage", "maya"], ["Reef, island or beach", "reef"], ["Coffee or banana history", "banana"]] },
    // Guatemala: 22 departments; no flag games (17 flags of 22, on their cards)
    gt: { a3: "GTM", name: "Guatemala", noun: "department", nouns: "departments", Nouns: "Departments", style: "guatemala", count: 22, noFlags: true, lang: "Spanish and Maya languages", cont: "North America",
      specials: [["Maya site", "maya"], ["Volcano or lake", "volcano"], ["Indigenous language", "lang"]] },
    // the Dominican Republic: 31 provinces and the National District; no flag games
    do: { a3: "DOM", name: "Dominican Republic", focus: "the Dominican Republic", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "dominican", count: 32, noFlags: true, lang: "Spanish", cont: "North America",
      specials: [["Beach or resort", "beach"], ["Colonial heritage", "colonial"], ["Baseball", "baseball"]] },
    // Panama: 10 provinces and 4 comarcas (OpenStreetMap, credited: Panamá Oeste and Naso Tjër Di); no flag games (13 flags of 14, on their cards)
    pa: { a3: "PAN", name: "Panama", noun: "province", nouns: "provinces", Nouns: "Provinces and comarcas", style: "panama", count: 14, noFlags: true, lang: "Spanish", cont: "North America",
      credit: "Provinces: © OpenStreetMap contributors (ODbL).",
      specials: [["The canal or a port", "canal"], ["Indigenous people", "people"], ["Islands or rainforest", "islands"]] },
    // Mozambique: 10 provinces and Maputo City; no flag games
    mz: { a3: "MOZ", name: "Mozambique", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "mozambique", count: 11, noFlags: true, lang: "Portuguese", cont: "Africa",
      specials: [["Beach, island or reef", "beach"], ["Portuguese heritage", "heritage"], ["Main language besides Portuguese", "lang"]] },
    // Mongolia: 21 provinces (aimags) and Ulaanbaatar; games 5 and 6 use the coats of arms
    mn: { a3: "MNG", name: "Mongolia", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "mongolia", count: 22, lang: "Mongolian", cont: "Asia", emblems: true,
      specials: [["Nomadic life or the ger", "nomad"], ["Desert or steppe", "desert"], ["Naadam sport", "naadam"]] },
    // Côte d'Ivoire: the 14 districts (geoBoundaries, credited); no flag games
    ci: { a3: "CIV", name: "Côte d'Ivoire", noun: "district", nouns: "districts", Nouns: "Districts", style: "ivorycoast", count: 14, noFlags: true, lang: "French", cont: "Africa",
      credit: "Districts: geoBoundaries (World Bank, OCHA), CC BY 4.0.",
      specials: [["Cocoa or coffee", "cocoa"], ["Main ethnic group", "ethnic"], ["Music or masks", "music"]] },
    // Myanmar: 7 regions, 7 states and the Naypyidaw Union Territory (OpenStreetMap, credited); Burmese script on the cards; games 5 and 6 use the flags
    mm: { a3: "MMR", name: "Myanmar", noun: "region", nouns: "regions", Nouns: "States and regions", style: "myanmar", count: 15, lang: "Burmese", cont: "Asia",
      credit: "States and regions: © OpenStreetMap contributors (ODbL).",
      specials: [["Pagoda or temple", "pagoda"], ["Main ethnic group", "ethnic"], ["Lake or river", "river"]] },
    // Uganda: the 4 regions (dissolved from geoBoundaries' counties); no flag games
    ug: { a3: "UGA", name: "Uganda", noun: "region", nouns: "regions", Nouns: "Regions", style: "uganda", count: 4, noFlags: true, lang: "English, Swahili and Luganda", cont: "Africa",
      specials: [["Traditional kingdom", "kingdom"], ["Wildlife, the Nile or lakes", "wildlife"], ["Main ethnic group", "ethnic"]] },
    // Zambia: 10 provinces; no flag games
    zm: { a3: "ZMB", name: "Zambia", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "zambia", count: 10, noFlags: true, lang: "English", cont: "Africa",
      specials: [["Copper or mining", "mining"], ["Main language", "lang"], ["Traditional ceremony", "ceremony"]] },
    // Senegal: 14 regions (the Gambia its own country, grey); no flag games
    sn: { a3: "SEN", name: "Senegal", noun: "region", nouns: "regions", Nouns: "Regions", style: "senegal", count: 14, noFlags: true, lang: "French and Wolof", cont: "Africa",
      specials: [["Main ethnic group", "ethnic"], ["Music or wrestling", "music"], ["Fishing, groundnuts or trade", "trade"]] },
    // Cameroon: 10 regions; no flag games
    cm: { a3: "CMR", name: "Cameroon", noun: "region", nouns: "regions", Nouns: "Regions", style: "cameroon", count: 10, noFlags: true, lang: "French and English", cont: "Africa",
      specials: [["Anglophone or Francophone", "lang"], ["Main ethnic group", "ethnic"], ["Traditional kingdom", "kingdom"]] },
    // Madagascar: the 24 regions (dissolved from geoBoundaries' districts, credited), the 6 former provinces as a region filter; no flag games
    mg: { a3: "MDG", name: "Madagascar", noun: "region", nouns: "regions", Nouns: "Regions", style: "madagascar", count: 24, noFlags: true, lang: "Malagasy and French", cont: "Africa",
      credit: "Regions: geoBoundaries districts (BNGRC, OCHA), CC BY 3.0 IGO.", groupField: "province",
      groups: [["tn", "Antananarivo"], ["ts", "Antsiranana"], ["mj", "Mahajanga"], ["tm", "Toamasina"], ["fn", "Fianarantsoa"], ["tl", "Toliara"]],
      specials: [["Wildlife found only there", "wildlife"], ["Main ethnic group", "ethnic"], ["Vanilla, cloves or crop", "crop"]] },
    // Angola: the 21 provinces of 2025 (OpenStreetMap, credited; Icolo e Bengo as the hole among the 20 mapped), Cabinda drawn in place; no flag games
    ao: { a3: "AGO", name: "Angola", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "angola", count: 21, noFlags: true, lang: "Portuguese", cont: "Africa",
      credit: "Provinces: © OpenStreetMap contributors (ODbL).",
      specials: [["Oil, diamonds or coffee", "oil"], ["Main ethnic group", "ethnic"], ["Music or dance", "music"]] },
    // Kyrgyzstan: 7 regions, Bishkek and Osh (OpenStreetMap, credited); the Uzbek and Tajik enclaves are their own countries; games 5 and 6 use the flags
    kg: { a3: "KGZ", name: "Kyrgyzstan", noun: "region", nouns: "regions", Nouns: "Regions", style: "kyrgyzstan", count: 9, lang: "Kyrgyz and Russian", cont: "Asia",
      credit: "Regions: © OpenStreetMap contributors (ODbL).",
      specials: [["Lake or mountain", "lake"], ["Nomadic tradition", "nomad"], ["Silk Road heritage", "silk"]] },
    // Cambodia: 24 provinces and Phnom Penh (geoBoundaries, OpenStreetMap-derived, credited); Khmer script on the cards; no flag games
    kh: { a3: "KHM", name: "Cambodia", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "cambodia", count: 25, noFlags: true, lang: "Khmer", cont: "Asia",
      credit: "Provinces: geoBoundaries, © OpenStreetMap contributors (ODbL).",
      specials: [["Temple", "temple"], ["River or lake", "river"], ["Khmer Empire or modern history", "history"]] },
    // Laos: 17 provinces and Vientiane Prefecture (geoBoundaries, OpenStreetMap-derived, credited); Lao script on the cards; no flag games
    la: { a3: "LAO", name: "Laos", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "laos", count: 18, noFlags: true, lang: "Lao", cont: "Asia",
      credit: "Provinces: geoBoundaries, © OpenStreetMap contributors (ODbL).",
      specials: [["Temple or stupa", "temple"], ["River or waterfall", "river"], ["Main ethnic group", "ethnic"]] },
    // Afghanistan: 34 provinces; no flag games
    af: { a3: "AFG", name: "Afghanistan", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "afghanistan", count: 34, noFlags: true, lang: "Pashto and Dari", cont: "Asia",
      specials: [["Main ethnic group", "ethnic"], ["Ancient or Silk Road site", "silk"], ["Mountains or pass", "mountain"]] },
    // Taiwan: 6 special municipalities, 13 counties and 3 provincial cities (geoBoundaries, OpenStreetMap-derived, credited); Kinmen, Matsu and Penghu as ovals in place; Traditional Chinese on the cards in its own font; no flag games
    tw: { a3: "TWN", name: "Taiwan", noun: "division", nouns: "divisions", Nouns: "Counties and cities", style: "taiwan", count: 22, noFlags: true, lang: "Mandarin (Traditional Chinese)", cont: "Asia", nativeFont: "tc",
      credit: "Divisions: geoBoundaries, © OpenStreetMap contributors (ODbL).",
      specials: [["Night market or snack", "market"], ["Indigenous people", "indigenous"], ["Mountain, gorge or island", "mountain"]] },
    // El Salvador: 14 departments; no flag games (11 flags of 14, on their cards)
    sv: { a3: "SLV", name: "El Salvador", noun: "department", nouns: "departments", Nouns: "Departments", style: "elsalvador", count: 14, noFlags: true, lang: "Spanish", cont: "North America",
      specials: [["Volcano or lake", "volcano"], ["Maya or colonial site", "site"], ["Surf beach or coffee", "surf"]] },
    // Haiti: 10 departments (Navassa Island from the disputes layer); no flag games
    ht: { a3: "HTI", name: "Haiti", noun: "department", nouns: "departments", Nouns: "Departments", style: "haiti", count: 10, noFlags: true, lang: "Haitian Creole", cont: "North America",
      specials: [["The Revolution (1791-1804)", "revolution"], ["Art or music", "art"], ["Beach or island", "beach"]] },
    // Paraguay: 17 departments and Asunción; games 5 and 6 use the flags
    py: { a3: "PRY", name: "Paraguay", noun: "department", nouns: "departments", Nouns: "Departments", style: "paraguay", count: 18, lang: "Guaraní", cont: "South America",
      specials: [["Guaraní name", "guarani"], ["Jesuit mission or colonial heritage", "mission"], ["Chaco, river or wetland", "chaco"]] },
    // Nicaragua: 15 departments and 2 autonomous regions, the Corn Islands in an oval; no flag games (15 flags of 17, on their cards)
    ni: { a3: "NIC", name: "Nicaragua", noun: "department", nouns: "departments", Nouns: "Departments", style: "nicaragua", count: 17, noFlags: true, lang: "Spanish", cont: "North America",
      specials: [["Volcano or lake", "volcano"], ["Colonial city", "colonial"], ["Caribbean coast peoples", "coast"]] },
    // Papua New Guinea: 20 provinces, Bougainville and the National Capital District (geoBoundaries, credited); games 5 and 6 use the flags
    pg: { a3: "PNG", name: "Papua New Guinea", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "png", count: 22, lang: "Tok Pisin", cont: "Oceania",
      credit: "Provinces: geoBoundaries (NSO, OCHA), CC BY 3.0 IGO.",
      specials: [["Languages", "lang"], ["World War II site", "ww2"], ["Wildlife or reef", "wildlife"]] },
    // Namibia: 14 regions (OpenStreetMap, credited: Kavango East and West); no flag games
    na: { a3: "NAM", name: "Namibia", noun: "region", nouns: "regions", Nouns: "Regions", style: "namibia", count: 14, noFlags: true, lang: "English", cont: "Africa",
      credit: "Regions: © OpenStreetMap contributors (ODbL).",
      specials: [["Desert or canyon", "desert"], ["Main ethnic group", "ethnic"], ["Diamonds, uranium or mining", "mining"]] },
    // Zimbabwe: 8 provinces, Harare and Bulawayo (geoBoundaries, credited); no flag games
    zw: { a3: "ZWE", name: "Zimbabwe", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "zimbabwe", count: 10, noFlags: true, lang: "Shona and Ndebele", cont: "Africa",
      credit: "Provinces: geoBoundaries (ZimStat), CC BY 3.0 IGO.",
      specials: [["Ancient site", "site"], ["Main language", "lang"], ["Mining or farming", "mining"]] },
    // Rwanda: 4 provinces and Kigali (geoBoundaries, credited); no flag games
    rw: { a3: "RWA", name: "Rwanda", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "rwanda", count: 5, noFlags: true, lang: "Kinyarwanda", cont: "Africa",
      credit: "Provinces: geoBoundaries, CC BY 4.0.",
      specials: [["Lake or volcano", "lake"], ["Genocide memorial", "memorial"], ["Coffee or tea", "coffee"]] },
    // Sudan: 18 states (OpenStreetMap, credited); the Halaib Triangle and Abyei disputed grey with their dispute cards; no flag games
    sd: { a3: "SDN", name: "Sudan", noun: "state", nouns: "states", Nouns: "States", style: "sudan", count: 18, noFlags: true, lang: "Arabic", cont: "Africa",
      credit: "States: © OpenStreetMap contributors (ODbL).",
      specials: [["Ancient Nubian site", "nubia"], ["The Nile", "nile"], ["Gum arabic, cotton or crop", "crop"]] },
    // Mali: the 19 regions of the 2012 law and Bamako (OpenStreetMap, credited); no flag games
    ml: { a3: "MLI", name: "Mali", noun: "region", nouns: "regions", Nouns: "Regions", style: "mali", count: 20, noFlags: true, lang: "Bambara", cont: "Africa",
      credit: "Regions: © OpenStreetMap contributors (ODbL).",
      specials: [["Old empire or trading city", "empire"], ["Main ethnic group", "ethnic"], ["Music tradition", "music"]] },
    // Mauritania: 15 regions, Nouakchott in three (OpenStreetMap, credited); no flag games
    mr: { a3: "MRT", name: "Mauritania", noun: "region", nouns: "regions", Nouns: "Regions", style: "mauritania", count: 15, noFlags: true, lang: "Arabic", cont: "Africa",
      credit: "Regions: © OpenStreetMap contributors (ODbL).",
      specials: [["Desert town or caravan heritage", "caravan"], ["Main group", "group"], ["Fishing, iron ore or the coast", "coast"]] },
    // Niger: 7 regions and Niamey (OpenStreetMap, credited); no flag games
    ne: { a3: "NER", name: "Niger", noun: "region", nouns: "regions", Nouns: "Regions", style: "niger", count: 8, noFlags: true, lang: "Hausa", cont: "Africa",
      credit: "Regions: © OpenStreetMap contributors (ODbL).",
      specials: [["Desert or mountains", "desert"], ["Main ethnic group", "ethnic"], ["Trade or festival town", "town"]] },
    // Libya: 22 districts (Natural Earth), the 3 historical regions as a region filter; no flag games
    ly: { a3: "LBY", name: "Libya", noun: "district", nouns: "districts", Nouns: "Districts", style: "libya", count: 22, noFlags: true, lang: "Arabic", cont: "Africa",
      groupField: "historic", groups: [["tri", "Tripolitania"], ["cyr", "Cyrenaica"], ["fez", "Fezzan"]],
      specials: [["Ancient site", "site"], ["Desert or oasis", "oasis"], ["Oil field or port", "oil"]] },
    // Chad: 23 provinces, the capital among them (geoBoundaries, credited); no flag games
    td: { a3: "TCD", name: "Chad", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "chad", count: 23, noFlags: true, lang: "Arabic", cont: "Africa",
      credit: "Provinces: geoBoundaries (UNHCR), CC BY 4.0.",
      specials: [["Lake, desert or plateau", "feature"], ["Main ethnic group", "ethnic"], ["Wildlife park", "park"]] },
    // Burkina Faso: the 17 regions of the July 2025 decree, dissolved from geoBoundaries provinces (credited); no flag games
    bf: { a3: "BFA", name: "Burkina Faso", noun: "region", nouns: "regions", Nouns: "Regions", style: "burkina", count: 17, noFlags: true, lang: "Mooré", cont: "Africa",
      credit: "Regions: geoBoundaries provinces, CC BY 4.0.",
      specials: [["Main ethnic group", "ethnic"], ["Traditional kingdom or chief", "kingdom"], ["Craft, film or festival", "craft"]] },
    // Togo: 5 regions (Natural Earth); no flag games
    tg: { a3: "TGO", name: "Togo", noun: "region", nouns: "regions", Nouns: "Regions", style: "togo", count: 5, noFlags: true, lang: "French", cont: "Africa",
      specials: [["Main ethnic group", "ethnic"], ["Market, craft or tradition", "market"], ["Cocoa, coffee or phosphate", "crop"]] },
    // Benin: 12 departments (Natural Earth); no flag games
    bj: { a3: "BEN", name: "Benin", noun: "department", nouns: "departments", Nouns: "Departments", style: "benin", count: 12, noFlags: true, lang: "French", cont: "Africa",
      specials: [["Old kingdom", "kingdom"], ["Vodun site or festival", "vodun"], ["Main ethnic group", "ethnic"]] },
    // Liberia: 15 counties (Natural Earth); flag games
    lr: { a3: "LBR", name: "Liberia", noun: "county", nouns: "counties", Nouns: "Counties", style: "liberia", count: 15, lang: "English", cont: "Africa",
      specials: [["Main ethnic group", "ethnic"], ["Rubber, iron ore or timber", "resource"], ["Founding history", "founding"]] },
    // The Gambia: the 8 local government areas (geoBoundaries, credited); no flag games
    gm: { a3: "GMB", name: "The Gambia", noun: "area", nouns: "areas", Nouns: "Local government areas", style: "gambia", count: 8, noFlags: true, lang: "English", cont: "Africa",
      credit: "Local government areas: geoBoundaries (World Bank), CC BY 4.0.",
      specials: [["River island or stretch", "stretch"], ["Main ethnic group", "ethnic"], ["Birds, beaches or tourism", "tourism"]] },
    // Guinea-Bissau: 8 regions and Bissau (Natural Earth); no flag games
    gw: { a3: "GNB", name: "Guinea-Bissau", noun: "region", nouns: "regions", Nouns: "Regions", style: "guineabissau", count: 9, noFlags: true, lang: "Portuguese", cont: "Africa",
      specials: [["Island or archipelago", "island"], ["Main ethnic group", "ethnic"], ["Cashews or other crop", "crop"]] },
    // Guinea: 7 regions and Conakry (geoBoundaries, credited); no flag games
    gn: { a3: "GIN", name: "Guinea", noun: "region", nouns: "regions", Nouns: "Regions", style: "guinea", count: 8, noFlags: true, lang: "French", cont: "Africa",
      credit: "Regions: geoBoundaries (WFP, OCHA), CC BY 3.0 IGO.",
      specials: [["River source or highland", "highland"], ["Main ethnic group", "ethnic"], ["Bauxite or other mining", "mining"]] },
    // Sierra Leone: 16 districts (OpenStreetMap, Falaba from geoBoundaries chiefdoms; credited), the 5 provinces as a region filter; no flag games
    sl: { a3: "SLE", name: "Sierra Leone", noun: "district", nouns: "districts", Nouns: "Districts", style: "sierraleone", count: 16, noFlags: true, lang: "Krio", cont: "Africa",
      credit: "Districts: © OpenStreetMap contributors (ODbL); Falaba from geoBoundaries chiefdoms, CC BY 4.0.", groupField: "province",
      groups: [["e", "Eastern Province"], ["n", "Northern Province"], ["nw", "North West Province"], ["s", "Southern Province"], ["w", "Western Area"]],
      specials: [["Beach, island or peninsula", "beach"], ["Main ethnic group", "ethnic"], ["Diamonds or other mining", "mining"]] },
    // Gabon: 9 provinces (Natural Earth); coat-of-arms games
    ga: { a3: "GAB", name: "Gabon", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "gabon", count: 9, lang: "French", cont: "Africa", emblems: true,
      specials: [["National park or wildlife", "park"], ["Main ethnic group", "ethnic"], ["Oil, manganese or timber", "resource"]] },
    // Equatorial Guinea: 8 provinces (OpenStreetMap, credited), Annobón in an inset; no flag games
    gq: { a3: "GNQ", name: "Equatorial Guinea", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "eqguinea", count: 8, noFlags: true, lang: "Spanish", cont: "Africa",
      credit: "Provinces: © OpenStreetMap contributors (ODbL).",
      specials: [["Island or volcano", "island"], ["Main ethnic group", "ethnic"], ["Oil or other trade", "trade"]] },
    // Republic of the Congo: the 12 departments before 2024 (OpenStreetMap, credited); no flag games
    cg: { a3: "COG", name: "Republic of the Congo", noun: "department", nouns: "departments", Nouns: "Departments", style: "congo", count: 12, noFlags: true, lang: "French", cont: "Africa",
      credit: "Departments: © OpenStreetMap contributors (ODbL).",
      specials: [["River or forest", "nature"], ["Main ethnic group", "ethnic"], ["Oil, timber or other trade", "trade"]] },
    // Central African Republic: the 16 prefectures before 2020 and Bangui (Natural Earth); no flag games
    cf: { a3: "CAF", name: "Central African Republic", noun: "prefecture", nouns: "prefectures", Nouns: "Prefectures", style: "car", count: 17, noFlags: true, lang: "Sango", cont: "Africa",
      specials: [["Forest or wildlife park", "park"], ["Main ethnic group", "ethnic"], ["River or waterfall", "water"]] },
    // Burundi: the 5 provinces of the 2025 reform (dissolved from geoBoundaries communes, credited); no flag games
    bi: { a3: "BDI", name: "Burundi", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "burundi", count: 5, noFlags: true, lang: "Kirundi", cont: "Africa",
      credit: "Provinces: dissolved from geoBoundaries communes, CC BY 4.0.",
      specials: [["Lake or river", "lake"], ["Drum tradition", "drum"], ["Coffee or tea", "coffee"]] },
    // Djibouti: 5 regions and the city of Djibouti (Natural Earth); no flag games
    dj: { a3: "DJI", name: "Djibouti", noun: "region", nouns: "regions", Nouns: "Regions", style: "djibouti", count: 6, noFlags: true, lang: "French", cont: "Africa",
      specials: [["Salt lake or volcanic landscape", "salt"], ["Main group", "group"], ["Port or shipping", "port"]] },
    // Eritrea: 6 regions (Natural Earth); no flag games
    er: { a3: "ERI", name: "Eritrea", noun: "region", nouns: "regions", Nouns: "Regions", style: "eritrea", count: 6, noFlags: true, lang: "Tigrinya", cont: "Africa",
      specials: [["Italian colonial or ancient heritage", "heritage"], ["Main ethnic group", "ethnic"], ["Coast, islands or highland", "coast"]] },
    // Malawi: 28 districts (Natural Earth), the 3 regions as a region filter; no flag games
    mw: { a3: "MWI", name: "Malawi", noun: "district", nouns: "districts", Nouns: "Districts", style: "malawi", count: 28, noFlags: true, lang: "Chichewa", cont: "Africa",
      groups: [["n", "Northern Region"], ["c", "Central Region"], ["s", "Southern Region"]],
      specials: [["Lake, mountain or plateau", "lake"], ["Main ethnic group", "ethnic"], ["Tea, tobacco or other crop", "crop"]] },
    // South Sudan: 10 states and the Pibor and Ruweng areas (geoBoundaries counties, credited); Abyei grey with its dispute card; no flag games (the 10 state flags on their cards)
    ss: { a3: "SSD", name: "South Sudan", noun: "state", nouns: "states", Nouns: "States and areas", style: "southsudan", count: 12, noFlags: true, lang: "English", cont: "Africa",
      credit: "States: geoBoundaries counties (OCHA), CC BY 3.0 IGO.",
      specials: [["Wetland or wildlife", "wild"], ["Main ethnic group", "ethnic"], ["River or oil", "oil"]] },
    // Somalia: the 18 regions (geoBoundaries, from OpenStreetMap, credited), Somaliland as a region filter; no flag games
    so: { a3: "SOM", name: "Somalia", noun: "region", nouns: "regions", Nouns: "Regions", style: "somalia", count: 18, noFlags: true, lang: "Somali", cont: "Africa",
      credit: "Regions: geoBoundaries, from © OpenStreetMap contributors (ODbL).", groupField: "status", groups: [["sl", "Somaliland"], ["fed", "Federal Somalia"]],
      specials: [["Coast, port or old city", "coast"], ["Clan family or ancient site", "clan"], ["Livestock, frankincense or fishing", "livestock"]] },
    // Eswatini: 4 regions (Natural Earth); no flag games
    sz: { a3: "SWZ", name: "Eswatini", noun: "region", nouns: "regions", Nouns: "Regions", style: "eswatini", count: 4, noFlags: true, lang: "siSwati", cont: "Africa",
      specials: [["Ceremony", "ceremony"], ["Nature reserve", "reserve"], ["Sugar or forestry", "crop"]] },
    // Lesotho: 10 districts (Natural Earth); no flag games
    ls: { a3: "LSO", name: "Lesotho", noun: "district", nouns: "districts", Nouns: "Districts", style: "lesotho", count: 10, noFlags: true, lang: "Sesotho", cont: "Africa",
      specials: [["Mountain, pass or waterfall", "mountain"], ["Basotho heritage", "heritage"], ["Water or wool", "water"]] },
    // Botswana: 10 districts (geoBoundaries sub-districts, public domain); no flag games
    bw: { a3: "BWA", name: "Botswana", noun: "district", nouns: "districts", Nouns: "Districts", style: "botswana", count: 10, noFlags: true, lang: "Setswana", cont: "Africa",
      specials: [["Delta, pan or desert", "nature"], ["Main group", "group"], ["Diamonds or cattle", "trade"]] },
    // São Tomé and Príncipe: 6 districts and Príncipe (geoBoundaries, from OpenStreetMap, credited); no flag games
    st: { a3: "STP", name: "São Tomé and Príncipe", noun: "district", nouns: "districts", Nouns: "Districts", style: "saotome", count: 7, noFlags: true, lang: "Portuguese", cont: "Africa",
      credit: "Districts: geoBoundaries, from © OpenStreetMap contributors (ODbL).",
      specials: [["Volcanic peak or forest", "peak"], ["Cocoa plantation (roça)", "roca"], ["Beach or island", "beach"]] },
    // Comoros: the 3 islands (Natural Earth), Mayotte disputed grey with its dispute card; flag games
    km: { a3: "COM", name: "Comoros", noun: "island", nouns: "islands", Nouns: "Islands", style: "comoros", count: 3, lang: "Comorian", cont: "Africa",
      specials: [["Volcano", "volcano"], ["Spice or perfume crop", "spice"], ["Old town or sultanate", "town"]] },
    // Cabo Verde: the 10 islands (grouped from geoBoundaries municipalities, from OpenStreetMap, credited); no flag games
    cv: { a3: "CPV", name: "Cabo Verde", noun: "island", nouns: "islands", Nouns: "Islands", style: "caboverde", count: 10, noFlags: true, lang: "Portuguese", cont: "Africa",
      credit: "Islands: grouped from geoBoundaries municipalities, from © OpenStreetMap contributors (ODbL).",
      specials: [["Volcano, beach or island landscape", "landscape"], ["Music", "music"], ["Fishing, salt or tourism", "trade"]] },
    // Mauritius: 9 districts and the 3 outer islands in insets (geoBoundaries, from OpenStreetMap, credited); no flag games
    mu: { a3: "MUS", name: "Mauritius", noun: "district", nouns: "districts", Nouns: "Districts and islands", style: "mauritius", count: 12, noFlags: true, lang: "Mauritian Creole", cont: "Africa",
      credit: "Districts: geoBoundaries, from © OpenStreetMap contributors (ODbL).",
      specials: [["Mountain, lagoon or reef", "nature"], ["Heritage of the people", "heritage"], ["Sugar, tourism or the dodo", "trade"]] },
    // Seychelles: the 4 island groups of the census (geoBoundaries, credited), the outer groups in insets; no flag games
    sc: { a3: "SYC", name: "Seychelles", noun: "island group", nouns: "island groups", Nouns: "Island groups", style: "seychelles", count: 4, noFlags: true, lang: "Seychellois Creole", cont: "Africa",
      credit: "Island groups: geoBoundaries, CC BY 4.0.",
      specials: [["Beach or reef", "beach"], ["Wildlife", "wildlife"], ["The island group's history", "history"]] },
    // Kuwait: 6 governorates (Natural Earth); no flag games
    kw: { a3: "KWT", name: "Kuwait", noun: "governorate", nouns: "governorates", Nouns: "Governorates", style: "kuwait", count: 6, noFlags: true, lang: "Arabic", cont: "Asia",
      specials: [["Island, tower or landmark", "sight"], ["Oil field", "oil"], ["Pearling or sea heritage", "pearl"]] },
    // Lebanon: 9 governorates (geoBoundaries), the Shebaa Farms grey; no flag games
    lb: { a3: "LBN", name: "Lebanon", noun: "governorate", nouns: "governorates", Nouns: "Governorates", style: "lebanon", count: 9, noFlags: true, lang: "Arabic", cont: "Asia",
      specials: [["Ancient site", "ancient"], ["Mountain, cedar or grotto", "cedar"], ["Religious communities", "faith"]] },
    // Syria: 14 governorates (geoBoundaries), the Golan Heights grey; no flag games
    sy: { a3: "SYR", name: "Syria", noun: "governorate", nouns: "governorates", Nouns: "Governorates", style: "syria", count: 14, noFlags: true, lang: "Arabic", cont: "Asia",
      credit: "Governorates: geoBoundaries, from UN OCHA (CC BY 3.0 IGO).",
      specials: [["Ancient or Crusader site", "ancient"], ["River or mountain", "nature"], ["Souk, craft or food", "souk"]] },
    // Yemen: 22 governorates (geoBoundaries), Socotra in an inset; no flag games
    ye: { a3: "YEM", name: "Yemen", noun: "governorate", nouns: "governorates", Nouns: "Governorates", style: "yemen", count: 22, noFlags: true, lang: "Arabic", cont: "Asia",
      credit: "Governorates: geoBoundaries, from © OpenStreetMap contributors (ODbL). Populations: the Yemen Population Taskforce (CSO, UNFPA, IOM, OCHA), CC BY.",
      specials: [["Old city or architecture", "oldcity"], ["Island, mountain or wadi", "wild"], ["Coffee, honey or qat", "coffee"]] },
    // Israel: 6 districts (Natural Earth) within the Green Line; the West Bank, Gaza, the Golan and the Shebaa Farms grey with their dispute cards; no flag games
    il: { a3: "ISR", name: "Israel", noun: "district", nouns: "districts", Nouns: "Districts", style: "israel", count: 6, noFlags: true, lang: "Hebrew and Arabic", cont: "Asia",
      disputes: { "D-89": "T-WBK", "D-32": "T-GAZ" },
      specials: [["Holy or historic site", "holy"], ["Sea, lake or desert", "sea"], ["Tech or industry hub", "tech"]] },
    // Palestine: 16 governorates (geoBoundaries), the West Bank and Gaza as region filters; no flag games
    ps: { a3: "PSE", name: "Palestine", noun: "governorate", nouns: "governorates", Nouns: "Governorates", style: "palestine", count: 16, noFlags: true, lang: "Arabic and Hebrew", cont: "Asia",
      credit: "Governorates: geoBoundaries, from Open Data Watch (CC BY 4.0).", groups: [["wb", "West Bank"], ["gz", "Gaza Strip"]],
      specials: [["Holy or historic site", "holy"], ["Olive, craft or food", "craft"], ["Refugee camp or modern history", "camp"]] },
    // Bhutan: 20 districts (Natural Earth); Dzongkha on the cards; no flag games
    bt: { a3: "BTN", name: "Bhutan", noun: "district", nouns: "districts", Nouns: "Districts", style: "bhutan", count: 20, noFlags: true, lang: "Dzongkha", cont: "Asia",
      specials: [["Dzong or monastery", "dzong"], ["Festival (tshechu)", "tshechu"], ["Mountain, valley or wildlife", "wild"]] },
    // Timor-Leste: 14 municipalities (OpenStreetMap), Oecusse an exclave, Atauro an island oval; no flag games
    tl: { a3: "TLS", name: "Timor-Leste", noun: "municipality", nouns: "municipalities", Nouns: "Municipalities", style: "timorleste", count: 14, noFlags: true, lang: "Tetum", cont: "Asia",
      credit: "Municipalities: © OpenStreetMap contributors (ODbL).",
      specials: [["Island, reef or mountain", "isle"], ["Portuguese or resistance history", "history"], ["Coffee or oil", "coffee"]] },
    // Tajikistan: 2 regions, Gorno-Badakhshan, Dushanbe and the Districts of Republican Subordination (Natural Earth); no flag games
    tj: { a3: "TJK", name: "Tajikistan", noun: "region", nouns: "regions", Nouns: "Regions", style: "tajikistan", count: 5, noFlags: true, lang: "Tajik", cont: "Asia",
      specials: [["Mountain, lake or road", "peak"], ["Main group", "ethnic"], ["River or dam", "dam"]] },
    // Turkmenistan: 5 regions and Ashgabat (OpenStreetMap); Arkadag not drawn yet; no flag games
    tm: { a3: "TKM", name: "Turkmenistan", noun: "region", nouns: "regions", Nouns: "Regions", style: "turkmenistan", count: 6, noFlags: true, lang: "Turkmen", cont: "Asia",
      credit: "Regions: © OpenStreetMap contributors (ODbL).",
      specials: [["Desert or crater", "desert"], ["Ancient Silk Road city", "silk"], ["Horse, carpet or gas", "horse"]] },
    // North Korea: 9 provinces and 4 special cities (OpenStreetMap); no flag games
    kp: { a3: "PRK", name: "North Korea", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "northkorea", count: 13, noFlags: true, lang: "Korean", cont: "Asia",
      credit: "Provinces: © OpenStreetMap contributors (ODbL).",
      specials: [["Mountain or scenery", "scenery"], ["Historic site", "site"], ["Industry or port", "industry"]] },
    // Luxembourg: 12 cantons (geoBoundaries); no flag games
    lu: { a3: "LUX", name: "Luxembourg", noun: "canton", nouns: "cantons", Nouns: "Cantons", style: "luxembourg", count: 12, noFlags: true, lang: "Luxembourgish",
      credit: "Cantons: geoBoundaries, from © OpenStreetMap contributors (ODbL).",
      specials: [["Castle", "castle"], ["Valley or forest", "valley"], ["Wine or banking", "wine"]] },
    // Malta: the 5 regions of 2021 and Gozo (geoBoundaries councils, dissolved); Comino an oval; no flag games
    mt: { a3: "MLT", name: "Malta", noun: "region", nouns: "regions", Nouns: "Regions", style: "malta", count: 6, noFlags: true, lang: "Maltese",
      specials: [["Prehistoric temple or fortress", "temple"], ["Bay, lagoon or cliff", "bay"], ["Knights' or wartime heritage", "knights"]] },
    // Montenegro: 25 municipalities (OpenStreetMap); games 5 and 6 use their coats of arms
    me: { a3: "MNE", name: "Montenegro", noun: "municipality", nouns: "municipalities", Nouns: "Municipalities", style: "montenegro", count: 25, lang: "Montenegrin", emblems: true,
      credit: "Municipalities: © OpenStreetMap contributors (ODbL).",
      specials: [["Bay, mountain or lake", "nature"], ["Monastery or old town", "monastery"], ["Beach or coast", "beach"]] },
    // Kosovo: 7 districts (Natural Earth municipalities, dissolved); no flag games
    xk: { a3: "XKX", name: "Kosovo", noun: "district", nouns: "districts", Nouns: "Districts", style: "kosovo", count: 7, noFlags: true, lang: "Albanian and Serbian",
      specials: [["Monastery or mosque", "faith"], ["Main community", "community"], ["Canyon, mountain or river", "canyon"]] },
    // Cyprus: the Republic's districts (geoBoundaries); the north, the buffer zone and the UK bases grey with their cards; no flag games
    cy: { a3: "CYP", name: "Cyprus", noun: "district", nouns: "districts", Nouns: "Districts", style: "cyprus", count: 5, noFlags: true, lang: "Greek and Turkish",
      credit: "Districts: geoBoundaries, from © OpenStreetMap contributors (ODbL).",
      greyCards: { "T-WSB": ["Akrotiri", "United Kingdom", "A Sovereign Base Area, kept by the UK at independence in 1960"],
        "T-ESB": ["Dhekelia", "United Kingdom", "A Sovereign Base Area, kept by the UK at independence in 1960"] },
      specials: [["Ancient site or castle", "ancient"], ["Mountain or beach", "nature"], ["Village, wine or food", "food"]] },
    // Liechtenstein: 11 municipalities (Natural Earth), Oberland and Unterland as filters; games 5 and 6 use their coats of arms
    li: { a3: "LIE", name: "Liechtenstein", noun: "municipality", nouns: "municipalities", Nouns: "Municipalities", style: "liechtenstein", count: 11, lang: "German", emblems: true,
      groups: [["ob", "Oberland"], ["ub", "Unterland"]],
      specials: [["Castle", "castle"], ["Oberland or Unterland", "region"], ["Industry or finance", "industry"]] },
    // Andorra: 7 parishes (Natural Earth); games 5 and 6 use their coats of arms (Andorra la Vella's CC BY-SA, credited)
    ad: { a3: "AND", name: "Andorra", noun: "parish", nouns: "parishes", Nouns: "Parishes", style: "andorra", count: 7, lang: "Catalan", emblems: true,
      credit: "Andorra la Vella's coat of arms: Heralder, CC BY-SA 4.0, via Wikimedia Commons.",
      specials: [["Ski area or mountain", "ski"], ["Church or historic house", "church"], ["Shopping or tourism", "shop"]] },
    // San Marino: 9 castelli (geoBoundaries); games 5 and 6 use their coats of arms
    sm: { a3: "SMR", name: "San Marino", noun: "castello", nouns: "castelli", Nouns: "Castelli", style: "sanmarino", count: 9, lang: "Italian", emblems: true,
      credit: "Castelli: geoBoundaries, from © OpenStreetMap contributors (ODbL).",
      specials: [["Tower or fortress", "tower"], ["Monte Titano or a view", "view"], ["Old town or tradition", "tradition"]] },
    // Bahrain: 4 governorates (geoBoundaries), the Hawar islands an oval; games 5 and 6 use their flags
    bh: { a3: "BHR", name: "Bahrain", noun: "governorate", nouns: "governorates", Nouns: "Governorates", style: "bahrain", count: 4, lang: "Arabic", cont: "Asia",
      credit: "Governorates: geoBoundaries, from © OpenStreetMap contributors (ODbL).",
      specials: [["Fort or ancient site", "fort"], ["Pearling or oil", "pearl"], ["Landmark", "landmark2"]] },
    // Qatar: 8 municipalities (geoBoundaries); no flag games
    qa: { a3: "QAT", name: "Qatar", noun: "municipality", nouns: "municipalities", Nouns: "Municipalities", style: "qatar", count: 8, noFlags: true, lang: "Arabic", cont: "Asia",
      credit: "Municipalities: geoBoundaries (CC BY).",
      specials: [["Landmark or museum", "museum"], ["Desert, inland sea or coast", "desert"], ["Gas, pearling or World Cup stadium", "gas"]] },
    // Brunei: 4 districts (Natural Earth), Temburong an exclave; no flag games
    bn: { a3: "BRN", name: "Brunei", noun: "district", nouns: "districts", Nouns: "Districts", style: "brunei", count: 4, noFlags: true, lang: "Malay (Jawi)", cont: "Asia",
      specials: [["Mosque or palace", "mosque"], ["Rainforest", "forest"], ["Oil or water village", "oil"]] },
    // Singapore: the 5 planning regions (geoBoundaries); no flag games
    sg: { a3: "SGP", name: "Singapore", noun: "region", nouns: "regions", Nouns: "Regions", style: "singapore", count: 5, noFlags: true, lang: "Chinese, Malay and Tamil", cont: "Asia",
      credit: "Regions: geoBoundaries, from © OpenStreetMap contributors (ODbL).",
      specials: [["Landmark", "icon"], ["Hawker centre or food", "food"], ["Neighbourhood or heritage area", "heritage"]] },
    // the Maldives: 20 atolls and Malé (Natural Earth), each atoll an oval; Dhivehi on the cards; no flag games
    mv: { a3: "MDV", name: "Maldives", noun: "atoll", nouns: "atolls", Nouns: "Atolls", style: "maldives", count: 21, noFlags: true, lang: "Dhivehi", cont: "Asia",
      specials: [["Reef, dive site or resort", "reef"], ["Island life", "life"], ["What's built there", "built"]] },
    // Monaco: 8 wards (OpenStreetMap; the census joins the Ravin de Sainte-Dévote to Les Moneghetti); no capital or flag games
    mc: { a3: "MCO", name: "Monaco", noun: "ward", nouns: "wards", Nouns: "Wards", style: "monaco", count: 8, noFlags: true, noCaps: true, lang: "French",
      credit: "Wards: © OpenStreetMap contributors (ODbL).",
      specials: [["Landmark", "icon"], ["The Grand Prix", "prix"], ["Port or beach", "port"]] },
    // Vatican City: a landmark map (OpenStreetMap outlines): 9 places and the gardens and grounds; no capital or flag games, no population on the cards
    va: { a3: "VAT", name: "Vatican City", noun: "landmark", nouns: "landmarks", Nouns: "Landmarks", style: "vatican", count: 10, noFlags: true, noCaps: true, landmarks: true, lang: "Italian",
      credit: "Landmarks and the boundary: © OpenStreetMap contributors (ODbL).",
      specials: [["What's inside", "inside"], ["Who built or designed it", "maker"], ["What happens there", "happens"]] },
    // Suriname: 10 districts (Natural Earth), Paramaribo a circle; no flag games
    sr: { a3: "SUR", name: "Suriname", noun: "district", nouns: "districts", Nouns: "Districts", style: "suriname", count: 10, noFlags: true, lang: "Dutch", cont: "South America",
      specials: [["Rainforest or river", "forest"], ["Main people", "ethnic"], ["Gold, bauxite or rice", "gold"]] },
    // Guyana: 10 regions (geoBoundaries); Venezuela's claim west of the Essequibo on their cards; no flag games
    gy: { a3: "GUY", name: "Guyana", noun: "region", nouns: "regions", Nouns: "Regions", style: "guyana", count: 10, noFlags: true, lang: "English", cont: "South America",
      credit: "Regions: geoBoundaries, from © OpenStreetMap contributors (ODbL).",
      specials: [["Waterfall, river or savannah", "falls"], ["Main people", "ethnic"], ["Oil, gold, sugar or bauxite", "gold"]] },
    // Belize: 6 districts (Natural Earth); Guatemala's claim a line on the country card; no flag games
    bz: { a3: "BLZ", name: "Belize", noun: "district", nouns: "districts", Nouns: "Districts", style: "belize", count: 6, noFlags: true, lang: "Spanish", cont: "North America",
      specials: [["Reef, caye or blue hole", "reef"], ["Maya site", "maya"], ["Main people", "ethnic"]] },
    // Jamaica: 14 parishes (Natural Earth), the 3 counties as filters, Kingston a circle; no flag games
    jm: { a3: "JAM", name: "Jamaica", noun: "parish", nouns: "parishes", Nouns: "Parishes", style: "jamaica", count: 14, noFlags: true, lang: "English", cont: "North America",
      groupField: "county", groups: [["cw", "Cornwall"], ["mx", "Middlesex"], ["sy", "Surrey"]],
      specials: [["Beach, falls or mountain", "nature"], ["Music", "music"], ["Historic town or plantation", "town"]] },
    // Trinidad and Tobago: 14 municipalities and Tobago (Natural Earth), circles for Port of Spain, Arima and San Fernando; no flag games
    tt: { a3: "TTO", name: "Trinidad and Tobago", noun: "municipality", nouns: "municipalities", Nouns: "Municipalities", style: "trinidad", count: 15, noFlags: true, lang: "English", cont: "North America",
      specials: [["Carnival, steelpan or calypso", "carnival"], ["Nature", "nature"], ["Oil, gas or industry", "oil"]] },
    // the Bahamas: the 19 census islands (geoBoundaries districts, dissolved), small islands as ovals; no flag games
    bs: { a3: "BHS", name: "The Bahamas", noun: "island", nouns: "islands", Nouns: "Islands", style: "bahamas", count: 19, noFlags: true, lang: "English", cont: "North America",
      credit: "Islands: geoBoundaries (CC BY), dissolved into the census islands.",
      specials: [["Beach, blue hole or reef", "reef"], ["Island history", "story"], ["Tourism or fishing", "trade"]] },
    // Barbados: 11 parishes (Natural Earth); no flag games
    bb: { a3: "BRB", name: "Barbados", noun: "parish", nouns: "parishes", Nouns: "Parishes", style: "barbados", count: 11, noFlags: true, lang: "English", cont: "North America",
      specials: [["Beach or coast", "beach"], ["Rum, sugar or cricket", "rum"], ["Historic site", "heritage"]] },
    // Grenada: 6 parishes and Carriacou and Petite Martinique (Natural Earth), the dependency an oval; no flag games
    gd: { a3: "GRD", name: "Grenada", noun: "parish", nouns: "parishes", Nouns: "Parishes", style: "grenada", count: 7, noFlags: true, lang: "English", cont: "North America",
      specials: [["Spice", "spice"], ["Beach, reef or falls", "beach"], ["Historic site", "heritage"]] },
    // Dominica: 10 parishes (Natural Earth); no flag games
    dm: { a3: "DMA", name: "Dominica", noun: "parish", nouns: "parishes", Nouns: "Parishes", style: "dominica", count: 10, noFlags: true, lang: "French", cont: "North America",
      specials: [["Lake, falls or rainforest", "nature"], ["Kalinago or Creole culture", "people"], ["Historic site", "heritage"]] },
    // Saint Lucia: 10 districts (geoBoundaries); no flag games
    lc: { a3: "LCA", name: "Saint Lucia", noun: "district", nouns: "districts", Nouns: "Districts", style: "stlucia", count: 10, noFlags: true, lang: "English", cont: "North America",
      specials: [["Peak, volcano or rainforest", "nature"], ["Beach or bay", "beach"], ["Historic site or culture", "heritage"]] },
    // Saint Vincent and the Grenadines: 6 parishes (Natural Earth), the Grenadines an oval; no flag games
    vc: { a3: "VCT", name: "Saint Vincent and the Grenadines", noun: "parish", nouns: "parishes", Nouns: "Parishes", style: "stvincent", count: 6, noFlags: true, lang: "English", cont: "North America",
      specials: [["Volcano, falls or reef", "nature"], ["Island", "isle"], ["Historic site or culture", "heritage"]] },
    // Saint Kitts and Nevis: 14 parishes (Natural Earth), the two islands as filters; no capital or flag games
    kn: { a3: "KNA", name: "Saint Kitts and Nevis", noun: "parish", nouns: "parishes", Nouns: "Parishes", style: "stkitts", count: 14, noFlags: true, noCaps: true, lang: "English", cont: "North America",
      groupField: "island", groups: [["sk", "St Kitts"], ["nv", "Nevis"]],
      specials: [["Volcano, beach or rainforest", "nature"], ["Sugar, the railway or plantations", "sugar"], ["Historic site", "heritage"]] },
    // Antigua and Barbuda: 6 parishes, Barbuda and Redonda (Natural Earth), the dependencies as ovals; no flag games
    ag: { a3: "ATG", name: "Antigua and Barbuda", noun: "parish", nouns: "parishes", Nouns: "Parishes", style: "antigua", count: 8, noFlags: true, lang: "English", cont: "North America",
      specials: [["Beach, bay or reef", "beach"], ["Historic site", "heritage"], ["Island life", "isle"]] },
    // Samoa: 11 districts (Natural Earth); no flag games
    ws: { a3: "WSM", name: "Samoa", noun: "district", nouns: "districts", Nouns: "Districts", style: "samoa", count: 11, noFlags: true, lang: "Samoan", cont: "Oceania",
      specials: [["Beach, trench or waterfall", "nature"], ["Fa'a Samoa", "faa"], ["Historic house or village", "village"]] },
    // Tonga: 5 island divisions (Natural Earth), the outer groups as ovals; no flag games
    to: { a3: "TON", name: "Tonga", noun: "division", nouns: "divisions", Nouns: "Divisions", style: "tonga", count: 5, noFlags: true, lang: "Tongan", cont: "Oceania",
      specials: [["Ancient site or royal tombs", "ancient"], ["Whales, reef or island", "sea"], ["Volcano", "volcano"]] },
    // Vanuatu: 6 provinces (Natural Earth); Matthew and Hunter by the disputes layer; games 5 and 6 use their flags
    vu: { a3: "VUT", name: "Vanuatu", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "vanuatu", count: 6, lang: "French", cont: "Oceania",
      specials: [["Volcano", "volcano"], ["Custom or ceremony", "kastom"], ["Beach, reef or dive site", "dive"]] },
    // Solomon Islands: 9 provinces and Honiara (Natural Earth), Temotu in an inset; games 5 and 6 use their flags
    sb: { a3: "SLB", name: "Solomon Islands", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "solomons", count: 10, lang: "English", cont: "Oceania",
      specials: [["World War II site", "war"], ["Lagoon, reef or island", "lagoon"], ["Custom or craft", "custom"]] },
    // Fiji: 14 provinces and Rotuma (geoBoundaries, joined across the 180th meridian), the 4 divisions as filters, Rotuma in an inset; no flag games
    fj: { a3: "FJI", name: "Fiji", noun: "province", nouns: "provinces", Nouns: "Provinces", style: "fiji", count: 15, noFlags: true, lang: "Fijian", cont: "Oceania",
      credit: "Provinces: geoBoundaries (CC BY).", groupField: "division", groups: [["c", "Central"], ["e", "Eastern"], ["n", "Northern"], ["w", "Western"]],
      specials: [["Island, beach or reef", "reef"], ["Fijian or Indo-Fijian heritage", "heritage"], ["Sugar, tourism or rugby", "industry"]] },
    // Nauru: 14 districts (geoBoundaries), a close-up map; no capital or flag games
    nr: { a3: "NRU", name: "Nauru", noun: "district", nouns: "districts", Nouns: "Districts", style: "nauru", count: 14, noFlags: true, noCaps: true, lang: "Nauruan", cont: "Oceania",
      specials: [["Atoll, lagoon or reef", "reef"], ["War, nuclear or ancient history", "history"], ["Island life or the sea", "life"]] },
    // Tuvalu: 9 islands (geoBoundaries, Niulakita added), each an oval; no capital or flag games
    tv: { a3: "TUV", name: "Tuvalu", noun: "island", nouns: "islands", Nouns: "Islands", style: "tuvalu", count: 9, noFlags: true, noCaps: true, lang: "Tuvaluan", cont: "Oceania",
      credit: "Islands: geoBoundaries, from © OpenStreetMap contributors (ODbL).",
      specials: [["Atoll, lagoon or reef", "reef"], ["War, nuclear or ancient history", "history"], ["Island life or the sea", "life"]] },
    // Palau: 16 states (Natural Earth), the southwest islands in an inset; no capital games; games 5 and 6 use their flags
    pw: { a3: "PLW", name: "Palau", noun: "state", nouns: "states", Nouns: "States", style: "palau", count: 16, noCaps: true, credit: "Ngiwal's flag: Meeepmep, CC BY-SA 4.0, via Wikimedia Commons.", lang: "Palauan", cont: "Oceania",
      specials: [["Atoll, lagoon or reef", "reef"], ["War, nuclear or ancient history", "history"], ["Island life or the sea", "life"]] },
    // Micronesia: 4 states (Natural Earth), island ovals; games 5 and 6 use their flags
    fm: { a3: "FSM", name: "Micronesia", noun: "state", nouns: "states", Nouns: "States", style: "micronesia", count: 4, lang: "English", cont: "Oceania",
      specials: [["Atoll, lagoon or reef", "reef"], ["War, nuclear or ancient history", "history"], ["Island life or the sea", "life"]] },
    // the Marshall Islands: 24 atolls and islands (geoBoundaries), each an oval, the two chains as filters; no capital or flag games
    mh: { a3: "MHL", name: "Marshall Islands", noun: "atoll", nouns: "atolls", Nouns: "Atolls", style: "marshalls", count: 24, noFlags: true, noCaps: true, lang: "Marshallese", cont: "Oceania",
      credit: "Atolls: geoBoundaries, from © OpenStreetMap contributors (ODbL).", groupField: "chain", groups: [["rt", "Ratak"], ["rl", "Ralik"]],
      specials: [["Atoll, lagoon or reef", "reef"], ["War, nuclear or ancient history", "history"], ["Island life or the sea", "life"]] },
    // Kiribati: the 3 island groups (geoBoundaries, joined across the 180th meridian), each an oval; no flag games
    ki: { a3: "KIR", name: "Kiribati", noun: "island group", nouns: "island groups", Nouns: "Island groups", style: "kiribati", count: 3, noFlags: true, lang: "Gilbertese", cont: "Oceania",
      credit: "Island groups: geoBoundaries, from © OpenStreetMap contributors (ODbL); the uninhabited islands: GSHHG (LGPL).",
      specials: [["Atoll, lagoon or reef", "reef"], ["War, nuclear or ancient history", "history"], ["Island life or the sea", "life"]] },
  };
  Object.entries(NEW_MAPS).forEach(([d, m]) => {
    DATASETS[d] = { noun: m.noun, nouns: m.nouns, Nouns: m.Nouns, region: m.region || m.style, style: m.style, count: m.count,
      noFlags: !!m.noFlags, noCaps: !!m.noCaps, ...(m.groups ? { groups: m.groups } : {}), ...(m.emblems ? { emblem: m.emblem || "coat of arms", emblems: typeof m.emblems === "string" ? m.emblems : "coats of arms" } : {}),
      load: once(d, () => GG.loadCountry(d, geoWorld.lakes, m.flagDir)) };
  });
  // countries with two sets of parts: the Set switch on the country page, and in Learning mode
  const SETS = { es: ["es", "esp"], esp: ["es", "esp"] };
  Object.entries(NEW_MAPS).forEach(([d, m]) => { if (m.set) SETS[d] = m.sub ? [m.set, d] : [d, m.set]; });
  const isCountryMap = d => !!DATASETS[d] && d !== "world" && !DATASETS[d].world;
  const isAirports = (d = S.data) => d === "ap"; // (the airport games' own ways: hints, Name the code...)
  const isWorldSet = (d = S.data) => !!(DATASETS[d] && DATASETS[d].world); // airports or lakes: a set of things on the world map
  const isFeat = (d = S.data) => ["lakes", "seas", "straits", "islands", "regions", "rivers"].includes(d); // a World features game
  const isHC = (d = S.data) => d === "hc"; // the Countries of 1914 / 1938 / 1960
  // Name games that ask one at a time (airports): the next one is chosen for you, and the arrows skip
  const prompted = () => !!(DATASETS[S.data] && DATASETS[S.data].prompted) && isName();
  const geoFor = d => (DATASETS[d] && DATASETS[d].world ? geoAP[d] : geos[d] || (DATASETS[d] && d !== "world" ? null : geoWorld)); // null until loaded
  const dataOfRegion = r => (REGIONS[r] && REGIONS[r].data) || Object.keys(DATASETS).find(k => DATASETS[k].region === r) || "world";
  const capWord = (n = 1) => (n === 1 ? DATASETS[S.data].cap || "capital" : DATASETS[S.data].caps || "capitals");
  const noun = () => DATASETS[S.data].noun;
  // Big names (the top-bar title: countries, states, provinces, capitals; the Learning card's name) keep their full
  // size when they fit, and shrink only as far as they must (e.g. Newfoundland and Labrador, Saint Vincent and the
  // Grenadines). Refitted whenever the text or the width changes.
  // A name that would need to go below about 17 px on one line wraps onto two lines instead, as large as fits.
  // The top-bar title keeps its fixed height either way (its second line overlaps the score row below).
  function fitText(el) {
    if (!el.offsetParent) return; // hidden: fitted when it's shown
    el.style.fontSize = ""; el.style.whiteSpace = ""; el.style.lineHeight = ""; el.style.overflow = "";
    // exact text width (fractions of a pixel) against the room available, with 1 px to spare: rounded widths let a
    // name overflow by a fraction and still be cut off with "…"
    const range = document.createRange(), room = el.parentElement.getBoundingClientRect().width - 1;
    const wide = () => { range.selectNodeContents(el); return range.getBoundingClientRect().width > room; };
    const max = parseFloat(getComputedStyle(el).fontSize);
    let size = max;
    while (wide() && size > 17) { size -= 1; el.style.fontSize = size + "px"; }
    if (!wide()) return;
    el.style.whiteSpace = "normal"; el.style.lineHeight = "1.1"; el.style.overflow = "visible";
    size = Math.round(max * 0.85); el.style.fontSize = size + "px";
    // (History games: down to 11 px, so a long battle name is always readable in full on its two lines)
    const minTwo = S.mode === "hist" && el.id === "target" ? 11 : 13;
    while ((wide() || el.scrollHeight > size * 1.1 * 2 + 2) && size > minTwo) { size -= 1; el.style.fontSize = size + "px"; }
  }
  const FIT = ["target", "lcName"].map(id => $(id));
  const fitAll = () => FIT.forEach(fitText);
  FIT.forEach(el => {
    const fit = () => fitText(el);
    new MutationObserver(fit).observe(el, { childList: true, characterData: true, subtree: true });
    if (window.ResizeObserver) { const ro = new ResizeObserver(fit); ro.observe(el.parentElement); ro.observe(el); }
  });
  // the app's font arrives after the first fit (it was measured in the stand-in font): fit again once it's here
  if (document.fonts) { document.fonts.ready.then(fitAll); document.fonts.addEventListener("loadingdone", fitAll); }
  // shorter wording for a country map's top-bar title, if one is ever too long even on two lines (DATASETS[..].titles)
  const title = (key, usual) => (DATASETS[S.data].titles || {})[key] || usual;
  const phWord = () => ({ world: "Country", us: "State", ca: "Province", in: "State", uk: "County", ukc: "County", ukn: "Country" })[S.data]; // flag grid boxes
  const nouns = () => DATASETS[S.data].nouns;

  // Remembered between visits, on this phone: map toggles and the last game's settings.
  const PREFS_KEY = "gg.prefs.v1";
  let prefs = {};
  try { prefs = JSON.parse(localStorage.getItem(PREFS_KEY)) || {}; } catch (e) { prefs = {}; }
  function savePrefs(changes) {
    Object.assign(prefs, changes);
    try { localStorage.setItem(PREFS_KEY, JSON.stringify(prefs)); } catch (e) { /* storage blocked: just don't remember */ }
  }
  const state = {};     // iso -> 'good' | 'bad' | 'flash'
  const flashing = {};  // iso -> true while a wrong tap flashes yellow
  let geo, main, inset = null;

  // Regions for quizzes and the jump bar. `view` is tuned separately for the globe and the flat map:
  // [centre longitude, centre latitude, degrees across the screen's shorter side].
  // `crop` is the region game's box, [[west, south], [east, north]]: the map can't leave it.
  // Russia and Turkey count in Europe and Asia; Caribbean countries also count in North America.
  const REGIONS = {
    world:    { name: "World" },
    europe:   { name: "Europe",        test: c => c.cont.includes("Europe"),        view: { globe: [9, 55, 46],        flat: [9, 55, 66] },        crop: [[-26, 33], [50, 72]] }, // wide enough for Iceland
    asia:     { name: "Asia",          test: c => c.cont.includes("Asia"),          view: { globe: [88, 22.5, 88],     flat: [88, 22.5, 114.6] },  crop: [[24, -12], [150, 62]] },
    africa:   { name: "Africa",        test: c => c.cont.includes("Africa"),        view: { globe: [17, 1, 72],        flat: [17, 1, 86] },        crop: [[-27, -37], [60, 38]] },
    namerica: { name: "North America", test: c => c.cont.includes("North America"), view: { globe: [-90, 25, 69],      flat: [-104, 39.5, 90.3] }, crop: [[-170, 5], [-50, 75]] },
    carib:    { name: "Caribbean",     test: c => c.car,                            view: { globe: [-72.5, 18, 25.7],  flat: [-72.5, 18, 25.7] },  crop: [[-87, 9], [-58, 28]] },
    samerica: { name: "South America", test: c => c.cont.includes("South America"), view: { globe: [-58, -21.5, 44.7], flat: [-58, -24, 56] },     crop: [[-93, -57], [-33, 14]] },
    usa:      { name: "United States", us: true, test: () => true }, // the whole US map (US states games)
    canada:   { name: "Canada", us: true, test: () => true },        // the whole Canada map (provinces games)
    // India: with the union territories switched off, only the 28 states (Learning mode always shows all 36)
    india:    { name: "India", us: true, test: c => S.ut !== false || S.mode === "explore" || c.info.kind === "State" },
    china:    { name: "China", us: true, test: () => true },
    russia:   { name: "Russia", us: true, test: () => true },
    australia: { name: "Australia", us: true, test: () => true },
    mexico:   { name: "Mexico", us: true, test: () => true },
    brazil:   { name: "Brazil", us: true, test: () => true },
    germany:  { name: "Germany", us: true, test: () => true },
    japan:    { name: "Japan", us: true, test: () => true },
    france:   { name: "France", us: true, test: () => true },
    // Italy: the enclaves (Vatican City, San Marino) are independent countries, so only in Learning mode
    italy:    { name: "Italy", us: true, test: c => !c.info.enclave || S.mode === "explore" },
    spain:    { name: "Spain", us: true, test: () => true },
    nigeria:  { name: "Nigeria", us: true, test: () => true },
    argentina: { name: "Argentina", us: true, test: () => true },
    spainp:   { name: "Spain (provinces)", us: true, data: "esp", test: () => true },
    // Britain and Ireland, for each county set (added below): the whole map, England, Scotland, Wales and Ireland
    oceania:  { name: "Oceania",       test: c => c.cont.includes("Oceania"),       view: { globe: [167, -16, 74.3],   flat: [167, -16, 74.3] },   crop: [[110, -50], [212, 22]] },
  };
  // Britain and Ireland's regions, for both county sets. The Crown Dependencies are only in the whole-map games, when
  // switched on (and always in Learning mode).
  Object.entries(NEW_MAPS).forEach(([d, m]) => {
    // (enclaves, independent countries drawn on the map: Learning mode only, like Italy's)
    REGIONS[m.region || m.style] = { name: m.name + (m.sub ? ` (${m.nouns})` : ""), us: true, data: d,
      test: c => !c.info.enclave || S.mode === "explore" };
    // a map's own regions (Turkey's geographic regions): the parts whose card fact (groupField, default "region") matches
    (m.groups || []).forEach(([key, label]) => {
      // (fit: the game opens zoomed to these parts, with no crop, so you can still zoom out to the whole country)
      REGIONS[`${m.region || m.style}-${key}`] = { name: `${m.name}: ${label}`, us: true, data: d, fit: true,
        test: c => !!c.info.facts && c.info.facts[m.groupField || "region"] === label };
    });
  });
  [["uk", "historic"], ["ukc", "ceremonial"]].forEach(([d]) => {
    const all = c => !c.info.cd || S.cd || S.mode === "explore";
    REGIONS[d] = { name: "Britain & Ireland", us: true, data: d, test: all };
    REGIONS[d + "-eng"] = { name: "England", us: true, data: d, test: c => c.info.nation === "England",
      view: { flat: [-1.6, 52.9, 6.6] }, crop: [[-6.6, 49.8], [2.2, 55.9]] };
    REGIONS[d + "-sco"] = { name: "Scotland", us: true, data: d, test: c => c.info.nation === "Scotland",
      view: { flat: [-4.3, 58.0, 6.6] }, crop: [[-8.9, 54.5], [-0.5, 61]] };
    REGIONS[d + "-wal"] = { name: "Wales", us: true, data: d, test: c => c.info.nation === "Wales",
      view: { flat: [-3.75, 52.4, 2.9] }, crop: [[-5.6, 51.3], [-2.6, 53.5]] };
    REGIONS[d + "-ire"] = { name: "Ireland", us: true, data: d, test: c => c.info.island === "Ireland",
      view: { flat: [-7.9, 53.45, 5.2] }, crop: [[-10.8, 51.3], [-5.3, 55.5]] };
    // for Learning mode's "Focus on Northern Ireland" / "Focus on the Republic of Ireland"
    REGIONS[d + "-nir"] = { name: "Northern Ireland", us: true, data: d, test: c => c.info.nation === "Northern Ireland",
      view: { flat: [-6.7, 54.65, 2.4] }, crop: [[-8.4, 53.9], [-5.2, 55.45]] };
    REGIONS[d + "-roi"] = { name: "Republic of Ireland", us: true, data: d, test: c => c.info.nation === "Republic of Ireland",
      view: { flat: [-8.0, 53.3, 5.0] }, crop: [[-10.8, 51.3], [-5.7, 55.5]] };
  });
  REGIONS.ukn = { name: "UK & Ireland", us: true, data: "ukn", test: () => true };

  // a country on the countries view -> its counties (in the county set last used), as a region of that set
  const NATION_REGION = { "N-ENG": "-eng", "N-SCO": "-sco", "N-WAL": "-wal", "N-NIR": "-nir", "N-IRL": "-roi" };
  const ukSet = () => (prefs.ukSet === "ukc" ? "ukc" : "uk");
  // Flag games leave out the counties with no registered flag
  const inRegion = c => (S.region === "world" || REGIONS[S.region].test(c)) && !TLB.hides(c)
    && !(flags() && c.info && c.info.flag === false) && !(caps() && !c.capitals.length);
  const regionCountries = () => geo.countries.filter(inRegion);

  // Games: find = Find the country, name = Name the countries, findcap = Find the country by its capital,
  // namecap = Name the capitals, explore = Free tap
  const isFind = () => S.mode === "find" || S.mode === "findcap" || S.mode === "findflag";
  const isName = () => S.mode === "name" || S.mode === "namecap" || S.mode === "nameflag";
  const caps = () => S.mode === "findcap" || S.mode === "namecap";
  const flags = () => S.mode === "findflag" || S.mode === "nameflag";
  // what games 5 and 6 show: flags, or coats of arms (Mexico)
  const emblem = (d = S.data) => (DATASETS[d] && DATASETS[d].emblem) || "flag";
  const emblems = (d = S.data) => (DATASETS[d] && DATASETS[d].emblems) || "flags";
  // flag image (the single-page test build carries the flags inside the page, in window.GG_FLAGS)
  const flagSrc = c => {
    const key = c.flagKey || c.iso; // states and provinces have their own folder (us/, ca/)
    return (window.GG_FLAGS && window.GG_FLAGS[key]) || `data/flags/${key}.webp`;
  };
  const capital = c => c.capitals[0] || "";
  // an airport: its code, name, city and country (the user, 2026-12-12: the review didn't give the city)
  const apCountry = c => { const w = c.info.ciso && geoWorld && geoWorld.byIso[c.info.ciso]; return w ? w.name : ""; };
  const apWhere = c => [c.info.city, apCountry(c)].filter(Boolean).join(", ");
  const label = c => (c.dot ? `${c.code}: ${c.info.full} · ${apWhere(c)}` : caps() ? `${c.name}: ${capital(c)}` : c.name);
  // the airport games' answers, for the list at the end: code -> { ok, given } (given: what was tapped or typed instead)
  const apAnswers = new Map();
  let selected = null;   // naming games: the country whose name or capital is being typed
  // the timeline under a country's own Learning map (js/timelines.js: the US statehood timeline, Russia's, Nigeria's
  // state splits...): which parts aren't formed in the year shown, and which change in it (highlighted)
  const TLB = GG.Timelines.bar;
  // reviewing a finished game: the tapped country is shown in dark green (right), dark red (missed) or blue
  const getState = c => (flashing[c.iso] ? "flash" : finished && c === reviewSel ? (state[c.iso] === "good" ? "goodSel" : state[c.iso] === "bad" ? "badSel" : "sel")
    : c === selected ? "sel" : state[c.iso] ||
    (TLB.isNew(c) ? "sel" : null));
  // still to answer (Free tap, or a finished naming game: any country in the region); taps near small
  // open countries snap to them
  // once a game is finished every country in the region is open again, for reviewing the answers
  // capitals games: show a capital's dot once its country or state has been answered (right, wrong, or given up)
  const showCapital = c => caps() && (state[c.iso] === "good" || state[c.iso] === "bad");
  const isOpen = c => inRegion(c) && (S.mode === "explore" || finished || !state[c.iso]);

  // `order` holds the countries still to answer. Find the country: the arrows move through it with no penalty.
  let order = [], idx = 0, target = null, nGood = 0, nBad = 0, finished = false, gaveUp = false, total = 0, reviewSel = null;
  let startTime = 0, endTime = 0;
  // hints used this game (any hint and it can't set a personal best), the questions already hinted (one hint each), and
  // when the game was paused (0: it isn't; the clock stops while it is). UX_PORT.md
  let hints = 0, pausedAt = 0, hintNote = null; // (hintNote: the question whose "It's in ..." note is showing)
  const hinted = new Set();
  // the game's title, top centre: "Find the country · Europe"
  const placeName = () => (S.region === "world" ? "The world" : REGIONS[S.region] ? REGIONS[S.region].name : "");
  function gameTitle(mode = S.mode) {
    if (isAirports()) return { find: "Find the airport", name: "Name the code", namecap: "Name the city" }[mode] || "Airport codes";
    if (mode === "findflag") return `Find by ${emblem()}`;
    if (mode === "nameflag") return `Name the ${emblems()}`;
    if (mode === "findcap") return `Find by ${capWord()}`;
    if (mode === "namecap") return `Name the ${capWord(2)}`;
    return mode === "name" ? `Name the ${nouns()}` : `Find the ${noun()}`;
  }
  // Hint (bottom left): the Find games of countries, capitals and flags, and the airport games. Zoom (bottom right): the
  // scored map games
  const hintable = () => (isAirports() ? isFind() || isName() : isFind() && !isFeat() && !isHC());
  const zoomable = () => (isFind() || isName()) && S.mode !== "nameflag" && !(isAirports() && S.mode === "name");
  // a scored game still being played (History: until its end card)
  const inPlay = () => (S.mode === "hist" ? !!(GG.History && GG.History.active() && !GG.History.over())
    : (isFind() || isName()) && !finished && !!startTime);
  // capitals games: parts that share their capital are one question (Greater London and the City of London; Aberdeen City
  // and Aberdeenshire; Minsk City and Minsk Region, run from Minsk; the user, 2026-12-06): either part answers it, and
  // both turn green or red together. `order` holds one of them.
  let capTwins = new Map();
  const twinsOf = c => capTwins.get(c.iso) || [c];
  const mark = (c, st) => twinsOf(c).forEach(t => { if (!state[t.iso]) state[t.iso] = st; });

  function newGame() {
    Object.keys(state).forEach(k => delete state[k]);
    apAnswers.clear();
    let list = regionCountries();
    capTwins = new Map();
    if (caps() && !isAirports()) {
      const by = new Map();
      list.forEach(c => { const k = capital(c).trim().toLowerCase(); if (k) { if (!by.has(k)) by.set(k, []); by.get(k).push(c); } });
      by.forEach(g => { if (g.length > 1) g.forEach(c => capTwins.set(c.iso, g)); });
      list = list.filter(c => twinsOf(c)[0] === c);
    }
    if (S.weak && isFind()) list = weakest(list, WEAK_COUNT);
    total = list.length;
    order = d3.shuffle(list); idx = 0; nGood = nBad = 0; finished = gaveUp = false; selected = null; reviewSel = null; $("reviewBar").hidden = true;
    apShown.clear(); apTries.clear(); apHintFor = null;
    hints = 0; hinted.clear(); unpause(); toast(null); hintNote = null;
    if (S.mode === "nameflag") buildFlagGrid(); else hideFlagGrid();
    startTime = Date.now();
    startClock();
    closeResults();
    show();
  }

  // ---------- knowledge gaps ("weak spots" in PLAN.md): the countries most worth practising ----------
  // Each country gets a score: how often it's been wrong (smoothed, so one miss isn't everything), raised the
  // longer it's been since you last saw it (simple spaced repetition). Never-asked countries sit in the middle,
  // above ones you already know well.
  const WEAK_COUNT = 20;
  function weakness(c) {
    const e = GG.Stats.entry(GG.Stats.skillOf(S.mode), c.iso);
    if (!e || !e.a) return 0.45;
    const wrong = (e.a - e.c + 1) / (e.a + 2);
    const days = (Date.now() - e.t) / 864e5;
    return wrong * (1 + Math.min(days / 7, 2));
  }
  function weakest(list, n) {
    return list.map(c => ({ c, w: weakness(c) + Math.random() * 0.02 })).sort((a, b) => b.w - a.w).slice(0, n).map(x => x.c);
  }

  // ---------- timer: elapsed time, or an optional countdown ----------
  let clockTimer = null, timeLimit = 0;
  function startClock() {
    clearInterval(clockTimer);
    timeLimit = S.timer && S.mode !== "explore" ? total * (isName() ? S.paceName || 10 : S.paceFind || 5) : 0;
    tickClock();
    clockTimer = setInterval(tickClock, 250);
  }
  function tickClock() {
    const el = $("clock");
    if (S.mode === "explore" || !startTime) { el.hidden = true; return; }
    const secs = Math.floor(((finished ? endTime : pausedAt || Date.now()) - startTime) / 1000);
    const shown = timeLimit ? Math.max(0, timeLimit - secs) : secs;
    el.hidden = false;
    el.textContent = `${Math.floor(shown / 60)}:${String(shown % 60).padStart(2, "0")}`;
    el.classList.toggle("low", !!timeLimit && shown <= 10 && !finished);
    if (timeLimit && !finished && !pausedAt && shown <= 0) timeUp();
  }
  function timeUp() {
    order.forEach(c => { if (!state[c.iso]) { mark(c, "bad"); nBad++; } });
    order = []; gaveUp = "time"; selected = null; $("nameInput").blur();
    finish();
  }
  function next() {
    order.splice(idx, 1);
    if (idx >= order.length) idx = 0;
    if (!order.length) { finish(); return; }
    show();
  }
  function step(d) {
    if (!(isFind() || prompted()) || order.length < 2) return;
    idx = (idx + d + order.length) % order.length;
    if (prompted()) { selected = order[idx]; $("nameInput").value = ""; }
    show();
  }
  function show() {
    const mode = S.mode, where = S.region === "world" ? "" : " · " + REGIONS[S.region].name;
    target = isFind() && !finished ? order[idx] || null : null;
    // airports' Name games: always asking one (the next is chosen for you)
    if (prompted() && !finished && order.length && !order.includes(selected)) { idx = Math.min(idx, order.length - 1); selected = order[idx]; }
    const t = $("target"); t.className = "target";
    const typing = isName() && !flags() && selected && !finished;
    // Find by flag shows the flag instead of a name
    $("targetFlag").hidden = !(S.mode === "findflag" && target);
    if (S.mode === "findflag" && target) { $("targetFlag").src = flagSrc(target); $("targetFlag").alt = `Which ${noun()} has this flag?`; }
    $("prev").hidden = $("fwd").hidden = !(isFind() || prompted()) || finished;
    // Hint: once a question (greyed once that one has had its hint); zoom: the scored map games
    const asked = isAirports() ? apAsked() : target;
    if (hintNote && hintNote !== asked) { hintNote = null; if ($("toast").textContent.startsWith("💡")) toast(null); } // (its question has gone)
    $("hintBtn").hidden = !hintable() || finished;
    $("hintBtn").disabled = !!asked && hinted.has(asked);
    $("zoomCtl").hidden = !zoomable();
    showApBig();
    // the airport Name games: the typing box goes on its own row in the box, under the prompt (Name the code: under the
    // airport's name, in the middle of the screen)
    const inp = $("nameInput"), big = !$("apBig").hidden, wide = prompted() && !big;
    const [home, before] = big ? [$("apBigInput"), null] : wide ? [$("gameBox"), $("gameBox").querySelector(".subbar")] : [$("nameLine"), $("nameClose")];
    if (inp.parentNode !== home) home.insertBefore(inp, before);
    $("nameInput").placeholder = isAirports() ? (caps() ? "Type the city" : "Type the code")
      : caps() ? `Capital of ${selected ? selected.name : ""}` : "Type the name";
    $("nameInput").hidden = !typing;
    // ✕ closes the box in the tap-any-country Name games; the airport games always ask one, so it isn't shown there
    $("nameClose").hidden = !typing || prompted();
    t.hidden = typing && !prompted();
    if (typing && prompted()) t.textContent = caps() ? selected.code : "What's its code?"; // (Name the code: the airport is in big letters below)
    if (mode === "earth") {
      $("eyebrow").textContent = "Earth";
      t.textContent = "Tap anything";
      $("score").textContent = "Plates, volcanoes, seas… tap one to learn about it. Layers: top right.";
    } else if (mode === "explore" && GG.tmOn) { // the time machine (js/timemachine.js)
      $("eyebrow").textContent = "History";
      t.textContent = GG.Timelines.story.on ? GG.Timelines.story.data.title : "Time machine"; // (a story: its name)
      $("score").textContent = GG.Timelines.story.on && !GG.Timelines.story.data.pieces.length ? "Press Play, or use the arrows." : "Tap a state or empire to learn about it."; // (a story of routes only has nothing to tap)
    } else if (mode === "explore") {
      $("eyebrow").textContent = "Learning mode" + where;
      t.textContent = title("tapAny", `Tap any ${noun()}`);
      $("score").textContent = `Tap any ${noun()} to learn about it.`;
    } else if (isName()) {
      $("eyebrow").textContent = finished ? "Finished · " + placeName() : gameTitle() + " · " + placeName();
      if (finished) {
        t.textContent = `${nGood} of ${total} named`;
        $("score").textContent = flags() ? "Missed flags are shown in red." : `Tap any ${noun()} to see its ${caps() ? capWord() : "name"}.`;
      } else {
        if (!typing) t.textContent = flags() ? title("flagEach", `Type each flag's ${noun()}`) : title("tapOne", `Tap a ${noun()}`);
        if (prompted() && selected) setTimeout(keepSelectedInView, 50);
        $("score").innerHTML = `<b>${nGood}</b> / ${total} named` + (nBad ? ` <span class="wrong">· ${nBad} wrong</span>` : "");
      }
    } else if (finished) {
      $("eyebrow").textContent = "Finished · " + placeName();
      t.textContent = `${nGood} of ${total} right`;
      $("score").innerHTML = `<b>${nGood}</b> / ${total} <span class="wrong">· ${nBad} wrong</span> · tap any ${noun()} to see it`;
    } else {
      $("eyebrow").textContent = gameTitle() + " · " + placeName() + (S.weak ? " · knowledge gaps" : "");
      t.textContent = S.mode === "findflag" ? "" : caps() ? capital(target) : target.name;
      $("score").innerHTML = `<b>${nGood}</b> / ${total} <span class="wrong">· ${nBad} wrong</span>`;
    }
    setTopRow();
    $("mapwrap").classList.toggle("flatmap", main.mode === "flat");
    redraw();
  }
  function redraw() { main.requestDraw(); if (inset) inset.requestDraw(); }
  function flashName(c) {
    Object.keys(state).forEach(k => { if (state[k] === "flash") delete state[k]; });
    $("target").hidden = false; $("target").textContent = label(c);
  }

  function tap(c, view) {
    if (!inRegion(c)) return; // countries outside the region are greyed out and do nothing
    if (S.mode === "explore") {
      // Reservations layer: name the reserved land under the tap (the card still shows the country or state)
      const res = main.reserves && view.lastTap ? view.reserveAt(view.lastTap[0], view.lastTap[1]) : null;
      if (res) toast(`${res.properties.n} · ${RES_KIND[res.properties.k] || res.properties.k || ""}`, 3000);
      flashName(c);
      state[c.iso] = "flash";
      showLearnCard(c);
      showFocus(c);
      redraw(); return;
    }
    if (finished) { reviewSel = c; flashName(c); if (isFeat() || isHC()) showLearnCard(c); redraw(); return; } // reviewing: tap any country to see its name (or capital); a lake: its card
    if (isName()) { tapName(c, view); return; }
    if (!target || state[c.iso] === "good" || state[c.iso] === "bad") return; // already-correct (green) and missed (red) countries do nothing
    // the next country appears instantly; the map keeps the green/red result
    const hit = twinsOf(target).includes(c); // (a capital two parts share: either part)
    GG.Stats.answer(S.mode, target.iso, hit);
    if (isAirports()) apAnswers.set(target.code, { ok: hit, given: hit ? "" : c.code });
    if (hit) { mark(target, "good"); nGood++; }
    else {
      mark(target, "bad"); nBad++;
      flashing[c.iso] = true; // the tapped country flashes yellow once
      setTimeout(() => { delete flashing[c.iso]; redraw(); }, 450);
      toast(isAirports() ? `Missed: ${target.code} is ${target.info.full}` : S.mode === "findflag" ? `Missed: that was the ${emblem()} of ${target.name}` : caps() ? `Missed: ${capital(target)} is in ${twinsOf(target).map(t => t.name).join(" and ")}` : "Missed: " + target.name,
        caps() || S.mode === "findflag" ? 2400 : 1800);
    }
    if (inset && view === inset) closeInset();
    next();
  }

  // ---------- airport games: the hint (no penalty), and Name the code's plain screen ----------
  const AP_NEAR = 100; // km: Find the airport with no dots, a tap this close counts
  let apHintFor = null;
  // the airport being asked: Find's target, or the Name games' selected one
  const apAsked = () => (S.mode === "find" ? target : selected);
  // Hint (bottom left): once a question, and counted: any hint and the game can't set a personal best (UX_PORT.md)
  $("hintBtn").onclick = () => {
    const c = isAirports() ? apAsked() : target;
    if (!c || finished || pausedAt || hinted.has(c) || !hintable()) return;
    hinted.add(c); hints++;
    if (!isAirports()) { hintNote = c; toast(`💡 It's ${hintWhere(c)}`, 3500); show(); return; } // the Find games: roughly where it is
    if (S.mode === "name") { apHintFor = c; show(); return; }   // Name the code: its first letter
    // Find / Name the city: zoom to the area (a generous frame, a little off-centre so it doesn't give it away)
    const span = 12, jx = (Math.random() - 0.5) * span * 0.5, jy = (Math.random() - 0.5) * span * 0.5;
    main.fitBox([[c.anchor[0] + jx - span / 2, c.anchor[1] + jy - span / 2], [c.anchor[0] + jx + span / 2, c.anchor[1] + jy + span / 2]]);
    if (S.mode === "namecap") apShown.add(c); // Name the city: show its dot
    show();
  };
  // Where a Find game's hint says the answer is. The world: its sub-region ("Southern Europe"). A country's map: its own
  // regions (Turkey's Black Sea region, the US's Midwest; Britain and Ireland's nations) when they group the parts, else a
  // direction ("the north-east"). Never a group that holds only the answer (it would give it away), and never the game's
  // own region (South America's countries are all in South America).
  function hintGroup(c) {
    const i = c.info || {};
    if (S.data === "world") return i.sub ? { name: i.sub, text: "in " + (i.sub === "Caribbean" ? "the Caribbean" : i.sub) } : null;
    const uk = S.data === "uk" || S.data === "ukc";
    let r = uk ? i.nation : i.region || (i.facts && i.facts.region);
    if (!r || typeof r !== "string") return null;
    r = r.replace(/\s*\(.*?\)/g, "").split(",")[0].trim().replace(/^The /, "");
    if (!r) return null;
    if (uk) return { name: r, text: "in " + (/^Republic/.test(r) ? "the " + r : r) };
    if (/^[a-z]/.test(r)) return { name: r, text: r === "coast" ? "on the coast" : "in the " + r }; // (Venezuela: the east...)
    return { name: r, text: "in the " + r + (/region$/i.test(r) ? "" : " region") };
  }
  function hintWhere(c) {
    const pool = regionCountries(), g = hintGroup(c);
    if (g) {
      const n = new Map();
      pool.forEach(x => { const h = hintGroup(x); if (h) n.set(h.name, (n.get(h.name) || 0) + 1); });
      const most = S.data === "world" ? Infinity : Math.max(2, Math.floor(pool.length / 3)); // (nearly one each: no help)
      if (n.size >= 2 && n.size <= most && n.get(g.name) > 1 && g.name !== placeName() && g.name !== c.name) return g.text;
    }
    // a direction: the answer's label point against the game's parts (longitudes cut at the widest gap, for the date line)
    const pts = pool.map(x => x.anchor).filter(Boolean);
    if (pts.length < 2 || !c.anchor) return "on the map";
    const lons = pts.map(p => p[0]).sort((a, b) => a - b);
    let cut = lons[0], gap = lons[0] + 360 - lons[lons.length - 1];
    for (let k = 1; k < lons.length; k++) if (lons[k] - lons[k - 1] > gap) { gap = lons[k] - lons[k - 1]; cut = lons[k]; }
    const X = lon => (((lon - cut) % 360) + 360) % 360, ys = pts.map(p => p[1]);
    const w = Math.max(...pts.map(p => X(p[0]))) || 1, y0 = Math.min(...ys), y1 = Math.max(...ys);
    const fx = X(c.anchor[0]) / w, fy = (c.anchor[1] - y0) / ((y1 - y0) || 1);
    const ns = fy > 2 / 3 ? "north" : fy < 1 / 3 ? "south" : "", ew = fx > 2 / 3 ? "east" : fx < 1 / 3 ? "west" : "";
    return "in the " + (ns && ew ? `${ns}-${ew}` : ns || ew || "centre");
  }
  // the Europe inset: each island group's land (moved like its airports) inside a frame, with its name
  async function apInsetDrawer() {
    const A = await GG.airportData();
    const groups = AP_INSETS.filter(g => apCodes.some(c => insetOf(A.airports[c].l) === g));
    if (!groups.length) return null;
    const move = (g, c) => (typeof c[0] === "number" ? [c[0] + g.shift[0], c[1] + g.shift[1]] : c.map(x => move(g, x)));
    const parts = groups.map(g => {
      const polys = [];
      geoWorld.f50.filter(f => f.c && (f.c.iso === "ESP" || f.c.iso === "PRT")).forEach(f => {
        const ps = f.geometry.type === "MultiPolygon" ? f.geometry.coordinates : [f.geometry.coordinates];
        ps.forEach(p => { const ll = d3.geoCentroid({ type: "Polygon", coordinates: p }); if (insetOf(ll) === g) polys.push(move(g, p)); });
      });
      const [w, s0, e, n] = g.box, pad = 0.3, W = w + g.shift[0] - pad, E = e + g.shift[0] + pad, S0 = s0 + g.shift[1] - pad, N = n + g.shift[1] + pad;
      const frame = { type: "LineString", coordinates: [[W, S0], [W, N], [E, N], [E, S0], [W, S0]] };
      return { g, land: { type: "MultiPolygon", coordinates: polys }, frame, label: [W + 0.2, N - 0.2] };
    });
    return (ctx, pt, proj) => {
      const path = d3.geoPath(proj, ctx), col = main.col;
      parts.forEach(p => {
        ctx.beginPath(); path(p.land); ctx.fillStyle = col.land; ctx.fill(); ctx.lineWidth = 0.8; ctx.strokeStyle = col.coast; ctx.stroke();
        ctx.beginPath(); path(p.frame); ctx.lineWidth = 1.2; ctx.setLineDash([5, 3]); ctx.strokeStyle = col.border; ctx.stroke(); ctx.setLineDash([]);
        const q = pt(p.label); if (!q) return;
        ctx.font = "600 10px Barlow, system-ui, sans-serif"; ctx.textAlign = "left"; ctx.textBaseline = "top";
        ctx.fillStyle = col.fg; ctx.fillText(p.g.name, q[0], q[1]);
      });
    };
  }
  function showApBig() {
    const on = isAirports() && S.mode === "name" && !finished && !!selected;
    $("apBig").hidden = !on;
    document.querySelector(".mapctl").classList.toggle("overbig", on); // just the lightbulb, above the plain screen
    if (!on) return;
    $("apBigName").textContent = selected.info.full;
    $("apBigSub").textContent = selected.info.city;
    $("apBigHint").textContent = apTries.get(selected) ? "1 attempt left" + (apHintFor === selected ? ` · starts with ${selected.code[0]}` : "")
      : apHintFor === selected ? `Starts with ${selected.code[0]}` : "";
    if (document.activeElement !== $("nameInput") && !overlayOpen() && document.hasFocus()) setTimeout(() => $("nameInput").focus(), 0); // the keyboard stays open
  }

  // ---------- game 2: Name the countries ----------
  // Tap any country, type its name; it goes green as soon as the name is right. No submit, no wrong answers.
  function tapName(c, view) {
    if (state[c.iso] === "good") return;          // already named
    selected = c;                                 // switching countries clears what was typed
    $("nameInput").value = "";
    if (inset && view === inset) closeInset();
    show();
    $("nameInput").focus();
    setTimeout(keepSelectedInView, 400);          // after the keyboard has opened and the map has resized
  }
  function keepSelectedInView() {
    if (isAirports() && !S.apDots) return; // (the dots are hidden: moving the map would give the airport away)
    if (!selected || !main.visible(selected.anchor)) return;
    const p = main.projection()(selected.anchor);
    if (p[0] < 20 || p[0] > main.w - 20 || p[1] < 20 || p[1] > main.h - 20) {
      main.lookAt(selected.anchor[0], selected.anchor[1], Math.min(main.w, main.h) * 0.9 / main.pxPerDeg());
    }
  }
  $("nameInput").addEventListener("input", () => {
    const typed = $("nameInput").value, match = selected && GG.nameMatches(selected, typed, caps() ? "capitals" : "names");
    // Name the code: three letters that aren't its code (or its city's code) are wrong: a red flash, and try again
    // (two tries: the first wrong one says "1 attempt left"; the second marks it wrong and moves on)
    if (!match && isAirports() && S.mode === "name" && selected && /^[a-z]{3}$/i.test(typed.trim())) {
      const inp = $("nameInput"), c = selected;
      inp.classList.remove("wrongflash"); void inp.offsetWidth; inp.classList.add("wrongflash");
      apTries.set(c, (apTries.get(c) || 0) + 1);
      if (apTries.get(c) < 2) {
        $("apBigHint").textContent = "1 attempt left";
        setTimeout(() => { inp.classList.remove("wrongflash"); inp.value = ""; }, 450);
        return;
      }
      GG.Stats.answer(S.mode, c.iso, false);
      state[c.iso] = "bad"; nBad++;
      apAnswers.set(c.code, { ok: false, given: typed.trim().toUpperCase() });
      toast(`Missed: ${c.info.full} is ${c.code}`, 2600);
      order = order.filter(o => o !== c); selected = null;
      setTimeout(() => { inp.classList.remove("wrongflash"); inp.value = ""; if (!order.length) { inp.blur(); finish(); } else show(); }, 450);
      return;
    }
    if (!match) return; // no reaction until it's right
    // accepted with a typo: show how it was typed and how it's spelled
    if (!match.exact) toast(`You typed “${typed.trim()}” — it's spelled “${match.name}”`, 4000);
    const tw = twinsOf(selected);
    if (isAirports()) apAnswers.set(selected.code, { ok: true, given: "" });
    mark(selected, "good"); nGood++;
    order = order.filter(c => !tw.includes(c));
    selected = null;
    $("nameInput").value = "";
    if (!prompted()) $("nameInput").blur();
    if (!order.length) { $("nameInput").blur(); finish(); return; }
    show();
    if (prompted()) $("nameInput").focus();
  });
  $("nameInput").addEventListener("keydown", e => { if (e.key === "Escape") { e.preventDefault(); closeName(); } });
  // Name the code: keep the keyboard open (tapping elsewhere doesn't close it while the game is on)
  const overlayOpen = () => !$("setup").hidden || !$("stats").hidden || !$("results").hidden || !$("pangea").hidden || !$("paused").hidden;
  $("nameInput").addEventListener("blur", () => {
    // (only while the page itself has focus: otherwise, e.g. switching apps, focus can't stick and this would loop)
    setTimeout(() => { if (!$("apBig").hidden && !overlayOpen() && document.hasFocus()) $("nameInput").focus(); }, 0);
  });
  function closeName() { selected = null; $("nameInput").blur(); show(); }
  $("nameClose").onclick = closeName;
  window.addEventListener("resize", () => setTimeout(keepSelectedInView, 50));

  // ---------- Pause (a scored game): the clock stops and the map is blurred; Resume, or Give up (UX_PORT.md) ----------
  const fmtClock = n => `${Math.floor(n / 60)}:${String(n % 60).padStart(2, "0")}`;
  function unpause() { pausedAt = 0; $("paused").hidden = true; $("app").classList.remove("paused"); }
  function pauseGame() {
    if (pausedAt || !inPlay()) return false;
    pausedAt = Date.now();
    $("nameInput").blur(); $("histInput").blur();
    $("pauseTitle").textContent = $("eyebrow").textContent;
    let done, of, nums, left;
    if (S.mode === "hist") {
      const p = GG.History.progress();
      done = p.done; of = p.rounds;
      nums = `Round <b>${p.round}</b> of ${p.rounds}`;
      left = `<b>${p.total.toLocaleString("en-GB")}</b> points`;
      $("pauseClock").textContent = "";
    } else {
      done = total - order.length; of = total;
      nums = `<b>${nGood}</b> / ${total} ` + (isFind() ? `· ${nBad} wrong` : "named" + (nBad ? ` · ${nBad} wrong` : ""));
      const k = order.length, w = k === 1 ? (flags() ? emblem() : caps() ? capWord() : noun()) : (flags() ? emblems() : caps() ? capWord(2) : nouns());
      left = `${k} ${w} to go` + (hints ? ` · 💡 ${hints} hint${hints === 1 ? "" : "s"} used` : "");
      $("pauseClock").textContent = $("clock").hidden ? "" : "⏱ " + $("clock").textContent;
    }
    $("pauseBar").style.width = (100 * done / Math.max(1, of)).toFixed(1) + "%";
    $("pauseScore").innerHTML = nums; $("pauseLeft").innerHTML = left;
    $("paused").hidden = false; $("app").classList.add("paused");
    return true;
  }
  function resumeGame() {
    if (!pausedAt) return;
    startTime += Date.now() - pausedAt;
    unpause(); tickClock();
    if (!$("apBig").hidden) $("nameInput").focus();
  }
  $("pauseBtn").onclick = pauseGame;
  $("resumeBtn").onclick = resumeGame;
  // Give up: one tap (Pause is the safety step); the rest are shown in red and the score comes up
  $("giveup").onclick = () => {
    if (!pausedAt) return;
    if (S.mode === "hist") { unpause(); GG.History.quit(); setTopRow(); return; }
    if (!finished) {
      order.forEach(c => { if (!state[c.iso]) { mark(c, "bad"); nBad++; } });
      order = []; gaveUp = true; selected = null; $("nameInput").blur();
      finish(); // (its time: up to the pause)
    }
    unpause();
  };
  // the top row: Pause while a scored game is on, else ‹ Menu; Play again once a game (not History: it has its own) is over
  function setTopRow() {
    const on = inPlay();
    $("pauseBtn").hidden = !on; $("menuBtn").hidden = on;
    $("againBtn").hidden = !(finished && S.mode !== "hist" && (isFind() || isName()));
  }
  $("againBtn").onclick = () => { closeResults(); newGame(); };
  new MutationObserver(() => setTopRow()).observe($("histEnd"), { attributes: true, attributeFilter: ["hidden"] });

  // ---------- Learning mode card ----------
  const esc = s => String(s).replace(/[&<>"]/g, ch => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[ch]));
  const num = n => n.toLocaleString("en-GB");
  function fmtPop(n, year) {
    if (!n) return "";
    const s = n >= 1e9 ? `${(n / 1e9).toFixed(2)} billion` : n >= 1e6 ? `${(n / 1e6).toFixed(n >= 1e7 ? 1 : 2)} million` : n >= 1e4 ? num(Math.round(n / 1000) * 1000) : `about ${num(n)}`;
    return year ? `${s} (${year})` : s;
  }
  const facts = rows => rows.filter(r => r[1]).map(([k, v, html]) => `<dt>${esc(k)}</dt><dd>${html ? v : esc(v)}</dd>`).join("");
  let learnMore = false;
  function showLearnCard(c) {
    showLearnCard0(c);
    const note = TLB.cardNote(c);
    if (note && !$("learnCard").hidden) $("lcMain").insertAdjacentHTML("afterbegin", note);
  }
  function showLearnCard0(c) {
    const i = c.info || {};
    $("lcMoreBtn").hidden = false; // (a timeline's card or the time machine's hides it)
    if (i.kind === "Lake") { showLakeCard(c, i); return; }
    if (i.kind === "Feature") { showFeatCard(c, i); return; }
    if (isHC() && i.year) { showHCCard(c, i); return; }
    if (main && (main.selDispute || main.selGrey)) { main.selDispute = null; main.selGrey = null; main.requestDraw(); } // (a disputed territory's or grey territory's highlight goes)
    $("lcFlag").hidden = false; // (a county with no flag hides it)
    // the map it's a part of (none: a country of the world map), and that map's card
    const d = Object.keys(geos).find(k => geos[k].byIso[c.iso] === c);
    if (CARDS[d]) { CARDS[d](c, i); return; }
    if (NEW_MAPS[d]) { showCountryCard(c, i, NEW_MAPS[d]); return; }
    if (i.kind === "nation") { showNationCard(c, i); return; }
    if (d === "uk" || d === "ukc" || d === "ukn") { showCountyCard(c, i); return; }
    // (the single-page test build carries the flags inside the page, in window.GG_FLAGS)
    $("lcFlag").src = flagSrc(c);
    $("lcFlag").alt = `Flag of ${c.name}`;
    $("lcName").textContent = c.name;
    $("lcSub").textContent = [c.cont.join(" and "), i.sub, ...(i.areas || [])].filter(Boolean)
      .filter((v, n, a) => a.indexOf(v) === n).join(" · ");
    $("lcMain").innerHTML = facts([
      [c.capitalNote ? "Capitals" : "Capital", c.capitalNote || c.capitals[0] || "None"],
      ["Population", fmtPop(i.pop, i.popYear)],
    ]);
    const group = (title, rows) => { const h = facts(rows); return h ? `<h4>${title}</h4><dl class="lcfacts">${h}</dl>` : ""; };
    $("lcMore").innerHTML =
      group("People", [
        [i.langs && i.langs.length > 1 ? "Languages" : "Language", (i.langs || []).join(", ")],
        ["People are called", i.demonym],
        ["Largest city", i.city],
        ["Currency", i.currency],
      ]) +
      group("Land", [
        ["Area", i.area ? `${num(Math.round(i.area))} km² (#${i.areaRank} of 197)` : ""],
        ["Coast", i.coast || "Landlocked"],
        ["Highest point", i.high],
        [/ to /.test(i.tz || "") ? "Time zones" : "Time zone", i.tz],
        ["Drives on the", i.drive && i.drive.toLowerCase()],
      ]) +
      group("History and status", [
        ["Formerly", i.former],
        ["Independence", i.ind],
        ["Government", i.gov],
        ["Recognition", i.rec],
        ["Income level", [i.income, i.gdppc ? `$${num(i.gdppc)} per person (${i.gdpYear})` : ""].filter(Boolean).join(", ")],
      ]) +
      disputesFor(c.iso).map(d => `<h4>Disputed: ${esc(d.name)}</h4><dl class="lcfacts">${facts(disputeRows(d))}</dl>` +
        (d.info ? `<p class="dspnote">${esc(d.info)}</p>` : "")).join("");
    setLearnMore(learnMore);
    $("learnCard").hidden = false;
  }
  // each country map's own card (the maps built by tools/build_country.py share showCountryCard; Britain and Ireland's
  // counties showCountyCard)
  const CARDS = { us: showStateCard, ca: showProvinceCard, in: showIndiaCard, cn: showChinaCard, ru: showRussiaCard, au: showAustraliaCard,
    mx: showMexicoCard, br: showBrazilCard, de: showGermanyCard, jp: showJapanCard, fr: showFranceCard, it: showItalyCard, es: showSpainCard,
    ng: showNigeriaCard, ar: showArgentinaCard, esp: showSpainProvinceCard };
  // A disputed territory (data/disputes.json): a small card saying who governs it, who claims it, since when, and why.
  // Tapping one in Learning mode opens it; the whole-country disputes (Taiwan, Kosovo...) go on that country's card instead.
  let disputesList = [];
  const disputesFor = iso => disputesList.filter(d => d.country === iso);
  // the disputes drawn (and tappable) on a map in Learning mode: the territories, and on a country map whose NEW_MAPS row
  // lists them (`disputes`: {country: its grey area's id}), whole-country ones too, shaped as that grey area (Kosovo on
  // Serbia's map). Each area fitted to the lines of the map it's on: the world map picks its own (js/mapview.js,
  // disputeShapes); a country map's come from data/disputes/<map>.json (tools/fit_disputes.py), loaded the first time
  // (until then, and for one it doesn't list, the 1:10m shape).
  const dspFits = {};
  // whether the country whose map is open claims or governs a disputed area (the map can be moved to those near its edge)
  const ownDispute = d => {
    const n = ((REGIONS[(DATASETS[S.data] || {}).region] || {}).name || "").replace(/\s*\(.*$/, "").toLowerCase();
    return !!n && `${d.claim || ""}, ${d.admin || ""}`.toLowerCase().split(/[^\p{L}\p{M}' -]+|\band\b/u).some(x => x.trim().replace(/^the /, "") === n.replace(/^the /, ""));
  };
  const mapDisputes = data => {
    const own = (NEW_MAPS[data] || {}).disputes || {};
    const fit = isCountryMap(data) ? dspFits[data] : null;
    if (fit === undefined) {
      dspFits[data] = null; // (loading)
      GG.loadDisputeFits(data).then(f => {
        dspFits[data] = f || {};
        if (main && S.data === data && S.mode === "explore") { main.disputes = mapDisputes(data); main.requestDraw(); }
      });
    }
    return disputesList.flatMap(d => {
      if (!d.country) {
        const light = fit && fit.light && fit.light[d.id], detail = fit && fit.detail && fit.detail[d.id];
        return [light || detail ? { ...d, shape: light || d.shape, detail: detail || null } : d];
      }
      const fid = own[d.id] || own[d.country]; // (by the dispute's id where one country holds two: Israel's West Bank and Gaza, both Palestine's)
      const f = fid && geo && geo.kind === data && (geo.f50 || []).find(f => f.id === fid);
      return f ? [{ ...d, shape: f.geometry }] : [];
    });
  };
  const disputeRows = d => [["Governed by", d.admin], ["Claimed by", d.claim], ["Disputed since", d.since]];
  // the world map's grey territories (shapes with no country of their own): tapped in Learning mode, a small card with whose
  // they are (the user, 2026-12-06); a disputed one opens its dispute card instead
  const UK = "United Kingdom", US = "United States", FR = "France", NL = "Netherlands", AU = "Australia", NZ = "New Zealand";
  const TERRITORIES = {
    "T-010": ["Antarctica", "", "Governed by the Antarctic Treaty (1959): seven countries' territorial claims are frozen"],
    "T-016": ["American Samoa", US, "An unincorporated territory"], "T-060": ["Bermuda", UK, "A British Overseas Territory"],
    "T-086": ["British Indian Ocean Territory", UK, "", "D-16"], "T-092": ["British Virgin Islands", UK, "A British Overseas Territory"],
    "T-136": ["Cayman Islands", UK, "A British Overseas Territory"], "T-184": ["Cook Islands", NZ, "A self-governing state in free association with New Zealand"],
    "T-234": ["Faroe Islands", "Denmark", "A self-governing part of the Kingdom of Denmark"], "T-238": ["Falkland Islands", UK, "", "D-31"],
    "T-239": ["South Georgia and the South Sandwich Islands", UK, "", "D-66"], "T-248": ["Åland Islands", "Finland", "An autonomous, demilitarised region of Finland"],
    "T-258": ["French Polynesia", FR, "An overseas collectivity"], "T-260": ["French Southern and Antarctic Lands", FR, "An overseas territory"],
    "T-304": ["Greenland", "Denmark", "A self-governing part of the Kingdom of Denmark"], "T-316": ["Guam", US, "An unincorporated territory"],
    "T-334": ["Heard Island and McDonald Islands", AU, "An external territory"], "T-344": ["Hong Kong", "China", "A special administrative region"],
    "T-446": ["Macau", "China", "A special administrative region"], "T-500": ["Montserrat", UK, "A British Overseas Territory"],
    "T-531": ["Curaçao", NL, "A constituent country of the Kingdom of the Netherlands"], "T-533": ["Aruba", NL, "A constituent country of the Kingdom of the Netherlands"],
    "T-534": ["Sint Maarten", NL, "A constituent country of the Kingdom of the Netherlands"], "T-540": ["New Caledonia", FR, "A special collectivity"],
    "T-570": ["Niue", NZ, "A self-governing state in free association with New Zealand"], "T-574": ["Norfolk Island", AU, "An external territory"],
    "T-580": ["Northern Mariana Islands", US, "A commonwealth"], "T-612": ["Pitcairn Islands", UK, "A British Overseas Territory"],
    "T-630": ["Puerto Rico", US, "A commonwealth"], "T-652": ["Saint Barthélemy", FR, "An overseas collectivity"],
    "T-654": ["Saint Helena, Ascension and Tristan da Cunha", UK, "A British Overseas Territory"], "T-660": ["Anguilla", UK, "A British Overseas Territory"],
    "T-663": ["Saint Martin", FR, "An overseas collectivity"], "T-666": ["Saint Pierre and Miquelon", FR, "An overseas collectivity"],
    "T-732": ["Western Sahara", "", "", "D-86"], "T-796": ["Turks and Caicos Islands", UK, "A British Overseas Territory"],
    "T-831": ["Guernsey", UK, "A Crown Dependency (not part of the United Kingdom)"], "T-832": ["Jersey", UK, "A Crown Dependency (not part of the United Kingdom)"],
    "T-833": ["Isle of Man", UK, "A Crown Dependency (not part of the United Kingdom)"], "T-850": ["United States Virgin Islands", US, "An unincorporated territory"],
    "T-876": ["Wallis and Futuna", FR, "An overseas collectivity"], "T-Ashmore": ["Ashmore and Cartier Islands", AU, "An external territory"],
    "T-Caribbean Netherlands": ["Caribbean Netherlands (Bonaire, Sint Eustatius, Saba)", NL, "Special municipalities of the Netherlands"],
    "T-France overseas": ["France's overseas regions (French Guiana, Guadeloupe, Martinique, Réunion, Mayotte)", FR, "Overseas regions: parts of France and the EU"],
    "T-Indian Ocean Ter.": ["Christmas Island and the Cocos (Keeling) Islands", AU, "Australia's Indian Ocean Territories"],
    "T-Siachen Glacier": ["Siachen Glacier", "", "", "D-74"], "T-Tokelau": ["Tokelau", NZ, "A dependent territory"],
    // (in the world map's finer levels only: Natural Earth's 1:10m map has them as shapes of their own)
    "T-Clipperton I.": ["Clipperton Island", FR, "An uninhabited overseas possession of France"],
    "T-Coral Sea Is.": ["Coral Sea Islands", AU, "An external territory"],
    "T-U.S. Minor Outlying Is.": ["United States Minor Outlying Islands", US, "Unincorporated island territories (Wake, Midway, Johnston, Baker, Howland, Jarvis, Palmyra, Kingman, Navassa)"],
    "T-Gibraltar": ["Gibraltar", UK, "", "D-33"], "T-Spratly Is.": ["Spratly Islands", "", "", "D-78"], "T-Scarborough Reef": ["Scarborough Shoal", "", "", "D-70"],
    "T-Bajo Nuevo Bank": ["Bajo Nuevo Bank", "", "", "D-07"], "T-Serranilla Bank": ["Serranilla Bank", "", "", "D-71"],
  };
  function showTerritoryCard(t) {
    const [name, sov, status] = t;
    selected = null;
    $("lcFlag").hidden = true;
    $("lcName").textContent = name;
    $("lcSub").textContent = sov ? "Territory" : "Not a country";
    $("lcMain").innerHTML = facts([["Belongs to", sov], ["Status", status]]);
    $("lcMore").innerHTML = "";
    $("lcMoreBtn").hidden = true;
    setLearnMore(false);
    $("focusBtn").hidden = true;
    $("learnCard").hidden = false;
  }
  // `under`: the country or part whose land it's on, if any (a link to its card: Kashmir's to India's)
  function showDisputeCard(d, under) {
    selected = null;
    $("lcFlag").hidden = true;
    $("lcName").textContent = d.name;
    $("lcSub").textContent = "Disputed territory";
    $("lcMain").innerHTML = facts(disputeRows(d)) + (d.info ? `<p class="dspnote">${esc(d.info)}</p>` : "") +
      (under ? `<p class="dspunder"><button class="linkbtn" id="dspUnder" type="button">${esc(under.name)}'s card ›</button></p>` : "");
    if (under) $("dspUnder").onclick = () => { main.selDispute = null; Object.keys(state).forEach(k => delete state[k]); tap(under, main); };
    $("lcMore").innerHTML = "";
    $("lcMoreBtn").hidden = true;
    setLearnMore(false);
    $("focusBtn").hidden = true;
    $("learnCard").hidden = false;
  }
  GG.loadDisputes().then(ds => { disputesList = ds || []; if (main) { main.disputes = S.mode === "explore" ? mapDisputes(S.data) : null; showDspChip(); main.requestDraw(); } });
  // The Disputed chip (Learning mode): the disputed areas' dotted outlines and rings on or off. Off at first on the world
  // map (less clutter), on for a country map; each remembered. Off, they can still be tapped (the user, 2026-12-14).
  const dspOn = data => (data === "world" ? !!prefs.dspWorld : prefs.dspMaps !== false);
  function showDspChip() {
    if (!main) return;
    const shown = S.mode === "explore" && !!(main.disputes && main.disputes.length), on = shown && dspOn(S.data);
    $("dspBtn").hidden = !shown;
    main.showDisputes = on;
    $("dspBtn").classList.toggle("on", on); $("dspBtn").setAttribute("aria-pressed", on);
  }
  $("dspBtn").onclick = () => { savePrefs(S.data === "world" ? { dspWorld: !dspOn("world") } : { dspMaps: !dspOn(S.data) }); showDspChip(); redraw(); };
  // US states: flag, region and abbreviation, capital, population; More facts in groups, like the country card
  const factGroup = (title, rows) => { const h = facts(rows); return h ? `<h4>${title}</h4><dl class="lcfacts">${h}</dl>` : ""; };
  // the UK and Ireland's countries (Learning mode's countries view)
  function showNationCard(c, i) {
    $("lcFlag").src = flagSrc(c); $("lcFlag").alt = c.iso === "N-NIR" ? "Union Flag" : `Flag of ${c.name}`;
    $("lcName").textContent = c.name;
    $("lcSub").textContent = c.iso === "N-IRL" ? "Independent country · Europe" : "Country of the United Kingdom";
    $("lcMain").innerHTML = facts([["Capital", c.capitals[0]], ["Population", fmtPop(i.pop, i.popYear)]]);
    $("lcMore").innerHTML =
      factGroup("People", [
        ["Largest city", i.city || `${c.capitals[0]} (the capital)`],
        [/,/.test(i.langs) ? "Languages" : "Language", i.langs],
        ["Patron saint", i.saint],
      ]) +
      factGroup("Land", [
        ["Area", `${num(i.area)} km² (${num(Math.round(i.area / 2.589988))} sq mi)`],
        ["Highest point", `${i.high[0]}, ${num(i.high[1])} m (${num(Math.round(i.high[1] * 3.28084))} ft)`],
        ["Counties", c.iso === "N-NIR" || c.iso === "N-IRL" ? `${i.historic} traditional counties` : `${i.historic} historic, ${i.ceremonial} ${c.iso === "N-WAL" ? "preserved" : c.iso === "N-SCO" ? "lieutenancy areas" : "ceremonial"}`],
      ]) +
      factGroup("History", [
        ["Story", i.history],
        ["Governed by", i.gov],
      ]) +
      factGroup("Symbols", [
        ["Flag", c.iso === "N-NIR" ? "No official flag of its own: the Union Flag is used" : ""],
        ["Emblem", i.flower],
      ]);
    setLearnMore(learnMore);
    $("learnCard").hidden = false;
  }
  // Britain and Ireland's counties: what kind of area it is, its county town, nation (and province, Irish name), area
  function showCountyCard(c, i) {
    $("lcFlag").hidden = !i.flag; // only counties with a registered flag have one
    if (i.flag) { $("lcFlag").src = flagSrc(c); $("lcFlag").alt = `Flag of ${c.name}`; }
    $("lcName").textContent = c.name;
    const what = i.cd ? "Crown Dependency" : i.kind === "ireland" ? "Traditional county"
      : i.kind === "historic" ? "Historic county"
      : i.nation === "Wales" ? "Preserved county" : i.nation === "Scotland" ? "Lieutenancy area" : "Ceremonial county";
    $("lcSub").textContent = [what, i.cd ? "" : i.nation, i.province ? `${i.province}` : ""].filter(Boolean).join(" · ");
    const n = (["uk", "ukc", "ukn"].includes(S.data) && geos[S.data] || geos.uk).countries.length;
    $("lcMain").innerHTML = facts([[i.cd ? "Capital" : "County town", c.capitals[0]], ["Area", `${num(i.area)} km² (${num(Math.round(i.area / 2.589988))} sq mi)`]]);
    const f = i.facts || {}; // tools/uk_facts.py
    const [gaaColours, gaaName] = (f.gaa || "").split(" · ");
    $("lcMore").innerHTML =
      factGroup("Names", [
        ["In Irish", i.irish],
        ["Also called", c.names.filter(x => x !== c.name && !/^(County|Co) /.test(x)).join(", ")],
        ["Other county towns", c.capitals.slice(1).filter(t => !/^(Kingston|Newcastle|Appleby|Port Laoise|Saint )$/.test(t)).join(", ")],
        ["Locals are called", f.people],
      ]) +
      factGroup("History", [
        ["Historic kingdom", f.kingdom],
        ["Clans", f.clans],
      ]) +
      factGroup("Culture", [
        ["County flower", f.flower],
        ["County day", f.day],
        ["Famous food", f.food],
        ["Landmark", f.landmark],
        ["Motto", f.motto],
      ]) +
      factGroup("Gaelic games", [
        ["County colours", gaaColours],
        ["Nickname", gaaName],
      ]) +
      factGroup("Land", [
        ["Size", S.data === "ukn" ? "" : `#${i.areaRank} of ${n} by area`],
      ]) +
      factGroup("Flag", [
        ["Shows", i.flag ? f.flag : ""],
        ["Status", i.flag ? (i.cd ? "Official flag" : "Registered in the UK Flag Registry") : i.cd ? "" : "No registered flag yet"],
      ]);
    setLearnMore(learnMore);
    $("learnCard").hidden = false;
  }
  // India's states and union territories (2011 census, the latest published)
  function showIndiaCard(c, i) {
    $("lcFlag").hidden = true; // Indian states and UTs have no official flags
    $("lcName").textContent = c.name;
    $("lcSub").textContent = `${i.kind} · ${i.region} India · ${i.abbr}`;
    $("lcMain").innerHTML = facts([[/ (in|and|also) /.test(i.capNote || "") ? "Capitals" : "Capital", i.capNote || c.capitals[0]],
      ["Population", fmtPop(i.pop, i.popYear)]]);
    const f = i.facts || {}; // tools/in_facts.py
    $("lcMore").innerHTML =
      factGroup("Names", [
        [f.scriptName ? `In ${f.scriptName}` : "", f.script ? `<span class="native">${esc(f.script)}</span>` : "", true],
        ["The name means", f.origin],
        [/,/.test(f.langs || "") ? "Languages" : "Language", f.langs],
      ]) +
      factGroup("People and culture", [
        ["Largest city", f.city || ""],
        ["Famous dish", f.dish],
        ["Textile", f.textile],
        ["Biggest festival", f.festival],
      ]) +
      factGroup("Land and nature", [
        ["Area", `${num(i.area)} km² (${num(Math.round(i.area / 2.589988))} sq mi), #${i.areaRank} of 36`],
        ["Highest point", f.high],
        ["Coast", i.coastal === undefined ? "" : i.coastal ? "Yes" : "Landlocked"],
        ["Borders", (i.borders || []).join(", ")],
        ["Main river", f.river],
        ["Climate", f.climate],
        ["National park", f.park],
      ]) +
      factGroup("History and landmarks", [
        ["In its present shape since", String(i.year)],
        ["Formed from", i.origin],
        ["Grew from", f.kingdom],
        ["UNESCO World Heritage", f.unesco],
        ["Pilgrimage", f.pilgrimage],
      ]) +
      factGroup("Symbols", [
        ["Animal", f.animal], ["Bird", f.bird], ["Flower", f.flower], ["Tree", f.tree],
      ]) +
      factGroup("Economy", [["Known for", f.economy]]);
    setLearnMore(learnMore);
    $("learnCard").hidden = false;
  }
  // China's provincial-level divisions (2020 census; Hong Kong and Macau 2021). Names in Chinese characters and pinyin.
  function showChinaCard(c, i) {
    const f = i.facts || {}; // tools/cn_facts.py
    $("lcFlag").hidden = !i.flag; // only Hong Kong and Macau have their own flags
    if (i.flag) { $("lcFlag").src = flagSrc(c); $("lcFlag").alt = `Flag of ${c.name}`; }
    $("lcName").textContent = c.name;
    $("lcSub").textContent = `${i.kind} · ${i.region} China · ${i.abbr}`;
    const city = i.kind === "Municipality" || i.kind === "Special administrative region";
    $("lcMain").innerHTML = facts([[city ? "City" : "Capital", city ? "The whole area is one city" : c.capitals[0]],
      ["Population", fmtPop(i.pop, i.popYear)]]);
    $("lcMore").innerHTML =
      factGroup("Names", [
        ["In Chinese", f.zh ? `<span class="native">${esc(f.zh)}</span> ${esc(f.py || "")}` : "", true],
        ["One-character name", f.short ? `<span class="native">${esc(f.short)}</span> (on number plates)` : "", true],
      ]) +
      factGroup("People and culture", [
        ["Largest city", f.city || ""],
        [/,| and /.test(f.langs || "") ? "Languages" : "Language", f.langs],
        ["Peoples", f.ethnic],
        ["Food", f.cuisine],
        ["Traditional art", f.art],
        ["Festival", f.festival],
      ]) +
      factGroup("Land and nature", [
        ["Area", `${num(i.area)} km² (${num(Math.round(i.area / 2.589988))} sq mi), #${i.areaRank} of 33`],
        ["Highest point", f.high],
        ["Coast", i.coastal === undefined ? "" : i.coastal ? "Yes" : "Landlocked"],
        ["Borders", (i.borders || []).join(", ")],
        ["Main river", f.river],
        ["Climate", f.climate],
        ["Scenic spot", f.scenic],
        ["Wildlife", f.animal],
      ]) +
      factGroup("History and landmarks", [
        ["Long ago", f.ancient],
        ["In its present form since", f.year],
        ["UNESCO World Heritage", f.unesco],
        ["Great Wall", f.wall],
      ]) +
      factGroup("Economy", [["Known for", f.industry]]);
    setLearnMore(learnMore);
    $("learnCard").hidden = false;
  }
  // Mexico's states and Mexico City (2020 census, INEGI). The picture is the coat of arms.
  function showMexicoCard(c, i) {
    const f = i.facts || {}; // tools/mx_facts.py, with the census languages added by tools/build_mx.py
    $("lcFlag").hidden = !i.flag;
    if (i.flag) { $("lcFlag").src = flagSrc(c); $("lcFlag").alt = `Coat of arms of ${c.name}`; }
    $("lcName").textContent = c.name;
    $("lcSub").textContent = [i.kind, i.region, i.abbr].filter(Boolean).join(" · ");
    $("lcMain").innerHTML = facts([[c.capitals.length ? "Capital" : "City", c.capitals[0] || "The capital of Mexico itself"],
      ["Population", fmtPop(i.pop, i.popYear)]]);
    const share = f.speakers && i.pop ? ` (${(100 * f.speakers / i.pop).toFixed(f.speakers / i.pop < 0.01 ? 1 : 0)}% speak one)` : "";
    $("lcMore").innerHTML =
      factGroup("People and culture", [
        ["Largest city", f.city || ""], ["Indigenous peoples", f.peoples],
        ["Indigenous languages", f.langs ? f.langs + share : ""], ["Famous dish", f.dish], ["Drink", f.drink],
        ["Music and dance", f.music], ["Biggest festival", f.festival],
      ]) +
      factGroup("Land and nature", [
        ["Area", `${num(i.area)} km² (${num(Math.round(i.area / 2.589988))} sq mi), #${i.areaRank} of 32`],
        ["Highest point", f.high], ["Coast", i.coastal === undefined ? "" : i.coastal ? "Yes" : "Landlocked"],
        ["Borders", (i.borders || []).join(", ")], ["Water", f.river], ["Climate", f.climate], ["Time zone", f.tz],
        ["Natural wonder", f.wonder], ["Animal", f.animal],
      ]) +
      factGroup("History and landmarks", [
        ["Became a state", i.year ? `${i.year}${i.order ? ` (the ${ordinal(i.order)} state)` : ""}` : ""],
        ["Ancient civilisation", f.ancient], ["UNESCO World Heritage", f.unesco], ["The name", f.origin],
      ]) +
      factGroup("Economy", [["Known for", f.industry]]);
    setLearnMore(learnMore);
    $("learnCard").hidden = false;
  }
  // Argentina's provinces (2022 census, INDEC)
  function showArgentinaCard(c, i) {
    const f = i.facts || {}; // tools/ar_facts.py
    $("lcFlag").src = flagSrc(c); $("lcFlag").alt = `Flag of ${c.name}`;
    $("lcName").textContent = c.name;
    $("lcSub").textContent = [i.kind, i.region].filter(Boolean).join(" · ");
    $("lcMain").innerHTML = facts([["Capital", c.capitals[0]], ["Population", fmtPop(i.pop, i.popYear)]]);
    $("lcMore").innerHTML =
      factGroup("People and culture", [
        ["People are called", f.demonym], ["Largest city", f.city || ""], ["Famous food", f.food], ["Drink", f.drink], ["Music or dance", f.music],
        ["Biggest festival", f.festival], ["Indigenous peoples", f.indigenous], ["Football", f.club], ["Famous person", f.person],
      ]) +
      factGroup("Land and nature", [
        ["Area", `${num(i.area)} km² (${num(Math.round(i.area / 2.589988))} sq mi), #${i.areaRank} of 24`],
        ["Region", i.region], ["Highest point", f.high], ["River or lake", f.river], ["Natural wonder", f.wonder], ["Climate", f.climate],
        ["Animal", f.animal], ["Coast", i.coastal === undefined ? "" : i.coastal ? "Yes" : "Landlocked"], ["Borders", (i.borders || []).join(", ")],
      ]) +
      factGroup("History", [["Became a province", f.became], ["UNESCO World Heritage", f.unesco]]) +
      factGroup("Economy", [["Known for", f.industry]]);
    setLearnMore(learnMore);
    $("learnCard").hidden = false;
  }
  // Nigeria's states (NBS 2019 estimates)
  function showNigeriaCard(c, i) {
    const f = i.facts || {}; // tools/ng_facts.py
    $("lcFlag").hidden = true; // no official state flags
    $("lcName").textContent = c.name;
    $("lcSub").textContent = [i.kind, i.region].filter(Boolean).join(" · ");
    $("lcMain").innerHTML = facts([["Capital", c.capitals[0]], ["Population", fmtPop(i.pop, i.popYear)]]);
    $("lcMore").innerHTML =
      factGroup("People and culture", [
        ["Nickname", f.nickname], ["Largest city", f.city || ""], ["Main ethnic groups", f.ethnic], ["Main languages", f.languages],
        ["Religion", f.religion], ["Famous dish", f.dish], ["Festival", f.festival], ["Traditional ruler", f.ruler], ["Famous person", f.person],
      ]) +
      factGroup("Land and nature", [
        ["Area", `${num(i.area)} km² (${num(Math.round(i.area / 2.589988))} sq mi), #${i.areaRank} of 37`],
        ["Zone", i.region], ["Main river", f.river], ["Climate", f.climate], ["Highest point", f.high], ["Natural wonder", f.wonder],
        ["Coast", i.coastal === undefined ? "" : i.coastal ? "Yes" : "Landlocked"], ["Borders", (i.borders || []).join(", ")],
      ]) +
      factGroup("History", [["Created", f.created], ["Old kingdom or empire", f.kingdom], ["UNESCO World Heritage", f.unesco]]) +
      factGroup("Economy", [["Known for", f.industry]]);
    setLearnMore(learnMore);
    $("learnCard").hidden = false;
  }
  // Spain's communities (INE, 1 January 2025)
  function showSpainCard(c, i) {
    const f = i.facts || {}; // tools/es_facts.py
    $("lcFlag").src = flagSrc(c); $("lcFlag").alt = `Flag of ${c.name}`;
    $("lcName").textContent = c.name;
    $("lcSub").textContent = [i.kind, f.own || (f.spanish !== c.name ? f.spanish : "")].filter(Boolean).join(" · ");
    $("lcMain").innerHTML = facts([[c.capitals.length > 1 && c.iso === "ES-CN" ? "Capitals" : "Capital",
      c.iso === "ES-CN" ? "Santa Cruz de Tenerife and Las Palmas de Gran Canaria" : c.capitals[0]], ["Population", fmtPop(i.pop, i.popYear)]]);
    $("lcMore").innerHTML =
      factGroup("People and culture", [
        ["Name in Spanish", f.spanish], ["In its own language", f.own], ["Co-official language", f.language], ["People are called", f.demonym],
        ["Largest city", f.city || ""], ["Famous dish", f.dish], ["Drink", f.drink], ["Biggest fiesta", f.fiesta], ["Music or dance", f.music], ["Football", f.club],
      ]) +
      factGroup("Land and nature", [
        ["Area", `${num(i.area)} km² (${num(Math.round(i.area / 2.589988))} sq mi), #${i.areaRank} of 19`],
        ["Provinces", i.provinces > 1 ? String(i.provinces) : ""], ["Highest point", f.high], ["Main river", f.river], ["Coast", f.coast],
        ["Borders", (i.borders || []).join(", ")], ["Natural wonder", f.wonder],
      ]) +
      factGroup("History and landmarks", [
        ["Old kingdom", f.kingdom], ["Moorish heritage", f.moorish], ["Landmark", f.landmark], ["UNESCO World Heritage", f.unesco],
      ]) +
      factGroup("Economy", [["Known for", f.industry]]) +
      (i.inset ? `<p class="lcnote">Shown in the box at the lower left: the Canaries are really about 1,000 km south-west of the mainland, off Africa.</p>` : "");
    setLearnMore(learnMore);
    $("learnCard").hidden = false;
  }
  // Spain's provinces: a shorter card
  function showSpainProvinceCard(c, i) {
    const f = i.facts || {};
    $("lcFlag").hidden = true;
    $("lcName").textContent = c.name;
    $("lcSub").textContent = [i.kind, i.community].filter(Boolean).join(" · ");
    $("lcMain").innerHTML = facts([["Capital", c.capitals[0]], ["Population", fmtPop(i.pop, i.popYear)]]);
    $("lcMore").innerHTML = factGroup("About", [
      ["Community", i.community], ["Area", `${num(i.area)} km² (#${i.areaRank} of 52)`], ["Landmark", f.landmark],
      ["Coast", i.coastal === undefined ? "" : i.coastal ? "Yes" : "Landlocked"],
    ]);
    setLearnMore(learnMore);
    $("learnCard").hidden = false;
  }
  // Italy's regions (ISTAT, 1 January 2026), and the enclaves' short cards
  function showItalyCard(c, i) {
    const f = i.facts || {}; // tools/it_facts.py
    $("lcFlag").hidden = !i.flag;
    if (i.flag) { $("lcFlag").src = flagSrc(c); $("lcFlag").alt = `Flag of ${c.name}`; }
    $("lcName").textContent = c.name;
    if (i.enclave) {
      $("lcSub").textContent = [i.kind, f.italian].filter(Boolean).join(" · ");
      $("lcMain").innerHTML = facts([["Capital", c.capitals[0]], ["Population", fmtPop(i.pop, i.popYear)], ["Area", f.area]]);
      $("lcMore").innerHTML = factGroup("About", [["Known for", f.about], ["Its own map", "Coming soon"]]);
      setLearnMore(learnMore);
      $("learnCard").hidden = false;
      return;
    }
    $("lcSub").textContent = [i.kind, f.italian && f.italian !== c.name ? f.italian : ""].filter(Boolean).join(" · ");
    $("lcMain").innerHTML = facts([["Capital", c.capitals[0]], ["Population", fmtPop(i.pop, i.popYear)]]);
    $("lcMore").innerHTML =
      factGroup("People and culture", [
        ["Name in Italian", f.italian], ["People are called", f.demonym], ["Dialect or language", f.dialect], ["Largest city", f.city || ""],
        ["Famous dish", f.dish], ["Protected food", f.dop], ["Wine", f.wine], ["Biggest festival", f.festival], ["Famous person", f.person],
      ]) +
      factGroup("Land and nature", [
        ["Area", `${num(i.area)} km² (${num(Math.round(i.area / 2.589988))} sq mi), #${i.areaRank} of 20`],
        ["Highest point", f.high], ["River or lake", f.river], ["Natural wonder", f.wonder], ["Coast", f.coast],
        ["Borders", (i.borders || []).join(", ")],
      ]) +
      factGroup("History and landmarks", [
        ["Special statute", i.kind === "Autonomous region" ? "Yes" : "No"], ["Before unification", f.before], ["Landmark", f.landmark],
        ["UNESCO World Heritage", f.unesco],
      ]) +
      factGroup("Economy", [["Known for", f.industry]]);
    setLearnMore(learnMore);
    $("learnCard").hidden = false;
  }
  // France's regions (INSEE legal populations)
  function showFranceCard(c, i) {
    const f = i.facts || {}; // tools/fr_facts.py
    $("lcFlag").hidden = true; // most regions have no official flag
    $("lcName").textContent = c.name;
    $("lcSub").textContent = [i.kind, f.french && f.french !== c.name ? f.french : ""].filter(Boolean).join(" · ");
    $("lcMain").innerHTML = facts([["Capital", c.capitals[0]], ["Population", fmtPop(i.pop, i.popYear)]]);
    $("lcMore").innerHTML =
      factGroup("People and culture", [
        ["Name in French", f.french], ["People are called", f.demonym], ["Regional language", f.language], ["Largest city", f.city || ""],
        ["Famous dish", f.dish], ["Cheese", f.cheese], ["Wine or drink", f.drink], ["Biggest festival", f.festival], ["Famous person", f.person],
      ]) +
      factGroup("Land and nature", [
        ["Area", `${num(i.area)} km² (${num(Math.round(i.area / 2.589988))} sq mi), #${i.areaRank} of 13`],
        ["Highest point", f.high], ["Main river", f.river], ["Coast", f.coast], ["Borders", (i.borders || []).join(", ")],
        ["Natural wonder", f.wonder],
      ]) +
      factGroup("History and landmarks", [
        ["Historic provinces", f.provinces], ["Formed", f.formed], ["Landmark", f.landmark], ["UNESCO World Heritage", f.unesco],
      ]) +
      factGroup("Economy", [["Known for", f.industry]]);
    setLearnMore(learnMore);
    $("learnCard").hidden = false;
  }
  // Japan's prefectures (2020 census)
  function showJapanCard(c, i) {
    const f = i.facts || {}; // tools/jp_facts.py
    $("lcFlag").src = flagSrc(c); $("lcFlag").alt = `Flag of ${c.name}`;
    $("lcName").innerHTML = `${esc(c.name)}${f.kanji ? ` <span class="native-ja">${esc(f.kanji)}</span>` : ""}`;
    $("lcSub").textContent = [i.kind, i.region ? `${i.region} region` : ""].filter(Boolean).join(" · ");
    $("lcMain").innerHTML = facts([["Capital", c.capitals[0]], ["Population", fmtPop(i.pop, i.popYear)]]);
    $("lcMore").innerHTML =
      factGroup("Name", [
        ["In Japanese", f.kanji ? `<span class="native-ja">${esc(f.kanji)}</span> ${esc(f.reading || "")}` : "", true],
        ["The name means", f.meaning], ["Old province", f.province],
      ]) +
      factGroup("People and culture", [
        ["Largest city", f.city || ""], ["Famous food", f.food], ["Festival", f.festival], ["Traditional craft", f.craft],
        ["Dialect", f.dialect], ["Mascot", f.mascot],
      ]) +
      factGroup("Land and nature", [
        ["Area", `${num(i.area)} km² (${num(Math.round(i.area / 2.589988))} sq mi), #${i.areaRank} of 47`],
        ["Highest point", f.high], ["River or lake", f.river], ["Natural wonder", f.wonder], ["Hot springs", f.onsen],
        ["Symbols", f.symbols],
      ]) +
      factGroup("History and landmarks", [["Castle or temple", f.castle], ["UNESCO World Heritage", f.unesco]]) +
      factGroup("Economy", [["Known for", f.industry]]);
    setLearnMore(learnMore);
    $("learnCard").hidden = false;
  }
  // Germany's states (Destatis, on the 2022 census basis)
  function showGermanyCard(c, i) {
    const f = i.facts || {}; // tools/de_facts.py
    $("lcFlag").src = flagSrc(c); $("lcFlag").alt = `Flag of ${c.name}`;
    $("lcName").textContent = c.name;
    $("lcSub").textContent = [i.kind, f.german && f.german !== c.name ? f.german : "", i.abbr].filter(Boolean).join(" · ");
    $("lcMain").innerHTML = facts([["Capital", c.capitals[0]], ["Population", fmtPop(i.pop, i.popYear)]]);
    $("lcMore").innerHTML =
      factGroup("People and culture", [
        ["Name in German", f.german], ["People are called", f.demonym], ["Dialect", f.dialect], ["Largest city", f.city || ""],
        ["Famous dish", f.dish], ["Beer or wine", f.drink], ["Biggest festival", f.festival], ["Football", f.club],
      ]) +
      factGroup("Land and nature", [
        ["Area", `${num(i.area)} km² (${num(Math.round(i.area / 2.589988))} sq mi), #${i.areaRank} of 16`],
        ["Highest point", f.high], ["Coast", f.coast], ["Borders", (i.borders || []).join(", ")], ["Main river", f.river],
        ["Natural wonder", f.wonder],
      ]) +
      factGroup("History and landmarks", [
        ["State since", i.year ? String(i.year) : ""], ["Before", f.before], ["Before 1990", f.side], ["Landmark", f.landmark],
        ["UNESCO World Heritage", f.unesco],
      ]) +
      factGroup("Economy", [["Known for", f.industry], ["Famous company", f.company]]);
    setLearnMore(learnMore);
    $("learnCard").hidden = false;
  }
  // The maps built by tools/build_country.py (Austria, Czechia, Poland, the Netherlands, Belgium): the same 18 facts
  // (tools/<code>_facts.py), plus each country's own (`special`)
  function showCountryCard(c, i, m) {
    const f = i.facts || {};
    $("lcFlag").hidden = !i.flag;
    if (i.flag) { $("lcFlag").src = flagSrc(c); $("lcFlag").alt = `${m.emblems && !i.enclave ? "Coat of arms" : "Flag"} of ${c.name}`; }
    $("lcName").textContent = c.name;
    if (i.enclave) { // an independent country inside the map (Lesotho, Eswatini): a short card
      $("lcSub").textContent = i.kind;
      $("lcMain").innerHTML = facts([["Capital", c.capitals[0]], ["Population", fmtPop(i.pop, i.popYear)],
        ["Area", i.area ? `${num(i.area)} km² (${num(Math.round(i.area / 2.589988))} sq mi)` : ""]]);
      $("lcMore").innerHTML = factGroup("About", [["Known for", f.about], ["Borders", (i.borders || []).join(", ")], ["Its own map", "Coming soon"]]);
      setLearnMore(learnMore);
      $("learnCard").hidden = false;
      return;
    }
    $("lcSub").textContent = [i.kind, f.local && f.local !== c.name ? f.local : ""].filter(Boolean).join(" · ");
    $("lcSub").classList.toggle("sub-tc", m.nativeFont === "tc"); // (Taiwan's Traditional Chinese, in its own font: the shared one draws mainland forms)
    const capNote = i.capNote || c.capitals[0] || "";
    // (a landmark map, the Vatican's: what it is and when it was built, in place of capital and population)
    $("lcMain").innerHTML = m.landmarks ? facts([["What it is", f.what], ["Built", f.built]])
      : facts([[/ and /.test(i.capNote || "") ? "Capitals" : "Capital", capNote], ["Population", fmtPop(i.pop, i.popYear)]]);
    const sp = m.specials || [[m.special, "special"]], spk = new Set(sp.map(x => x[1]));
    const own = k => spk.has(k) ? "" : f[k]; // (a shared fact the map's own heading shows instead: not twice)
    $("lcMore").innerHTML =
      factGroup("People and culture", [
        // (a name in another script, such as Hangul or Arabic, in the cards' script font, laid out right to left where needed)
        [`Name in ${f.lang || m.lang || "the local language"}`, /[^\u0000-\u024F\u1E00-\u1EFF]/.test(f.local || "") ? `<span class="native${m.nativeFont ? " native-" + m.nativeFont : ""}" dir="auto">${esc(f.local)}</span>` : f.local,
          /[^\u0000-\u024F\u1E00-\u1EFF]/.test(f.local || "")], ["People are called", own("demonym")], ["Dialect or language", own("dialect")],
        ["Largest city", f.city || ""], ["Famous dish", own("dish")], ["Famous drink", own("drink")], ["Biggest festival", own("festival")],
        ["Football", own("club")], ["Famous person", own("person")],
      ]) +
      factGroup("Land and nature", [
        [m.landArea ? "Land area" : "Area", m.landmarks ? "" : `${num(i.area)} km² (${num(Math.round(i.area / 2.589988))} sq mi), #${i.areaRank} of ${i.of}`],
        ["Highest point", own("high")], ["Coast", i.coastal === undefined || m.landmarks ? "" : i.coastal ? "Yes" : "Landlocked"],
        ["Borders", m.landmarks ? "" : (i.borders || []).join(", ")], ["Main river", own("river")], ["Natural wonder", own("wonder")],
      ]) +
      factGroup("History and landmarks", [
        ["Historic region", own("historic")], ...sp.map(([label, k]) => [label, f[k]]),
        ["Landmark", own("landmark")], ["UNESCO World Heritage", own("unesco")],
      ]) +
      factGroup("Economy", [["Known for", own("known")], ["Famous company", own("company")]]);
    setLearnMore(learnMore);
    $("learnCard").hidden = false;
  }
  // Brazil's states and the Federal District (2022 census, IBGE)
  function showBrazilCard(c, i) {
    const f = i.facts || {}; // tools/br_facts.py
    $("lcFlag").src = flagSrc(c); $("lcFlag").alt = `Flag of ${c.name}`;
    $("lcName").textContent = c.name;
    $("lcSub").textContent = [i.kind, i.region, i.abbr].filter(Boolean).join(" · ");
    $("lcMain").innerHTML = facts([["Capital", c.capitals[0]], ["Population", fmtPop(i.pop, i.popYear)]]);
    $("lcMore").innerHTML =
      factGroup("People and culture", [
        ["People are called", f.demonym], ["Largest city", f.city || ""], ["Famous dish", f.dish], ["Music and dance", f.music],
        ["Biggest festival", f.festival], ["Football", f.club],
      ]) +
      factGroup("Land and nature", [
        ["Area", `${num(i.area)} km² (${num(Math.round(i.area / 2.589988))} sq mi), #${i.areaRank} of 27`],
        ["Highest point", f.high], ["Coast", i.coastal === undefined ? "" : i.coastal ? "Yes" : "Landlocked"],
        ["Borders", (i.borders || []).join(", ")], ["Main river", f.river], ["Biome", f.biome], ["Time zone", f.tz],
        ["Natural wonder", f.wonder], ["Animal", f.animal],
      ]) +
      factGroup("History and landmarks", [
        ["Since", i.year ? String(i.year) : ""], ["Before", f.before], ["UNESCO World Heritage", f.unesco], ["The name", f.origin],
      ]) +
      factGroup("Economy", [["Known for", f.industry]]);
    setLearnMore(learnMore);
    $("learnCard").hidden = false;
  }
  const ordinal = n => n + (n % 10 === 1 && n % 100 !== 11 ? "st" : n % 10 === 2 && n % 100 !== 12 ? "nd" : n % 10 === 3 && n % 100 !== 13 ? "rd" : "th");
  // Australia's states and territories (2021 census; areas from Geoscience Australia)
  function showAustraliaCard(c, i) {
    const f = i.facts || {}; // tools/au_facts.py
    $("lcFlag").hidden = !i.flag; // Jervis Bay has no flag of its own
    if (i.flag) { $("lcFlag").src = flagSrc(c); $("lcFlag").alt = `Flag of ${c.name}`; }
    $("lcName").textContent = c.name;
    $("lcSub").textContent = `${i.kind} · ${i.abbr}`;
    $("lcMain").innerHTML = facts([["Capital", c.capitals[0] || "None (run from Canberra)"], ["Population", fmtPop(i.pop, i.popYear)]]);
    $("lcMore").innerHTML =
      factGroup("People and culture", [
        ["Nickname", f.nickname], ["People are called", f.demonym], ["Largest city", f.city || ""],
        ["First Nations", f.first], ["Food and drink", f.food], ["Football", f.football],
      ]) +
      factGroup("Land and nature", [
        ["Area", `${num(i.area)} km² (${num(Math.round(i.area / 2.589988))} sq mi), #${i.areaRank} of 9`],
        ["Highest point", f.high],
        ["Coast", i.coastal === undefined ? "" : i.coastal ? "Yes" : "Landlocked"],
        ["Water", f.water], ["Climate", f.climate], ["Time zone", f.tz], ["Natural wonder", f.wonder],
        ["Animal", f.animal], ["Bird", f.bird], ["Flower", f.flower], ["Watch out for", f.danger],
      ]) +
      factGroup("History and landmarks", [
        ["Began", f.founded], ["The name", f.origin], ["UNESCO World Heritage", f.unesco], ["Number plates", f.plate],
      ]) +
      factGroup("Economy", [["Known for", f.industry]]);
    setLearnMore(learnMore);
    $("learnCard").hidden = false;
  }
  // Russia's federal subjects (2021 census). Names in Russian (Cyrillic).
  function showRussiaCard(c, i) {
    const f = i.facts || {}; // tools/ru_facts.py
    $("lcFlag").src = flagSrc(c); $("lcFlag").alt = `Flag of ${c.name}`;
    $("lcName").textContent = c.name;
    $("lcSub").textContent = `${i.kind} · ${i.region} Federal District · ${i.abbr}`;
    const city = i.kind === "Federal city";
    const capNote = c.iso === "RU-MOS" ? "Krasnogorsk (the government's seat; there's no official capital)"
      : c.iso === "RU-LEN" ? "Gatchina (since 2021; the government still sits in Saint Petersburg)" : c.capitals[0];
    $("lcMain").innerHTML = facts([[city ? "City" : "Capital", city ? "A city in its own right" : capNote],
      ["Population", fmtPop(i.pop, i.popYear)]]);
    $("lcMore").innerHTML =
      factGroup("Names", [
        ["In Russian", f.ru ? `<span class="native">${esc(f.ru)}</span>` : "", true],
        ["Soviet name", f.soviet],
      ]) +
      factGroup("People and culture", [
        ["Largest city", f.city || ""],
        ["Peoples", f.ethnic],
        [/,| and /.test(f.langs || "") ? "Languages" : "Language", f.langs],
        ["Religion", f.religion],
        ["Food", f.dish],
        ["Traditional craft", f.craft],
      ]) +
      factGroup("Land and nature", [
        ["Area", `${num(i.area)} km² (${num(Math.round(i.area / 2.589988))} sq mi), #${i.areaRank} of 83`],
        ["Highest point", f.high],
        ["Coast", i.coastal === undefined ? "" : i.coastal ? "Yes" : "Landlocked"],
        ["Borders", (i.borders || []).join(", ")],
        ["Main river", f.river],
        ["Climate", f.climate],
        ["Coldest", f.cold],
        [/ and /.test(f.tz || "") ? "Time zones" : "Time zone", f.tz ? `${f.tz}${f.tz === "UTC+3" ? " (Moscow time)" : ""}` : ""],
        ["Natural wonder", f.nature],
        ["Wildlife", f.animal],
      ]) +
      factGroup("History and landmarks", [
        ["Became part of Russia", f.joined],
        [city ? "Founded" : "In its present form since", f.year ? String(f.year) : ""],
        ["UNESCO World Heritage", f.unesco],
        ["Trans-Siberian Railway", f.transsib ? "Passes through" : ""],
      ]) +
      factGroup("Economy", [["Known for", f.industry]]);
    setLearnMore(learnMore);
    $("learnCard").hidden = false;
  }
  // a plain card (a piece of a land timeline, js/timelines.js: when it was held and who from): no flag, no more facts
  function simpleCard({ name, sub, rows, note }) {
    $("lcFlag").hidden = true;
    $("lcName").textContent = $("target").textContent = name;
    $("lcSub").textContent = sub;
    $("lcMain").innerHTML = facts(rows);
    if (note) $("lcMain").innerHTML += `<p class="lcnote">${esc(note)}</p>`;
    setLearnMore(false); $("lcMore").innerHTML = ""; $("lcMoreBtn").hidden = true;
    $("focusBtn").hidden = true; $("storyBtn").hidden = true;
    $("learnCard").hidden = false;
  }
  // Canada's provinces and territories (2021 census, areas from Statistics Canada)
  function showProvinceCard(c, i) {
    $("lcFlag").src = flagSrc(c); $("lcFlag").alt = `Flag of ${c.name}`;
    $("lcName").textContent = c.name;
    $("lcSub").textContent = `${i.kind} · ${i.region} · ${i.abbr}`;
    $("lcMain").innerHTML = facts([["Capital", c.capitals[0]], ["Population", fmtPop(i.pop, i.popYear)]]);
    const hi = i.high;
    const joined = i.year === 1867 ? "1867, at Confederation (a founding province)"
      : c.iso === "NU" ? "1999, split from the Northwest Territories"
      : c.iso === "YT" ? "1898, split from the Northwest Territories" : String(i.year);
    $("lcMore").innerHTML =
      factGroup("People", [
        ["Largest city", i.city || `${c.capitals[0]} (the capital)`],
      ]) +
      factGroup("Land", [
        ["Area", i.area ? `${num(i.area)} km² (${num(Math.round(i.area / 2.589988))} sq mi), #${i.areaRank} of 13` : ""],
        ["Highest point", hi ? `${hi[0]}, ${num(hi[1])} m (${num(Math.round(hi[1] * 3.28084))} ft)` : ""],
        [/;/.test(i.tz || "") ? "Time zones" : "Time zone", i.tz],
      ]) +
      factGroup("History", [
        ["Part of Canada since", joined],
        ["Name comes from", i.origin],
      ]) +
      factGroup(i.kind === "Territory" ? "Territorial symbols" : "Provincial symbols", [
        ["Bird", i.bird],
        ["Flower", i.flower],
      ]);
    setLearnMore(learnMore);
    $("learnCard").hidden = false;
  }
  function showStateCard(c, i) {
    $("lcFlag").src = flagSrc(c); $("lcFlag").alt = `Flag of ${c.name}`;
    $("lcName").textContent = c.name;
    $("lcSub").textContent = `${i.region} · ${i.abbr}`;
    $("lcMain").innerHTML = facts([["Capital", c.capitals[0]], ["Population", fmtPop(i.pop, i.popYear)]]);
    const ord = n => n + (n % 10 === 1 && n !== 11 ? "st" : n % 10 === 2 && n !== 12 ? "nd" : n % 10 === 3 && n !== 13 ? "rd" : "th");
    const hi = i.high;
    $("lcMore").innerHTML =
      factGroup("People", [
        ["Largest city", i.city || `${c.capitals[0]} (the capital)`],
        ["Nickname", i.nickname],
      ]) +
      factGroup("Land", [
        ["Area", i.areaSqMi ? `${num(Math.round(i.areaSqMi * 2.589988))} km² (${num(i.areaSqMi)} sq mi), #${i.areaRank} of 50` : ""],
        ["Highest point", hi ? `${hi[0]}, ${num(hi[2])} m (${num(hi[1])} ft)` : ""],
        [/;/.test(i.tz || "") ? "Time zones" : "Time zone", i.tz],
      ]) +
      factGroup("History", [
        ["Joined the Union", `${i.year} (the ${ord(i.order)} state)`],
        ["Name comes from", i.origin],
      ]) +
      factGroup("State symbols", [
        ["Bird", i.bird],
        ["Flower", i.flower],
      ]);
    setLearnMore(learnMore);
    $("learnCard").hidden = false;
  }
  function setLearnMore(on) {
    learnMore = on;
    $("lcMore").hidden = !on;
    $("lcMoreBtn").textContent = on ? "Fewer facts" : "More facts";
    $("lcMoreBtn").setAttribute("aria-expanded", on);
    $("lcWrap").classList.toggle("expanded", on);
    $("lcLess").hidden = !on; // the pinned "fewer facts" arrow, top left
  }
  let tmMore = true; // the time machine's cards open with all their facts, until they're cut down to fewer
  $("lcLess").onclick = () => { tmMore = false; setLearnMore(false); $("learnCard").scrollTop = 0; };
  $("lcMoreBtn").onclick = () => { setLearnMore(!learnMore); if (GG.tmOn) tmMore = learnMore; };
  // Earth mode's cards (js/earth.js): a name, a line under it, facts, a note; More facts: more rows, a longer text, the credit
  function earthCard(c) {
    selected = null;
    $("lcFlag").hidden = true;
    $("lcName").textContent = c.name;
    $("lcSub").textContent = c.sub || "";
    $("lcMain").innerHTML = facts(c.rows || []) + (c.note ? `<p class="dspnote">${esc(c.note)}</p>` : "") + (c.diagram || ""); // (a diagram: js/earth.js's own markup)
    earthCardMore(null, c);
    setLearnMore(false);
    $("focusBtn").hidden = true;
    $("learnCard").hidden = false;
    $("learnCard").scrollTop = 0;
  }
  // how much of the map's foot the card covers: a flat map can be moved up to see what's behind it (mapview.js, setCover)
  function cardCover() {
    if (!main) return;
    const m = $("map").getBoundingClientRect(), r = $("learnCard").getBoundingClientRect();
    main.setCover($("learnCard").hidden || !r.height ? 0 : m.bottom - r.top);
  }
  if (window.ResizeObserver) { const ro = new ResizeObserver(cardCover); ro.observe($("learnCard")); ro.observe($("map")); }
  // Earth mode's card folds away to just its name (the button beside close, or a tap on the name), and stays folded for
  // the next card until it's opened again; remembered on the phone. (Learning mode's cards don't fold: css)
  function setFold(on) {
    $("lcWrap").classList.toggle("folded", on);
    $("lcFold").setAttribute("aria-expanded", !on);
    $("lcFold").setAttribute("aria-label", on ? "Open the card" : "Fold the card");
    $("lcFoldIcon").setAttribute("d", on ? "M6 15l6-6 6 6" : "M6 16h12"); // folded: an up arrow; open: a bar
    if (on) { setLearnMore(false); $("learnCard").scrollTop = 0; }
  }
  // (the time machine's cards fold too, for as long as it's open; remembered on the phone only for Earth mode)
  const toggleFold = () => { const on = !$("lcWrap").classList.contains("folded"); setFold(on); if (!GG.tmOn) savePrefs({ earthFold: on }); };
  setFold(!!prefs.earthFold);
  $("lcFold").onclick = toggleFold;
  $("lcName").addEventListener("click", () => { if (S.mode === "earth" || GG.tmOn) toggleFold(); });
  let earthCardNow = null;
  function earthCardMore(text, c = earthCardNow) { // (text: a volcano's summary, which arrives after the card opens)
    earthCardNow = c;
    const rows = facts((c && c.more) || []);
    $("lcMore").innerHTML = (rows ? `<dl class="lcfacts">${rows}</dl>` : "") + (text ? `<p class="dspnote">${esc(text)}</p>` : "")
      + (c && c.credit ? `<p class="hint2">${esc(c.credit)}${c.terms ? ' <a href="terms.html" target="_blank" rel="noopener">Terms of use</a>' : ""}</p>` : "");
    $("lcMoreBtn").hidden = !(rows || text);
  }
  function hideLearnCard() {
    // (Learning mode: the box at the top named the country; with its card gone, it asks for a tap again)
    if (S.mode === "explore" && !GG.tmOn && !$("learnCard").hidden) $("target").textContent = title("tapAny", `Tap any ${noun()}`);
    if (GG.Earth) GG.Earth.clearSel(); $("learnCard").hidden = true; $("focusBtn").hidden = true; if (S.data === "world") $("storyBtn").hidden = true; setLearnMore(false); if (main && (main.selDispute || main.selGrey)) { main.selDispute = null; main.selGrey = null; main.requestDraw(); }
  } // the next card opens collapsed
  // Focus: a button above the card that opens a country's own map in Learning mode ("Focus on <name> ›").
  // Only the US has its own map so far; the plan is one for every country (PLAN.md).
  // Countries with their own map: the Countries tab in the New game menu and the Focus button both use this list.
  // `unit` names the parts (States, Provinces, Counties); `soon` ones are listed but can't be opened yet.
  const COUNTRY_MAPS = {
    USA: { name: "United States", focus: "The U.S.", cont: "North America", unit: "States", data: "us", region: "usa" },
    CAN: { name: "Canada", focus: "Canada", cont: "North America", unit: "Provinces & territories", data: "ca", region: "canada" },
    // the UK and Ireland share one map of Britain and Ireland's counties (Ireland opens on its own region)
    // (games use the ceremonial counties; the historic ones are in Learning mode only)
    GBR: { name: "United Kingdom", focus: "the UK", cont: "Europe", unit: "Counties", data: "ukc", region: "ukc", page: "Britain & Ireland" },
    IRL: { name: "Ireland", focus: "Ireland", cont: "Europe", unit: "Counties", data: "ukc", region: "ukc-ire", page: "Ireland", own: true },
    // coming next (India_plan.md, China_plan.md, Russia_plan.md, Australia_plan.md); Russia is in Europe and Asia
    IND: { name: "India", focus: "India", cont: "Asia", unit: "States & UTs", data: "in", region: "india" },
    CHN: { name: "China", focus: "China", cont: "Asia", unit: "Provinces", data: "cn", region: "china" },
    RUS: { name: "Russia", focus: "Russia", cont: ["Europe", "Asia"], unit: "Oblasts", data: "ru", region: "russia" },
    AUS: { name: "Australia", focus: "Australia", cont: "Oceania", unit: "States & territories", data: "au", region: "australia" },
    // coming next (Mexico_plan.md, Brazil_plan.md)
    MEX: { name: "Mexico", focus: "Mexico", cont: "North America", unit: "States", data: "mx", region: "mexico" },
    BRA: { name: "Brazil", focus: "Brazil", cont: "South America", unit: "States", data: "br", region: "brazil" },
    // the next wave (jobs/build_countries.md)
    DEU: { name: "Germany", focus: "Germany", cont: "Europe", unit: "States", data: "de", region: "germany" },
    FRA: { name: "France", focus: "France", cont: "Europe", unit: "Regions", data: "fr", region: "france" },
    ITA: { name: "Italy", focus: "Italy", cont: "Europe", unit: "Regions", data: "it", region: "italy" },
    ESP: { name: "Spain", focus: "Spain", cont: "Europe", unit: "Communities", data: "es", region: "spain" },
    JPN: { name: "Japan", focus: "Japan", cont: "Asia", unit: "Prefectures", data: "jp", region: "japan" },
    NGA: { name: "Nigeria", focus: "Nigeria", cont: "Africa", unit: "States", data: "ng", region: "nigeria" },
    ARG: { name: "Argentina", focus: "Argentina", cont: "South America", unit: "Provinces", data: "ar", region: "argentina" },
  };
  Object.entries(NEW_MAPS).forEach(([d, m]) => {
    if (!m.sub) COUNTRY_MAPS[m.a3] = { name: m.name, focus: m.focus || m.name, cont: m.cont || "Europe", unit: m.Nouns, data: d, region: m.region || m.style };
  });
  // from the world Learning map, the UK and Ireland open the countries view first
  // (Ireland opens straight on its own counties, in the county set last used in Learning mode)
  const FOCUS_INTO = { GBR: { region: "ukn", data: "ukn" }, IRL: { get region() { return ukSet() + "-ire"; }, get data() { return ukSet(); } },
  };
  let focusOn = null;
  let focusFrom = null; // the country whose "Focus on" button is showing
  function showFocus(c) {
    focusFrom = c;
    const m = S.data === "world" ? COUNTRY_MAPS[c.iso] : null;
    focusOn = m && !m.soon ? m : null;
    // the UK & Ireland countries view: each country opens its own counties
    if (S.data === "ukn" && NATION_REGION[c.iso]) {
      const d = ukSet();
      focusOn = { focus: c.iso === "N-IRL" ? "the Republic" : c.name, region: d + NATION_REGION[c.iso], data: d };
    }
    $("focusBtn").hidden = !focusOn;
    if (focusOn) $("focusBtn").textContent = `Focus on ${focusOn.focus} ›`;
    if (S.data === "world") showStoryBtn(c);
  }
  // the view you left when you focused on a country (per map: the world, or the UK & Ireland countries view),
  // so the back button returns to exactly that, with the country's card open again
  const viewBefore = {};
  $("focusBtn").onclick = () => {
    if (!focusOn) return;
    viewBefore[S.data] = { t: main.t, mode: main.mode, iso: focusFrom && focusFrom.iso };
    if (S.data === "world") delete viewBefore.ukn; // (a fresh trip from the world map: back goes to the world)
    const into = S.data === "world" && FOCUS_INTO[Object.keys(COUNTRY_MAPS).find(k => COUNTRY_MAPS[k] === focusOn)];
    startGame("explore", (into || focusOn).region, "flat", (into || focusOn).data);
  };
  // ---------- stories (js/timelines.js, Timelines.md): "▶" a story about the country, on its card on the world map and
  // on its own Learning map; and the list of every timeline and story (Learn, History: #storyPanel). Stories play in the
  // time machine; the ✕ of one opened from a card comes back to where you were. ----------
  let storyItem = null, storySeq = 0;
  const mapIso = d => Object.keys(COUNTRY_MAPS).find(k => COUNTRY_MAPS[k].data === d && !COUNTRY_MAPS[k].own) || null;
  async function showStoryBtn(c) {
    const seq = ++storySeq;
    storyItem = null; $("storyBtn").hidden = true;
    if (S.mode !== "explore" || (GG.TimeMachine && GG.TimeMachine.active())) return;
    const iso = c ? c.iso : isCountryMap(S.data) ? mapIso(S.data) : null;
    if (!iso) return;
    const list = await GG.Timelines.storiesOf(iso);
    if (seq !== storySeq || !list.length || S.mode !== "explore") return;
    storyItem = list[0];
    $("storyBtn").textContent = `▶ ${storyItem.title}`;
    $("storyBtn").setAttribute("aria-label", `Play the story: ${storyItem.title}`);
    $("storyBtn").hidden = false;
  }
  async function playStory(item, comeBack) {
    const from = comeBack ? { data: S.data, region: S.region, view: main.mode, t: main.t, list: S.list } : null;
    await openTimeMachine({ year: item.min }); // (at the story's first year, so no other year's map shows first)
    if (!GG.TimeMachine.active()) return;
    GG.Timelines.story.start(item.id, { from: comeBack ? "card" : "list", onExit: from ? () => {
      GG.TimeMachine.leave(); setFold(!!prefs.earthFold); setBorders(prefs.borders !== false); hideLearnCard();
      Promise.resolve(startGame("explore", from.region, from.view, from.data, { list: from.list })).then(() => main.setTransform(from.t, false));
    } : null });
  }
  $("storyBtn").onclick = () => { if (storyItem) playStory(storyItem, true); };
  // a timeline on a country's own map: that map, in Learning mode (its bar opens by itself; ‹ Menu goes back to the list)
  function openMapTimeline(item) {
    const m = COUNTRY_MAPS[item.subjects[0]] || Object.values(COUNTRY_MAPS).find(x => x.data === item.map);
    if (!m) return;
    closeSetup(); closeInset();
    startGame("explore", isCountryMap(item.map) ? DATASETS[item.map].region || m.region : m.region, "flat", item.map, { list: true });
  }
  // the list: the stories by what they're about, then the timelines by country (the menu: openLearn, "stories")
  const STORY_GROUPS = [["world", "Stories of the world"], ["empire", "Stories of empires"], ["country", "Stories of countries"], ["war", "Stories of wars"],
    ["map", "Timelines on a country's own map"]];
  let storyTop = 0; // (how far down the list was: ‹ Menu comes back to the same place)
  async function fillStories() {
    const items = await GG.Timelines.index(), yr = GG.Timelines.fmtYear;
    const key = i => (i.kind === "story" ? i.title.replace(/^The /, "") : (geoWorld.byIso[i.subjects[0]] || {}).name || i.title);
    const row = i => `<button type="button" class="mrow" data-id="${esc(i.id)}"><span><b>${esc(i.title)}</b><small>${i.kind === "story" ? `${i.stops} moments on the world map`
      : `${yr(i.min)}–${i.max >= 2023 && i.kind === "land" ? "today" : yr(i.max)}`}</small></span><i>›</i></button>`;
    $("storyList").innerHTML = STORY_GROUPS.map(([g, title]) => {
      const list = items.filter(i => (i.kind === "story" ? i.group : "map") === g).sort((a, b) => key(a).localeCompare(key(b), "en"));
      return list.length ? `<div class="sectionlabel">${title}</div><div class="mlist">${list.map(row).join("")}</div>` : "";
    }).join("") || '<p class="mlead">The list didn\'t load: connect to the internet and try again.</p>';
  }
  $("storyOpen").onclick = () => openLearn("stories");
  $("storyList").addEventListener("click", async e => {
    const b = e.target.closest("button[data-id]"); if (!b) return;
    const item = (await GG.Timelines.index()).find(i => i.id === b.dataset.id); if (!item) return;
    storyTop = document.querySelector("#setup .mcol").scrollTop;
    if (item.kind === "story") playStory(item, false); else openMapTimeline(item);
  });
  // back to the list from a story or a timeline opened in it: at the same place
  async function backToStories() { openLearn("stories"); await fillStories(); document.querySelector("#setup .mcol").scrollTop = storyTop; }
  $("worldBtn").onclick = () => {
    // (counties go back to the UK & Ireland countries view, unless Ireland was opened straight from the world map)
    const irlFromWorld = /-ire$/.test(S.region) && !viewBefore.ukn;
    const back = (S.data === "uk" || S.data === "ukc") && !irlFromWorld ? "ukn" : "world", v = viewBefore[back];
    const view = back === "world" ? (v ? v.mode : prefs.worldView || "globe") : "flat";
    Promise.resolve(startGame("explore", back, view, back)).then(() => {
      if (!v || S.data !== back) return;
      main.setTransform(v.t, false);
      const c = v.iso && geo.byIso[v.iso];
      if (c) { state[c.iso] = "flash"; flashName(c); showLearnCard(c); showFocus(c); }
      redraw();
    });
  };
  $("lcClose").onclick = () => { hideLearnCard(); if (GG.TimeMachine) GG.TimeMachine.clearSel(); Object.keys(state).forEach(k => delete state[k]); redraw(); };
  // ---------- credits: each shows for five seconds the first time its map opens, then folds away to the ⓘ ----------
  // (the user, 2026-12-24: it was in the way. OpenStreetMap's guidelines ask for just this: a credit may go after five
  // seconds, or when it's dismissed, if an ⓘ still leads to it. credits.html, linked from Help, has them all.)
  const CREDIT_MS = 5000, creditSeen = new Set();
  let creditLeft = 0, creditTimer = 0;
  const credits = ["resCredit", "mapCredit", "tmCredit"].map($);
  function foldCredit(state) { // "off", "first" (its first five seconds) or "open" (asked for: until it's tapped, or another map)
    clearInterval(creditTimer); creditTimer = 0;
    const w = $("mapwrap"); w.classList.toggle("creditoff", state === "off"); w.classList.toggle("creditopen", state === "open");
    $("creditBtn").setAttribute("aria-expanded", state !== "off");
    if (GG.Timelines.story.on) main.requestDraw(); // (a story's names keep clear of it: js/timelines.js, draw)
  }
  let creditKey = "";
  function creditChanged() {
    const key = credits.filter(c => !c.hidden).map(c => c.textContent).join("|");
    if (key === creditKey) return;
    creditKey = key;
    if (!key || creditSeen.has(key)) { foldCredit("off"); return; }
    foldCredit("first"); creditLeft = CREDIT_MS;
    creditTimer = setInterval(() => { // (only the time it can be seen counts: not under the splash or the menu)
      if (GG.splashShowing || document.hidden || !$("setup").hidden) return;
      if ((creditLeft -= 250) <= 0) { creditSeen.add(key); foldCredit("off"); }
    }, 250);
  }
  const creditWatch = new MutationObserver(creditChanged);
  credits.forEach(c => {
    creditWatch.observe(c, { attributes: true, attributeFilter: ["hidden"], childList: true });
    c.onclick = e => { if (e.target.closest("a")) return; creditSeen.add(creditKey); foldCredit("off"); };
  });
  $("creditBtn").onclick = () => { creditSeen.add(creditKey); foldCredit($("mapwrap").classList.contains("creditoff") ? "open" : "off"); };
  foldCredit("off");
  // ---------- Reservations layer (country Learning maps only; too heavy for the world globe) ----------
  // US: reservations and Oklahoma tribal areas (US Census). Canada: First Nations reserves, and Indigenous settlement
  // and owned lands (Natural Resources Canada). One file per country, loaded the first time it's needed.
  const RES = {
    us: { file: "data/tribal-us.json", label: "Reservations", credit: "Reservations: US Census Bureau." },
    ca: { file: "data/tribal-ca.json", label: "Reserves",
      credit: "Reserves: Natural Resources Canada. Contains information licensed under the Open Government Licence – Canada." },
    // Australia: native title determinations (where native title exists) and Indigenous Protected Areas
    // Mexico: municipalities shaded by the share who speak an Indigenous language
    mx: { file: "data/tribal-mx.json", label: "Indigenous languages",
      credit: "Indigenous languages: INEGI, 2020 census. Municipal boundaries: geoBoundaries (CC BY 4.0)." },
    // Brazil: FUNAI's Indigenous territories
    br: { file: "data/tribal-br.json", label: "Indigenous lands", credit: "Indigenous territories: FUNAI (Fundação Nacional dos Povos Indígenas)." },
    au: { file: "data/tribal-au.json", label: "Aboriginal land",
      credit: "Native title: National Native Title Tribunal (CC BY 4.0). Indigenous Protected Areas: DCCEEW (CC BY 4.0)." },
  };
  // the layer's name inside a sentence ("Loading reservations…"; Aboriginal keeps its capital)
  const resWord = d => (d === "au" || d === "mx" || d === "br" ? RES[d].label : RES[d].label.toLowerCase());
  const tribal = {}, tribalLoading = {};
  let resAfterSplash = false, resOn = !!prefs.reserves;
  function showReserves() {
    const d = S.data, learning = S.mode === "explore" && !!RES[d];
    // not loaded under the splash (preparing them made the splash jumpy)
    if (learning && resOn && !tribal[d] && GG.splashShowing) resAfterSplash = true;
    else if (learning && resOn && !tribal[d] && !tribalLoading[d]) {
      tribalLoading[d] = true; toast(`Loading ${resWord(d)}…`);
      fetch(RES[d].file).then(r => r.json()).then(g => { tribal[d] = GG.fixWinding(GG.unpack(g)); toast(null); showReserves(); })
        .catch(() => { toast(`Couldn't load the ${resWord(d)}.`, 2000); resOn = false; showReserves(); })
        .finally(() => { tribalLoading[d] = false; });
    }
    $("resBtn").hidden = !learning;
    if (learning) { $("resBtn").textContent = RES[d].label; $("resCredit").textContent = RES[d].credit; }
    const on = learning && resOn && tribal[d];
    $("resBtn").classList.toggle("on", learning && resOn); $("resBtn").setAttribute("aria-pressed", learning && resOn);
    $("resCredit").hidden = !on;
    main.setReserves(on ? tribal[d] : null);
  }
  $("resBtn").onclick = () => { resOn = !resOn; savePrefs({ reserves: resOn }); showReserves(); };
  const RES_KIND = { Reservation: "Reservation, United States", "Oklahoma tribal area": "Oklahoma tribal statistical area, United States",
    Reserve: "Indigenous reserve or settlement land, Canada",
    NT: "Native title over the whole area", NTP: "Native title in parts of this area", IPA: "Indigenous Protected Area" };


  // ---------- timelines (js/timelines.js): the bar under a country's own Learning map ----------
  // (the US statehood timeline, Australia's, Brazil's and Russia's moved to data/timelines/ on 2026-12-19)

  // ---------- stats page ----------
  const MODE_NAMES = { find: "Find countries", name: "Name countries", findcap: "Find by capital", namecap: "Name capitals",
    findflag: "Find by flag", nameflag: "Name the flags" };
  const modeName = (m, region) => { const d = DATASETS[dataOfRegion(region)];
    return MODE_NAMES[m].replace("countries", d.nouns).replace("capitals", d.caps || "capitals").replace("capital", d.cap || "capital")
      .replace("flags", d.emblems || "flags").replace("flag", d.emblem || "flag"); };
  let statsSkill = "country", statsData = "world";
  const fmtTime = s => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`;
  function openStats() { statsData = S.data === "ukn" || S.data === "uk" ? "ukc" : S.data; renderStats(); $("stats").hidden = false; } // (UK games are ceremonial)
  function closeStats() { $("stats").hidden = true; resetStatsReset(); }
  function renderStats() {
    const skill = statsSkill, St = GG.Stats, ds = DATASETS[statsData], sub = isCountryMap(statsData);
    document.querySelectorAll("#statsSkill button").forEach(b => b.classList.toggle("on", b.dataset.v === skill));
    document.querySelectorAll("#statsData button").forEach(b => b.classList.toggle("on", b.dataset.v === statsData));
    $("statsSkill").querySelector('[data-v="country"]').textContent = ({ us: "States", ca: "Provinces", in: "States", cn: "Provinces", ru: "Oblasts", au: "States", mx: "States", br: "States", de: "States", jp: "Prefectures", fr: "Regions", it: "Regions", es: "Communities", esp: "Provinces", ng: "States", ar: "Provinces", uk: "Counties", ukc: "Counties" })[statsData] || (NEW_MAPS[statsData] || {}).Nouns || "Countries";
    $("statsSkill").querySelector('[data-v="capital"]').textContent = ds.caps ? "County towns" : "Capitals";
    // no flags (India): no Flags tab
    $("statsSkill").querySelector('[data-v="flag"]').hidden = !!ds.noFlags;
    $("statsSkill").querySelector('[data-v="flag"]').textContent = ds.emblems ? ds.emblems[0].toUpperCase() + ds.emblems.slice(1) : "Flags";
    $("statsSkill").querySelector('[data-v="capital"]').hidden = !!ds.noCaps;
    if (ds.noFlags && statsSkill === "flag") { statsSkill = "country"; renderStats(); return; }
    if (ds.noCaps && statsSkill === "capital") { statsSkill = "country"; renderStats(); return; }
    if (sub && !geoFor(statsData)) { ds.load().then(renderStats).catch(() => {}); return; }
    const g = geoFor(statsData);
    // games of this map: a country map's own region, or any world region
    const ofThis = rg => dataOfRegion(rg) === statsData;
    const acc = c => { const e = St.entry(skill, c.iso); return e && e.a ? e.c / e.a : null; };
    const known = c => { const a = acc(c); return a !== null && a >= 0.75; };
    // regions
    const rows = Object.entries(REGIONS).filter(([key]) => dataOfRegion(key) === statsData).map(([key, r]) => {
      const cs = key === "world" ? g.countries : g.countries.filter(r.test);
      const k = cs.filter(known).length, seen = cs.filter(c => acc(c) !== null).length, pct = Math.round(100 * k / cs.length);
      return `<div class="srow"><div class="sname">${r.name}</div><div class="sbar"><i style="width:${pct}%"></i></div>` +
        `<div class="snum">${k}/${cs.length}</div><div class="ssub">${seen} seen</div></div>`;
    }).join("");
    $("statsRegions").innerHTML = rows;
    // weakest
    const weak = g.countries.filter(c => acc(c) !== null && acc(c) < 1)
      .sort((a, b) => acc(a) - acc(b) || St.entry(skill, b.iso).a - St.entry(skill, a.iso).a).slice(0, 15);
    $("statsWeak").innerHTML = weak.length ? weak.map(c => {
      const e = St.entry(skill, c.iso);
      const what = skill === "capital" ? `${c.name} <small>${c.capitals[0]}</small>` : c.name;
      return `<li><span>${what}</span><span class="snum">${e.c} of ${e.a} right</span></li>`;
    }).join("") : `<li class="empty">Nothing yet. Play a ${skill === "capital" ? "capitals" : skill === "flag" ? "flags" : ds.nouns} game and your weakest ones will show here.</li>`;
    // bests (for this skill's games)
    const modes = skill === "capital" ? ["findcap", "namecap"] : skill === "flag" ? ["findflag", "nameflag"] : ["find", "name"];
    const bests = Object.entries(St.bests()).filter(([k]) => modes.includes(k.split("|")[0]) && ofThis(k.split("|")[1]))
      .map(([k, v]) => { const [m, rg] = k.split("|"); return `<li><span>${modeName(m, rg)} · ${REGIONS[rg] ? REGIONS[rg].name : rg}</span><span class="snum">${v.pct}% · ${fmtTime(v.secs)}</span></li>`; });
    $("statsBests").innerHTML = bests.length ? bests.join("") : `<li class="empty">No games finished yet.</li>`;
    // recent games
    const games = St.games().filter(gm => modes.includes(gm.mode) && ofThis(gm.region)).slice(0, 8);
    $("statsGames").innerHTML = games.length ? games.map(g => { // (g here is one game)
      const d = new Date(g.date), day = d.toLocaleDateString(undefined, { day: "numeric", month: "short" });
      return `<li><span>${modeName(g.mode, g.region)} · ${REGIONS[g.region] ? REGIONS[g.region].name : g.region}${g.weak ? " <small>knowledge gaps</small>" : ""}${g.gaveUp ? " <small>gave up</small>" : ""}</span>` +
        `<span class="snum">${g.score}/${g.total} · ${day}</span></li>`;
    }).join("") : `<li class="empty">No games yet.</li>`;
  }
  $("statsBtn").onclick = openStats;
  $("statsClose").onclick = closeStats;
  $("stats").addEventListener("click", e => { if (e.target === $("stats")) closeStats(); });
  $("statsSkill").addEventListener("click", e => { const b = e.target.closest("button"); if (b) { statsSkill = b.dataset.v; renderStats(); } });
  $("statsData").addEventListener("click", e => { const b = e.target.closest("button"); if (b) { statsData = b.dataset.v; renderStats(); } });
  let statsResetTimer;
  function resetStatsReset() { clearTimeout(statsResetTimer); $("statsReset").textContent = "Reset all stats"; $("statsReset").classList.remove("confirm"); }
  $("statsReset").onclick = () => {
    const b = $("statsReset");
    if (!b.classList.contains("confirm")) {
      b.classList.add("confirm"); b.textContent = "Tap again to delete all stats";
      statsResetTimer = setTimeout(resetStatsReset, 3000); return;
    }
    GG.Stats.reset(); resetStatsReset(); renderStats();
  };

  // ---------- game 6: Name the flags (a grid of flags, no map) ----------
  // Type the country under each flag; it goes green as soon as the name is right and the cursor moves on to
  // the next unanswered flag. Answer in any order. Same forgiving matching as the other naming games.
  function buildFlagGrid() {
    const grid = $("flagGrid");
    grid.innerHTML = "";
    order.forEach(c => {
      const card = document.createElement("div");
      card.className = "fcard"; card.dataset.iso = c.iso;
      card.innerHTML = `<img src="${flagSrc(c)}" alt="A flag" loading="lazy"><input type="text" autocomplete="off" autocorrect="off" ` +
        `autocapitalize="off" spellcheck="false" enterkeyhint="next" aria-label="${phWord()} with this ${emblem()}" placeholder="${(prefs.perRow || 4) >= 6 ? "…" : phWord()}">`;
      grid.appendChild(card);
    });
    $("flagPanel").hidden = false;
    $("flagPanel").scrollTop = 0;
  }
  $("flagGrid").addEventListener("click", e => {
    const img = e.target.closest(".fcard img"); if (!img) return;
    const input = img.closest(".fcard").querySelector("input");
    if (input) input.focus();
  });
  // flags per row (3-7), remembered between visits
  function setPerRow(n) {
    $("flagGrid").style.setProperty("--per-row", n);
    $("flagGrid").classList.toggle("dense", n >= 6);
    $("flagGrid").querySelectorAll("input").forEach(i => { i.placeholder = n >= 6 ? "…" : phWord(); });
    $("segPerRow").querySelectorAll("button").forEach(b => b.classList.toggle("on", +b.dataset.v === n));
  }
  setPerRow(prefs.perRow || 4);
  $("segPerRow").addEventListener("click", e => {
    const b = e.target.closest("button"); if (!b) return;
    setPerRow(+b.dataset.v); savePrefs({ perRow: +b.dataset.v });
  });
  function hideFlagGrid() { $("flagPanel").hidden = true; $("flagGrid").innerHTML = ""; }
  $("flagGrid").addEventListener("input", e => {
    const input = e.target, card = input.closest(".fcard"); if (!card || finished) return;
    const c = geo.byIso[card.dataset.iso], typed = input.value, match = GG.nameMatches(c, typed, "names");
    if (!match) return; // no reaction until it's right
    if (!match.exact) toast(`You typed \u201c${typed.trim()}\u201d \u2014 it's spelled \u201c${match.name}\u201d`, 4000);
    state[c.iso] = "good"; nGood++;
    order = order.filter(x => x !== c);
    card.classList.add("good");
    input.replaceWith(Object.assign(document.createElement("div"), { className: "fname", textContent: c.name }));
    if (!order.length) { finish(); return; }
    // move on to the next unanswered flag after this one (wrapping round)
    const cards = [...$("flagGrid").children], i = cards.indexOf(card);
    const nextCard = cards.slice(i + 1).concat(cards.slice(0, i)).find(k => !k.classList.contains("good"));
    const nextInput = nextCard && nextCard.querySelector("input");
    if (nextInput) { nextInput.focus({ preventScroll: true }); nextCard.scrollIntoView({ block: "nearest", behavior: "smooth" }); }
    show();
  });
  function revealFlagGrid() { // after giving up: missed names in red
    [...$("flagGrid").children].forEach(card => {
      if (card.classList.contains("good")) return;
      card.classList.add("bad");
      const input = card.querySelector("input");
      if (input) input.replaceWith(Object.assign(document.createElement("div"), { className: "fname", textContent: geo.byIso[card.dataset.iso].name }));
    });
  }

  // ---------- end of a game: results pop-up ----------
  let bestInfo = null; // GG.Stats.game's answer: { newBest, blocked, best }
  function finish() {
    finished = true; endTime = pausedAt || Date.now();
    if (S.mode === "nameflag") { revealFlagGrid(); document.activeElement && document.activeElement.blur(); }
    // naming games: record every country in the region once, named or not
    if (isName()) regionCountries().forEach(c => GG.Stats.answer(S.mode, c.iso, state[c.iso] === "good"));
    bestInfo = GG.Stats.game(S.mode, S.region, nGood, total, Math.round((endTime - startTime) / 1000), gaveUp, S.weak && isFind(), hints);
    tickClock();
    show();
    openResults();
  }
  function openResults() {
    const secs = Math.round((endTime - startTime) / 1000), pct = Math.round(100 * nGood / Math.max(1, total));
    const named = isName();
    $("resultsEyebrow").textContent = gameTitle() + " · " + placeName();
    $("resultsTitle").textContent = gaveUp === "time" ? "Time's up!" : gaveUp ? "Game over" : pct === 100 ? "Perfect!" : "Finished!";
    $("resultsScore").textContent = `${nGood} / ${total}`;
    $("resultsWhat").textContent = named ? (flags() ? `${emblems()} named` : caps() ? `${capWord(2)} named` : `${nouns()} named`) : "right first time";
    const missed = total - nGood;
    $("resultsDetail").textContent = `${pct}% · ${missed} ${named ? "not named" : "missed"} · ${fmtClock(secs)}`;
    $("resultsHints").hidden = !hintable();
    $("resultsHints").textContent = hints ? `💡 ${hints} hint${hints === 1 ? "" : "s"} used` : "No hints used";
    // the personal best: new (no hints), not counted (hints used), or the one to beat; none for knowledge gaps games
    const b = bestInfo || {}, best = b.best, weak = S.weak && isFind();
    const pb = best ? `Personal best: ${best.score !== undefined ? `${best.score} / ${best.total}` : best.pct + "%"} · ${fmtClock(best.secs)}` : "";
    $("resultsBest").hidden = !b.newBest;
    $("resultsNoBest").hidden = !b.blocked;
    $("resultsPB").hidden = !pb || !!b.newBest || weak;
    $("resultsPB").textContent = pb;
    apResultsList();
    $("results").hidden = false;
  }
  // the airport games: every airport in the game, right or wrong, with its city; a row shows it on the map
  function apResultsList() {
    const box = $("resultsList");
    box.hidden = !isAirports();
    if (!isAirports()) { box.innerHTML = ""; return; }
    const items = regionCountries().filter(c => c.dot);
    const rank = c => (apAnswers.has(c.code) ? (apAnswers.get(c.code).ok ? 2 : 0) : 1); // wrong first, then not answered, then right
    items.sort((a, b) => rank(a) - rank(b) || a.code.localeCompare(b.code));
    box.innerHTML = `<p class="rlhead">Your answers <small>(tap one to see it on the map)</small></p>` + items.map(c => {
      const a = apAnswers.get(c.code), cls = a ? (a.ok ? "ok" : "no") : "skip";
      const mark = a ? (a.ok ? "✓" : "✗") : "–";
      const given = a && !a.ok && a.given ? `<span class="rlgiven">you: ${esc(a.given)}</span>` : !a ? `<span class="rlgiven">not answered</span>` : "";
      return `<button type="button" class="rlrow ${cls}" data-code="${esc(c.code)}"><b>${mark} ${esc(c.code)}</b><span>${esc(c.info.full)}<small>${esc(apWhere(c))}</small></span>${given}</button>`;
    }).join("");
    box.querySelectorAll(".rlrow").forEach(b => b.onclick = () => {
      const c = items.find(x => x.code === b.dataset.code);
      closeResults();
      reviewSel = c; flashName(c);
      main.lookAt(c.anchor[0], c.anchor[1], 12);
      redraw();
    });
  }
  function closeResults() { $("results").hidden = true; }
  $("reviewBtn").onclick = () => { closeResults(); toast(`Tap any ${noun()} to see its answer.`, 2500); };
  $("reviewBar").onclick = () => { $("reviewBar").hidden = true; openSetup(); };
  $("replayBtn").onclick = () => { closeResults(); newGame(); };
  $("listBtn").onclick = () => { closeResults(); openSetup(); };
  $("prev").onclick = () => step(-1);
  $("fwd").onclick = () => step(1);
  // + and − (bottom right): zoom about the middle (no animation with reduced motion)
  const zoomBy = f => {
    if (!main || main.locked) return;
    const still = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
    (still ? main.sel : main.sel.transition().duration(220)).call(main.zoom.scaleBy, f);
  };
  $("zoomIn").onclick = () => zoomBy(1.6);
  $("zoomOut").onclick = () => zoomBy(1 / 1.6);

  // ---------- map controls ----------
  function setViewButton() {
    $("viewBtn").textContent = main.mode === "globe" ? "Flat map" : "Globe";
    $("mapwrap").classList.toggle("flatmap", main.mode === "flat"); // (Hint sits above the flat map's scale bar: css)
  }
  $("viewBtn").onclick = () => {
    main.setMode(main.mode === "globe" ? "flat" : "globe"); setViewButton();
    if (S.region === "world") savePrefs({ worldView: main.mode });
  };
  function setBorders(on) {
    main.borders = on;
    $("bordersBtn").classList.toggle("on", on); $("bordersBtn").setAttribute("aria-pressed", on);
    if (inset) inset.borders = on;
    redraw();
  }
  function setTerrainOn(on) {
    main.setTerrain(on); if (inset) inset.setTerrain(on);
    $("terrainBtn").classList.toggle("on", on); $("terrainBtn").setAttribute("aria-pressed", on);
  }
  // (in Earth mode the chip switches Earth mode's own country borders, remembered apart: js/earth.js)
  $("bordersBtn").onclick = () => {
    if (S.mode === "earth") { GG.Earth.setCountries(!main.borders); return; }
    setBorders(!main.borders); savePrefs({ borders: main.borders });
  };
  $("terrainBtn").onclick = () => { setTerrainOn(!main.terrain); savePrefs({ terrain: !!main.terrain }); };
  function setMag(on) {
    S.magnify = on;
    $("magBtn").classList.toggle("on", on); $("magBtn").setAttribute("aria-pressed", on);
    toast(on ? "Tap where you want to magnify." : null);
  }
  $("magBtn").onclick = () => setMag(!S.magnify);
  function goTo(key, animate = true) {
    if (key !== "world" && REGIONS[key].fit && fitParts(REGIONS[key].test, animate)) return;
    if (key === "world" || !REGIONS[key].view) { main.world(animate); return; }
    const [lon, lat, span] = REGIONS[key].view[main.mode];
    main.lookAt(lon, lat, span, animate);
  }
  // zoom to the parts that pass `test` (a map's own region, e.g. Turkey's Aegean), with a margin round them
  function fitParts(test, animate) {
    const bs = geo.countries.filter(c => c.bounds && test(c)).map(c => c.bounds);
    if (!bs.length) return false;
    const w = Math.min(...bs.map(b => b[0][0])), s = Math.min(...bs.map(b => b[0][1]));
    const e = Math.max(...bs.map(b => b[1][0])), n = Math.max(...bs.map(b => b[1][1]));
    const px = (e - w) * 0.08, py = (n - s) * 0.08;
    main.fitBox([[w - px, s - py], [e + px, n + py]], animate);
    return true;
  }
  const WORLD_JUMPS = $("jumps").innerHTML; // the continent buttons (the UK Learning map swaps in its own)
  $("jumps").addEventListener("click", e => {
    const b = e.target.closest("button"); if (b) goTo(b.dataset.v);
  });

  let toastTimer;
  function toast(text, ms) {
    const el = $("toast"); clearTimeout(toastTimer);
    if (!text) { el.hidden = true; return; }
    askMenu(false); // (they share a place)
    el.textContent = text; el.hidden = false;
    if (ms) toastTimer = setTimeout(() => (el.hidden = true), ms);
  }

  // ---------- magnifier inset ----------
  // The magnifier's map is built once and reused: building a new one each time left the old ones listening to
  // the same taps, so one tap could be answered twice (right, then "wrong" for the next question).
  let insetView = null;
  function openInset(ll, span) {
    $("inset").hidden = false;
    if (!insetView) {
      insetView = new GG.MapView($("insetMap"), { geo, mode: "flat", flatStyle: main.styleKey, getState,
        onTap: (c, v) => { if (inset) tap(c, v); }, isTarget: c => c === target, isActive: inRegion, isOpen, showCapital, borders: main.borders });
    } else {
      insetView.resize();
    }
    inset = insetView;
    inset.borders = main.borders;
    inset.setTerrain(!!main.terrain);
    inset.lookAt(ll[0], ll[1], span, false);
    inset.requestDraw();
  }
  function closeInset() { $("inset").hidden = true; inset = null; }
  $("insetClose").onclick = closeInset;
  $("inset").addEventListener("click", e => { if (e.target === $("inset")) closeInset(); });
  function onPoint(view, x, y) {
    if (isAirports() && S.mode === "find" && !S.apDots && target && !finished && view === main) {
      const ll = main.lonLatAt(x, y); if (!ll) return true;
      const d = d3.geoDistance(ll, target.anchor) * 6371;
      if (d <= AP_NEAR) { tap(target, view); return true; }
      GG.Stats.answer(S.mode, target.iso, false);
      state[target.iso] = "bad"; nBad++;
      apAnswers.set(target.code, { ok: false, given: `${Math.round(d).toLocaleString("en-GB")} km away` });
      toast(`Missed: ${target.code} is ${target.info.full}, ${Math.round(d).toLocaleString("en-GB")} km away`, 2600);
      next(); return true;
    }
    if (S.mode === "hist" && view === main && GG.History) return GG.History.onPoint(view, x, y);
    if (view === main && GG.TimeMachine && GG.TimeMachine.active()) return GG.TimeMachine.onPoint(view, x, y); // (the time machine: a state's card)
    // a land timeline (Russia's): a tap shows when that land was held, and from whom
    if (view === main && main.history) {
      const f = main.historyAt(x, y);
      // (the country's own land, on a timeline that shows its parts forming: the part's own card, with its state then)
      if (f && !(f.properties.base && TLB.partsOn())) { TLB.historyCard(f); return true; }
    }
    // land that wasn't the country's yet, or not yet a state, in the year a timeline shows: what it was then
    if (view === main && TLB.on && TLB.groundCard(main.lonLatAt(x, y))) return true;
    if (!S.magnify || view !== main) return false;
    const ll = main.lonLatAt(x, y);
    setMag(false);
    if (ll) openInset(ll, Math.min(main.w, main.h) * 0.9 / main.pxPerDeg() / 6);
    return true;
  }

  // ---------- the menu (UX_PORT.md): its own page. Play: Where?, then Choose a game. Learn and its pages, More games, Settings,
  // Help. Nothing is chosen when it opens: Next and Start stay greyed until you choose (the user, 2026-12-21) ----------
  const pick = { mode: null, region: null, view: "globe", learnView: "globe", weak: false, timer: false, paceFind: 5, paceName: 10, data: "world", tab: "world", country: null, learnTab: "world", learnCountry: null };
  const isNameMode = m => m === "name" || m === "namecap" || m === "nameflag";
  function segSelect(el, v) { el.querySelectorAll("button").forEach(b => b.classList.toggle("on", b.dataset.v === v)); }
  let menuPage = "main", shownPage = "", optFrom = "main", section = "game";
  // Learn's pages (the user, 2026-12-22: Play has a score, Learn doesn't); learnPage is the one open (menuPage "learn")
  const LEARN = { countries: "Countries today", history: "History", earth: "The Earth", stories: "Timelines and stories" }; // (stories: from History)
  let learnPage = "countries";
  const onLearn = p => menuPage === "learn" && learnPage === p;
  function openLearn(p) {
    section = "learn"; menuPage = "learn"; learnPage = p;
    GG.TimeMachine.page(p === "history"); // (its page: all empires, just one, or several)
    if (p === "stories") fillStories();
    renderMenu();
  }
  // the country maps you opened last (newest first, 3 at most), each with the set and region you played: the "Recent" group
  // at the top of the One country lists (the user, 2026-12-21: nothing stays chosen in the menu)
  const RECENT_MAX = 3;
  const recentList = () => (Array.isArray(prefs.recent) ? prefs.recent : []).filter(r => r && COUNTRY_MAPS[r.iso] && DATASETS[r.data]);
  function noteRecent(data, region) {
    if (!isCountryMap(data)) return;
    const md = data === "ukc" || data === "ukn" ? "uk" : data, fam = SETS[data] || [data]; // (fam: a country's two sets)
    const iso = /-ire$/.test(region) ? "IRL" : Object.keys(COUNTRY_MAPS).find(k => COUNTRY_MAPS[k].data === md || fam.includes(COUNTRY_MAPS[k].data));
    if (!iso) return;
    const r = { iso, data: data === "ukn" ? "ukc" : data, region: data === "ukn" ? "ukc" : region };
    savePrefs({ recent: [r].concat(recentList().filter(x => x.iso !== iso)).slice(0, RECENT_MAX) });
  }
  const openConts = new Set(); // the country list's open continents (all closed when the app starts)
  const fold = s => s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase();
  const capFirst = s => (s ? s[0].toUpperCase() + s.slice(1) : "");
  // a map's own words: "country", "county town", "coat of arms"...
  const wordsOf = d => { const ds = DATASETS[d] || {}; return { noun: ds.noun, nouns: ds.nouns, Nouns: ds.Nouns || capFirst(ds.nouns),
    cap: ds.cap || "capital", caps: ds.caps || "capitals", emblem: emblem(d), emblems: emblems(d) }; };
  const gameName = (m, w) => ({ find: `Find the ${w.noun}`, findcap: `Find by ${w.cap}`, findflag: `Find by ${w.emblem}`,
    name: `Name the ${w.nouns}`, namecap: `Name the ${w.caps}`, nameflag: `Name the ${w.emblems}` })[m] || "";
  const gameLine = (m, w) => ({ find: `A ${w.noun}'s name comes up: tap it on the map.`, findcap: `A ${w.cap} comes up: tap its ${w.noun}.`,
    findflag: `A ${w.emblem} comes up: tap its ${w.noun}.`, name: `Tap any ${w.noun} and type its name, until they're all named.`,
    namecap: `Tap any ${w.noun} and type its ${w.cap}.`, nameflag: `Type the ${w.noun} under each ${w.emblem}.` })[m] || "";
  // the game tiles' outline icons
  const ICO = '<svg class="gico" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">';
  const GLYPH = {
    place: ICO + '<path d="M12 21s-6.5-6.1-6.5-11.2a6.5 6.5 0 0 1 13 0C18.5 14.9 12 21 12 21z"/><circle cx="12" cy="9.8" r="2.3"/></svg>',
    capital: ICO + '<path d="m12 3.5 2.5 5.2 5.7.8-4.1 4 1 5.7-5.1-2.7-5.1 2.7 1-5.7-4.1-4 5.7-.8z"/></svg>',
    flag: ICO + '<path d="M5 21V4"/><path d="M5 4.5c4-2 6 2 10 0 1.5-.7 3-1 4-.8v9c-1-.2-2.5.1-4 .8-4 2-6-2-10 0"/></svg>',
  };
  // Where: the world and the continents, each with its shape (no Caribbean here: the user, 2026-12-21; it stays on the
  // map's jump bar)
  const TILE_REGIONS = ["world", "europe", "asia", "africa", "namerica", "samerica", "oceania"];
  const silCache = {};
  function tileSil(key) {
    if (silCache[key]) return silCache[key];
    const wide = key === "world", w = wide ? 200 : 120, h = 76, r = REGIONS[key];
    const P = (d3.geoPatterson || d3.geoEquirectangular)();
    if (key === "oceania") P.rotate([-160, 0]);
    const inR = f => wide || r.test(f.c);
    if (wide) P.fitExtent([[3, 3], [w - 3, h - 3]], { type: "Sphere" });
    else { const [[w0, s0], [e0, n0]] = r.crop; P.fitExtent([[3, 3], [w - 3, h - 3]], { type: "MultiPoint", coordinates: [[w0, s0], [e0, n0], [w0, n0], [e0, s0]] }); }
    const path = d3.geoPath(P), fs = geoWorld.f110.filter(f => f.c);
    return (silCache[key] = `<svg class="sil" viewBox="0 0 ${w} ${h}" aria-hidden="true"><path class="out" d="${wide ? "" : fs.filter(f => !inR(f)).map(f => path(f) || "").join("")}"/>` +
      `<path class="in" d="${fs.filter(inR).map(f => path(f) || "").join("")}"/></svg>`);
  }
  function buildRegionButtons() {
    $("regions").innerHTML = TILE_REGIONS.map(k => `<button type="button" class="rtile${k === "world" ? " wide" : ""}" data-v="${k}">${tileSil(k)}<b>${k === "world" ? "The whole world" : REGIONS[k].name}</b></button>`).join("");
  }
  // One country: a search box and the continents (they fold); a row per country map: its flag, name and how many parts
  const CONTS = ["Europe", "Asia", "Africa", "North America", "South America", "Oceania"];
  const byName = ([, a], [, b]) => a.name.localeCompare(b.name, "en");
  const mapsIn = ct => Object.entries(COUNTRY_MAPS).filter(([, m]) => !m.soon && (Array.isArray(m.cont) ? m.cont.includes(ct) : m.cont === ct)).sort(byName);
  const flagImg = iso => { const c = geoWorld.byIso[iso]; return c ? `<img class="cflag" src="${flagSrc(c)}" alt="" loading="lazy">` : ""; };
  function countryRow([iso, m]) {
    const ds = DATASETS[m.data] || {};
    return `<button type="button" class="crow" data-v="${iso}">${flagImg(iso)}<span class="rtx"><b>${esc(m.name)}</b><small>${ds.count ? `${ds.count} ${ds.nouns}` : ""}</small></span><i>›</i></button>`;
  }
  function buildCountryList(box, q) {
    q = fold((q || "").trim());
    if (q) {
      const hits = Object.entries(COUNTRY_MAPS).filter(([, m]) => !m.soon && fold(m.name).includes(q)).sort(byName).slice(0, 30);
      box.innerHTML = hits.length ? hits.map(countryRow).join("") : `<p class="cnone">No country map matches that</p>`;
      return;
    }
    const rec = recentList();
    box.innerHTML = (rec.length ? `<div class="cgrp crecent"><div class="clabel">Recent</div>${rec.map((r, i) => countryRow([r.iso, COUNTRY_MAPS[r.iso]]).replace('class="crow"', `class="crow" data-recent="${i}"`)).join("")}</div>` : "") + CONTS.map(ct => {
      const ms = mapsIn(ct), open = openConts.has(ct);
      return `<div class="cgrp"><button type="button" class="chead${open ? " open" : ""}" data-cont="${ct}" aria-expanded="${open}"><b>${ct}</b><small>${ms.length}</small><i>›</i></button>${open ? ms.map(countryRow).join("") : ""}</div>`;
    }).join("");
  }
  function onListClick(e, learn) {
    const box = e.currentTarget, h = e.target.closest(".chead");
    if (h) { const ct = h.dataset.cont; if (openConts.has(ct)) openConts.delete(ct); else openConts.add(ct); buildCountryList(box, ""); return; }
    const b = e.target.closest(".crow"); if (!b) return;
    const iso = b.dataset.v, m = COUNTRY_MAPS[iso], rec = b.dataset.recent != null && recentList()[+b.dataset.recent];
    // Learn: that country is chosen (Discover opens its map)
    if (learn) { pick.learnCountry = iso; $("learnSearch").value = ""; renderMenu(); return; }
    // (a Recent one: the set and region you played last)
    pick.country = iso; pick.data = rec && rec.iso === iso ? rec.data : m.data; pick.region = rec && rec.iso === iso ? rec.region : m.region; pick.mode = null;
    $("countrySearch").value = "";
    renderMenu();
  }
  $("countryList").addEventListener("click", e => onListClick(e, false));
  $("learnList").addEventListener("click", e => onListClick(e, true));
  $("countrySearch").addEventListener("input", () => buildCountryList($("countryList"), $("countrySearch").value));
  $("learnSearch").addEventListener("input", () => buildCountryList($("learnList"), $("learnSearch").value));
  $("countryChip").addEventListener("click", e => { if (e.target.closest(".cx")) { pick.country = null; pick.region = null; pick.data = "world"; pick.mode = null; renderMenu(); } });
  $("learnChip").addEventListener("click", e => { if (e.target.closest(".cx")) { pick.learnCountry = null; renderMenu(); } });
  $("segLearnData").addEventListener("click", e => { const b = e.target.closest("button"); if (b) { pick.learnTab = b.dataset.v; pick.learnCountry = null; renderMenu(); } });
  $("learnViewSwitch").addEventListener("change", () => { pick.learnView = $("learnViewSwitch").checked ? "globe" : "flat"; savePrefs({ learnView: pick.learnView }); renderMenu(); });
  $("segData").addEventListener("click", e => {
    const b = e.target.closest("button"); if (!b) return;
    pick.tab = b.dataset.v; pick.country = null; pick.region = null; pick.data = "world"; pick.mode = null; renderMenu();
  });
  $("regions").addEventListener("click", e => {
    const b = e.target.closest("button"); if (!b) return;
    pick.region = b.dataset.v; pick.data = "world"; pick.mode = null; renderMenu();
  });
  $("setupTabs").addEventListener("click", e => { const b = e.target.closest("button"); if (b) { section = b.dataset.v; renderMenu(); } });
  $("learnTiles").addEventListener("click", e => { const b = e.target.closest("button"); if (b) openLearn(b.dataset.v); });
  $("learnBack").onclick = () => { if (onLearn("stories")) { openLearn("history"); return; } menuPage = "main"; renderMenu(); };
  $("stepBack").onclick = () => { menuPage = "main"; renderMenu(); };
  $("changeBtn").onclick = () => { menuPage = "main"; renderMenu(); };
  ["segGame", "segGame2"].forEach(id => $(id).addEventListener("click", e => {
    const b = e.target.closest("button"); if (!b || b.disabled) return;
    pick.mode = b.dataset.v; renderMenu();
  }));
  function openSetup() {
    askMenu(false);
    $("nameInput").blur(); // (the keyboard goes while the menu is open)
    unpause();
    Object.assign(pick, { mode: null, region: null, country: null, tab: "world", data: "world", learnTab: "world", learnCountry: null,
      view: prefs.worldView === "flat" ? "flat" : "globe", learnView: prefs.learnView === "flat" ? "flat" : "globe",
      weak: !!S.weak, timer: !!S.timer, paceFind: S.paceFind || 5, paceName: S.paceName || 10, cd: !!S.cd, ut: S.ut !== false });
    // it opens on Learn's page if you were there, else Play (the time machine: tmExit sees to it)
    const learning = !S.idle && !GG.tmOn && (S.mode === "earth" || S.mode === "explore");
    section = learning ? "learn" : "game"; menuPage = learning ? "learn" : "main";
    if (learning) learnPage = S.mode === "earth" ? "earth" : "countries"; // (a timeline opened from the list: backToStories, below)
    $("countrySearch").value = ""; $("learnSearch").value = ""; $("countryList").innerHTML = ""; $("learnList").innerHTML = "";
    $("setup").hidden = false;
    menuBackground();
    renderMenu();
    // playing an airport, World features, 1914 or History game: that game's page first (More games › …)
    if (!S.idle && (isWorldSet() || S.mode === "hist")) {
      showMorePanel(true);
      if (isAirports()) showAirportPanel(true); else if (isFeat()) showLakePanel(true, S.data); else if (isHC()) showHCPanel(true); else showHistPanel(true);
    }
    if (learning && S.list) backToStories();
  }
  function closeSetup() {
    $("setup").hidden = true; playClip(false); menuGlobe(false);
    if (!$("apBig").hidden && document.hasFocus()) setTimeout(() => $("nameInput").focus(), 0); // back to Name the code: the keyboard again
  }
  // draws the page the menu is on
  function renderMenu() {
    const pages = { main: "pgMain", learn: "pgLearn", games: "pgGames", more: "tabMore", options: "tabOptions", help: "tabHelp" };
    Object.entries(pages).forEach(([k, id]) => { $(id).hidden = k !== menuPage; });
    const page = menuPage + (menuPage === "learn" ? learnPage : "");
    if (shownPage !== page) { shownPage = page; document.querySelector("#setup .mcol").scrollTop = 0; }
    const onMain = menuPage === "main", open = !$("setup").hidden;
    segSelect($("setupTabs"), section);
    $("tabGame").hidden = section !== "game"; $("learnTiles").hidden = section !== "learn";
    $("learnTitle").textContent = LEARN[learnPage];
    $("learnPanel").hidden = !onLearn("countries"); $("earthPanel").hidden = !onLearn("earth");
    $("storyOpen").hidden = !onLearn("history"); $("storyPanel").hidden = !onLearn("stories");
    if (!onLearn("history") && GG.TimeMachine) GG.TimeMachine.page(false);
    $("dayBox").hidden = true; if (open && onLearn("history") && GG.Now) GG.Now.onThisDay(); // ("On this day": js/whatshappening.js)
    playClip(open && onLearn("countries"));
    // Where
    const countries = pick.tab === "countries";
    segSelect($("segData"), pick.tab);
    $("regions").hidden = countries; $("countryPick").hidden = !countries;
    if (!countries) segSelect($("regions"), pick.region || "");
    const chosen = countries && pick.country && COUNTRY_MAPS[pick.country];
    $("countryChip").hidden = !chosen; $("countrySearch").hidden = !!chosen; $("countryList").hidden = !!chosen;
    if (chosen) $("countryChip").innerHTML = `${flagImg(pick.country)}<b>${esc(chosen.name)}</b><button type="button" class="cx" aria-label="Choose another country">×</button>`;
    else if (countries && !$("countryList").childElementCount) buildCountryList($("countryList"), $("countrySearch").value);
    // Learn: the world (Globe or Flat map) or one country, as in Play
    const lCountries = pick.learnTab === "countries", lChosen = lCountries && pick.learnCountry && COUNTRY_MAPS[pick.learnCountry];
    segSelect($("segLearnData"), pick.learnTab);
    $("learnWorld").hidden = lCountries; $("learnPick").hidden = !lCountries;
    if (!lCountries) { $("learnWPic").innerHTML = tileSil("world"); $("learnViewSwitch").checked = pick.learnView !== "flat"; $("learnViewLabel").textContent = pick.learnView === "flat" ? "Flat map" : "Globe"; }
    $("learnChip").hidden = !lChosen; $("learnSearch").hidden = !!lChosen; $("learnList").hidden = !!lChosen;
    if (lChosen) $("learnChip").innerHTML = `${flagImg(pick.learnCountry)}<b>${esc(lChosen.name)}</b><button type="button" class="cx" aria-label="Choose another country">×</button>`;
    else if (onLearn("countries") && lCountries && !$("learnList").childElementCount) buildCountryList($("learnList"), $("learnSearch").value);
    if (menuPage === "games") renderGames();
    showOptions();
    startBar();
    menuGlobe(open && onMain);
  }
  // Choose a game: what you're playing, a country's own options, the six games in the map's own words
  function renderGames() {
    const d = pick.data, ds = DATASETS[d], w = wordsOf(d), world = d === "world", m = pick.country && COUNTRY_MAPS[pick.country];
    $("stepChosen").textContent = world ? (pick.region === "world" ? "The world" : REGIONS[pick.region].name) : m ? m.page || m.name : REGIONS[pick.region].name;
    $("wPic").innerHTML = world ? tileSil(pick.region) : m ? flagImg(pick.country) : "";
    $("viewField").hidden = !(world && pick.region === "world"); setViewSwitch(); // (region games are always flat)
    $("countryPage").hidden = world;
    if (!world) countryOptions();
    const uk = d === "uk" || d === "ukc", noFlags = (uk && /-ire$/.test(pick.region)) || !!ds.noFlags, noCaps = !!ds.noCaps;
    if (pick.mode && ((noFlags && /flag$/.test(pick.mode)) || (noCaps && /cap$/.test(pick.mode)))) pick.mode = null;
    const tile = (v, title, ico, off, why) => `<button type="button" class="gtile${pick.mode === v ? " on" : ""}" data-v="${v}"${off ? " disabled" : ""}>` +
      `<span class="gic">${GLYPH[ico]}</span><span class="gtx"><b>${esc(title)}</b>${off ? `<small>${why}</small>` : ""}</span></button>`;
    const capsT = capFirst(w.caps), embT = capFirst(w.emblems), noF = `No ${w.emblems} here`;
    $("segGame").innerHTML = tile("find", w.Nouns, "place") + tile("findcap", capsT, "capital", noCaps, "No capitals here") + tile("findflag", embT, "flag", noFlags, noF);
    $("segGame2").innerHTML = tile("name", w.Nouns, "place") + tile("namecap", capsT, "capital", noCaps, "No capitals here") + tile("nameflag", embT, "flag", noFlags, noF);
    $("gameLine").textContent = pick.mode ? gameLine(pick.mode, w) : "";
    // Knowledge gaps or the timer on (Settings): said here, above Start
    const find = /^find/.test(pick.mode || ""), parts = [find && pick.weak ? "Knowledge gaps" : "",
      pick.timer ? `Timer: ${isNameMode(pick.mode) ? pick.paceName : pick.paceFind} s a ${w.noun}` : ""].filter(Boolean);
    $("optLine").hidden = !parts.length; $("optLine").textContent = parts.length ? `${parts.join(" · ")} (Settings)` : "";
  }
  // Britain and Ireland: the region and the Crown Dependencies; a map's own regions (Turkey's); Spain's two sets; India's
  // union territories
  function countryOptions() {
    const m = COUNTRY_MAPS[pick.country] || {}, ds = DATASETS[pick.data], uk = pick.data === "uk" || pick.data === "ukc", groups = ds.groups;
    $("cpOpts").hidden = !(uk || groups) || !!m.own; // (Ireland's own page: just its counties)
    const cpr = $("cpRegion");
    if (!cpr.dataset.uk) cpr.dataset.uk = cpr.innerHTML;
    cpr.classList.toggle("wrap", !!groups);
    cpr.innerHTML = groups ? `<button data-v="all" type="button">All</button>` + groups.map(([k, l]) => `<button data-v="-${k}" type="button">${esc(l)}</button>`).join("") : cpr.dataset.uk;
    if (groups) { $("cpSetField").hidden = true; $("cpCDField").hidden = true; segSelect(cpr, pick.region.slice(ds.region.length) || "all"); }
    $("cpUTField").hidden = pick.data !== "in";
    if (pick.data === "in") segSelect($("cpUT"), pick.ut === false ? "off" : "on");
    const sets = SETS[pick.data];
    $("cpESField").hidden = !sets;
    if (sets) { $("cpES").innerHTML = sets.map(d => `<button data-v="${d}" type="button">${DATASETS[d].Nouns} (${DATASETS[d].count})</button>`).join(""); segSelect($("cpES"), pick.data); }
    if (uk) {
      $("cpSetField").hidden = true; // games use the ceremonial counties (the historic ones: Learning mode only)
      segSelect($("cpSet"), pick.data);
      segSelect(cpr, pick.region.replace(/^ukc?/, "") || "all");
      segSelect($("cpCD"), pick.cd ? "on" : "off");
      $("cpCDField").hidden = pick.region !== pick.data; // whole map only
    }
  }
  // the bar at the bottom: Next (Where), Start (a game, Earth) or Discover (Learning mode); greyed until there's a choice
  function placeLine() {
    if (!pick.region) return "";
    const ds = DATASETS[pick.data], n = countFor(pick.data, pick.region, "find", pick.cd) || ds.count || 0;
    return `${REGIONS[pick.region].name}${n ? ` · ${n} ${n === 1 ? ds.noun : ds.nouns}` : ""}`;
  }
  function startBar() {
    const show = menuPage === "games" || (menuPage === "main" && section === "game") || onLearn("countries") || onLearn("earth"); // (History has its own Start)
    $("startBar").hidden = !show; $("startWarn").hidden = true;
    if (!show) return;
    let label, what = "", ready = true;
    if (menuPage === "games") { label = "▶ Start"; ready = !!pick.mode; what = ready ? `${gameName(pick.mode, wordsOf(pick.data))} · ${REGIONS[pick.region].name}` : ""; }
    else if (onLearn("countries")) { label = "▶ Discover"; ready = pick.learnTab !== "countries" || !!pick.learnCountry; what = !ready ? "" : pick.learnTab === "countries" ? COUNTRY_MAPS[pick.learnCountry].name : `The world · ${pick.learnView === "flat" ? "Flat map" : "Globe"}`; }
    else if (onLearn("earth")) label = "▶ Start";
    else { label = "Next ›"; ready = pick.tab === "countries" ? !!pick.country : !!pick.region; what = ready ? placeLine() : ""; }
    $("startLabel").textContent = label; $("startWhat").textContent = what;
    $("startBtn").classList.toggle("off", !ready);
  }
  $("startBtn").onclick = () => {
    if ($("startBtn").classList.contains("off")) {
      $("startWarn").textContent = menuPage === "games" ? "Please choose a game" : (onLearn("countries") ? pick.learnTab : pick.tab) === "countries" ? "Please choose a country" : "Please choose a place";
      $("startWarn").hidden = false;
      return;
    }
    if (menuPage === "main" && section === "game") { menuPage = "games"; renderMenu(); return; }
    closeSetup(); closeInset();
    if (onLearn("earth")) { startGame("earth", "world", pick.learnView, "world"); return; } // Earth mode (js/earth.js)
    // Discover: the magnifying glass zooms into the world or the country's own map (the UK and Ireland open on their
    // countries view)
    if (onLearn("countries")) {
      if (pick.learnTab === "countries") { const to = FOCUS_INTO[pick.learnCountry] || COUNTRY_MAPS[pick.learnCountry]; delete viewBefore.ukn; magnifierIntro(() => startGame("explore", to.region, "flat", to.data)); }
      else magnifierIntro(() => startGame("explore", "world", pick.learnView, "world"));
      return;
    }
    S.weak = pick.weak; S.timer = pick.timer; S.paceFind = pick.paceFind; S.paceName = pick.paceName; S.cd = !!pick.cd; S.ut = pick.ut !== false;
    startGame(pick.mode, pick.region, pick.region === "world" ? pick.view : "flat", pick.data);
  };
  $("setBtn").onclick = () => {
    if (SETS[S.data]) { const d = SETS[S.data].find(x => x !== S.data); startGame("explore", DATASETS[d].region, "flat", d); return; }
    const d = S.data === "uk" ? "ukc" : "uk"; savePrefs({ ukSet: d }); startGame("explore", d + S.region.replace(/^ukc?/, ""), "flat", d);
  };
  const ukRegionPart = r => r.replace(/^ukc?/, "");
  $("cpSet").addEventListener("click", e => {
    const b = e.target.closest("button"); if (!b) return;
    pick.region = b.dataset.v + ukRegionPart(pick.region); pick.data = b.dataset.v; renderMenu();
  });
  $("cpRegion").addEventListener("click", e => {
    const b = e.target.closest("button"); if (!b) return;
    const base = DATASETS[pick.data].groups ? DATASETS[pick.data].region : pick.data; // (the UK's region keys are its set's: "ukc-eng")
    pick.region = base + (b.dataset.v === "all" ? "" : b.dataset.v); renderMenu();
  });
  $("cpES").addEventListener("click", e => {
    const b = e.target.closest("button"); if (!b) return;
    pick.data = b.dataset.v; pick.region = DATASETS[pick.data].region; renderMenu();
  });
  $("cpUT").addEventListener("click", e => { const b = e.target.closest("button"); if (b) { pick.ut = b.dataset.v === "on"; renderMenu(); } });
  $("cpCD").addEventListener("click", e => { const b = e.target.closest("button"); if (b) { pick.cd = b.dataset.v === "on"; renderMenu(); } });
  // how many a game would ask: the region's parts (UK: with or without the Crown Dependencies; flags: only those with one)
  function countFor(data, region, mode, cd) {
    const g = geoFor(data);
    if (!g) return null;
    const keep = [S.cd, S.mode, S.ut]; S.cd = cd; S.mode = mode; S.ut = pick.ut;
    const n = g.countries.filter(c => region === "world" || REGIONS[region].test(c))
      .filter(c => !((mode === "findflag" || mode === "nameflag") && c.info && c.info.flag === false)).length;
    [S.cd, S.mode, S.ut] = keep;
    return n;
  }
  // Settings: game mode (knowledge gaps), the timer and its paces, the theme, Learning mode's and Earth's map. They take
  // effect at once and are remembered
  function showOptions() {
    segSelect($("segQuestions"), pick.weak ? "weak" : "all"); segSelect($("segTimer"), pick.timer ? "on" : "off");
    $("questionsNA").hidden = true;
    segSelect($("segLearnView"), pick.learnView);
    segSelect($("segTheme"), prefs.theme === "light" || prefs.theme === "dark" ? prefs.theme : "auto");
    $("paceBox").hidden = !pick.timer;
    segSelect($("segPace"), String(pick.paceFind)); segSelect($("segPaceName"), String(pick.paceName));
    const mode = pick.mode || "find", pace = isNameMode(mode) ? pick.paceName : pick.paceFind;
    if (pick.region) {
      let all = countFor(pick.data, pick.region, mode, pick.cd); if (all === null) all = DATASETS[pick.data].count || 0;
      const n = /^find/.test(mode) && pick.weak ? Math.min(WEAK_COUNT, all) : all;
      $("paceTotal").textContent = `${REGIONS[pick.region].name}: ${n} × ${pace} s = ${fmtClock(n * pace)}`;
    } else $("paceTotal").textContent = "";
    const on = [pick.weak ? "Knowledge gaps" : "", pick.timer ? "Timer" : ""].filter(Boolean);
    $("optBadge").hidden = !on.length; $("optBadge").textContent = on.length;
    $("optBtn").setAttribute("aria-label", on.length ? `Settings: ${on.join(", ")}` : "Settings");
  }
  const setOpt = (k, v) => { pick[k] = v; S[k] = v; savePrefs({ game: { ...(prefs.game || {}), [k]: v } }); renderMenu(); };
  $("segQuestions").addEventListener("click", e => { const b = e.target.closest("button"); if (b) setOpt("weak", b.dataset.v === "weak"); });
  $("segTimer").addEventListener("click", e => { const b = e.target.closest("button"); if (b) setOpt("timer", b.dataset.v === "on"); });
  $("segPace").addEventListener("click", e => { const b = e.target.closest("button"); if (b) setOpt("paceFind", +b.dataset.v); });
  $("segPaceName").addEventListener("click", e => { const b = e.target.closest("button"); if (b) setOpt("paceName", +b.dataset.v); });
  $("segLearnView").addEventListener("click", e => { const b = e.target.closest("button"); if (b) { pick.learnView = b.dataset.v; savePrefs({ learnView: pick.learnView }); renderMenu(); } });
  $("optBtn").onclick = () => { optFrom = "main"; menuPage = "options"; renderMenu(); };
  $("optLine").onclick = () => { optFrom = "games"; menuPage = "options"; renderMenu(); };
  $("optBack").onclick = () => { menuPage = optFrom; renderMenu(); };
  // the world's Globe / Flat map switch, next to "You're playing The world" (on = globe)
  function setViewSwitch() {
    $("viewSwitch").checked = pick.view !== "flat";
    $("viewLabel").textContent = pick.view === "flat" ? "Flat map" : "Globe";
  }
  $("viewSwitch").addEventListener("change", () => { pick.view = $("viewSwitch").checked ? "globe" : "flat"; setViewSwitch(); });
  // More games: the list, then each game's own page (with its Start)
  // the list of games, or (hidden) the game chosen in it. They share the page's scroll: a game's settings open at the
  // top (Landmarks, far down the list, opened at its end: the user, 2026-12-23), and Back returns to the same place in the list
  let moreTop = 0;
  function showMoreList(on) {
    const list = document.querySelector("#tabMore .moregames"), col = document.querySelector("#setup .mcol");
    if (list.hidden === !on) return; // (a choice in the settings draws them again: the page stays put)
    if (!on) moreTop = col.scrollTop;
    list.hidden = !on;
    col.scrollTop = on ? moreTop : 0;
  }
  function showMorePanel(on) {
    menuPage = on ? "more" : "main";
    if (on) $("moreTitle").textContent = "More games";
    renderMenu();
  }
  $("moreBtn").onclick = () => {
    ["apPanel", "histPanel", "lkPanel", "hcPanel", "tqPanel"].forEach(id => { $(id).hidden = true; });
    document.querySelector("#tabMore .moregames").hidden = false; // the list first
    showMorePanel(true);
  };
  $("moreBack").onclick = () => {
    if (!$("apPanel").hidden) { showAirportPanel(false); return; }
    if (!$("histPanel").hidden) { showHistPanel(false); return; }
    if (!$("lkPanel").hidden) { showLakePanel(false); return; }
    if (!$("hcPanel").hidden) { showHCPanel(false); return; }
    if (!$("tqPanel").hidden) { showTqPanel(null); return; }
    showMorePanel(false);
  };
  $("setupClose").onclick = closeSetup; // (hidden: the tests and the demos put the menu away with it)
  // the menu's globe (the splash's, turning slowly): 30 frames a second, only while the main page shows; still with
  // reduced motion. Countries in random shades of the splash's green
  let mgRaf = 0, mgLast = 0, mgOrder = null, mgT0 = null; // (mgT0: one start time, so a redraw of the menu never restarts the spin)
  const mgGrat = d3.geoGraticule10();
  function menuGlobe(on) {
    cancelAnimationFrame(mgRaf); mgRaf = 0;
    if (!on || !geoWorld || !geoWorld.f110) return;
    const cv = $("menuGlobe"), ctx = cv.getContext("2d"), feats = geoWorld.f110.filter(f => f.c);
    const shades = ["#2b5f55", "#30744f", "#36894d", "#3ca355", "#3cbf6a"];
    if (!mgOrder) mgOrder = feats.map(() => Math.floor(Math.random() * shades.length));
    const still = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (mgT0 === null) mgT0 = performance.now();
    const t0 = mgT0;
    const draw = now => {
      if (!still) mgRaf = requestAnimationFrame(draw);
      if (!still && now - mgLast < 33) return;
      mgLast = now;
      const r = cv.getBoundingClientRect(); if (!r.width) return;
      const dpr = Math.min(window.devicePixelRatio || 1, 1.5), cw = Math.round(r.width * dpr), ch = Math.round(r.height * dpr);
      if (cv.width !== cw || cv.height !== ch) { cv.width = cw; cv.height = ch; }
      const W = r.width, H = r.height, R = Math.min(W, H) / 2 - 3, cx = W / 2, cy = H / 2;
      const rot = [-15 + (still ? 0 : ((now - t0) / 1000) * 6), -18];
      const proj = d3.geoOrthographic().rotate(rot).scale(R).translate([cx, cy]), path = d3.geoPath(proj, ctx);
      const fast = GG.gpOrtho && GG.gpOrtho(rot, R, [cx, cy], 90 + 1e-6, 0.5, proj);
      const shape = (g, out, fill) => (fast ? fast(g, out, fill) : d3.geoPath(proj, out)(g));
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, W, H);
      ctx.beginPath(); path({ type: "Sphere" }); ctx.fillStyle = "#1c3c47"; ctx.fill();
      ctx.beginPath(); shape(mgGrat, ctx); ctx.strokeStyle = "rgba(127,208,234,.12)"; ctx.lineWidth = 0.6; ctx.stroke();
      shades.forEach((col, s) => { ctx.beginPath(); feats.forEach((f, i) => { if (mgOrder[i] === s) shape(f, ctx, true); }); ctx.fillStyle = col; ctx.fill(); });
      ctx.beginPath(); path({ type: "Sphere" }); ctx.strokeStyle = "rgba(127,208,234,.35)"; ctx.lineWidth = 1; ctx.stroke();
    };
    if (still) draw(performance.now()); else mgRaf = requestAnimationFrame(draw);
  }
  // the menu's background: the world, faintly (the night look: glowing coasts; the glass look: pale land)
  function menuBackground() {
    if ($("menuBg").childElementCount || !geoWorld || !geoWorld.f110) return;
    const P = (d3.geoPatterson || d3.geoEquirectangular)().rotate([-15, 0]).fitWidth(1000, { type: "Sphere" });
    const path = d3.geoPath(P), h = Math.ceil(path.bounds({ type: "Sphere" })[1][1]);
    $("menuBg").innerHTML = `<svg viewBox="0 0 1000 ${h}" preserveAspectRatio="xMidYMid slice"><path class="bgg" d="${path(d3.geoGraticule10())}"/>` +
      `<path class="bgl" d="${geoWorld.f110.map(f => path(f) || "").join("")}"/></svg>`;
  }
  // ---------- theme: Auto (the phone's light or dark mode), Light or Dark (Options) ----------
  const isDark = () => document.documentElement.dataset.theme ? document.documentElement.dataset.theme === "dark"
    : !!(window.matchMedia && matchMedia("(prefers-color-scheme: dark)").matches);
  function setTheme(t) {
    if (t === "light" || t === "dark") document.documentElement.dataset.theme = t; else delete document.documentElement.dataset.theme;
    savePrefs({ theme: t === "light" || t === "dark" ? t : null });
    segSelect($("segTheme"), t === "light" || t === "dark" ? t : "auto");
    themeChanged();
  }
  // the map and inset re-read their colours, and the clip switches to the matching version
  function themeChanged() {
    if (GG.Earth) GG.Earth.readColours();
    main.readColours(); if (insetView) insetView.readColours(); redraw();
    clipSource();
  }
  $("segTheme").addEventListener("click", e => { const b = e.target.closest("button"); if (b) setTheme(b.dataset.v); });
  // the clip in the theme's colours (media/Learning_mode_clip*.webm|mp4|jpg, recorded by tools/record_clip.py)
  function clipSource() {
    const v = $("learnClip"); if (!v) return;
    const base = "media/Learning_mode_clip" + (isDark() ? "" : "_light");
    if (v.dataset.base === base) return;
    const playing = !v.paused;
    v.dataset.base = base; v.poster = base + ".jpg";
    v.innerHTML = `<source src="${base}.webm" type="video/webm"><source src="${base}.mp4" type="video/mp4">`;
    v.load();
    if (playing) { const p = v.play(); if (p && p.catch) p.catch(() => {}); }
  }
  // the Learning mode clip loops only while it's on screen; with reduced motion it waits for a tap on play
  function playClip(on) {
    const v = $("learnClip"); if (!v) return;
    clipSource();
    const still = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
    v.controls = still;
    if (on && !still) { if (v.preload === "none") v.preload = "auto"; const p = v.play(); if (p && p.catch) p.catch(() => {}); }
    else if (!on) v.pause();
  }
  $("menuBtn").onclick = () => { if (GG.TimeMachine && GG.TimeMachine.active()) { $("tmExit").click(); return; } openSetup(); };
  // ---------- Airport codes (Misc_games.md, idea_01): the game, Easy / Hard / Capitals, the rounds, location dots ----------
  const ap = { mode: "find", level: "easy", region: "world", length: "10", dots: "off", ...(prefs.airports || {}) };
  if (!["easy", "hard", "capitals"].includes(ap.level)) ap.level = "easy";
  const AP_HINTS = { find: "A code comes up: tap where its airport is.", name: "An airport comes up: type its three-letter code.",
    namecap: "A code comes up: type the city it serves." };
  const AP_LEVELS = { easy: "The best-known airports.",
    hard: "Any airport with scheduled flights (3,268 in the world).", capitals: "The main airport of each country's capital city." };
  // Easy: the top of the best-known list for the region (a bigger region, a bigger pot)
  const AP_EASY = { world: 200, europe: 60, asia: 60, namerica: 60, samerica: 40, africa: 40, oceania: 20 };
  // Europe's Atlantic islands lie outside the Europe map: each group is drawn in its own framed inset, moved by `shift`
  // (degrees east, north) into the sea inside the map. Only in Europe games; the world map has them where they are.
  const AP_INSETS = [
    { name: "Canary Islands", box: [-18.6, 27.4, -13.0, 29.6], shift: [3.5, 7.2] },
    { name: "Madeira", box: [-17.6, 32.3, -16.0, 33.3], shift: [0, 2.6] },
    { name: "Azores", box: [-31.6, 36.5, -24.5, 40.1], shift: [6.0, 0] },
  ];
  const insetOf = ll => AP_INSETS.find(g => ll[0] >= g.box[0] && ll[0] <= g.box[2] && ll[1] >= g.box[1] && ll[1] <= g.box[3]);
  // where an airport is drawn in a region's game (moved into an inset in Europe), and whether it's on that region's map
  const apPlace = (A, code, region) => { const ll = A.airports[code].l, g = region === "europe" && insetOf(ll);
    return g ? [ll[0] + g.shift[0], ll[1] + g.shift[1]] : ll; };
  const onRegionMap = (ll, region) => { const c = REGIONS[region] && REGIONS[region].crop;
    return !c || (ll[0] >= c[0][0] && ll[0] <= c[1][0] && ll[1] >= c[0][1] && ll[1] <= c[1][1]); };
  const AP_DOTS = { off: "The airports aren't shown until you've answered them.", on: "A dot marks every airport in the game." };
  const AP_CONT = { europe: "Europe", asia: "Asia", africa: "Africa", namerica: "North America", samerica: "South America", oceania: "Oceania" };
  async function airportPot(level, region) {
    const A = await GG.airportData(), cont = AP_CONT[region];
    const inR = code => !cont || (A.airports[code].k.includes(cont) && onRegionMap(apPlace(A, code, region), region));
    if (level === "capitals") return A.capitals.filter(inR);
    if (level === "hard") return Object.keys(A.airports).filter(inR);
    return A.rank.filter(inR).slice(0, AP_EASY[region] || 60);
  }
  async function showAirportPanel(on) {
    $("apPanel").hidden = !on; showMoreList(!on);
    $("moreTitle").textContent = on ? "Airport codes" : "More games";
    if (!on) return;
    segSelect($("apGame"), ap.mode); segSelect($("apLevel"), ap.level); segSelect($("apRegion"), ap.region);
    segSelect($("apLength"), ap.length); segSelect($("apDots"), ap.dots);
    $("apGameHint").textContent = AP_HINTS[ap.mode];
    $("apLevelHint").textContent = AP_LEVELS[ap.level];
    $("apDotsField").hidden = ap.mode === "name"; // Name the code has no map
    $("apDotsHint").textContent = AP_DOTS[ap.dots];
    const n = (await airportPot(ap.level, ap.region)).length;
    $("apLength").querySelectorAll("button").forEach(b => { b.disabled = b.dataset.v !== "all" && +b.dataset.v > n; });
    if (ap.length !== "all" && +ap.length > n) { ap.length = "all"; segSelect($("apLength"), "all"); }
    $("apLengthHint").textContent = `${n.toLocaleString("en-GB")} airports to pick from${ap.length === "all" ? ": Marathon asks them all" : ", chosen at random"}.`;
  }
  $("apOpen").onclick = () => showAirportPanel(true);
  [["apGame", "mode"], ["apLevel", "level"], ["apRegion", "region"], ["apLength", "length"], ["apDots", "dots"]].forEach(([id, key]) => $(id).addEventListener("click", e => {
    const b = e.target.closest("button"); if (!b) return;
    ap[key] = b.dataset.v; showAirportPanel(true);
  }));
  $("apStart").onclick = async () => {
    savePrefs({ airports: { ...ap } });
    closeSetup(); closeInset(); showAirportPanel(false); showMorePanel(false);
    S.weak = false; S.timer = pick.timer; S.paceFind = pick.paceFind; S.paceName = pick.paceName;
    S.apDots = ap.dots === "on";
    const pot = await airportPot(ap.level, ap.region);
    apCodes = d3.shuffle(pot.slice()).slice(0, ap.length === "all" ? pot.length : +ap.length);
    S.data = null; apRegion = ap.region; // (a new pick each game: the map is made again)
    await startGame(ap.mode, ap.region, ap.region === "world" ? pick.view : "flat", "ap");
    main.overlay = ap.region === "europe" ? await apInsetDrawer() : null;
    main.requestDraw();
  };
  // ---------- World features (World_features_games.md, F1, F4, F5, F6): lakes, seas, islands, deserts and regions ----------
  // Each family plays the same Find / Name games, with its own sets; they share one panel (#lkPanel), whose set buttons
  // are the family's. `fixed`: the sets that are one region's own (no region choice); `world`: no region choice at all
  // (the seas: a sea has no continent).
  const FEATS = {
    lakes: { title: "Lakes", one: "lake", many: "lakes", find: "Find the lake", name: "Name the lakes",
      sets: { great: ["The Great Lakes", "Superior, Michigan, Huron, Erie and Ontario."], african: ["African Great Lakes", "The seven lakes of Africa's Great Rift Valley."],
        largest: ["50 largest", "The world's 50 largest lakes by area (not counting reservoirs)."], deepest: ["20 deepest", "The 20 deepest lakes in the game."],
        salt: ["Salt lakes", "Salt and soda lakes, from the Caspian Sea to the Dead Sea."], reservoirs: ["Reservoirs", "The largest lakes made by dams."],
        all: ["All lakes", "Every natural lake in the game."] },
      fixed: { great: "namerica", african: "africa" }, credit: "Lake shapes: Natural Earth (public domain). Facts: Wikipedia's lake articles." },
    seas: { title: "Seas, gulfs and bays", one: "sea", many: "seas", find: "Find the sea", name: "Name the seas", world: true,
      sets: { oceans: ["Oceans", "The oceans, with the Atlantic and Pacific split at the Equator."], big: ["Big seas", "The big seas, gulfs and bays, from the Philippine Sea to Hudson Bay."],
        med: ["The Mediterranean", "The Mediterranean and its seas: Adriatic, Aegean, Tyrrhenian..."], gulfs: ["Gulfs and bays", "The gulfs and bays, from the Gulf of Mexico to the Bay of Fundy."],
        all: ["All seas", "Every sea, gulf and bay in the game."] },
      credit: "Sea shapes: Natural Earth (public domain), as in Earth mode." },
    islands: { title: "Islands", one: "island", many: "islands", find: "Find the island", name: "Name the islands",
      sets: { largest: ["30 largest", "The world's 30 largest islands, from Greenland to Vancouver Island (Australia is a continent)."],
        famous: ["Famous islands", "Islands everyone has heard of, big and small: Sicily, Bali, Zanzibar, Tahiti..."],
        groups: ["Island groups", "Archipelagos and island groups: the Canaries, the Azores, Hawaii, the Philippines...", "island group", "island groups"] },
      credit: "Island shapes: Natural Earth's geography regions (public domain)." },
    regions: { title: "Deserts and regions", one: "region", many: "regions", find: "Find it", name: "Name them",
      sets: { deserts: ["Deserts", "The world's deserts, from the Sahara to the Atacama.", "desert", "deserts"],
        peninsulas: ["Peninsulas", "Peninsulas, from Arabia and Iberia to Kamchatka and Yucatán.", "peninsula", "peninsulas"],
        plateaus: ["Plateaus", "Plateaus and highlands: Tibet, the Deccan, the Altiplano...", "plateau", "plateaus"],
        plains: ["Plains and basins", "Plains, steppes and basins: the Great Plains, the Pampas, the Amazon Basin...", "plain or basin", "plains and basins"],
        ranges: ["Mountain ranges", "The great mountain ranges, from the Andes to the Alps.", "mountain range", "mountain ranges"] },
      credit: "Region shapes: Natural Earth's geography regions (public domain); their edges are rough." },
  };
  FEATS.straits = { title: "Straits and channels", one: "strait", many: "straits", find: "Find the strait", name: "Name the straits",
    sets: { famous: ["Famous straits", "The straits that matter for shipping and history: Hormuz, Gibraltar, the Bosporus, Malacca..."],
      all: ["All straits", "Those and many more straits, channels and sounds."] },
    credit: "Strait areas: Natural Earth (public domain); a few drawn round their narrowest point." };
  FEATS.rivers = { title: "Rivers", one: "river", many: "rivers", find: "Find the river", name: "Name the rivers",
    sets: { great: ["Great rivers", "The world's great rivers, from the Nile and the Amazon to the Danube."],
      capitals: ["Through capitals", "Rivers that flow through a capital city: the Thames, the Seine, the Danube..."],
      major: ["Big rivers", "The big rivers on the world map, about 180 of them."],
      more: ["Many more", "Every named river on the world map, big and small."] },
    credit: "River lines: Natural Earth (public domain), with its detailed rivers of Europe, North America and Australia. Tap on or near a river." };
  const wf = { fam: "lakes",
    lakes: { mode: "find", set: "great", region: "world", ...(prefs.lakes || {}) },
    ...Object.fromEntries(["seas", "straits", "islands", "regions", "rivers"].map(f => [f, { mode: "find", set: Object.keys(FEATS[f].sets)[0], region: "world", ...((prefs.wf || {})[f] || {}) }])) };
  Object.keys(FEATS).forEach(f => { if (!FEATS[f].sets[wf[f].set]) wf[f].set = Object.keys(FEATS[f].sets)[0]; });
  async function featPot(fam, set, region) {
    const L = await GG.featData(fam), r = REGIONS[region];
    return L.items.filter(l => l.sets.includes(set) && (region === "world" || r.test(l))).map(l => l.id);
  }
  const featRegion = (F, o) => (F.world ? "world" : (F.fixed && F.fixed[o.set]) || o.region);
  async function showLakePanel(on, fam) {
    if (fam) wf.fam = fam;
    const F = FEATS[wf.fam], o = wf[wf.fam];
    $("lkPanel").hidden = !on; showMoreList(!on);
    $("moreTitle").textContent = on ? F.title : "More games";
    if (!on) return;
    const [bf, bn] = $("lkGame").querySelectorAll("button");
    bf.textContent = F.find; bn.textContent = F.name;
    $("lkSetLabel").textContent = wf.fam === "regions" ? "Which" : F.many[0].toUpperCase() + F.many.slice(1);
    const keys = Object.keys(F.sets);
    if ($("lkSet").dataset.fam !== wf.fam) {
      $("lkSet").innerHTML = keys.map(k => `<button data-v="${k}" type="button">${esc(F.sets[k][0])}</button>`).join("");
      $("lkSet").dataset.fam = wf.fam;
    }
    segSelect($("lkGame"), o.mode); segSelect($("lkSet"), o.set); segSelect($("lkRegion"), o.region);
    $("lkGameHint").textContent = o.mode === "find" ? `A ${noun1(F, o)}'s name comes up: tap it on the map.` : `Tap any ${noun1(F, o)} and type its name, until they're all named.`;
    $("lkRegionField").hidden = !!(F.world || (F.fixed && F.fixed[o.set]));
    $("lkCredit").textContent = F.credit;
    const region = featRegion(F, o), n = (await featPot(wf.fam, o.set, region)).length;
    $("lkSetHint").textContent = `${F.sets[o.set][1]} ${n} ${n === 1 ? noun1(F, o) : nounN(F, o)}${region !== "world" && !(F.fixed && F.fixed[o.set]) ? " in " + REGIONS[region].name : ""}.`;
    $("lkStart").disabled = !n;
  }
  const noun1 = (F, o) => F.sets[o.set][2] || F.one, nounN = (F, o) => F.sets[o.set][3] || F.many;
  $("lkOpen").onclick = () => showLakePanel(true, "lakes");
  $("seaOpen").onclick = () => showLakePanel(true, "seas");
  $("islOpen").onclick = () => showLakePanel(true, "islands");
  $("rgOpen").onclick = () => showLakePanel(true, "regions");
  $("rvOpen").onclick = () => showLakePanel(true, "rivers");
  $("stOpen").onclick = () => showLakePanel(true, "straits");
  [["lkGame", "mode"], ["lkSet", "set"], ["lkRegion", "region"]].forEach(([id, key]) => $(id).addEventListener("click", e => {
    const b = e.target.closest("button"); if (!b) return;
    wf[wf.fam][key] = b.dataset.v; showLakePanel(true);
  }));
  $("lkStart").onclick = async () => {
    const fam = wf.fam, F = FEATS[fam], o = wf[fam];
    if (fam === "lakes") savePrefs({ lakes: { ...o } });
    else savePrefs({ wf: { ...(prefs.wf || {}), [fam]: { ...o } } });
    closeSetup(); closeInset(); showLakePanel(false); showMorePanel(false);
    S.weak = false; S.timer = pick.timer; S.paceFind = pick.paceFind; S.paceName = pick.paceName;
    const region = featRegion(F, o);
    try { lkIds = await featPot(fam, o.set, region); } catch (e) { toast(`Couldn't load the ${F.many}: check the connection.`, 3000); return; }
    if (fam === "regions") Object.assign(DATASETS.regions, { noun: noun1(F, o), nouns: nounN(F, o) });
    S.data = null; // (a new set each game: the map is made again)
    await startGame(o.mode, region, region === "world" ? pick.view : "flat", fam);
  };
  // ---------- the Countries of 1914 / 1938 / 1960 (Empires_and_wars.md, T5f; tools/build_hist_countries.py) ----------
  const hc = { mode: "find", year: "1914", ...(prefs.hc || {}) };
  const HC_HINTS = { find: "A country of that year comes up: tap it on the map. Colonies count as their ruler.",
    name: "Tap any country and type its name then (Persia, Siam, Austria-Hungary...), until they're all named." };
  const HC_YEARS = { 1914: "The summer of 1914, before the First World War.", 1938: "1938, after Austria joined Germany and before Munich.",
    1960: "The end of 1960, the year of African independence." };
  async function showHCPanel(on) {
    $("hcPanel").hidden = !on; showMoreList(!on);
    $("moreTitle").textContent = on ? `Countries of ${hc.year}` : "More games";
    if (!on) return;
    segSelect($("hcGame"), hc.mode); segSelect($("hcYear"), hc.year);
    $("hcGameHint").textContent = HC_HINTS[hc.mode];
    let n = 0; try { n = (await GG.histCountryData()).years[hc.year].states.length; } catch (e) { /* not loaded */ }
    $("hcYearHint").textContent = `${HC_YEARS[hc.year]} ${n ? n + " countries." : ""}`;
  }
  $("hcOpen").onclick = () => showHCPanel(true);
  [["hcGame", "mode"], ["hcYear", "year"]].forEach(([id, key]) => $(id).addEventListener("click", e => {
    const b = e.target.closest("button"); if (!b) return;
    hc[key] = b.dataset.v; showHCPanel(true);
  }));
  $("hcStart").onclick = async () => {
    savePrefs({ hc: { ...hc } });
    closeSetup(); closeInset(); showHCPanel(false); showMorePanel(false);
    S.weak = false; S.timer = pick.timer; S.paceFind = pick.paceFind; S.paceName = pick.paceName;
    hcYear = +hc.year;
    S.data = null; // (another year each game: the map is made again)
    await startGame(hc.mode, "world", pick.view, "hc");
  };
  function showHCCard(c, i) {
    $("lcFlag").hidden = true;
    $("lcName").textContent = c.name;
    $("lcSub").textContent = `A sovereign state in ${i.year}`;
    $("lcMain").innerHTML = facts([["Also called", c.names.slice(1).join(", ")]]) + (i.note ? `<p class="dspnote">${esc(i.note)}</p>` : "");
    $("lcMore").innerHTML = `<p class="dspnote">${i.today ? "Drawn with today's borders (the history map has none for it)." : "Borders: Cliopatria (Seshat), with its colonies in the same part."}</p>`;
    setLearnMore(true);
    $("learnCard").hidden = false;
  }
  // a sea's, island's or region's card (after the game, tap one to see it)
  function showFeatCard(c, i) {
    if (i.fam === "rivers") { showRiverCard(c, i); return; }
    $("lcFlag").hidden = true;
    $("lcName").textContent = c.name;
    $("lcSub").textContent = [i.fk, c.cont.join(" and ")].filter(Boolean).join(" · ");
    const group = i.fk === "Island group";
    $("lcMain").innerHTML = facts([
      ["Also called", c.names.slice(1).filter(n => !c.name.startsWith(n)).join(", ")],
      ["Part of the", i.ocean || ""],
      ["Area", i.area && !group && i.fam !== "regions" ? `about ${num(i.area)} km²` : ""],
      ["Deepest point", i.deepest || ""],
      ["Joins", i.links || ""], ["Between", i.between || ""], ["Width", i.width || ""],
    ]);
    $("lcMore").innerHTML = (i.fact ? `<p class="dspnote">${esc(i.fact)}</p>` : "") + `<p class="dspnote">${esc(FEATS[i.fam].credit)}</p>`;
    setLearnMore(true);
    $("learnCard").hidden = false;
  }
  function showRiverCard(c, i) {
    $("lcFlag").hidden = true;
    $("lcName").textContent = c.name;
    $("lcSub").textContent = ["River", c.cont.join(" and ")].join(" · ");
    const cn = iso => { const k = geoWorld && geoWorld.byIso[iso]; return k ? k.name : iso; };
    $("lcMain").innerHTML = facts([
      ["Length", i.length ? `about ${num(i.length)} km` : i.km ? `about ${num(i.km)} km on this map` : ""],
      [(i.countries || []).length > 1 ? "Countries" : "Country", (i.countries || []).map(cn).join(", ")],
      [(i.caps || []).length > 1 ? "Capitals on it" : "Capital on it", (i.caps || []).join(", ")],
    ]);
    $("lcMore").innerHTML = `<dl class="lcfacts">${facts([
      ["Ends in", i.mouth || ""], ["Flow", i.flow ? `about ${num(i.flow)} m³ a second` : ""], ["Basin", i.basin ? `about ${num(i.basin)} km²` : ""],
    ])}</dl>` + (i.fact ? `<p class="dspnote">${esc(i.fact)}</p>` : "") + `<p class="dspnote">${esc(FEATS.rivers.credit.replace(/ Tap.*$/, ""))}</p>`;
    setLearnMore(true);
    $("learnCard").hidden = false;
  }
  // a lake's card (the lakes games: after the game, tap a lake to see it)
  const LK_KIND = { fresh: "Freshwater lake", salt: "Salt lake", reservoir: "Reservoir (made by a dam)" };
  function showLakeCard(c, i) {
    $("lcFlag").hidden = true;
    $("lcName").textContent = c.name;
    const cn = iso => { const k = geoWorld && geoWorld.byIso[iso]; return k ? k.name : iso; };
    $("lcSub").textContent = [LK_KIND[i.lk], c.cont.join(" and ")].filter(Boolean).join(" · ");
    $("lcMain").innerHTML = facts([
      ["Area", i.area ? `about ${num(i.area)} km²` : ""],
      ["Deepest", i.depth ? `${num(i.depth)} m` : ""],
      [i.countries.length > 1 ? "Countries" : "Country", i.countries.map(cn).join(", ")],
    ]);
    $("lcMore").innerHTML = `<dl class="lcfacts">${facts([
      ["Rivers in", (i.inn || []).join(", ")],
      ["River out", i.out === null ? "None (it has no outflow)" : i.out],
    ])}</dl><p class="dspnote">${esc(i.fact)}</p>`;
    setLearnMore(true);
    $("learnCard").hidden = false;
  }
  // ---------- the time machine (Empires_and_wars.md, T1; js/timemachine.js): the world map in Learning mode with the
  // states of any year from 3000 BC over it. Its page first (Learn, History): all empires, just one, or several ----------
  GG.tmMenu = { esc, saved: prefs.tm, save: tm => savePrefs({ tm }), start: c => openTimeMachine(c) }; // (js/timemachine.js, loaded after this, takes it up)
  let tmStarting = false;
  async function openTimeMachine(choice) {
    closeSetup(); closeInset(); showMorePanel(false);
    if (GG.TimeMachine.active()) GG.TimeMachine.leave();
    tmStarting = true; GG.tmOn = true; $("mapwrap").classList.add("tmmode");
    try { await startGame("explore", "world", pick.view || "flat", "world"); } finally { tmStarting = false; }
    tmMore = true; setFold(false);
    setBorders(false); // (the states are the borders; "Today's borders" draws today's on top)
    const ok = await GG.TimeMachine.enter({ main, geo: () => geo, toast, esc, hideCard: hideLearnCard, fold: setFold,
      cardShown: more => { $("lcMoreBtn").hidden = !more; setLearnMore(more && tmMore && !$("lcWrap").classList.contains("folded")); $("learnCard").hidden = false; $("learnCard").scrollTop = 0; } }, choice);
    if (!ok) { GG.tmOn = false; $("mapwrap").classList.remove("tmmode"); setBorders(prefs.borders !== false); } // (offline before its files were kept: the plain map)
  }
  // the time machine's games (js/tmgames.js): Find the empire, Who's at war?, Pick the sides
  for (const [id, k] of [["tgFind", "find"], ["tgWar", "war"], ["tgSides", "sides"]]) $(id).onclick = async () => { await openTimeMachine(); if (GG.TimeMachine.active()) GG.TmGames.start(k); };
  // and the ones with settings first (GG.TmGames.SETUP): Enemies of..., Name the empire, Which year is it?, Who ruled here?, Who won?, Order them
  let tqKind = null;
  const tqOf = k => ({ era: "all", region: "world", answer: "pick", what: "all", rounds: String(GG.TmGames.SETUP[k].rounds[0]), ...((prefs.tq || {})[k] || {}) });
  async function showTqPanel(k, change) {
    $("tqPanel").hidden = !k; showMoreList(!k); tqKind = k;
    $("moreTitle").textContent = k ? GG.TmGames.TITLE[k] : "More games";
    if (!k) return;
    const G = GG.TmGames, U = G.SETUP[k];
    if (change) savePrefs({ tq: { ...(prefs.tq || {}), [k]: { ...tqOf(k), ...change } } });
    $("tqpHint").textContent = U.hint; $("tqpAnswerField").hidden = !U.answer; if (U.answer) $("tqpAnswer").innerHTML = U.answer.map(([v, l]) => `<button data-v="${v}" type="button">${l}</button>`).join(""); $("tqpRegionField").hidden = !U.region; $("tqpWhatField").hidden = !U.what;
    if (!change) {
      $("tqpRounds").innerHTML = U.rounds.map(n => `<button data-v="${n}" type="button">${n}</button>`).join("");
      $("tqpWhat").innerHTML = (U.what || []).map(([v, l]) => `<button data-v="${v}" type="button">${l}</button>`).join("");
      $("tqpEra").innerHTML = G.ERAS.map(([v, l]) => `<button data-v="${v}" type="button">${l}</button>`).join("");
    }
    const c = tqOf(k), shown = () => { segSelect($("tqpAnswer"), c.answer); segSelect($("tqpRounds"), c.rounds); segSelect($("tqpEra"), c.era); segSelect($("tqpRegion"), c.region); segSelect($("tqpWhat"), c.what); };
    shown();
    try {
      // the choices that would give too few questions are greyed out
      const n = await G.count(k, c), few = async over => (await G.count(k, { ...c, ...over })) < G.MIN;
      for (const b of $("tqpEra").children) b.disabled = await few({ era: b.dataset.v });
      for (const b of $("tqpRegion").children) b.disabled = await few({ region: b.dataset.v });
      for (const b of $("tqpWhat").children) b.disabled = await few({ what: b.dataset.v });
      if (tqKind !== k) return;
      const all = U.rounds.filter(r => r <= n); // (the first length with more than there are plays them all)
      [...$("tqpRounds").children].forEach((b, i) => { b.disabled = i > all.length; });
      $("tqpStart").disabled = n < G.MIN;
      $("tqpHint").textContent = `${U.hint}${["year", "order", "bigger"].includes(k) ? "" : ` (${n} to choose from)`}`;
    } catch (e) { $("tqpHint").textContent = `${U.hint} Its questions didn't load: check your connection.`; }
  }
  document.querySelectorAll("#tabMore [data-tq]").forEach(b => { b.onclick = () => showTqPanel(b.dataset.tq); });
  [["tqpAnswer", "answer"], ["tqpRounds", "rounds"], ["tqpEra", "era"], ["tqpRegion", "region"], ["tqpWhat", "what"]].forEach(([id, key]) => $(id).addEventListener("click", e => {
    const b = e.target.closest("button"); if (b && !b.disabled) showTqPanel(tqKind, { [key]: b.dataset.v });
  }));
  $("tqpStart").onclick = async () => {
    const k = tqKind, c = tqOf(k); showTqPanel(null); showMorePanel(false);
    await openTimeMachine(); if (GG.TimeMachine.active()) GG.TmGames.start(k, c);
  };
  $("earthBack").onclick = () => openSetup();
  // Earth mode: save the big layers' files for offline (js/earth.js saveOffline); the button says how far it's got
  async function earthOfflineLabel() {
    const st = await GG.Earth.offlineStatus().catch(() => null);
    if (st && st.cache && st.total && st.have === st.total) { $("earthOfflineSub").textContent = "Saved: every layer works offline ✓"; $("earthOffline").disabled = true; }
  }
  $("earthOffline").onclick = async () => {
    if (!navigator.onLine) { toast("Connect to the internet to download Earth mode's layers.", 2600); return; }
    const b = $("earthOffline"), sub = $("earthOfflineSub"); b.disabled = true;
    try {
      const r = await GG.Earth.saveOffline((d, n) => { sub.textContent = `Downloading… ${Math.round(100 * d / n)}%`; });
      if (r.failed) { sub.textContent = `${r.failed} files didn't download: tap to try again`; b.disabled = false; } else earthOfflineLabel();
    } catch (e) { sub.textContent = "Offline saving isn't available in this browser"; b.disabled = false; }
  };
  $("layersBtn").addEventListener("click", () => earthOfflineLabel());
  // the card and the credit sit above the bar, whatever its height
  if (window.ResizeObserver) new ResizeObserver(() => $("mapwrap").style.setProperty("--tmh", $("tmBar").offsetHeight + "px")).observe($("tmBar"));
  // back to where it was opened from: Learn's History page, or (from one of its games) the More games list, or (from a
  // story) the list of timelines and stories
  $("tmExit").onclick = () => {
    const playing = !!GG.TimeMachine.game, from = GG.Timelines.story.from;
    GG.TimeMachine.leave(); setFold(!!prefs.earthFold); setBorders(prefs.borders !== false); hideLearnCard(); openSetup();
    if (playing) { section = "game"; $("moreBtn").click(); } else if (from === "list") backToStories(); else if (from !== "card") openLearn("history"); // (a country's card: Countries today)
  };
  GG.isDark = () => isDark();
  // ---------- History games (History_games.md, js/history.js): the game and what's in it, then Start ----------
  const hp = { topic: "people", game: "where", kind: "all", era: "all", region: "world", length: "10", mc: "off", level: "easy", ...(prefs.history || {}) };
  if (hp.mc !== "on") hp.mc = "off";
  const H_FIELDS = [["hGame", "game"], ["hLevel", "level"], ["hKind", "kind"], ["hEra", "era"], ["hRegion", "region"], ["hLength", "length"], ["hMC", "mc"]];
  // a grid of buttons with no empty grey cells: 4 options make a 2×2, 6 a 3×2
  const gridCols = n => (n === 4 ? 2 : n % 3 === 0 ? 3 : n <= 3 ? n : 4);
  async function showHistPanel(on) {
    $("histPanel").hidden = !on; showMoreList(!on);
    const T = GG.History.TOPICS[hp.topic];
    $("moreTitle").innerHTML = on ? `${T.title}<span class="beta">Beta</span>` : "More games";
    if (!on) return;
    const eras = GG.History.ERAS.filter(([v]) => !T.eras || T.eras.includes(v));
    if (!T.kinds.some(k => k[0] === hp.kind)) hp.kind = "all";
    if (!eras.some(e => e[0] === hp.era)) hp.era = "all";
    $("hWhichBtn").textContent = T.whichBtn;
    $("hKindLabel").textContent = T.kindLabel;
    $("hKind").innerHTML = T.kinds.map(([v, l]) => `<button data-v="${v}" type="button">${l}</button>`).join("");
    $("hEra").innerHTML = eras.map(([v, l]) => `<button data-v="${v}" type="button">${l}</button>`).join("");
    $("hKind").style.gridTemplateColumns = `repeat(${gridCols(T.kinds.length)}, 1fr)`;
    $("hEra").style.gridTemplateColumns = `repeat(${gridCols(eras.length)}, 1fr)`;
    $("hLevelField").hidden = !T.levels; photosLabel();
    $("hLevelHint").textContent = hp.level === "easy" ? "Famous" : "Obscure";
    H_FIELDS.forEach(([id, k]) => segSelect($(id), hp[k]));
    $("hPhotoBtn").hidden = !T.photo;
    if (hp.game === "photo" && !T.photo) { hp.game = "where"; segSelect($("hGame"), "where"); }
    $("hGame").style.gridTemplateColumns = T.photo ? "repeat(3, 1fr)" : "";
    $("hGameHint").textContent = hp.game === "where" ? T.where : hp.game === "photo" ? T.photoText : T.which;
    $("hAnswerField").hidden = hp.game !== "which";
    $("hMCHint").textContent = hp.mc === "on" ? "Choose from four answers." : "Type the answer.";
    // grey out the choices that would give too few (they stay readable, just can't be tapped)
    const cfgOf = over => ({ ...hp, ...over, box: (over.region || hp.region) === "world" ? null : REGIONS[over.region || hp.region].crop,
      level: T.levels ? (over.level || hp.level) : null });
    for (const [id, key] of [["hKind", "kind"], ["hEra", "era"], ["hRegion", "region"], ["hLevel", "level"]]) {
      if (key === "level" && !T.levels) continue;
      for (const b of $(id).querySelectorAll("button")) b.disabled = (await GG.History.count(cfgOf({ [key]: b.dataset.v }))) < GG.History.MIN;
    }
    const n = await GG.History.count(cfgOf({}));
    $("hLength").querySelectorAll("button").forEach(b => { b.disabled = b.dataset.v !== "all" && +b.dataset.v > n; });
    $("hStart").disabled = n < GG.History.MIN;
    $("hGameHint").textContent += ` (${n} to choose from)`;
  }
  // Landmarks: save every photo for offline (the user, 2026-12-22); without it, only the photos already seen are kept
  const PHOTOS_MB = 43; // (data/landmarks, all of it)
  let photosBusy = false;
  async function photosLabel() {
    $("hOffline").hidden = hp.topic !== "landmarks";
    if (hp.topic !== "landmarks" || photosBusy) return;
    const sub = $("hOfflineSub"), st = await GG.History.photoFiles().then(f => GG.Earth.offlineStatus(null, f)).catch(() => null);
    if (photosBusy) return;
    const all = st && st.cache && st.total && st.have === st.total;
    $("hOffline").disabled = !!all;
    sub.textContent = all ? "Saved: every photo works offline ✓" : st && st.have ? `${st.have} of ${st.total} saved (about ${Math.max(1, Math.round(PHOTOS_MB * (1 - st.have / st.total)))} MB to go)` : `Every landmark's photo, about ${PHOTOS_MB} MB`;
  }
  $("hOffline").onclick = async () => {
    if (photosBusy) return;
    if (!navigator.onLine) { toast("Connect to the internet to download the photos.", 2600); return; }
    const sub = $("hOfflineSub"); photosBusy = true; $("hOffline").disabled = true;
    let failed = 0, broke = false;
    try { failed = (await GG.Earth.saveOffline((d, n) => { sub.textContent = `Downloading… ${d} of ${n}`; }, null, await GG.History.photoFiles())).failed; } catch (e) { broke = true; }
    photosBusy = false; $("hOffline").disabled = false;
    if (broke) sub.textContent = "Offline saving isn't available in this browser";
    else if (failed) sub.textContent = `${failed} photos didn't download: tap to try again`;
    else photosLabel();
  };
  document.querySelectorAll("#tabMore [data-topic]").forEach(b => { b.onclick = () => { hp.topic = b.dataset.topic; showHistPanel(true); }; });
  H_FIELDS.forEach(([id, key]) => $(id).addEventListener("click", e => {
    const b = e.target.closest("button"); if (!b || b.disabled) return;
    hp[key] = b.dataset.v; showHistPanel(true);
  }));
  $("hStart").onclick = async () => {
    savePrefs({ history: { ...hp } });
    closeSetup(); closeInset(); showHistPanel(false); showMorePanel(false);
    await startHistory({ ...hp, box: hp.region === "world" ? null : REGIONS[hp.region].crop });
  };
  // a History game on the world map (its own rounds and scoring: js/history.js); built on Learning mode's map
  async function startHistory(cfg) {
    await startGame("explore", cfg.region, cfg.region === "world" ? pick.view : "flat", "world");
    S.mode = "hist";
    main.disputes = null; main.selDispute = null; showDspChip(); // (started as Learning mode: no disputed areas' dotted lines here)
    $("jumpbar").hidden = true; // (no continent bar in the History games)
    $("magBtn").hidden = true; $("clock").hidden = true;
    const ok = await GG.History.start(cfg, {
      main, toast,
      countryName: iso => { const c = geoWorld && geoWorld.byIso[iso]; return c ? c.name : ""; },
      home: () => goTo(cfg.region),
      // (the zoom used to be held still in these games; the user wanted to zoom in on the globe, 2026-11-18)
      lockZoom: () => {},
      unlockZoom: () => { clearTimeout(histLock); main.setCrop(cfg.region === "world" ? null : REGIONS[cfg.region].crop); },
      openMenu: () => { GG.History.stop(); openSetup(); },
    });
    if (!ok) { GG.History.stop(); S.mode = "explore"; show(); }
    setTopRow();
  }
  let histLock = null;

  // The menu: a small arrow near the bottom while the page has more below; a tap scrolls down (kept: the user, 2026-12-21)
  {
    const col = document.querySelector("#setup .mcol"), hint = document.createElement("button");
    hint.className = "scrollhint"; hint.type = "button"; hint.hidden = true; hint.setAttribute("aria-label", "Scroll down for more");
    hint.innerHTML = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>';
    $("setup").append(hint);
    const place = () => { const more = !$("setup").hidden && col.scrollHeight - col.scrollTop - col.clientHeight > 12; if (hint.hidden !== !more) hint.hidden = !more; };
    let queued = false;
    const later = () => { if (!queued) { queued = true; requestAnimationFrame(() => { queued = false; place(); }); } };
    col.addEventListener("scroll", later, { passive: true });
    window.addEventListener("resize", later);
    new MutationObserver(later).observe($("setup"), { subtree: true, childList: true, attributes: true, attributeFilter: ["hidden", "class"] });
    hint.onclick = () => col.scrollBy({ top: col.clientHeight * 0.7, behavior: "smooth" });
  }
  // Help: a short guide, its own page
  $("helpBtn").onclick = () => { menuPage = "help"; renderMenu(); };
  $("helpBack").onclick = () => { menuPage = "main"; renderMenu(); };

  // ---------- the phone's back button: it closes what's on top instead of leaving the app ----------
  // Chrome: a CloseWatcher takes the back press (no history entry, so no page-slide animation); each press
  // closes one thing and a new watcher goes in. Other browsers: a spare history entry does the same job.
  // Learning mode and Earth mode with nothing open: "Return to menu?", a button; a tap on it or another press goes there.
  // On the menu's main page, with nothing left to close: "Press back again to exit" (no new watcher or spare, so the next press leaves).
  // (Chrome limits watchers and history entries made without a tap, so a tap also puts one in.)
  function askMenu(on) {
    clearTimeout(askMenu.t); $("menuAsk").hidden = !on;
    if (on) { toast(null); askMenu.t = setTimeout(() => { $("menuAsk").hidden = true; }, 4000); }
  }
  $("menuAsk").onclick = () => openSetup();
  $("map").addEventListener("pointerdown", () => askMenu(false)); // (carrying on with the map: no, then)
  const shown = id => $(id) && !$(id).hidden;
  function backStep() {
    if (GG.Photo && GG.Photo.close()) return true; // (a photo, full screen)
    if (shown("pangea")) { GG.Pangea.close(); return true; }
    if (shown("stats")) { closeStats(); return true; }
    if (shown("results")) { $("reviewBtn").click(); return true; }
    if (shown("paused")) return true; // (paused: Resume or Give up)
    if (shown("setup")) {
      if (menuPage === "help") $("helpBack").click();
      else if (menuPage === "options") $("optBack").click();
      else if (menuPage === "more") $("moreBack").click();
      else if (menuPage === "games") $("stepBack").click();
      else if (section === "game" && pick.tab === "countries" && pick.country) { pick.country = null; pick.region = null; pick.data = "world"; renderMenu(); }
      else if (onLearn("countries") && pick.learnTab === "countries" && pick.learnCountry) { pick.learnCountry = null; renderMenu(); }
      else if (menuPage === "learn") $("learnBack").click();
      else return false; // the main page: "Press back again to exit"
      return true;
    }
    if (S.mode === "hist" && GG.History.back()) return true; // (the review: its map, its list, the summary)
    if (shown("inset")) { closeInset(); return true; }
    if (shown("layerPanel")) { GG.Earth.closePanel(); return true; }
    if (GG.TimeMachine && GG.TimeMachine.listOpen) { GG.TimeMachine.closeList(); return true; }
    if (shown("learnCard")) { $("lcClose").click(); return true; }
    if (shown("stBar")) { if (GG.Timelines.story.from === "list") $("tmExit").click(); else GG.Timelines.story.stop(); return true; } // a story: back to where it was opened
    if (GG.TmGames && GG.TmGames.back()) return true; // (the review of a time machine game: its map, its list, the score)
    if (GG.TimeMachine && GG.TimeMachine.active()) { $("tmExit").click(); return true; } // the time machine: its page in the menu
    if (shown("nameClose")) { closeName(); return true; }
    if (shown("worldBtn")) { $("worldBtn").click(); return true; }   // a country map in Learning mode: back to the world
    if (inPlay()) { pauseGame(); return true; }                                    // in a game: Pause
    // a finished game: the menu; Learning mode and Earth mode: asked first
    if ((S.mode !== "explore" && S.mode !== "earth") || shown("menuAsk")) openSetup(); else askMenu(true);
    return true;
  }
  const backNothing = () => {
    const t = $("menuToast"); t.textContent = "Press back again to exit"; t.hidden = false;
    clearTimeout(backNothing.t); backNothing.t = setTimeout(() => { t.hidden = true; }, 2000);
  };
  if ("CloseWatcher" in window) {
    let watcher = null;
    const arm = () => {
      if (watcher) return;
      try { watcher = new CloseWatcher(); } catch (e) { watcher = null; return; }
      watcher.onclose = () => { watcher = null; if (backStep()) arm(); else backNothing(); };
    };
    arm();
    document.addEventListener("pointerdown", arm, true);
    GG.testBack = () => (watcher ? (watcher.requestClose(), true) : false); // (tests: a back press)
  } else {
    let backSpare = false;
    const addSpare = () => { if (backSpare) return; backSpare = true; history.pushState({ gqBack: 1 }, ""); };
    document.addEventListener("pointerdown", addSpare, true);
    document.addEventListener("keydown", addSpare, true);
    window.addEventListener("popstate", () => {
      backSpare = false;
      if (backStep()) addSpare();
      else backNothing();
    });
  }

  // ---------- the start of Learning mode ("Discover"): a magnifying glass in the middle of the screen rushes towards
  // you; the map shows through its lens (magnified at first), and the rim passes out around the edges of the screen.
  // Order: the screen is covered (lens closed) and `whenShown` opens the Learning map behind it; once that's drawn,
  // the glass pops in with the new map in its lens, holds a moment, then rushes past. (Switching the map inside an
  // open lens made the globe jump.) Skipped for reduced motion.
  function magnifierIntro(whenShown) {
    if (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches) { whenShown(); return; }
    const old = document.querySelector(".magintro"); if (old) old.remove();
    const W = innerWidth, H = innerHeight, cx = W / 2, cy = H / 2;
    const r0 = Math.min(W, H) * 0.17, rEnd = Math.hypot(W, H) * 0.62 + r0; // lens radius at rest, and once it's past the corners
    const ns = "http://www.w3.org/2000/svg", el = document.createElement("div");
    el.className = "magintro"; el.setAttribute("aria-hidden", "true");
    el.innerHTML = `<svg xmlns="${ns}" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">
      <defs><mask id="magHole"><rect width="${W}" height="${H}" fill="#fff"/><circle id="magHoleC" cx="${cx}" cy="${cy}" r="0" fill="#000"/></mask></defs>
      <rect class="magshade" width="${W}" height="${H}" mask="url(#magHole)"/>
      <g id="magGlass" transform="translate(${cx} ${cy}) scale(.55)" style="opacity:0">
        <line class="maghandle" x1="${r0 * 0.74}" y1="${r0 * 0.74}" x2="${r0 * 1.62}" y2="${r0 * 1.62}"/>
        <circle class="magring" r="${r0}"/>
      </g></svg>`;
    document.body.appendChild(el);
    // no zooming while it plays: a pinch on the overlay zoomed the whole page (which then couldn't be undone), and the
    // map mustn't take gestures while it's scaled by CSS
    const block = e => e.preventDefault();
    ["wheel", "touchstart", "touchmove", "gesturestart", "gesturechange", "dblclick"].forEach(t => el.addEventListener(t, block, { passive: false }));
    main.locked = true;
    const hole = el.querySelector("#magHoleC"), glass = el.querySelector("#magGlass"), map = $("map");
    const ease = t => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2); // ease-in-out
    const set = (s, shadeA, glassA, lensOpen, zoom) => {
      hole.setAttribute("r", Math.max(0, r0 * s - 3) * lensOpen);
      glass.setAttribute("transform", `translate(${cx} ${cy}) scale(${s})`);
      el.querySelector(".magshade").style.opacity = shadeA; glass.style.opacity = glassA;
      map.style.transform = zoom > 1.001 ? `scale(${zoom})` : "";
    };
    const T_IN = 380, T_HOLD = 300, T_GO = 950;
    let t0 = null, holdFrom = null, goFrom = null; // (timed from animation frames, not performance.now())
    const frame = now => {
      if (t0 === null) t0 = now;
      const t = now - t0;
      if (t < T_IN) { const k = ease(t / T_IN); set(0.55 + 0.45 * k, 1, k, k, 1.35); requestAnimationFrame(frame); return; } // pops in
      if (holdFrom === null) { holdFrom = now; set(1, 1, 1, 1, 1.35); }                                                  // holds still
      if (goFrom === null) { if (now - holdFrom >= T_HOLD) goFrom = now; else { requestAnimationFrame(frame); return; } }
      const k = Math.min(1, (now - goFrom) / T_GO), e = k * k * (3 - 2 * k);                                             // rushes past
      set(Math.pow(rEnd / r0, Math.pow(e, 1.6)), 1 - Math.max(0, (e - 0.55) / 0.45), 1, 1, 1 + 0.35 * (1 - e));
      if (k < 1) requestAnimationFrame(frame); else { el.remove(); map.style.transform = ""; main.locked = false; }
    };
    set(0.55, 1, 0, 0, 1.35); // covered, lens closed
    // the map changes now, out of sight; the glass starts once it's drawn
    requestAnimationFrame(() => Promise.resolve(whenShown()).then(() => requestAnimationFrame(() => requestAnimationFrame(frame))));
  }

  // switch between the world and US states maps (US data loads the first time it's needed)
  async function useData(data) {
    if (isCountryMap(data) || isWorldSet(data)) await DATASETS[data].load();
    S.data = data;
    geo = geoFor(data);
    const style = isCountryMap(data) ? DATASETS[data].style : "patterson";
    main.setGeo(geo, style);
    if (insetView) insetView.setGeo(geo, style);
    GG.debug.geo = geo;
  }
  function startGame(mode, region, view, data = S.data, opts = {}) {
    if (GG.TimeMachine && GG.TimeMachine.active() && !tmStarting) GG.TimeMachine.leave(); // (any other game ends the time machine)
    if (main && main.overlay && S.mode !== "hist") main.overlay = null;
    if (GG.History && S.mode === "hist") { GG.History.stop(); clearTimeout(histLock); main.setCrop(null); }
    // Learning mode's whole UK & Ireland is the countries view (no county lines); counties come after "Focus on ..."
    if (mode === "explore" && (data === "uk" || data === "ukc") && (region === "uk" || region === "ukc")) { data = "ukn"; region = "ukn"; }
    // the historic counties are in Learning mode only: a game (e.g. a remembered one) uses the ceremonial counties
    if (mode !== "explore" && data === "uk") { data = "ukc"; region = region.replace(/^uk(?!c)/, "ukc"); }
    if (data !== S.data || !geo) {
      // another map: the last game's (still coloured: a given-up Asia all red) isn't shown while this one loads (the user,
      // 2026-12-21)
      Object.keys(state).forEach(k => delete state[k]); selected = null;
      $("mapwrap").classList.add("swapping");
      return useData(data).then(() => startGame(mode, region, view, data, opts)).finally(() => $("mapwrap").classList.remove("swapping"));
    }
    // a country map's own regions (England, Scotland...), or else the whole map
    if (isCountryMap(data)) { if (dataOfRegion(region) !== data) region = DATASETS[data].region; view = "flat"; }
    S.mode = mode; S.region = region; S.idle = !!opts.idle; // (idle: the map behind the menu at the start: nothing to play)
    S.list = !!opts.list; // (a timeline opened from the list of them)
    if (!opts.idle) noteRecent(data, region);
    if (!opts.idle) savePrefs({ game: { mode, region, data, cd: !!S.cd, ut: S.ut !== false, weak: !!S.weak, timer: !!S.timer, paceFind: S.paceFind || 5, paceName: S.paceName || 10 },
      ...(region === "world" && mode !== "explore" && mode !== "earth" ? { worldView: view } : {}) });
    // region games are cropped to the region (no jump bar there)
    main.setCrop(region === "world" ? null : REGIONS[region].crop);
    // (no map in Name the flags; no continent bar in the airport games, 2026-11-18)
    $("jumpbar").hidden = region !== "world" || mode === "nameflag" || isWorldSet(data);
    $("magBtn").hidden = true; // (the Magnifier chip is off the screen for now: the user, 2026-12-21; its code stays)
    // Earth mode (js/earth.js): its layers on the world map; the Borders chip is Earth mode's own country-borders switch
    // (off at first: see the chip's click); #mapwrap.earthmode lets the card fold (css)
    $("mapwrap").classList.toggle("earthmode", mode === "earth");
    if (mode === "earth") GG.Earth.enter(main);
    else if (main.earth) { GG.Earth.leave(main); setBorders(prefs.borders !== false); }
    if (mode === "explore" && S.magnify) setMag(false);
    $("viewBtn").hidden = region !== "world"; // no globe for region games
    // the Countries of 1914 / 1938 / 1960: that year's borders always show (without them it's one green shape), so no button
    $("bordersBtn").hidden = isHC();
    if (!tmStarting && mode !== "earth") setBorders(isHC() || prefs.borders !== false);
    $("worldBtn").hidden = !(mode === "explore" && isCountryMap(data)); // back from Focus on a country
    $("earthBack").hidden = mode !== "earth"; // Earth mode: back to the menu (its Earth tab)
    // counties -> the countries view (Ireland opened on its own goes back to the world map)
    $("worldBtn").textContent = (data === "uk" || data === "ukc") && !(/-ire$/.test(region) && !viewBefore.ukn) ? "‹ UK & Ireland" : "‹ World map";
    // Britain and Ireland's Learning map: switch between the two county sets
    // Britain and Ireland: the sources' credit lines (required by their licences), on the map in every UK game
    const ukMap = data === "uk" || data === "ukc" || data === "ukn", mapCredit = !ukMap && NEW_MAPS[data] && NEW_MAPS[data].credit;
    $("mapCredit").hidden = !ukMap && !mapCredit;
    if (mapCredit) $("mapCredit").innerHTML = esc(mapCredit).replace("OpenStreetMap contributors", '<a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a> contributors'); // (a country map's own source credit, where its licence asks: NEW_MAPS `credit`)
    if (ukMap) $("mapCredit").innerHTML = (data !== "ukc"
      ? 'Counties: <a href="https://www.county-borders.co.uk" target="_blank" rel="noopener">Historic County Borders Project</a>'
      : 'Contains OS data © Crown copyright and database right 2026 (<a href="https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/" target="_blank" rel="noopener">OGL</a>)') +
      '. Ireland © <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a> contributors. Flags: UK Flag Registry.';
    main.disputes = mode === "explore" ? mapDisputes(data) : null; // disputed territories: Learning mode only
    showDspChip();
    const ukLearn = mode === "explore" && (data === "uk" || data === "ukc");
    // (and the countries with two sets built by tools/build_country.py: Belgium's provinces and regions)
    const setLearn = mode === "explore" && !!SETS[data] && !!NEW_MAPS[data];
    $("setBtn").hidden = !ukLearn && !setLearn;
    if (ukLearn) $("setBtn").textContent = data === "uk" ? "Ceremonial counties" : "Historic counties";
    if (setLearn) $("setBtn").textContent = DATASETS[SETS[data].find(x => x !== data)].Nouns;
    if (main.mode !== view) { main.setMode(view); setViewButton(); }
    goTo(region, false);
    hideLearnCard(); askMenu(false);
    $("reviewBar").hidden = true; reviewSel = null;
    TLB.openFor(mode === "explore" && isCountryMap(data) ? data : null).then(() => showStoryBtn());
    showReserves();
    if (mode !== "nameflag") hideFlagGrid();
    if (mode === "explore" || mode === "earth") { Object.keys(state).forEach(k => delete state[k]); selected = null; startTime = 0; clearInterval(clockTimer); tickClock(); show(); } else newGame();
  }

  document.addEventListener("keydown", e => {
    if (e.key === "Escape") { if (e.defaultPrevented) return; e.preventDefault(); backStep(); return; } // (as the back button)
    if (pausedAt || !$("setup").hidden) return; // (the arrows: only in a game being played)
    if (e.key === "ArrowLeft") step(-1);
    if (e.key === "ArrowRight") step(1);
  });

  // ---------- start ----------
  async function start() {
    try {
      geo = geoWorld = await GG.loadGeo();
    } catch (err) {
      console.error(err);
      $("eyebrow").textContent = "Problem";
      $("target").textContent = "The map data didn't load. Check your connection and reload.";
      GG.splashDone();
      return;
    }
    // flat map is Patterson (chosen 2026-11-14); ?proj= still picks another style for testing
    const q = new URLSearchParams(location.search);
    const style = GG.FLAT_STYLES[q.get("proj")] ? q.get("proj") : "patterson";
    main = new GG.MapView($("map"), { geo, mode: "globe", flatStyle: style, getState, ownDispute, onTap: tap, onPoint, onDispute: (d, view, under) => { if (S.mode === "explore") { Object.keys(state).forEach(k => delete state[k]); showDisputeCard(d, under); main.selDispute = d; main.selGrey = null; redraw(); } },
      onGrey: (f) => {
        // (a country map's own grey areas with a card: `greyCards` on its row, as Cyprus's UK bases)
        const t = S.data === "world" ? TERRITORIES[f.id] : ((NEW_MAPS[S.data] || {}).greyCards || {})[f.id];
        if (S.mode !== "explore" || !t) return false;
        Object.keys(state).forEach(k => delete state[k]);
        const d = t[3] && ((main.disputes || []).find(x => x.id === t[3]) || disputesList.find(x => x.id === t[3]));
        if (d) { showDisputeCard(d); main.selDispute = d; main.selGrey = null; } else { showTerritoryCard(t); main.selDispute = null; main.selGrey = f.id; }
        redraw(); return true;
      },
      isTarget: c => c === target, isActive: inRegion, isOpen, showCapital, tlFill: c => TLB.fill(c),
      dotShown: c => (c.dot ? S.apDots || finished || !!state[c.iso] || apShown.has(c) : !TLB.ringless(c)) });
    main.lookAt(15, 25, 120, false);
    TLB.init({ main, geo: () => geo, mapKey: () => S.data, redraw, hideCard: hideLearnCard, esc, simpleCard });
    GG.Earth.init({ card: earthCard, cardMore: text => earthCardMore(text), hideCard: hideLearnCard, toast, setBorders });
    buildRegionButtons();
    GG.debug = { main, geo, startGame, preload: d => DATASETS[d].load(), inset: () => insetView,
      datasets: () => Object.keys(DATASETS).filter(isCountryMap).map(d => [d, DATASETS[d].region]), // (tests/: every country map)
      get geoUS() { return geos.us || null; }, get geoCA() { return geos.ca || null; },
      quiz: () => ({ order, total, target, state, twins: c => twinsOf(c) }) };
    setViewButton();
    // testing hooks: ?region=europe&view=flat starts that game; ?at=lon,lat,span and ?terrain=1 adjust the view
    if (q.get("tm")) { // testing hook: ?tm=<year> opens the time machine there (screenshots)
      const y = +q.get("tm");
      setTimeout(async () => { await openTimeMachine(); if (y) GG.TimeMachine.setYear(y); }, 300);
    } else if (REGIONS[q.get("region")] || q.get("view") || q.get("data")) {
      const region = REGIONS[q.get("region")] ? q.get("region") : "world";
      startGame("find", region, region === "world" ? q.get("view") || "globe" : "flat", isCountryMap(q.get("data")) ? q.get("data") : "world");
    } else {
      // the menu first (UX_PORT.md), over the world map with nothing to play; your settings as you left them
      if (prefs.borders === false) setBorders(false);
      if (prefs.terrain) setTerrainOn(true);
      const g = prefs.game || {};
      S.weak = !!g.weak; S.cd = !!g.cd; S.ut = g.ut !== false; S.timer = !!g.timer; S.paceFind = g.paceFind || 5; S.paceName = g.paceName || 10;
      const ready = startGame("explore", "world", prefs.worldView === "flat" ? "flat" : "globe", "world", { idle: true });
      Promise.resolve(ready).then(openSetup); // first screen: choose a game
    }
    if (q.get("terrain")) $("terrainBtn").click();
    if (q.get("at")) { const [lo, la, sp] = q.get("at").split(",").map(Number); main.lookAt(lo, la, sp, false); }
    GG.onSplashGone = () => { main.requestDraw(); if (resAfterSplash) { resAfterSplash = false; showReserves(); } };
    GG.splashDone();
    let lastW = main.w;
    window.addEventListener("resize", () => {
      main.resize();
      if (Math.abs(main.w - lastW) > 40) { lastW = main.w; goTo(S.region, false); }
      main.requestDraw();
      if (inset) { inset.resize(); inset.requestDraw(); }
    });
    window.matchMedia("(prefers-color-scheme: dark)").addEventListener("change", themeChanged);
  }
  start();
})();
