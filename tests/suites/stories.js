// The stories (js/timelines.js on the time machine's map; data/timelines/, kind "story"): each one opens, every moment
// shows its year and caption, moves the time machine to that year, draws its markers and its states (quickly), and a
// tap on one of its states opens that state's card; ‹ › and Play move through it, leaving it gives the slider back.
T.run(async () => {
  await T.ready();
  const { $ } = T, TL = GG.Timelines;
  const all = (await TL.index()).filter(i => i.kind === "story");
  // tests/run.py shares the stories among several pages (part=2/6), so that they run side by side: the longest first, each
  // to the page with the fewest moments so far; their drawing is timed on pages of its own (timing=1), each run alone, as
  // pages running beside it would slow it. only=egypt,sudan: just those stories, everything. No query: all, in one page.
  const Q = new URLSearchParams(location.search), only = (Q.get("only") || "").split(",").filter(Boolean);
  const [part, parts] = (Q.get("part") || "1/1").split("/").map(Number);
  const timing = Q.get("timing") === "1", times = timing || !Q.get("part"), load = Array(parts).fill(0), items = [];
  [...all].sort((a, b) => b.stops - a.stops || (a.id < b.id ? -1 : 1)).forEach(it => {
    const k = load.indexOf(Math.min(...load)); load[k] += it.stops;
    if (k === part - 1 && (!only.length || only.includes(it.id))) items.push(it);
  });
  if (part === 1 && !timing && !only.length) T.metric("stories: how many", all.length);
  if (only.length) T.eq("the stories asked for are there", items.length, only.length);
  T.info(`${timing ? "timings" : `part ${part} of ${parts}`}: ${items.map(i => i.id).join(", ")}`);
  if (!items.length) { T.check("no stories yet (nothing to check)", true); return; }
  GG.tmMenu.start({ year: 1914 });
  await T.until(() => GG.TimeMachine.active() && GG.TimeMachine.rows.length, 20000);
  const main = GG.debug.main;
  // a second of busy work before a timing, so the draw is timed with the CPU at full speed (as the perf suite does)
  const busy = ms => { const end = performance.now() + ms; let x = 0; while (performance.now() < end) x += Math.sqrt(x + 1); return x; };
  let worstAll = 0, frameAll = 0;
  const starts = {}; // (the pane each story opens with)
  const yr = s => Math.min(2024, Math.floor(s.y)); // (the time machine itself ends in 2024: a later moment has its world) (a moment can fall within a year: the time machine shows the whole year)
  for (const it of items) {
    const ok = await TL.story.start(it.id, { play: false });
    if (timing) { if (!ok) { T.check(`${it.id}: opens`, false); continue; } }
    else if (!T.check(`${it.id}: opens`, ok && !$("stBar").hidden && $("tmBar").hidden)) continue;
    const t = TL.story.data;
    starts[it.id] = TL.story.pane;
    // the story's own layer, timed on its own at every moment (the time machine's map under it is the time machine's)
    // (its land is painted once a moment, and kept; its names and markers are drawn every time)
    const st = GG.TimeMachine.story, drawStory = st.draw, paintStory = st.paint;
    let own = 0, land = 0;
    // (the browser puts drawing off till it must: reading a pixel makes it finish, before the clock starts and before it stops)
    st.paint = (c, ...a) => { c.getImageData(0, 0, 1, 1); const q = performance.now(); paintStory(c, ...a); c.getImageData(0, 0, 1, 1); land = performance.now() - q; };
    st.draw = (...a) => { const q = performance.now(); drawStory(...a); own = land + performance.now() - q; };
    let shown = 0, marks = 0, years = 0, flags = 0;
    const took = []; // (its layer's time, moment by moment)
    for (let i = 0; i < t.stops.length; i++) {
      const s = t.stops[i];
      TL.story.go(i);
      await T.until(() => GG.TimeMachine.year === yr(s), 5000);
      await T.W(60);
      if (GG.TimeMachine.year === yr(s)) years++;
      if ($("stCap").textContent.includes(s.t)) shown++;
      flags += $("stCap").querySelectorAll("img").length;
      marks += TL.story.markersNow().length;
      main.draw();
      took.push(own);
    }
    // (a reading over the limit is taken again with the CPU at full speed, which it isn't after a wait: the same paint took
    // 46 ms or 87. All drawn anew, its shapes' paths too, three times: the quickest counts)
    for (let i = 0; times && i < took.length; i++) {
      if (took[i] < 75) continue;
      TL.story.go(i);
      await T.until(() => GG.TimeMachine.year === yr(t.stops[i]), 5000);
      await T.W(60);
      busy(400);
      const first = took[i], again = [0, 1, 2].map(() => { GG.TimeMachine.setStory(st); main.draw(); return own; });
      took[i] = Math.min(first, ...again);
      T.info(`${it.id}: ${t.stops[i].y} took ${first.toFixed(1)} ms; at full speed ${again.map(v => v.toFixed(1)).join(", ")}`);
    }
    const worst = Math.max(...took), worstAt = took.indexOf(worst);
    st.draw = drawStory; st.paint = paintStory;
    worstAll = Math.max(worstAll, worst);
    if (!timing) T.check(`${it.id}: each of its ${t.stops.length} moments shows its caption and year`, shown === t.stops.length && years === t.stops.length, `${shown}, ${years}`);
    if (times) {
    T.check(`${it.id}: its own layer, painted once a moment, takes under 75 ms`, worst < 75, `${worst.toFixed(1)} ms at ${t.stops[worstAt].y}`);
    // the whole frame at its slowest moment (the time machine's map and the story): under 50 ms
    TL.story.go(worstAt);
    await T.until(() => GG.TimeMachine.year === yr(t.stops[worstAt]), 5000);
    await T.W(1500);
    busy(400); main.draw();
    const q = performance.now(); for (let k = 0; k < 5; k++) main.draw();
    const frame = (performance.now() - q) / 5;
    frameAll = Math.max(frameAll, frame);
    T.check(`${it.id}: a whole frame at its slowest moment draws in under 50 ms`, frame < 50, `${frame.toFixed(1)} ms at ${t.stops[worstAt].y}`);
    T.info(`${it.id}: ${t.stops.length} moments, ${marks} markers and ${flags} flags shown; its layer ${worst.toFixed(1)} ms at worst, a whole frame ${frame.toFixed(1)} ms`);
    }
    if (timing) { TL.story.stop(); await T.W(200); continue; }
    // a tap on a piece of the story held at the last moment: its holder's card
    const last = t.stops[t.stops.length - 1];
    TL.story.go(t.stops.length - 1);
    await T.until(() => GG.TimeMachine.year === yr(last), 5000);
    const held = t.pieces.filter(p => TL.holderAt(p.f.properties.held, last.y));
    if (held.length) {
      const big = held.sort((a, b) => b.a - a.a)[0];
      main.lookAt(big.c[0], big.c[1], 25, false); await T.W(400);
      if (d3.geoContains(big.f, big.c)) {
        const p = T.screenOf(big.c); T.tap(p[0], p[1]); await T.W(500);
        const k = TL.holderAt(big.f.properties.held, last.y);
        T.eq(`${it.id}: a tap on ${big.f.properties.n} in ${last.y}`, T.card(), t.H[k].n);
        $("lcClose").click();
      }
    }
    // the short pane: a few words for every moment, which don't cover the map; and the arrow between the two
    if (!timing) {
      T.eq(`${it.id}: starts with its pane open`, starts[it.id], "open");
      const brief = t.stops.filter(s => s.b && s.b.length <= 50).length;
      T.check(`${it.id}: each moment has a few words for the short pane`, brief === t.stops.length, `${brief} of ${t.stops.length}`);
      $("stFold").click();
      const hs = Math.max(...t.stops.map((s, i) => { TL.story.go(i); return $("stBar").offsetHeight; }));
      T.check(`${it.id}: the short pane is at most 115 px high`, TL.story.pane === "short" && hs <= 115, hs);
      T.check(`${it.id}: …with the year, those words and the slider`, $("stBrief").offsetHeight > 0 && $("stBrief").textContent === last.b && !$("stCap").offsetHeight && $("stRange").offsetHeight > 0 && $("stYear").offsetHeight > 0);
      { const MON = "January February March April May June July August September October November December".split(" "), fl = s => Math.floor(s.y), twice = s => t.stops.filter(q => fl(q) === fl(s)).length > 1;
        const wrong = short => t.stops.filter((s, i) => { TL.story.go(i); const w = $("stYear").textContent, m = s.mo ? MON[s.mo - 1] : ""; return !(m ? twice(s) && w.startsWith((short ? m.slice(0, 3) : m) + " ") : /^(AD )?\d+( BC)?$/.test(w)); }).map(s => s.y);
        const a = wrong(true); $("stFold").click(); const b = wrong(false); $("stFold").click();
        T.check(`${it.id}: the month with the year, where a year has more than one step`, !a.length && !b.length && t.stops.every((s, i, l) => !i || !s.mo || !l[i - 1].mo || fl(l[i - 1]) !== fl(s) || l[i - 1].mo <= s.mo), a.concat(b).join(", ")); }
      $("stFold").click();
      T.check(`${it.id}: the arrow opens it again`, TL.story.pane === "open" && $("stCap").offsetHeight > 0 && !$("stBrief").offsetHeight);
    }
    // ‹ ›, then out
    TL.story.go(0); await T.W(100);
    $("stNext").click(); await T.W(100);
    T.check(`${it.id}: › moves on`, TL.story.index === Math.min(1, t.stops.length - 1));
    TL.story.stop(); await T.W(200);
    T.check(`${it.id}: leaving it gives the slider back`, $("stBar").hidden && !$("tmBar").hidden && !TL.story.on);
  }
  if (times) T.info(`stories: the slowest story layer drew in ${worstAll.toFixed(1)} ms, the slowest whole frame in ${frameAll.toFixed(1)} ms`);
  if (timing) return;
  // the world stories (Timelines.md, C): who has a place at a moment, by a tap on it
  const WORLD = {
    scramble: [[1880, [4.5, 13.0], "African states"], [1896.2, [38.7, 9.0], "Ethiopia"], [1914, [15.3, -4.6], "Congo Free State, then Belgian Congo"], [1914, [39.0, -6.0], "Germany"]],
    decolonisation: [[1947.62, [77.0, 28.0], "Independent since 1945"], [1947.62, [106.9, -6.6], "Ruled by the Netherlands"], [1960.92, [3.0, 34.0], "Ruled by France"], [1962.6, [3.0, 34.0], "Independent since 1945"]],
    endofussr: [[1989.65, [24.0, 56.8], "Soviet Union"], [1991.99, [24.0, 56.8], "Newly independent countries"], [1989.65, [13.0, 51.5], "Other communist states of eastern Europe"], [1990.76, [13.0, 51.5], "Germany"]],
    coldwar: [[1955.4, [10.0, 50.0], "NATO (from 1949)"], [1955.4, [13.0, 51.5], "Soviet Union and its allies (the Warsaw Pact, 1955–1991)"], [1961.7, [78.0, 22.0], "Non-Aligned Movement (from 1961)"]],
    spreadofislam: [[632.45, [45.0, 24.0], "Land ruled by Muslims, to 750"], [1500, [102.0, -0.5], "Where most people became Muslims later, roughly"]],
    christianitybuddhism: [[-240, [78.0, 22.0], "Buddhism, roughly"], [2020, [20.0, 0.0], "Christianity, roughly"]],
    blackdeath: [[1348.5, [11.5, 43.5], "Reached by the plague, roughly"]],
    silkroads: [[100, [2.0, 47.0], "Rome, later Byzantium"], [1275.5, [100.0, 45.0], "Mongol empires"]],
    americas: [[1775.3, [-76.0, 41.0], "Ruled by Britain"], [1804, [-72.3, 19.0], "Independent countries"], [1822.7, [-50.0, -12.0], "Independent countries"], [1898.97, [-78.5, 21.6], "Under the United States"]],
    westernrome: [[376.5, [2.5, 47.0], "Western Roman Empire"], [452.6, [20.5, 47.0], "Huns, and the peoples they ruled"], [476.7, [11.5, 43.5], "Italy under Odoacer"]],
    vikings: [[793.5, [9.5, 56.0], "The Vikings' homelands"], [874.5, [-19.0, 65.0], "Settled or ruled by Norse people"], [907.5, [31.0, 56.0], "Kyivan Rus'"]],
    crusades: [[1187.85, [31.0, 28.0], "Ayyubid Sultanate"], [1250.5, [31.0, 28.0], "Mamluk Sultanate"]],
    europe1919: [[1914.5, [19.0, 47.5], "Austria-Hungary"], [1919.75, [14.4, 49.8], "New countries"], [1920.65, [44.0, 33.0], "Mandates: ruled by Britain and France for the League of Nations"]],
    partitionofindia: [[1946.65, [79.0, 23.0], "British India"], [1947.63, [78.3, 17.4], "Princely states that hadn't chosen in August 1947"], [1947.63, [90.0, 24.3], "Pakistan"], [1971.97, [90.0, 24.3], "Bangladesh"]],
    bantu: [[2015, [28.0, -5.0], "Where Bantu languages were spoken, very roughly"]],
    europeanunion: [[1973.1, [-1.5, 52.5], "Members of the European Communities, then the EU"], [2020.1, [-1.5, 52.5], "Left"]],
    iberia: [[718, [-4.5, 39.0], "Al-Andalus: land ruled by Muslims"], [1147.8, [-8.2, 40.5], "Portugal"], [1492, [-3.6, 37.4], "Asturias, then León and Castile"]],
    napoleon: [[1799.86, [2.5, 47.0], "France"], [1808.4, [-4.0, 40.0], "Spain and Portugal, at war with France"], [1812.3, [14.5, 53.2], "Prussia"], [1812.3, [35.8, 55.0], "Russian Empire"]],
    womensvote: [[1893.75, [170.5, -44.5], "Women could vote, by law, as men could"], [1902.5, [134.0, -25.0], "Only some women could vote"], [1971.2, [8.2, 46.8], "Women could vote, by law, as men could"]],
    independencedays: [[1949.9, [78.0, 22.0], "Independent 1945–1959"], [1975.95, [17.5, -12.5], "Independent 1960–1979"], [2024.5, [37.5, 0.5], "Independent 1960–1979"]],
    nato: [[1955.4, [19.5, 52.0], "Warsaw Pact"], [1999.3, [19.5, 52.0], "Joined since 1990"]],
    hittiteempire: [[-1595, [36.3, 38.5], "Hittite Empire"], [-1180, [38.0, 37.5], "Neo-Hittite kingdoms"]],
    babylonempire: [[-1763, [45.5, 31.6], "Babylon"], [-1500, [45.0, 32.0], "Babylonia under the Kassites"]],
    neobabylonempire: [[-626, [42.5, 36.0], "Neo-Assyrian Empire"], [-587, [38.5, 35.8], "Neo-Babylonian Empire"], [-539, [44.0, 33.5], "Achaemenid Persian Empire"]],
    kushempire: [[-730, [31.0, 27.5], "Kingdom of Kush"], [-24, [30.0, 26.5], "Roman Empire"]],
    carthageempire: [[-218, [-4.0, 37.6], "Carthage"], [-146, [9.8, 36.3], "Roman Republic"]],
    macedonkingdom: [[-338, [22.0, 40.7], "Kingdom of Macedon"], [-323, [52.0, 32.0], "Alexander's empire"]],
    seleucidempire: [[-281, [52.0, 32.0], "Seleucid Empire"], [-141, [52.0, 32.0], "Parthian Empire"]],
    ptolemaickingdom: [[-246, [30.5, 28.0], "Ptolemaic Egypt"], [-30, [30.5, 28.0], "Rome"]],
    xiongnuempire: [[-176, [103.0, 47.0], "Xiongnu"], [-119, [113.0, 33.0], "Han dynasty"]],
    qinempire: [[-260, [115.0, 34.0], "The other Warring States"], [-214, [115.0, 34.0], "Qin"]],
    rashiduncaliphate: [[651, [52, 32], "Rashidun Caliphate"], [661, [52, 32], "Umayyads"]],
    gokturkkhaganate: [[560, [100, 47], "Göktürk Khaganate"], [581, [66, 44], "Western Göktürks"], [744, [104, 47], "Uyghur Khaganate"]],
    tibetanempire: [[763, [88, 32], "Tibetan Empire"], [842, [88, 32], "Tibetan lands under local rulers"]],
    aksumkingdom: [[525, [39, 14], "Kingdom of Aksum"], [575, [47, 15.5], "Sasanian Persian Empire"]],
    bulgarianempire: [[917, [25, 43], "Bulgarian Empire"], [1018, [25, 43], "Byzantine Empire"], [1396, [25, 42.5], "Ottoman Empire"]],
    kievanrus: [[988, [32, 54], "Kyivan Rus'"], [1132, [32, 54], "Principalities of Rus'"], [1240, [30.6, 50], "Mongol Empire"], [1240, [32, 54], "Principalities of Rus'"]],
    fatimidcaliphate: [[969, [29, 27], "Fatimid Caliphate"], [1171, [29, 27], "Saladin's lands"]],
    ayyubidsultanate: [[1187, [29, 27], "Ayyubid Sultanate"], [1250, [37.5, 34.5], "Ayyubid Sultanate"], [1250, [29, 27], "Mamluk Sultanate"]],
    mamluksultanate: [[1291, [29, 27], "Mamluk Sultanate"], [1517, [29, 27], "Ottoman Empire"]],
    almoravidempire: [[1086, [-9, 24], "Almoravid Empire"], [1086, [-5, 37.5], "Muslim taifas of Spain"]],
    almohadcaliphate: [[1160, [2, 35.5], "Almohad Caliphate"], [1269, [-5, 33.5], "Marinids"]],
    delhisultanate: [[1327, [78, 24], "Delhi Sultanate"], [1352, [77, 18], "Bahmani Sultanate"], [1526, [77, 29.5], "Mughal Empire"]],
    cholaempire: [[1025, [78.5, 11.5], "Chola Empire"], [1279, [78, 10.5], "Pandya Empire"]],
    songdynasty: [[1050, [113, 30], "Song dynasty"], [1127, [113, 36], "Jin dynasty"]],
    liaodynasty: [[938, [114, 43], "Liao dynasty"], [1132, [85, 43], "Western Liao"]],
    jindynasty: [[1127, [116, 36], "Jin dynasty"], [1234, [116, 36], "Mongol Empire"]],
    yuandynasty: [[1271, [113, 27], "Southern Song"], [1279, [113, 27], "Yuan dynasty"], [1368, [113, 27], "Ming dynasty"]],
    goldenhorde: [[1313, [60, 50], "Golden Horde"], [1450, [34, 45.3], "Khanates of Crimea and Kazan, and the Nogai"]],
    ilkhanate: [[1256, [44, 32.8], "Abbasid Caliphate"], [1258, [44, 32.8], "Ilkhanate"]],
    chagataikhanate: [[1370, [78, 44], "Chagatai Khanate"], [1370, [67, 38.5], "Timur's empire"], [1347, [67, 38.5], "The western half"]],
    serbianempire: [[1346, [21.5, 40.5], "Serbia"], [1459, [21, 43.5], "Ottoman Empire"]],
    angevinempire: [[1189, [0.5, 47.8], "Angevin Empire"], [1204, [0.5, 47.8], "Kingdom of France"]],
    northseaempire: [[1028, [-1, 52.5], "Denmark, and Cnut's empire"], [1035, [-1, 52.5], "England"]],
    venetianrepublic: [[1669, [24.8, 35.2], "Ottoman Empire"], [1489, [12, 45.6], "Republic of Venice"]],
    majapahitempire: [[1365, [103, -1], "Majapahit"], [1527, [110.8, -7.3], "Sultanate of Demak"]],
    kanembornu: [[1580, [13, 13], "Bornu"], [1893, [13, 13.6], "Rabih's lands"]],
    greatzimbabwe: [[1300, [30.2, -20.8], "Great Zimbabwe"], [1550, [33.5, -18], "Kingdom of Mutapa"]],
    vijayanagaraempire: [[1450, [77.5, 13.5], "Vijayanagara Empire"], [1450, [77, 18.2], "Bahmani Sultanate, then the Deccan sultanates"]],
    ayutthayakingdom: [[1569, [100.5, 15.5], "Burma"], [1686, [100.5, 15.5], "Ayutthaya"]],
    polandlithuania: [[1618, [27, 52.5], "Poland–Lithuania"], [1795, [27, 52.5], "Russia"]],
    swedishempire: [[1611, [15.0, 60.5], "Swedish Empire"], [1721, [25.5, 58.8], "Russia"]],
    dutchempire: [[1640, [-36.0, -7.5], "Dutch Empire"], [1914, [113.5, -1.0], "Dutch Empire"], [1942, [113.5, -1.0], "Occupied by Japan"], [1975, [113.5, -1.0], "Indonesia"]],
    marathaempire: [[1674, [73.8, 17.8], "Maratha Empire"], [1758, [77.0, 23.0], "Maratha Empire"], [1818, [77.0, 23.0], "British East India Company"]],
    durraniempire: [[1747, [66.0, 32.0], "Durrani Empire"], [1819, [74.0, 32.5], "Sikh Empire"], [1826, [66.0, 32.0], "Emirate of Afghanistan"]],
    sikhempire: [[1799, [74.0, 31.8], "Sikh Empire"], [1849, [74.0, 31.8], "British East India Company"]],
    asanteempire: [[1745, [-1.6, 7.0], "Asante Empire"], [1745, [-0.8, 9.6], "Lands that paid Asante"], [1902, [-1.6, 7.0], "British Gold Coast"]],
    oyoempire: [[1300, [4.3, 8.9], "Oyo Empire"], [1730, [2.8, 7.5], "Oyo Empire"]],
    sokotocaliphate: [[1836, [8.0, 11.0], "Sokoto Caliphate"], [1903, [8.0, 11.0], "Britain, France and Germany"]],
    zulukingdom: [[1825, [31.3, -28.0], "Zulu Kingdom"], [1887, [31.42, -28.3], "British lands"], [1887, [30.8, -27.75], "Boer republics"]],
    joseonkingdom: [[1446, [127.5, 37.0], "Joseon, then the Korean Empire"], [1910, [127.5, 37.0], "Japan"]],
    hawaiiankingdom: [[1795, [-155.5, 19.6], "Hawaiian Kingdom"], [1795, [-159.5, 22.05], "Kaua‘i and Ni‘ihau"], [1898, [-155.5, 19.6], "United States"], [1941.93, [-155.5, 19.6], "Territory of Hawaii (United States)"], [1959.7, [-155.5, 19.6], "Hawaii, a US state"]],
    germanempire: [[1701, [13.4, 52.6], "Prussia"], [1871, [11.5, 48.5], "German Empire"], [1904, [17.0, -23.0], "German Empire"]],
    italianempire: [[1896, [38.7, 9.5], "Ethiopia"], [1936, [38.7, 9.5], "Italy and its colonies"], [1930, [15.0, 29.0], "Italy and its colonies"]],
    belgianempire: [[1895, [23.0, -2.0], "Congo Free State, King Leopold's own"], [1945, [23.0, -2.0], "Belgium and its colonies"]],
    grancolombia: [[1828, [-73.5, 5.5], "Gran Colombia"], [1830.5, [-66.0, 8.5], "Venezuela"]],
    brazilempire: [[1808, [-48.0, -14.0], "Portuguese Brazil"], [1831, [-48.0, -14.0], "Empire of Brazil"], [1831, [-56.0, -33.0], "Uruguay"]],
    nazigermany: [[1933.1, [10.5, 51.0], "Nazi Germany"], [1942.88, [21.5, 52.0], "Occupied by Nazi Germany"], [1941.92, [37.0, 55.0], "Occupied by Nazi Germany"], [1945.36, [10.5, 51.0], "Occupied by the Allies"]],
    mayacities: [[700, [-89.6, 17.2], "Maya cities"], [1697, [-89.0, 20.0], "Spanish Empire"]],
    tiwanakuempire: [[800, [-68.6, -16.5], "Tiwanaku"]],
    wariempire: [[850, [-74.2, -13.0], "Wari Empire"]],
    toltecempire: [[950, [-99.2, 20.1], "Toltec lands"], [1500, [-99.0, 19.3], "Aztec Empire"]],
    haudenosaunee: [[1450, [-76.2, 42.9], "Haudenosaunee Confederacy"], [1794, [-75.5, 41.5], "United States"]],
    czechoslovakia: [[1938.85, [18.2, 48.0], "Taken by Hungary"], [1942.2, [15.5, 49.7], "The Protectorate of Bohemia and Moravia, occupied by Germany"], [1993.05, [19.5, 48.8], "Slovakia"]],
    ukraine: [[1918.34, [31.0, 49.0], "The Ukrainian State, kept in power by Germany and Austria-Hungary"], [1933.3, [34.5, 49.6], "Soviet Ukraine"], [1941.93, [32.5, 49.5], "Ukraine, occupied by Nazi Germany"],
      [2014.72, [34.2, 45.3], "Held by Russia; most countries recognise it as Ukraine's"], [2022.9, [35.4, 46.8], "Held by Russia; most countries recognise it as Ukraine's"], [2024.95, [31.0, 49.0], "Ukraine"]],
    ireland: [[1912.74, [-7.7, 54.95], "Ulster, Ireland's northern province"], [1921.36, [-6.9, 54.6], "Northern Ireland, part of the United Kingdom"], [1949.3, [-8, 53.2], "Ireland"]],
    tanzania: [[1891.64, [35.7, -7.77], "Claimed by Germany, not yet ruled by it"], [1916.78, [32.81, -5.02], "Held by Belgian troops from the Congo"], [1920.04, [39.2, -6.85], "Tanganyika, run by Britain"], [1964.85, [39.3, -6.1], "Tanzania"]],
    cameroon: [[1911.95, [16.05, 1.62], "New Cameroon, French until 1911"], [1961.13, [13.27, 10.27], "The British Cameroons"], [1961.76, [13.27, 10.27], "Nigeria"], [1961.76, [10.16, 5.96], "West Cameroon, one of Cameroon's two states"]],
    somalia: [[1913.65, [48.42, 9.15], "Held by the Dervishes"], [1960.49, [44.06, 9.56], "The State of Somaliland"], [1977.72, [43.5, 7.0], "The Ogaden, held by Somalia"], [1991.4, [44.06, 9.56], "Somaliland: it says it's independent; most countries count it as part of Somalia"]],
    libya: [[1918.92, [13.5, 31.9], "The Tripolitanian Republic"], [1931.72, [21.7, 32.2], "Led by the Senussi"], [1943.1, [13.92, 25.92], "Held by France"], [1951.98, [20.22, 30.76], "Libya"]],
    algeriatunisia: [[1838.5, [0.14, 35.3], "Abdelkader's state"], [1881.9, [10.1, 35.67], "Tunisia, under French rule"], [1943.0, [10.1, 35.67], "Held by Germany and Italy"], [1962.52, [5.52, 22.79], "Algeria"]],
    drcongo: [[1887.2, [26.6, -4.45], "Ruled by Tippu Tip and other traders from Zanzibar"], [1961.05, [27.48, -11.66], "The State of Katanga"], [1964.62, [25.2, 0.45], "Held by the Simba and Kwilu rebels"], [2000.95, [29.1, -1.6], "Held by rebels backed by Rwanda, and Rwanda's army"], [2019.07, [15.45, -4.45], "The Congo"]],
    mongolia: [[1911.995, [91.6, 48.0], "The Qing Empire, which rules China"], [1912.66, [119.7, 49.2], "Barga, which has thrown out China's officials and wants to join Mongolia"], [1915.9, [106.9, 47.9], "Mongolia, self-ruled but officially part of China"], [1932.5, [94.4, 51.7], "Tuva, a republic under Soviet protection"], [1961.85, [121.0, 23.8], "Taiwan (the Republic of China)"]],
    centralasia: [[1918.13, [71.4, 51.15], "The Kazakhs' own government, Alash Orda, amid Russia's civil war"], [1922.62, [64.4, 39.8], "The People's Republic of Bukhara"], [1925.46, [69.6, 40.2], "Uzbekistan, a full Soviet republic"], [1929.95, [69.6, 40.2], "Tajikistan, a full Soviet republic"], [1992.95, [76.9, 43.6], "Kazakhstan"]],
    caucasus: [[1918.34, [44.5, 40.18], "The Transcaucasian federation: Georgians, Armenians and Azerbaijanis in one country"], [1919.5, [43.1, 40.6], "Armenia"], [1994.4, [46.7, 39.88], "Nagorno-Karabakh, part of Azerbaijan, held by its own self-declared Armenian republic"], [2008.65, [41.2, 43.05], "Abkhazia (self-declared, backed by Russia), claimed by Georgia"], [2023.75, [46.7, 39.88], "Azerbaijan"]],
    israelpalestine: [[1922.8, [34.9, 31.2], "Palestine, under Britain's mandate"], [1947.93, [35.26, 32.22], "The Arab state of the UN's plan, never set up"], [1949.6, [35.26, 32.22], "The West Bank, held by Jordan"], [1967.5, [33.8, 29.6], "Sinai, occupied by Israel"], [1978, [35.26, 32.22], "The West Bank, occupied by Israel"], [1982.7, [35.4, 33.4], "Lebanese land held by Israel's army"], [2023.78, [34.33, 31.36], "The Gaza Strip, run by Hamas"], [2024.63, [34.33, 31.36], "The Gaza Strip, at war"], [2024.97, [35.86, 33.0], "Syrian land held by Israel's army"],
      [2025.82, [34.29, 31.25], "The part of the Gaza Strip held by Israel's army"], [2025.82, [34.4, 31.47], "The rest of the Gaza Strip, under Hamas"], [2026.5, [35.4, 33.12], "Lebanese land held by Israel's army"], [2026.99, [35.36, 32.08], "The West Bank, occupied by Israel"]],
    cyprus: [[1878.6, [33.0, 34.95], "Cyprus, run by Britain; the sultan's on paper"], [1960.65, [33.0, 34.95], "The Republic of Cyprus"], [1974.66, [33.7, 35.27], "Northern Cyprus, held by Turkey's army; claimed by Cyprus"], [1983.9, [33.7, 35.27], "The Turkish Republic of Northern Cyprus (recognised only by Turkey); claimed by Cyprus"]],
    france: [[1789.54, [5.0, 44.0], "Lands of other rulers inside France"], [1793.8, [-1.0, 46.9], "The rebel west"], [1812.3, [9.8, 53.4], "France"], [1812.3, [-3.7, 40.4], "Spain, at war with France"], [1871.4, [7.55, 48.5], "Germany"], [1914.95, [4.0, 50.0], "Occupied by Germany"], [1940.6, [4.7, 45.7], "Run by Pétain's government at Vichy"], [1942.92, [5.8, 45.1], "Occupied by Italy"], [1947.8, [6.95, 49.35], "The Saar, under French protection"], [1947.8, [7.65, 44.09], "France"]],
    belgiumluxembourg: [[1830.4, [4.5, 50.8], "The Netherlands"], [1915, [4.9, 50.5], "Held by Germany in the First World War"], [1920.7, [6.15, 50.35], "Eupen and Malmedy, taken from Germany"], [1925.5, [6.15, 50.35], "Belgium"]],
    // the wars (T7): who holds a place behind the front line
    ww1: [[1914.65, [4.5, 50.6], "Held by the Central Powers"], [1914.65, [2.3, 46.5], "The Allies"], [1918.18, [30.5, 50.4], "Held by the Central Powers"]],
    ww2europe: [[1941.75, [30.5, 50.2], "Held by the Axis"], [1944.62, [5.5, 47.0], "Held by the Axis"], [1945.31, [16.5, 52.4], "Held by the Soviet Union"]],
    ww2pacific: [[1937.98, [115.5, 38.0], "Held by Japan"], [1942.37, [121.0, 16.5], "Held by Japan"], [1945.36, [96.0, 21.5], "The Allies"]],
    koreanwar: [[1950.65, [127.0, 36.0], "Held by the North and China"], [1950.9, [126.5, 39.0], "Held by the South and the UN"], [1953.57, [127.5, 36.5], "South Korea and the United Nations"]],
    uscivilwar: [[1861.28, [-84.0, 33.0], "The Confederacy"], [1863.91, [-87.0, 35.6], "Held by the Union"], [1865.5, [-84.0, 33.0], "Held by the Union"]],
    russiancivilwar: [[1918.6, [37.6, 55.0], "The Reds (the Bolsheviks)"], [1919.79, [37.5, 48.5], "The Whites"], [1922.95, [60.0, 57.0], "The Reds (the Bolsheviks)"]],
    spanishcivilwar: [[1936.56, [-1.5, 39.2], "The Republic"], [1938.3, [-5.0, 41.6], "The Nationalists"], [1939.3, [-1.5, 39.2], "The Nationalists"]],
    chinesecivilwar: [[1935.8, [112.0, 31.0], "The Nationalists"], [1941.0, [116.0, 38.0], "Held by Japan"], [1949.07, [115.0, 36.0], "The Communists"], [1950.45, [121.0, 23.8], "The Nationalists"]],
    vietnamwar: [[1954.6, [105.0, 20.6], "North Vietnam and the Viet Cong"], [1972.4, [106.9, 16.75], "Held by the North and the Viet Cong"], [1975.95, [108.3, 13.0], "North Vietnam and the Viet Cong"]],
    iraniraqwar: [[1980.85, [48.1, 31.3], "Held by Iraq"], [1984.2, [52.0, 32.5], "Iran"], [1987.08, [48.45, 29.95], "Held by Iran"]],
    falklandswar: [[1982.32, [-60.3, -51.7], "Held by Argentina"], [1982.6, [-60.3, -51.7], "United Kingdom"]],
    sovietafghanwar: [[1981.5, [66.0, 38.5], "The Soviet Union"], [1984.5, [67.0, 33.8], "The mujahideen"], [1992.35, [66.0, 33.0], "The mujahideen"]],
    gulfwar: [[1990.9, [47.7, 29.3], "Held by Iraq"], [1991.85, [47.7, 29.3], "Kuwait, Saudi Arabia and the coalition"], [1991.22, [46.3, 31.0], "Risen against Saddam Hussein"]],
    yugoslavwars: [[1992.9, [17.0, 44.7], "Held by Serb forces"], [1995.95, [16.0, 44.1], "Croatia and Bosnian Croat forces"], [1999.6, [20.9, 42.6], "Kosovo, run by the United Nations"]],
    americanrevolution: [[1776.72, [-73.2, 40.85], "Held by the British"], [1779.68, [-76.7, 42.6], "Native nations"], [1783.7, [-85.0, 40.5], "Given to the United States by Britain; home of Native nations"], [1783.7, [-79.0, 36.0], "The Thirteen Colonies, then the United States"]],
    taipingrebellion: [[1853.85, [118.5, 31.9], "Taiping Heavenly Kingdom"], [1861.95, [120.2, 30.9], "Taiping Heavenly Kingdom"], [1864.9, [118.5, 31.9], "Qing Empire"]],
    paraguayanwar: [[1865.0, [-57.0, -20.5], "Held by Paraguay"], [1866.4, [-55.5, -25.5], "Paraguay"], [1869.62, [-57.6, -26.5], "Held by the Alliance"]],
    zuluwar: [[1879.058, [31.6, -28.0], "The Zulu Kingdom"], [1879.8, [31.6, -28.0], "Zululand, split among 13 chiefs"]],
    boerwar: [[1899.9, [24.4, -28.0], "Held by the Boers"], [1900.45, [26.5, -29.0], "Held by the British"], [1899.78, [29.0, -26.5], "The Boer republics"]],
    russojapanesewar: [[1904.7, [124.0, 40.8], "Held by Japan"], [1905.02, [126.0, 45.0], "Held by Russia"], [1905.7, [142.5, 48.5], "Empire of Japan"]],
    italianunificationwars: [[1859.1, [9.6, 45.4], "Austrian Empire"], [1860.76, [13.8, 37.5], "Held by Sardinia and Garibaldi"], [1861.25, [12.6, 42.1], "Papal States"], [1866.8, [11.9, 45.6], "Kingdom of Sardinia, then Italy"]],
    aztecwar: [[1519.32, [-99.8, 18.3], "Aztec Empire (the Triple Alliance)"], [1521.62, [-99.8, 18.3], "Spain and the peoples on its side"]],
    incawar: [[1531.9, [-68.0, -19.0], "Huáscar's half, in the Incas' civil war"], [1533.6, [-71.0, -15.0], "Inca Empire (Tawantinsuyu)"], [1572.73, [-71.0, -15.0], "Spain and the peoples on its side"]],
    imjinwar: [[1592.45, [128.0, 36.5], "Held by Japan"], [1593.12, [126.3, 39.6], "Korea (Joseon)"], [1599.5, [128.0, 36.5], "Korea (Joseon)"]],
    thirtyyearswar: [[1618.42, [14.8, 49.6], "Held by the Emperor's enemies"], [1628.55, [9.0, 56.3], "Held by the Emperor and his allies"], [1632.88, [11.8, 53.8], "Held by the Emperor's enemies"], [1618.42, [3.0, 47.0], "Denmark, Sweden and France, while they aren't in it"]],
    englishcivilwar: [[1641.85, [-8.5, 53.0], "The Irish Confederates"], [1643.72, [-3.8, 52.4], "King Charles I, and the Royalists"], [1645.46, [-1.6, 54.6], "Parliament"], [1660.5, [-1.6, 52.6], "King Charles I, and the Royalists"]],
    latinamericanwars: [[1810.75, [-64.0, -32.0], "Independent, or risen against Spain or Portugal"], [1816.52, [-66.0, 8.0], "Spanish Empire"], [1821.49, [-45.0, -12.0], "Portuguese Empire"], [1826.1, [-74.0, -13.0], "Independent, or risen against Spain or Portugal"]],
    opiumwars: [[1840.6, [112.0, 33.0], "Qing Empire (China)"], [1858.5, [128.0, 51.5], "Russian Empire"], [1860.79, [116.75, 39.6], "Held by Britain, or Britain and France"]],
    germanunificationwars: [[1864.3, [9.3, 54.4], "Held by Prussia and its allies"], [1866.5, [11.7, 48.8], "Other German states"], [1870.95, [4.0, 48.9], "Held by Prussia and its allies"], [1871.9, [11.7, 48.8], "Prussia and its German allies, then Germany"]],
    sevenyearswar: [[1754.5, [-85.0, 40.0], "Native nations"], [1757.94, [13.4, 51.0], "Held by Britain, Prussia and their allies"], [1759.62, [21.0, 54.6], "Held by France, Austria, Russia and their allies"], [1762.4, [33.0, 57.5], "Russia, once it has made peace"]],
    persianwars: [[-498.4, [27.2, 38.6], "Greek cities at war with Persia"], [-479.3, [22.2, 39.5], "Held by Persia"], [-479.3, [22.3, 37.3], "Greek cities at war with Persia"], [-448.5, [22.3, 37.3], "Others, who stay out of it or join Persia"]],
    peloponnesianwar: [[-430.6, [22.3, 37.2], "Sparta and its allies"], [-430.6, [24.05, 37.9], "Athens and its empire"], [-403.6, [24.05, 37.9], "Sparta and its allies"]],
    punicwars: [[-263.6, [9.6, 36.0], "Carthage"], [-217.6, [-3.5, 39.5], "Carthage"], [-215.4, [16.0, 40.5], "Held by Carthage"], [-145.7, [9.6, 36.0], "Rome and its allies"]],
    qinwars: [[-259.4, [113.4, 38.0], "Zhao"], [-226.4, [113.4, 37.0], "Qin"], [-224.5, [114.6, 31.6], "Chu"], [-220.6, [118.0, 36.2], "Qin"]],
    gallicwars: [[-57.4, [0.5, 47.5], "The peoples of Gaul"], [-54.6, [0.5, 47.5], "Held by Caesar's army"], [-51.6, [1.5, 45.8], "The peoples of Gaul"], [-49.5, [1.5, 45.8], "Rome"]],
    threekingdoms: [[184.3, [113.0, 28.0], "The Han Empire"], [200.8, [115.5, 38.0], "Yuan Shao"], [234.7, [103.5, 29.5], "Liu Bei, then Shu"], [280.95, [116.0, 28.0], "Cao Cao, then Wei, then Jin"]],
    hundredyearswar: [[1360.8, [0.6, 45.5], "The King of England"], [1380.0, [0.6, 45.5], "The King of France"], [1429.35, [0.2, 49.0], "The King of England"], [1453.95, [0.2, 49.0], "The King of France"]],
    warsoftheroses: [[1455.39, [-1.8, 52.4], "House of Lancaster, then Tudor"], [1461.24, [-1.8, 52.4], "House of York"], [1485.64, [-0.6, 52.9], "House of Lancaster, then Tudor"]],
  };
  // the wars' front lines (T7): in the file at some moment, with an entry in the key then, and none where there is none; and the war itself is in the app's list
  const wars = items.filter(i => i.war);
  if (wars.length) {
    const known = new Set((await (await fetch("data/wars.json")).json()).map(w => w.id));
    T.check("wars: each war story's war is one of the app's", wars.every(i => known.has(i.war)), wars.filter(i => !known.has(i.war)).map(i => i.id).join(", "));
    for (const it of wars) {
      await TL.story.start(it.id, { play: false });
      const S = TL.story, D = S.data, bad = [], on = D.stops.filter(s => (D.fronts || []).some(([a, b]) => a <= s.y && s.y < b)).length;
      for (let i = 0; i < D.stops.length; i++) {
        const y = D.stops[i].y, want = (D.fronts || []).some(([a, b]) => a <= y && y < b);
        S.go(i, "jump"); await T.until(() => S.shown === i, 5000);
        if ($("stLegend").textContent.includes("Front line") !== want) bad.push(y);
      }
      T.check(`${it.id}: the key names the front line where there is one (${on} of ${D.stops.length} moments)`, !bad.length, bad.join(", "));
      // …and each line is where two sides' colours meet, point for point (in steps of 0.02 degrees; the Pacific war also has the limit of Japan's reach, at sea)
      const keyAt = (held, y) => { const h = held.find(([a, b]) => a <= y && (b === null || y < b)); return h && h[2]; }, G = 50, off = [];
      const cells = D.pieces.map(({ f }) => {
        const C = new Set(), g = f.geometry;
        for (const r of (g.type === "Polygon" ? [g.coordinates] : g.coordinates).flat()) for (let k = 1; k < r.length; k++) {
          const [ax, ay] = r[k - 1], [bx, by] = r[k], n = Math.max(1, Math.ceil(Math.hypot(bx - ax, by - ay) * G));
          for (let j = 0; j <= n; j++) C.add(Math.round((ax + (bx - ax) * j / n) * G) * 1e5 + Math.round((ay + (by - ay) * j / n) * G));
        }
        return [f.properties.held, C];
      });
      let count = 0;
      for (const { y } of D.stops) {
        const now = cells.map(([held, C]) => [keyAt(held, y), C]).filter(([k]) => k);
        for (const [a, b, q] of D.fronts || []) if (a <= y && y < b) {
          let x = 0, v = 0, out = 0, n = 0;
          for (let i = 0; i < q.length; i += 2) {
            x += q[i]; v += q[i + 1]; n++;
            const X = Math.round(x / 100 * G), Y = Math.round(v / 100 * G), near = new Set();
            for (const [k, C] of now) if (!near.has(k)) for (let dx = -1; dx < 2; dx++) for (let dy = -1; dy < 2; dy++) if (C.has((X + dx) * 1e5 + Y + dy)) near.add(k);
            if (near.size < 2) out++;
          }
          count += n;
          if (out && !(it.id === "ww2pacific" && out > 0.9 * n)) off.push(`${y} by ${x / 100},${v / 100}: ${out} of ${n}`);
        }
      }
      if (count) T.check(`${it.id}: the front lines run where two sides' colours meet (${count} points)`, !off.length, off.slice(0, 4).join("; "));
      S.stop(); await T.W(200);
    }
  }
  for (const id of Object.keys(WORLD).filter(k => items.some(i => i.id === k))) {
    await TL.story.start(id, { play: false });
    for (const [y, ll, n] of WORLD[id]) {
      TL.story.go(TL.story.data.stops.findIndex(s => s.y === y), "jump");
      await T.until(() => GG.TimeMachine.year === Math.floor(y), 5000); await T.W(300);
      main.lookAt(ll[0], ll[1], 20, false); await T.W(400);
      const p = T.screenOf(ll); T.tap(p[0], p[1]); await T.W(500);
      T.eq(`${id}, ${y}: ${ll}`, T.card(), n); $("lcClose").click(); await T.W(150);
    }
    TL.story.stop(); await T.W(200);
  }
  // the ships' routes: as far as they've come at a moment, drawn, sailed when it's stepped to, and named in the key
  if (items.some(i => i.id === "exploration")) {
    await TL.story.start("exploration", { play: false });
    T.eq("a story of routes only: the line under its name says what to press", $("score").textContent, "Press Play, or use the arrows.");
    const S = TL.story, at = y => S.data.stops.findIndex(s => s.y === y), key = () => [...$("stLegend").querySelectorAll(".stchip")].map(e => e.textContent).join("|");
    S.go(at(1407), "jump"); await T.until(() => GG.TimeMachine.year === 1407, 5000); await T.W(300);
    T.check("routes: Zheng He's first voyage is done in 1407, and Columbus hasn't left", S.sailed("zheng1") === 1 && S.sailed("columbus") === 0);
    T.eq("routes: …only its name is in the key", key(), "Zheng He, 1405–1433");
    S.go(at(1521.32), "jump"); await T.until(() => GG.TimeMachine.year === 1521, 5000); await T.W(300);
    T.eq("routes: with many voyages past, the key has the one under way", key(), "Magellan and Elcano, 1519–1522");
    const orange = () => { const c = document.createElement("canvas"); c.width = main.canvas.width; c.height = main.canvas.height; const x = c.getContext("2d"); x.drawImage(main.canvas, 0, 0); const d = x.getImageData(0, 0, c.width, c.height).data; let n = 0; for (let i = 0; i < d.length; i += 4) if (d[i] > 190 && d[i + 1] > 90 && d[i + 1] < 150 && d[i + 2] < 90) n++; return n; };
    if (main.canvas) { const n = orange(); T.check("routes: …and its line is on the map", n > 200, n); }
    S.go(at(1522.7), "step");
    if (matchMedia("(prefers-reduced-motion: reduce)").matches) T.info("routes: no movement (reduced motion)");
    else {
      // (the moment the map changes, the ship is still where it was: its whole route used to flash up first)
      T.check("routes: stepping on, the ship waits while the map changes", await T.until(() => S.shown === at(1522.7), 6000, 20) && S.sailing);
      T.check("routes: …then sails", await T.until(() => S.sailing, 6000));
    }
    T.check("routes: …and arrives", (await T.until(() => !S.sailing && S.shown === at(1522.7), 9000)) && S.sailed("elcano") === 1);
    S.stop(); await T.W(200);
  }
  // one thing at a time (the user, 2026-12-28: two things happened in one step, and one of them was off the screen): at each moment its
  // markers, and the way each ship or army has come since the moment before, are on the part of the map that shows (a front line can go on beyond it)
  for (const id of ["vikings", "spanishempire", "independencedays", "frenchempire", "swedishempire", "decolonisation", "womensvote", "britishempire", "christianitybuddhism", "europeanunion",
    "yugoslavia", "austriahungary", "portugueseempire", "crusades", "westernrome", "morocco", "tanzania", "ussr", "slavetrade", "partitionofindia", "americas", "bantu", "belgiumluxembourg", "caucasus", "centralasia", "cyprus", "czechoslovakia",
    "drcongo", "france", "iberia", "israelpalestine", "libya", "mongolia", "napoleon", "polynesia", "silkroads", "somalia", "ukraine", ...wars.map(i => i.id)]) {
    if (!items.some(i => i.id === id)) continue;
    await TL.story.start(id, { play: false });
    const S = TL.story, D = S.data, was = {}, out = [], odd = [], seen = new Set();
    for (let i = 0; i < D.stops.length; i++) {
      const s = D.stops[i];
      S.go(i, "jump"); await T.until(() => S.shown === i && GG.TimeMachine.year === yr(s), 5000); await T.W(60);
      const foot = $("stBar").getBoundingClientRect().top - main.canvas.getBoundingClientRect().top;
      const on = ll => { const p = T.screenOf(ll); return !!p && (main.mode === "flat" || main.visible(ll)) && p[0] >= 0 && p[0] <= main.w && p[1] >= 0 && p[1] <= foot; };
      (s.m || []).forEach(m => { if (!on([m[1], m[2]])) out.push(`${s.y}: ${m[3] || m[0]}`); });
      D.routes.forEach(r => {
        const a = was[r.k] || 0, b = (was[r.k] = S.sailed(r.k)), way = r.pts.filter((p, n) => r.l[n] > a - 1e-6 && r.l[n] <= b + 1e-6);
        if (b > a && r.kind !== "line" && way.filter(on).length < 0.9 * way.length) out.push(`${s.y}: the way of "${r.k}"`);
        // (every arrow, by the user's rules: there in each moment it moves in; after that only while it's still going, till its "to")
        if (r.kind === "arrow" && !r.slim) odd.push(`"${r.k}" isn't one of the slim arrows`);
        if (!r.slim && r.to === undefined) return; // (a ship with no end stays: the Age of Exploration's voyages build up)
        const y0 = i ? D.stops[i - 1].y : -1e9, moves = r.at.some(([y, x]) => x > 0 && y > y0 && y <= s.y), begun = r.at.some(([y, x]) => x > 0 && y <= s.y);
        if (b > 0) seen.add(r.k);
        if (b > 0 !== (s.sum || moves || begun && s.y < r.to)) odd.push(`${s.y}: "${r.k}" ${b > 0 ? "is still there" : "isn't there"}`);
      });
    }
    T.check(`${id}: everything a step shows is on the screen`, !out.length, out.join("; "));
    const slim = D.routes.filter(r => r.slim || r.to !== undefined); slim.forEach(r => { if (!seen.has(r.k)) odd.push(`"${r.k}" is never seen`); });
    if (slim.length || odd.length) T.check(`${id}: its ${slim.length} arrows and voyages come, and go when they've stopped`, !odd.length, odd.join("; "));
    S.stop(); await T.W(200);
  }
  // the arrows (the user's rules, 2026-12-28): new in a moment, bright; still going but not new, faded, with its point; stopped, gone. A moment that sums
  // a story up has them all
  for (const [id, k, fresh, going, gone] of [["partitionofindia", "h1", 1947.76, 1947.8, 1948.1], ["slavetrade", "angola_carib", 1600, 1720, 1888.4]]) {
    if (!items.some(i => i.id === id)) continue;
    await TL.story.start(id, { play: false });
    const S = TL.story, r = S.data.routes.find(q => q.k === k), col = [1, 3, 5].map(n => parseInt(r.col.slice(n, n + 2), 16));
    const at = async y => { const i = S.data.stops.findIndex(s => s.y === y); S.go(i, "jump"); await T.until(() => S.shown === i && GG.TimeMachine.year === Math.floor(y), 5000); await T.W(400); };
    // how far from the arrow's colour the map is: in the point, 5 px back from the tip; beside the line, 7.5 px back from the tip, where only its point is wide enough to reach; and just past the tip
    const off = (back, side) => {
      const n = r.pts.length, e = T.screenOf(r.pts[n - 1]), q = T.screenOf(r.pts[n - 3]), d = Math.hypot(e[0] - q[0], e[1] - q[1]), u = [(e[0] - q[0]) / d, (e[1] - q[1]) / d], f = main.canvas.width / main.w;
      const c = document.createElement("canvas"), x = c.getContext("2d"); c.width = c.height = 1;
      x.drawImage(main.canvas, -Math.round((e[0] - u[0] * back - u[1] * side) * f), -Math.round((e[1] - u[1] * back + u[0] * side) * f));
      return Math.hypot(...[...x.getImageData(0, 0, 1, 1).data].slice(0, 3).map((v, i) => v - col[i]));
    };
    await at(fresh); const a = off(5, 0), a2 = off(-8, 0);
    T.check(`${id}: "${k}" is bright when it's new (${fresh})`, a < 12 && a2 > 30, `${a.toFixed()}, the map ${a2.toFixed()}`);
    await at(going); const b = off(5, 0), b1 = Math.min(off(7.5, 1.7), off(7.5, -1.7)), b2 = off(-8, 0);
    T.check(`${id}: …faded, still with its point, when it's going on (${going})`, b > 12 && b < b2 * 0.8 && b1 < b2 * 0.8, `${b.toFixed()}, beside the line ${b1.toFixed()}, the map ${b2.toFixed()}`);
    await at(gone); T.eq(`${id}: …and gone when it has stopped (${gone})`, S.sailed(k), 0);
    const sum = S.data.stops.find(s => s.sum);
    if (sum) { await at(sum.y); T.check(`${id}: ${sum.y} sums it up, with every route`, S.data.routes.every(q => S.sailed(q.k) === 1)); }
    S.stop(); await T.W(200);
  }
  // China's story: some of its lands' holders, tapped at their moments (the card names the holder)
  if (items.some(i => i.id === "china")) {
    await TL.story.start("china", { play: false });
    const tapAt = async (y, ll) => {
      // (a jump: the year at once, without the slider's roll, which the loop above has tested at every moment)
      TL.story.go(TL.story.data.stops.findIndex(s => s.y === y), "jump");
      await T.until(() => GG.TimeMachine.year === Math.floor(y), 5000); await T.W(300);
      main.lookAt(ll[0], ll[1], 20, false); await T.W(400);
      const p = T.screenOf(ll); T.tap(p[0], p[1]); await T.W(500);
      const c = T.card(); $("lcClose").click(); await T.W(150);
      return c;
    };
    T.eq("China's story, 1759: Lhasa", await tapAt(1759.5, [91.1, 29.7]), "Tibet under the Qing");
    T.eq("China's story, 1937: Taiwan", await tapAt(1937.95, [121.0, 23.8]), "Japan's colonies");
    T.eq("China's story, 1949: Chongqing", await tapAt(1949.75, [106.5, 29.6]), "Republic of China");
    T.eq("China's story, 1999: Taiwan", await tapAt(1999, [121.0, 23.8]), "Taiwan (the Republic of China)");
    TL.story.stop(); await T.W(200);
  }
  // South Africa's story: the Boer republics, the British Transvaal, the Nieuwe Republiek and South West Africa
  if (items.some(i => i.id === "southafrica")) {
    await TL.story.start("southafrica", { play: false });
    const tapAt = async (y, ll) => {
      TL.story.go(TL.story.data.stops.findIndex(s => s.y === y), "jump");
      await T.until(() => GG.TimeMachine.year === Math.floor(y), 5000); await T.W(300);
      main.lookAt(ll[0], ll[1], 20, false); await T.W(400);
      const p = T.screenOf(ll); T.tap(p[0], p[1]); await T.W(500);
      const c = T.card(); $("lcClose").click(); await T.W(150);
      return c;
    };
    T.eq("South Africa's story, 1854: Bloemfontein", await tapAt(1854.2, [26.2, -29.0]), "Orange Free State");
    T.eq("South Africa's story, 1879: Pretoria", await tapAt(1879.7, [28.2, -25.7]), "British colonies");
    T.eq("South Africa's story, 1884: Vryheid", await tapAt(1884.62, [30.8, -27.75]), "Nieuwe Republiek");
    T.eq("South Africa's story, 1960: Windhoek", await tapAt(1960.22, [17.1, -22.6]), "South West Africa, ruled by South Africa");
    TL.story.stop(); await T.W(200);
  }
  if (items.some(i => i.id === "pakistan")) {
    await TL.story.start("pakistan", { play: false });
    const tapAt = async (y, ll) => {
      TL.story.go(TL.story.data.stops.findIndex(s => s.y === y), "jump");
      await T.until(() => GG.TimeMachine.year === Math.floor(y), 5000); await T.W(300);
      main.lookAt(ll[0], ll[1], 20, false); await T.W(400);
      const p = T.screenOf(ll); T.tap(p[0], p[1]); await T.W(500);
      const c = T.card(); $("lcClose").click(); await T.W(150);
      return c;
    };
    T.eq("Pakistan's story, 1947: Lahore", await tapAt(1947.62, [74.0, 31.0]), "Pakistan");
    T.eq("Pakistan's story, 1949: Azad Kashmir", await tapAt(1949.0, [73.8, 33.6]), "Pakistani-administered Kashmir");
    T.eq("Pakistan's story, 1949: Srinagar", await tapAt(1949.0, [74.8, 34.1]), "Indian-administered Kashmir");
    T.eq("Pakistan's story, 1956: Bahawalpur, One Unit", await tapAt(1956.22, [71.7, 29.4]), "West Pakistan (One Unit)");
    T.eq("Pakistan's story, 1956: Gwadar", await tapAt(1956.22, [62.4, 25.25]), "Muscat and Oman");
    T.eq("Pakistan's story, 1971: Dhaka", await tapAt(1971.23, [90.4, 23.8]), "East Pakistan, at war");
    T.eq("Pakistan's story, 1984: Siachen", await tapAt(1984.28, [77.05, 35.45]), "Siachen Glacier, held mostly by India");
    T.eq("Pakistan's story, 2015: Waziristan", await tapAt(2015.58, [70.0, 32.6]), "Tribal areas (FATA)");
    T.eq("Pakistan's story, 2018: Waziristan", await tapAt(2018.0, [70.0, 32.6]), "Pakistan");
    TL.story.stop(); await T.W(200);
  }
  // Yugoslavia's story: 1918, Rapallo, the Axis partition (by Cliopatria, with the hand-drawn Province of Ljubljana, Split and
  // the island rule), the Trieste zones, the wars, UN-run Kosovo and the successor states
  if (items.some(i => i.id === "yugoslavia")) {
    await TL.story.start("yugoslavia", { play: false });
    const tapAt = async (y, ll) => {
      TL.story.go(TL.story.data.stops.findIndex(s => s.y === y), "jump");
      await T.until(() => GG.TimeMachine.year === Math.floor(y), 5000); await T.W(300);
      main.lookAt(ll[0], ll[1], 20, false); await T.W(400);
      const p = T.screenOf(ll); T.tap(p[0], p[1]); await T.W(500);
      const c = T.card(); $("lcClose").click(); await T.W(150);
      return c;
    };
    T.eq("Yugoslavia's story, 1918: Kragujevac", await tapAt(1918.0, [20.9, 44.0]), "Kingdom of Serbia");
    T.eq("Yugoslavia's story, 1918: Zagreb", await tapAt(1918.0, [16.0, 45.8]), "Austria-Hungary");
    T.eq("Yugoslavia's story, 1920: Istria", await tapAt(1920.87, [13.9, 45.2]), "Kingdom of Italy");
    T.eq("Yugoslavia's story, 1941: Ljubljana", await tapAt(1941.29, [14.51, 46.05]), "Kingdom of Italy");
    T.eq("Yugoslavia's story, 1941: Maribor", await tapAt(1941.29, [15.65, 46.55]), "Nazi Germany");
    T.eq("Yugoslavia's story, 1941: Sarajevo", await tapAt(1941.29, [18.4, 43.85]), "Independent State of Croatia (NDH)");
    T.eq("Yugoslavia's story, 1941: Kragujevac", await tapAt(1941.29, [20.9, 44.0]), "Occupied by Germany");
    T.eq("Yugoslavia's story, 1941: Skopje", await tapAt(1941.29, [21.43, 42.0]), "Kingdom of Bulgaria");
    T.eq("Yugoslavia's story, 1941: Split", await tapAt(1941.29, [16.47, 43.53]), "Kingdom of Italy");
    T.eq("Yugoslavia's story, 1941: Korčula", await tapAt(1941.29, [16.95, 42.95]), "Kingdom of Italy");
    T.eq("Yugoslavia's story, 1941: Brač", await tapAt(1941.29, [16.65, 43.32]), "Independent State of Croatia (NDH)");
    T.eq("Yugoslavia's story, 1941: Herceg Novi", await tapAt(1941.29, [18.54, 42.46]), "Kingdom of Italy");
    T.eq("Yugoslavia's story, 1941: Cetinje", await tapAt(1941.29, [18.92, 42.39]), "Occupied by Italy");
    T.eq("Yugoslavia's story, 1943: Ljubljana", await tapAt(1943.91, [14.51, 46.05]), "Occupied by Germany");
    T.eq("Yugoslavia's story, 1944: Belgrade", await tapAt(1944.99, [20.46, 44.82]), "Democratic Federal Yugoslavia");
    T.eq("Yugoslavia's story, 1947: Koper", await tapAt(1947.71, [13.75, 45.53]), "Free Territory of Trieste, Zone B (Yugoslav)");
    T.eq("Yugoslavia's story, 1995: Sarajevo", await tapAt(1995.53, [18.4, 43.85]), "Bosnia and Herzegovina, at war");
    T.eq("Yugoslavia's story, 1995: Belgrade", await tapAt(1995.53, [20.46, 44.82]), "Federal Republic of Yugoslavia");
    T.eq("Yugoslavia's story, 1999: Pristina", await tapAt(1999.44, [21.17, 42.66]), "Kosovo, under UN administration");
    T.eq("Yugoslavia's story, 2003: Podgorica", await tapAt(2003.09, [19.26, 42.44]), "Serbia and Montenegro");
    T.eq("Yugoslavia's story, 2008: Pristina", await tapAt(2008.13, [21.17, 42.66]), "Kosovo");
    T.eq("Yugoslavia's story, 2019: Skopje", await tapAt(2019.0, [21.43, 42.0]), "North Macedonia");
    TL.story.stop(); await T.W(200);
  }
  // the Soviet Union's story: the republics and their neighbours of 1922, 1939–1940, the war's four moments (Cliopatria,
  // with hand-drawn fronts, Leningrad, Sevastopol and Petrozavodsk), the Kurils, and the declarations of 1990–1991
  if (items.some(i => i.id === "ussr")) {
    await TL.story.start("ussr", { play: false });
    const tapAt = async (y, ll) => {
      TL.story.go(TL.story.data.stops.findIndex(s => s.y === y), "jump");
      await T.until(() => GG.TimeMachine.year === Math.floor(y), 5000); await T.W(300);
      main.lookAt(ll[0], ll[1], 20, false); await T.W(400);
      const p = T.screenOf(ll); T.tap(p[0], p[1]); await T.W(500);
      const c = T.card(); $("lcClose").click(); await T.W(150);
      return c;
    };
    T.eq("The Soviet Union's story, 1922: Moscow", await tapAt(1922.99, [37.62, 55.75]), "Soviet Union");
    T.eq("The Soviet Union's story, 1922: Bukhara", await tapAt(1922.99, [64.42, 39.77]), "Bukharan People's Soviet Republic");
    T.eq("The Soviet Union's story, 1922: Khiva", await tapAt(1922.99, [60.36, 41.38]), "Khorezm People's Soviet Republic");
    T.eq("The Soviet Union's story, 1922: Kyzyl", await tapAt(1922.99, [94.45, 51.72]), "Tuvan People's Republic");
    T.eq("The Soviet Union's story, 1922: Tartu", await tapAt(1922.99, [26.72, 58.38]), "Estonia");
    T.eq("The Soviet Union's story, 1939: Lviv", await tapAt(1939.88, [24.03, 49.84]), "Soviet Union");
    T.eq("The Soviet Union's story, 1939: Vilnius", await tapAt(1939.88, [25.28, 54.69]), "Lithuania");
    T.eq("The Soviet Union's story, 1940: Vyborg", await tapAt(1940.27, [28.73, 60.71]), "Soviet Union");
    T.eq("The Soviet Union's story, 1941: Leningrad", await tapAt(1941.92, [30.32, 59.94]), "Soviet Union");
    T.eq("The Soviet Union's story, 1941: Kyiv", await tapAt(1941.92, [30.52, 50.45]), "Occupied by Germany");
    T.eq("The Soviet Union's story, 1941: Petrozavodsk", await tapAt(1941.92, [34.35, 61.79]), "Held by Finland");
    T.eq("The Soviet Union's story, 1941: Odesa", await tapAt(1941.92, [30.5, 46.6]), "Held by Romania");
    T.eq("The Soviet Union's story, 1941: Sevastopol", await tapAt(1941.92, [33.6, 44.6]), "Soviet Union");
    T.eq("The Soviet Union's story, 1942: Rostov", await tapAt(1942.88, [39.7, 47.23]), "Occupied by Germany");
    T.eq("The Soviet Union's story, 1943: Kyiv", await tapAt(1943.85, [30.52, 50.45]), "Soviet Union");
    T.eq("The Soviet Union's story, 1943: Minsk", await tapAt(1943.85, [27.56, 53.9]), "Occupied by Germany");
    T.eq("The Soviet Union's story, 1944: Riga", await tapAt(1944.8, [24.25, 56.9]), "Soviet Union");
    T.eq("The Soviet Union's story, 1944: Courland", await tapAt(1944.8, [21.97, 56.97]), "Occupied by Germany");
    T.eq("The Soviet Union's story, 1945: Iturup", await tapAt(1945.67, [147.86, 45.1]), "Southern Kurils, held by the Soviet Union");
    T.eq("The Soviet Union's story, 1990: Vilnius", await tapAt(1990.36, [25.28, 54.69]), "Independence declared");
    T.eq("The Soviet Union's story, 1991: South Ossetia", await tapAt(1991.28, [44.13, 42.4]), "Fought over");
    T.eq("The Soviet Union's story, 1991: Riga, September", await tapAt(1991.69, [24.25, 56.9]), "Latvia");
    T.eq("The Soviet Union's story, 1991: Kyiv, December", await tapAt(1991.99, [30.52, 50.45]), "Ukraine");
    T.eq("The Soviet Union's story, 1991: Almaty", await tapAt(1991.99, [76.95, 43.24]), "Kazakhstan");
    T.eq("The Soviet Union's story, 1991: Transnistria", await tapAt(1991.99, [29.27, 47.27]), "Fought over");
    T.eq("The Soviet Union's story, 1991: Iturup", await tapAt(1991.99, [147.86, 45.1]), "Southern Kurils, held by Russia");
    TL.story.stop(); await T.W(200);
  }
  // Korea's story: the empire, Japanese rule, the two zones at the 38th parallel, the two states, and the war's fronts
  // (hand-drawn: the Pusan Perimeter, the UN's furthest advance, Line D; then the armistice line)
  if (items.some(i => i.id === "korea")) {
    await TL.story.start("korea", { play: false });
    const tapAt = async (y, ll) => {
      TL.story.go(TL.story.data.stops.findIndex(s => s.y === y), "jump");
      await T.until(() => GG.TimeMachine.year === Math.floor(y), 5000); await T.W(300);
      main.lookAt(ll[0], ll[1], 20, false); await T.W(400);
      const p = T.screenOf(ll); T.tap(p[0], p[1]); await T.W(500);
      const c = T.card(); $("lcClose").click(); await T.W(150);
      return c;
    };
    const SEOUL = [126.98, 37.57], PYONGYANG = [125.75, 39.03], SOUTH = "Held by South Korea and the UN forces", NORTH = "Held by North Korea and China's forces";
    T.eq("Korea's story, 1910: Seoul", await tapAt(1910, SEOUL), "The Korean Empire");
    T.eq("Korea's story, 1919: Pyongyang", await tapAt(1919.17, PYONGYANG), "Korea under Japanese rule (Chōsen)");
    T.eq("Korea's story, 1945: Pyongyang", await tapAt(1945.62, PYONGYANG), "The Soviet zone (north of the 38th parallel)");
    T.eq("Korea's story, 1945: Seoul", await tapAt(1945.62, SEOUL), "The US zone (south of the 38th parallel)");
    T.eq("Korea's story, 1948: Seoul", await tapAt(1948.69, SEOUL), "South Korea (the Republic of Korea)");
    T.eq("Korea's story, 1950: Taegu, in the Pusan Perimeter", await tapAt(1950.6, [128.6, 35.87]), SOUTH);
    T.eq("Korea's story, 1950: Seoul, taken", await tapAt(1950.6, SEOUL), NORTH);
    T.eq("Korea's story, 1950: Pyongyang, taken by the UN", await tapAt(1950.89, PYONGYANG), SOUTH);
    T.eq("Korea's story, 1950: Kanggye, still the North's", await tapAt(1950.89, [126.6, 40.97]), NORTH);
    T.eq("Korea's story, 1951: Seoul, taken again", await tapAt(1951.02, SEOUL), NORTH);
    T.eq("Korea's story, 1951: Daejeon", await tapAt(1951.02, [127.38, 36.35]), SOUTH);
    T.eq("Korea's story, 1951: Kaesong", await tapAt(1951.52, [126.55, 37.97]), NORTH);
    T.eq("Korea's story, 1953: Seoul", await tapAt(1953.0, SEOUL), "South Korea (the Republic of Korea)");
    T.eq("Korea's story, 1953: Pyongyang", await tapAt(1953.0, PYONGYANG), "North Korea (the Democratic People's Republic of Korea)");
    TL.story.stop(); await T.W(200);
  }
  // Vietnam's story: Đại Nam taken province by province, the protectorates and French Indochina, Japan's control, the
  // Democratic Republic north of the 16th parallel (1945), the war, the 17th parallel (1954) and reunification (1976)
  if (items.some(i => i.id === "vietnam")) {
    await TL.story.start("vietnam", { play: false });
    const tapAt = async (y, ll) => {
      TL.story.go(TL.story.data.stops.findIndex(s => s.y === y), "jump");
      await T.until(() => GG.TimeMachine.year === Math.floor(y), 5000); await T.W(300);
      main.lookAt(ll[0], ll[1], 20, false); await T.W(400);
      const p = T.screenOf(ll); T.tap(p[0], p[1]); await T.W(500);
      const c = T.card(); $("lcClose").click(); await T.W(150);
      return c;
    };
    const HANOI = [105.85, 21.03], SAIGON = [106.7, 10.78], HUE = [107.5, 16.4], CANTHO = [105.78, 10.03], DAINAM = "Đại Nam (the Nguyễn dynasty's Vietnam)";
    T.eq("Vietnam's story, 1858: Saigon", await tapAt(1858, SAIGON), DAINAM);
    T.eq("Vietnam's story, 1862: Saigon, ceded", await tapAt(1862.43, SAIGON), "French Cochinchina");
    T.eq("Vietnam's story, 1862: Cần Thơ, not yet", await tapAt(1862.43, CANTHO), DAINAM);
    T.eq("Vietnam's story, 1867: Cần Thơ", await tapAt(1867.5, CANTHO), "French Cochinchina");
    T.eq("Vietnam's story, 1884: Huế", await tapAt(1884.43, HUE), "Annam (a French protectorate)");
    T.eq("Vietnam's story, 1884: Hanoi", await tapAt(1884.43, HANOI), "Tonkin (a French protectorate)");
    T.eq("Vietnam's story, 1887: Phnom Penh", await tapAt(1887.79, [104.92, 11.56]), "Cambodia (a French protectorate)");
    T.eq("Vietnam's story, 1940: Phonsavan, Laos", await tapAt(1940.73, [103.2, 19.45]), "Laos (a French protectorate)");
    T.eq("Vietnam's story, 1945: Saigon, March", await tapAt(1945.19, SAIGON), "Under Japanese control");
    T.eq("Vietnam's story, 1945: Hanoi, September", await tapAt(1945.73, HANOI), "The Democratic Republic of Vietnam");
    T.eq("Vietnam's story, 1945: Buôn Ma Thuột, south of the 16th parallel", await tapAt(1945.73, [108.05, 12.67]), "French control, declared restored south of the 16th parallel");
    T.eq("Vietnam's story, 1945: the flags beside the caption", [...$("stCap").querySelectorAll("img.stflag")].map(i => i.src.split("/").pop()).join(" "), "vn-1945.webp fr.webp");
    T.eq("Vietnam's story, 1946: Huế", await tapAt(1946.97, HUE), "Fought over by France and the Viet Minh");
    T.eq("Vietnam's story, 1954: Hanoi", await tapAt(1954.55, HANOI), "North Vietnam (the Democratic Republic of Vietnam)");
    T.eq("Vietnam's story, 1954: Huế", await tapAt(1954.55, HUE), "The State of Vietnam (South Vietnam)");
    T.eq("Vietnam's story, 1955: Saigon", await tapAt(1955.82, SAIGON), "The Republic of Vietnam (South Vietnam)");
    T.eq("Vietnam's story, 1975: Saigon", await tapAt(1975.33, SAIGON), "The Republic of South Vietnam");
    T.eq("Vietnam's story, 1976: Saigon", await tapAt(1976.0, SAIGON), "The Socialist Republic of Vietnam");
    TL.story.stop(); await T.W(200);
  }
  // Austria and Hungary's story: the dual monarchy's halves and Bosnia, the lands lost in 1918–1920, Burgenland, the
  // Anschluss, Hungary's gains of 1938–1941, Austria's occupation zones (Upper Austria cut at the Danube) and 1955
  if (items.some(i => i.id === "austriahungary")) {
    await TL.story.start("austriahungary", { play: false });
    const tapAt = async (y, ll) => {
      TL.story.go(TL.story.data.stops.findIndex(s => s.y === y), "jump");
      await T.until(() => GG.TimeMachine.year === Math.floor(y), 5000); await T.W(300);
      main.lookAt(ll[0], ll[1], 20, false); await T.W(400);
      const p = T.screenOf(ll); T.tap(p[0], p[1]); await T.W(500);
      const c = T.card(); $("lcClose").click(); await T.W(150);
      return c;
    };
    const VIENNA = [16.37, 48.21], BUDAPEST = [19.04, 47.5], SARAJEVO = [18.41, 43.86], KRAKOW = [19.94, 50.06], CLUJ = [23.6, 46.77],
      EISENSTADT = [16.52, 47.85], CIS = "Austria (Cisleithania), the Austrian half of Austria-Hungary",
      TRANS = "Hungary (Transleithania), the Hungarian half of Austria-Hungary", REGENCY = "The Kingdom of Hungary (a regency)",
      GAIN = "Taken by Hungary, 1938–1941", SOVIET = "Austria: the Soviet zone";
    T.eq("Austria and Hungary's story, 1867: Vienna", await tapAt(1867.43, VIENNA), CIS);
    T.eq("Austria and Hungary's story, 1867: Kraków", await tapAt(1867.43, KRAKOW), CIS);
    T.eq("Austria and Hungary's story, 1867: Budapest", await tapAt(1867.43, BUDAPEST), TRANS);
    T.eq("Austria and Hungary's story, 1867: Zagreb", await tapAt(1867.43, [15.98, 45.81]), TRANS);
    T.eq("Austria and Hungary's story, 1867: Cluj", await tapAt(1867.43, CLUJ), TRANS);
    T.eq("Austria and Hungary's story, 1867: the flags beside the caption", [...$("stCap").querySelectorAll("img.stflag")].map(i => i.src.split("/").pop()).join(" "), "habsburg.webp hu-1869.webp");
    T.eq("Austria and Hungary's story, 1878: Sarajevo", await tapAt(1878.53, SARAJEVO), "Bosnia and Herzegovina, occupied by Austria-Hungary");
    T.eq("Austria and Hungary's story, 1908: Sarajevo", await tapAt(1908.76, SARAJEVO), "Bosnia and Herzegovina, annexed by Austria-Hungary");
    T.eq("Austria and Hungary's story, 1918: Prague", await tapAt(1918.88, [14.42, 50.09]), "Czechoslovakia (lost by Austria-Hungary)");
    T.eq("Austria and Hungary's story, 1918: Kraków", await tapAt(1918.88, KRAKOW), "Poland (lost by Austria-Hungary)");
    T.eq("Austria and Hungary's story, 1918: Cluj", await tapAt(1918.88, CLUJ), "Romania (lost by Austria-Hungary)");
    T.eq("Austria and Hungary's story, 1918: Ljubljana", await tapAt(1918.88, [14.51, 46.06]), "The Kingdom of Serbs, Croats and Slovenes (lost by Austria-Hungary)");
    T.eq("Austria and Hungary's story, 1918: Bolzano", await tapAt(1918.88, [11.35, 46.5]), "Italy (lost by Austria-Hungary)");
    T.eq("Austria and Hungary's story, 1918: Vienna", await tapAt(1918.88, VIENNA), "Austria (the First Republic)");
    T.eq("Austria and Hungary's story, 1918: Eisenstadt, still Hungary's", await tapAt(1918.88, EISENSTADT), "Hungary in revolution and war");
    T.eq("Austria and Hungary's story, 1920: Budapest", await tapAt(1920.43, BUDAPEST), REGENCY);
    T.eq("Austria and Hungary's story, 1921: Eisenstadt, now Austria's", await tapAt(1921.96, EISENSTADT), "Austria (the First Republic)");
    T.eq("Austria and Hungary's story, 1921: Sopron, Hungary's by the vote", await tapAt(1921.96, [16.59, 47.68]), REGENCY);
    T.eq("Austria and Hungary's story, 1938: Vienna", await tapAt(1938.2, VIENNA), "Part of Nazi Germany");
    T.eq("Austria and Hungary's story, 1941: Lučenec, southern Slovakia", await tapAt(1941.5, [19.67, 48.33]), GAIN);
    T.eq("Austria and Hungary's story, 1941: Khust", await tapAt(1941.5, [23.3, 48.17]), GAIN);
    T.eq("Austria and Hungary's story, 1941: Vișeu de Sus, Maramureș", await tapAt(1941.5, [24.43, 47.71]), GAIN);
    T.eq("Austria and Hungary's story, 1941: Novi Sad", await tapAt(1941.5, [19.83, 45.25]), GAIN);
    T.eq("Austria and Hungary's story, 1945: Innsbruck", await tapAt(1945.52, [11.39, 47.27]), "Austria: the French zone");
    T.eq("Austria and Hungary's story, 1945: Salzburg", await tapAt(1945.52, [13.04, 47.8]), "Austria: the American zone");
    T.eq("Austria and Hungary's story, 1945: Graz", await tapAt(1945.52, [15.44, 47.07]), "Austria: the British zone");
    T.eq("Austria and Hungary's story, 1945: St. Pölten", await tapAt(1945.52, [15.63, 48.2]), SOVIET);
    T.eq("Austria and Hungary's story, 1945: Freistadt, north of the Danube", await tapAt(1945.52, [14.5, 48.51]), SOVIET);
    T.eq("Austria and Hungary's story, 1945: Eisenstadt", await tapAt(1945.52, EISENSTADT), SOVIET);
    T.eq("Austria and Hungary's story, 1945: Vienna", await tapAt(1945.52, VIENNA), "Vienna, divided among the four powers");
    T.eq("Austria and Hungary's story, 1949: Budapest", await tapAt(1949.63, BUDAPEST), "The Hungarian People's Republic");
    T.eq("Austria and Hungary's story, 1955: Vienna", await tapAt(1955.0, VIENNA), "Austria (the Second Republic)");
    TL.story.stop(); await T.W(200);
  }
  // Ethiopia and Eritrea's story: the empire growing (Cliopatria's shapes), Eritrea Italian, Italian East Africa, British,
  // federated, annexed, held by the Derg, run by the EPLF and independent; Italian Somaliland only in 1935–1941
  if (items.some(i => i.id === "ethiopia")) {
    await TL.story.start("ethiopia", { play: false });
    const tapAt = async (y, ll) => {
      TL.story.go(TL.story.data.stops.findIndex(s => s.y === y), "jump");
      await T.until(() => GG.TimeMachine.year === Math.floor(y), 5000); await T.W(300);
      main.lookAt(ll[0], ll[1], 20, false); await T.W(400);
      const p = T.screenOf(ll); T.tap(p[0], p[1]); await T.W(500);
      const c = T.card(); $("lcClose").click(); await T.W(150);
      return c;
    };
    const flags = () => [...$("stCap").querySelectorAll("img.stflag")].map(i => i.src.split("/").pop()).join(" ");
    const ADDIS = [38.75, 9.04], ASMARA = [38.94, 15.34], EMP = "The Ethiopian Empire", IEA = "Italian East Africa";
    T.eq("Ethiopia's story, 1889: Addis Ababa", await tapAt(1889.33, ADDIS), EMP);
    T.eq("Ethiopia's story, 1889: Asmara", await tapAt(1889.33, ASMARA), "Held or claimed by Italy (the colony of Eritrea from 1890)");
    T.eq("Ethiopia's story, 1889: the flag beside the caption (Italy's; Ethiopia's tricolour came in 1897)", flags(), "it-1861.webp");
    T.eq("Ethiopia's story, 1890: Asmara", await tapAt(1890.0, ASMARA), "Eritrea, an Italian colony");
    T.eq("Ethiopia's story, 1896: Jimma, conquered", await tapAt(1896.17, [36.83, 7.67]), EMP);
    T.eq("Ethiopia's story, 1900: Jijiga, conquered", await tapAt(1900.5, [42.8, 9.35]), EMP);
    T.eq("Ethiopia's story, 1900: Menelik's tricolour beside the caption", flags(), "et-1897.webp");
    T.eq("Ethiopia's story, 1908: Gambela", await tapAt(1908.0, [34.58, 8.25]), EMP);
    T.eq("Ethiopia's story, 1935: Mogadishu, a hair off its coast", await tapAt(1935.76, [45.34, 2.04]), "Italian Somaliland");
    T.eq("Ethiopia's story, 1935: well out at sea", await tapAt(1935.76, [48.0, 0.5]), "(no card)");
    T.eq("Ethiopia's story, 1935: the flags beside the caption", flags(), "et-1914.webp it-1861.webp");
    T.eq("Ethiopia's story, 1936: Addis Ababa", await tapAt(1936.42, ADDIS), IEA);
    T.eq("Ethiopia's story, 1936: Asmara", await tapAt(1936.42, ASMARA), IEA);
    T.eq("Ethiopia's story, 1941: Addis Ababa", await tapAt(1941.34, ADDIS), EMP);
    T.eq("Ethiopia's story, 1941: Asmara", await tapAt(1941.34, ASMARA), "Eritrea, under British administration");
    T.eq("Ethiopia's story, 1952: Asmara", await tapAt(1952.71, ASMARA), "Eritrea, federated with Ethiopia");
    T.eq("Ethiopia's story, 1952: Eritrea's flag beside the caption", flags(), "er-1952.webp");
    T.eq("Ethiopia's story, 1962: Asmara", await tapAt(1962.87, ASMARA), "Eritrea, annexed by Ethiopia");
    T.eq("Ethiopia's story, 1974: Addis Ababa", await tapAt(1974.7, ADDIS), "Ethiopia under the Derg (a military junta; from 1987 the People's Democratic Republic)");
    T.eq("Ethiopia's story, 1974: Asmara", await tapAt(1974.7, ASMARA), "Eritrea, held by Ethiopia's Derg");
    T.eq("Ethiopia's story, 1991: Addis Ababa", await tapAt(1991.4, ADDIS), "Ethiopia (the Transitional Government)");
    T.eq("Ethiopia's story, 1991: Asmara", await tapAt(1991.4, ASMARA), "Eritrea, run by the EPLF (independent in all but name)");
    T.eq("Ethiopia's story, 1991: the flags beside the caption", flags(), "et-1991.webp eplf.webp");
    T.eq("Ethiopia's story, 1993: Keren", await tapAt(1993.0, [38.45, 15.78]), "Eritrea");
    TL.story.stop(); await T.W(200);
  }
  // Sudan and South Sudan's story: the Mahdist State, the condominium, the Lado Enclave (to 1910) and Darfur (to 1916)
  // joining it, the Southern Policy, independence, the south's wars and self-rule, Darfur at war, Abyei and South Sudan
  if (items.some(i => i.id === "sudan")) {
    await TL.story.start("sudan", { play: false });
    const tapAt = async (y, ll) => {
      TL.story.go(TL.story.data.stops.findIndex(s => s.y === y), "jump");
      await T.until(() => GG.TimeMachine.year === Math.floor(y), 5000); await T.W(300);
      main.lookAt(ll[0], ll[1], 20, false); await T.W(400);
      const p = T.screenOf(ll); T.tap(p[0], p[1]); await T.W(500);
      const c = T.card(); $("lcClose").click(); await T.W(150);
      return c;
    };
    const flags = () => [...$("stCap").querySelectorAll("img.stflag")].map(i => i.src.split("/").pop()).join(" ");
    const KH = [32.5, 15.6], JUBA = [31.58, 4.85], FASHER = [25.35, 13.63], ABYEI = [28.44, 9.6], WAU = [28.0, 7.7], YEI = [30.68, 4.09];
    const CONDO = "Anglo-Egyptian Sudan (ruled jointly by Britain and Egypt)", LADO = "The Lado Enclave, leased to King Leopold II for his lifetime";
    T.eq("Sudan's story, 1898: Khartoum", await tapAt(1898.67, KH), "The Mahdist State");
    T.eq("Sudan's story, 1898: El Fasher", await tapAt(1898.67, FASHER), "The Mahdist State");
    T.eq("Sudan's story, 1898: Wau", await tapAt(1898.67, WAU), "The south: lost by Egypt in the 1880s, and fought over by Mahdists, local peoples and Europeans");
    T.eq("Sudan's story, 1898: Yei, in the Lado Enclave", await tapAt(1898.67, YEI), LADO);
    T.eq("Sudan's story, 1898: the flag beside the caption (the Congo Free State's; the Mahdists had none)", flags(), "cfs.webp");
    T.eq("Sudan's story, 1899: Khartoum", await tapAt(1899.05, KH), CONDO);
    T.eq("Sudan's story, 1899: El Fasher", await tapAt(1899.05, FASHER), "The Sultanate of Darfur (Ali Dinar)");
    T.eq("Sudan's story, 1899: Wau", await tapAt(1899.05, WAU), CONDO);
    T.eq("Sudan's story, 1899: Britain's flag beside the caption", flags(), "uk.webp");
    T.eq("Sudan's story, 1910: Yei, no longer leased", await tapAt(1910.44, YEI), CONDO);
    T.eq("Sudan's story, 1910: no new flag", flags(), "");
    T.eq("Sudan's story, 1916: El Fasher, annexed", await tapAt(1916.85, FASHER), CONDO);
    T.eq("Sudan's story, 1930: Wau", await tapAt(1930.0, WAU), "Southern Sudan, run apart from the north (Britain's 'Southern Policy')");
    T.eq("Sudan's story, 1930: Khartoum", await tapAt(1930.0, KH), CONDO);
    T.eq("Sudan's story, 1947: Wau", await tapAt(1947.45, WAU), CONDO);
    T.eq("Sudan's story, 1955: Juba", await tapAt(1955.63, JUBA), "Southern Sudan, at war: the government against southern rebels (the Anyanya)");
    T.eq("Sudan's story, 1956: Khartoum", await tapAt(1956.0, KH), "Sudan");
    T.eq("Sudan's story, 1956: the flag of 1956 beside the caption", flags(), "sd-1956.webp");
    T.eq("Sudan's story, 1972: Juba", await tapAt(1972.16, JUBA), "The Southern Sudan Autonomous Region");
    T.eq("Sudan's story, 1972: the flag of 1970 beside the caption", flags(), "sd.webp");
    T.eq("Sudan's story, 1983: Juba", await tapAt(1983.43, JUBA), "Southern Sudan, at war: the government against the SPLA");
    T.eq("Sudan's story, 2003: El Fasher", await tapAt(2003.15, FASHER), "Darfur, at war: the government and the Janjaweed militia against rebels");
    T.eq("Sudan's story, 2003: Khartoum", await tapAt(2003.15, KH), "Sudan");
    T.eq("Sudan's story, 2005: Juba", await tapAt(2005.52, JUBA), "Southern Sudan, self-governing under the 2005 peace deal");
    T.eq("Sudan's story, 2005: Abyei", await tapAt(2005.52, ABYEI), "Abyei, given a special status by the 2005 peace deal");
    T.eq("Sudan's story, 2005: Southern Sudan's flag beside the caption", flags(), "ss-2005.webp");
    T.eq("Sudan's story, 2011: Juba", await tapAt(2011.0, JUBA), "South Sudan");
    T.eq("Sudan's story, 2011: Abyei", await tapAt(2011.0, ABYEI), "Abyei: claimed by Sudan and South Sudan, run jointly (with UN peacekeepers)");
    TL.story.stop(); await T.W(200);
  }
  // Yemen's story: the kingdom's independence and Hodeidah (British, Idrisid, the Imam's, Saudi), Aden a Crown colony,
  // the protectorate split in two, the north's revolution, the federation and the Aden Emergency, South Yemen, unification
  if (items.some(i => i.id === "yemen")) {
    await TL.story.start("yemen", { play: false });
    const tapAt = async (y, ll) => {
      TL.story.go(TL.story.data.stops.findIndex(s => s.y === y), "jump");
      await T.until(() => GG.TimeMachine.year === Math.floor(y), 5000); await T.W(300);
      main.lookAt(ll[0], ll[1], 20, false); await T.W(400);
      const p = T.screenOf(ll); T.tap(p[0], p[1]); await T.W(500);
      const c = T.card(); $("lcClose").click(); await T.W(150);
      return c;
    };
    const flags = () => [...$("stCap").querySelectorAll("img.stflag")].map(i => i.src.split("/").pop()).join(" ");
    const SANAA = [44.21, 15.35], HOD = [43.2, 14.8], ADEN = [45.0, 12.85], LAHIJ = [44.88, 13.06], TAIZ = [44.02, 13.58], MUKALLA = [49.0, 14.8];
    const KINGDOM = "The Kingdom of Yemen (the Mutawakkilite Kingdom)", COLONY = "The Colony of Aden", FSA = "The Federation of South Arabia (under British protection)";
    T.eq("Yemen's story, 1919: Sanaa", await tapAt(1919.04, SANAA), KINGDOM);
    T.eq("Yemen's story, 1919: Hodeidah", await tapAt(1919.04, HOD), "Hodeidah, occupied by Britain");
    T.eq("Yemen's story, 1919: Aden", await tapAt(1919.04, ADEN), "Aden, ruled as part of British India");
    T.eq("Yemen's story, 1919: Lahij", await tapAt(1919.04, LAHIJ), "The Aden Protectorate (states under British protection)");
    T.eq("Yemen's story, 1919: the kingdom's flag of 1918 and Britain's beside the caption", flags(), "ye-1918.webp uk.webp");
    T.eq("Yemen's story, 1925: Hodeidah, the Imam's", await tapAt(1925.29, HOD), KINGDOM);
    T.eq("Yemen's story, 1925: no flag (the kingdom's of 1923–1927 is not shown)", flags(), "");
    T.eq("Yemen's story, 1934: Hodeidah, occupied", await tapAt(1934.37, HOD), "Hodeidah, occupied by Saudi Arabia");
    T.eq("Yemen's story, 1934: the kingdom's flag of 1927 beside the caption", flags(), "yemen-1927.webp");
    T.eq("Yemen's story, 1937: Aden", await tapAt(1937.25, ADEN), COLONY);
    T.eq("Yemen's story, 1937: the Colony of Aden's flag beside the caption", flags(), "aden.webp");
    T.eq("Yemen's story, 1948: Taiz", await tapAt(1948.13, TAIZ), KINGDOM);
    T.eq("Yemen's story, 1948: Lahij", await tapAt(1948.13, LAHIJ), "The Western Aden Protectorate");
    T.eq("Yemen's story, 1948: the Hadhramaut", await tapAt(1948.13, MUKALLA), "The Eastern Aden Protectorate (the Hadhramaut)");
    T.eq("Yemen's story, 1948: Britain's flag beside the caption (the protectorate split in 1940)", flags(), "uk.webp");
    T.eq("Yemen's story, 1962: Sanaa", await tapAt(1962.74, SANAA), "North Yemen, at war: the Yemen Arab Republic against the royalists");
    T.eq("Yemen's story, 1962: Lahij", await tapAt(1962.74, LAHIJ), FSA);
    T.eq("Yemen's story, 1962: Aden, not yet in the federation", await tapAt(1962.74, ADEN), COLONY);
    T.eq("Yemen's story, 1962: the republic's and the federation's flags beside the caption", flags(), "yar.webp fsa.webp");
    T.eq("Yemen's story, 1963: Aden, in the federation", await tapAt(1963.79, ADEN), FSA);
    T.eq("Yemen's story, 1963: the Hadhramaut", await tapAt(1963.79, MUKALLA), "The Protectorate of South Arabia (the states outside the federation)");
    T.eq("Yemen's story, 1963: Britain's flag beside the caption", flags(), "uk.webp");
    T.eq("Yemen's story, 1967: Aden", await tapAt(1967.92, ADEN), "The People's Republic of Southern Yemen");
    T.eq("Yemen's story, 1967: South Yemen's flag beside the caption", flags(), "ye-s.webp");
    T.eq("Yemen's story, 1970: Sanaa", await tapAt(1970.92, SANAA), "The Yemen Arab Republic (North Yemen)");
    T.eq("Yemen's story, 1970: the Hadhramaut", await tapAt(1970.92, MUKALLA), "The People's Democratic Republic of Yemen (South Yemen)");
    T.eq("Yemen's story, 1970: both republics' flags beside the caption", flags(), "yar.webp ye-s.webp");
    T.eq("Yemen's story, 1986: Aden", await tapAt(1986.04, ADEN), "South Yemen, at war: rival factions of its ruling party");
    T.eq("Yemen's story, 1990: Sanaa", await tapAt(1990.0, SANAA), "The Republic of Yemen");
    T.eq("Yemen's story, 1990: Aden", await tapAt(1990.0, ADEN), "The Republic of Yemen");
    T.eq("Yemen's story, 1990: the Republic of Yemen's flag beside the caption", flags(), "ye.webp");
    TL.story.stop(); await T.W(200);
  }
  // the Philippines' story: Spanish Cebu and Manila, the Moro sultanates and the peoples outside Spanish rule, Britain in
  // Manila, Spain's push south (Cotabato, Sulu, Lanao), the revolution, the US, the Commonwealth, Japan's occupation and
  // the islands retaken, independence
  if (items.some(i => i.id === "philippines")) {
    await TL.story.start("philippines", { play: false });
    const tapAt = async (y, ll) => {
      TL.story.go(TL.story.data.stops.findIndex(s => s.y === y), "jump");
      await T.until(() => GG.TimeMachine.year === Math.floor(y), 5000); await T.W(300);
      main.lookAt(ll[0], ll[1], 20, false); await T.W(400);
      const p = T.screenOf(ll); T.tap(p[0], p[1]); await T.W(500);
      const c = T.card(); $("lcClose").click(); await T.W(150);
      return c;
    };
    const flags = () => [...$("stCap").querySelectorAll("img.stflag")].map(i => i.src.split("/").pop()).join(" ");
    const MANILA = [120.98, 14.6], CEBU = [123.8, 10.4], COTABATO = [124.5, 7.0], ZAMBO = [122.08, 6.95], JOLO = [121.0, 6.0];
    const PALAWAN_S = [117.7, 8.9], CORD = [120.95, 17.05], LANAO = [124.1, 7.75], CAVITE = [120.9, 14.3], PANAY = [122.5, 11.0];
    const NEGROS = [123.0, 10.4], LEYTE = [124.85, 11.0];
    const SPAIN = "The Spanish Philippines", MORO = "The Moro sultanates (Muslim, not under Spanish rule)";
    const FREE = "Other peoples and states, not under Spanish rule", PART = "Partly under Spanish rule";
    const REV = "Held by the Philippine revolutionaries", US = "Under US rule", CW = "The Commonwealth of the Philippines";
    const JP = "Under Japanese occupation";
    T.eq("the Philippines' story, 1565: Cebu, Spanish", await tapAt(1565.32, CEBU), SPAIN);
    T.eq("the Philippines' story, 1565: Maynila, not yet", await tapAt(1565.32, MANILA), FREE);
    T.eq("the Philippines' story, 1565: the Cotabato basin, Maguindanao's", await tapAt(1565.32, COTABATO), MORO);
    T.eq("the Philippines' story, 1565: the Cross of Burgundy beside the caption", flags(), "new-spain.webp");
    T.eq("the Philippines' story, 1571: Manila, Spanish", await tapAt(1571.48, MANILA), SPAIN);
    T.eq("the Philippines' story, 1571: no new flag", flags(), "");
    T.eq("the Philippines' story, 1635: the fort at Zamboanga", await tapAt(1635.48, ZAMBO), SPAIN);
    T.eq("the Philippines' story, 1635: Jolo, Sulu's", await tapAt(1635.48, JOLO), MORO);
    T.eq("the Philippines' story, 1635: southern Palawan, Brunei's", await tapAt(1635.48, PALAWAN_S), MORO);
    T.eq("the Philippines' story, 1762: Manila", await tapAt(1762.77, MANILA), "Manila, occupied by Britain");
    T.eq("the Philippines' story, 1762: southern Palawan, ceded in 1749", await tapAt(1762.77, PALAWAN_S), SPAIN);
    T.eq("the Philippines' story, 1762: the Cordillera, outside Spanish rule", await tapAt(1762.77, CORD), FREE);
    T.eq("the Philippines' story, 1762: the East India Company's flag beside the caption", flags(), "eic-1707.webp");
    T.eq("the Philippines' story, 1872: the Cordillera, since 1846", await tapAt(1872.13, CORD), PART);
    T.eq("the Philippines' story, 1872: Spain's red and yellow flag beside the caption", flags(), "es-1785.webp");
    T.eq("the Philippines' story, 1878: the Cotabato basin, since 1861", await tapAt(1878.55, COTABATO), PART);
    T.eq("the Philippines' story, 1878: Jolo, the sultan submits", await tapAt(1878.55, JOLO), PART);
    T.eq("the Philippines' story, 1878: Lanao, still free of Spain", await tapAt(1878.55, LANAO), MORO);
    T.eq("the Philippines' story, 1896: Lanao, Marawi taken in 1895", await tapAt(1896.66, LANAO), PART);
    T.eq("the Philippines' story, 1896: Cavite", await tapAt(1896.66, CAVITE), "In revolt against Spain (eight provinces under martial law)");
    T.eq("the Philippines' story, 1896: Manila, Spanish", await tapAt(1896.66, MANILA), SPAIN);
    T.eq("the Philippines' story, June 1898: Cavite", await tapAt(1898.45, CAVITE), REV);
    T.eq("the Philippines' story, June 1898: Manila, still Spanish", await tapAt(1898.45, MANILA), SPAIN);
    T.eq("the Philippines' story, June 1898: the revolutionaries' flag beside the caption", flags(), "ph-1898.webp");
    T.eq("the Philippines' story, December 1898: Manila", await tapAt(1898.99, MANILA), US);
    T.eq("the Philippines' story, December 1898: Panay (Iloilo given up)", await tapAt(1898.99, PANAY), REV);
    T.eq("the Philippines' story, December 1898: Negros", await tapAt(1898.99, NEGROS), REV);
    T.eq("the Philippines' story, December 1898: the US flag beside the caption", flags(), "us-1896.webp");
    T.eq("the Philippines' story, 1899: Negros, under US protection", await tapAt(1899.09, NEGROS), US);
    T.eq("the Philippines' story, 1899: Panay", await tapAt(1899.09, PANAY), "Fought over by the US and the Philippine Republic");
    T.eq("the Philippines' story, 1899: Jolo", await tapAt(1899.09, JOLO), "Under US control, gradually; Moro resistance until 1913");
    T.eq("the Philippines' story, 1902: Panay", await tapAt(1902.5, PANAY), US);
    T.eq("the Philippines' story, 1935: Manila", await tapAt(1935.87, MANILA), CW);
    T.eq("the Philippines' story, 1935: the flag of 1919 beside the caption", flags(), "ph-1919.webp");
    T.eq("the Philippines' story, 1941: Manila", await tapAt(1941.94, MANILA), "Fought over: Japan's invasion");
    T.eq("the Philippines' story, 1942: Manila", await tapAt(1942.27, MANILA), JP);
    T.eq("the Philippines' story, 1942: Japan's flag beside the caption", flags(), "jp-1870.webp");
    T.eq("the Philippines' story, 1943: the Japanese-sponsored republic's flag beside the caption", (TL.story.go(TL.story.data.stops.findIndex(s => s.y === 1943.79)), await T.W(300), flags()), "ph-1943.webp");
    T.eq("the Philippines' story, 1944: Leyte, retaken", await tapAt(1944.8, LEYTE), CW);
    T.eq("the Philippines' story, 1944: Manila, still occupied", await tapAt(1944.8, MANILA), JP);
    T.eq("the Philippines' story, 1944: the Commonwealth's flag beside the caption", flags(), "ph-1936.webp");
    T.eq("the Philippines' story, 1945: Manila, retaken", await tapAt(1945.17, MANILA), CW);
    T.eq("the Philippines' story, 1945: the Cordillera, where Yamashita held out", await tapAt(1945.17, CORD), JP);
    T.eq("the Philippines' story, 1946: Manila", await tapAt(1946.0, MANILA), "The Republic of the Philippines");
    T.eq("the Philippines' story, 1946: Jolo", await tapAt(1946.0, JOLO), "The Republic of the Philippines");
    T.eq("the Philippines' story, 1946: the Republic's flag beside the caption", flags(), "ph-1936.webp");
    // the islands at the world map's own coast: neither they nor the time machine's states run over the sea (Tayabas Bay,
    // which the 1:110m Luzon covers; until the time machine cut its states to the land as drawn, they covered it too)
    const BAY = [121.532, 13.779];
    main.lookAt(BAY[0], BAY[1], 3, false); await T.W(600); main.draw();
    const sea = (() => { const c = document.createElement("canvas").getContext("2d"); c.fillStyle = main.col.sea; c.fillRect(0, 0, 1, 1); return [...c.getImageData(0, 0, 1, 1).data]; })();
    const px = () => { const q = T.screenOf(BAY); return [...main.ctx.getImageData(Math.round(q[0] * main.dpr), Math.round(q[1] * main.dpr), 1, 1).data]; };
    const isSea = v => v.slice(0, 3).every((x, i) => Math.abs(x - sea[i]) <= 3);
    T.check("the Philippines' story: Tayabas Bay is sea, though the 1:110m Luzon covers it", isSea(px()), px().join());
    TL.story.stop(); await T.W(200);
  }
  // Morocco's story: the French and Spanish zones, the Rif Republic, Tangier, Ifni and Cape Juby, independence, the Ifni
  // War, Western Sahara divided, Mauritania's withdrawal, the wall; Western Sahara under the dispute rules
  if (items.some(i => i.id === "morocco")) {
    await TL.story.start("morocco", { play: false });
    const tapAt = async (y, ll) => {
      TL.story.go(TL.story.data.stops.findIndex(s => s.y === y), "jump");
      await T.until(() => GG.TimeMachine.year === Math.floor(y), 5000); await T.W(300);
      main.lookAt(ll[0], ll[1], 20, false); await T.W(400);
      const p = T.screenOf(ll); T.tap(p[0], p[1]); await T.W(500);
      const c = T.card(); $("lcClose").click(); await T.W(150);
      return c;
    };
    const flags = () => [...$("stCap").querySelectorAll("img.stflag")].map(i => i.src.split("/").pop()).join(" ");
    const FES = [-5.0, 34.03], RABAT = [-6.5, 33.9], TETOUAN = [-5.37, 35.57], TANGIER = [-5.83, 35.7], AJDIR = [-3.93, 35.15];
    const CHAOUEN = [-5.27, 35.17], SIDIIFNI = [-10.17, 29.38], IFNI = [-10.3, 29.2], TARFAYA = [-11.0, 28.0];
    const SMARA = [-11.66, 26.74], LAAYOUNE = [-13.2, 27.15], TIRIS = [-15.0, 23.0], EAST = [-9.5, 26.5];
    const FR = "Morocco under French protection (the French zone)", ES = "Morocco under Spanish protection (Spain's zones)";
    const RIF = "The Republic of the Rif", MA = "Morocco (independent; a kingdom from 1957)", IFNIES = "Ifni, a Spanish colony";
    const SAHARA = "Spanish Sahara, a Spanish colony", TANGZ = "The Tangier International Zone";
    const WSMAR = "Western Sahara, held in part by Morocco, at war with the Polisario Front";
    T.eq("Morocco's story, 1912: Fes", await tapAt(1912.9, FES), FR);
    T.check("a card's span within one year shows as that year", $("lcMain").textContent.includes("This land1912: The Sultanate of Morocco; 1912–1956: "), $("lcMain").textContent.slice(0, 200));
    T.eq("Morocco's story, 1912: Tétouan", await tapAt(1912.9, TETOUAN), ES);
    T.eq("Morocco's story, 1912: Tangier", await tapAt(1912.9, TANGIER), "Tangier, its status left open");
    T.eq("Morocco's story, 1912: Smara, not yet occupied", await tapAt(1912.9, SMARA), "Spain's, not yet occupied (bar a few coastal forts)");
    T.eq("Morocco's story, 1912: Morocco's old flag and Spain's beside the caption", flags(), "ma-1666.webp es-1785.webp");
    T.eq("Morocco's story, 1921: Ajdir", await tapAt(1921.71, AJDIR), RIF);
    T.eq("Morocco's story, 1921: Chefchaouen, still Spain's", await tapAt(1921.71, CHAOUEN), ES);
    T.eq("Morocco's story, 1921: Cape Juby, occupied in 1916", await tapAt(1921.71, TARFAYA), ES);
    T.eq("Morocco's story, 1921: Morocco's flag of 1915 and the Rif's beside the caption", flags(), "ma.webp rif.webp");
    T.eq("Morocco's story, 1924: Chefchaouen, given up by Spain", await tapAt(1924.9, CHAOUEN), RIF);
    T.eq("Morocco's story, 1925: Tangier", await tapAt(1925.42, TANGIER), TANGZ);
    T.eq("Morocco's story, 1925: no flag (Tangier's came in 1953)", flags(), "");
    T.eq("Morocco's story, 1926: Ajdir", await tapAt(1926.4, AJDIR), ES);
    T.eq("Morocco's story, 1934: Sidi Ifni", await tapAt(1934.27, SIDIIFNI), IFNIES);
    T.eq("Morocco's story, 1934: Smara", await tapAt(1934.27, SMARA), SAHARA);
    T.eq("Morocco's story, 1934: the Spanish Republic's flag beside the caption", flags(), "es-1931.webp");
    T.eq("Morocco's story, 1940: Tangier", await tapAt(1940.45, TANGIER), "Tangier, occupied by Spain");
    T.eq("Morocco's story, 1940: Franco's flag of 1938 beside the caption", flags(), "es-1938.webp");
    T.eq("Morocco's story, 1953: Tangier", await tapAt(1953.64, TANGIER), TANGZ);
    T.eq("Morocco's story, 1953: Tangier's flag and Spain's of 1945 beside the caption", flags(), "tangier.webp es-1945.webp");
    T.eq("Morocco's story, 1956: Rabat", await tapAt(1956.83, RABAT), MA);
    T.eq("Morocco's story, 1956: Tétouan", await tapAt(1956.83, TETOUAN), MA);
    T.eq("Morocco's story, 1956: Tangier", await tapAt(1956.83, TANGIER), MA);
    T.eq("Morocco's story, 1956: Cape Juby, still Spain's", await tapAt(1956.83, TARFAYA), ES);
    T.eq("Morocco's story, 1956: Morocco's flag beside the caption", flags(), "ma.webp");
    T.eq("Morocco's story, 1957: Ifni's hinterland", await tapAt(1957.9, IFNI), "Ifni's hinterland, taken by Moroccan irregulars");
    T.eq("Morocco's story, 1957: Sidi Ifni, held by Spain", await tapAt(1957.9, SIDIIFNI), IFNIES);
    T.eq("Morocco's story, 1957: El Aaiún", await tapAt(1957.9, LAAYOUNE), "Spanish Sahara, at war: Moroccan irregulars against Spain");
    T.eq("Morocco's story, 1958: Cape Juby", await tapAt(1958.27, TARFAYA), MA);
    T.eq("Morocco's story, 1958: Ifni's hinterland", await tapAt(1958.27, IFNI), MA);
    T.eq("Morocco's story, 1958: Sidi Ifni", await tapAt(1958.27, SIDIIFNI), IFNIES);
    T.eq("Morocco's story, 1969: Sidi Ifni", await tapAt(1969.5, SIDIIFNI), MA);
    T.eq("Morocco's story, 1969: El Aaiún", await tapAt(1969.5, LAAYOUNE), SAHARA);
    T.eq("Morocco's story, 1975: El Aaiún", await tapAt(1975.87, LAAYOUNE), "Western Sahara, run jointly by Spain, Morocco and Mauritania");
    T.eq("Morocco's story, 1975: no flag (none on disputed land)", flags(), "");
    T.eq("Morocco's story, 1976: Laayoune", await tapAt(1976.29, LAAYOUNE), WSMAR);
    T.eq("Morocco's story, 1976: Tiris al-Gharbiyya", await tapAt(1976.29, TIRIS), "Tiris al-Gharbiyya, held in part by Mauritania, at war with the Polisario Front");
    T.eq("Morocco's story, 1979: Tiris al-Gharbiyya", await tapAt(1979.61, TIRIS), WSMAR);
    T.eq("Morocco's story, 1987: Laayoune", await tapAt(1987.29, LAAYOUNE), "Western Sahara west of the wall, held by Morocco (at war)");
    T.eq("Morocco's story, 1987: east of the wall", await tapAt(1987.29, EAST), "Western Sahara east of the wall, held by the Polisario Front (at war)");
    T.eq("Morocco's story, 1991: Laayoune", await tapAt(1991.0, LAAYOUNE), "Western Sahara west of the wall, held by Morocco");
    T.eq("Morocco's story, 1991: east of the wall", await tapAt(1991.0, EAST), "Western Sahara east of the wall, held by the Polisario Front");
    T.eq("Morocco's story, 1991: Rabat", await tapAt(1991.0, RABAT), MA);
    // the dispute rules: Western Sahara's holders from 1975 hatched, pale and flagless, in two shades either side of the wall
    const H = TL.story.data.H, ws = ["tri", "ws_mar_war", "ws_mrt_war", "ws_w_war", "ws_e_war", "ws_w", "ws_e"];
    T.check("Morocco's story: Western Sahara's holders are hatched, pale and flagless", ws.every(k => H[k] && H[k].hatch && H[k].light && !(H[k].flags || []).some(f => f[1])), ws.filter(k => !(H[k] && H[k].hatch && H[k].light)).join());
    T.check("…in two shades, west and east of the wall", H.ws_w.col !== H.ws_e.col && H.ws_w.col === H.ws_w_war.col && H.ws_e.col === H.ws_e_war.col);
    TL.story.stop(); await T.W(200);
  }
  // Egypt's story: its empire on the Nile, the Canal Zone, the Axis front of 1942, the union with Syria, Sinai's parts as
  // Israel left them; the Gaza Strip under the dispute rules
  if (items.some(i => i.id === "egypt")) {
    await TL.story.start("egypt", { play: false });
    const tapAt = async (y, ll, span = 12) => {
      TL.story.go(TL.story.data.stops.findIndex(s => s.y === y), "jump");
      await T.until(() => GG.TimeMachine.year === Math.floor(y), 5000); await T.W(300);
      main.lookAt(ll[0], ll[1], span, false); await T.W(400);
      const p = T.screenOf(ll); T.tap(p[0], p[1]); await T.W(500);
      const c = T.card(); $("lcClose").click(); await T.W(150);
      return c;
    };
    const flags = () => [...$("stCap").querySelectorAll("img.stflag")].map(i => i.src.split("/").pop()).join(" ");
    const CAIRO = [31.0, 29.6], KORDOFAN = [30.0, 13.5], BOR = [31.5, 6.5], HARAR = [42.2, 9.4], ZONE = [32.2, 30.7], SIWA = [26.0, 29.8];
    const GAZA = [34.35, 31.4], ALEPPO = [37.5, 35.8], PSAID = [32.25, 31.05], WESTBANK = [32.36, 30.15], EASTBANK = [32.38, 30.75];
    const PASSES = [32.95, 30.1], ARISH = [33.6, 30.6], TABA = [34.6, 29.8], CSINAI = [33.6, 29.6];
    const KHED = "Egypt, occupied by Britain (still Ottoman in name)", EMPIRE = "Egypt's empire: Sudan, Harar and Red Sea ports";
    const CONDO = "Anglo-Egyptian Sudan, under joint rule", KING = "The Kingdom of Egypt", REP = "The Republic of Egypt";
    const UAR = "The United Arab Republic (Egypt and Syria)", UAR61 = "Egypt (still named the United Arab Republic)", EG = "Egypt (the Arab Republic of Egypt)";
    const SINAI = "Sinai, occupied by Israel", GAZAEG = "The Gaza Strip, run by Egypt", GAZAIL = "The Gaza Strip, occupied by Israel";
    T.eq("Egypt's story, 1882: Cairo", await tapAt(1882.7, CAIRO), KHED);
    T.eq("Egypt's story, 1882: Kordofan", await tapAt(1882.7, KORDOFAN), EMPIRE);
    T.eq("Egypt's story, 1882: Harar", await tapAt(1882.7, HARAR), EMPIRE);
    T.eq("Egypt's story, 1882: the khedive's flag beside the caption", flags(), "eg-1882.webp");
    T.eq("Egypt's story, 1885: Kordofan", await tapAt(1885.07, KORDOFAN), "The Mahdist State");
    T.eq("Egypt's story, 1885: Bor", await tapAt(1885.07, BOR), "The south of Sudan: lost by Egypt by 1889, and fought over");
    T.eq("Egypt's story, 1899: Bor", await tapAt(1899.05, BOR), CONDO);
    T.eq("Egypt's story, 1899: Britain's flag beside the caption", flags(), "uk.webp");
    T.eq("Egypt's story, 1914: Cairo", await tapAt(1914.96, CAIRO), "The Sultanate of Egypt (a British protectorate)");
    T.eq("Egypt's story, 1915: Sinai", await tapAt(1915.09, CSINAI), "Sinai, held by the Ottoman army");
    T.eq("Egypt's story, 1915: the Ottoman flag beside the caption", flags(), "ottoman-1844.webp");
    T.eq("Egypt's story, 1922: Sinai", await tapAt(1922.16, CSINAI), KING);
    T.eq("Egypt's story, 1922: the kingdom's flag beside the caption", flags(), "eg-1922.webp");
    T.eq("Egypt's story, 1936: the Canal Zone", await tapAt(1936.65, ZONE), "The Suez Canal Zone, with British troops");
    T.eq("Egypt's story, 1936: Cairo", await tapAt(1936.65, CAIRO), KING);
    T.eq("Egypt's story, 1942: near Siwa", await tapAt(1942.5, SIWA), "Held by the German and Italian army");
    T.eq("Egypt's story, 1942: Cairo", await tapAt(1942.5, CAIRO), KING);
    T.eq("Egypt's story, 1949: Gaza", await tapAt(1949.15, GAZA, 3), GAZAEG);
    T.eq("Egypt's story, 1949: near Siwa", await tapAt(1949.15, SIWA), KING);
    T.eq("Egypt's story, 1953: Cairo", await tapAt(1953.46, CAIRO), REP);
    T.eq("Egypt's story, 1953: the kingdom's flag, still in use, beside the caption", flags(), "eg-1922.webp");
    T.eq("Egypt's story, 1956: the Canal, British troops gone", await tapAt(1956.57, ZONE), REP);
    T.eq("Egypt's story, November 1956: Port Said", await tapAt(1956.85, PSAID, 3), "Port Said, held by Britain and France");
    T.eq("Egypt's story, November 1956: Sinai", await tapAt(1956.85, CSINAI), SINAI);
    T.eq("Egypt's story, November 1956: Gaza", await tapAt(1956.85, GAZA, 3), GAZAIL);
    T.eq("Egypt's story, November 1956: Israel's flag beside the caption", flags(), "il.webp");
    T.eq("Egypt's story, 1958: near Aleppo", await tapAt(1958.14, ALEPPO), UAR);
    T.eq("Egypt's story, 1958: Sinai, back with Egypt", await tapAt(1958.14, CSINAI), UAR);
    T.eq("Egypt's story, 1958: Gaza", await tapAt(1958.14, GAZA, 3), GAZAEG);
    T.eq("Egypt's story, 1958: the union's flag beside the caption", flags(), "uar.webp");
    T.eq("Egypt's story, 1961: Cairo", await tapAt(1961.74, CAIRO), UAR61);
    T.check("Egypt's story, 1961: Syria is no longer drawn", !TL.story.data.pieces.some(p => p.f.id === "syria" && TL.holderAt(p.f.properties.held, 1961.74)));
    T.eq("Egypt's story, 1967: Sinai", await tapAt(1967.44, CSINAI), SINAI);
    T.check("…its card tells the land's whole story, past this piece's own years", $("lcMain").textContent.includes("1967–1982 (given back in stages from 1974)"), $("lcMain").textContent.slice(0, 200));
    T.eq("Egypt's story, 1967: Gaza", await tapAt(1967.44, GAZA, 3), GAZAIL);
    T.eq("Egypt's story, 1973: east of the Canal, won back", await tapAt(1973.8, EASTBANK, 3), EG);
    T.eq("Egypt's story, 1973: west of the Canal", await tapAt(1973.8, WESTBANK, 3), "West of the Canal, held by Israel");
    T.eq("Egypt's story, 1973: the passes", await tapAt(1973.8, PASSES, 3), SINAI);
    T.eq("Egypt's story, 1973: Egypt's flag of 1972 and Israel's beside the caption", flags(), "eg-1972.webp il.webp");
    T.eq("Egypt's story, 1975: the passes", await tapAt(1975.68, PASSES, 3), EG);
    T.eq("Egypt's story, 1975: west of the Canal", await tapAt(1975.68, WESTBANK, 3), EG);
    T.eq("Egypt's story, 1975: near El Arish", await tapAt(1975.68, ARISH), SINAI);
    T.eq("Egypt's story, 1980: near El Arish", await tapAt(1980.07, ARISH), EG);
    T.eq("Egypt's story, 1980: near Taba", await tapAt(1980.07, TABA), SINAI);
    T.eq("Egypt's story, 1982: near Taba", await tapAt(1982.0, TABA), EG);
    T.eq("Egypt's story, 1982: Gaza", await tapAt(1982.0, GAZA, 3), GAZAIL);
    const H = TL.story.data.H, gz = ["gaza_eg", "gaza_il"];
    T.check("Egypt's story: the Gaza Strip's holders are hatched, pale and flagless", gz.every(k => H[k] && H[k].hatch && H[k].light && !(H[k].flags || []).some(f => f[1])));
    TL.story.stop(); await T.W(200);
  }
  if (items.some(i => i.id === "colombia")) {
    await TL.story.start("colombia", { play: false });
    const tapAt = async (y, ll, span = 12) => {
      TL.story.go(TL.story.data.stops.findIndex(s => s.y === y), "jump");
      await T.until(() => GG.TimeMachine.year === Math.floor(y), 5000); await T.W(300);
      main.lookAt(ll[0], ll[1], span, false); await T.W(400);
      const p = T.screenOf(ll); T.tap(p[0], p[1]); await T.W(500);
      const c = T.card(); $("lcClose").click(); await T.W(150);
      return c;
    };
    const flags = () => [...$("stCap").querySelectorAll("img.stflag")].map(i => i.src.split("/").pop()).join(" ");
    const BOGOTA = [-74.0, 4.5], CARACAS = [-66.5, 9.6], COAST = [-74.6, 9.6], GUAYANA = [-64.5, 6.5], PANAMA = [-81.0, 8.5];
    const QUITO = [-78.3, -0.8], GUAYAQUIL = [-79.9, -1.6], LOJA = [-79.4, -4.0], MAYNAS = [-76.3, -3.6], CAUCA = [-76.9, 2.2], ZONE = [-79.7, 9.12];
    const FREE = "Held by Bolívar's patriots", GC = "The Republic of Colombia (Gran Colombia)", SPAIN = "Under Spain", GYE = "The Free Province of Guayaquil";
    const NG = "The Republic of New Granada", USC = "The United States of Colombia", COL = "The Republic of Colombia", PST = "The State of Panama (self-governing)";
    T.eq("Colombia's story, 1819: Bogotá after Boyacá", await tapAt(1819.6, BOGOTA), FREE);
    T.eq("Colombia's story, 1819: near Caracas", await tapAt(1819.6, CARACAS), SPAIN);
    T.eq("Colombia's story, 1819: the Caribbean coast", await tapAt(1819.6, COAST), SPAIN);
    T.eq("Colombia's story, 1819: Spain's flag beside the caption", flags(), "es-1785.webp");
    T.eq("Colombia's story, Angostura: Bogotá", await tapAt(1819.96, BOGOTA), GC);
    T.eq("Colombia's story, Angostura: Guayana", await tapAt(1819.96, GUAYANA), GC);
    T.eq("Colombia's story, Angostura: its first flag beside the caption", flags(), "co-1819.webp");
    T.eq("Colombia's story, June 1821: near Caracas", await tapAt(1821.48, CARACAS), GC);
    T.eq("Colombia's story, June 1821: Panama, still Spain's", await tapAt(1821.48, PANAMA, 6), SPAIN);
    T.eq("Colombia's story, November 1821: Panama", await tapAt(1821.91, PANAMA, 6), GC);
    T.eq("Colombia's story, November 1821: its own flag beside the caption", flags(), "co-1821.webp");
    T.eq("Colombia's story, 1822: Quito", await tapAt(1822.42, QUITO), GC);
    T.eq("Colombia's story, 1822: Guayaquil", await tapAt(1822.42, GUAYAQUIL), GYE);
    T.eq("Colombia's story, 1822: Guayaquil's flag beside the caption", flags(), "guayaquil.webp");
    T.eq("Colombia's story, 1822: Maynas", await tapAt(1822.42, MAYNAS), "Jaén and Maynas: claimed by both sides");
    T.eq("Colombia's story, 1824: Guayaquil", await tapAt(1824.94, GUAYAQUIL), GC);
    T.eq("Colombia's story, 1829: Loja", await tapAt(1829.15, LOJA), "Held by Peru's army and navy");
    T.eq("Colombia's story, 1829: Quito", await tapAt(1829.15, QUITO), GC);
    T.eq("Colombia's story, 1829: Peru's flag beside the caption", flags(), "pe-1825.webp");
    T.eq("Colombia's story, 1830: near Caracas", await tapAt(1830.96, CARACAS), "Venezuela");
    T.eq("Colombia's story, 1830: Quito", await tapAt(1830.96, QUITO), "Ecuador");
    T.eq("Colombia's story, 1830: Bogotá", await tapAt(1830.96, BOGOTA), GC);
    T.eq("Colombia's story, 1830: Venezuela's and Ecuador's flags beside the caption", flags(), "ve-1830.webp ec-1830.webp");
    T.eq("Colombia's story, 1831: Popayán", await tapAt(1831.8, CAUCA), "The Cauca, joined to Ecuador");
    T.check("…its card tells the land's whole story, past this piece's own years", $("lcMain").textContent.includes("with Ecuador 1830–1832"), $("lcMain").textContent.slice(0, 200));
    T.eq("Colombia's story, 1831: Panama", await tapAt(1831.8, PANAMA, 6), NG);
    T.eq("Colombia's story, 1840: Panama", await tapAt(1840.88, PANAMA, 6), "The Free State of the Isthmus");
    T.eq("Colombia's story, 1840: Popayán, back in New Granada", await tapAt(1840.88, CAUCA), NG);
    T.eq("Colombia's story, 1840: New Granada's flag of 1834 beside the caption", flags(), "co-1834.webp");
    T.eq("Colombia's story, 1846: Panama", await tapAt(1846.95, PANAMA, 6), NG);
    T.eq("Colombia's story, 1855: Panama", await tapAt(1855.16, PANAMA, 6), PST);
    T.eq("Colombia's story, 1863: Bogotá", await tapAt(1863.35, BOGOTA), USC);
    T.check("…in the State of Cundinamarca", $("lcSub").textContent.startsWith("The State of Cundinamarca"), $("lcSub").textContent);
    T.eq("Colombia's story, 1863: today's flag beside the caption", flags(), "co.webp");
    T.eq("Colombia's story, 1886: Panama", await tapAt(1886.6, PANAMA, 6), COL);
    T.eq("Colombia's story, 1903: Panama", await tapAt(1903.84, PANAMA, 6), "The Republic of Panama");
    T.eq("Colombia's story, 1903: Bogotá", await tapAt(1903.84, BOGOTA), COL);
    T.eq("Colombia's story, 1903: Panama's first flag beside the caption", flags(), "pa-1903.webp");
    T.eq("Colombia's story, 1904: the Canal Zone", await tapAt(1904.0, ZONE, 1.5), "The Panama Canal Zone, run by the US");
    T.eq("Colombia's story, 1904: Panama outside it", await tapAt(1904.0, PANAMA, 6), "The Republic of Panama");
    T.eq("Colombia's story, 1904: today's flag of Panama and the United States' beside the caption", flags(), "pa.webp us-1896.webp");
    const M = TL.story.data.H.maynas;
    T.check("Colombia's story: Jaén and Maynas are hatched, pale and flagless", M && M.hatch && M.light && !(M.flags || []).some(f => f[1]));
    TL.story.stop(); await T.W(200);
  }
  // land the coarse coasts left out, islands above all: in its holder's colour, and tapped as its holder's (tools/storycoast.py)
  const ISLES = {
    korea: [[1953.57, [126.55, 33.38], "South Korea"], [1950.65, [126.55, 33.38], "South Korea"]], // Jeju, never taken by the North
    yemen: [[1948.13, [53.9, 12.5]], [1990.39, [53.9, 12.5]]], // Socotra
    ussr: [[1940.6, [22.5, 58.4]], [1949.7, [155.7, 50.4]]], // Saaremaa; Paramushir, in the Kurils
    turkey: [[1913.7, [27.95, 36.2], "Italy"], [1913.7, [25.5, 37.05], "Greece"]], // Rhodes; Naxos
    germany: [[1941, [-2.58, 49.45]]], germanempire: [[1904, [146.9, -2.1]]], // Guernsey; Manus
    japan: [[1942.45, [92.8, 12.6]]], // the Andamans
  };
  for (const id of Object.keys(ISLES).filter(id => items.some(i => i.id === id))) {
    await TL.story.start(id, { play: false }); TL.story.setPane("short");
    for (const [y, ll, who] of ISLES[id]) {
      const at = TL.story.data.stops.map((s, i) => [Math.abs(s.y - y), i]).sort((a, b) => a[0] - b[0])[0][1];
      TL.story.go(at); await T.until(() => GG.TimeMachine.year === yr(TL.story.data.stops[at]), 5000);
      main.lookAt(ll[0], ll[1], 3, false); await T.W(700);
      const col = () => { main.draw(); const q = T.screenOf(ll); return [...main.ctx.getImageData(Math.round(q[0] * main.dpr), Math.round(q[1] * main.dpr), 1, 1).data].slice(0, 3); };
      const st = GG.TimeMachine.story, { key, paint, draw } = st;
      st.draw = () => {}; const on = col(); st.key = () => "bare"; st.paint = () => {}; const off = col(); Object.assign(st, { key, paint, draw }); main.draw();
      T.check(`${id}, ${TL.story.data.stops[at].y}: the island at ${ll.join(", ")} is in the story's colours`, on.some((v, i) => Math.abs(v - off[i]) > 12), `${on} against ${off}`);
      const p = T.screenOf(ll); T.tap(p[0], p[1]); await T.W(500);
      const k = TL.story.data.pieces.filter(q => TL.holderAt(q.f.properties.held, TL.story.data.stops[at].y) && d3.geoContains(q.f, ll)).map(q => TL.story.data.H[TL.holderAt(q.f.properties.held, TL.story.data.stops[at].y)].n);
      T.check(`…and a tap on it opens its holder's card${who ? ` (${who})` : ""}`, k.includes(T.card()) && (!who || T.card().includes(who)), `${T.card()} (${k})`);
      $("lcClose").click();
    }
    TL.story.stop(); await T.W(200);
  }
  // (the user, 2026-12-25: "a border line stretching out in the sea": Morocco, 1921) while land changes hands the sea stays the sea
  if (items.some(i => i.id === "morocco")) {
    await TL.story.start("morocco", { play: false }); TL.story.go(0); await T.until(() => !TL.story.moving && TL.story.shown === 0, 8000); await T.W(500);
    const spots = cv => { const c = cv.getContext("2d", { willReadFrequently: true }).getImageData(0, 0, cv.width, cv.height), o = []; for (let y = 160; y < cv.height * 0.7; y += 5) for (let x = 4; x < cv.width; x += 5) { const i = 4 * (y * cv.width + x); o.push([c.data[i], c.data[i + 1], c.data[i + 2]]); } return o; };
    TL.story.go(1, "step"); await T.until(() => main.mo, 6000);
    const mo = main.mo, sea = d3.rgb(main.col.sea), is = c => Math.abs(c[0] - sea.r) + Math.abs(c[1] - sea.g) + Math.abs(c[2] - sea.b) < 6;
    const blank = c => c[0] + c[1] + c[2] === 0, N = [mo.n0, mo.n1].map(spots); // (not under the names, which fade)
    const A = spots(mo.old), B = spots(mo.now), at = A.map((c, i) => (is(c) && is(B[i]) && N.every(n => blank(n[i])) ? i : -1)).filter(i => i >= 0); let most = 0;
    for (const x of [0.15, 0.3, 0.45, 0.6, 0.75, 0.9]) { if (main.mo !== mo) break; mo.t0 = performance.now() - x * mo.ms; main.moStep(); const C = spots(main.canvas); most = Math.max(most, at.filter(i => !is(C[i])).length); }
    T.check("Morocco, 1921: no line runs out over the sea as the border moves", at.length > 500 && most <= at.length * 0.002, `${most} of ${at.length} spots`);
    TL.story.stop(); await T.W(200);
  }
  // land too small to see: a ring on it as it changes hands
  if (items.some(i => i.id === "japan")) {
    const rings = () => document.querySelectorAll("#tlPulses i").length, D = async i => { await T.until(() => !TL.story.moving, 8000); TL.story.go(i - 1); await T.until(() => !TL.story.moving && TL.story.shown === i - 1, 8000); await T.W(300); TL.story.go(i, "step"); await T.until(() => rings() || main.mo, 8000); await T.W(100); };
    await TL.story.start("japan", { play: false }); await T.W(500);
    const kurils = TL.story.data.stops.findIndex(s => /Kuril/.test(s.t)), manchuria = TL.story.data.stops.findIndex(s => /Manchukuo/.test(s.t));
    await D(kurils); T.check("Japan: the Kurils, too small to see, get rings", rings() >= 2, rings());
    await T.W(3000); T.eq("…which go by themselves", rings(), 0);
    await D(kurils); document.getElementById("map").dispatchEvent(new PointerEvent("pointerdown", { bubbles: true })); T.eq("…and at once when the map is touched", rings(), 0);
    await D(manchuria); T.eq("Manchukuo is one land: no rings on Tianjin or Qingdao", rings(), 0);
    TL.story.stop(); await T.W(200);
  }
  // …and only there: a ring for each small place that changes hands by itself, none for a scrap of a bigger land's border or a stretch of its shore
  // (2026-12-26: Macau in 1571, the edges of Rome's and Han China's provinces). [the moment, its places]
  const RINGS = {
    qingempire: [[1842.66, [["Hong Kong", 114.2, 22.25]]]], italy: [[1924.2, [["Fiume", 14.42, 45.38]]]], americas: [[1804, [["Trinidad", -61.26, 10.44], ["St Lucia", -60.98, 13.91], ["St Barthélemy", -62.83, 17.91]]]],
    ussr: [[1991.69, [["Nagorno-Karabakh", 46.65, 39.97]]]], mingempire: [[1571, []]], hanempire: [[-59.5, []], [100, []]], romanempire: [[378.6, []], [451.5, []]],
  };
  for (const [id, moments] of Object.entries(RINGS)) {
    if (!items.some(i => i.id === id)) continue;
    await TL.story.start(id, { play: false }); await T.until(() => TL.story.data && TL.story.data.id === id, 8000); await T.W(400);
    for (const [y, places] of moments) {
      const i = TL.story.data.stops.findIndex(s => s.y === y); if (!T.check(`${id}: it still has its moment at ${y}`, i > 0, i)) continue;
      TL.story.go(i - 1); await T.until(() => !TL.story.moving && TL.story.shown === i - 1, 8000); await T.W(300);
      TL.story.go(i, "step"); await T.until(() => main.mo, 8000); // (the rings are there by the time the borders start to move)
      const got = [...document.querySelectorAll("#tlPulses i")].map(e => [parseFloat(e.style.left), parseFloat(e.style.top)]);
      const want = places.map(([n, ...ll]) => { const q = main.projection()(ll); return { n, at: main.copies().map(dx => [q[0] + dx, q[1]]) }; }), by = (w, g) => w.at.some(a => Math.hypot(a[0] - g[0], a[1] - g[1]) < 16);
      const none = want.filter(w => !got.some(g => by(w, g))).map(w => w.n), stray = got.filter(g => !want.some(w => by(w, g))).map(g => (main.lonLatAt(...g) || []).map(v => v.toFixed(2)).join(", "));
      T.check(`${id}, ${y}: ${places.length ? `a ring on ${places.map(q => q[0]).join(" and ")}, and nowhere else` : "no rings: only big lands change"}`, !none.length && !stray.length, `without a ring: ${none.join(", ") || "none"}; rings elsewhere: ${stray.join("; ") || "none"}`);
      await T.until(() => !TL.story.moving, 8000);
    }
    TL.story.stop(); await T.W(200);
  }
  // Germany: the states meet, no bits missing between them (the user, 2026-12-25: "little triangle shapes in the middle")
  if (items.some(i => i.id === "germany")) {
    await TL.story.start("germany", { play: false }); const st = GG.TimeMachine.story, de = GG.debug.main.geo.countries.find(c => c.iso === "DEU").feature, out = [];
    for (const y of [1815, 1866, 1870, 1871, 1914, 1990]) {
      const i = TL.story.data.stops.findIndex(s => Math.floor(s.y) === y); if (i < 0) continue;
      TL.story.go(i); await T.until(() => !TL.story.moving && TL.story.shown === i, 8000); main.lookAt(10.5, 51.2, 10, false); await T.W(700);
      const px = () => { main.draw(); return main.ctx.getImageData(0, 0, main.canvas.width, main.canvas.height); };
      const at = []; for (let y1 = 100; y1 < main.h * 0.7; y1 += 5) for (let x = 5; x < main.w; x += 5) { const ll = main.lonLatAt(x, y1); if (ll && ll[1] < 53.4 && d3.geoContains(de, ll) && main.coastGap(de, x, y1, 12) > 10) at.push(4 * (Math.round(y1 * main.dpr) * main.canvas.width + Math.round(x * main.dpr))); }
      const { key, paint, draw } = st; st.draw = () => {}; const on = px(); st.key = () => "bare" + i; st.paint = () => {}; const off = px(); Object.assign(st, { key, paint, draw }); main.draw();
      const n = at.filter(k => [0, 1, 2].every(j => Math.abs(on.data[k + j] - off.data[k + j]) < 6) && Math.abs(on.data[k] - d3.rgb(main.col.sea).r) > 6).length;
      /* (a few spots on the faint inner lines look bare; with the gaps there were 20 in 1815, 143 in 1870) */ T.info(`Germany ${y}: ${n} of ${at.length} spots bare`); if (at.length < 200 || n > at.length * 0.008) out.push(`${y}: ${n} of ${at.length} spots bare`);
    }
    T.check("Germany's states meet: nothing bare between them", !out.length, out.join("; "));
    TL.story.stop(); await T.W(200);
  }
  // one moment turns into the next: no colour on the map that is in neither, and every moment stays as long
  if (items.some(i => i.id === "austriahungary")) {
    await TL.story.start("austriahungary", { play: false });
    TL.story.setPane("short"); await TL.story.start("austriahungary", { play: false });
    T.eq("a story starts open, whatever the last one was left on", TL.story.pane, "open");
    T.check("no ✕ on its pane: ‹ Menu and the back button leave it", !$("stQuit") && !/✕/.test($("stBar").textContent));
    T.check("no row of continents under the time machine's map", !document.querySelector(".jumpbar") || !document.querySelector(".jumpbar").offsetHeight);
    TL.story.go(3); await T.until(() => GG.TimeMachine.year === 1914, 5000); await T.W(1200);
    const grid = cv => { const c = cv.getContext("2d", { willReadFrequently: true }), o = []; for (let y = 200; y < cv.height * 0.75; y += 23) for (let x = 11; x < cv.width; x += 23) o.push(c.getImageData(x, y, 1, 1).data.slice(0, 3)); return o; };
    TL.story.go(4, "step");
    await T.until(() => main.mo, 6000);
    const mo = main.mo, A = grid(mo.old), B = grid(mo.now); let worst = 0, frames = 0, mid = 0;
    while (main.mo === mo) {
      const C = grid(main.canvas), out = C.filter((c, i) => c.some((v, k) => v < Math.min(A[i][k], B[i][k]) - 14 || v > Math.max(A[i][k], B[i][k]) + 14)).length;
      worst = Math.max(worst, out / C.length); frames++;
      if (C.some((c, i) => c.some((v, k) => Math.abs(v - A[i][k]) > 20 && Math.abs(v - B[i][k]) > 20))) mid++;
      await new Promise(r => requestAnimationFrame(r));
    }
    T.check("a change of borders is a movement: several frames, some of them between the two", frames > 3 && mid > 0, `${frames} frames, ${mid} between`);
    T.check("…and no frame shows colours that are in neither map (but for a few spots under names and the front's line)", worst < 0.03, `${(100 * worst).toFixed(1)}% of the spots at worst`);
    T.check("…it ends on the new map", TL.story.shown === 4);
    TL.story.go(0); await T.W(300);
    const at = []; let was = TL.story.index; TL.story.play(true);
    await T.until(() => { if (TL.story.index !== was) { was = TL.story.index; at.push(performance.now()); } return at.length >= 5; }, 30000);
    TL.story.play(false);
    const each = at.slice(1).map((v, i) => Math.round(v - at[i]));
    // a story picked from the list is seen to play at once (the user, 2026-12-25: it looked as if it had to be paused and played)
    const id0 = TL.story.data.id, p0 = performance.now(); let first = 0; await TL.story.start("germany"); await T.until(() => TL.story.index > 0 && (first = performance.now() - p0), 8000, 20);
    T.check("a story started by itself moves on within 3.5 s, playing", first > 1500 && first < 3500 && TL.story.playing, `${first.toFixed(0)} ms`);
    await TL.story.start(id0, { play: false });
    T.check("Play gives every moment the same time", each.length === 4 && Math.max(...each) - Math.min(...each) < 700, each.join(", "));
    // a drag, a tap on ›, and leaving, in the middle of a change
    TL.story.go(4, "step"); await T.until(() => main.mo, 6000); TL.story.go(5, "step"); await T.until(() => !TL.story.moving, 8000);
    T.check("› in the middle of a change goes on to the next", TL.story.index === 5 && TL.story.shown === 5 && !main.mo);
    TL.story.go(6, "step"); await T.until(() => main.mo, 6000); TL.story.stop(); await T.W(300);
    T.check("leaving in the middle of a change", !TL.story.on && !main.mo);
  }
  // More facts: about the flag, where there's something to say; otherwise no button
  if (items.some(i => i.id === "austriahungary")) {
    let odd = 0, withNote = 0, without = 0;
    await TL.story.start("austriahungary", { play: false });
    for (let i = 0; i < TL.story.data.stops.length; i++) {
      TL.story.go(i); await T.until(() => GG.TimeMachine.year === yr(TL.story.data.stops[i]), 5000); await T.W(150);
      for (const ll of [[16.4, 48.2], [19, 47.5], [14.4, 50.1], [18.4, 43.9], [21, 52.2]]) {
        $("lcClose").click(); const p = T.screenOf(ll); T.tap(p[0], p[1]); await T.W(420);
        if ($("learnCard").hidden) continue;
        const text = $("lcMore").textContent.trim(), btn = !$("lcMoreBtn").hidden; if (btn) withNote++; else without++;
        if (btn !== !!text || (btn && /^(Wikipedia|Flag):/.test(text)) || (!btn && !$("lcLess").hidden)) odd++;
      }
    }
    T.check("a story's card has More facts only when there are some", !odd && without > 0, `${odd} wrong; ${withNote} with, ${without} without`);
    TL.story.stop(); await T.W(200);
  }
  // Play: the first story moves on by itself
  await TL.story.start(items[0].id);
  const d = TL.story.data;
  if (d.stops.length > 1) {
    await T.until(() => TL.story.index >= 1, 12000);
    T.check("Play moves to the next moment by itself", TL.story.index >= 1, TL.story.index);
  }
  $("stPlay").click(); await T.W(100);
  T.check("Play pauses", !TL.story.playing);
  // Play reaches the end and stops there
  if (d.stops.length > 1) {
    TL.story.go(d.stops.length - 2); await T.W(200);
    TL.story.play(true);
    await T.until(() => TL.story.index === d.stops.length - 1 && !TL.story.playing, 20000);
    await T.W(200);
    T.check("Play reaches the last moment and stops", TL.story.index === d.stops.length - 1 && !TL.story.playing && $("stPlay").textContent === "▶", `${TL.story.index} of ${d.stops.length - 1}`);
  }
  TL.story.stop();
  // the time machine's own ‹ Back leaves; a story ends with it
  await TL.story.start(items[0].id, { play: false });
  $("tmExit").click(); await T.W(300);
  T.check("leaving the time machine ends a story", !TL.story.on && $("stBar").hidden);
});
