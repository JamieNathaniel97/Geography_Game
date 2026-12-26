// One map on a <canvas>: either a spinnable 3D globe or a flat world map, with pinch zoom,
// tap detection, and the tiny-country overlays (island ovals, rings, the Lesser Antilles bubble).
// Rectangular flat maps wrap around east-west, so there is no edge to get stuck at (Oceania).
(function () {
  const GG = (window.GG = window.GG || {});
  const RAD = Math.PI / 180, DEG = 180 / Math.PI;
  const MAX_K = 800;
  const smoothLine = d3.line().curve(d3.curveCatmullRomClosed);
  const squareLine = d3.line().curve(d3.curveLinearClosed); // an inset's tap area follows its square frame

  // Flat map styles. Rectangular ones wrap around and are cropped to 85N-60S (Antarctica isn't in the quiz).
  GG.FLAT_STYLES = {
    patterson: { name: "Patterson", factory: () => d3.geoPatterson(), raw: d3.geoPattersonRaw, wrap: true },
    miller: { name: "Miller", factory: () => d3.geoMiller(), raw: d3.geoMillerRaw, wrap: true },
    mercator: { name: "Mercator", factory: () => d3.geoMercator(), raw: d3.geoMercatorRaw, wrap: true },
    equirect: { name: "Plain grid", factory: () => d3.geoEquirectangular(), raw: d3.geoEquirectangularRaw, wrap: true },
    natural: { name: "Curved (old)", factory: () => d3.geoNaturalEarth1(), raw: d3.geoNaturalEarth1Raw, wrap: false },
    // the usual US map: Albers projection with Alaska and Hawaii as insets, fitted to the states themselves
    usa: { name: "US states", factory: () => d3.geoAlbersUsa(), wrap: false, fit: true },
    // Canada: Lambert conformal conic, as Statistics Canada draws it (standard parallels 49°N and 77°N)
    canada: { name: "Canada", factory: () => d3.geoConicConformal().parallels([49, 77]).rotate([91.87, 0]), wrap: false, fit: true },
    // Britain and Ireland: transverse Mercator centred on 2°W, like the Ordnance Survey's National Grid
    uk: { name: "Britain and Ireland", factory: () => d3.geoTransverseMercator().rotate([2, 0]), wrap: false, fit: true },
    // India: Lambert conformal conic, standard parallels 12°N and 28°N, centred on 80°E
    india: { name: "India", factory: () => d3.geoConicConformal().parallels([12, 28]).rotate([-80, 0]), wrap: false, fit: true },
    // China: Albers equal-area conic, standard parallels 25°N and 47°N, centred on 105°E
    china: { name: "China", factory: () => d3.geoConicEqualArea().parallels([25, 47]).rotate([-105, 0]), wrap: false, fit: true },
    // Argentina: transverse Mercator centred on 64°W (long and thin, 22°S to 55°S)
    argentina: { name: "Argentina", factory: () => d3.geoTransverseMercator().rotate([64, 0]), wrap: false, fit: true },
    // Nigeria: Lambert conformal conic, standard parallels 6°N and 12°N, centred on 8°E
    nigeria: { name: "Nigeria", factory: () => d3.geoConicConformal().parallels([6, 12]).rotate([-8, 0]), wrap: false, fit: true },
    // Spain: Lambert conformal conic, standard parallels 36°N and 43°N, centred on 3.5°W (the Canaries moved into an inset
    // by tools/build_es.py)
    spain: { name: "Spain", factory: () => d3.geoConicConformal().parallels([36, 43]).rotate([3.5, 0]), wrap: false, fit: true },
    // Italy: transverse Mercator centred on 12.5°E (Italy runs north–south)
    italy: { name: "Italy", factory: () => d3.geoTransverseMercator().rotate([-12.5, 0]), wrap: false, fit: true },
    // France: Lambert conformal conic (Lambert-93: standard parallels 44°N and 49°N, centred on 3°E)
    france: { name: "France", factory: () => d3.geoConicConformal().parallels([44, 49]).rotate([-3, 0]), wrap: false, fit: true },
    // Japan: Albers equal-area conic, standard parallels 30°N and 44°N, centred on 137°E (Okinawa in place, no inset)
    japan: { name: "Japan", factory: () => d3.geoConicEqualArea().parallels([30, 44]).rotate([-137, 0]), wrap: false, fit: true },
    // Germany: Lambert conformal conic, standard parallels 48.67°N and 53.67°N, centred on 10.5°E
    germany: { name: "Germany", factory: () => d3.geoConicConformal().parallels([48.67, 53.67]).rotate([-10.5, 0]), wrap: false, fit: true },
    // Brazil: Albers equal-area conic, standard parallels 2°S and 22°S, centred on 54°W
    brazil: { name: "Brazil", factory: () => d3.geoConicEqualArea().parallels([-2, -22]).rotate([54, 0]), wrap: false, fit: true },
    // Mexico: Lambert conformal conic, standard parallels 17.5°N and 29.5°N, centred on 102°W (INEGI's projection)
    mexico: { name: "Mexico", factory: () => d3.geoConicConformal().parallels([17.5, 29.5]).rotate([102, 0]), wrap: false, fit: true },
    // Australia: Albers equal-area conic, standard parallels 18°S and 36°S, centred on 132°E
    australia: { name: "Australia", factory: () => d3.geoConicEqualArea().parallels([-18, -36]).rotate([-132, 0]), wrap: false, fit: true },
    // Russia: Albers equal-area conic, standard parallels 52°N and 68°N, centred on 100°E (Kaliningrad to Chukotka)
    russia: { name: "Russia", factory: () => d3.geoConicEqualArea().parallels([52, 68]).rotate([-100, 0]), wrap: false, fit: true },
    // the overnight_v2 maps (tools/build_country.py)
    // Austria: Lambert conformal conic (MGI Austria Lambert: standard parallels 46°N and 49°N, centred on 13.33°E)
    austria: { name: "Austria", factory: () => d3.geoConicConformal().parallels([46, 49]).rotate([-13.33, 0]), wrap: false, fit: true },
    // Czechia: Lambert conformal conic, standard parallels 49°N and 50.5°N, centred on 15.5°E
    czechia: { name: "Czechia", factory: () => d3.geoConicConformal().parallels([49, 50.5]).rotate([-15.5, 0]), wrap: false, fit: true },
    // Poland: transverse Mercator centred on 19°E (PUWG 1992's meridian)
    poland: { name: "Poland", factory: () => d3.geoTransverseMercator().rotate([-19, 0]), wrap: false, fit: true },
    // the Netherlands: oblique stereographic centred on Amersfoort (5.39°E, 52.16°N), as the Dutch RD grid
    netherlands: { name: "Netherlands", factory: () => d3.geoStereographic().rotate([-5.39, -52.16]), wrap: false, fit: true },
    // Belgium: Lambert conformal conic (Belgian Lambert 2008: standard parallels 49.83°N and 51.17°N, centred on 4.36°E)
    belgium: { name: "Belgium", factory: () => d3.geoConicConformal().parallels([49.83, 51.17]).rotate([-4.36, 0]), wrap: false, fit: true },
    // the overnight_v3 maps
    // Sweden: transverse Mercator on 15°E (SWEREF 99 TM)
    sweden: { name: "Sweden", factory: () => d3.geoTransverseMercator().rotate([-15, 0]), wrap: false, fit: true },
    // South Africa: Albers equal-area conic, standard parallels 24°S and 33°S, centred on 25°E
    southafrica: { name: "South Africa", factory: () => d3.geoConicEqualArea().parallels([-24, -33]).rotate([-25, 0]), wrap: false, fit: true },
    // New Zealand: transverse Mercator on 173°E (NZTM2000); the Chatham Islands sit at 183.5°E, past the date line
    newzealand: { name: "New Zealand", factory: () => d3.geoTransverseMercator().rotate([-173, 0]), wrap: false, fit: true },
    // Portugal: transverse Mercator on 8.13°W (PT-TM06); the Azores and Madeira are moved into insets by the build
    portugal: { name: "Portugal", factory: () => d3.geoTransverseMercator().rotate([8.13, 0]), wrap: false, fit: true },
    // Colombia: transverse Mercator on 73°W (MAGNA-SIRGAS national origin)
    colombia: { name: "Colombia", factory: () => d3.geoTransverseMercator().rotate([73, 0]), wrap: false, fit: true },
    // Switzerland: Lambert conformal conic, standard parallels 45.8°N and 47.8°N, centred on 8.23°E (close to the Swiss grid)
    switzerland: { name: "Switzerland", factory: () => d3.geoConicConformal().parallels([45.8, 47.8]).rotate([-8.23, 0]), wrap: false, fit: true },
    // the overnight_v4 maps
    // Chile: transverse Mercator on 71°W (long and thin, 17°S to 56°S)
    chile: { name: "Chile", factory: () => d3.geoTransverseMercator().rotate([71, 0]), wrap: false, fit: true },
    // Peru: transverse Mercator on 75.5°W
    peru: { name: "Peru", factory: () => d3.geoTransverseMercator().rotate([75.5, 0]), wrap: false, fit: true },
    // South Korea: transverse Mercator on 127.5°E (the Korea 2000 central belt)
    southkorea: { name: "South Korea", factory: () => d3.geoTransverseMercator().rotate([-127.5, 0]), wrap: false, fit: true },
    // Malaysia: Mercator (near the equator; the peninsula and Borneo side by side)
    malaysia: { name: "Malaysia", factory: () => d3.geoMercator(), wrap: false, fit: true },
    // Egypt: Lambert conformal conic, standard parallels 24°N and 30°N, centred on 30.5°E
    egypt: { name: "Egypt", factory: () => d3.geoConicConformal().parallels([24, 30]).rotate([-30.5, 0]), wrap: false, fit: true },
    // the overnight_v5 maps
    // Estonia: Lambert conformal conic, standard parallels 58°N and 59.33°N, centred on 24°E (L-EST97)
    estonia: { name: "Estonia", factory: () => d3.geoConicConformal().parallels([58, 59.333]).rotate([-24, 0]), wrap: false, fit: true },
    // Lithuania: transverse Mercator on 24°E (LKS-94)
    lithuania: { name: "Lithuania", factory: () => d3.geoTransverseMercator().rotate([-24, 0]), wrap: false, fit: true },
    // Latvia: transverse Mercator on 24°E (LKS-92)
    latvia: { name: "Latvia", factory: () => d3.geoTransverseMercator().rotate([-24, 0]), wrap: false, fit: true },
    // Iceland: Lambert conformal conic, standard parallels 64.25°N and 65.75°N, centred on 19°W (ISN93)
    iceland: { name: "Iceland", factory: () => d3.geoConicConformal().parallels([64.25, 65.75]).rotate([19, 0]), wrap: false, fit: true },
    // Denmark: transverse Mercator on 11°E (Bornholm sits in an inset in the Kattegat)
    denmark: { name: "Denmark", factory: () => d3.geoTransverseMercator().rotate([-11, 0]), wrap: false, fit: true },
    // Finland: transverse Mercator on 27°E (ETRS-TM35FIN)
    finland: { name: "Finland", factory: () => d3.geoTransverseMercator().rotate([-27, 0]), wrap: false, fit: true },
    // Norway: transverse Mercator on 15°E (as UTM zone 33, Norway's national grid)
    norway: { name: "Norway", factory: () => d3.geoTransverseMercator().rotate([-15, 0]), wrap: false, fit: true },
    // the overnight_v6 maps
    // Hungary: transverse Mercator on 19°E
    hungary: { name: "Hungary", factory: () => d3.geoTransverseMercator().rotate([-19, 0]), wrap: false, fit: true },
    // Romania: stereographic centred on 25°E 46°N (as Stereo 70, Romania's national grid)
    romania: { name: "Romania", factory: () => d3.geoStereographic().rotate([-25, -46]), wrap: false, fit: true },
    // Greece: transverse Mercator on 24°E (as the Greek Grid, GGRS87)
    greece: { name: "Greece", factory: () => d3.geoTransverseMercator().rotate([-24, 0]), wrap: false, fit: true },
    // Ukraine: Lambert conformal conic on 31°E (standard parallels 46° and 51°N)
    ukraine: { name: "Ukraine", factory: () => d3.geoConicConformal().parallels([46, 51]).rotate([-31, 0]), wrap: false, fit: true },
    // Turkey: Lambert conformal conic on 35°E (standard parallels 37° and 41°N)
    turkey: { name: "Turkey", factory: () => d3.geoConicConformal().parallels([37, 41]).rotate([-35, 0]), wrap: false, fit: true },
    // the overnight_v7 maps
    // Pakistan: Lambert conformal conic on 69°E (standard parallels 27° and 35°N)
    pakistan: { name: "Pakistan", factory: () => d3.geoConicConformal().parallels([27, 35]).rotate([-69, 0]), wrap: false, fit: true },
    // Thailand: transverse Mercator on 101°E
    thailand: { name: "Thailand", factory: () => d3.geoTransverseMercator().rotate([-101, 0]), wrap: false, fit: true },
    // Vietnam: transverse Mercator on 106°E (as VN-2000's zone)
    vietnam: { name: "Vietnam", factory: () => d3.geoTransverseMercator().rotate([-106, 0]), wrap: false, fit: true },
    // the Philippines: transverse Mercator on 122°E
    philippines: { name: "Philippines", factory: () => d3.geoTransverseMercator().rotate([-122, 0]), wrap: false, fit: true },
    // Indonesia: Mercator centred on 118°E (as the national grid, the archipelago straddles the Equator)
    indonesia: { name: "Indonesia", factory: () => d3.geoMercator().rotate([-118, 0]), wrap: false, fit: true },
    // the overnight_v8 maps
    // Saudi Arabia: Lambert conformal conic on 45°E (standard parallels 18° and 29°N)
    saudi: { name: "Saudi Arabia", factory: () => d3.geoConicConformal().parallels([18, 29]).rotate([-45, 0]), wrap: false, fit: true },
    // Iran: Lambert conformal conic on 54°E (standard parallels 30° and 36°N)
    iran: { name: "Iran", factory: () => d3.geoConicConformal().parallels([30, 36]).rotate([-54, 0]), wrap: false, fit: true },
    // Ethiopia: transverse Mercator on 39°E (as UTM zone 37)
    ethiopia: { name: "Ethiopia", factory: () => d3.geoTransverseMercator().rotate([-39, 0]), wrap: false, fit: true },
    // Kenya: transverse Mercator on 38°E (as UTM zone 37)
    kenya: { name: "Kenya", factory: () => d3.geoTransverseMercator().rotate([-38, 0]), wrap: false, fit: true },
    // Morocco: Lambert conformal conic on 7°W (standard parallels 26° and 34°N), wide enough for Western Sahara
    morocco: { name: "Morocco", factory: () => d3.geoConicConformal().parallels([26, 34]).rotate([7, 0]), wrap: false, fit: true },
    // the overnight_v9 maps
    // Slovakia: transverse Mercator on 19.5°E
    slovakia: { name: "Slovakia", factory: () => d3.geoTransverseMercator().rotate([-19.5, 0]), wrap: false, fit: true },
    // Slovenia: transverse Mercator on 15°E (as its national grid, D96/TM)
    slovenia: { name: "Slovenia", factory: () => d3.geoTransverseMercator().rotate([-15, 0]), wrap: false, fit: true },
    // Bulgaria: Lambert conformal conic, parallels 42°N and 43°20′N (as its national grid, BGS2005)
    bulgaria: { name: "Bulgaria", factory: () => d3.geoConicConformal().parallels([42, 43.333]).rotate([-25.5, 0]), wrap: false, fit: true },
    // Croatia: transverse Mercator on 16.5°E (as its national grid, HTRS96/TM)
    croatia: { name: "Croatia", factory: () => d3.geoTransverseMercator().rotate([-16.5, 0]), wrap: false, fit: true },
    // Serbia: transverse Mercator on 21°E
    serbia: { name: "Serbia", factory: () => d3.geoTransverseMercator().rotate([-21, 0]), wrap: false, fit: true },
    // the overnight_v10 maps
    // Uruguay: transverse Mercator on 56°W
    uruguay: { name: "Uruguay", factory: () => d3.geoTransverseMercator().rotate([56, 0]), wrap: false, fit: true },
    // Bolivia: transverse Mercator on 64°W
    bolivia: { name: "Bolivia", factory: () => d3.geoTransverseMercator().rotate([64, 0]), wrap: false, fit: true },
    // Cuba: Lambert conformal conic, parallels 20°45′N and 22°45′N (as its national grid, Cuba Norte/Sur)
    cuba: { name: "Cuba", factory: () => d3.geoConicConformal().parallels([20.75, 22.75]).rotate([79.5, 0]), wrap: false, fit: true },
    // Ecuador: transverse Mercator on 80°W (the Galápagos moved into an inset)
    ecuador: { name: "Ecuador", factory: () => d3.geoTransverseMercator().rotate([80, 0]), wrap: false, fit: true },
    // Venezuela: transverse Mercator on 66°W
    venezuela: { name: "Venezuela", factory: () => d3.geoTransverseMercator().rotate([66, 0]), wrap: false, fit: true },
    // the overnight_v11 maps
    // Sri Lanka: transverse Mercator on 80.77°E (as its national grid, SLD99)
    srilanka: { name: "Sri Lanka", factory: () => d3.geoTransverseMercator().rotate([-80.77, 0]), wrap: false, fit: true },
    // Bangladesh: transverse Mercator on 90°E (as BTM, its national grid)
    bangladesh: { name: "Bangladesh", factory: () => d3.geoTransverseMercator().rotate([-90, 0]), wrap: false, fit: true },
    // Nepal: transverse Mercator on 84°E (as MUTM, its national grid)
    nepal: { name: "Nepal", factory: () => d3.geoTransverseMercator().rotate([-84, 0]), wrap: false, fit: true },
    // Uzbekistan: Lambert conformal conic, parallels 38°N and 44°N
    uzbekistan: { name: "Uzbekistan", factory: () => d3.geoConicConformal().parallels([38, 44]).rotate([-64, 0]), wrap: false, fit: true },
    // Kazakhstan: Lambert conformal conic, parallels 45°N and 51°N, centre 67°E
    kazakhstan: { name: "Kazakhstan", factory: () => d3.geoConicConformal().parallels([45, 51]).rotate([-67, 0]), wrap: false, fit: true },
    // the overnight_v12 maps
    // Tunisia: transverse Mercator on 9.5°E
    tunisia: { name: "Tunisia", factory: () => d3.geoTransverseMercator().rotate([-9.5, 0]), wrap: false, fit: true },
    // Ghana: transverse Mercator on 1°W (as the Ghana National Grid)
    ghana: { name: "Ghana", factory: () => d3.geoTransverseMercator().rotate([1, 0]), wrap: false, fit: true },
    // Tanzania: transverse Mercator on 35°E
    tanzania: { name: "Tanzania", factory: () => d3.geoTransverseMercator().rotate([-35, 0]), wrap: false, fit: true },
    // DR Congo: transverse Mercator on 23.5°E
    drcongo: { name: "DR Congo", factory: () => d3.geoTransverseMercator().rotate([-23.5, 0]), wrap: false, fit: true },
    // Algeria: Lambert conformal conic, parallels 24°N and 34°N, centre 3°E
    algeria: { name: "Algeria", factory: () => d3.geoConicConformal().parallels([24, 34]).rotate([-3, 0]), wrap: false, fit: true },
    // Belarus: transverse Mercator on 28°E
    belarus: { name: "Belarus", factory: () => d3.geoTransverseMercator().rotate([-28, 0]), wrap: false, fit: true },
    // North Macedonia: transverse Mercator on 21.7°E
    macedonia: { name: "North Macedonia", factory: () => d3.geoTransverseMercator().rotate([-21.7, 0]), wrap: false, fit: true },
    // Albania: transverse Mercator on 20°E
    albania: { name: "Albania", factory: () => d3.geoTransverseMercator().rotate([-20, 0]), wrap: false, fit: true },
    // Moldova: transverse Mercator on 28.5°E
    moldova: { name: "Moldova", factory: () => d3.geoTransverseMercator().rotate([-28.5, 0]), wrap: false, fit: true },
    // Bosnia and Herzegovina: transverse Mercator on 17.8°E
    bosnia: { name: "Bosnia and Herzegovina", factory: () => d3.geoTransverseMercator().rotate([-17.8, 0]), wrap: false, fit: true },
    // Armenia: transverse Mercator on 45°E
    armenia: { name: "Armenia", factory: () => d3.geoTransverseMercator().rotate([-45, 0]), wrap: false, fit: true },
    // Jordan: transverse Mercator on 36.5°E
    jordan: { name: "Jordan", factory: () => d3.geoTransverseMercator().rotate([-36.5, 0]), wrap: false, fit: true },
    // Georgia: transverse Mercator on 43.5°E
    georgia: { name: "Georgia", factory: () => d3.geoTransverseMercator().rotate([-43.5, 0]), wrap: false, fit: true },
    // Azerbaijan: transverse Mercator on 47.5°E
    azerbaijan: { name: "Azerbaijan", factory: () => d3.geoTransverseMercator().rotate([-47.5, 0]), wrap: false, fit: true },
    // Iraq: Lambert conformal conic, parallels 30°N and 36°N, centre 44°E
    iraq: { name: "Iraq", factory: () => d3.geoConicConformal().parallels([30, 36]).rotate([-44, 0]), wrap: false, fit: true },
    // the United Arab Emirates: transverse Mercator on 54.5°E
    uae: { name: "United Arab Emirates", factory: () => d3.geoTransverseMercator().rotate([-54.5, 0]), wrap: false, fit: true },
    // Oman: transverse Mercator on 56.5°E
    oman: { name: "Oman", factory: () => d3.geoTransverseMercator().rotate([-56.5, 0]), wrap: false, fit: true },
    // Costa Rica: transverse Mercator on 84.5°W
    costarica: { name: "Costa Rica", factory: () => d3.geoTransverseMercator().rotate([84.5, 0]), wrap: false, fit: true },
    // Honduras: transverse Mercator on 86.5°W
    honduras: { name: "Honduras", factory: () => d3.geoTransverseMercator().rotate([86.5, 0]), wrap: false, fit: true },
    // Guatemala: transverse Mercator on 90.3°W
    guatemala: { name: "Guatemala", factory: () => d3.geoTransverseMercator().rotate([90.3, 0]), wrap: false, fit: true },
    // the Dominican Republic: transverse Mercator on 70.3°W
    dominican: { name: "Dominican Republic", factory: () => d3.geoTransverseMercator().rotate([70.3, 0]), wrap: false, fit: true },
    // Panama: transverse Mercator on 80°W
    panama: { name: "Panama", factory: () => d3.geoTransverseMercator().rotate([80, 0]), wrap: false, fit: true },
    // Mozambique: transverse Mercator on 35°E
    mozambique: { name: "Mozambique", factory: () => d3.geoTransverseMercator().rotate([-35, 0]), wrap: false, fit: true },
    // Mongolia: Lambert conformal conic, parallels 42°N and 50°N, centre 103°E
    mongolia: { name: "Mongolia", factory: () => d3.geoConicConformal().parallels([42, 50]).rotate([-103, 0]), wrap: false, fit: true },
    // Côte d'Ivoire: transverse Mercator on 5.5°W
    ivorycoast: { name: "Côte d'Ivoire", factory: () => d3.geoTransverseMercator().rotate([5.5, 0]), wrap: false, fit: true },
    // Myanmar: transverse Mercator on 96°E
    myanmar: { name: "Myanmar", factory: () => d3.geoTransverseMercator().rotate([-96, 0]), wrap: false, fit: true },
    // Uganda: transverse Mercator on 32.3°E
    uganda: { name: "Uganda", factory: () => d3.geoTransverseMercator().rotate([-32.3, 0]), wrap: false, fit: true },
    // Zambia: transverse Mercator on 28°E
    zambia: { name: "Zambia", factory: () => d3.geoTransverseMercator().rotate([-28, 0]), wrap: false, fit: true },
    // Senegal: transverse Mercator on 14.5°W
    senegal: { name: "Senegal", factory: () => d3.geoTransverseMercator().rotate([14.5, 0]), wrap: false, fit: true },
    // Cameroon: transverse Mercator on 12.5°E
    cameroon: { name: "Cameroon", factory: () => d3.geoTransverseMercator().rotate([-12.5, 0]), wrap: false, fit: true },
    // Madagascar: transverse Mercator on 47°E
    madagascar: { name: "Madagascar", factory: () => d3.geoTransverseMercator().rotate([-47, 0]), wrap: false, fit: true },
    // Angola: transverse Mercator on 17.5°E
    angola: { name: "Angola", factory: () => d3.geoTransverseMercator().rotate([-17.5, 0]), wrap: false, fit: true },
    // Kyrgyzstan: transverse Mercator on 74.5°E
    kyrgyzstan: { name: "Kyrgyzstan", factory: () => d3.geoTransverseMercator().rotate([-74.5, 0]), wrap: false, fit: true },
    // Cambodia: transverse Mercator on 105°E
    cambodia: { name: "Cambodia", factory: () => d3.geoTransverseMercator().rotate([-105, 0]), wrap: false, fit: true },
    // Laos: transverse Mercator on 104°E
    laos: { name: "Laos", factory: () => d3.geoTransverseMercator().rotate([-104, 0]), wrap: false, fit: true },
    // Afghanistan: Lambert conformal conic, parallels 31°N and 37°N, centre 66.5°E
    afghanistan: { name: "Afghanistan", factory: () => d3.geoConicConformal().parallels([31, 37]).rotate([-66.5, 0]), wrap: false, fit: true },
    // Taiwan: transverse Mercator on 120.5°E
    taiwan: { name: "Taiwan", factory: () => d3.geoTransverseMercator().rotate([-120.5, 0]), wrap: false, fit: true },
    // El Salvador: transverse Mercator on 88.9°W
    elsalvador: { name: "El Salvador", factory: () => d3.geoTransverseMercator().rotate([88.9, 0]), wrap: false, fit: true },
    // Haiti: transverse Mercator on 72.7°W
    haiti: { name: "Haiti", factory: () => d3.geoTransverseMercator().rotate([72.7, 0]), wrap: false, fit: true },
    // Paraguay: transverse Mercator on 58°W
    paraguay: { name: "Paraguay", factory: () => d3.geoTransverseMercator().rotate([58, 0]), wrap: false, fit: true },
    // Nicaragua: transverse Mercator on 85°W
    nicaragua: { name: "Nicaragua", factory: () => d3.geoTransverseMercator().rotate([85, 0]), wrap: false, fit: true },
    // Papua New Guinea: transverse Mercator on 148°E
    png: { name: "Papua New Guinea", factory: () => d3.geoTransverseMercator().rotate([-148, 0]), wrap: false, fit: true },
    // Namibia: transverse Mercator on 18°E
    namibia: { name: "Namibia", factory: () => d3.geoTransverseMercator().rotate([-18, 0]), wrap: false, fit: true },
    // Zimbabwe: transverse Mercator on 29.8°E
    zimbabwe: { name: "Zimbabwe", factory: () => d3.geoTransverseMercator().rotate([-29.8, 0]), wrap: false, fit: true },
    // Rwanda: transverse Mercator on 29.9°E
    rwanda: { name: "Rwanda", factory: () => d3.geoTransverseMercator().rotate([-29.9, 0]), wrap: false, fit: true },
    // Sudan: transverse Mercator on 30°E
    sudan: { name: "Sudan", factory: () => d3.geoTransverseMercator().rotate([-30, 0]), wrap: false, fit: true },
    // Mali: transverse Mercator on 3.5°W
    mali: { name: "Mali", factory: () => d3.geoTransverseMercator().rotate([3.5, 0]), wrap: false, fit: true },
    // Mauritania: transverse Mercator on 10.5°W
    mauritania: { name: "Mauritania", factory: () => d3.geoTransverseMercator().rotate([10.5, 0]), wrap: false, fit: true },
    // Niger: transverse Mercator on 8.5°E
    niger: { name: "Niger", factory: () => d3.geoTransverseMercator().rotate([-8.5, 0]), wrap: false, fit: true },
    // Libya: transverse Mercator on 17.5°E
    libya: { name: "Libya", factory: () => d3.geoTransverseMercator().rotate([-17.5, 0]), wrap: false, fit: true },
    // Chad: transverse Mercator on 19°E
    chad: { name: "Chad", factory: () => d3.geoTransverseMercator().rotate([-19, 0]), wrap: false, fit: true },
    // Burkina Faso: transverse Mercator on 1.5°W
    burkina: { name: "Burkina Faso", factory: () => d3.geoTransverseMercator().rotate([1.5, 0]), wrap: false, fit: true },
    // Togo: transverse Mercator on 1°E
    togo: { name: "Togo", factory: () => d3.geoTransverseMercator().rotate([-1, 0]), wrap: false, fit: true },
    // Benin: transverse Mercator on 2.3°E
    benin: { name: "Benin", factory: () => d3.geoTransverseMercator().rotate([-2.3, 0]), wrap: false, fit: true },
    // Liberia: transverse Mercator on 9.4°W
    liberia: { name: "Liberia", factory: () => d3.geoTransverseMercator().rotate([9.4, 0]), wrap: false, fit: true },
    // The Gambia: transverse Mercator on 15.3°W
    gambia: { name: "The Gambia", factory: () => d3.geoTransverseMercator().rotate([15.3, 0]), wrap: false, fit: true },
    // Guinea-Bissau: transverse Mercator on 15°W
    guineabissau: { name: "Guinea-Bissau", factory: () => d3.geoTransverseMercator().rotate([15, 0]), wrap: false, fit: true },
    // Guinea: transverse Mercator on 11°W
    guinea: { name: "Guinea", factory: () => d3.geoTransverseMercator().rotate([11, 0]), wrap: false, fit: true },
    // Sierra Leone: transverse Mercator on 11.8°W
    sierraleone: { name: "Sierra Leone", factory: () => d3.geoTransverseMercator().rotate([11.8, 0]), wrap: false, fit: true },
    // Gabon: transverse Mercator on 11.7°E
    gabon: { name: "Gabon", factory: () => d3.geoTransverseMercator().rotate([-11.7, 0]), wrap: false, fit: true },
    // Equatorial Guinea: transverse Mercator on 9.5°E
    eqguinea: { name: "Equatorial Guinea", factory: () => d3.geoTransverseMercator().rotate([-9.5, 0]), wrap: false, fit: true },
    // Republic of the Congo: transverse Mercator on 15°E
    congo: { name: "Republic of the Congo", factory: () => d3.geoTransverseMercator().rotate([-15, 0]), wrap: false, fit: true },
    // Central African Republic: transverse Mercator on 21°E
    car: { name: "Central African Republic", factory: () => d3.geoTransverseMercator().rotate([-21, 0]), wrap: false, fit: true },
    // Burundi: transverse Mercator on 29.9°E
    burundi: { name: "Burundi", factory: () => d3.geoTransverseMercator().rotate([-29.9, 0]), wrap: false, fit: true },
    // Djibouti: transverse Mercator on 42.6°E
    djibouti: { name: "Djibouti", factory: () => d3.geoTransverseMercator().rotate([-42.6, 0]), wrap: false, fit: true },
    // Eritrea: transverse Mercator on 39.5°E
    eritrea: { name: "Eritrea", factory: () => d3.geoTransverseMercator().rotate([-39.5, 0]), wrap: false, fit: true },
    // Malawi: transverse Mercator on 34.3°E
    malawi: { name: "Malawi", factory: () => d3.geoTransverseMercator().rotate([-34.3, 0]), wrap: false, fit: true },
    // South Sudan: transverse Mercator on 30°E
    southsudan: { name: "South Sudan", factory: () => d3.geoTransverseMercator().rotate([-30, 0]), wrap: false, fit: true },
    // Somalia: transverse Mercator on 46°E
    somalia: { name: "Somalia", factory: () => d3.geoTransverseMercator().rotate([-46, 0]), wrap: false, fit: true },
    // Eswatini: transverse Mercator on 31.5°E
    eswatini: { name: "Eswatini", factory: () => d3.geoTransverseMercator().rotate([-31.5, 0]), wrap: false, fit: true },
    // Lesotho: transverse Mercator on 28.2°E
    lesotho: { name: "Lesotho", factory: () => d3.geoTransverseMercator().rotate([-28.2, 0]), wrap: false, fit: true },
    // Botswana: transverse Mercator on 24.5°E
    botswana: { name: "Botswana", factory: () => d3.geoTransverseMercator().rotate([-24.5, 0]), wrap: false, fit: true },
    // São Tomé and Príncipe: transverse Mercator on 7°E
    saotome: { name: "São Tomé and Príncipe", factory: () => d3.geoTransverseMercator().rotate([-7, 0]), wrap: false, fit: true },
    // Comoros: transverse Mercator on 43.9°E
    comoros: { name: "Comoros", factory: () => d3.geoTransverseMercator().rotate([-43.9, 0]), wrap: false, fit: true },
    // Cabo Verde: transverse Mercator on 24°W
    caboverde: { name: "Cabo Verde", factory: () => d3.geoTransverseMercator().rotate([24, 0]), wrap: false, fit: true },
    // Mauritius: transverse Mercator on 57.6°E
    mauritius: { name: "Mauritius", factory: () => d3.geoTransverseMercator().rotate([-57.6, 0]), wrap: false, fit: true },
    // Seychelles: transverse Mercator on 55.5°E
    seychelles: { name: "Seychelles", factory: () => d3.geoTransverseMercator().rotate([-55.5, 0]), wrap: false, fit: true },
    // Kuwait: transverse Mercator on 47.7°E
    kuwait: { name: "Kuwait", factory: () => d3.geoTransverseMercator().rotate([-47.7, 0]), wrap: false, fit: true },
    // Lebanon: transverse Mercator on 35.9°E
    lebanon: { name: "Lebanon", factory: () => d3.geoTransverseMercator().rotate([-35.9, 0]), wrap: false, fit: true },
    // Syria: transverse Mercator on 38.5°E
    syria: { name: "Syria", factory: () => d3.geoTransverseMercator().rotate([-38.5, 0]), wrap: false, fit: true },
    // Yemen: transverse Mercator on 47.5°E
    yemen: { name: "Yemen", factory: () => d3.geoTransverseMercator().rotate([-47.5, 0]), wrap: false, fit: true },
    // Israel: transverse Mercator on 35°E
    israel: { name: "Israel", factory: () => d3.geoTransverseMercator().rotate([-35.0, 0]), wrap: false, fit: true },
    // Palestine: transverse Mercator on 35°E
    palestine: { name: "Palestine", factory: () => d3.geoTransverseMercator().rotate([-35.0, 0]), wrap: false, fit: true },
    // Bhutan: transverse Mercator on 90.4°E
    bhutan: { name: "Bhutan", factory: () => d3.geoTransverseMercator().rotate([-90.4, 0]), wrap: false, fit: true },
    // Timor-Leste: transverse Mercator on 125.7°E
    timorleste: { name: "Timor-Leste", factory: () => d3.geoTransverseMercator().rotate([-125.7, 0]), wrap: false, fit: true },
    // Tajikistan: transverse Mercator on 71°E
    tajikistan: { name: "Tajikistan", factory: () => d3.geoTransverseMercator().rotate([-71.0, 0]), wrap: false, fit: true },
    // Turkmenistan: transverse Mercator on 59.4°E
    turkmenistan: { name: "Turkmenistan", factory: () => d3.geoTransverseMercator().rotate([-59.4, 0]), wrap: false, fit: true },
    // North Korea: transverse Mercator on 127.3°E
    northkorea: { name: "North Korea", factory: () => d3.geoTransverseMercator().rotate([-127.3, 0]), wrap: false, fit: true },
    // Luxembourg: transverse Mercator on 6.1°E
    luxembourg: { name: "Luxembourg", factory: () => d3.geoTransverseMercator().rotate([-6.1, 0]), wrap: false, fit: true },
    // Malta: transverse Mercator on 14.4°E
    malta: { name: "Malta", factory: () => d3.geoTransverseMercator().rotate([-14.4, 0]), wrap: false, fit: true },
    // Montenegro: transverse Mercator on 19.3°E
    montenegro: { name: "Montenegro", factory: () => d3.geoTransverseMercator().rotate([-19.3, 0]), wrap: false, fit: true },
    // Kosovo: transverse Mercator on 20.9°E
    kosovo: { name: "Kosovo", factory: () => d3.geoTransverseMercator().rotate([-20.9, 0]), wrap: false, fit: true },
    // Cyprus: transverse Mercator on 33.3°E
    cyprus: { name: "Cyprus", factory: () => d3.geoTransverseMercator().rotate([-33.3, 0]), wrap: false, fit: true },
    // Liechtenstein: transverse Mercator on 9.55°E
    liechtenstein: { name: "Liechtenstein", factory: () => d3.geoTransverseMercator().rotate([-9.55, 0]), wrap: false, fit: true },
    // Andorra: transverse Mercator on 1.57°E
    andorra: { name: "Andorra", factory: () => d3.geoTransverseMercator().rotate([-1.57, 0]), wrap: false, fit: true },
    // San Marino: transverse Mercator on 12.46°E
    sanmarino: { name: "San Marino", factory: () => d3.geoTransverseMercator().rotate([-12.46, 0]), wrap: false, fit: true },
    // Bahrain: transverse Mercator on 50.55°E
    bahrain: { name: "Bahrain", factory: () => d3.geoTransverseMercator().rotate([-50.55, 0]), wrap: false, fit: true },
    // Qatar: transverse Mercator on 51.2°E
    qatar: { name: "Qatar", factory: () => d3.geoTransverseMercator().rotate([-51.2, 0]), wrap: false, fit: true },
    // Brunei: transverse Mercator on 114.7°E
    brunei: { name: "Brunei", factory: () => d3.geoTransverseMercator().rotate([-114.7, 0]), wrap: false, fit: true },
    // Singapore: transverse Mercator on 103.82°E
    singapore: { name: "Singapore", factory: () => d3.geoTransverseMercator().rotate([-103.82, 0]), wrap: false, fit: true },
    // the Maldives: transverse Mercator on 73.2°E
    maldives: { name: "Maldives", factory: () => d3.geoTransverseMercator().rotate([-73.2, 0]), wrap: false, fit: true },
    // Monaco: transverse Mercator on 7.42°E
    monaco: { name: "Monaco", factory: () => d3.geoTransverseMercator().rotate([-7.42, 0]), wrap: false, fit: true },
    // Vatican City: transverse Mercator on 12.452°E
    vatican: { name: "Vatican City", factory: () => d3.geoTransverseMercator().rotate([-12.452, 0]), wrap: false, fit: true },
    // Suriname: transverse Mercator on 55.8°W
    suriname: { name: "Suriname", factory: () => d3.geoTransverseMercator().rotate([55.8, 0]), wrap: false, fit: true },
    // Guyana: transverse Mercator on 59°W
    guyana: { name: "Guyana", factory: () => d3.geoTransverseMercator().rotate([59.0, 0]), wrap: false, fit: true },
    // Belize: transverse Mercator on 88.5°W
    belize: { name: "Belize", factory: () => d3.geoTransverseMercator().rotate([88.5, 0]), wrap: false, fit: true },
    // Jamaica: transverse Mercator on 77.3°W
    jamaica: { name: "Jamaica", factory: () => d3.geoTransverseMercator().rotate([77.3, 0]), wrap: false, fit: true },
    // Trinidad and Tobago: transverse Mercator on 61.25°W
    trinidad: { name: "Trinidad and Tobago", factory: () => d3.geoTransverseMercator().rotate([61.25, 0]), wrap: false, fit: true },
    // the Bahamas: transverse Mercator on 76°W
    bahamas: { name: "The Bahamas", factory: () => d3.geoTransverseMercator().rotate([76.0, 0]), wrap: false, fit: true },
    // Barbados: transverse Mercator on 59.55°W
    barbados: { name: "Barbados", factory: () => d3.geoTransverseMercator().rotate([59.55, 0]), wrap: false, fit: true },
    // Grenada: transverse Mercator on 61.6°W
    grenada: { name: "Grenada", factory: () => d3.geoTransverseMercator().rotate([61.6, 0]), wrap: false, fit: true },
    // Dominica: transverse Mercator on 61.35°W
    dominica: { name: "Dominica", factory: () => d3.geoTransverseMercator().rotate([61.35, 0]), wrap: false, fit: true },
    // Saint Lucia: transverse Mercator on 60.97°W
    stlucia: { name: "Saint Lucia", factory: () => d3.geoTransverseMercator().rotate([60.97, 0]), wrap: false, fit: true },
    // Saint Vincent and the Grenadines: transverse Mercator on 61.25°W
    stvincent: { name: "Saint Vincent and the Grenadines", factory: () => d3.geoTransverseMercator().rotate([61.25, 0]), wrap: false, fit: true },
    // Saint Kitts and Nevis: transverse Mercator on 62.7°W
    stkitts: { name: "Saint Kitts and Nevis", factory: () => d3.geoTransverseMercator().rotate([62.7, 0]), wrap: false, fit: true },
    // Antigua and Barbuda: transverse Mercator on 61.9°W
    antigua: { name: "Antigua and Barbuda", factory: () => d3.geoTransverseMercator().rotate([61.9, 0]), wrap: false, fit: true },
    // Samoa: transverse Mercator on 172.1°W
    samoa: { name: "Samoa", factory: () => d3.geoTransverseMercator().rotate([172.1, 0]), wrap: false, fit: true },
    // Tonga: transverse Mercator on 174.8°W
    tonga: { name: "Tonga", factory: () => d3.geoTransverseMercator().rotate([174.8, 0]), wrap: false, fit: true },
    // Vanuatu: transverse Mercator on 168.5°E
    vanuatu: { name: "Vanuatu", factory: () => d3.geoTransverseMercator().rotate([-168.5, 0]), wrap: false, fit: true },
    // Solomon Islands: transverse Mercator on 159.8°E
    solomons: { name: "Solomon Islands", factory: () => d3.geoTransverseMercator().rotate([-159.8, 0]), wrap: false, fit: true },
    // Fiji: transverse Mercator on 179.2°E (across the 180th meridian)
    fiji: { name: "Fiji", factory: () => d3.geoTransverseMercator().rotate([-179.2, 0]), wrap: false, fit: true },
    // Nauru: transverse Mercator on 166.93°E
    nauru: { name: "Nauru", factory: () => d3.geoTransverseMercator().rotate([-166.93, 0]), wrap: false, fit: true },
    // Tuvalu: transverse Mercator on 178°E
    tuvalu: { name: "Tuvalu", factory: () => d3.geoTransverseMercator().rotate([-178.0, 0]), wrap: false, fit: true },
    // Palau: transverse Mercator on 134.4°E
    palau: { name: "Palau", factory: () => d3.geoTransverseMercator().rotate([-134.4, 0]), wrap: false, fit: true },
    // Micronesia: transverse Mercator on 150.6°E
    micronesia: { name: "Micronesia", factory: () => d3.geoTransverseMercator().rotate([-150.6, 0]), wrap: false, fit: true },
    // the Marshall Islands: transverse Mercator on 166.6°E
    marshalls: { name: "Marshall Islands", factory: () => d3.geoTransverseMercator().rotate([-166.6, 0]), wrap: false, fit: true,
      also: [[166.64, 20.1]] }, // (and Wake Island, claimed: its ring was above the top of the screen; the user, 2026-12-22)
    // Kiribati: transverse Mercator on 186°E (174°W, across the 180th meridian)
    kiribati: { name: "Kiribati", factory: () => d3.geoTransverseMercator().rotate([-189.5, 0]), wrap: false, fit: true },
  };
  const NORTH = 85, SOUTH = -60, CURVED_CENTRE = 10;
  const SEA_REACH = 12;                                            // px: how far out to sea a tap still counts for the nearest country
  const LINE_REACH = 16;                                           // px: how far from a river a tap still counts for it (the Rivers games)
  const WATER_REACH = 24, WATER_SURE = 20;                         // px: how far from a lake or strait a tap still counts for it, and for the one asked (see waterAt)
  const RING_MAX = 36;
  const SPECK = 12;                                                 // px: a timeline's change smaller than this gets a ring
  const DSP_RING = 8, DSP_SEA_REACH = 16, SMALL_DSP = 10;           // px: a dispute's ring's radius; its reach over the sea; an area this small gets a ring                                              // px
  // ring diameter: 22 px when the country is a dot, growing to 36 px; the whole ring is the tap area
  const ringSize = px => Math.min(RING_MAX, Math.max(22, px * 1.5 + 18));
  // d3-zoom's own rule for keeping the view inside translateExtent, one axis at a time: how far the map may be moved,
  // [least, most] (a map smaller than the screen stays in the middle: both the same)
  function panRange(k, size, a, b) {
    const lo = size - k * b, hi = -k * a;
    return lo > hi ? [(lo + hi) / 2, (lo + hi) / 2] : [lo, hi];
  }
  // The terrain is a colour laid over the land, clear where it's flat and thicker the darker the shaded relief is there:
  // black in the light theme (the same sum as multiplying by the relief), a pale light on the slopes in the dark one, as
  // shadows on land that's nearly black hardly showed. Laid on plainly: the canvas's blend modes ("multiply" and the
  // like) draw nothing at all on the user's phone (2026-12-23), so nothing in the app may use them. [r, g, b, how strongly]
  const INKS = [[0, 0, 0, 1], [216, 205, 172, 2]].map(([r, g, b, n]) => ({ rgb: [r, g, b], gl: [r / 255, g / 255, b / 255, n],
    a: Uint8Array.from({ length: 256 }, (_, v) => Math.round(255 * (1 - (v / 255) ** n))) })); // (a: each grey's alpha)
  const COVER_GAP = 8, REACH = 0.4, REACH_GAP = 16; // (px; of the map's width; px: see constrain and reachBox)

  const p_scaled = (p, k) => { const out = new Path2D(); out.addPath(p, new DOMMatrix([k, 0, 0, k, 0, 0])); return out; };
  GG.MapView = class MapView {
    // opts: { geo, mode: 'globe'|'flat', flatStyle, getState(c), onTap(c, view), onPoint(view,x,y), isTarget(c), borders }
    constructor(canvas, opts) {
      this.canvas = canvas;
      this.ctx = canvas.getContext("2d");
      this.geo = opts.geo;
      this.opts = opts;
      this.mode = opts.mode || "globe";
      this.styleKey = opts.flatStyle || "patterson";
      this.borders = opts.borders !== false;
      this.moving = false;
      this.t = d3.zoomIdentity;
      this.hits = { islands: [], bubbles: [], rings: [] }; // filled in by each draw
      this.readColours();
      this.crop = null;
      this.zoom = d3.zoom().scaleExtent([1, MAX_K]).clickDistance(8)
        // d3's usual filter, and nothing at all while `locked` (the Discover magnifying glass is playing)
        .filter(e => !this.locked && (!e.ctrlKey || e.type === "wheel") && !e.button)
        .constrain((t, extent, te) => this.constrain(t, extent, te))
        // only switch to the lighter outlines once the view really moves, so a plain tap
        // (which also starts a zoom gesture) never drops the detail
        .on("start", () => { clearTimeout(this.settle); if (!this.moving) { this.spinLevel = spinLevel(); } })
        .on("zoom", e => {
          const a = this.t, b = e.transform;
          if (a.x !== b.x || a.y !== b.y || a.k !== b.k) this.moving = true;
          this.t = b; this.requestDraw();
        })
        .on("end", () => { clearTimeout(this.settle); this.settle = setTimeout(() => { this.moving = false; spinSave(); this.requestDraw(); }, 140); });
      this.sel = d3.select(canvas).call(this.zoom).on("dblclick.zoom", null);
      canvas.addEventListener("click", e => this.handleClick(e));
      // redraw at the right size whenever the canvas changes size (e.g. the jump bar is hidden in region
      // games): otherwise the picture is stretched and taps land in the wrong place
      if (window.ResizeObserver) {
        new ResizeObserver(() => {
          const r = { width: canvas.clientWidth, height: canvas.clientHeight };
          if (Math.abs(r.width - this.w) > 0.5 || Math.abs(r.height - this.h) > 0.5) { this.resize(); this.requestDraw(); }
        }).observe(canvas);
      }
      this.resize();
    }

    readColours() {
      this.hatch = null; // (made again in the new colours)
      const cs = getComputedStyle(document.documentElement), v = n => cs.getPropertyValue(n).trim();
      this.col = { bg: v("--bg"), sea: v("--sea"), land: v("--land"), play: v("--play"), border: v("--border"), coast: v("--coast"),
        terr: v("--terr"), terr2: d3.color(v("--terr")).darker(0.45).formatHex(), good: v("--good"), bad: v("--bad"), goodSel: v("--good-sel"), badSel: v("--bad-sel"), flash: v("--flash"), marker: v("--marker"),
        panel: v("--panel"), fg: v("--fg"), halo: v("--halo"), off: v("--off"), sel: v("--sel"), capital: v("--capital"), unformed: v("--unformed"), reserve: v("--reserve"), hist: v("--hist"),
        lakepart: v("--lakepart"), dark: d3.lab(v("--land")).l < 50 };
    }

    // ----- size and projections -----
    resize() {
      // the layout size: a CSS transform (the magnifying glass scales the map) mustn't change it, or taps miss
      const r = { width: this.canvas.clientWidth, height: this.canvas.clientHeight };
      // a height-only change while an answer box has focus (a phone's keyboard opening for a typed answer): keep the
      // same place in the middle at the same scale, so the map doesn't jump away (the user, 2026-12-12). Only then: other
      // height changes (the Learning card, the bars) keep the old behaviour, which the map tests rely on
      const typing = document.activeElement && /^(INPUT|TEXTAREA)$/.test(document.activeElement.tagName) && document.activeElement.type !== "range";
      const keep = typing && this.t && this.R0 && Math.abs(Math.max(50, r.width) - this.w) < 0.5 && Math.abs(Math.max(50, r.height) - this.h) >= 0.5
        ? { mode: this.mode, p: this.t.invert([this.w / 2, this.h / 2]), c: this.centre(), ppd: this.pxPerDeg(), k: this.t.k } : null;
      this.w = Math.max(50, r.width); this.h = Math.max(50, r.height);
      this.dpr = Math.min(window.devicePixelRatio || 1, 2.5);
      this.canvas.width = Math.round(this.w * this.dpr); this.canvas.height = Math.round(this.h * this.dpr);
      // the flat map's size depends only on the width, so height-only changes (a phone's address bar
      // sliding in and out) keep the prepared paths and terrain
      if (this.w !== this.builtW) { this.buildFlat(); this.builtW = this.w; }
      this.R0 = Math.min(this.w, this.h) * 0.44;
      this.globe = d3.geoOrthographic().clipAngle(90).precision(0.3);
      this.zoom.extent([[0, 0], [this.w, this.h]]);
      this.applyMode();
      if (keep && keep.mode === this.mode) {
        if (this.mode === "flat") this.setTransform(d3.zoomIdentity.translate(this.w / 2 - keep.k * keep.p[0], this.h / 2 - keep.k * keep.p[1]).scale(keep.k), false);
        else this.setTransform(this.globeTransform(keep.c[0], keep.c[1], keep.ppd / (this.R0 * RAD)), false);
      } else if (this.mode === "flat" && (this.style.fit || this.crop) && this.t && !this.canvas.__zooming) { // (d3: no gesture under way)
        // a country map, or a region's, keeps to its limits (in the middle, if it's smaller than the screen): it was placed before the bars had
        // their final size, so it opened too high and jumped at the first touch
        const c = this.constrain(this.t, [[0, 0], [this.w, this.h]], this.zoom.translateExtent());
        if (c.x !== this.t.x || c.y !== this.t.y) this.setTransform(c, false);
      }
    }

    // flat base projection at zoom 1: the whole world is exactly the screen width
    buildFlat() {
      const st = (this.style = GG.FLAT_STYLES[this.styleKey] || GG.FLAT_STYLES.patterson);
      this.wrap = st.wrap;
      this.flatCentre = st.wrap ? 0 : CURVED_CENTRE;
      if (st.wrap) {
        const unit = st.factory().scale(1).translate([0, 0]).precision(0.2);
        const s = this.w / (2 * unit([179.999999, 0])[0]);
        const p = st.factory().scale(s).translate([this.w / 2, 0]).precision(0.2);
        const top = p([0, NORTH])[1], bottom = p([0, SOUTH])[1];
        p.translate([this.w / 2, -top]).clipExtent([[-1, 0], [this.w + 1, bottom - top]]);
        this.flat = p; this.BW = this.w; this.BH = bottom - top;
      } else if (st.fit) {
        // fitted to the map's own shapes (US states): the shapes fill the width with a small margin
        // (and round the insets' frames, wider than the islands in them: Temotu's ran off the screen; and the style's `also`)
        const more = [...(this.geo.frames || []), ...this.geo.countries.flatMap(c => [c.shape, ...(c.isles || [])].filter(s => s && s.square).map(s => s.ring)), st.also || []].flat();
        const fc = { type: "FeatureCollection", features: this.geo.f50.filter(f => f.c) }, pad = this.w * 0.03;
        if (more.length) fc.features = [...fc.features, { type: "Feature", properties: {}, geometry: { type: "MultiPoint", coordinates: more } }];
        this.flat = st.factory().fitWidth(this.w - 2 * pad, fc);
        const tr = this.flat.translate();
        this.flat.translate([tr[0] + pad, tr[1] + pad]);
        const b = d3.geoPath(this.flat).bounds(fc);
        this.BW = this.w; this.BH = b[1][1] + pad;
      } else {
        this.flat = st.factory().rotate([-CURVED_CENTRE, 0]).fitWidth(this.w, { type: "Sphere" });
        const b = d3.geoPath(this.flat).bounds({ type: "Sphere" });
        this.BW = b[1][0]; this.BH = b[1][1];
      }
      this.flatPaths = null; // rebuilt lazily
      this.flatRelief = null;
      this.tileCache = null;
    }

    // ----- terrain -----
    setTerrain(on) {
      this.terrain = on;
      if (on && !this.relief) {
        // (the picture didn't load: tried again, less and less often, while Terrain is on. It used to switch itself off
        // without a word, the button still showing it on)
        GG.loadRelief().then(r => { this.relief = r; this.reliefWait = 0; this.requestDraw(); }).catch(() => {
          this.reliefWait = Math.min(60000, (this.reliefWait || 1000) * 2);
          clearTimeout(this.reliefAgain);
          this.reliefAgain = setTimeout(() => { if (this.terrain && !this.relief) this.setTerrain(true); }, this.reliefWait);
        });
      }
      this.requestDraw();
    }
    // the terrain's colour for the theme (INKS), and a canvas of grey relief turned into it
    ink() { return INKS[this.col.dark ? 1 : 0]; }
    inkOn(cv) {
      const cx = cv.getContext("2d"), im = cx.getImageData(0, 0, cv.width, cv.height), d = im.data, { rgb: [r, g, b], a } = this.ink();
      for (let i = 0; i < d.length; i += 4) { d[i + 3] = a[d[i]]; d[i] = r; d[i + 1] = g; d[i + 2] = b; }
      cx.putImageData(im, 0, 0);
      return cv;
    }
    // the dark theme's terrain is bright where it's steep, and the borders were lost on it: a dark edge under them
    underBorders(path, k) {
      if (!this.col.dark || !this.terrain || !this.relief) return;
      const ctx = this.ctx;
      ctx.save(); ctx.strokeStyle = "rgba(8,16,18,.6)"; ctx.lineWidth = 2.4 / k; ctx.lineJoin = "round"; ctx.stroke(path); ctx.restore();
    }
    // the relief re-drawn into the flat map's own shape once, row by row (Patterson is cylindrical:
    // each map row is one latitude, and longitude runs evenly across)
    buildFlatRelief() {
      const r = this.relief, TW = Math.min(4096, Math.round(this.BW * 6)), TH = Math.round(TW * this.BH / this.BW);
      const cv = document.createElement("canvas"); cv.width = TW; cv.height = TH;
      const cx = cv.getContext("2d");
      for (let y = 0; y < TH; y++) {
        const ll = this.flat.invert([this.BW / 2, (y + 0.5) * this.BH / TH]);
        const sy = Math.max(0, Math.min(r.h - 1, Math.floor((90 - ll[1]) / 180 * r.h)));
        cx.drawImage(r.img, 0, sy, r.w, 1, 0, y, TW, 1);
      }
      this.flatRelief = this.inkOn(cv);
    }
    // Terrain on one copy of the flat map. Zoomed out it uses the whole-world image; zoomed in it adds
    // sharper 512 px tiles for just the area on screen (loaded as needed). Both are stacked on a
    // screen-sized layer first, then laid on the map once, so the shading never doubles up.
    drawFlatRelief(dx) {
      const ctx = this.ctx, t = this.t, dpr = this.dpr, ox = t.x + dx;
      if (!this.glRelief && GG.glRaster && GG.glRaster.coming(this.reliefPic())) return; // (the graphics card is getting ready: a moment)
      if (this.glRelief) { // (drawn on the graphics card for the whole screen: this copy's part of it)
        const W = this.canvas.width, H = this.canvas.height;
        const x0 = Math.max(0, Math.floor(ox * dpr)), x1 = Math.min(W, Math.ceil((ox + this.BW * t.k) * dpr));
        const y0 = Math.max(0, Math.floor(t.y * dpr)), y1 = Math.min(H, Math.ceil((t.y + this.BH * t.k) * dpr));
        if (x1 <= x0 || y1 <= y0) return;
        ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
        ctx.drawImage(this.glRelief, x0, y0, x1 - x0, y1 - y0, x0, y0, x1 - x0, y1 - y0);
        ctx.restore();
        return;
      }
      if (this.inkFor !== this.ink()) { this.inkFor = this.ink(); this.flatRelief = this.tileCache = null; } // (the theme changed)
      if (!this.flatRelief) this.buildFlatRelief();
      const toMap = c => c.setTransform(dpr * t.k, 0, 0, dpr * t.k, dpr * ox, dpr * t.y);
      const lvl = this.tileLevel();
      if (!lvl) { toMap(ctx); ctx.drawImage(this.flatRelief, 0, 0, this.BW, this.BH); return; }
      const W = this.canvas.width, H = this.canvas.height;
      if (!this.reliefLayer || this.reliefLayer.width !== W || this.reliefLayer.height !== H) {
        this.reliefLayer = document.createElement("canvas"); this.reliefLayer.width = W; this.reliefLayer.height = H;
      }
      const rc = this.reliefLayer.getContext("2d");
      rc.setTransform(1, 0, 0, 1, 0, 0); rc.clearRect(0, 0, W, H);
      toMap(rc);
      rc.save(); rc.beginPath(); rc.rect(0, 0, this.BW, this.BH); rc.clip();
      rc.drawImage(this.flatRelief, 0, 0, this.BW, this.BH);
      rc.setTransform(1, 0, 0, 1, 0, 0);
      // which tiles are on screen
      const k = t.k, BW = this.BW, BH = this.BH, tileDeg = this.relief.tiles.size * 360 / lvl.w;
      const bx0 = Math.max(0, -ox / k), bx1 = Math.min(BW, (this.w - ox) / k);
      const by0 = Math.max(0, -t.y / k), by1 = Math.min(BH, (this.h - t.y) / k);
      if (bx1 > bx0 && by1 > by0) {
        const lon0 = bx0 / BW * 360 - 180, lon1 = bx1 / BW * 360 - 180;
        const latT = this.flat.invert([BW / 2, by0])[1], latB = this.flat.invert([BW / 2, by1])[1];
        const nx = lvl.w / this.relief.tiles.size;
        for (let ty = Math.floor((90 - latT) / tileDeg); ty <= Math.floor((90 - latB) / tileDeg); ty++) {
          for (let tx = Math.floor((lon0 + 180) / tileDeg); tx <= Math.min(nx - 1, Math.floor((lon1 + 180) / tileDeg)); tx++) {
            if (!lvl.set.has(tx + "_" + ty)) continue; // all flat or sea: nothing to add
            const tile = this.getTile(lvl, tx, ty, tileDeg);
            if (!tile) continue;
            // (in place of what's there, on whole pixels: a part-covered edge would leave a line between two tiles)
            const X = u => Math.round(dpr * (ox + u * tileDeg / 360 * BW * k)), Y = v => Math.round(dpr * (t.y + v * k));
            const x0 = X(tx), y0 = Y(tile.yT), w = X(tx + 1) - x0, h = Y(tile.yB) - y0;
            if (w > 0 && h > 0) { rc.clearRect(x0, y0, w, h); rc.drawImage(tile.cv, x0, y0, w, h); }
          }
        }
      }
      rc.restore();
      ctx.setTransform(1, 0, 0, 1, 0, 0);
      ctx.drawImage(this.reliefLayer, 0, 0);
    }
    // the terrain as a picture for js/glraster.js (the whole-world image and every tile level)
    reliefPic() {
      const r = this.relief;
      if (!r.pic) r.pic = { src: r.img, ver: 1, tiles: r.tiles ? { levels: r.tiles.gl } : null };
      r.pic.ink = this.ink().gl;
      return r.pic;
    }
    // sharpest tile level needed at this zoom, or null when the whole-world image is sharp enough
    tileLevel() {
      const tiles = this.relief.tiles;
      if (!tiles) return null;
      const need = this.BW * this.t.k * this.dpr; // screen pixels across the whole world
      if (need <= this.flatRelief.width * 1.3) return null;
      return tiles.levels.find(l => l.w >= need * 0.8) || tiles.levels[tiles.levels.length - 1];
    }
    // a tile, re-drawn into the flat map's row spacing; null while it's still loading
    getTile(lvl, tx, ty, tileDeg) {
      const cache = (this.tileCache = this.tileCache || new Map()), key = lvl.w + "/" + tx + "_" + ty;
      let e = cache.get(key);
      if (e) { cache.delete(key); cache.set(key, e); return e.cv ? e : null; } // keep recently used at the end
      e = {}; cache.set(key, e);
      while (cache.size > 64) cache.delete(cache.keys().next().value);
      const img = new Image();
      img.onload = () => {
        const S = this.relief.tiles.size, latT = 90 - ty * tileDeg, latB = latT - tileDeg;
        const yT = this.flat([0, latT])[1], yB = this.flat([0, latB])[1];
        const Hpx = Math.max(1, Math.round(S * (yB - yT) / (tileDeg / 360 * this.BW)));
        const cv = document.createElement("canvas"); cv.width = S; cv.height = Hpx;
        const cx = cv.getContext("2d");
        for (let r = 0; r < Hpx; r++) {
          const lat = this.flat.invert([this.BW / 2, yT + (r + 0.5) / Hpx * (yB - yT)])[1];
          const sr = Math.max(0, Math.min(S - 1, Math.floor((latT - lat) / tileDeg * S)));
          cx.drawImage(img, 0, sr, S, 1, 0, r, S, 1);
        }
        e.cv = this.inkOn(cv); e.yT = yT; e.yB = yB; // in this map size's coordinates (the cache is cleared on resize)
        this.requestDraw();
      };
      img.onerror = () => cache.delete(key);
      img.src = "data/relief/" + lvl.w + "/" + tx + "_" + ty + ".jpg";
      return null;
    }

    // Terrain for the US map (Albers, with the Alaska and Hawaii insets moved in), so it can't be drawn row by
    // row like the world map. Built once per map size: each pixel is turned back into lon/lat and read from the
    // sharpest relief tiles, then trimmed to the states' outlines. Done in slices so the app stays responsive.
    // The US map is fitted to its width, so a size change just scales it: one layer is stretched to fit, and
    // only rebuilt when the screen needs a much sharper one.
    drawUSRelief() {
      const want = Math.min(3072, Math.round(this.BW * this.dpr * 2.5)), u = this.usRelief;
      const mine = u && u.geo === this.geo && u.dark === this.col.dark;
      if (!mine || u.want < want * 0.6) this.buildUSRelief(want);
      if (!mine) return;
      const k = this.BW / u.BW; // (the map's size since it was made)
      this.ctx.drawImage(u.cv, u.x0 * k, u.y0 * k, (u.x1 - u.x0) * k, (u.y1 - u.y0) * k);
    }
    async buildUSRelief(TW) {
      if (this.usReliefBusy) return;
      this.usReliefBusy = true;
      const geo = this.geo;
      try { await this.makeUSRelief(TW); } finally {
        this.usReliefBusy = false;
        if (this.geo !== geo) this.requestDraw(); // (another map was opened meanwhile: its own is made now, not at the next touch)
      }
    }
    async makeUSRelief(TW) {
      const geo = this.geo;
      const flat = this.flat, BW = this.BW, BH = this.BH, r = this.relief;
      const want = TW, dark = this.col.dark, ink = this.ink();
      // the map's own box (0 to BW, 0 to BH) and the land past it that can be seen: the neighbours' runs on where the screen
      // is taller, or as the map is moved (applyMode's limits), and the terrain used to stop at the box in a straight line
      const b = d3.geoPath(flat).bounds({ type: "FeatureCollection", features: geo.f50 }), part = (v, lo, hi) => (isFinite(v) ? Math.max(lo, Math.min(hi, v)) : lo);
      const mx = Math.max(BW * 0.08, (this.w / Math.min(1, this.h / BH) - BW) / 2), my = Math.max(BH * 0.06, (this.h * 1.1 - BH) / 2);
      const x0 = -part(-b[0][0], 0, mx), y0 = -part(-b[0][1], 0, my), x1 = BW + part(b[1][0] - BW, 0, mx), y1 = BH + part(b[1][1] - BH, 0, my);
      TW = Math.round(Math.min(TW * (x1 - x0) / BW, Math.sqrt(9e6 * (x1 - x0) / (y1 - y0)))); // (9 million pixels at most)
      const TH = Math.round(TW * (y1 - y0) / (x1 - x0)), sc = (x1 - x0) / TW;
      const pause = () => new Promise(res => setTimeout(res, 0));
      const back = (x, y) => { // lon/lat under a map point, or null off the map (checked by projecting it again)
        const ll = flat.invert([x, y]);
        if (!ll || !isFinite(ll[0])) return null;
        const q = flat(ll);
        return q && Math.abs(q[0] - x) + Math.abs(q[1] - y) < 0.5 ? ll : null;
      };
      // lon/lat on a coarse grid; pixels in between are blended from its corners (the projection is smooth),
      // except in cells where a corner is off the map, which are worked out pixel by pixel
      const G = 8, gw = Math.ceil(TW / G) + 1, gh = Math.ceil(TH / G) + 1, grid = new Array(gw * gh);
      for (let j = 0; j < gh; j++) {
        if (j % 24 === 0) { await pause(); if (this.geo !== geo) return; }
        for (let i = 0; i < gw; i++) grid[j * gw + i] = back(x0 + i * G * sc, y0 + j * G * sc);
      }
      // the relief source: the sharpest tile level if there is one, else the whole-world image
      const tl = r.tiles && r.tiles.levels[r.tiles.levels.length - 1];
      let sample;
      if (tl) {
        const S = r.tiles.size, deg = S * 360 / tl.w, need = new Set(), tiles = (this.usTiles = this.usTiles || new Map());
        grid.forEach(ll => { if (ll) need.add(Math.floor((ll[0] + 180) / deg) + "_" + Math.floor((90 - ll[1]) / deg)); });
        await Promise.all([...need].filter(n => tl.set.has(n) && !tiles.has(n)).map(n => new Promise(res => {
          const img = new Image();
          img.onload = () => {
            const cv = document.createElement("canvas"); cv.width = cv.height = S;
            const cx = cv.getContext("2d"); cx.drawImage(img, 0, 0);
            const d = cx.getImageData(0, 0, S, S).data, g = new Uint8Array(S * S);
            for (let i = 0; i < g.length; i++) g[i] = d[i * 4];
            tiles.set(n, g); res();
          };
          img.onerror = res;
          img.src = "data/relief/" + tl.w + "/" + n + ".jpg";
        })));
        sample = (lon, lat) => {
          const fx = (lon + 180) / deg, fy = (90 - lat) / deg, tx = Math.floor(fx), ty = Math.floor(fy);
          const g = tiles.get(tx + "_" + ty);
          if (!g) return 255;
          const u = Math.max(0, Math.min(S - 1.001, (fx - tx) * S - 0.5)), v = Math.max(0, Math.min(S - 1.001, (fy - ty) * S - 0.5));
          const u0 = u | 0, v0 = v | 0, du = u - u0, dv = v - v0, a = v0 * S + u0, b = a + S;
          const top = g[a] + (g[a + 1] - g[a]) * du, bot = g[b] + (g[b + 1] - g[b]) * du;
          return top + (bot - top) * dv;
        };
      } else {
        const lev = r.levels[0], g = lev.grey, rw = lev.w, rh = lev.h;
        sample = (lon, lat) => g[Math.min(rh - 1, Math.floor((90 - lat) / 180 * rh)) * rw + Math.min(rw - 1, Math.floor((lon + 180) / 360 * rw))];
      }
      const cv = document.createElement("canvas"); cv.width = TW; cv.height = TH;
      const SL = 48, cx = cv.getContext("2d"), img = cx.createImageData(TW, SL), d = img.data; // (48 rows at a time)
      const { rgb: [red, green, blue], a: alpha } = ink;
      for (let y = 0; y < TH; y++) {
        if (y % SL === 0) { if (y) cx.putImageData(img, 0, y - SL); await pause(); if (this.geo !== geo) return; }
        const j = Math.floor(y / G), fy = y / G - j;
        for (let x = 0, i = y % SL * TW * 4; x < TW; x++, i += 4) {
          const k = Math.floor(x / G), fx = x / G - k;
          const p00 = grid[j * gw + k], p10 = grid[j * gw + k + 1], p01 = grid[(j + 1) * gw + k], p11 = grid[(j + 1) * gw + k + 1];
          let lon, lat;
          if (p00 && p10 && p01 && p11 && Math.abs(p00[0] - p11[0]) < 5) {
            lon = (p00[0] * (1 - fx) + p10[0] * fx) * (1 - fy) + (p01[0] * (1 - fx) + p11[0] * fx) * fy;
            lat = (p00[1] * (1 - fx) + p10[1] * fx) * (1 - fy) + (p01[1] * (1 - fx) + p11[1] * fx) * fy;
          } else {
            const ll = back(x0 + (x + 0.5) * sc, y0 + (y + 0.5) * sc);
            if (!ll) { d[i + 3] = 0; continue; }
            lon = ll[0]; lat = ll[1];
          }
          const g = sample(lon, lat);
          d[i] = red; d[i + 1] = green; d[i + 2] = blue; d[i + 3] = alpha[Math.round(g)];
        }
      }
      cx.putImageData(img, 0, Math.floor((TH - 1) / SL) * SL);
      // keep the shading on the states only (not on Canada or Mexico, which are drawn as sea here)
      cx.globalCompositeOperation = "destination-in";
      cx.setTransform(1 / sc, 0, 0, 1 / sc, -x0 / sc, -y0 / sc);
      cx.beginPath(); d3.geoPath(flat, cx)({ type: "FeatureCollection", features: this.geo.f50 }); cx.fill();
      if (this.geo !== geo) return;
      this.usRelief = { geo, cv, dark, want, BW, x0, y0, x1, y1 };
      this.requestDraw();
    }

    // the relief on the globe: each screen pixel is turned back into lon/lat (inverse orthographic)
    // and looked up in the relief. `step` > 1 works at lower resolution while the globe is moving.
    globeRelief(step) {
      const r = this.relief, g = this.globeState(), R = g.scale;
      // the same view as last time (a tap, a colour change): the same picture, kept (it took about 20 ms to make)
      const dark = this.col.dark, key = g.rotate[0] + "," + g.rotate[1] + "," + R + "," + this.w + "," + this.h + "," + step + dark;
      if (this.reliefCv && this.reliefKey === key && this.reliefFor === r) return this.reliefCv;
      this.reliefKey = key; this.reliefFor = r;
      const cw = Math.ceil(this.w / step), ch = Math.ceil(this.h / step);
      if (!this.reliefCv || this.reliefCv.width !== cw || this.reliefCv.height !== ch) {
        this.reliefCv = document.createElement("canvas"); this.reliefCv.width = cw; this.reliefCv.height = ch;
        this.reliefImg = this.reliefCv.getContext("2d").createImageData(cw, ch);
      }
      // pick the mip level whose detail matches how far apart the samples are, so fine ridges
      // don't flicker as the globe turns; then blend the 4 nearest texels (bilinear)
      const samplesPerDeg = R * RAD / step;
      let L = Math.ceil(Math.log2((r.w / 360) / samplesPerDeg));
      L = Math.max(0, Math.min(r.levels.length - 1, L));
      const lev = r.levels[L], grey = lev.grey, rw = lev.w, rh = lev.h;
      const d = this.reliefImg.data, { rgb: [red, green, blue], a: alpha } = this.ink();
      const lon0 = -g.rotate[0], phi0 = -g.rotate[1] * RAD, sp = Math.sin(phi0), cp = Math.cos(phi0);
      const cxs = this.w / 2, cys = this.h / 2;
      for (let j = 0, i = 0; j < ch; j++) {
        const y = (cys - (j + 0.5) * step) / R;
        for (let k = 0; k < cw; k++, i += 4) {
          const x = ((k + 0.5) * step - cxs) / R, rho2 = x * x + y * y;
          let v = 255;
          if (rho2 < 1) {
            const cc = Math.sqrt(1 - rho2);
            const lat = Math.asin(cc * sp + y * cp) * DEG;
            let lon = lon0 + Math.atan2(x, cc * cp - y * sp) * DEG;
            lon = ((lon + 180) % 360 + 360) % 360;
            const fu = lon / 360 * rw - 0.5, fv = Math.max(0, Math.min(rh - 1.001, (90 - lat) / 180 * rh - 0.5));
            const u0 = Math.floor(fu), v0 = fv | 0, du = fu - u0, dv = fv - v0;
            const ua = (u0 + rw) % rw, ub = (u0 + 1) % rw, ra = v0 * rw, rb = ra + rw;
            const top = grey[ra + ua] + (grey[ra + ub] - grey[ra + ua]) * du;
            const bot = grey[rb + ua] + (grey[rb + ub] - grey[rb + ua]) * du;
            v = top + (bot - top) * dv;
          }
          d[i] = red; d[i + 1] = green; d[i + 2] = blue; d[i + 3] = alpha[Math.round(v)];
        }
      }
      this.reliefCv.getContext("2d").putImageData(this.reliefImg, 0, 0);
      return this.reliefCv;
    }
    // switch to another set of shapes (world countries or US states) and flat map style
    setGeo(geo, styleKey) {
      this.geo = geo;
      this.styleKey = styleKey;
      this.gpc = null; // (the globe's kept paths belong to the old map)
      this.crop = null; // a region crop belongs to the old map (Europe's box means nothing on the US map); the game sets a new one
      this.buildFlat();
      this.hits = { islands: [], bubbles: [], rings: [] };
      this.applyMode();
      this.requestDraw();
    }
    setFlatStyle(key) {
      if (key === this.styleKey) return;
      const c = this.centre(), ppd = this.pxPerDeg();
      this.styleKey = key;
      this.buildFlat();
      this.applyMode();
      if (this.mode === "flat") this.lookAt(c[0], c[1], Math.min(this.w, this.h) * 0.9 / ppd, false);
      this.requestDraw();
    }

    // ----- cropped region maps -----
    // box: [[west, south], [east, north]] (east may be > 180). The view can't leave the box or zoom out past it,
    // and everything outside it is faded out (mask false: not faded; a land timeline's wider view, Bolivia's lost lands).
    setCrop(box, mask = true) {
      if (!box) { this.crop = null; this.applyMode(); this.requestDraw(); return; }
      const [[w, s], [e, n]] = box, ring = [];
      const N = 24;
      for (let i = 0; i <= N; i++) ring.push([w, s + (n - s) * i / N]);
      for (let i = 1; i <= N; i++) ring.push([w + (e - w) * i / N, n]);
      for (let i = 1; i <= N; i++) ring.push([e, n - (n - s) * i / N]);
      for (let i = 1; i < N; i++) ring.push([e - (e - w) * i / N, s]);
      ring.push(ring[0]);
      this.crop = { box, mask, polygon: { type: "Polygon", coordinates: [ring.map(([lo, la]) => [lo > 180 ? lo - 360 : lo, la])] } };
      this.applyMode();
      this.requestDraw();
    }
    cropRect() { // the box on the flat map, in zoom-1 map coordinates (x unwrapped)
      // a fitted country map (conic, transverse Mercator): lines of longitude aren't straight, so use the box's outline
      if (!this.wrap) { const b = d3.geoPath(this.flat).bounds(this.crop.polygon); return [b[0][0], b[0][1], b[1][0], b[1][1]]; }
      const [[w, s], [e, n]] = this.crop.box, x0 = this.flat([w, 0])[0];
      return [x0, this.flat([0, Math.min(n, NORTH)])[1], x0 + (e - w) / 360 * this.BW, this.flat([0, Math.max(s, SOUTH)])[1]];
    }
    constrain(t, extent, te) {
      if (this.mode === "flat") {
        const k = t.k;
        let [x0, x1] = panRange(k, this.w, te[0][0], te[1][0]), [y0, y1] = panRange(k, this.h, te[0][1], te[1][1]);
        // the country's own disputed areas just beyond the map's edge (northern Cyprus's tip, Abkhazia) can be moved into view
        const R = this.reachBox();
        if (R) {
          x0 = Math.min(x0, this.w - REACH_GAP - k * R[1][0]); x1 = Math.max(x1, REACH_GAP - k * R[0][0]);
          y0 = Math.min(y0, this.h - REACH_GAP - k * R[1][1]); y1 = Math.max(y1, REACH_GAP - k * R[0][1]);
        }
        // a card over the bottom of the map (setCover): the map can be moved up until its foot is clear of it
        if (this.cover) y0 = Math.min(y0, this.h - this.cover - COVER_GAP - k * (R ? Math.max(te[1][1], R[1][1]) : te[1][1]));
        return d3.zoomIdentity.translate(Math.max(x0, Math.min(x1, t.x)), Math.max(y0, Math.min(y1, t.y))).scale(k);
      }
      if (!this.crop) return t;
      // globe: keep the centre of the view inside the box
      const [[w, s], [e, n]] = this.crop.box;
      let lon = -((t.x - this.w / 2) / t.k / this.R0 * DEG), lat = (t.y - this.h / 2) / t.k / this.R0 * DEG;
      const mid = (w + e) / 2;
      while (lon - mid > 180) lon -= 360;
      while (mid - lon > 180) lon += 360;
      lon = Math.max(w, Math.min(e, lon)); lat = Math.max(s, Math.min(n, lat));
      return this.globeTransform(lon, lat, t.k);
    }
    // The app says how much of the map's foot a card covers (px; 0: none). As the card closes or shrinks, a map moved up
    // to see behind it goes back to where it can rest.
    setCover(px) {
      px = Math.max(0, Math.min(px, this.h * 0.8));
      const less = px < (this.cover || 0);
      this.cover = px;
      if (!less || this.mode !== "flat" || this.moving) return;
      const c = this.constrain(this.t, [[0, 0], [this.w, this.h]], this.zoom.translateExtent());
      if (Math.abs(c.x - this.t.x) > 0.5 || Math.abs(c.y - this.t.y) > 0.5) this.sel.transition().duration(300).call(this.zoom.transform, c);
    }
    // the box (map units at zoom 1) round the disputed areas the map's own country claims or governs (opts.ownDispute) that
    // lie partly or wholly off a country map, up to REACH of its width away; null if none
    reachBox() {
      if (this.wrap || this.crop || !this.disputes || !this.opts.ownDispute) return null;
      const c = this.reachKept;
      if (c && c.flat === this.flat && c.ds === this.disputes) return c.box;
      const path = d3.geoPath(this.flat), far = this.BW * REACH;
      let box = null;
      for (const d of this.disputes) {
        const g = d.shape || (d.ring && { type: "Point", coordinates: d.ring });
        if (!g || !this.opts.ownDispute(d)) continue;
        const b = path.bounds(g);
        if (!isFinite(b[0][0]) || b[0][0] < -far || b[1][0] > this.BW + far || b[0][1] < -far || b[1][1] > this.BH + far) continue;
        box = box ? [[Math.min(box[0][0], b[0][0]), Math.min(box[0][1], b[0][1])], [Math.max(box[1][0], b[1][0]), Math.max(box[1][1], b[1][1])]] : b;
      }
      this.reachKept = { flat: this.flat, ds: this.disputes, box };
      return box;
    }
    applyMode() {
      if (this.crop) {
        const [[w, s], [e, n]] = this.crop.box;
        if (this.mode === "flat") {
          const [x0, y0, x1, y1] = this.cropRect();
          const minK = Math.min(this.w / (x1 - x0), this.h / (y1 - y0));
          this.zoom.scaleExtent([minK, MAX_K]).translateExtent([[x0, y0], [x1, y1]]);
        } else {
          const span = Math.max((e - w) * Math.cos((s + n) / 2 * RAD), n - s);
          const minK = Math.min(this.w, this.h) / (span * this.R0 * RAD);
          this.zoom.scaleExtent([Math.max(0.9, minK * 0.95), MAX_K]).translateExtent([[-Infinity, -Infinity], [Infinity, Infinity]]);
        }
        return;
      }
      if (this.mode === "flat") {
        const minK = this.wrap ? 1 : Math.min(1, this.h / this.BH);
        const xr = this.wrap ? [-Infinity, Infinity] : [-this.BW * 0.08, this.BW * 1.08];
        this.zoom.scaleExtent([minK, MAX_K]).translateExtent([[xr[0], -this.BH * 0.06], [xr[1], this.BH * 1.06]]);
      } else {
        this.zoom.scaleExtent([0.9, MAX_K]).translateExtent([[-Infinity, -Infinity], [Infinity, Infinity]]);
      }
    }

    // globe rotation comes from the zoom transform: panning by D px turns the globe so the
    // ground under the finger follows it, and pinching zooms towards the fingers
    globeState(t = this.t) {
      const u = (t.x - this.w / 2) / t.k, v = (t.y - this.h / 2) / t.k;
      const lam = u / this.R0 * DEG;
      const phi = Math.max(-89, Math.min(89, -v / this.R0 * DEG));
      return { rotate: [lam, phi], scale: this.R0 * t.k };
    }
    globeTransform(lon, lat, k) {
      return d3.zoomIdentity.translate(this.w / 2 + k * this.R0 * (-lon) * RAD, this.h / 2 + k * this.R0 * lat * RAD).scale(k);
    }
    // the view for the fast globe paths (gpWrite, below): the globe's projection (orthographic, clipAngle 90, precision 0.3)
    gpView() {
      const g = this.globeState();
      return gpViewOf([g.rotate[0], g.rotate[1]], g.scale, [this.w / 2, this.h / 2], 90, 0.3 * 0.3, this.projection());
    }
    // what's kept for the globe's current view: its paths (globePath) and its view (V, made when first needed)
    gpCache() {
      const s = this.globeState(), vk = s.rotate[0] + "," + s.rotate[1] + "," + s.scale + "," + this.w + "," + this.h;
      if (!this.gpc || this.gpc.key !== vk) this.gpc = { key: vk, V: null, paths: new Map() };
      if (!this.gpc.V) this.gpc.V = this.gpView();
      return this.gpc;
    }
    // A shape's path on the globe for the current view, as a Path2D, kept until the view changes: a redraw with the globe
    // standing still (a tap, a colour change, a card) reuses them. `tag` keeps different uses of one shape apart.
    // `key` is the shape, unless `parts` gives the shapes (a list, or a function making one) and key names them; `fill`:
    // the path will only be filled (its rings are then left open, which is quicker: gpWrite). The tag "tier" leaves out what's off screen.
    globePath(key, tag = "", parts = null, fill = false) {
      const c = this.gpCache(), t = fill ? tag + "|fill" : tag;
      let m = c.paths.get(t); if (!m) c.paths.set(t, (m = new Map()));
      let p = m.get(key);
      if (!p) {
        p = new Path2D();
        const cut = tag === "tier" ? Math.asin(Math.min(1, (Math.hypot(this.w, this.h) / 2 + 4) / c.V.k)) + 1e-4 : 0;
        for (const g of typeof parts === "function" ? parts() : parts || [key]) gpWrite(c.V, g, p, fill, cut);
        m.set(key, p);
      }
      return p;
    }
    // The full-resolution tiles' paths on the globe (TIERS "hd"), still or turning. Projecting their points afresh at every
    // frame took 85 ms, so they used to give way to the 1:10m map while the globe turned, and the coast flickered. Zoomed in
    // that far, a small turn moves the map on screen almost exactly as a flat picture (shift, turn, stretch): each tile's
    // path is made once, for the view at the time (the anchor), and moved to where the globe is now. All tiles share the
    // anchor, so there are no seams. The error grows with the turn since the anchor and is largest at the screen's corners:
    // past HD_ERR px (HD_ERR_MOVING while it turns) a new anchor is made.
    hdView() {
      const c = this.gpCache();
      if (c.hd) return c.hd;
      const V = c.V, M = V.M, half = Math.hypot(this.w, this.h) / 2;
      let A = this.hdAnchor, Q = null;
      if (A) {
        const N = A.V.M, q = (i, j) => M[3 * i] * N[3 * j] + M[3 * i + 1] * N[3 * j + 1] + M[3 * i + 2] * N[3 * j + 2];
        Q = [0, 1, 2].map(i => [q(i, 0), q(i, 1), q(i, 2)]); // (from the anchor's frame to this view's)
        const turn = Math.hypot(Q[0][1], Q[0][2]), s = V.k / A.V.k; // (the sine of the turn between them)
        const err = turn * half * half / (2 * V.k);
        if (Q[0][0] < 0.5 || err > (this.moving ? HD_ERR_MOVING : HD_ERR) || s > HD_ZOOM || s < 1 / HD_ZOOM) A = null;
      }
      if (!A) {
        const r = this.globeState().rotate, d = 0.3 / HD_ZOOM; // (finer, so it still holds zoomed in from here)
        const proj = d3.geoOrthographic().rotate([r[0], r[1]]).scale(V.k).translate([0, 0]).clipAngle(90).precision(d);
        A = this.hdAnchor = { V: gpViewOf([r[0], r[1]], V.k, [0, 0], 90, d * d, proj), line: new WeakMap(), fill: new WeakMap() };
        Q = [[1, 0, 0], [0, 1, 0], [0, 0, 1]];
      }
      // the flat movement that matches the turn exactly at the middle of the screen
      const s = V.k / A.V.k, [a0, b0, c0] = Q[0], J = (i, j) => Q[i][j] - Q[i][0] * Q[0][j] / a0;
      const a = s * J(1, 1), b = -s * J(2, 1), cc = -s * J(1, 2), d = s * J(2, 2), x0 = A.V.k * b0, y0 = -A.V.k * c0;
      return (c.hd = { A, m: new DOMMatrix([a, b, cc, d, V.tx - a * x0 - cc * y0, V.ty - b * x0 - d * y0]) });
    }
    // several of the tiles' shapes (or lines) as one path for the current view, kept until it changes; `key` names them
    hdPath(key, parts, fill = false) {
      const { A, m } = this.hdView(), c = this.gpCache(), t = fill ? "hd|fill" : "hd";
      let kept = c.paths.get(t); if (!kept) c.paths.set(t, (kept = new Map()));
      let p = kept.get(key);
      if (!p) {
        p = new Path2D();
        const made = fill ? A.fill : A.line;
        // (only the groups of pieces on screen: a tile is wider than the screen, and may hold thousands of islands)
        const V = c.V, M = V.M, r = Math.asin(Math.min(1, (Math.hypot(this.w, this.h) / 2 + 4) / V.k));
        for (const g of parts) for (const o of hdGroups(g)) {
          if (gpAcos(M[0] * o.c[0] + M[1] * o.c[1] + M[2] * o.c[2]) > r + o.radius) continue;
          let q = made.get(o);
          if (!q) { q = new Path2D(); for (const P of o.pieces) gpDraw(A.V, P, q, fill); made.set(o, q); }
          p.addPath(q, m);
        }
        kept.set(key, p);
      }
      return p;
    }
    // A point [lon, lat] on the globe: where it is on screen, or null when it's behind the globe or within `edge` radians of
    // the horizon. The same as d3.geoDistance(ll, centre) < π/2 - edge and then the projection, from the paths' matrix
    // (Earth mode's 1,200 volcanoes and the points along its named lines, every frame). The point's unit vector is kept on it.
    globePoint(ll, edge) {
      const V = this.gpCache().V, M = V.M, u = ll._u || (ll._u = unitVec(ll));
      if (!(M[0] * u[0] + M[1] * u[1] + M[2] * u[2] > Math.sin(edge))) return null;
      return [V.tx + V.k * (M[3] * u[0] + M[4] * u[1] + M[5] * u[2]), V.ty - V.k * (M[6] * u[0] + M[7] * u[1] + M[8] * u[2])];
    }
    projection() {
      if (this.mode === "flat") {
        const t = this.t, tr = this.flat.translate();
        const p = this.style.factory().scale(this.flat.scale() * t.k).translate([tr[0] * t.k + t.x, tr[1] * t.k + t.y]);
        if (!this.wrap && p.rotate && this.flat.rotate) p.rotate(this.flat.rotate());
        return p;
      }
      const g = this.globeState();
      return this.globe.rotate([g.rotate[0], g.rotate[1], 0]).scale(g.scale).translate([this.w / 2, this.h / 2]);
    }
    pxPerDeg() {
      return this.mode === "flat" ? this.t.k * this.flat.scale() * RAD : this.R0 * this.t.k * RAD;
    }
    // base (zoom 1) x of the screen centre, unwrapped
    baseCentreX() { return this.t.invert([this.w / 2, this.h / 2])[0]; }
    centre() {
      if (this.mode === "flat") {
        const p = this.t.invert([this.w / 2, this.h / 2]);
        if (this.wrap) p[0] = mod(p[0], this.BW);
        p[1] = Math.max(0.5, Math.min(this.BH - 0.5, p[1]));
        return this.flat.invert(p) || [0, 0];
      }
      const r = this.globeState().rotate;
      return [-r[0], -r[1]];
    }
    visible(ll) {
      if (this.mode === "flat") return true;
      return d3.geoDistance(ll, this.centre()) < Math.PI / 2 - 0.01;
    }

    // ----- moving the view -----
    setTransform(t, animate, ms = 650) {
      (animate && ms ? this.sel.transition().duration(ms) : this.sel).call(this.zoom.transform, t);
    }
    // centre on lon/lat with `spanDeg` degrees across the shorter side of the screen (`ms`: how long the move takes)
    lookAt(lon, lat, spanDeg, animate = true, ms = 650) {
      const side = Math.min(this.w, this.h) * 0.9;
      if (this.mode === "flat") {
        const k = Math.max(this.zoom.scaleExtent()[0], Math.min(MAX_K, side / (spanDeg * this.flat.scale() * RAD)));
        const p = this.flat([lon, Math.max(SOUTH + 1, Math.min(NORTH - 1, lat))]);
        if (!p) { this.world(animate); return; } // outside this map (e.g. not part of the US layout)
        let x = p[0];
        if (this.crop && this.wrap) { const [x0, , x1] = this.cropRect(); while (x < x0) x += this.BW; while (x > x1) x -= this.BW; }
        else if (this.wrap) { const cx = this.baseCentreX(); while (x - cx > this.BW / 2) x -= this.BW; while (cx - x > this.BW / 2) x += this.BW; }
        // (kept to the map's limits from the start, as the first touch would: England's, Scotland's, Wales's and Ireland's own
        // games opened off to one side and jumped into the middle when touched; the user, 2026-12-24)
        const t = d3.zoomIdentity.translate(this.w / 2 - k * x, this.h / 2 - k * p[1]).scale(k);
        this.setTransform(this.crop || this.style.fit ? this.constrain(t, [[0, 0], [this.w, this.h]], this.zoom.translateExtent()) : t, animate, ms);
      } else {
        const k = Math.max(0.9, Math.min(MAX_K, side / (spanDeg * this.R0 * RAD)));
        const cur = this.centre()[0];
        let L = lon; while (L - cur > 180) L -= 360; while (cur - L > 180) L += 360;
        this.setTransform(this.globeTransform(L, lat, k), animate, ms);
      }
    }
    // fit a lon/lat box [[w,s],[e,n]] (e may be > 180 for boxes crossing the date line)
    fitBox(box, animate = true) {
      const [[w, s], [e, n]] = box;
      const lon = (w + e) / 2, lat = (s + n) / 2;
      const span = Math.max((e - w) * Math.cos(lat * RAD) * Math.min(this.w, this.h) / this.w,
        (n - s) * Math.min(this.w, this.h) / this.h);
      this.lookAt(lon > 180 ? lon - 360 : lon, lat, span, animate);
    }
    world(animate = true) {
      if (this.mode === "flat") {
        const x = this.wrap ? this.baseCentreX() : this.BW / 2;
        // a fitted country map taller than the screen (Britain and Ireland, Canada) zooms out to show all of it
        const k = !this.wrap && this.style.fit ? Math.min(1, this.h / this.BH) : 1;
        this.setTransform(d3.zoomIdentity.translate(this.w / 2 - k * x, (this.h - k * this.BH) / 2).scale(k), animate);
      } else {
        this.setTransform(this.globeTransform(this.centre()[0], 15, 1), animate);
      }
    }
    // switch globe <-> flat, keeping the same place and roughly the same zoom
    setMode(mode) {
      if (mode === this.mode) return;
      const c = this.centre(), ppd = this.pxPerDeg();
      this.mode = mode;
      if (mode === "flat") this.gpc = null; // (the globe's kept paths, about 1 MB: coming back sets a new view, which makes them afresh)
      this.applyMode();
      this.lookAt(c[0], c[1], Math.min(this.w, this.h) * 0.9 / ppd, false);
      this.requestDraw();
    }

    // which copies of a wrapping flat map are on screen: list of screen x offsets
    copies() {
      if (this.mode !== "flat" || !this.wrap) return [0];
      const Wk = this.BW * this.t.k, out = [];
      const i0 = Math.floor((-this.t.x) / Wk) - 1, i1 = Math.floor((this.w - this.t.x) / Wk) + 1;
      for (let i = i0; i <= i1; i++) out.push(i * Wk);
      return out;
    }

    // ----- drawing -----
    requestDraw() {
      if (this.frame) return;
      this.frame = requestAnimationFrame(() => { this.frame = null; this.draw(); });
    }
    active(c) { return !this.opts.isActive || this.opts.isActive(c); }
    // an airport's dot, when Location dots are off: only once it's been answered (or shown by the hint); a small part's ring
    // on a timeline: only once it was a place of its own
    dotShown(c) { return !this.opts.dotShown || this.opts.dotShown(c); }
    // the Rivers games: the parts are lines, stroked in their state's colour (a water blue while open), not filled
    drawLineParts(ctx, k, pathOf) {
      const groups = new Map();
      this.geo.lines.forEach(f => {
        const s = this.opts.getState(f.c), c = !this.active(f.c) ? this.col.off : s ? this.col[s] : this.col.lakepart;
        if (!groups.has(c)) groups.set(c, []); groups.get(c).push(f);
      });
      ctx.lineCap = "round"; ctx.lineJoin = "round";
      groups.forEach((fs, c) => { ctx.strokeStyle = c; ctx.lineWidth = (c === this.col.lakepart || c === this.col.off ? 1.8 : 3.2) / k; fs.forEach(f => ctx.stroke(pathOf(f))); });
      ctx.lineCap = "butt";
    }
    // a tap on the Rivers games' map: the nearest open river within LINE_REACH px of the finger (the rivers are lines,
    // so a tap can't be "on" one); nothing further away counts
    lineAt(x, y, open) {
      let best = null, bd = LINE_REACH;
      for (const f of this.geo.lines) {
        if (!open(f.c)) continue;
        const gap = this.coastGap(f, x, y, bd);
        if (gap < bd) { bd = gap; best = f.c; }
      }
      return best;
    }
    fillFor(f) {
      if (!f.c) return f.id === this.selGrey ? this.col.sel : this.geo && this.geo.shaded && this.geo.shaded.includes(f.id) ? this.col.terr2 : this.col.terr;
      // a parts timeline (js/timelines.js) at an earlier year: not formed yet (sand), another country's then, or under the sea
      const tf = this.opts.tlFill && this.opts.tlFill(f.c); if (tf) return this.col[tf];
      if (!this.active(f.c)) return this.col.off; // outside the quiz region
      const s = this.opts.getState(f.c);
      const fill = f.c.info && f.c.info.fill; // (an enclave's own colour: Lesotho, Eswatini; "lake": a lake in the lakes games)
      return s ? this.col[s] : fill === "lake" ? this.col.lakepart : fill || (this.geo.bright ? this.col.play : this.col.land);
    }
    // the Islands game's groups (js/geo.js, groupLand): a dotted line round each, in its state's colour once it has one, and
    // then a light wash of it over the sea between its islands (`wash`: drawn first, under the land), as many are specks
    drawGroups(ctx, k, pathOf, wash) {
      ctx.save(); ctx.lineCap = "round";
      this.geo.outlines.forEach(f => {
        const s = this.active(f.c) && this.opts.getState(f.c);
        if (wash) { if (s) { ctx.globalAlpha = 0.3; ctx.fillStyle = this.col[s]; ctx.fill(pathOf(f)); } return; }
        ctx.globalAlpha = s ? 1 : 0.6; ctx.strokeStyle = s ? this.col[s] : this.col.fg; ctx.lineWidth = (s ? 1.8 : 1.1) / k;
        ctx.setLineDash([0.1 / k, 3.4 / k]); ctx.stroke(pathOf(f));
      });
      ctx.restore();
    }
    draw() {
      // (nothing while the splash covers the map: drawing it there held up the splash's frames; the app redraws once it goes)
      if (GG.splashShowing && this.canvas.id === "map") return;
      if (this.mo && this.moStep()) return;
      const ctx = this.ctx, dpr = this.dpr;
      // (timed: how long the globe takes to draw on this device decides what it draws while spinning; spinLevel)
      const t0 = performance.now(), gpc0 = this.gpc, level = this.mode === "globe" && this.canvas.id === "map" ? this.drawLevel() : null;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.fillStyle = this.col.bg; ctx.fillRect(0, 0, this.w, this.h);
      if (this.mode === "flat") this.drawFlat(); else this.drawGlobe();
      if (this.crop && this.crop.mask) this.drawCropMask();
      if (this.earth) { ctx.setTransform(dpr, 0, 0, dpr, 0, 0); this.earth.draw(this); } // Earth mode's layers (js/earth.js)
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      this.drawFrames();
      this.drawDisputes();
      this.drawOverlays();
      this.drawScaleBar();
      // only a draw at a new view counts (one at the same view reuses its paths: a tap, a colour change)
      // (zoomed out, where the level is chosen: closer in, only a small part is drawn, which says nothing of it)
      // (and the draw as the globe stops, at the same view but in more detail than the turn's: none of its paths were made.
      // It's how a device that turned with less finds out it could do more)
      const drew = level && level + (this.tierOn ? this.tierOn.key : ""), finer = drew !== this.drew; this.drew = drew;
      if (level && (this.gpc !== gpc0 || this.moving || finer) && !document.hidden) {
        if (this.t.k < 4 && !this.tierOn) spinSample(level, performance.now() - t0);
      }
    }
    // ----- land changing hands (js/timelines.js): one picture of the map turns into another -----
    // The map as it was and as it is now are each drawn once, at rest, and kept as pictures. In between, land that changed is
    // still the old picture's, cut back by a front that spreads from its new holder's land, and everything else (land whose new
    // holder had none beside it, too) fades from the one to the other. Nothing is drawn half-way, so no colour shows that is in neither.
    //   apply: makes the change (may be async, if what it waits for is loaded already)
    //   shapes: { gain: [{ to, from }], loss: [{ to, from }] }, lists of GeoJSON shapes: land gained, and its new holder's
    //           land before; land that's nobody's now, and its old holder's land after
    //   names: draws the names and markers on a canvas of their own (they fade; the front would cut them in two); with it,
    //           the map's own drawing leaves them out while `bare` is set
    //   land: a canvas with the land as drawn (js/timemachine.js, mask), for shapes that run on out to sea: the front's line stays on it
    // Moving the map ends it at once. Resolves when it's over.
    async morph({ ms = 1000, apply, shapes, names, land }) {
      this.endMorph();
      const key = () => [this.mode, this.w, this.h, this.t.x, this.t.y, this.t.k].join();
      const copy = () => { const c = document.createElement("canvas"); c.width = this.canvas.width; c.height = this.canvas.height; c.getContext("2d").drawImage(this.canvas, 0, 0); return c; };
      const now = () => { if (this.frame) { cancelAnimationFrame(this.frame); this.frame = null; } this.draw(); };
      const quick = !shapes || document.hidden || (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches);
      if (quick) { await apply(); this.requestDraw(); return; }
      const blank = () => { const c = document.createElement("canvas"); c.width = this.canvas.width; c.height = this.canvas.height; return c; };
      const words = () => { if (!names) return null; const c = blank(), x = c.getContext("2d"); x.setTransform(this.dpr, 0, 0, this.dpr, 0, 0); names(x); return c; };
      const shot = () => { this.bare = !!names; now(); this.bare = false; return copy(); };
      if (this.frame) now();
      const k0 = key(), n0 = words(), old = names ? shot() : copy();
      await apply();
      if (key() !== k0) { this.requestDraw(); return; }
      now();
      const n1 = words(), mo = this.morphPlan(shapes);
      Object.assign(mo, { key, k0, ms, n0, n1, land: land && land(), now: names ? shot() : copy(), old, rest: copy(), a: blank(), b: blank(), m: blank() });
      // (the old picture without the land that changed: what fades)
      const g = mo.rest.getContext("2d"); g.drawImage(old, 0, 0); g.setTransform(this.dpr, 0, 0, this.dpr, 0, 0); g.globalCompositeOperation = "destination-out"; g.fill(mo.all);
      mo.t0 = performance.now();
      this.mo = mo;
      const over = new Promise(r => { mo.done = r; });
      this.moStep();
      return over;
    }
    endMorph() { const m = this.mo; if (!m) return; this.mo = null; this.requestDraw(); m.done(); }
    // the shapes as paths on screen, and how far each front has to go (px)
    morphPlan({ gain = [], loss = [] }) {
      const P = this.projection(), flat = this.mode === "flat", path = d3.geoPath(P), dxs = this.copies(), all = new Path2D();
      const at = ll => (flat || this.visible(ll) ? P(ll) : null), far = Math.hypot(this.w, this.h);
      const polys = gs => gs.flatMap(g => { const q = g.geometry || g; return q.type === "Polygon" ? [q.coordinates] : q.type === "MultiPolygon" ? q.coordinates : []; });
      const every = (list, n) => (list.length <= n ? list : Array.from({ length: n }, (_, i) => list[Math.floor(i * list.length / n)]));
      const wide = p => { const q = new Path2D(p), out = new Path2D(); dxs.forEach(dx => out.addPath(q, new DOMMatrix([1, 0, 0, 1, dx, 0]))); return out; };
      const plan = ({ to, from }) => {
        if (!from.length) return null;
        const f = every(polys(from).flatMap(p => every(p[0], 160)), 900).map(at).filter(Boolean);
        if (!f.length) return null;
        let w = 0;
        const tp = polys(to).filter(p => {
          const q = every(p[0], 50).map(at).filter(Boolean); if (!q.length) return false;
          let near = 1e9, most = 0;
          for (const a of q) { let b = 1e9; for (const c of f) { const e = (a[0] - c[0]) ** 2 + (a[1] - c[1]) ** 2; if (e < b) b = e; } near = Math.min(near, b); most = Math.max(most, b); }
          if (Math.sqrt(near) >= 14) return false;
          w = Math.max(w, Math.min(far, Math.sqrt(most) * 1.15)); return true;
        });
        const d = tp.length && path({ type: "MultiPolygon", coordinates: tp }); if (!d) return null;
        const o = { to: wide(d), from: wide(from.map(g => path(g) || "").join("")), w };
        all.addPath(o.to); return o;
      };
      return { gain: gain.map(plan).filter(Boolean), loss: loss.map(plan).filter(Boolean), all, dxs };
    }
    moStep() {
      const mo = this.mo, x = (performance.now() - mo.t0) / mo.ms;
      if (x >= 1 || mo.key() !== mo.k0) { this.mo = null; mo.done(); return false; } // (the map is drawn as it is now)
      const e = x < 0.5 ? 4 * x ** 3 : 1 - (2 - 2 * x) ** 3 / 2, dpr = this.dpr, W = mo.old.width, H = mo.old.height;
      const start = (cv, img) => { const c = cv.getContext("2d"); c.setTransform(1, 0, 0, 1, 0, 0); c.globalCompositeOperation = "source-over"; c.clearRect(0, 0, W, H); if (img) c.drawImage(img, 0, 0); c.setTransform(dpr, 0, 0, dpr, 0, 0); c.lineJoin = "round"; return c; };
      // a shape's front, so far out: its holder's land and a band round it
      const reach = (c, s, k, more = 0) => { c.fill(s.from); const w = 2 * (s.w * k + more); if (w > 0) { c.lineWidth = w; c.stroke(s.from); } };
      const ctx = this.ctx; ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.drawImage(mo.now, 0, 0);
      ctx.globalAlpha = 1 - e; ctx.drawImage(mo.rest, 0, 0); ctx.globalAlpha = 1;
      if (mo.gain.length) {
        const c = start(mo.a, mo.old), keep = new Path2D(); mo.gain.forEach(s => keep.addPath(s.to));
        c.globalCompositeOperation = "destination-in"; c.fill(keep);
        mo.gain.forEach(s => { c.save(); c.clip(s.to);
          c.globalCompositeOperation = "source-atop"; c.fillStyle = c.strokeStyle = this.col.dark ? "#0b1417" : "#ffffff"; reach(c, s, e, 0.8);
          c.globalCompositeOperation = "destination-out"; reach(c, s, e); c.restore(); });
        if (mo.land) { c.globalCompositeOperation = "destination-in"; c.setTransform(1, 0, 0, 1, 0, 0); c.drawImage(mo.land, 0, 0); }
        ctx.drawImage(mo.a, 0, 0);
      }
      if (mo.loss.length) { // (the other way: what's left of the old land shrinks back)
        const m = start(mo.m); mo.loss.forEach(s => { m.save(); m.clip(s.to); reach(m, s, 1 - e); m.restore(); });
        const c = start(mo.b, mo.old); c.globalCompositeOperation = "destination-in"; c.setTransform(1, 0, 0, 1, 0, 0); c.drawImage(mo.m, 0, 0);
        ctx.drawImage(mo.b, 0, 0);
      }
      if (mo.n0) { // (the old names go, then the new ones come)
        ctx.setTransform(1, 0, 0, 1, 0, 0);
        ctx.globalAlpha = Math.max(0, 1 - 2.5 * x); ctx.drawImage(mo.n0, 0, 0);
        ctx.globalAlpha = Math.max(0, 2.5 * x - 1.5); ctx.drawImage(mo.n1, 0, 0); ctx.globalAlpha = 1;
      }
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      this.requestDraw();
      return true;
    }
    // The world's disputed territories (data/disputes.json; Learning mode only, set by the app as `disputes`): a dotted
    // outline round each area, and a dotted ring round each speck (Dokdo, Rockall) and each area too small to see (under
    // SMALL_DSP px across). A map with its own dotted disputed lines (India, Egypt) keeps those and shows only the rings.
    // `showDisputes` false (the Disputed chip off): none drawn but the one picked; all can still be tapped.
    drawDisputes() {
      const ds = this.disputes;
      if (!ds || !ds.length) return;
      const ctx = this.ctx, P = this.projection(), own = !!(this.geo && this.geo.disputed), show = this.showDisputes !== false;
      // (on the globe, the shapes' paths for this view: globePath)
      const path = d3.geoPath(P, ctx), globe = this.mode !== "flat";
      const fill = sh => { if (globe) ctx.fill(this.globePath(sh)); else { ctx.beginPath(); path(sh); ctx.fill(); } };
      const stroke = sh => { if (globe) ctx.stroke(this.globePath(sh)); else { ctx.beginPath(); path(sh); ctx.stroke(); } };
      ctx.save(); ctx.strokeStyle = this.col.fg; ctx.globalAlpha = 0.65; ctx.lineCap = "round";
      const grey = "rgba(128, 128, 128, 0.55)"; // the tapped one (`selDispute`) is filled grey while its card is open
      const off = globe ? null : this.flatOffscreen(); // (flat map: a shape wholly off screen would draw nothing)
      const rings = this.disputeRings();
      // each copy of the world on screen (the world's wrapping flat map; elsewhere just the one): the shapes as drawn for
      // the first copy, moved across by dx
      this.copies().forEach(dx => {
        ctx.setTransform(this.dpr, 0, 0, this.dpr, this.dpr * dx, 0);
        ds.forEach(d => {
          const sel = !!this.selDispute && d.id === this.selDispute.id, S = this.disputeShapes(d), shape = S && !(off && off(S.fill, dx));
          if (shape && sel) { ctx.globalAlpha = 1; ctx.fillStyle = grey; fill(S.fill); ctx.globalAlpha = 0.65; }
          if (shape && (show || sel) && (!own || sel)) { ctx.lineWidth = 1.3; ctx.setLineDash([0.1, 3.2]); stroke(S.line); }
          // a speck's islands (the Spratlys, Senkaku...: the world map's shapes leave them out), in the land's colour, grey
          // when picked; from close enough that they're more than a dot
          const rp = d.isles && d.ring && this.pxPerDeg() >= 25 && this.visible(d.ring) && P(d.ring); // (only near the screen)
          if (rp && rp[0] + dx > -300 && rp[0] + dx < this.w + 300 && rp[1] > -300 && rp[1] < this.h + 300) {
            ctx.save(); ctx.globalAlpha = 1; ctx.setLineDash([]); ctx.fillStyle = sel ? grey : this.col.land;
            ctx.strokeStyle = this.col.coast || this.col.fg; ctx.lineWidth = 0.6;
            if (globe) { const g = this.globePath(d.isles); ctx.fill(g); ctx.stroke(g); } else { ctx.beginPath(); path(d.isles); ctx.fill(); ctx.stroke(); }
            // (most are far smaller than a pixel: each island at least a dot, so you can see where they are)
            ctx.beginPath();
            isleDots(d).forEach(ll => { if (!this.visible(ll)) return; const q = P(ll); if (q) { ctx.moveTo(q[0] + 2.2, q[1]); ctx.arc(q[0], q[1], 2.2, 0, 2 * Math.PI); } });
            ctx.fill(); ctx.stroke();
            ctx.restore();
          }
          const r = rings.get(d);
          if (r && (show || sel) && r[0] + dx > -20 && r[0] + dx < this.w + 20) {
            ctx.beginPath(); ctx.arc(r[0], r[1], DSP_RING, 0, 2 * Math.PI);
            if (sel) { ctx.globalAlpha = 1; ctx.fillStyle = grey; ctx.fill(); ctx.globalAlpha = 0.65; }
            ctx.lineWidth = 1.5; ctx.setLineDash([0.1, 3]); ctx.stroke();
          }
        });
      });
      ctx.restore();
    }
    // A dispute's shapes as drawn now, { fill: its area (the highlight, taps), line: its dotted outline }, or null (a
    // speck: a ring only). Fitted to the land drawn under it (tools/build_disputes.py, tools/fit_disputes.py): on the
    // world map the finer level's own pieces when that's drawn (but whole, its 1:10m shape, for one mostly at sea), else
    // the fit to the 1:50m map (s50) or, while the globe spins light, to the 1:110m one (s110); on a country map the fit
    // to that map (the app's `shape`), or to its detail level when that's drawn (`detail`).
    disputeShapes(d) {
      const W = this.tierOn;
      if (W && this.geo && this.geo.tiers) {
        const sea = TIERS.find(T => T.key === W.key).index.sea || [];
        if (!sea.includes(d.id)) {
          const m = W.dsp || (W.dsp = new Map());
          if (!m.has(d.id)) {
            const ps = W.disputes.filter(p => p.id === d.id);
            m.set(d.id, ps.length ? { fill: { type: "GeometryCollection", geometries: ps.map(p => p.geometry) },
              line: { type: "GeometryCollection", geometries: ps.map(p => p.outline) } } : null);
          }
          return m.get(d.id); // (none: not in the tiles on screen, so off it)
        }
      }
      const g = this.geo && this.geo.tiers ? (this.mode === "globe" && this.drawLevel() === "light" ? d.s110 : d.s50) || d.shape
        : (this.detailOn && d.detail) || d.shape;
      if (!g) return null;
      return g._dsp || (g._dsp = { fill: g, line: g });
    }
    // where each ring is on screen (the first copy of a wrapping flat map): a speck's (`ring`), and an area's when it's
    // under SMALL_DSP px across (its box's middle), so it can be seen and tapped. Map(dispute -> [x, y]), for this view.
    disputeRings() {
      const vk = this.mode + "," + this.t.x + "," + this.t.y + "," + this.t.k + "," + this.w + "," + this.h + "," + (this.tierOn && this.tierOn.sig) + "," + this.detailOn;
      if (this.dspRings && this.dspRings.key === vk && this.dspRings.ds === this.disputes) return this.dspRings.map;
      const P = this.projection(), path = d3.geoPath(P), map = new Map(), V = this.mode === "globe" ? this.gpCache().V : null;
      for (const d of this.disputes || []) {
        if (d.ring) { if (this.visible(d.ring)) { const p = P(d.ring); if (p) map.set(d, p); } continue; }
        const S = this.disputeShapes(d);
        if (!S) continue;
        const [[x0, y0], [x1, y1]] = (V && gpBounds(V, S.fill)) || path.bounds(S.fill); // (d3's took a third of a frame on the globe)
        if (isFinite(x0) && x1 - x0 < SMALL_DSP && y1 - y0 < SMALL_DSP) map.set(d, [(x0 + x1) / 2, (y0 + y1) / 2]);
      }
      this.dspRings = { key: vk, ds: this.disputes, map };
      return map;
    }
    // On the flat map: a test (g, dx) for whether a shape drawn with this.projection(), moved dx px across (another copy
    // of the world), is wholly off screen (so it would draw nothing). The shape's box is taken once per map size in the map's own units (zoom 1, not cut to the map's edges, as
    // this.projection() isn't); at zoom k it's that box times k, give or take what d3's resampling does at each scale:
    // each path keeps within about 0.7 px (at its own scale) of the true curve, so 1.5 units of the box, times k, cover
    // it, and a few pixels the dotted line's width.
    flatOffscreen() {
      if (!this.offBoxes || this.offBoxes.flat !== this.flat) {
        const base = this.style.factory().scale(this.flat.scale()).translate(this.flat.translate());
        if (!this.wrap && base.rotate && this.flat.rotate) base.rotate(this.flat.rotate());
        this.offBoxes = { flat: this.flat, path: d3.geoPath(base), box: new WeakMap() }; // (weak: the finer levels' shapes come and go)
      }
      const O = this.offBoxes, t = this.t, m = 1.5 * t.k + 6;
      return (g, dx = 0) => {
        let b = O.box.get(g);
        if (!b) O.box.set(g, (b = O.path.bounds(g)));
        if (!(isFinite(b[0][0]) && isFinite(b[1][1]))) return false;
        const x = t.x + dx;
        return b[1][0] * t.k + x < -m || b[0][0] * t.k + x > this.w + m || b[1][1] * t.k + t.y < -m || b[0][1] * t.k + t.y > this.h + m;
      };
    }
    // The dispute under a tap, or null: inside an area (its shape as drawn now) or a speck's islands; else, over the sea,
    // a speck's island dots or ring, or a small area, within a finger's reach (DSP_SEA_REACH); over land, a ring only
    // within its drawn circle, once zoomed in past a whole country's size (so a tap on Taiwan or Somaliland at world
    // zoom isn't taken by a neighbouring speck's ring) and only while the rings are shown.
    disputeAt(x, y) {
      const ds = this.disputes;
      if (!ds || !ds.length) return null;
      const P = this.projection(), ll = this.lonLatAt(x, y), show = this.showDisputes !== false, ppd = this.pxPerDeg();
      if (ll) for (const d of ds) {
        const S = this.disputeShapes(d);
        if ((S && d3.geoContains(S.fill, ll)) || (d.isles && d3.geoContains(d.isles, ll))) return d;
      }
      const onLand = !!(this.landAt(x, y) || this.greyAt(x, y)), copies = this.copies(); // (grey land too: Dhekelia by Northern Cyprus)
      // a speck's island dots (drawn from close enough)
      if (!onLand && ppd >= 25) {
        let bi = null, bdi = DSP_SEA_REACH;
        for (const d of ds) if (d.isles && d.ring && this.visible(d.ring)) {
          const rp = P(d.ring); if (!rp || Math.abs(rp[1] - y) > 400) continue;
          for (const q0 of isleDots(d)) { const q = this.visible(q0) && P(q0); if (!q) continue;
            for (const dx of copies) { const dd = Math.hypot(q[0] + dx - x, q[1] - y); if (dd < bdi) { bdi = dd; bi = d; } } }
        }
        if (bi) return bi;
      }
      // the nearest ring (a speck's, or a small area's)
      let best = null, bd = onLand ? (show && ppd >= 15 ? DSP_RING + 3 : 0) : DSP_SEA_REACH;
      this.disputeRings().forEach((p, d) => {
        for (const dx of copies) { const dd = Math.hypot(p[0] + dx - x, p[1] - y); if (dd < bd) { bd = dd; best = d; } }
      });
      if (best || onLand) return best;
      // an area's edge within reach over the sea (the Falklands, the Kurils): the nearest
      let nb = null, nbd = DSP_SEA_REACH;
      const path = d3.geoPath(P);
      for (const d of ds) {
        const S = this.disputeShapes(d); if (!S) continue;
        const [[x0, y0], [x1, y1]] = path.bounds(S.fill);
        if (!isFinite(x0) || !copies.some(dx => x >= x0 + dx - nbd && x <= x1 + dx + nbd && y >= y0 - nbd && y <= y1 + nbd)) continue;
        const gap = this.coastGap({ geometry: S.fill }, x, y, nbd);
        if (gap < nbd) { nbd = gap; nb = d; }
      }
      return nb;
    }
    // insets' frames (Spain's Canaries): a screen-aligned rectangle round each projected frame, like a border line
    drawFrames() {
      // names on grey areas (Bir Tawil, unclaimed), small and muted, once there's room
      if (this.geo && this.geo.labels && this.mode === "flat" && this.pxPerDeg() > 40) {
        const ctx = this.ctx, P = this.projection();
        ctx.save(); ctx.font = "italic 600 10px system-ui, sans-serif"; ctx.textAlign = "center"; ctx.textBaseline = "middle";
        this.geo.labels.forEach(l => { const p = P(l.ll); if (!p) return;
          ctx.lineWidth = 3; ctx.strokeStyle = this.col.halo; ctx.strokeText(l.text, p[0], p[1]); ctx.fillStyle = this.col.fg; ctx.fillText(l.text, p[0], p[1]); });
        ctx.restore();
      }
      const fr = this.geo && this.geo.frames;
      if (!fr || this.mode !== "flat") return;
      const ctx = this.ctx, P = this.projection();
      ctx.save(); ctx.strokeStyle = this.col.border; ctx.lineWidth = 1;
      fr.forEach(ring => {
        const pts = ring.map(p => P(p)).filter(Boolean);
        if (!pts.length) return;
        const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
        ctx.strokeRect(d3.min(xs), d3.min(ys), d3.max(xs) - d3.min(xs), d3.max(ys) - d3.min(ys));
      });
      ctx.restore();
    }
    // A scale bar (trial, 2026-11-26): bottom left of the main flat map, in km and miles, measured where it's drawn
    // (on a world map the scale changes with latitude; inside an inset such as the half-size Azores it doesn't apply)
    drawScaleBar() {
      if (this.mode !== "flat" || this.canvas.id !== "map" || this.opts.noScaleBar) return;
      const ctx = this.ctx, x0 = 12, y = this.h - 12 - (this.foot || 0), want = 90; // aim for a bar about 90 px long (above a timeline's bar: `foot`)
      const a = this.lonLatAt(x0, y), b = this.lonLatAt(x0 + want, y);
      if (!a || !b) return;
      const nice = v => { const p = Math.pow(10, Math.floor(Math.log10(v))); const m = v / p; return (m >= 5 ? 5 : m >= 2 ? 2 : 1) * p; };
      const kmPerPx = d3.geoDistance(a, b) * 6371 / want;
      if (!(kmPerPx > 0)) return;
      // (across the edge of an inset, the US map's Alaska or Hawaii, the distance means nothing: the two halves differ, no bar)
      const m = this.lonLatAt(x0 + want / 2, y), h1 = m ? d3.geoDistance(a, m) : 0, h2 = m ? d3.geoDistance(m, b) : 0;
      const whole = Math.max(h1, h2) < 1.5 * Math.min(h1, h2);
      const km = nice(want * kmPerPx), mi = nice(want * kmPerPx / 1.609344);
      const wKm = km / kmPerPx, wMi = mi * 1.609344 / kmPerPx;
      const fmt = v => (v >= 1 ? v.toLocaleString("en-GB") : String(v));
      ctx.save();
      ctx.font = "600 10px system-ui, sans-serif"; ctx.textBaseline = "middle"; ctx.lineCap = "butt";
      const bar = (w, yy, label) => {
        ctx.strokeStyle = this.col.halo; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(x0, yy); ctx.lineTo(x0 + w, yy); ctx.stroke();
        ctx.strokeStyle = this.col.fg; ctx.lineWidth = 1.5; ctx.beginPath();
        ctx.moveTo(x0, yy - 3); ctx.lineTo(x0, yy); ctx.lineTo(x0 + w, yy); ctx.lineTo(x0 + w, yy - 3); ctx.stroke();
        ctx.lineWidth = 3; ctx.strokeStyle = this.col.halo; ctx.strokeText(label, x0 + w + 5, yy - 1);
        ctx.fillStyle = this.col.fg; ctx.fillText(label, x0 + w + 5, yy - 1);
      };
      if (whole) { bar(wKm, y - 13, `${fmt(km)} km`); bar(wMi, y, `${fmt(mi)} mi`); }
      // each inset's own scale bar (fixed in map coordinates, so it zooms with the inset and stays right)
      const P = this.projection();
      let kmBar = null; // each inset's km bar, then its miles bar 12 px below it (in map units they crowd when zoomed out)
      const bars = this.geo && this.geo.scaleBars || [], barLen = b => { const a = P(b.from), z = P(b.to); return a && z ? Math.hypot(z[0] - a[0], z[1] - a[1]) : 0; };
      const boxes = bars.length ? this.geo.countries.flatMap(c => [c.shape, ...(c.isles || [])]).filter(s => s && s.square).map(s => { const q = s.ring.map(r => P(r)); return [d3.min(q, r => r[0]), d3.min(q, r => r[1]), d3.max(q, r => r[0]), d3.max(q, r => r[1])]; }) : [];
      bars.forEach((sb, i) => {
        let p = P(sb.from); const q0 = P(sb.to);
        if (!p || !q0) return;
        const isMi = / mi$/.test(sb.label);
        if (!isMi && bars[i + 1] && / mi$/.test(bars[i + 1].label) && barLen(bars[i + 1]) >= 12) { // room for the miles bar inside the box
          ctx.font = "600 9px system-ui, sans-serif";
          const bx = boxes.find(b => p[0] >= b[0] && p[0] <= b[2] && p[1] >= b[1] && p[1] <= b[3]);
          // (and its label: Costa Rica's Cocos Island's ran off the right)
          if (bx) p = [Math.max(bx[0] + 6, Math.min(p[0], bx[2] - 7 - Math.max(...[sb, bars[i + 1]].map(b => barLen(b) + ctx.measureText(b.label).width)))), Math.max(bx[1] + 10, Math.min(p[1], bx[3] - 18))];
        }
        if (isMi) { if (!kmBar) return; p = [kmBar[0], kmBar[1] + 12]; }
        const len = Math.hypot(q0[0] - P(sb.from)[0], q0[1] - P(sb.from)[1]);
        const q = [p[0] + len, p[1]]; // level, however the projection curves the parallel
        kmBar = isMi ? null : (len >= 12 ? p : null);
        if (len < 12) return; // too small to read at this zoom
        ctx.font = "600 9px system-ui, sans-serif";
        ctx.strokeStyle = this.col.halo; ctx.lineWidth = 3.5; ctx.beginPath(); ctx.moveTo(p[0], p[1]); ctx.lineTo(q[0], q[1]); ctx.stroke();
        ctx.strokeStyle = this.col.fg; ctx.lineWidth = 1.3; ctx.beginPath();
        ctx.moveTo(p[0], p[1] - 3); ctx.lineTo(p[0], p[1]); ctx.lineTo(q[0], q[1]); ctx.lineTo(q[0], q[1] - 3); ctx.stroke();
        ctx.lineWidth = 3; ctx.strokeStyle = this.col.halo; ctx.strokeText(sb.label, q[0] + 4, q[1] - 1);
        ctx.fillStyle = this.col.fg; ctx.fillText(sb.label, q[0] + 4, q[1] - 1);
      });
      ctx.restore();
    }
    drawFlat() {
      const ctx = this.ctx, t = this.t, col = this.col;
      // (the world map zoomed out: the middle level, as on the globe, once it's built)
      const mid = this.wrap && this.geo.tiers && !this.geo.tierTile && GG.midLevel ? this.midShapes() : null;
      if (!this.flatPaths || this.flatPaths.mid !== !!mid) {
        const path = d3.geoPath(this.flat), S = mid || { feats: this.geo.f50, coast: this.geo.coast50, borders: this.geo.borders50, lakes: this.geo.lakes };
        const sphere = new Path2D();
        if (this.wrap) sphere.rect(0, 0, this.BW, this.BH);
        else if (this.style.fit) sphere.rect(-this.BW * 20, -this.BH * 20, this.BW * 41, this.BH * 41); // sea all round the US (and out to a timeline's far lands: from Denmark to Iceland)
        else sphere.addPath(new Path2D(path({ type: "Sphere" })));
        this.flatPaths = {
          sphere, path, S, mid: !!mid,
          features: S.feats.map(f => ({ f, p: new Path2D(path(f) || "") })),
          borders: new Path2D(path(S.borders) || ""),
          coast: new Path2D(path(S.coast) || ""),
          // zoomed right out, the 1:50m detail is finer than a pixel and slow to stroke: lighter lines then
          coastLo: this.geo.coast110 ? new Path2D(path(this.geo.coast110) || "") : null,
          bordersLo: this.geo.borders110 ? new Path2D(path(this.geo.borders110) || "") : null,
          lakes: S.lakes ? new Path2D(path(S.lakes) || "") : null,
          nations: this.geo.nationBorders ? new Path2D(path(this.geo.nationBorders) || "") : null,
          disputed: this.geo.disputed ? new Path2D(path(this.geo.disputed) || "") : null,
          outlines: this.geo.outlines ? new Map(this.geo.outlines.map(f => [f, new Path2D(path(f) || "")])) : null, // (island groups)
          lines: this.geo.lines ? new Map(this.geo.lines.map(f => [f, new Path2D(path(f) || "")])) : null, // (the Rivers games)
        };
      }
      const P = this.flatPaths;
      // zoomed in: pieces (one polygon or line each, with its box) so the ones off screen can be skipped
      const cull = t.k >= 2.5;
      if (cull && !P.pieces) {
        const piece = g => { const d = P.path(g); return d ? { p: new Path2D(d), b: P.path.bounds(g) } : null; };
        const linePieces = g => g ? piecesOf(g).map(piece).filter(Boolean) : [];
        P.pieces = {
          features: new Map(P.features.map(({ f }) => [f, piecesOf(f).map(piece).filter(Boolean)])),
          coast: linePieces(P.S.coast), borders: linePieces(P.S.borders), lakes: linePieces(P.S.lakes),
        };
      }
      // zoomed in on a country map with a detail level: its tiles replace the light shapes and lines (once all the
      // tiles on screen have loaded; until then the light map shows)
      const D = this.detailReady();
      this.detailOn = !!D;
      // zoomed in on the world map: its finer level (1:10m, then full resolution), once the tiles on screen are in
      this.tierOn = null;
      const W = D ? null : this.tierReady(), WF = W && this.tierFlat(W);
      const SM = D || W ? null : this.smallFlat(); // (the small lakes and islands the 1:50m map leaves out)
      // the land in layers: one, or (zoomed in across the edge of what a country map's detail tiles cover) the light map
      // beyond that edge and the detail level within it, each clipped to its side
      const groupsOf = list => { const gs = new Map(); list.forEach(o => { const c = this.fillFor(o.f); if (!gs.has(c)) gs.set(c, []); gs.get(c).push(o); }); return gs; };
      const layers = (D && D.window ? [{ D: null, out: true }, { D, clip: D.window }] : [{ D }])
        .map(L => ({ ...L, groups: groupsOf(L.D ? L.D.feats : WF ? WF.feats : SM ? P.features.concat(SM.feats) : P.features) }));
      const lo = t.k < 1.6 && !P.mid && P.coastLo && this.geo.coast110 !== this.geo.coast50;
      const Wk = this.BW * t.k;
      // the terrain, drawn once for the whole screen on the graphics card (js/glraster.js), if it can be
      this.glRelief = this.terrain && this.relief && this.wrap && GG.glRaster ? GG.glRaster.render(this, this.reliefPic()) : null;
      if (this.wantLand) this.landNow = { key: D ? null : W ? W.sig : "50m" + (cull ? "+" : "") + (SM ? SM.n : ""), copies: new Map() };
      this.copies().filter(dx => t.x + dx + Wk > 0 && t.x + dx < this.w).forEach(dx => { // only copies on screen
        ctx.setTransform(this.dpr * t.k, 0, 0, this.dpr * t.k, this.dpr * (t.x + dx), this.dpr * t.y);
        // the part of the base map on screen for this copy
        const x0 = (-t.x - dx) / t.k, x1 = (this.w - t.x - dx) / t.k, y0 = -t.y / t.k, y1 = (this.h - t.y) / t.k;
        const on = b => b[1][0] >= x0 && b[0][0] <= x1 && b[1][1] >= y0 && b[0][1] <= y1;
        const visible = (list, out = new Path2D()) => { list.forEach(o => { if (on(o.b)) out.addPath(o.p); }); return out; };
        const plus = (p, more) => (SM ? visible(SM[more], new Path2D(p)) : p); // (with the small ones)
        const lakesNow = () => (WF ? (WF.lakes.length ? visible(WF.lakes) : null) : P.lakes ? plus(cull ? visible(P.pieces.lakes) : P.lakes, "lakes") : null);
        const coastNow = () => (WF ? visible(WF.coast) : plus(cull ? visible(P.pieces.coast) : lo ? P.coastLo : P.coast, "isles"));
        ctx.fillStyle = col.sea; ctx.fill(P.sphere);
        if (P.outlines) this.drawGroups(ctx, t.k, f => P.outlines.get(f), true);
        // a layer's side: the detail level's window, or what's outside it (the screen less the window)
        const side = L => {
          if (L.clip) { ctx.clip(L.clip); return; }
          if (!L.out) return;
          const o = new Path2D(); o.rect(x0 - 1, y0 - 1, x1 - x0 + 2, y1 - y0 + 2); o.addPath(D.window); ctx.clip(o, "evenodd");
        };
        for (const L of layers) {
          ctx.save(); side(L);
          const relief = this.terrain && this.relief && (this.wrap || this.style.fit);
          const land = relief || this.wantLand || this.marks ? new Path2D() : null; // (all the land drawn: the terrain is kept to it, and the time machine's states)
          const keep = p => { if (land) land.addPath(p); };
          L.groups.forEach((ps, c) => {
            ctx.fillStyle = c;
            // land not yet a state, and detail tiles (cut at the tile edges): stroke in its own colour to hide the seams
            // (the world's tiles are filled as one path per colour, which leaves no seam)
            const seams = c === col.unformed || !!L.D;
            if (seams) { ctx.strokeStyle = c; ctx.lineWidth = (L.D ? 0.6 : 1) / t.k; }
            if (L.D) ps.forEach(({ p }) => { ctx.fill(p); ctx.stroke(p); keep(p); });
            else if (WF || cull) { const v = visible(WF ? ps : ps.flatMap(o => o.b ? o : P.pieces.features.get(o.f))); ctx.fill(v); if (seams) ctx.stroke(v); keep(v); }
            else ps.forEach(({ p }) => { ctx.fill(p); if (seams) ctx.stroke(p); keep(p); });
          });
          if (this.marks) {
            ctx.save(); ctx.clip(land);
            // (land that wasn't its part's kind then, stroked too in its own colour: the part's would show along its edge)
            this.marks.forEach(m => { const p = this.markPath(m); ctx.fillStyle = col[m.col]; ctx.fill(p); if (m.col !== "sel") { ctx.strokeStyle = col[m.col]; ctx.lineWidth = 1 / t.k; ctx.stroke(p); } });
            ctx.restore();
          }
          // the terrain, kept to the land as drawn: its shading comes from ETOPO's 1 km heights, and blurred or coarser than
          // the coast it spilled out to sea (jobs/align_disputes.md)
          if (relief) {
            ctx.save(); ctx.clip(land);
            if (this.wrap) this.drawFlatRelief(dx); else this.drawUSRelief();
            ctx.restore();
          }
          if (this.wantLand) this.landNow.copies.set(dx, { land, lakes: lakesNow(), coast: coastNow() });
          ctx.restore();
        }
        ctx.setTransform(this.dpr * t.k, 0, 0, this.dpr * t.k, this.dpr * (t.x + dx), this.dpr * t.y);
        ctx.lineJoin = "round";
        // (the finer levels have most lakes cut out of the land already)
        const lakes = lakesNow();
        if (lakes) { ctx.fillStyle = col.sea; ctx.fill(lakes); ctx.strokeStyle = col.coast; ctx.lineWidth = 0.5 / t.k; ctx.stroke(lakes); }
        for (const L of layers) {
          ctx.save(); side(L);
          ctx.strokeStyle = col.coast; ctx.lineWidth = 0.6 / t.k;
          ctx.stroke(L.D ? L.D.coast : coastNow());
          if (this.borders) {
            ctx.strokeStyle = col.border; ctx.lineWidth = 0.7 / t.k;
            const bp = this.bordersOverride ? this.overridePath(P) : L.D ? L.D.borders : WF ? visible(WF.borders) : cull ? visible(P.pieces.borders) : lo ? P.bordersLo : P.borders;
            this.underBorders(bp, t.k); ctx.stroke(bp);
          }
          ctx.restore();
        }
        if (this.borders && P.nations) { // the borders between the UK's nations, bolder so England, Scotland and Wales stand out
          ctx.strokeStyle = col.fg; ctx.globalAlpha = 0.55; ctx.lineWidth = 2 / t.k; ctx.stroke(P.nations); ctx.globalAlpha = 1;
        }
        // disputed borders (India's Kashmir and China lines): dotted, shown even with Borders off
        if (P.disputed) {
          ctx.strokeStyle = col.fg; ctx.globalAlpha = 0.7; ctx.lineWidth = 1.4 / t.k; ctx.lineCap = "round";
          ctx.setLineDash([0.1 / t.k, 3.2 / t.k]); ctx.stroke(P.disputed); ctx.setLineDash([]); ctx.lineCap = "butt"; ctx.globalAlpha = 1;
        }
        if (P.outlines) this.drawGroups(ctx, t.k, f => P.outlines.get(f));
        if (P.lines) this.drawLineParts(ctx, t.k, f => P.lines.get(f));
        this.drawReserves(ctx, null, t.k, cull ? on : null);
        this.drawHistory(ctx, t.k);
      });
    }
    // The land as it was last drawn, for a layer that has to end exactly at the coast on screen (the time machine's states;
    // it sets `wantLand`): landNow = { key (which level of detail), copies: Map(the copy's offset -> { land, lakes (water on
    // it, where the level doesn't cut them out), coast: Path2Ds, in the flat map's own units or the globe's pixels }) }
    // What the globe draws now: "full" (the 1:50m map), "mid" (geo.js, GG.midLevel) or "light" (the 1:110m map). Full
    // whenever it stands still or is zoomed in (k >= 4: only a small part is drawn); while it spins, the level picked as
    // the gesture began (spinLevel); light only while the splash covers the map (keeps it smooth) and until the middle level is
    // built, a moment after the start: it leaves out most small islands.
    // The world map itself goes by the zoom alone, moving or still, on any device: the middle level zoomed out, then "full",
    // which there means its tiled levels (TIERS). It used to change as the globe started and stopped, and the coast flickered
    // (the user, 2026-12-25).
    drawLevel() {
      if (GG.splashShowing) return "light";
      if (this.geo.tiers && !this.geo.tierTile) return GG.midLevel && this.pxPerDeg() < MID_PPD * (this.tierLast === "mid" ? TIER_HOLD : 1) ? "mid" : "full";
      if (!this.moving || this.t.k >= 4 || this.geo.f50 === this.geo.f110) return "full";
      return this.spinLevel === "full" ? "full" : GG.midLevel ? "mid" : "light";
    }
    // the shapes for drawLevel: { level, feats, coast, borders, lakes }. The middle level stands in only for the world
    // map's own shapes (a game's parts, a country map's regions keep theirs); its features are made once per map.
    // On the world map zoomed in, the finer level (tierReady: its lines are lists, one per tile; no lakes, they're cut out
    // of the land). `key` names the set (Earth mode keeps its mask's path by it). Also for the flat map (Earth mode).
    landSet() {
      const g = this.geo, level = this.mode === "globe" ? this.drawLevel() : "full";
      this.tierOn = null;
      if (level === "full") {
        const W = this.tierReady();
        if (W) return { level, key: W.sig, feats: W.feats, coast: W.coast, borders: W.borders, lakes: W.lakes, tier: W };
      }
      if (level === "light") return { level, feats: g.f110, coast: g.coast110, borders: g.borders110, lakes: g.lakes ? g.lakes110 : null };
      const M = GG.midLevel;
      if (level === "full" || !M) return this.withSmall({ level: "full", feats: g.f50, coast: g.coast50, borders: g.borders50, lakes: g.lakes });
      return this.withSmall({ level, ...this.midShapes() });
    }
    // the middle level's shapes for this map: { feats, coast, borders, lakes }
    midShapes() {
      const g = this.geo, M = GG.midLevel;
      if (!this.midSet || this.midSet.geo !== g || this.midSet.f50 !== g.f50 || this.midSet.M !== M) {
        const feats = g.f50.map(f => {
          const m = M.geom.get(f.id);
          if (!m || m.src !== f.geometry) return f;
          const o = {}; // (not the caches made from the full shape: _gp, _pieces... start with "_")
          for (const k in f) if (k[0] !== "_") o[k] = f[k];
          o.geometry = m.geometry;
          return o;
        });
        this.midSet = { geo: g, f50: g.f50, M, feats };
      }
      const swap = (mine, theirs, mid) => (mine && mine === theirs ? mid : mine);
      return { feats: this.midSet.feats, coast: swap(g.coast50, M.src.coast, M.coast), borders: swap(g.borders50, M.src.borders, M.borders),
        lakes: g.lakes ? swap(g.lakes, M.src.lakes, M.lakes) : null };
    }
    // The small lakes and islands the 1:50m map (and the middle level) leaves out, but the finer levels have (GG.worldSmall):
    // those about two pixels across or more at this zoom, the same ones moving and still, so nothing comes and goes but by size.
    // { n: how many bands of them, feats, isles, lakes: [shapes] }, or null. In the Islands game the lakes only (its own land).
    smallNow() {
      const g = this.geo, S = GG.worldSmall;
      if (!S || !g || !g.tiers || (this.mode === "flat" && !this.wrap)) return null;
      const ppd = this.pxPerDeg();
      const n = smallBands(S.map(b => b.size), ppd);
      if (!n) return null;
      const K = this.smallKept && this.smallKept.geo === g ? this.smallKept : (this.smallKept = { geo: g, sets: [], byId: new Map(g.countries.map(c => [c.id, c])) });
      if (!K.bands) K.bands = S.map(b => ({
        feats: g.tierTile ? [] : b.isles.map(f => { const o = capOf({ type: "Polygon", coordinates: piecesOf(f)[0].coordinates });
          return { type: "Feature", id: f.id, geometry: f.geometry, c: K.byId.get(f.id) || null, centroid: o.centroid, radius: Math.max(...piecesOf(f).map(q => d3.geoDistance(o.centroid, q.centroid) + q.radius)) }; }),
        lakes: g.lakes ? { type: "GeometryCollection", geometries: b.lakes.map(f => f.geometry) } : null }));
      return K.sets[n] || (K.sets[n] = (() => {
        const bs = K.bands.slice(0, n), feats = bs.flatMap(b => b.feats);
        return { n, feats, lakes: bs.map(b => b.lakes).filter(Boolean), isles: feats.length ? [{ type: "GeometryCollection", geometries: feats.map(f => f.geometry) }] : [], with: new Map() };
      })());
    }
    // a level's shapes (landSet) with those: lists, each made once
    withSmall(L) {
      const s = this.smallNow();
      if (!s) return L;
      const plus = (base, more) => { if (!base || !more.length) return base; if (!s.with.has(base)) s.with.set(base, [].concat(base, more)); return s.with.get(base); };
      return { ...L, key: L.level + "+" + s.n, feats: plus(L.feats, s.feats), coast: plus(L.coast, s.isles), lakes: plus(L.lakes, s.lakes) };
    }
    // the flat map's paths for them: { n, feats: [{ f, p, b }], lakes, isles: [{ p, b }] }
    smallFlat() {
      const s = this.smallNow();
      if (!s) return null;
      if (!s.flat || s.flat.of !== this.flat) {
        const path = d3.geoPath(this.flat), one = g => ({ p: new Path2D(path(g) || ""), b: path.bounds(g) });
        const feats = s.feats.map(f => ({ f, ...one(f.geometry) }));
        s.flat = { of: this.flat, n: s.n, feats, isles: feats, lakes: s.lakes.flatMap(piecesOf).map(one) };
      }
      return s.flat;
    }
    // the 1:50m map's shapes, for taps, with the small islands drawn
    lightFeats() { const s = this.smallNow(); return s && s.feats.length ? this.withSmall({ level: "full", feats: this.geo.f50 }).feats : this.geo.f50; }
    drawGlobe() {
      const ctx = this.ctx, col = this.col, proj = this.projection();
      const path = d3.geoPath(proj, ctx);
      // while spinning: the full map, the middle level or the 1:110m map, whichever this device draws in time (drawLevel)
      const L = this.landSet(), light = L.level === "light";
      const feats = L.feats;
      const centre = this.centre();
      const R = proj.scale(), half = Math.hypot(this.w, this.h) / 2;
      const view = half >= R ? Math.PI / 2 : Math.asin(half / R);
      ctx.beginPath(); path({ type: "Sphere" }); ctx.fillStyle = col.sea; ctx.fill();
      if (this.geo.outlines) this.drawGroups(ctx, 1, f => this.globePath(f), true);
      const groups = new Map();
      // zoomed in (much less than a hemisphere on screen): draw only the pieces in view
      // (the full-resolution tiles whole: their paths are made once and moved, hdPath)
      const hd = !!(L.tier && L.tier.key === "hd");
      // (the other tiled levels' tiles whole too, and the middle level, less the pieces off screen: globePath, "tier")
      const tier = (!!L.tier && !hd) || L.level === "mid", cull = !L.tier && L.level === "full" && view < 1.2, inView = o => d3.geoDistance(o.centroid, centre) <= view + o.radius;
      // the shapes' paths come from globePath: made fast, and kept while the globe stands still
      // (a finer level's lines are a list, one per tile)
      const lines = g => {
        const list = Array.isArray(g) ? g : null;
        if (hd) return this.hdPath(g, list || [g]);
        if (tier) return this.globePath(g, "tier", list);
        return cull ? this.globePath(g, "cull", () => (list || [g]).flatMap(piecesOf).filter(inView)) : this.globePath(g, "", list);
      };
      feats.forEach(f => {
        if (!inView(f)) return;
        const c = this.fillFor(f); if (!groups.has(c)) groups.set(c, []);
        if (cull) piecesOf(f).forEach(o => { if (inView(o)) groups.get(c).push(o); }); else groups.get(c).push(f);
      });
      const land = this.wantLand || (this.terrain && this.relief) ? new Path2D() : null; // (all the land drawn: the terrain is kept to it)
      groups.forEach((fs, c) => { const p = new Path2D(); fs.forEach(f => p.addPath(hd ? this.hdPath(f, [f], true) : this.globePath(f, tier ? "tier" : "", null, true))); ctx.fillStyle = c; ctx.fill(p); if (land) land.addPath(p); });
      // the terrain, kept to the land as drawn (blurred or coarser than the coast, it spilled out to sea)
      if (this.terrain && this.relief) {
        ctx.save(); ctx.clip(land);
        ctx.imageSmoothingEnabled = true;
        const gr = GG.glRaster && GG.glRaster.render(this, this.reliefPic()), old = !gr && !(GG.glRaster && GG.glRaster.coming(this.reliefPic()));
        if (gr) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(gr, 0, 0); ctx.restore(); }
        else if (old) ctx.drawImage(this.globeRelief(this.moving ? 2.5 : 1), 0, 0, this.w, this.h); // 0.4 resolution while spinning
        ctx.restore();
      }
      ctx.lineJoin = "round";
      if (L.lakes) { const lk = lines(L.lakes); ctx.fillStyle = col.sea; ctx.fill(lk); ctx.strokeStyle = col.coast; ctx.lineWidth = 0.5; ctx.stroke(lk); }
      ctx.strokeStyle = col.coast; ctx.lineWidth = 0.6; ctx.stroke(lines(L.coast));
      if (this.wantLand) this.landNow = { key: L.key || L.level, copies: new Map([[0, { land, lakes: L.lakes ? lines(L.lakes) : null, coast: lines(L.coast) }]]) };
      if (this.borders) { ctx.strokeStyle = col.border; ctx.lineWidth = 0.7; const bl = lines(L.borders); this.underBorders(bl, 1); ctx.stroke(bl); }
      if (this.geo.outlines) this.drawGroups(ctx, 1, f => this.globePath(f));
      if (this.geo.lines) this.drawLineParts(ctx, 1, f => this.globePath(f));
      this.drawReserves(ctx, path, 1, null);
      ctx.beginPath(); path({ type: "Sphere" }); ctx.strokeStyle = col.halo; ctx.lineWidth = 1.5; ctx.stroke();
    }

    // ----- the world map's finer levels (TIERS, below) -----
    // The part of the world in view, grown by `grow` times its size: { boxes: [[w, s, e, n]] (lon/lat, w < e, either may be
    // past ±180), cap: on the globe, {c, r}: the circle of the globe on screen (its centre [lon, lat] and radius, radians) }
    viewArea(grow = 0) {
      if (this.mode === "globe") {
        const R = this.R0 * this.t.k, half = Math.hypot(this.w, this.h) / 2;
        const r = (half >= R ? Math.PI / 2 : Math.asin(half / R)) * (1 + grow), c = this.centre(), rd = r * DEG;
        const s = Math.max(-90, c[1] - rd), n = Math.min(90, c[1] + rd);
        let dl = 180;
        if (s > -90 && n < 90) { const q = Math.sin(Math.min(r, Math.PI / 2)) / Math.cos(c[1] * RAD); if (q < 1) dl = Math.asin(q) * DEG + 0.01; }
        return { cap: { c, r }, boxes: [[c[0] - dl, s, c[0] + dl, n]] };
      }
      const t = this.t, BW = this.BW, BH = this.BH;
      let x0 = -t.x / t.k, x1 = (this.w - t.x) / t.k, y0 = -t.y / t.k, y1 = (this.h - t.y) / t.k;
      const gx = (x1 - x0) * grow, gy = (y1 - y0) * grow;
      x0 -= gx; x1 += gx; y0 = Math.max(0, y0 - gy); y1 = Math.min(BH, y1 + gy);
      if (y1 <= y0) return { boxes: [] };
      const n = this.flat.invert([BW / 2, y0])[1], s = this.flat.invert([BW / 2, y1])[1];
      if (x1 - x0 >= BW) return { boxes: [[-180, s, 180, n]] };
      const w = this.flat.invert([mod(x0, BW), BH / 2])[0]; // (Patterson is cylindrical: longitude runs evenly across)
      return { boxes: [[w, s, w + (x1 - x0) / BW * 360, n]] };
    }
    // The world map's finer level to draw now (TIERS: 1:10m zoomed in, full resolution further in), or null for the
    // 1:50m map: { key, sig (its tiles, as a name), tiles, feats, coast: [lines], borders: [lines], disputes: [pieces] }.
    // Kept in this.tierOn for taps. Only the world map (geo.tiers), and on the globe only when it draws the full map.
    tierReady() {
      const g = this.geo;
      this.tierOn = null;
      if (g && g.tiers && !g.tierTile && !GG.splashShowing) tierIndex(MIDT); // (loaded before it's needed: it's one file)
      if (!g || !g.tiers || (this.mode === "flat" ? !this.wrap : this.drawLevel() !== "full")) { this.tierLast = null; return null; }
      // (a level on screen stays until a little below where it comes in, so a pinch about that point doesn't flip it)
      const ppd = this.pxPerDeg(), last = this.tierLast, want = TIERS.findIndex(T => ppd >= tierFrom(T, g) * (T.key === last ? TIER_HOLD : 1));
      this.tierLast = null;
      if (want < 0) return null;
      // (moving on to tiles that aren't here yet, the level below shows, and then stays until the map stops: the finer one
      // came and went with every tile, and the coast flickered; the user, 2026-12-25)
      if (!this.moving) this.tierDrop = 0;
      let A = null;
      for (let i = want; i < TIERS.length; i++) {
        const T = TIERS[i];
        if (T.file && g.tierTile) continue; // (the Islands game picks its islands from the other two)
        T.views.add(this);
        if (!tierIndex(T)) continue;
        A = A || this.viewArea(0.04); // (a little over: lines' widths, the globe's horizon)
        const need = cellsIn(T, A);
        if (need.length > T.keep * 0.75) continue; // (more than it keeps: they'd push each other out; a huge screen)
        // (the next level down too: it stands in until these are here)
        const es = need.map(name => tierTile(T, name, i <= want + 1));
        // the tiles just beyond the screen, ahead of a pan (as long as they'd all be kept with those on it)
        if (i === want) { const ahead = cellsIn(T, this.viewArea(T.ahead)); if (ahead.length <= T.keep * 0.75) ahead.forEach(name => tierTile(T, name, true)); }
        if (i < this.tierDrop) continue;
        if (!es.every(Boolean)) { if (this.moving) this.tierDrop = i + 1; } else { this.tierLast = T.key; return (this.tierOn = this.tierSet(T, g.tierTile ? es.map(e => g.tierTile(T.key, e)) : es)); }
      }
      return null;
    }
    tierSet(T, es) {
      // (its small lakes and islands, those big enough to see at this zoom: tools/even_levels.py)
      const g = this.geo, n = smallBands(TIER_SMALL, this.pxPerDeg()), sig = T.key + n + ":" + es.map(e => e.name).join(",");
      const old = this.tierSetKept;
      if (old && old.sig === sig && old.geo === g && old.es.every((e, i) => e === es[i])) return old;
      if (!this.tierById || this.tierById.geo !== g) this.tierById = { geo: g, map: new Map(g.countries.map(c => [c.id, c])) };
      const byId = this.tierById.map, feats = [], coast = [], borders = [], disputes = [], lakes = [];
      const mine = f => { if (f._geo !== g) { f._geo = g; f.c = byId.get(f.id) || null; } feats.push(f); };
      for (const e of es) {
        e.fc.features.forEach(mine);
        coast.push(e.fc.coast); borders.push(e.fc.borders);
        for (const b of (e.fc.bands || []).slice(0, n)) { b.feats.forEach(mine); if (b.isles) coast.push(b.isles); if (b.lakes && g.lakes) lakes.push(b.lakes); }
        (e.fc.disputes || []).forEach(d => disputes.push(d));
      }
      return (this.tierSetKept = { key: T.key, deg: T.index.deg, sig, geo: g, es, n, feats, coast, borders, disputes, lakes: lakes.length ? lakes : null });
    }
    // the tiles' paths on the flat map (made once per tile and map size): { feats: [{f, p, b: box}], coast, borders, lakes: [{p, b}] }
    tierFlat(W) {
      const path = this.tierPath && this.tierPath.flat === this.flat ? this.tierPath.path : (this.tierPath = { flat: this.flat, path: d3.geoPath(this.flat) }).path;
      const bs = W.es.map(e => {
        if (!e.flat || e.flat.flat !== this.flat) {
          const b = path.bounds(e.fc);
          e.flat = { flat: this.flat, b, feats: e.fc.features.map(f => ({ f, p: new Path2D(path(f) || ""), b })),
            coast: { p: new Path2D(path(e.fc.coast) || ""), b }, borders: { p: new Path2D(path(e.fc.borders) || ""), b }, bands: [] };
        }
        const F = e.flat, one = g => ({ p: new Path2D(path(g) || ""), b: path.bounds(g) });
        for (let i = F.bands.length; i < Math.min(W.n, (e.fc.bands || []).length); i++) {
          const B = e.fc.bands[i];
          F.bands.push({ feats: B.feats.map(f => ({ f, ...one(f) })), coast: B.isles && one(B.isles), lakes: B.lakes && one(B.lakes) });
        }
        return [F, ...F.bands.slice(0, W.n)];
      }).flat(), all = k => bs.map(o => o[k]).filter(Boolean);
      return { feats: bs.flatMap(o => o.feats), coast: all("coast"), borders: all("borders"), lakes: this.geo.lakes ? all("lakes") : [] };
    }
    // the tier's features near a point (the tiles round it), for taps
    tierNear(ll, m = 0) {
      const W = this.tierOn;
      if (!W || !ll) return null;
      return W.es.filter(e => { const [, w, s, ee, n] = e.cell; return ll[1] >= s - m && ll[1] <= n + m && [ll[0], ll[0] + 360, ll[0] - 360].some(l => l >= w - m && l <= ee + m); })
        .flatMap(e => [...e.fc.features, ...(e.fc.bands || []).slice(0, W.n).flatMap(b => b.feats)]);
    }

    // ----- the detail level (PLAN.md, "High-resolution coasts"; tools/detail.py): tiles of the country map fitted to a
    // full-resolution shoreline, used when zoomed in past the light map's detail. Returns the paths to draw, or null
    // (not zoomed in enough, no detail level, or a tile on screen still loading: it asks for a redraw when it arrives).
    detailReady() {
      const d = this.geo && this.geo.detail;
      if (!d || this.mode !== "flat" || this.wrap) return null;
      if (this.pxPerDeg() < 220) return null; // the light map is simplified to about 0.01°: fine until then
      const pts = [[0, 0], [this.w / 2, 0], [this.w, 0], [0, this.h / 2], [this.w, this.h / 2], [0, this.h], [this.w / 2, this.h], [this.w, this.h], [this.w / 2, this.h / 2]]
        .map(([x, y]) => this.lonLatAt(x, y)).filter(Boolean);
      if (!pts.length) return null;
      const vw = Math.min(...pts.map(p => p[0])), ve = Math.max(...pts.map(p => p[0]));
      const vs = Math.min(...pts.map(p => p[1])), vn = Math.max(...pts.map(p => p[1]));
      const w = vw - 0.5, e = ve + 0.5, s = vs - 0.5, n = vn + 0.5;
      const need = d.tiles.filter(([, tw, ts, te, tn]) => te > w && tw < e && tn > s && ts < n);
      if (!this.detailTiles || this.detailTiles.geo !== this.geo) {
        this.detailTiles = { geo: this.geo, map: new Map(), byId: new Map(this.geo.countries.map(c => [c.id, c])) };
      }
      const T = this.detailTiles;
      let ready = true;
      for (const [name] of need) {
        const tile = T.map.get(name);
        if (!tile) {
          T.map.set(name, { loading: true });
          fetch(d.dir + name + ".json", { priority: "low" }).then(r => r.json()).then(fc => {
            GG.fixWinding(GG.unpack(fc));
            fc.features.forEach(f => { f.c = T.byId.get(f.id) || null; });
            const gs = fc.features.map(f => f.geometry), box = coordBox(gs), cell = d.tiles.find(t => t[0] === name);
            T.map.set(name, { fc, box, cut: box && cell ? cutSides(gs, box, cell) : [false, false, false, false] });
            if (this.detailTiles === T) this.requestDraw();
          }).catch(() => T.map.delete(name));
          ready = false;
        } else if (!tile.fc) ready = false;
      }
      if (!ready || !need.length) return null;
      const path = d3.geoPath(this.flat), feats = [], coast = new Path2D(), borders = new Path2D(), fcs = [];
      for (const [name] of need) {
        const tile = T.map.get(name);
        if (tile.flat !== this.flat) {
          tile.flat = this.flat;
          tile.feats = tile.fc.features.map(f => ({ f, p: new Path2D(path(f) || "") }));
          tile.coast = new Path2D(path(tile.fc.coast) || ""); tile.borders = new Path2D(path(tile.fc.borders) || "");
        }
        tile.feats.forEach(o => feats.push(o)); coast.addPath(tile.coast); borders.addPath(tile.borders); fcs.push(tile.fc);
      }
      // The detail level's window: its tiles' cells within d.bounds, less where a tile's shapes are cut off short of its
      // cell (cutSides: the tiles were made for a smaller window than d.bounds says; San Marino's stop at 12.40°E, its
      // light map's Acquaviva reaches 12.386°; Lesotho's hold little of South Africa), so there the light map is drawn
      // and tapped, not blank "sea". (Where a coast ends short of the cell, the window keeps the cell: the light map's
      // coarser coast would poke out past the detail's cape.) A view that isn't all inside the window (zoomed in at
      // Sevastopol, near Ukraine's edge) gets the detail level inside it and the light map outside (`window`, drawFlat);
      // before, it kept the light map, so the edges of a country never got detail. A cut side is drawn by the tiles as a
      // line, so the window stops 1.5 px short of it.
      const B = d.bounds || [-Infinity, -Infinity, Infinity, Infinity], rects = [], q = 1.5 / this.pxPerDeg();
      for (const [name, tw, ts, te, tn] of need) {
        const { box: b, cut: c } = T.map.get(name);
        if (!b) continue;
        const r = [Math.max(B[0], c[0] ? b[0] + q : tw), Math.max(B[1], c[1] ? b[1] + q : ts),
          Math.min(B[2], c[2] ? b[2] - q : te), Math.min(B[3], c[3] ? b[3] - q : tn)];
        if (r[0] < r[2] && r[1] < r[3]) rects.push(r);
      }
      const inRects = ([x, y]) => rects.some(r => x >= r[0] && x <= r[2] && y >= r[1] && y <= r[3]);
      let across = false; // (the view sampled on a grid: is any of it outside the window?)
      for (let i = 0; i <= 6 && !across; i++) for (let j = 0; j <= 6 && !across; j++) {
        const ll = this.lonLatAt(this.w * i / 6, this.h * j / 6);
        if (ll && !inRects(ll)) across = true;
      }
      this.detailFcs = fcs; this.detailIn = across ? inRects : null;
      return { feats, coast, borders, window: across ? this.detailWindow(rects) : null };
    }

    // the detail level's window (a list of [w, s, e, n] boxes) as a path on the map (zoom 1), its edges following the
    // projection
    detailWindow(rects) {
      const key = rects.map(r => r.join(",")).join(";"), c = this.dwin;
      if (c && c.flat === this.flat && c.key === key) return c.p;
      const path = d3.geoPath(this.flat), p = new Path2D(), N = 16;
      for (const [w, s, e, n] of rects) {
        const ring = [];
        for (let i = 0; i <= N; i++) ring.push([w, s + (n - s) * i / N]);
        for (let i = 1; i <= N; i++) ring.push([w + (e - w) * i / N, n]);
        for (let i = 1; i <= N; i++) ring.push([e, n - (n - s) * i / N]);
        for (let i = 1; i <= N; i++) ring.push([e - (e - w) * i / N, s]);
        p.addPath(new Path2D(path({ type: "Polygon", coordinates: [ring] }) || ""));
      }
      this.dwin = { flat: this.flat, key, p };
      return p;
    }
    // Pieces of a map's parts that a timeline colours on their own (js/timelines.js, marksAt: New Zealand's regions, cut along
    // its old provinces; Brazil's states, cut along its first captaincies), rather than with the whole part. They reach out
    // to sea, and draw() keeps them to the land it has drawn. `ms` = [{ col: a colour key, gs: geometries }, ...] or null.
    setMarks(ms) { this.marks = ms && ms.length ? ms : null; this.requestDraw(); }
    // what a timeline lights in a year, when all of it is too small to see (the Torres Strait Islands, joining Queensland): ringed
    ringSpecks(ctx, proj) {
      const m = this.marks && this.marks.find(q => q.specks); if (!m) return;
      if (!m.box) m.box = m.gs.map(g => d3.geoBounds(g));
      const at = m.box.map(([[w, s], [e, n]]) => { const a = proj([w, n]), b = proj([e, s]); return [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2, Math.max(Math.abs(b[0] - a[0]), Math.abs(b[1] - a[1]))]; });
      if (at.some(q => q[2] >= SPECK)) return;
      ctx.lineWidth = 2.5; ctx.strokeStyle = this.col.sel;
      at.forEach(([x, y]) => { ctx.beginPath(); ctx.arc(x, y, 11, 0, 2 * Math.PI); ctx.stroke(); });
    }
    markPath(m) {
      if (m.flat !== this.flat) { m.flat = this.flat; m.p = new Path2D(d3.geoPath(this.flat)({ type: "GeometryCollection", geometries: m.gs }) || ""); }
      return m.p;
    }
    // A history layer (a "land" timeline, js/timelines.js: Russia's): `h` = { fc, year, colourOf } or null. Each piece is
    // tinted by whether it was held in that year (strong), held earlier but lost (pale), or annexed later without
    // recognition, or only claimed (hatched); today's border is outlined to compare with. colourOf(f, year): a holder's
    // own colour, when a timeline has several (null: the map's history colour). A piece with "sea" is land that was
    // water then (the Dutch polders, before they were drained: its held years are the years it was water): drawn as the
    // sea, with a coast, only in those years.
    setHistory(h) { this.history = h; this.requestDraw(); }
    drawHistory(ctx, k) {
      const h = this.history; if (!h) return;
      if (!this.histPaths || this.histPaths.flat !== this.flat || this.histPaths.fc !== h.fc) {
        const p = d3.geoPath(this.flat);
        this.histPaths = { flat: this.flat, fc: h.fc, today: new Path2D(p(h.fc.today) || ""),
          pieces: h.fc.features.map(f => ({ f, p: new Path2D(p(f) || "") })) };
      }
      if (!this.hatch) { // diagonal lines, for land annexed without recognition, or only claimed
        const c = document.createElement("canvas"); c.width = c.height = 8;
        const x = c.getContext("2d"); x.strokeStyle = this.col.hist; x.lineWidth = 1.6;
        x.beginPath(); x.moveTo(-2, 10); x.lineTo(10, -2); x.moveTo(-2, 2); x.lineTo(2, -2); x.moveTo(6, 10); x.lineTo(10, 6); x.stroke();
        this.hatch = ctx.createPattern(c, "repeat");
      }
      const y = h.year, col = this.col;
      ctx.save();
      this.histPaths.pieces.forEach(({ f, p }) => {
        const st = GG.heldIn(f, y); if (!st) return;
        if (f.properties.sea) {
          if (st !== "held") return;
          ctx.globalAlpha = 1; ctx.fillStyle = col.sea; ctx.fill(p);
          ctx.strokeStyle = col.coast; ctx.lineWidth = 0.6 / k; ctx.stroke(p);
          return;
        }
        const hatched = st === "annexed" || GG.claimedIn(f, y);
        ctx.fillStyle = (h.colourOf && h.colourOf(f, y)) || col.hist; ctx.globalAlpha = st === "held" && !hatched ? 0.55 : 0.16; ctx.fill(p);
        if (hatched) {
          ctx.globalAlpha = 0.8; ctx.save(); ctx.scale(1 / k, 1 / k); // keep the hatching a fixed size on screen
          ctx.fillStyle = this.hatch; ctx.fill(p_scaled(p, k)); ctx.restore();
        }
      });
      ctx.globalAlpha = 0.85; ctx.strokeStyle = col.fg; ctx.lineWidth = 1.3 / k; ctx.setLineDash([5 / k, 3 / k]);
      ctx.stroke(this.histPaths.today); ctx.setLineDash([]);
      ctx.restore();
    }
    // the history piece under a screen point (taps on the timeline), or null (a "sea" piece only while it was water)
    historyAt(x, y) {
      if (!this.history) return null;
      const ll = this.lonLatAt(x, y); if (!ll) return null;
      return this.history.fc.features.find(f => {
        const st = GG.heldIn(f, this.history.year);
        return st && (st === "held" || !f.properties.sea) && d3.geoContains(f, ll);
      }) || null;
    }

    // Indigenous reserved lands (Learning mode layer): shapes tinted and outlined; the smallest ones are dots,
    // drawn with the overlays so they stay a fixed size. `fc` = GeoJSON FeatureCollection, or null.
    setReserves(fc) {
      this.reserves = fc;
      if (fc && !fc._split) {
        fc._split = {
          shapes: { type: "FeatureCollection", features: fc.features.filter(f => f.geometry.type !== "Point") },
          dots: fc.features.filter(f => f.geometry.type === "Point"),
        };
        // shaded in bands (properties.band 1–4), each drawn as its own layer: darker for a higher band
        if (fc.features.some(f => f.properties && f.properties.band)) {
          const ALPHA = { 1: 0.14, 2: 0.28, 3: 0.45, 4: 0.65 };
          fc._bands = [1, 2, 3, 4].map(b => ({ alpha: ALPHA[b],
            shapes: { type: "FeatureCollection", features: fc._split.shapes.features.filter(f => f.properties.band === b) } }))
            .filter(L => L.shapes.features.length);
        }
      }
      this.resPaths = null;
      this.requestDraw();
    }
    drawReserves(ctx, path, k, onBox) {
      if (!this.reserves) return;
      const layers = this.reserves._bands || [{ shapes: this.reserves._split.shapes, alpha: 0.35 }];
      layers.forEach(L => this.drawReserveLayer(ctx, path, k, onBox, L.shapes, L.alpha));
    }
    drawReserveLayer(ctx, path, k, onBox, shapes, fillAlpha) {
      const col = this.col;
      ctx.save();
      let shape = null;
      const specks = []; // shapes too small to outline at this zoom: screen points, drawn as 1.5 px specks
      if (path) { // globe: a copy simplified to this zoom, only the pieces facing us (full detail was ~250 ms a frame)
        const proj = path.projection(), R = proj.scale(), centre = this.centre(), half = Math.hypot(this.w, this.h) / 2;
        // while the globe moves, a coarser copy (like the lighter coastlines)
        const view = half >= R ? Math.PI / 2 : Math.asin(half / R), lv = this.resLevel(shapes, this.moving && this.drawLevel() !== "full" ? R / 3 : R);
        ctx.beginPath();
        lv.pieces.forEach(o => { if (d3.geoDistance(o.centroid, centre) <= view + o.radius) path(o); });
        const c = unitVec(centre), cv = Math.cos(Math.min(Math.PI / 2, view + 0.01));
        lv.specks.forEach(o => {
          const v = o._v || (o._v = unitVec(o.centroid));
          if (v[0] * c[0] + v[1] * c[1] + v[2] * c[2] < cv) return; // on the far side or off screen
          const p = proj(o.centroid); if (p) specks.push(p);
        });
      } else {
        if (!this.resPaths || this.resPaths.flat !== this.flat) {
          const p = d3.geoPath(this.flat);
          this.resPaths = { flat: this.flat, lv: new Map() };
        }
        // a lighter copy for this zoom, in base map units so it's built once per level
        const lv = this.resLevel(shapes, this.pxPerDeg() / RAD);
        let lp = this.resPaths.lv.get(lv);
        if (!lp) {
          const p = d3.geoPath(this.flat);
          lp = { all: new Path2D(p({ type: "GeometryCollection", geometries: lv.pieces }) || ""),
            pieces: lv.pieces.map(g => { const d = p(g); return d ? { p: new Path2D(d), b: p.bounds(g) } : null; }).filter(Boolean),
            specks: lv.specks.map(o => this.flat(o.centroid)).filter(Boolean) };
          this.resPaths.lv.set(lv, lp);
        }
        if (onBox) { shape = new Path2D(); lp.pieces.forEach(o => { if (onBox(o.b)) shape.addPath(o.p); }); } // zoomed in: only the pieces on screen
        else shape = lp.all;
        const m = ctx.getTransform(), d = this.dpr;
        lp.specks.forEach(b => specks.push([(m.a * b[0] + m.e) / d, (m.d * b[1] + m.f) / d]));
      }
      ctx.globalAlpha = fillAlpha; ctx.fillStyle = col.reserve;
      if (path) ctx.fill(); else ctx.fill(shape);
      ctx.globalAlpha = 0.9; ctx.strokeStyle = col.reserve; ctx.lineWidth = 0.8 / k;
      if (path) ctx.stroke(); else ctx.stroke(shape);
      if (specks.length) { // one speck per 1.5 px cell: zoomed out, thousands land on the same few pixels
        ctx.setTransform(this.dpr, 0, 0, this.dpr, 0, 0); ctx.fillStyle = col.reserve; ctx.beginPath();
        const seen = new Set(), W = this.w, H = this.h;
        specks.forEach(([x, y]) => {
          if (x < -2 || y < -2 || x > W + 2 || y > H + 2) return;
          const key = Math.round(x / 1.5) * 65536 + Math.round(y / 1.5);
          if (seen.has(key)) return; seen.add(key);
          ctx.rect(x - 0.75, y - 0.75, 1.5, 1.5);
        });
        ctx.fill();
      }
      ctx.restore();
    }
    // The reserves for a globe of radius R px, cached per zoom level: outlines simplified to about 0.6 px,
    // and shapes under about 1.5 px across kept only as a centre point (a speck).
    resLevel(shapes, R) {
      const L = Math.max(0, Math.ceil(Math.log2(0.6 / R / 2e-5))); // tolerance 2e-5 rad (about 130 m) x 2^L
      const cache = shapes._lv || (shapes._lv = new Map());
      if (cache.has(L)) return cache.get(L);
      const tol = 2e-5 * 2 ** L, tolDeg = tol * 180 / Math.PI, pieces = [], specks = [];
      piecesOf(shapes).forEach(o => {
        if (o.radius - 0.002 < 1.25 * tol) { specks.push(o); return; } // capOf pads the radius by 0.002
        // simplifying can flip which way a ring runs, and on the globe a flipped outline fills the rest of the world:
        // outlines must enclose less than a hemisphere, holes (on their own) more
        const ring = r => ({ type: "Polygon", coordinates: [r] });
        let outer = simplifyRing(o.coordinates[0], tolDeg);
        if (outer.length < 4) { specks.push(o); return; }
        if (d3.geoArea(ring(outer)) > 2 * Math.PI) outer = outer.slice().reverse();
        const holes = o.coordinates.slice(1).map(r => simplifyRing(r, tolDeg)).filter(r => r.length >= 4)
          .map(r => d3.geoArea(ring(r)) < 2 * Math.PI ? r.slice().reverse() : r);
        // last check: tiny triangles with no area (a few in the data) can still read as "the whole world"
        if (d3.geoArea({ type: "Polygon", coordinates: [outer, ...holes] }) > 2 * Math.PI) { specks.push(o); return; }
        pieces.push({ type: "Polygon", coordinates: [outer, ...holes], centroid: o.centroid, radius: o.radius });
      });
      const lv = { pieces, specks };
      cache.set(L, lv);
      return lv;
    }
    drawReserveDots(ctx, proj) {
      if (!this.reserves) return;
      const offsets = this.copies(), W = this.w, H = this.h;
      ctx.fillStyle = this.col.reserve; ctx.strokeStyle = this.col.panel; ctx.lineWidth = 1;
      const r = Math.max(1.5, Math.min(3.5, this.pxPerDeg() / 6));
      const globe = this.mode !== "flat", c = globe ? unitVec(this.centre()) : null, cv = Math.cos(Math.PI / 2 - 0.01);
      const seen = new Set(); // one dot per spot: zoomed out, many overlap exactly
      ctx.beginPath();
      this.reserves._split.dots.forEach(f => {
        const ll = f.geometry.coordinates;
        if (globe) { const v = f._v || (f._v = unitVec(ll)); if (v[0] * c[0] + v[1] * c[1] + v[2] * c[2] < cv) return; }
        const p = proj(ll); if (!p) return;
        offsets.forEach(dx => {
          const x = p[0] + dx;
          if (x < -5 || x > W + 5 || p[1] < -5 || p[1] > H + 5) return;
          const key = Math.round(x / r) * 65536 + Math.round(p[1] / r);
          if (seen.has(key)) return; seen.add(key);
          ctx.moveTo(x + r, p[1]); ctx.arc(x, p[1], r, 0, 2 * Math.PI);
        });
      });
      ctx.fill();
    }
    // the reserved land under a screen point (a shape, or a dot within reach), or null
    reserveAt(x, y) {
      if (!this.reserves) return null;
      const proj = this.projection(), offsets = this.copies();
      let best = null, bd = 10;
      this.reserves._split.dots.forEach(f => {
        const ll = f.geometry.coordinates;
        if (!this.visible(ll)) return;
        const p = proj(ll); if (!p) return;
        offsets.forEach(dx => { const d = Math.hypot(p[0] + dx - x, p[1] - y); if (d < bd) { bd = d; best = f; } });
      });
      if (best) return best;
      const ll = this.lonLatAt(x, y);
      if (!ll) return null;
      return this.reserves._split.shapes.features.find(f => {
        const b = f._b || (f._b = d3.geoBounds(f));
        return ll[0] >= b[0][0] && ll[0] <= b[1][0] && ll[1] >= b[0][1] && ll[1] <= b[1][1] && d3.geoContains(f, ll);
      }) || null;
    }
    // Other borders in place of the usual ones (the statehood timeline: only borders that existed that year)
    setBordersOverride(g) { this.bordersOverride = g; this.requestDraw(); }
    overridePath(P) {
      const cache = P.override || (P.override = new Map());
      let p = cache.get(this.bordersOverride);
      if (!p) { p = new Path2D(P.path(this.bordersOverride) || ""); cache.set(this.bordersOverride, p); }
      return p;
    }

    // fade out everything outside the region's box
    drawCropMask() {
      const ctx = this.ctx, dpr = this.dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const p = new Path2D();
      p.rect(0, 0, this.w, this.h);
      if (this.mode === "flat") {
        const [x0, y0, x1, y1] = this.cropRect(), t = this.t;
        p.rect(t.applyX(x0), t.applyY(y0), (x1 - x0) * t.k, (y1 - y0) * t.k);
      } else p.addPath(this.globePath(this.crop.polygon, "", null, true));
      ctx.fillStyle = this.col.bg; ctx.globalAlpha = 0.88; ctx.fill(p, "evenodd"); ctx.globalAlpha = 1;
    }

    // island ovals, rings and the cluster bubble, all in screen pixels
    drawOverlays() {
      const ctx = this.ctx, col = this.col, proj = this.projection(), ppd = this.pxPerDeg(), geo = this.geo;
      // pixels per degree when fully zoomed out on the world map (the baseline for growing rings)
      const ppd0 = this.mode === "flat" ? this.flat.scale() * RAD : this.R0 * RAD * 0.9;
      const W = this.w, H = this.h, m = 40;
      const flat = this.mode === "flat", s0 = proj.scale(), tr = proj.translate(), raw = this.style.raw;
      const norm = lon => { const l = lon - (flat ? this.flatCentre : 0); return ((l + 540) % 360) - 180; };
      // on the flat map, project a shape's points without splitting it at the map edge (Kiribati)
      const flatPt = (ll, ref) => {
        let l = norm(ll[0]);
        while (l - ref > 180) l -= 360;
        while (ref - l > 180) l += 360;
        const q = raw(l * RAD, ll[1] * RAD);
        return [tr[0] + s0 * q[0], tr[1] - s0 * q[1]];
      };
      const offsets = this.copies();
      const onScreen = (x, y, r) => x + r > -m && x - r < W + m && y + r > -m && y - r < H + m;
      const shapeOf = (c, sh = c.shape) => {
        if (!this.visible(sh.center)) return null;
        const ref = norm(sh.center[0]);
        // (unwrapped points only matter on the world's wrapping flat map; a fitted country map uses its projection)
        const P = flat && this.wrap ? (ll => flatPt(ll, ref)) : proj;
        const [x, y] = P(sh.center);
        let pts = sh.ring.map(p => P(p));
        if (sh.square) { // an inset's frame: straight on the screen, round the projected box
          const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]), x0 = d3.min(xs), x1 = d3.max(xs), y0 = d3.min(ys), y1 = d3.max(ys);
          pts = [[x0, y0], [x1, y0], [x1, y1], [x0, y1]];
        }
        const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
        const size = Math.max(d3.max(xs) - d3.min(xs), d3.max(ys) - d3.min(ys));
        const f = Math.max(1, c.minPx / Math.max(size, 0.01));
        if (f > 1) pts = pts.map(([px, py]) => [x + (px - x) * f, y + (py - y) * f]);
        const r = d3.max(pts, p => Math.hypot(p[0] - x, p[1] - y));
        return { c, x, y, r, f, pts, sq: !!sh.square };
      };
      const shift = (s, dx) => dx === 0 ? s : Object.assign({}, s, { x: s.x + dx, pts: s.pts.map(p => [p[0] + dx, p[1]]) });
      const islands = [], rings = [], bubbles = [], hidden = new Set();
      // a small part's circle: its diameter in pixels, or 0 once the part is big enough to tap by itself
      const ringD = c => {
        if (c.dot) return Math.min(18, 10 * Math.pow(Math.max(1, ppd / ppd0), 0.25)); // an airport: a dot, 10 to 18 px
        const px = c.sizeDeg * ppd;
        if (c.ringAdaptive) {
          // 8 px fully zoomed out, growing more slowly than the map (zoom^0.45), up to 90 px;
          // it goes once the country itself is 40 px across and easy to tap
          return px >= 40 ? 0 : Math.min(90, 8 * Math.pow(Math.max(1, ppd / ppd0), 0.45));
        }
        // the ring grows as you zoom in (22 px up to 36 px) and goes once the country is that big
        return px >= RING_MAX ? 0 : ringSize(px);
      };
      // a cluster member as a circle (island oval, or ring: e.g. the North Caucasus republics)
      const memberOf = c => {
        if (c.shape) return shapeOf(c);
        if (!c.ring || !this.visible(c.anchor)) return null;
        const d = ringD(c); if (!d) return null;
        const [x, y] = proj(c.anchor);
        return { c, x, y, r: d / 2, f: 2, ring: true };
      };
      geo.clusters.forEach(cl => {
        if (this.noMarkers || !cl.members.every(c => this.active(c) && this.dotShown(c))) return;
        const ms = cl.members.map(memberOf).filter(Boolean);
        if (ms.length < 2) return;
        let overlap = false;
        for (let i = 0; i < ms.length && !overlap; i++) for (let j = i + 1; j < ms.length; j++) {
          const gap = ms[i].ring && ms[j].ring ? ms[i].r + ms[j].r : (ms[i].r + ms[j].r) / 2; // rings: any overlap
          if ((ms[i].f > 1 || ms[j].f > 1) && Math.hypot(ms[i].x - ms[j].x, ms[i].y - ms[j].y) < gap) { overlap = true; break; }
        }
        if (!overlap) return;
        cl.members.forEach(c => hidden.add(c));
        // the bubble sits at the members' middle, or where the cluster says (e.g. offshore, clear of a big neighbour)
        const at = cl.at && this.visible(cl.at) ? proj(cl.at) : null;
        const bx = at ? at[0] : d3.mean(ms, s => s.x), by = at ? at[1] : d3.mean(ms, s => s.y);
        offsets.forEach(dx => { if (onScreen(bx + dx, by, 13)) bubbles.push({ cl, x: bx + dx, y: by, r: 13 }); });
      });
      geo.countries.forEach(c => {
        if (this.noMarkers || hidden.has(c) || !this.active(c) || !this.dotShown(c)) return; // (noMarkers: the History games show only their own marks)
        // a part's far islands (c.isles: Brazil's Fernando de Noronha and Trindade) get their own ovals, tappable as the part
        (c.isles || []).forEach(sh => {
          const s = shapeOf(c, sh); if (!s) return;
          offsets.forEach(dx => { if (onScreen(s.x + dx, s.y, s.r)) islands.push(shift(s, dx)); });
        });
        if (c.shape) {
          const s = shapeOf(c); if (!s) return;
          offsets.forEach(dx => { if (onScreen(s.x + dx, s.y, s.r)) islands.push(shift(s, dx)); });
        } else if (c.ring && this.visible(c.anchor)) {
          const d = ringD(c); if (!d) return;
          const [x, y] = proj(c.anchor);
          const bare = this.outgrown(c, d); // (no circle drawn, but the same easy tap)
          offsets.forEach(dx => { if (onScreen(x + dx, y, d)) rings.push({ c, x: x + dx, y, d, bare }); });
        }
      });
      islands.sort((a, b) => b.r - a.r); // bigger first, so smaller ones draw on top
      ctx.lineWidth = 1.3;
      islands.forEach(s => {
        const st = this.opts.getState(s.c);
        ctx.beginPath(); (s.sq ? squareLine : smoothLine).context(ctx)(s.pts);
        ctx.setLineDash(st ? [] : [4, 3]);
        ctx.globalAlpha = st ? 0.45 : 0.10; ctx.fillStyle = st ? col[st] : col.marker; ctx.fill();
        ctx.globalAlpha = 1; ctx.strokeStyle = st ? col[st] : col.marker; ctx.stroke();
      });
      ctx.setLineDash([]);
      rings.forEach(d => {
        if (d.bare) return;
        const st = this.opts.getState(d.c);
        ctx.beginPath(); ctx.arc(d.x, d.y, d.d / 2, 0, 2 * Math.PI);
        // a coloured circle (Italy's enclaves: Vatican City yellow, San Marino blue)
        const rc = d.c.info && d.c.info.ringColour;
        if (rc) { ctx.globalAlpha = 0.85; ctx.fillStyle = rc; ctx.fill(); ctx.globalAlpha = 1; }
        if (d.c.dot) { ctx.globalAlpha = st ? 0.9 : 0.55; ctx.fillStyle = st ? col[st] : col.marker; ctx.fill(); ctx.globalAlpha = 1; } // an airport
        ctx.lineWidth = st ? 2.5 : 1.5; ctx.strokeStyle = st ? col[st] : col.marker; ctx.stroke();
      });
      this.ringSpecks(ctx, proj);
      bubbles.forEach(b => {
        const sts = b.cl.members.map(c => this.opts.getState(c));
        const allGood = sts.every(s => s === "good");
        const anyBad = b.cl.members.some(c => this.opts.getState(c) === "bad" && this.opts.isTarget && this.opts.isTarget(c));
        ctx.beginPath(); ctx.arc(b.x, b.y, b.r, 0, 2 * Math.PI);
        ctx.globalAlpha = anyBad ? 0.35 : 0.9; ctx.fillStyle = anyBad ? col.bad : col.panel; ctx.fill(); ctx.globalAlpha = 1;
        ctx.setLineDash(allGood || anyBad ? [] : [4, 3]);
        ctx.lineWidth = anyBad ? 3 : allGood ? 2.5 : 1.6; ctx.strokeStyle = anyBad ? col.bad : allGood ? col.good : col.marker; ctx.stroke();
        ctx.setLineDash([]);
        ctx.fillStyle = col.fg; ctx.font = "600 12px Barlow, system-ui, sans-serif"; ctx.textAlign = "center"; ctx.textBaseline = "middle";
        ctx.fillText(String(b.cl.members.length), b.x, b.y);
      });
      // capital dots (capitals games): a small dark green dot, no outline, at each capital of an answered country or state
      this.drawReserveDots(ctx, proj);
      if (this.opts.showCapital) {
        ctx.fillStyle = col.capital;
        geo.countries.forEach(c => {
          if (!c.capLL || !this.opts.showCapital(c)) return;
          c.capLL.forEach(ll => {
            if (!this.visible(ll)) return;
            const p = proj(ll); if (!p) return;
            offsets.forEach(dx => {
              if (!onScreen(p[0] + dx, p[1], 6)) return;
              ctx.beginPath(); ctx.arc(p[0] + dx, p[1], 3, 0, 2 * Math.PI); ctx.fill();
            });
          });
        });
      }
      // the History games' marks (js/history.js: guesses, answer symbols, lines, areas) and the airports' insets: on each
      // copy of the world on screen (the world's wrapping flat map; elsewhere just the one)
      if (this.overlay) {
        const pt = ll => (this.visible(ll) ? proj(ll) : null);
        offsets.forEach(dx => { ctx.setTransform(this.dpr, 0, 0, this.dpr, this.dpr * dx, 0); this.overlay(ctx, pt, proj); });
        ctx.setTransform(this.dpr, 0, 0, this.dpr, 0, 0);
      }
      this.hits = { islands: islands.slice().reverse(), bubbles, rings };
    }

    // ----- tapping -----
    handleClick(e) {
      const r = this.canvas.getBoundingClientRect();
      const x = e.clientX - r.left, y = e.clientY - r.top;
      if (this.opts.onPoint && this.opts.onPoint(this, x, y)) return; // e.g. the magnifier
      if (this.earth) { this.lastTap = [x, y]; this.earth.tap(this, x, y); return; } // Earth mode: its layers take every tap
      // a bubble opens its cluster, unless the tap is on an open small part's circle (e.g. Adygea next to the North Caucasus bubble)
      const open = this.opts.isOpen || (() => true);
      const b = this.hits.bubbles.find(b => Math.hypot(b.x - x, b.y - y) <= b.r + 4);
      const onRing = this.hits.rings.some(r => open(r.c) && Math.hypot(r.x - x, r.y - y) <= r.d / 2 + 3);
      if (b && !onRing) { this.zoomToCountries(b.cl.members); return; }
      // a disputed territory (Learning mode): its own card, and only it highlighted, wherever it is (Kashmir in India,
      // Crimea, Aksai Chin, the Falklands; the user, 2026-12-14); the country or part under it is passed on for a link
      const dsp = this.opts.onDispute && this.disputeAt(x, y);
      if (dsp) { const under = this.landAt(x, y); this.lastTap = [x, y]; this.opts.onDispute(dsp, this, under && open(under) ? under : null); return; }
      // a grey territory (Learning mode on the world map: Greenland, Puerto Rico, the Falklands...): its own small card
      if (this.opts.onGrey) {
        const g = this.greyAt(x, y);
        if (g && this.opts.onGrey(g, this)) { this.lastTap = [x, y]; return; }
      }
      const c = this.resolveTap(x, y);
      this.lastTap = [x, y];
      if (c) this.opts.onTap(c, this);
    }
    // Is a small part about as big on screen as a circle `d` px across, or bigger (70% as wide, by area)? Then the circle only clutters it
    // (West Lothian, Edinburgh, Aberdeen: the user, 2026-12-24) and isn't drawn.
    outgrown(c, d) {
      if (c.dot || !c.feature) return false;
      if (!c.mainPiece) {
        const g = c.feature.geometry, of = p => ({ type: "Polygon", coordinates: p });
        c.mainPiece = g.type === "MultiPolygon" ? of(g.coordinates.reduce((a, b) => (d3.geoArea(of(b)) > d3.geoArea(of(a)) ? b : a))) : g;
        c.mainArea = d3.geoArea(c.mainPiece) * DEG * DEG; // (square degrees)
      }
      if (this.mode === "flat" && c.flatOf !== this.flat) { c.flatOf = this.flat; c.flatArea = d3.geoPath(this.flat).area(c.mainPiece); } // (px at zoom 1)
      return (this.mode === "flat" ? c.flatArea * this.t.k ** 2 : c.mainArea * this.pxPerDeg() ** 2) > Math.PI * (0.7 * d) ** 2 / 4;
    }
    // Which country a tap means. The rules, in order:
    //  1. Land comes first: a tap on a country that's still open counts as that country. The one exception is
    //     the inner part of a small country's circle (e.g. San Marino inside Italy), which counts as the small country.
    //  2. Otherwise (sea, or a country already answered or greyed out): a circle or island oval under the
    //     finger counts as its country; where they overlap, the one whose centre is nearest wins.
    //  3. Otherwise: snap to the nearest open small country or oval close to the tap.
    resolveTap(x, y) {
      const open = this.opts.isOpen || (() => true);
      if (this.geo && this.geo.lines) return this.lineAt(x, y, open); // (the Rivers games: lines, not shapes)
      if (this.geo && (this.geo.kind === "lakes" || this.geo.kind === "straits")) return this.waterAt(x, y, open);
      const near = (a, b) => Math.hypot(a.x - x, a.y - y) - Math.hypot(b.x - x, b.y - y);
      const rings = this.hits.rings.filter(r => open(r.c) && Math.hypot(r.x - x, r.y - y) <= r.d / 2 + 3).sort(near);
      const ovals = this.hits.islands.filter(s => open(s.c) && d3.polygonContains(s.pts, [x, y])).sort(near);
      const land = this.landAt(x, y);
      if (land && open(land)) {
        const inner = rings.find(r => Math.hypot(r.x - x, r.y - y) <= r.d * 0.3);
        return inner && inner.c !== land ? inner.c : land;
      }
      // circles and ovals under the finger: the one whose centre is nearest wins
      const under = rings.concat(ovals).sort(near)[0];
      if (under) return under.c;
      // snap (sea taps): the country whose coastline is nearest wins, as long as it's still open and the tap
      // is within SEA_REACH px of that coast. Answered or greyed-out countries count when finding the nearest,
      // so a tap just off Vietnam never jumps across to Cambodia.
      if (land) return land; // answered land: nothing new to pick
      const ll = this.lonLatAt(x, y), ppd = this.pxPerDeg();
      let best = null, bd = SEA_REACH;
      this.hits.islands.forEach(s => {
        const gap = edgeDistance(s.pts, x, y);
        if (gap < bd) { bd = gap; best = s.c; }
      });
      if (ll) {
        // every shape on the map counts, including grey non-quiz land (Greenland, territories): a tap on or
        // nearest to those picks nothing
        const m = (SEA_REACH + 4) / ppd;
        for (const f of this.tierNear(ll, m) || this.lightFeats()) {
          if (f.c && f.c.shape) continue; // island ovals are handled above
          const b = f.bounds || (f.bounds = d3.geoBounds(f));
          if (!inBounds([[b[0][0] - m, b[0][1] - m], [b[1][0] + m, b[1][1] + m]], ll)) continue;
          if (!f.c && d3.geoContains(f, ll)) return null;
          const gap = this.coastGap(f, x, y, bd);
          if (gap < bd) { bd = gap; best = f.c; }
        }
      }
      return best && open(best) ? best : null;
    }
    // The Lakes and Straits games: small water shapes with land all round, a few pixels across on the whole world, so a finger
    // hardly ever lands on one (the user, 2026-12-24). A tap right on one is that one; else the nearest within WATER_REACH,
    // on land too. A tap that's on none of them, but within WATER_SURE of the one asked for, is that one: where they crowd,
    // nobody can aim at one of two a few pixels apart. Next to one already answered, only one close by counts.
    waterAt(x, y, open) {
      const on = this.landAt(x, y), at = new Map(); // (each one's circle, where it has one: the nearest copy)
      for (const r of this.hits.rings) { const d = Math.hypot(r.x - x, r.y - y); if (!at.has(r.c) || d < at.get(r.c).d) at.set(r.c, { d, r: r.d / 2 + 3 }); }
      if (on && open(on)) { // (a speck's circle, on a bigger one: its middle is the speck)
        const inner = [...at].filter(([c, q]) => c !== on && open(c) && q.d <= q.r * 0.6).sort((a, b) => a[1].d - b[1].d)[0];
        return inner ? inner[0] : on;
      }
      const list = []; let done = on ? 0 : Infinity; // (how near the nearest answered one is)
      for (const c of this.geo.countries) {
        if (!c.feature || c === on) continue;
        const q = at.get(c), gap = Math.min(this.coastGap(c.feature, x, y, WATER_REACH), q ? q.d : Infinity);
        if (gap > WATER_REACH && !(q && q.d <= q.r)) continue;
        if (open(c)) list.push({ c, gap }); else done = Math.min(done, gap);
      }
      list.sort((a, b) => a.gap - b.gap);
      const asked = this.opts.isTarget && list.find(q => this.opts.isTarget(q.c) && q.gap <= WATER_SURE), best = asked || list[0];
      return best && (best.gap <= done || best.gap <= WATER_REACH / 2) ? best.c : null;
    }
    // screen distance from a point to a shape's outline (segments further than `limit` away are skipped)
    coastGap(f, x, y, limit) {
      const proj = this.projection(), offsets = this.copies();
      const polysOf = g => (g.type === "GeometryCollection" ? g.geometries.flatMap(polysOf) : g.type === "Polygon" ? [g.coordinates]
        : g.type === "LineString" ? [[g.coordinates]] : g.type === "MultiLineString" ? g.coordinates.map(l => [l]) : g.coordinates);
      const polys = polysOf(f.geometry);
      let best = Infinity;
      for (const poly of polys) for (const ring of poly) {
        let prev = null;
        for (const ll of ring) {
          const p = this.visible(ll) ? proj(ll) : null;
          if (p && prev) {
            for (const dx of offsets) {
              const ax = prev[0] + dx, ay = prev[1], bx = p[0] + dx, by = p[1];
              if (Math.min(ax, bx) > x + limit || Math.max(ax, bx) < x - limit || Math.min(ay, by) > y + limit || Math.max(ay, by) < y - limit) continue;
              const ex = bx - ax, ey = by - ay, L = ex * ex + ey * ey;
              const u = L ? Math.max(0, Math.min(1, ((x - ax) * ex + (y - ay) * ey) / L)) : 0;
              best = Math.min(best, Math.hypot(ax + u * ex - x, ay + u * ey - y));
            }
          }
          prev = p;
        }
      }
      return best;
    }
    // the country whose land is under the point (true borders only, no circles or ovals)
    // the grey territory (a shape with no country of its own) under a tap, or null; a country's land comes first
    greyAt(x, y) {
      if (this.landAt(x, y)) return null;
      const ll = this.lonLatAt(x, y);
      if (!ll || !this.geo.f50) return null;
      return (this.tierNear(ll) || this.lightFeats()).find(f => !f.c && d3.geoContains(f, ll)) || null;
    }
    landAt(x, y) {
      const ll = this.lonLatAt(x, y);
      if (!ll) return null;
      const inWin = !this.detailIn || this.detailIn(ll);
      if (this.detailOn && this.detailFcs && inWin) { // zoomed in on the detail level: tap what's drawn (beyond its window, the light map)
        for (const fc of this.detailFcs) for (const f of fc.features) if (f.c && d3.geoContains(f, ll)) return f.c;
        return null;
      }
      const near = this.tierNear(ll); // (the world's finer level, when it's drawn: what's drawn)
      if (near && this.geo.tierTile) { // (the Islands game: the smallest, drawn last, first; else a group's outline, below)
        for (let i = near.length - 1; i >= 0; i--) if (near[i].c && d3.geoContains(near[i], ll)) return near[i].c;
      } else if (near) { for (const f of near) if (f.c && d3.geoContains(f, ll)) return f.c; return null; }
      for (const c of this.geo.countries) {
        if (!c.feature || !inBounds(c.bounds, ll)) continue;
        if (d3.geoContains(c.feature, ll)) return c;
      }
      const s = this.smallNow(), f = s && s.feats.find(o => o.c && d3.geoContains(o, ll)); // (a small island)
      return f ? f.c : null;
    }
    lonLatAt(x, y) {
      if (this.mode === "flat") {
        const p = this.t.invert([x, y]);
        if (this.wrap) {
          p[0] = mod(p[0], this.BW);
          if (p[1] < 0 || p[1] > this.BH) return null;
          const ll = this.flat.invert(p);
          return ll && isFinite(ll[0]) ? ll : null;
        }
        const ll = this.flat.invert(p);
        if (!ll || !isFinite(ll[0]) || Math.abs(ll[1]) > 90) return null;
        const back = this.flat(ll); // reject points outside the curved outline
        return back && Math.hypot(back[0] - p[0], back[1] - p[1]) < 1 ? ll : null;
      }
      const proj = this.projection();
      if (Math.hypot(x - this.w / 2, y - this.h / 2) > proj.scale()) return null;
      const ll = proj.invert([x, y]);
      return ll && isFinite(ll[0]) ? ll : null;
    }
    zoomToCountries(cs) {
      const lls = cs.flatMap(c => c.shape ? c.shape.ring : [c.bounds[0], c.bounds[1]]).map(p => p.slice());
      if (lls.some(p => p[0] > 90) && lls.some(p => p[0] < -90)) lls.forEach(p => { if (p[0] < 0) p[0] += 360; });
      const w = d3.min(lls, p => p[0]), e = d3.max(lls, p => p[0]), s = d3.min(lls, p => p[1]), n = d3.max(lls, p => p[1]);
      this.fitBox([[w - 0.3, s - 0.3], [e + 0.3, n + 0.3]]);
    }
  };

  function mod(a, n) { return ((a % n) + n) % n; }
  // Zoomed in, most of the world is off screen, so shapes and lines are split into pieces (one polygon or line
  // each) that can be skipped when they're out of view. Made once per geometry, the first time it's needed.
  // ----- how fast this device draws the globe (jobs/globe_detail.md): the last few draw times at a new view, for each
  // level. A spin draws the full map if its draws take under FULL_MS, else the middle level, never less: a slow device
  // used to drop to the 1:110m map, so islands vanished, and for good (the middle level was timed only while it was
  // drawn, and the slow time was kept between visits; 2026-12-22). The full map is timed whenever the globe stops too, so a
  // slow spell passes. Kept between visits (localStorage), so a phone knows from its first spin. (Only for games whose
  // map has no tiled levels: the world map's own goes by the zoom alone; drawLevel.)
  const FULL_MS = 14, SPIN_KEY = "gq-spin"; // (ms of drawing: about 60 frames a second, with time to spare)
  const SPIN = { full: [], mid: [], light: [] };
  try { const v = JSON.parse(localStorage.getItem(SPIN_KEY) || "null"); if (v) ["full", "mid"].forEach(k => { if (v[k] > 0) SPIN[k].push(v[k], v[k], v[k]); }); } catch (e) { /* (private mode) */ }
  const median = a => { const b = a.slice().sort((p, q) => p - q); return b[b.length >> 1]; };
  function spinSample(level, ms) {
    const a = SPIN[level]; a.push(ms); if (a.length > 9) a.shift();
  }
  function spinLevel() {
    return SPIN.full.length >= 3 && median(SPIN.full) <= FULL_MS ? "full" : "mid";
  }
  function spinSave() {
    const v = {}; ["full", "mid"].forEach(k => { if (SPIN[k].length >= 3) v[k] = +median(SPIN[k]).toFixed(1); });
    try { localStorage.setItem(SPIN_KEY, JSON.stringify(v)); } catch (e) { /* (private mode) */ }
  }
  GG.spinTimes = () => ({ full: SPIN.full.slice(), mid: SPIN.mid.slice(), light: SPIN.light.slice(), level: spinLevel() });

  // ----- the world map's finer levels (jobs/align_disputes.md, 2026-12-14): Natural Earth's 1:10m map from 18 px a degree
  // (data/world-10m, 10° tiles), and that map fitted to GSHHG's full-resolution shoreline from 220 (data/world-hd, 3°
  // tiles; both by tools/build_world_detail.py, with the 1:50m map's ids, so colours, cards and taps work as before).
  // Before them, from MID_PPD, a level made from the 1:10m map for these zooms, one light file with every tile in it
  // (data/world-mid.json, tools/thin_levels.py: on a phone the 1:10m tiles took too long to draw in motion; 2026-12-25). The
  // Islands game does without it: its 1:10m tiles come in from TEN_ISLES.
  // A tile loads when it comes near the screen and is kept for every map of the world (the least recently used go
  // beyond `keep`). Until all the tiles on screen are in, the level below shows (and, below 1:10m, the 1:50m map).
  const MID_PPD = 18, TEN_ISLES = 18;
  const MIDT = { key: "mid", file: "data/world-mid.json", ppd: MID_PPD, keep: Infinity, ahead: 0 };
  const TIERS = [{ key: "hd", dir: "data/world-hd/", ppd: 220, keep: 360, ahead: 1 }, { key: "10m", dir: "data/world-10m/", ppd: 42, keep: 240, ahead: 0.5 }, MIDT];
  const tierFrom = (T, g) => (T.key === "10m" && g.tierTile ? TEN_ISLES : T.ppd);
  const TIER_HOLD = 0.85; // (a level stays on screen down to this much of its `ppd`)
  const HD_ERR = 0.5, HD_ERR_MOVING = 1.5, HD_ZOOM = 8; // (MapView.hdView: px, px, and how far zoomed from the anchor)
  // the small lakes and islands (smallNow, tierSet): drawn from this many pixels across, in bands of size (degrees); the tiles'
  // bands, and how many of a list's bands show at a zoom
  const SMALL_PX = 2, TIER_SMALL = [0.14, 0.112, 0.09, 0.07, 0.055, 0.045, 0.035, 0.025, 0.018, 0.012];
  // (the first band shows wherever a tiled level does, so none of the far map's is lost as one takes over)
  const smallBands = (sizes, ppd) => { let n = 0; while (n < sizes.length && sizes[n] * ppd >= SMALL_PX) n++; return n; };
  TIERS.forEach(T => { T.index = null; T.cells = null; T.tiles = new Map(); T.views = new Set(); });
  const tierRedraw = T => T.views.forEach(v => v.requestDraw());
  // (a file that didn't come (offline, and never seen) is asked for again only after this long, not at every frame)
  const TIER_RETRY = 20000;
  // a tier's index ({deg, tol, tiles: [[name, w, s, e, n]]}), or null while it loads (or if it can't)
  function tierIndex(T) {
    if (T.cells) return T.index;
    if (T.index && !(T.index.failed && Date.now() - T.index.failed > TIER_RETRY)) return null;
    T.index = { loading: true };
    if (T.file) { // (all its tiles at once, made ready a few at a time so the app stays responsive)
      fetch(T.file).then(r => (r.ok ? r.json() : Promise.reject(new Error(r.status)))).then(async ix => {
        const cells = new Map(ix.tiles.map(c => [c[0], c])); let t0 = performance.now();
        for (const [name, cell] of cells) {
          T.tiles.set(name, { name, cell, fc: tileOf(ix.fc[name], cell) });
          if (performance.now() - t0 > 6) { await new Promise(r => setTimeout(r, 4)); t0 = performance.now(); }
        }
        delete ix.fc; T.cells = cells; T.index = ix; tierRedraw(T);
      }).catch(() => { T.index = { failed: Date.now() }; });
      return null;
    }
    fetch(T.dir + "index.json").then(r => (r.ok ? r.json() : Promise.reject(new Error(r.status)))).then(ix => {
      T.cells = new Map(ix.tiles.map(c => [c[0], c])); T.index = ix; tierRedraw(T);
    }).catch(() => { T.index = { failed: Date.now() }; });
    return null;
  }
  // a tile ({fc}), or null while it loads; `load`: ask for it if it isn't here (else only look)
  function tierTile(T, name, load) {
    let e = T.tiles.get(name);
    if (e && e.failed && load && Date.now() - e.failed > TIER_RETRY) { T.tiles.delete(name); e = null; }
    if (e) { T.tiles.delete(name); T.tiles.set(name, e); return e.fc ? e : null; } // (the most recently used last)
    if (!load) return null;
    const mine = (e = { name });
    T.tiles.set(name, e);
    // (low: a zoom asks for dozens at once, and the landmarks' photo waited behind them; the user, 2026-12-22)
    fetch(T.dir + name + ".json", { priority: "low" }).then(r => (r.ok ? r.json() : Promise.reject(new Error(r.status)))).then(fc => {
      const cell = T.cells.get(name);
      e.fc = tileOf(fc, cell); e.cell = cell;
      tierRedraw(T);
    }).catch(() => { mine.failed = Date.now(); });
    while (T.tiles.size > T.keep) T.tiles.delete(T.tiles.keys().next().value);
    return null;
  }
  // a tile's file made ready to draw: its shapes, and its small lakes and islands in bands by size
  function tileOf(fc, cell) {
    GG.fixWinding(GG.unpack(fc));
    (fc.disputes || []).forEach(d => GG.fixWinding({ features: [{ geometry: d.geometry }] }));
    // each shape's cap (for the globe's culling) is the tile's: everything in it is within the cell
    const cap = cellCap(cell);
    fc.features.forEach(f => { f.centroid = cap.c; f.radius = cap.r; f.bounds = [[cell[1], cell[2]], [cell[3], cell[4]]]; });
    if (fc.small) { // (its small lakes and islands, by size)
      GG.fixWinding(fc.small);
      const of = gs => (gs.length ? { type: "GeometryCollection", geometries: gs.map(f => f.geometry) } : null);
      const sizes = TIER_SMALL;
      fc.bands = sizes.map((size, i) => {
        const fs = fc.small.features.filter(f => f.properties.s >= size && !(i && f.properties.s >= sizes[i - 1])), isles = fs.filter(f => f.properties.k === "isle"), by = new Map();
        // (a country's in one shape: hundreds of little ones took longer to draw)
        isles.forEach(f => { if (!by.has(f.id)) by.set(f.id, []); by.get(f.id).push(...piecesOf(f).map(q => q.coordinates)); });
        const feats = [...by].map(([id, coordinates]) => ({ type: "Feature", id, geometry: { type: "MultiPolygon", coordinates }, centroid: cap.c, radius: cap.r }));
        return { feats, isles: of(isles), lakes: of(fs.filter(f => f.properties.k === "lake")) };
      });
      delete fc.small;
    }
    return fc;
  }
  // a cell's centre and angular radius (radians), kept on it
  function cellCap(cell) {
    if (cell.cap) return cell.cap;
    const [, w, s, e, n] = cell, c = [(w + e) / 2, (s + n) / 2];
    let r = 0;
    for (const p of [[w, s], [w, n], [e, s], [e, n], [c[0], s], [c[0], n]]) r = Math.max(r, d3.geoDistance(c, p));
    return (cell.cap = { c, r: r + 1e-4 });
  }
  GG.loadLevels = () => tierIndex(MIDT); // (js/geo.js: once the map is up)
  // the names of a tier's tiles in a view area (MapView.viewArea): the cells its boxes touch (and its cap, on the globe)
  function cellsIn(T, A) {
    const deg = T.index.deg, n = Math.round(360 / deg), out = [], seen = new Set();
    for (const [w, s, e, nn] of A.boxes) {
      for (let j = Math.floor(Math.max(-90, s) / deg); j * deg < Math.min(90, nn); j++) {
        for (let i = Math.floor(w / deg); i * deg < e && i < Math.floor(w / deg) + n; i++) {
          const name = ((((i + n / 2) % n) + n) % n) - n / 2 + "_" + j;
          if (seen.has(name)) continue;
          seen.add(name);
          const cell = T.cells.get(name);
          if (!cell) continue;
          if (A.cap) { const k = cellCap(cell); if (d3.geoDistance(A.cap.c, k.c) - k.r > A.cap.r) continue; }
          out.push(name);
        }
      }
    }
    return out;
  }

  // the box [w, s, e, n] round geometries' coordinates as they are (not on the sphere: a map's own longitudes, as its
  // detail index's bounds), or null for none
  function coordBox(geoms) {
    const b = [Infinity, Infinity, -Infinity, -Infinity];
    const scan = c => {
      if (typeof c[0] === "number") { if (c[0] < b[0]) b[0] = c[0]; if (c[0] > b[2]) b[2] = c[0]; if (c[1] < b[1]) b[1] = c[1]; if (c[1] > b[3]) b[3] = c[1]; }
      else for (const x of c) scan(x);
    };
    for (const g of geoms) if (g) (g.type === "GeometryCollection" ? g.geometries : [g]).forEach(q => scan(q.coordinates));
    return isFinite(b[0]) ? b : null;
  }
  // A detail tile's shapes, [w, s, e, n]: which sides of their box (`b`) are cut straight, the shapes running along it
  // for at least a fifth of its length (the tiles were made for a smaller window than the index's bounds: San Marino's
  // stop at 12.40°E), rather than a coast's furthest point touching it (Crimea's cape). Only a side inside the tile's
  // own cell [, w, s, e, n] counts.
  function cutSides(geoms, b, cell) {
    const len = [0, 0, 0, 0], E = 1e-9;
    const ring = pts => {
      for (let i = 1; i < pts.length; i++) {
        const [x0, y0] = pts[i - 1], [x1, y1] = pts[i];
        if (Math.abs(x0 - b[0]) < E && Math.abs(x1 - b[0]) < E) len[0] += Math.abs(y1 - y0);
        if (Math.abs(x0 - b[2]) < E && Math.abs(x1 - b[2]) < E) len[2] += Math.abs(y1 - y0);
        if (Math.abs(y0 - b[1]) < E && Math.abs(y1 - b[1]) < E) len[1] += Math.abs(x1 - x0);
        if (Math.abs(y0 - b[3]) < E && Math.abs(y1 - b[3]) < E) len[3] += Math.abs(x1 - x0);
      }
    };
    const walk = c => { if (!c.length) return; if (typeof c[0][0] === "number") ring(c); else c.forEach(walk); };
    for (const g of geoms) if (g) (g.type === "GeometryCollection" ? g.geometries : [g]).forEach(q => walk(q.coordinates));
    const h = b[3] - b[1], w = b[2] - b[0];
    return [b[0] > cell[1] + E && len[0] >= 0.2 * h, b[1] > cell[2] + E && len[1] >= 0.2 * w,
      b[2] < cell[3] - E && len[2] >= 0.2 * h, b[3] < cell[4] - E && len[3] >= 0.2 * w];
  }
  // a speck's islands' middles (each at least a dot on the map)
  function isleDots(d) {
    return d.isleDots || (d.isleDots = (d.isles.type === "Polygon" ? [d.isles.coordinates] : d.isles.coordinates).map(c => d3.geoCentroid({ type: "Polygon", coordinates: c })));
  }
  function piecesOf(g) {
    if (g._pieces) return g._pieces;
    const out = [], add = (type, coordinates) => out.push(capOf({ type, coordinates }));
    const walk = gm => {
      if (!gm) return;
      if (gm.type === "FeatureCollection") gm.features.forEach(f => walk(f.geometry));
      else if (gm.type === "Feature") walk(gm.geometry);
      else if (gm.type === "Polygon" || gm.type === "LineString") add(gm.type, gm.coordinates);
      else if (gm.type === "MultiPolygon") gm.coordinates.forEach(c => add("Polygon", c));
      else if (gm.type === "MultiLineString") gm.coordinates.forEach(c => add("LineString", c));
      else if (gm.type === "GeometryCollection") gm.geometries.forEach(walk);
    };
    walk(g);
    return (g._pieces = out);
  }
  // a [lon, lat] point as a unit vector (dot products give the cosine of the angle between two points)
  function unitVec([lo, la]) {
    const l = lo * RAD, p = la * RAD, cp = Math.cos(p);
    return [cp * Math.cos(l), cp * Math.sin(l), Math.sin(p)];
  }
  // Douglas-Peucker on a closed ring (lon/lat degrees); returns the points kept, first and last included
  function simplifyRing(pts, tol) {
    const n = pts.length;
    if (n <= 4) return pts;
    const keep = new Uint8Array(n); keep[0] = keep[n - 1] = 1;
    let far = 0, fd = -1; // split the ring at the point farthest from the start
    for (let i = 1; i < n - 1; i++) { const d = (pts[i][0] - pts[0][0]) ** 2 + (pts[i][1] - pts[0][1]) ** 2; if (d > fd) { fd = d; far = i; } }
    keep[far] = 1;
    const stack = [[0, far], [far, n - 1]];
    while (stack.length) {
      const [a, b] = stack.pop(), [ax, ay] = pts[a], [bx, by] = pts[b], dx = bx - ax, dy = by - ay, L = dx * dx + dy * dy;
      let md = 0, mi = -1;
      for (let i = a + 1; i < b; i++) {
        const [x, y] = pts[i], u = L ? Math.max(0, Math.min(1, ((x - ax) * dx + (y - ay) * dy) / L)) : 0;
        const d = Math.hypot(ax + u * dx - x, ay + u * dy - y);
        if (d > md) { md = d; mi = i; }
      }
      if (md > tol) { keep[mi] = 1; stack.push([a, mi], [mi, b]); }
    }
    return pts.filter((_, i) => keep[i]);
  }
  // a piece's centre and angular radius (every point is within `radius` of `centre`). All of a polygon's rings: the 1:50m
  // Antarctica is a ring round the pole with its coast as a hole, so its outer ring alone is a small cap at the pole
  // and the piece was dropped as out of view when zoomed in (only part of it was highlighted).
  // (d3's own distances, point by point, took a second as a story opened on a slow phone)
  function capOf(geom) {
    const us = (geom.type === "Polygon" ? [].concat(...geom.coordinates) : geom.coordinates).map(unitVec);
    let x = 0, y = 0, z = 0;
    for (const u of us) { x += u[0]; y += u[1]; z += u[2]; }
    const n = Math.hypot(x, y, z);
    if (n < 1e-9) { geom.centroid = [0, 0]; geom.radius = Math.PI; return geom; }
    x /= n; y /= n; z /= n;
    let lo = 1;
    for (const u of us) lo = Math.min(lo, u[0] * x + u[1] * y + u[2] * z);
    geom.centroid = [Math.atan2(y, x) * DEG, gpAsin(z) * DEG];
    geom.radius = gpAcos(lo) + 0.002;
    return geom;
  }
  // shortest distance from a point to a closed outline
  function edgeDistance(pts, x, y) {
    let best = Infinity;
    for (let i = 0, j = pts.length - 1; i < pts.length; j = i++) {
      const [ax, ay] = pts[j], [bx, by] = pts[i], dx = bx - ax, dy = by - ay, L = dx * dx + dy * dy;
      const u = L ? Math.max(0, Math.min(1, ((x - ax) * dx + (y - ay) * dy) / L)) : 0;
      best = Math.min(best, Math.hypot(ax + u * dx - x, ay + u * dy - y));
    }
    return best;
  }
  function inBounds(b, [lon, lat]) {
    if (lat < b[0][1] - 0.01 || lat > b[1][1] + 0.01) return false;
    // (also a shape stored past 180°, Fiji's Lau at 181°E or the Chathams, against a tap read as -179°)
    if (b[0][0] <= b[1][0]) return [lon, lon + 360, lon - 360].some(l => l >= b[0][0] - 0.01 && l <= b[1][0] + 0.01);
    return lon >= b[0][0] - 0.01 || lon <= b[1][0] + 0.01; // crosses the date line
  }

  // ----- the globe's paths, done fast (jobs/optimise.md, 2026-11-28) -----
  // d3.geoPath works out every point of the globe with a dozen sines and cosines (turning it, testing it against the
  // horizon, projecting it) and checks each polygon against the horizon point by point: at full detail (about 200,000
  // points) a frame took about 140 ms. This makes the same path from unit vectors made once per shape, so turning the
  // globe costs a few multiplications per point. It follows d3 (orthographic, clipAngle 90, precision 0.3) step by step:
  //  - a piece (one polygon, or one line) wholly in front of the horizon: its points, with d3's resampling (extra points
  //    along an edge that would bow by more than 0.3 px) and its clipping's rule that a point within 1e-6 radians of the
  //    one before (turned coordinates) is left out;
  //  - wholly behind it: nothing;
  //  - across it: cut at the horizon and joined along it in 6° steps, as d3's clipCircle does (ported below);
  //  - anything else (points, the sphere, a polygon bigger than a hemisphere, or one that might hold the point d3's
  //    polygon clip measures from): d3 itself.
  // The result is d3's own path to within a billionth of a pixel (tests/suites/globe.js compares the two).
  const HALF = Math.PI / 2, TAU = 2 * Math.PI, GP_EPS = 1e-6, GP_MARGIN = 1e-4;
  const GP_COSMIN = Math.cos(30 * RAD); // (d3's resampling always splits an edge whose ends are more than 30° apart)
  const GP_CLOSE = Math.cos(3e-6); // two points closer than this might be one point to d3 (each coordinate within 1e-6)
  const gpAsin = x => (x > 1 ? HALF : x < -1 ? -HALF : Math.asin(x));
  const gpAcos = x => (x > 1 ? 0 : x < -1 ? Math.PI : Math.acos(x));
  // a shape's pieces, made once: each ring's points as unit vectors (d3 doesn't stream a ring's closing point), which
  // neighbours are close enough to need d3's same-point test, and a cap (centre and angular radius) holding the piece
  function gpPieces(g) {
    if (g._gp) return g._gp;
    const out = [];
    const walk = gm => {
      if (!gm) return;
      const t = gm.type;
      if (t === "FeatureCollection") gm.features.forEach(f => walk(f.geometry));
      else if (t === "Feature") walk(gm.geometry);
      else if (t === "Polygon" || t === "LineString") out.push(gpPiece(t, gm.coordinates));
      else if (t === "MultiPolygon") gm.coordinates.forEach(c => out.push(gpPiece("Polygon", c)));
      else if (t === "MultiLineString") gm.coordinates.forEach(c => out.push(gpPiece("LineString", c)));
      else if (t === "GeometryCollection") gm.geometries.forEach(walk);
      else out.push({ other: gm }); // a point or the sphere: d3 draws it
    };
    walk(g);
    return (g._gp = out);
  }
  function gpPiece(type, coordinates) {
    const closed = type === "Polygon", rings = closed ? coordinates : [coordinates], rs = [];
    let sx = 0, sy = 0, sz = 0;
    rings.forEach((ring, ri) => {
      const n = Math.max(0, ring.length - (closed ? 1 : 0)), v = new Float64Array(3 * n), near = new Uint8Array(n + 1);
      for (let i = 0; i < n; i++) {
        const l = ring[i][0] * RAD, p = ring[i][1] * RAD, cp = Math.cos(p);
        v[3 * i] = cp * Math.cos(l); v[3 * i + 1] = cp * Math.sin(l); v[3 * i + 2] = Math.sin(p);
        if (ri === 0) { sx += v[3 * i]; sy += v[3 * i + 1]; sz += v[3 * i + 2]; }
      }
      const close = (i, j) => (v[3 * i] * v[3 * j] + v[3 * i + 1] * v[3 * j + 1] + v[3 * i + 2] * v[3 * j + 2] > GP_CLOSE ? 1 : 0);
      for (let i = 1; i < n; i++) near[i] = close(i - 1, i);
      if (closed && n) near[n] = close(n - 1, 0); // the ring's closure: its last point and the first again
      rs.push({ v, n, near });
    });
    const L = Math.hypot(sx, sy, sz), c = L > 1e-9 ? [sx / L, sy / L, sz / L] : [1, 0, 0];
    let lo = 1;
    for (const r of rs) for (let i = 0; i < r.n; i++) lo = Math.min(lo, r.v[3 * i] * c[0] + r.v[3 * i + 1] * c[1] + r.v[3 * i + 2] * c[2]);
    // (a polygon within 45° of its middle is under a hemisphere, unless it's wound the other way: the rest of the world. Its
    // area seen from above that point says which, and is far quicker than d3's)
    let small = !closed;
    if (closed && lo > 0.71 && L > 1e-9) {
      const { v, n } = rs[0]; let a = 0;
      for (let i = 0, j = n - 1; i < n; j = i++) a += c[0] * (v[3 * j + 1] * v[3 * i + 2] - v[3 * j + 2] * v[3 * i + 1]) + c[1] * (v[3 * j + 2] * v[3 * i] - v[3 * j] * v[3 * i + 2]) + c[2] * (v[3 * j] * v[3 * i + 1] - v[3 * j + 1] * v[3 * i]);
      small = a < -1e-12 || d3.geoArea({ type, coordinates }) <= TAU; // (d3's way round: clockwise)
    } else if (closed) small = d3.geoArea({ type, coordinates }) <= TAU;
    return { closed, rings: rs, c, radius: L > 1e-9 ? gpAcos(lo) : Math.PI, small, geom: { type, coordinates } };
  }
  // a full-resolution tile's shape, its pieces in groups about HD_GROUP degrees across, each with a cap (hdPath skips those
  // off screen). A long piece is a group's own, so it doesn't widen the others' cap
  const HD_GROUP = 0.5;
  function hdGroups(g) {
    if (g._hdg) return g._hdg;
    const groups = new Map(), wide = HD_GROUP * RAD;
    gpPieces(g).forEach((P, i) => {
      if (!P.c) return; // (a point: none in the tiles)
      const key = P.radius > wide ? "own" + i : P.c.map(v => Math.floor(v / wide)).join();
      if (!groups.has(key)) groups.set(key, []);
      groups.get(key).push(P);
    });
    return (g._hdg = [...groups.values()].map(pieces => {
      const v = [0, 1, 2].map(i => pieces.reduce((t, P) => t + P.c[i], 0)), L = Math.hypot(...v), c = v.map(x => x / L);
      return { pieces, c, radius: Math.max(...pieces.map(P => gpAcos(P.c[0] * c[0] + P.c[1] * c[1] + P.c[2] * c[2]) + P.radius)) + 1e-6 };
    }));
  }
  // The view, for d3.geoOrthographic().rotate([rotate[0], rotate[1]]).scale(k).translate(tr).clipAngle(clipDeg) with
  // precision² d2 (`proj`, that projection, draws what this leaves to d3): its turn as d3 does it (the longitude turn,
  // then the latitude one) as a matrix on unit vectors, the clip circle, and d3's reference point for polygons on it.
  function gpViewOf(rotate, k, tr, clipDeg, d2, proj) {
    const dl = ((rotate[0] % 360) * RAD) % TAU, dp = (rotate[1] % 360) * RAD;
    const cl = Math.cos(dl), sl = Math.sin(dl), cp = Math.cos(dp), sp = Math.sin(dp);
    const M = [cl * cp, -sl * cp, -sp, sl, cl, 0, cl * sp, -sl * sp, cp];
    const r = clipDeg * RAD, cr = Math.cos(r), st = cr > 0 ? [0, -r] : [-Math.PI, r - Math.PI], cs = Math.cos(st[1]);
    const sv = [cs * Math.cos(st[0]), cs * Math.sin(st[0]), Math.sin(st[1])]; // (d3's clipCircle start point, turned)
    const S = [M[0] * sv[0] + M[3] * sv[1] + M[6] * sv[2], M[1] * sv[0] + M[4] * sv[1] + M[7] * sv[2], M[2] * sv[0] + M[5] * sv[1] + M[8] * sv[2]];
    return { M, k, tx: tr[0], ty: tr[1], cr, sr: Math.sin(r), radius: r, d2, S, proj, d3: new Map() };
  }
  // draw a shape's pieces into `out` (a canvas context or a Path2D) for the view V (gpViewOf). `fill`: the path is only
  // filled, so its rings needn't be closed (a fill closes them anyway: the same pixels)
  // `cut`: pieces wholly further than this from the middle of the view (radians) are left out, 0 for none
  function gpWrite(V, g, out, fill = false, cut = 0) { if (g) for (const P of gpPieces(g)) gpDraw(V, P, out, fill, cut); }
  function gpDraw(V, P, out, fill, cut = 0) {
    if (P.other) { gpD3(V, P.other, out); return; }
    const M = V.M, c = P.c, d = gpAcos(M[0] * c[0] + M[1] * c[1] + M[2] * c[2]); // the cap's centre from the view's
    if (cut && d - P.radius > cut) return;
    if (P.small && d + P.radius < V.radius - GP_MARGIN) { for (const r of P.rings) (cut ? gpQuick : gpFront)(V, r, P.closed, out, fill); return; }
    if (P.small && d - P.radius > V.radius + GP_MARGIN) return; // behind the globe
    // across the horizon
    if (!P.small) { gpD3(V, P.geom, out); return; }
    if (!P.closed) { gpClipLine(V, P.rings[0], out); return; }
    // a polygon's clip needs to know whether the polygon holds d3's reference point (V.S, on the horizon at the turned
    // globe's south pole): no, when the point is clearly outside the piece's cap; else worked out as d3 does (d3 itself
    // does the polygon when that hangs on rounding)
    const S = V.S, inside = gpAcos(S[0] * c[0] + S[1] * c[1] + S[2] * c[2]) > P.radius + GP_MARGIN ? false : gpHoldsStart(V, P);
    if (inside === null) gpD3(V, P.geom, out); else gpClipPolygon(V, P, out, fill, inside);
  }
  // d3's polygonContains(polygon, start) in the turned frame, for its start point at the south pole: the polygon holds it
  // when its rings wind the wrong way round the pole axis, or (not winding) when their area sum is negative. null when
  // the answer could hang on rounding: a point at a pole, an edge half way round, or no area to speak of.
  function gpHoldsStart(V, P) {
    const M = V.M, Q = Math.PI / 4;
    let angle = 0, sum = 0;
    for (const r of P.rings) {
      const v = r.v, n = r.n;
      if (!n) continue;
      const lam = new Float64Array(n), phi = new Float64Array(n);
      for (let i = 0; i < n; i++) {
        const X = v[3 * i], Y = v[3 * i + 1], Z = v[3 * i + 2], a = M[0] * X + M[1] * Y + M[2] * Z, b = M[3] * X + M[4] * Y + M[5] * Z, c = M[6] * X + M[7] * Y + M[8] * Z;
        if (Math.abs(c) > 1 - 1e-12) return null;
        lam[i] = Math.atan2(b, a); phi[i] = gpAsin(c);
      }
      let l0 = lam[n - 1], p0 = phi[n - 1] / 2 + Q, s0 = Math.sin(p0), c0 = Math.cos(p0);
      for (let i = 0; i < n; i++) {
        const l1 = lam[i], p1 = phi[i] / 2 + Q, s1 = Math.sin(p1), c1 = Math.cos(p1);
        const delta = l1 - l0, sign = delta >= 0 ? 1 : -1, abs = sign * delta, k = s0 * s1;
        if (Math.abs(abs - Math.PI) < 1e-9) return null;
        sum += Math.atan2(k * sign * Math.sin(abs), c0 * c1 + k * Math.cos(abs));
        angle += abs > Math.PI ? delta + sign * TAU : delta;
        l0 = l1; s0 = s1; c0 = c1;
      }
    }
    if (Math.abs(angle) < 1e-6 && Math.abs(sum) < 1e-9) return null;
    return angle < -GP_EPS || (angle < GP_EPS && sum < -1e-12);
  }
  // Chrome's closePath takes time in proportion to the whole path so far (it seems to copy it): closing each of a
  // thousand rings in one big path took 50 ms. So a ring to be closed goes into a small path of its own, which is closed
  // and then added to the big one (the same pixels; tested), and a ring that's only filled isn't closed at all.
  const gpOwn = out => (out.addPath ? new Path2D() : out), gpDone = (out, o) => { if (o !== out) out.addPath(o); };
  function gpD3(V, g, out) {
    if (out.addPath) { const o = new Path2D(); d3.geoPath(V.proj, o)(g); out.addPath(o); return; }
    let p = V.d3.get(out); if (!p) V.d3.set(out, (p = d3.geoPath(V.proj, out)));
    p(g);
  }
  // a shape's box on screen, [[x0, y0], [x1, y1]] as d3's path.bounds gives it, from its points' unit vectors; null if any of
  // it is at the horizon, or not a plain line or polygon (d3 works those out). All of it behind the globe: d3's empty box
  function gpBounds(V, g) {
    const M = V.M; let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
    for (const P of gpPieces(g)) {
      if (P.other || !P.small) return null;
      const c = P.c, d = gpAcos(M[0] * c[0] + M[1] * c[1] + M[2] * c[2]);
      if (d - P.radius > V.radius + GP_MARGIN) continue;
      if (d + P.radius > V.radius - GP_MARGIN) return null;
      const { v, n } = P.rings[0];
      for (let i = 0; i < 3 * n; i += 3) {
        const x = V.tx + V.k * (M[3] * v[i] + M[4] * v[i + 1] + M[5] * v[i + 2]), y = V.ty - V.k * (M[6] * v[i] + M[7] * v[i + 1] + M[8] * v[i + 2]);
        if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y;
      }
    }
    return [[x0, y0], [x1, y1]];
  }
  let gpScratch = new Float64Array(3 * 4096);
  // a ring or line wholly in front of the horizon
  function gpFront(V, r, closed, out, fill) {
    const M = V.M, v = r.v, n = r.n, near = r.near, k = V.k, tx = V.tx, ty = V.ty;
    if (gpScratch.length < 3 * n) gpScratch = new Float64Array(3 * n);
    const A = gpScratch;
    let m = 0, pa = 0, pb = 0, pc = 0;
    for (let i = 0; i < n; i++) {
      const X = v[3 * i], Y = v[3 * i + 1], Z = v[3 * i + 2];
      const a = M[0] * X + M[1] * Y + M[2] * Z, b = M[3] * X + M[4] * Y + M[5] * Z, c = M[6] * X + M[7] * Y + M[8] * Z;
      const skip = i > 0 && near[i] && gpSame(pa, pb, pc, a, b, c); // (d3 compares with the point before, kept or not)
      pa = a; pb = b; pc = c;
      if (skip) continue;
      A[3 * m] = a; A[3 * m + 1] = b; A[3 * m + 2] = c; m++;
    }
    // a ring's first point comes again at the end: when it matches the last point, d3 leaves the last point out
    if (closed && n && near[n] && gpSame(pa, pb, pc, A[0], A[1], A[2])) m--;
    if (m <= 0) return;
    const shut = closed && !fill, o = shut ? gpOwn(out) : out;
    let x0 = tx + k * A[1], y0 = ty - k * A[2];
    const fx = x0, fy = y0;
    o.moveTo(x0, y0);
    for (let j = 1; j < m; j++) {
      const b = A[3 * j + 1], c = A[3 * j + 2], x = tx + k * b, y = ty - k * c, dx = x - x0, dy = y - y0;
      // (most edges are too short for the resampling to look at: it starts at 0.6 px)
      if (dx * dx + dy * dy > 4 * V.d2) gpResample(V, o, x0, y0, NaN, A[3 * j - 3], A[3 * j - 2], A[3 * j - 1], x, y, NaN, A[3 * j], b, c, 16);
      o.lineTo(x, y); x0 = x; y0 = y;
    }
    if (closed) {
      gpResample(V, o, x0, y0, NaN, A[3 * m - 3], A[3 * m - 2], A[3 * m - 1], fx, fy, NaN, A[0], A[1], A[2], 16);
      if (shut) { o.closePath(); gpDone(out, o); }
    }
  }
  // the same in one go, for the world map's own levels (`cut`), which are drawn afresh at every frame of a turn: d3's points,
  // but for its leaving out one that's the same place as the last (the same picture)
  function gpQuick(V, r, closed, out, fill) {
    const [m0, m1, m2, m3, m4, m5, m6, m7, m8] = V.M, v = r.v, n = r.n, k = V.k, tx = V.tx, ty = V.ty, most = Math.sqrt(0.1 * V.d2) * 7.9 / k;
    if (!n) return;
    const o = closed && !fill ? gpOwn(out) : out, end = closed ? 3 * n + 3 : 3 * n;
    let a0 = 0, b0 = 0, c0 = 0, x0 = 0, y0 = 0;
    for (let i = 0; i < end; i += 3) {
      const j = i === 3 * n ? 0 : i, X = v[j], Y = v[j + 1], Z = v[j + 2];
      const a = m0 * X + m1 * Y + m2 * Z, b = m3 * X + m4 * Y + m5 * Z, c = m6 * X + m7 * Y + m8 * Z, x = tx + k * b, y = ty - k * c;
      if (i) {
        const da = a - a0, db = b - b0, dc = c - c0;
        if (da * da + db * db + dc * dc > most) gpResample(V, o, x0, y0, NaN, a0, b0, c0, x, y, NaN, a, b, c, 16);
        if (i < 3 * n) o.lineTo(x, y);
      } else o.moveTo(x, y);
      a0 = a; b0 = b; c0 = c; x0 = x; y0 = y;
    }
    if (o !== out) { o.closePath(); gpDone(out, o); } else if (closed && !fill) o.closePath();
  }
  // d3's same-point test, on turned coordinates (longitude and latitude, each within 1e-6 radians)
  function gpSame(a0, b0, c0, a1, b1, c1) {
    return Math.abs(Math.atan2(b0, a0) - Math.atan2(b1, a1)) < GP_EPS && Math.abs(gpAsin(c0) - gpAsin(c1)) < GP_EPS;
  }
  // d3's resampleLineTo, on unit vectors (the orthographic x and y are a turned point's second and third parts). l0, l1:
  // the ends' turned longitudes (NaN: worked out here, when needed), for d3's special case: a midpoint at the turned
  // globe's pole, or ends on one meridian, takes the mean of the ends' longitudes.
  function gpResample(V, out, x0, y0, l0, a0, b0, c0, x1, y1, l1, a1, b1, c1, depth) {
    const dx = x1 - x0, dy = y1 - y0, d2 = dx * dx + dy * dy;
    if (d2 > 4 * V.d2 && depth--) {
      // (an edge bows by its length squared / 8 radii: well under the precision, nothing to add, which is nearly every edge;
      // not at the very top and bottom of the globe, where d3 puts the midpoint a little off)
      const bow = V.k * ((a1 - a0) ** 2 + (b1 - b0) ** 2 + (c1 - c0) ** 2) / 7.9;
      if (bow * bow < 0.1 * V.d2 && Math.abs(c0) < 0.99) return;
      let a = a0 + a1, b = b0 + b1, c = c0 + c1;
      const m = Math.sqrt(a * a + b * b + c * c);
      a /= m; b /= m; c /= m;
      // (the ends' longitudes can only be within 1e-6 when the sine between them, a0 b1 - b0 a1 scaled, is that small)
      let mean = Math.abs(Math.abs(c) - 1) < GP_EPS;
      if (mean || Math.abs(a0 * b1 - b0 * a1) <= 4e-6 * Math.sqrt((a0 * a0 + b0 * b0) * (a1 * a1 + b1 * b1))) {
        if (l0 !== l0) l0 = Math.atan2(b0, a0);
        if (l1 !== l1) l1 = Math.atan2(b1, a1);
        mean = mean || Math.abs(l0 - l1) < GP_EPS;
      }
      const l2 = mean ? (l0 + l1) / 2 : NaN; // (else the midpoint's own longitude, worked out if it's needed)
      const x2 = V.tx + V.k * (mean ? Math.cos(gpAsin(c)) * Math.sin(l2) : b), y2 = V.ty - V.k * c;
      const dx2 = x2 - x0, dy2 = y2 - y0, dz = dy * dx2 - dx * dy2;
      if (dz * dz / d2 > V.d2 || Math.abs((dx * dx2 + dy * dy2) / d2 - 0.5) > 0.3 || a0 * a1 + b0 * b1 + c0 * c1 < GP_COSMIN) {
        gpResample(V, out, x0, y0, l0, a0, b0, c0, x2, y2, l2, a, b, c, depth);
        out.lineTo(x2, y2);
        gpResample(V, out, x2, y2, l2, a, b, c, x1, y1, l1, a1, b1, c1, depth);
      }
    }
  }
  // d3's resample stream and path output, for the pieces cut at the horizon: start(ring), point(l, a, b, c), end()
  function gpWriter(V, out) {
    let first = true, ring = false, o = out, x0 = 0, y0 = 0, l0 = 0, a0 = 0, b0 = 0, c0 = 0, fx = 0, fy = 0, fl = 0, fa = 0, fb = 0, fc = 0;
    return {
      start(isRing) { first = true; ring = isRing; o = ring ? gpOwn(out) : out; },
      point(l, a, b, c) {
        const x = V.tx + V.k * b, y = V.ty - V.k * c;
        if (first) { o.moveTo(x, y); first = false; fx = x; fy = y; fl = l; fa = a; fb = b; fc = c; }
        else { gpResample(V, o, x0, y0, l0, a0, b0, c0, x, y, l, a, b, c, 16); o.lineTo(x, y); }
        x0 = x; y0 = y; l0 = l; a0 = a; b0 = b; c0 = c;
      },
      end() { if (ring) { if (!first) gpResample(V, o, x0, y0, l0, a0, b0, c0, fx, fy, fl, fa, fb, fc, 16); o.closePath(); gpDone(out, o); } },
    };
  }
  // a ring's points turned to the view
  function gpTurn(V, r) {
    const M = V.M, v = r.v, T = new Float64Array(3 * r.n);
    for (let i = 0; i < r.n; i++) {
      const X = v[3 * i], Y = v[3 * i + 1], Z = v[3 * i + 2];
      T[3 * i] = M[0] * X + M[1] * Y + M[2] * Z; T[3 * i + 1] = M[3] * X + M[4] * Y + M[5] * Z; T[3 * i + 2] = M[6] * X + M[7] * Y + M[8] * Z;
    }
    return T;
  }
  // a point made by the clip (where an edge meets the horizon, or a moved end): its turned longitude and latitude, and
  // its unit vector worked out from them, as d3 streams it
  function gpRec(lam, phi) { const cp = Math.cos(phi); return { lam, phi, a: cp * Math.cos(lam), b: cp * Math.sin(lam), c: Math.sin(phi), flag: 0 }; }
  const gpLam = (T, i) => Math.atan2(T[3 * i + 1], T[3 * i]), gpPhi = (T, i) => gpAsin(T[3 * i + 2]);
  // where the great circle from ring point i to ring point j meets the horizon (d3's clipCircle intersect)
  function gpIntersect(V, T, i, j) {
    const ax = T[3 * i], ay = T[3 * i + 1], az = T[3 * i + 2], bx = T[3 * j], by = T[3 * j + 1], bz = T[3 * j + 2];
    const n0 = ay * bz - az * by, n1 = az * bx - ax * bz, n2 = ax * by - ay * bx;
    const n2n2 = n0 * n0 + n1 * n1 + n2 * n2, det = n2n2 - n0 * n0;
    if (!det) return gpRec(gpLam(T, i), gpPhi(T, i)); // (two polar points: d3 gives the first point back)
    const c1 = V.cr * n2n2 / det, c2 = -V.cr * n0 / det;
    const A0 = c1 + n0 * c2, A1 = n1 * c2, A2 = n2 * c2, u1 = -n2, u2 = n1; // u = [1, 0, 0] × n
    const w = A1 * u1 + A2 * u2, uu = u1 * u1 + u2 * u2, t2 = w * w - uu * (A0 * A0 + A1 * A1 + A2 * A2 - 1);
    const t = Math.sqrt(Math.max(0, t2)), s = (-w - t) / uu;
    const q0 = A0, q1 = u1 * s + A1, q2 = u2 * s + A2;
    return gpRec(Math.atan2(q1, q0), gpAsin(q2));
  }
  // d3's clipCircle line clip, for one ring (its first point again at the end) or line: sink.start(), sink.pt(p), sink.end()
  // with p a ring point's index or a clip point. Returns d3's "clean" flags (1: no cut, 2: first and last points in front).
  function gpClipRun(V, r, closed, T, sink) {
    let p0 = null, v0 = false, v00 = false, clean = 1;
    const count = closed ? r.n + 1 : r.n;
    for (let s = 0; s < count; s++) {
      const i = s === r.n ? 0 : s, v = T[3 * i] > V.cr;
      if (p0 === null && (v00 = v0 = v)) sink.start();
      if (v !== v0) {
        clean = 0;
        let p2;
        if (v) { sink.start(); p2 = gpIntersect(V, T, i, p0); sink.pt(p2); }
        else { p2 = gpIntersect(V, T, p0, i); p2.flag = 2; sink.pt(p2); sink.end(); }
        p0 = p2;
      }
      if (v) {
        let same = false;
        if (p0 !== null) {
          if (typeof p0 === "number") same = !!r.near[s] && gpSame(T[3 * p0], T[3 * p0 + 1], T[3 * p0 + 2], T[3 * i], T[3 * i + 1], T[3 * i + 2]);
          else same = Math.abs(p0.lam - gpLam(T, i)) < GP_EPS && Math.abs(p0.phi - gpPhi(T, i)) < GP_EPS;
        }
        if (!same) sink.pt(i);
      }
      p0 = i; v0 = v;
    }
    if (v0) sink.end();
    return clean | ((v00 && v0) << 1);
  }
  const gpEmit = (w, T, p) => { if (typeof p === "number") w.point(NaN, T[3 * p], T[3 * p + 1], T[3 * p + 2]); else w.point(p.lam, p.a, p.b, p.c); };
  function gpClipLine(V, r, out) {
    const T = gpTurn(V, r), w = gpWriter(V, out);
    gpClipRun(V, r, false, T, { start() { w.start(false); }, pt(p) { gpEmit(w, T, p); }, end() { w.end(); } });
  }
  // a path kept as a list (0 x y: moveTo, 1 x y: lineTo, 2: closePath), to be drawn once it's known to be right
  function gpRecorder() {
    const a = [];
    return { a, moveTo(x, y) { a.push(0, x, y); }, lineTo(x, y) { a.push(1, x, y); }, closePath() { a.push(2); },
      replay(out, fill) { // (each ring into a small path of its own, closed, unless the path is only filled: gpOwn)
        const shut = !fill;
        let o = out;
        for (let i = 0; i < a.length;) {
          const c = a[i];
          if (c === 2) { if (shut) { o.closePath(); gpDone(out, o); o = out; } i++; continue; }
          if (c === 0) { if (shut) { gpDone(out, o); o = gpOwn(out); } o.moveTo(a[i + 1], a[i + 2]); } else o.lineTo(a[i + 1], a[i + 2]);
          i += 3;
        }
      } };
  }
  // a polygon across the horizon: its rings cut (a ring wholly in front is drawn as it is), then the cut stretches joined
  // along the horizon (d3's clip polygonEnd and clipRejoin; `inside`: the polygon holds d3's reference point). Where the
  // joining hangs on rounding (a cut at the turned globe's pole, where its longitude is anything; two cuts in almost the
  // same place, whose order is a toss-up) d3 does the whole polygon, so the result is d3's own.
  function gpClipPolygon(V, P, out, fill, inside) {
    const rec = gpRecorder(), w = gpWriter(V, rec), segs = [];
    let fragile = false;
    for (const r of P.rings) {
      const T = gpTurn(V, r), buf = [];
      for (let i = 0; i < r.n; i++) if (Math.abs(T[3 * i] - V.cr) < 1e-12) fragile = true; // (a point on the horizon itself)
      let cur = null;
      const clean = gpClipRun(V, r, true, T, { start() { buf.push((cur = [])); },
        pt(p) { cur.push(p); if (typeof p !== "number" && Math.abs(p.c) > 1 - 1e-9) fragile = true; }, end() {} });
      if (fragile) break;
      if (!buf.length) continue;
      if (clean & 1) {
        const seg = buf[0], m = seg.length - 1;
        if (m > 0) { w.start(true); for (let i = 0; i < m; i++) gpEmit(w, T, seg[i]); w.end(); }
        continue;
      }
      if (buf.length > 1 && clean & 2) buf.push(buf.pop().concat(buf.shift()));
      for (const s of buf) if (s.length > 1) { s.T = T; segs.push(s); }
    }
    if (!fragile && segs.length) fragile = !gpRejoin(V, segs, inside, w);
    else if (!fragile && inside) { w.start(true); gpCircle(V, w, null, null, 1); w.end(); } // (the whole disc: d3's "sphere" ring)
    if (fragile) gpD3(V, P.geom, out); else rec.replay(out, fill);
  }
  function GpX(x, z, o, e) { this.x = x; this.z = z; this.o = o; this.e = e; this.v = false; this.n = this.p = null; }
  function gpLink(a) {
    const n = a.length; if (!n) return;
    let i = 0, x = a[0], b;
    while (++i < n) { x.n = b = a[i]; b.p = x; x = b; }
    x.n = b = a[0]; b.p = x;
  }
  // d3's compareIntersection (the order of the cut points round the horizon)
  const gpCompare = (a, b) => ((a = a.x).lam < 0 ? a.phi - HALF - GP_EPS : HALF - a.phi) - ((b = b.x).lam < 0 ? b.phi - HALF - GP_EPS : HALF - b.phi);
  // d3's clipRejoin; false (and nothing drawn yet that counts) when two cuts are too close to order reliably
  function gpRejoin(V, segments, startInside, w) {
    const subject = [], clip = [];
    const end = (seg, i) => { const p = seg[i]; if (typeof p !== "number") return p; return (seg[i] = Object.assign(gpRec(gpLam(seg.T, p), gpPhi(seg.T, p)), { a: seg.T[3 * p], b: seg.T[3 * p + 1], c: seg.T[3 * p + 2] })); };
    for (const seg of segments) {
      const n = seg.length - 1; if (n <= 0) continue;
      const p0 = end(seg, 0); let p1 = end(seg, n);
      if (Math.abs(p0.lam - p1.lam) < GP_EPS && Math.abs(p0.phi - p1.phi) < GP_EPS) {
        if (!p0.flag && !p1.flag) { w.start(true); for (let i = 0; i < n; i++) gpEmit(w, seg.T, seg[i]); w.end(); continue; }
        p1 = seg[n] = Object.assign(gpRec(p1.lam + 2 * GP_EPS, p1.phi), { flag: p1.flag }); // (d3 nudges a degenerate end)
      }
      let x;
      subject.push((x = new GpX(p0, seg, null, true))); clip.push((x.o = new GpX(p0, null, x, false)));
      subject.push((x = new GpX(p1, seg, null, false))); clip.push((x.o = new GpX(p1, null, x, true)));
    }
    if (!subject.length) return true;
    clip.sort(gpCompare);
    for (let i = 1; i < clip.length; i++) if (gpCompare(clip[i], clip[i - 1]) < 1e-9) return false;
    gpLink(subject); gpLink(clip);
    for (let i = 0; i < clip.length; ++i) clip[i].e = startInside = !startInside;
    const start = subject[0];
    for (;;) {
      let current = start, isSubject = true;
      while (current.v) if ((current = current.n) === start) return true;
      let points = current.z;
      w.start(true);
      do {
        current.v = current.o.v = true;
        if (current.e) {
          if (isSubject) for (let i = 0; i < points.length; ++i) gpEmit(w, points.T, points[i]);
          else gpCircle(V, w, current.x, current.n.x, 1);
          current = current.n;
        } else {
          if (isSubject) { points = current.p.z; for (let i = points.length - 1; i >= 0; --i) gpEmit(w, points.T, points[i]); }
          else gpCircle(V, w, current.x, current.p.x, -1);
          current = current.p;
        }
        current = current.o;
        points = current.z;
        isSubject = !isSubject;
      } while (!current.v);
      w.end();
    }
  }
  // d3's circleStream along the horizon (radius 90°, 6° steps) from one clip point to another
  function gpCircle(V, w, from, to, dir) {
    const cosR = V.cr, sinR = V.sr, step = dir * 6 * RAD;
    let t0, t1;
    if (from === null) { t0 = V.radius + dir * TAU; t1 = V.radius - step / 2; } // (all the way round)
    else { t0 = gpCircleAngle(cosR, from); t1 = gpCircleAngle(cosR, to); if (dir > 0 ? t0 < t1 : t0 > t1) t0 += dir * TAU; }
    for (let t = t0; dir > 0 ? t > t1 : t < t1; t -= step) {
      const p = gpRec(Math.atan2(-sinR * Math.cos(t), cosR), gpAsin(-sinR * Math.sin(t)));
      w.point(p.lam, p.a, p.b, p.c);
    }
  }
  function gpCircleAngle(cosR, p) { // d3's circleRadius: a point's signed angle round the horizon
    const cp = Math.cos(p.phi);
    let x = cp * Math.cos(p.lam) - cosR, y = cp * Math.sin(p.lam), z = Math.sin(p.phi);
    const L = Math.sqrt(x * x + y * y + z * z); x /= L; y /= L; z /= L;
    const r = gpAcos(-y);
    return ((-z < 0 ? -r : r) + TAU - GP_EPS) % TAU;
  }
  GG.gpWrite = gpWrite; // (tests/suites/globe.js)
  // for other globes (the splash): draw(shape, out, fill) as d3.geoPath(proj, out)(shape), proj being
  // d3.geoOrthographic().rotate(rotate).scale(k).translate(tr).clipAngle(clipDeg) with precision² d2
  GG.gpOrtho = (rotate, k, tr, clipDeg, d2, proj) => { const V = gpViewOf(rotate, k, tr, clipDeg, d2, proj); return (g, out, fill) => gpWrite(V, g, out, fill); };
})();
