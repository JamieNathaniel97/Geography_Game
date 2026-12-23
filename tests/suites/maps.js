// One country map (?d=<dataset>&r=<region>), in Learning mode: every part opens its own card from its anchor; names,
// unaccented names and capitals are accepted; capitals have dots; flags load; the tap test (tools/tap_test.js) at the
// whole map and zoomed in, where the detail level loads. Counts, accuracy and the known name and capital quirks of the
// older maps are metrics, compared with tests/baseline.json (they mustn't change without a reason).
T.run(async () => {
  const { $, W, Q } = T, D = Q.get("d"), R = Q.get("r");
  await T.ready();
  const m = GG.debug.main;
  // the UK's county maps open by nation in Learning mode (the whole UK is the nations' map)
  const regions = D === "uk" || D === "ukc" ? ["-eng", "-sco", "-wal", "-ire"].map(s => D + s) : [R];
  const settle = async () => { for (let i = 0, k = ""; i < 40; i++) { await W(60); const n = m.t.x + "," + m.t.y + "," + m.t.k; if (n === k) return; k = n; } };
  const pointOf = c => { const r = m.hits.rings.find(h => h.c === c); if (r) return [r.x, r.y]; return m.projection()(c.anchorLL || d3.geoCentroid(c.feature)); };
  let ok = 0, n = 0; const bad = [];
  for (const reg of regions) {
    await T.start("explore", reg, "flat", D); await W(700);
    if (!T.eq(`the map loads (${reg})`, GG.debug.geo.kind, D)) return;
    // 1. every part's own card from its anchor (its name first: Japan's cards add the Japanese name)
    for (const c of GG.debug.geo.countries.filter(c => m.active(c))) {
      await settle(); const p = pointOf(c); T.tap(p[0], p[1]); await W(150); n++;
      // (a part that's a disputed area, or inside one: the dispute's card, with a link to the part's: Crimea, Guyana's west)
      const viaDispute = $("lcSub").textContent === "Disputed territory" && ($("dspUnder") || {}).textContent === c.name + "'s card ›";
      if (T.card() === c.name || T.card().startsWith(c.name + " ") || viaDispute) ok++; else bad.push(c.name + " > " + T.card());
    }
  }
  const g = GG.debug.geo;
  T.metric("parts", g.countries.length);
  // what's on screen (the user, 2026-12-22: Temotu's box covered the foot of Makira and ran off the screen, and lay
  // behind the card): each inset's box is wholly in the starting view and covers no other part; and with a card open,
  // all its facts showing, the map can be moved up until every part is clear of it, and goes back once it's closed
  {
    if (!$("learnCard").hidden) $("lcClose").click();
    m.moving = false; m.sel.interrupt(); m.world(false); m.draw(); await settle(); await W(250);
    const P = m.projection(), path = d3.geoPath(P), act = g.countries.filter(c => m.active(c));
    const boxOf = ring => { const q = ring.map(p => P(p)), x = q.map(p => p[0]), y = q.map(p => p[1]); return [Math.min(...x), Math.min(...y), Math.max(...x), Math.max(...y)]; };
    const sq = [...act.flatMap(c => [c.shape, ...(c.isles || [])].filter(s => s && s.square).map(s => ({ c, b: boxOf(s.ring) }))), ...(g.frames || []).map(f => ({ c: null, b: boxOf(f) }))];
    const off = sq.filter(({ b }) => b[0] < -1 || b[2] > m.w + 1 || b[1] < -1 || b[3] > m.h + 1).map(({ c, b }) => `${c ? c.name : "frame"} ${b.map(Math.round)}`);
    T.check(`the insets' boxes are wholly in the starting view (${sq.length})`, !off.length, off.join(" | "));
    const over = [];
    for (const { c, b } of sq) if (c) for (const f of g.f50) {
      if (!f.c || f.c === c || !m.active(f.c)) continue;
      const own = sq.some(o => o.c === f.c && o.b.every((v, i) => Math.abs(v - b[i]) < 1)); // (two parts sharing a box: Palau's Sonsorol and Hatohobei)
      let n = 0; const walk = a => { if (typeof a[0] !== "number") { a.forEach(walk); return; } const p = P(a); if (p && p[0] > b[0] && p[0] < b[2] && p[1] > b[1] && p[1] < b[3]) n++; };
      if (!own) walk(f.geometry.coordinates);
      if (n) over.push(`${c.name}'s over ${f.c.name}`);
    }
    T.check("and cover no other part", !over.length, over.join(", "));
    // north is up (Costa Rica, the Dominican Republic, Guatemala, Honduras and Panama were upside down: a longitude's sign)
    const ll = m.lonLatAt(m.w / 2, m.h / 2), a = P(ll), u = P([ll[0], ll[1] + 0.02]);
    T.check("north is up", u[1] < a[1] && Math.abs(u[0] - a[0]) < (a[1] - u[1]), `${(Math.atan2(u[0] - a[0], a[1] - u[1]) * 180 / Math.PI).toFixed(0)}°`);
    if (D === "mh") { // Wake Island, which the Marshall Islands claim: its ring wholly in the starting view
      const p = P([166.642, 19.287]);
      T.check("Wake Island is in the starting view", p[0] > 12 && p[0] < m.w - 12 && p[1] > 12, p.map(Math.round).join(", "));
    }
    const R = m.reachBox(); // the country's own disputed areas near the map's edge: the map can be moved to all of them
    if (R) {
      const t0 = m.t, far = [];
      for (const [dx, dy] of [[4000, 0], [-4000, 0], [0, 4000], [0, -4000]]) {
        const t = m.constrain(t0.translate(dx / t0.k, dy / t0.k), [[0, 0], [m.w, m.h]], m.zoom.translateExtent());
        if (dx > 0 && t.applyX(R[0][0]) < 0) far.push("west"); if (dx < 0 && t.applyX(R[1][0]) > m.w) far.push("east");
        if (dy > 0 && t.applyY(R[0][1]) < 0) far.push("north"); if (dy < 0 && t.applyY(R[1][1]) > m.h) far.push("south");
      }
      T.check("its own disputed areas can all be moved into view", !far.length, far.join(", "));
    }
    if (m.mode === "flat" && !m.crop) {
      const low = act.reduce((a, c) => { const y = path.bounds(c.feature)[1][1]; return y > a.y ? { c, y } : a; }, { y: -1e9 });
      const start = { x: m.t.x, y: m.t.y }, p = pointOf(low.c);
      T.tap(p[0], p[1]); await W(200);
      if (!$("learnCard").hidden && !$("lcMoreBtn").hidden) $("lcMoreBtn").click();
      await W(300);
      const top = () => $("learnCard").getBoundingClientRect().top - m.canvas.getBoundingClientRect().top;
      if (T.check(`a card opens for the southernmost part (${low.c.name})`, !$("learnCard").hidden)) {
        m.sel.call(m.zoom.translateBy, 0, -3000 / m.t.k); m.draw();
        const y = d3.geoPath(m.projection()).bounds(low.c.feature)[1][1];
        T.check("the map moves up clear of the card", y <= top() + 1, `${low.c.name} ends at ${y.toFixed(0)}, the card starts at ${top().toFixed(0)}`);
        await W(250); $("lcClose").click(); await W(700);
        const rest = m.constrain(m.t, [[0, 0], [m.w, m.h]], m.zoom.translateExtent()); // (its usual limits: a tall map can rest a little higher)
        T.check("and goes back once it's closed", !m.cover && Math.abs(m.t.x - rest.x) < 1 && Math.abs(m.t.y - rest.y) < 1,
          `${(m.t.x - start.x).toFixed(1)}, ${(m.t.y - start.y).toFixed(1)} from the start`);
        m.sel.interrupt(); m.sel.call(m.zoom.transform, d3.zoomIdentity.translate(start.x, start.y).scale(m.t.k)); m.draw(); await W(250); // (as it was, for the tests below)
      }
    }
  }
  // (by design: the middle of a small part's circle counts as the small part, and the City of London's circle is at
  // Greater London's middle. Arkhangelsk Oblast has no anchor in the data, and the middle of its whole shape, pulled
  // north-east by Novaya Zemlya and Franz Josef Land, is on the coast just inside Nenets: the taps landed on it only
  // while they were rounded down to whole pixels)
  const KNOWN = ["Greater London > City of London", "Arkhangelsk Oblast > Nenets"];
  const unexpected = bad.filter(b => !KNOWN.includes(b));
  T.check("every part opens its own card", !unexpected.length, unexpected.slice(0, 8).join(", "));
  if (bad.length > unexpected.length) T.info("known: " + bad.filter(b => KNOWN.includes(b)).join(", "));
  T.metric("parts opening their card", ok);
  // a disputed area that isn't a part (Kosovo on Serbia's map, Guantánamo Bay on Cuba's, Transnistria on Moldova's): a tap on it opens its own dispute card
  const DSP0 = { rs: [[21.0, 42.55], "Kosovo"], cu: [[-75.13, 19.93], "Guantánamo Bay"], ve: [[-59.5, 5.5], "Guayana Esequiba"], np: [[80.95, 30.215], "Kalapani (near Om Parvat)"], tz: [[34.62, -10.7], "Lake Malawi (northern part)"], md: [[29.62, 46.86], "Transnistria"], ht: [[-75.02, 18.40], "Navassa Island"],
    sd: [[[35.6, 22.5], "Hala'ib Triangle"], [[28.4, 9.6], "Abyei"]], ss: [[28.43, 9.66], "Abyei"], km: [[45.147, -12.825], "Mayotte"], lb: [[35.688, 33.3], "Shebaa Farms"], sy: [[35.729, 33.034], "Golan Heights"],
    sr: [[-57.394, 2.430], "Tigri Area (New River Triangle)"],
    bz: [[-88.288, 16.129], "Sapodilla Cayes"],
    vu: [[171.73, -22.374], "Matthew and Hunter Islands"],
    cy: [[[33.81, 35.344], "Northern Cyprus"], [[32.931, 35.085], "Cyprus UN buffer zone"]],
    il: [[[35.267, 32.159], "West Bank"], [[34.40, 31.45], "Gaza Strip"], [[35.744, 32.958], "Golan Heights"]],
    sd: [[[35.6, 22.5], "Hala'ib Triangle"], [[28.4, 9.6], "Abyei"]],
    ge: [[[41.2, 43.0], "Abkhazia"], [[44.0, 42.35], "South Ossetia"]] }[D];
  // a grey area with its own card that isn't disputed (Cyprus's UK bases, v28): the card says whose it is
  for (const G of { cy: [[[32.936, 34.637], "Akrotiri"], [[33.76, 35.026], "Dhekelia"]] }[D] || []) {
    m.sel.call(m.zoom.transform, d3.zoomIdentity); m.draw();
    await settle(); const p = m.projection()(G[0]); T.tap(p[0], p[1]); await W(300);
    T.check(`a tap on ${G[1]} opens its card (whose it is)`, T.card() === G[1] && $("lcSub").textContent === "Territory", T.card() + " · " + $("lcSub").textContent);
    T.check(`${G[1]} isn't one of the parts`, !GG.debug.geo.countries.some(c => c.name === G[1]));
    if (!$("learnCard").hidden) $("lcClose").click();
  }
  // a dispute inside a part (governed by this country): the dispute's own card, only it highlighted, with a link to the
  // part's card (Bhutan's Doklam; the user, 2026-12-14: not the part's card with the dispute added)
  const DSPIN = { bt: [[89.086, 27.57], "Haa", "Doklam (Chumbi salient)"], gy: [[-60.0, 6.0], "Cuyuni-Mazaruni", "Guayana Esequiba"] }[D];
  if (DSPIN) {
    m.sel.call(m.zoom.transform, d3.zoomIdentity); m.draw();
    await settle(); const p = m.projection()(DSPIN[0]); T.tap(p[0], p[1]); await W(300);
    T.check(`a tap on ${DSPIN[2]} opens its own card, with a link to ${DSPIN[1]}'s`, T.card() === DSPIN[2] && $("lcSub").textContent === "Disputed territory"
      && ($("dspUnder") || {}).textContent === DSPIN[1] + "'s card ›", T.card() + " · " + (($("dspUnder") || {}).textContent || "no link"));
    T.check("…and only the disputed area is highlighted", !!m.selDispute && !Object.keys(GG.debug.quiz().state || {}).length);
    if ($("dspUnder")) { $("dspUnder").click(); await W(300); T.eq(`…the link opens ${DSPIN[1]}'s card`, T.card(), DSPIN[1]); }
    if (!$("learnCard").hidden) $("lcClose").click();
  }
  for (const DSP of !DSP0 ? [] : Array.isArray(DSP0[0][0]) ? DSP0 : [DSP0]) {
    if (!$("learnCard").hidden) $("lcClose").click();
    await settle(); const p = m.projection()(DSP[0]); T.tap(p[0], p[1]); await W(300);
    T.check(`a tap on ${DSP[1]} opens its dispute card`, T.card() === DSP[1] && $("lcSub").textContent === "Disputed territory", T.card() + " · " + $("lcSub").textContent);
    T.check(`${DSP[1]} isn't one of the parts`, !GG.debug.geo.countries.some(c => c.name === DSP[1]));
    if (!$("learnCard").hidden) $("lcClose").click();
  }
  // a tap on a particular spot opens a particular part (Cocos Island's inset frame for Puntarenas, the Bay Islands' oval...)
  const SPOTS = { cr: [[[-86.75, 8.43], "Puntarenas"]], hn: [[[-86.15, 16.12], "Bay Islands"]], do: [[[-69.93, 18.47], "National District"], [[-69.75, 18.6], "Santo Domingo"]],
    mz: [[[32.58, -25.92], "Maputo City"], [[32.3, -25.5], "Maputo Province"]],
    mn: [[[106.92, 47.92], "Ulaanbaatar"]], ao: [[[12.4, -5.0], "Cabinda"], [[13.7, -9.6], "Icolo e Bengo"]],
    la: [[[102.6, 17.97], "Vientiane Prefecture"]], af: [[[69.6, 35.35], "Panjshir"], [[66.0, 33.8], "Daykundi"], [[69.3, 33.6], "Paktia"]],
    py: [[[-57.6, -25.29], "Asunción"]], ni: [[[-82.98, 12.32], "South Caribbean Coast"]],
    zw: [[[31.05, -17.83], "Harare"], [[28.58, -20.15], "Bulawayo"]], rw: [[[30.06, -1.95], "Kigali"]], ml: [[[-8.0, 12.64], "Bamako"]],
    ne: [[[2.11, 13.52], "Niamey"]],
    sc: [[[55.492, -4.686], "Mahé"], [[55.735, -4.324], "Praslin"], [[55.838, -4.355], "La Digue and Inner Islands"], [[55.232, -4.488], "La Digue and Inner Islands"], [[54.855, -5.332], "Outer Islands"], [[55.668, -3.807], "Outer Islands"]],
    mu: [[[57.515, -20.169], "Port Louis"], [[58.256, -20.299], "Rodrigues"], [[57.078, -18.832], "Agaléga"], [[58.246, -18.741], "Cargados Carajos"]],
    cv: [[[-25.18, 17.062], "Santo Antão"], [[-24.981, 16.856], "São Vicente"], [[-24.756, 16.768], "Santa Luzia"], [[-24.103, 16.584], "São Nicolau"], [[-22.943, 16.73], "Sal"], [[-22.803, 16.113], "Boa Vista"], [[-23.18, 15.227], "Maio"], [[-23.643, 15.121], "Santiago"], [[-24.41, 14.938], "Fogo"], [[-24.719, 14.854], "Brava"]],
    km: [[[43.315, -11.649], "Grande Comore"], [[44.419, -12.226], "Anjouan"], [[43.711, -12.303], "Mohéli"]],
    st: [[[6.722, 0.345], "Água Grande"], [[7.393, 1.618], "Príncipe"], [[6.599, 0.147], "Caué"]],
    so: [[[45.378, 2.077], "Banaadir"]],
    ss: [[[31.46, 4.89], "Central Equatoria"], [[33.58, 6.71], "Greater Pibor"], [[30.1, 9.8], "Ruweng"]],
    mw: [[[34.73, -12.07], "Likoma"], [[34.62, -12.02], "Likoma"]],
    dj: [[[43.045, 11.56], "Djibouti"]],
    cf: [[[18.56, 4.37], "Bangui"]],
    cg: [[[15.285, -4.237], "Brazzaville"], [[12.016, -4.83], "Pointe-Noire"]],
    gq: [[[8.78, 3.70], "Bioko Norte"], [[8.6, 3.4], "Bioko Sur"], [[9.33, 0.93], "Litoral"], [[7.7, 0.4], "Annobón"], [[10.8, 1.6], "Djibloho"]],
    sl: [[[-13.238, 8.435], "Western Area Urban"], [[-13.066, 8.332], "Western Area Rural"], [[-11.0, 9.46], "Falaba"]],
    gn: [[[-13.56, 9.62], "Conakry"]],
    gw: [[[-15.61, 11.89], "Bissau"], [[-16.12, 11.12], "Bolama"], [[-15.73, 11.24], "Bolama"]],
    gm: [[[-16.595, 13.46], "Banjul"], [[-16.68, 13.44], "Kanifing"]],
    lr: [[[-10.58, 6.53], "Montserrado"]],
    bj: [[[2.43, 6.37], "Littoral"]],
    bf: [[[-1.54, 12.37], "Kadiogo"]],
    td: [[[15.05, 12.12], "N'Djamena"]],
    lb: [[[35.505, 33.885], "Beirut"], [[35.6, 33.75], "Mount Lebanon"], [[35.65, 34.0], "Keserwan-Jbeil"]],
    sy: [[[36.29, 33.51], "Damascus"], [[36.6, 33.4], "Rif Dimashq"], [[35.85, 33.1], "Quneitra"], [[37.2, 36.2], "Aleppo"]],
    ye: [[[51.97, 13.71], "Socotra"], [[44.21, 15.36], "Sanaa City"], [[44.6, 15.6], "Sanaa"], [[45.0, 12.85], "Aden"]],
    il: [[[34.78, 32.08], "Tel Aviv"], [[35.1, 31.75], "Jerusalem"], [[34.9, 30.5], "Southern"]],
    ps: [[[34.46, 31.51], "Gaza"], [[34.30, 31.34], "Khan Yunis"], [[35.33, 31.803], "Jerusalem"], [[35.1, 31.5], "Hebron"]],
    bt: [[[89.64, 27.47], "Thimphu"], [[89.35, 27.5], "Paro"], [[90.2, 28.21], "Gasa"]],
    tl: [[[124.3, -9.3], "Oecusse"], [[125.6, -8.24], "Atauro"], [[125.57, -8.58], "Dili"], [[127.0, -8.5], "Lautém"]],
    tj: [[[68.78, 38.56], "Dushanbe"], [[70.592, 39.831], "Sughd"], [[72.5, 38.0], "Gorno-Badakhshan"], [[70.0, 39.0], "Districts of Republican Subordination"]],
    tm: [[[58.38, 37.95], "Ashgabat"], [[59.5, 38.8], "Ahal"], [[55.0, 40.0], "Balkan"], [[59.6, 41.5], "Daşoguz"]],
    kp: [[[125.75, 39.03], "Pyongyang"], [[125.3, 38.75], "Nampo"], [[126.5, 38.0], "Kaesong"], [[130.4, 42.3], "Rason"]],
    lu: [[[6.13, 49.61], "Luxembourg"], [[6.15, 49.93], "Vianden"], [[5.98, 49.50], "Esch-sur-Alzette"]],
    mt: [[[14.336, 36.012], "Gozo"], [[14.512, 35.897], "Port"], [[14.49, 35.912], "Eastern"], [[14.40, 35.855], "Western"]],
    me: [[[19.26, 42.44], "Podgorica"], [[18.70, 42.43], "Tivat"], [[18.77, 42.42], "Kotor"], [[19.23, 42.33], "Zeta"]],
    xk: [[[21.17, 42.66], "Pristina"], [[20.74, 42.21], "Prizren"], [[20.87, 42.95], "Mitrovica"]],
    cy: [[[33.37, 35.10], "Nicosia"], [[33.0, 34.75], "Limassol"], [[33.98, 35.03], "Famagusta"]],
    li: [[[9.521, 47.141], "Vaduz"], [[9.536, 47.24], "Schellenberg"], [[9.545, 47.185], "Planken"]],
    ad: [[[1.522, 42.507], "Andorra la Vella"], [[1.55, 42.505], "Escaldes-Engordany"], [[1.65, 42.58], "Canillo"]],
    sm: [[[12.4396, 43.93], "City of San Marino"], [[12.4731, 43.971], "Serravalle"], [[12.477, 43.9185], "Montegiardino"]],
    bh: [[[50.77, 25.66], "Southern"], [[50.586, 26.223], "Capital"], [[50.611, 26.257], "Muharraq"], [[50.50, 26.15], "Northern"]],
    qa: [[[51.53, 25.29], "Doha"], [[51.2, 26.0], "Al Shamal"], [[51.0, 25.3], "Al-Shahaniya"]],
    bn: [[[115.15, 4.55], "Temburong"], [[114.94, 4.89], "Brunei-Muara"], [[114.4, 4.4], "Belait"]],
    sg: [[[103.852, 1.287], "Central"], [[103.945, 1.353], "East"], [[103.786, 1.437], "North"], [[103.70, 1.34], "West"]],
    mv: [[[73.52, 4.62], "Kaafu"], [[73.509, 4.175], "Malé"], [[73.17, -0.635], "Addu"], [[72.995, 5.115], "Baa"], [[73.44, -0.29], "Gnaviyani"]],
    mc: [[[7.4240, 43.7344], "La Condamine"], [[7.4178, 43.7282], "Fontvieille"], [[7.4147, 43.7319], "Jardin Exotique"], [[7.4318, 43.7447], "Larvotto"], [[7.4275, 43.7416], "Monte-Carlo"], [[7.4178, 43.7366], "Les Moneghetti"], [[7.4227, 43.7313], "Monaco-Ville"], [[7.4332, 43.7488], "La Rousse"]],
    va: [[[12.45371, 41.90219], "St Peter's Basilica"], [[12.45736, 41.90223], "St Peter's Square"], [[12.45574, 41.90328], "Apostolic Palace"], [[12.45439, 41.90293], "Sistine Chapel"], [[12.45466, 41.90492], "Vatican Museums"], [[12.45124, 41.90234], "Governorate Palace"], [[12.45251, 41.90414], "Casina Pio IV"], [[12.45126, 41.90091], "Vatican railway station"], [[12.44967, 41.90238], "Pontifical Ethiopian College"], [[12.45145, 41.90376], "Vatican Gardens and grounds"]],
    sr: [[[-55.2, 5.83], "Paramaribo"], [[-55.0, 3.0], "Sipaliwini"], [[-55.25, 5.70], "Wanica"]],
    gy: [[[-60.0, 6.0], "Cuyuni-Mazaruni"], [[-59.3, 5.0], "Potaro-Siparuni"], [[-58.15, 6.80], "Demerara-Mahaica"], [[-59.5, 3.0], "Upper Takutu-Upper Essequibo"]],
    bz: [[[-88.2, 17.5], "Belize"], [[-88.95, 16.3], "Toledo"], [[-87.95, 17.92], "Belize"], [[-88.4, 18.3], "Corozal"]],
    jm: [[[-76.79, 17.97], "Kingston"], [[-76.75, 18.06], "Saint Andrew"], [[-77.92, 18.45], "Saint James"]],
    tt: [[[-61.51, 10.66], "Port of Spain"], [[-61.28, 10.635], "Arima"], [[-61.46, 10.28], "San Fernando"], [[-60.7, 11.25], "Tobago"]],
    bs: [[[-77.34, 25.06], "New Providence"], [[-76.635, 25.5], "Harbour Island"], [[-76.815, 25.52], "Spanish Wells"], [[-79.27, 25.7], "Bimini"], [[-74.84, 23.67], "Rum Cay"], [[-74.48, 24.05], "San Salvador"], [[-75.7, 22.4], "Ragged Island"], [[-73.0, 22.38], "Mayaguana"], [[-77.8, 25.6], "Berry Islands"], [[-73.95, 22.35], "Acklins"], [[-74.2, 22.75], "Crooked Island"]],
    bb: [[[-59.5517, 13.2135], "Saint Joseph"], [[-59.5808, 13.2625], "Saint Andrew"], [[-59.6288, 13.2595], "Saint Peter"], [[-59.6150, 13.3075], "Saint Lucy"], [[-59.6348, 13.1865], "Saint James"], [[-59.6061, 13.1265], "Saint Michael"], [[-59.5339, 13.0895], "Christ Church"], [[-59.4700, 13.1375], "Saint Philip"], [[-59.5046, 13.1770], "Saint John"], [[-59.5452, 13.1375], "Saint George"], [[-59.5897, 13.1865], "Saint Thomas"]],
    gd: [[[-61.7214, 12.0545], "Saint George"], [[-61.6609, 12.0555], "Saint David"], [[-61.6482, 12.1245], "Saint Andrew"], [[-61.6369, 12.2070], "Saint Patrick"], [[-61.6830, 12.1920], "Saint Mark"], [[-61.7033, 12.1425], "Saint John"], [[-61.4414, 12.4875], "Carriacou and Petite Martinique"], [[-61.45, 12.48], "Carriacou and Petite Martinique"]],
    dm: [[[-61.3095, 15.2640], "Saint Patrick"], [[-61.2934, 15.4220], "Saint David"], [[-61.3566, 15.5480], "Saint Andrew"], [[-61.4408, 15.5705], "Saint John"], [[-61.4406, 15.4985], "Saint Peter"], [[-61.3824, 15.4410], "Saint Joseph"], [[-61.3673, 15.3660], "Saint Paul"], [[-61.3508, 15.3040], "Saint George"], [[-61.3648, 15.2490], "Saint Luke"], [[-61.3622, 15.2245], "Saint Mark"]],
    lc: [[[-61.0070, 13.9130], "Anse la Raye"], [[-61.0285, 13.8950], "Canaries"], [[-60.9918, 13.9600], "Castries"], [[-61.0380, 13.8045], "Choiseul"], [[-60.9241, 13.9185], "Dennery"], [[-60.9284, 14.0340], "Gros Islet"], [[-61.0036, 13.7900], "Laborie"], [[-60.9390, 13.8280], "Micoud"], [[-61.0302, 13.8485], "Soufrière"], [[-60.9591, 13.7770], "Vieux Fort"]],
    vc: [[[-61.2306, 13.0135], "Grenadines"], [[-61.2282, 13.2025], "Saint Andrew"], [[-61.1892, 13.1715], "Saint George"], [[-61.1478, 13.2825], "Charlotte"], [[-61.2020, 13.3200], "Saint David"], [[-61.2533, 13.2250], "Saint Patrick"], [[-61.3, 12.7], "Grenadines"]],
    kn: [[[-62.6068, 17.1355], "Saint Paul Charlestown"], [[-62.5937, 17.1160], "Saint John Figtree"], [[-62.5554, 17.1255], "Saint George Gingerland"], [[-62.5660, 17.1695], "Saint James Windward"], [[-62.6048, 17.1610], "Saint Thomas Lowland"], [[-62.8366, 17.3885], "Saint Paul Capisterre"], [[-62.8348, 17.3575], "Saint Anne Sandy Point"], [[-62.7980, 17.3335], "Saint Thomas Middle Island"], [[-62.7486, 17.3115], "Trinity Palmetto Point"], [[-62.6701, 17.2700], "Saint George Basseterre"], [[-62.7085, 17.3200], "Saint Peter Basseterre"], [[-62.7270, 17.3490], "Saint Mary Cayon"], [[-62.7609, 17.3575], "Christ Church Nichola Town"], [[-62.7945, 17.3835], "Saint John Capisterre"]],
    ag: [[[-61.7716, 17.0305], "Saint Paul"], [[-61.7074, 17.0660], "Saint Philip"], [[-61.7430, 17.1040], "Saint Peter"], [[-61.7821, 17.1195], "Saint George"], [[-61.8420, 17.1060], "Saint John"], [[-61.8575, 17.0540], "Saint Mary"], [[-61.7815, 17.6380], "Barbuda"], [[-62.3452, 16.9360], "Redonda"], [[-61.8, 17.63], "Barbuda"], [[-62.345, 16.94], "Redonda"]],
    ws: [[[-172.3177, -13.5260], "Gaga'emauga"], [[-172.5143, -13.5610], "Gaga'ifomauga"], [[-172.7023, -13.5535], "Vaisigano"], [[-172.6221, -13.6415], "Satupa'itea"], [[-172.4807, -13.7190], "Palauli"], [[-172.2364, -13.6740], "Fa'asaleleaga"], [[-171.6261, -13.9495], "Atua"], [[-171.5401, -13.9590], "Va'a-o-Fonoti"], [[-171.7541, -13.9185], "Tuamasaga"], [[-171.9242, -13.8900], "A'ana"], [[-172.0160, -13.8720], "Aiga-i-le-Tai"]],
    to: [[[-175.2, -21.15], "Tongatapu"], [[-174.0, -18.65], "Vava'u"], [[-174.4, -19.8], "Ha'apai"], [[-174.95, -21.38], "'Eua"], [[-175.63, -15.6], "Niuas"], [[-173.8, -15.95], "Niuas"]],
    vu: [[[168.35, -17.65], "Shefa"], [[169.3, -19.5], "Tafea"], [[167.1, -15.4], "Sanma"], [[167.6, -13.9], "Torba"]],
    sb: [[[159.95, -9.435], "Honiara"], [[160.1, -9.7], "Guadalcanal"], [[162.6, -11.6], "Temotu"], [[160.9, -8.8], "Malaita"], [[160.3, -11.65], "Rennell and Bellona"]],
    fj: [[[178.44, -18.13], "Rewa"], [[179.3, -16.62], "Cakaudrove"], [[180.1, -16.85], "Cakaudrove"], [[179.39, -16.45], "Macuata"], [[181.2, -18.25], "Lau"], [[181.3, -19.2], "Lau"], [[179.05, -17.75], "Lomaiviti"], [[177.3, -15.95], "Rotuma"], [[177.6, -17.6], "Ba"]],
    nr: [[[166.9400, -0.5458], "Meneng"], [[166.9269, -0.5354], "Buada"], [[166.9441, -0.5313], "Anibare"], [[166.9530, -0.5185], "Ijuw"], [[166.9513, -0.5135], "Anabar"], [[166.9438, -0.5111], "Anetan"], [[166.9375, -0.5120], "Ewa"], [[166.9321, -0.5161], "Baiti"], [[166.9309, -0.5209], "Uaboe"], [[166.9265, -0.5233], "Nibok"], [[166.9173, -0.5260], "Denigomodu"], [[166.9135, -0.5356], "Aiwo"], [[166.9223, -0.5476], "Yaren"], [[166.9173, -0.5429], "Boe"]],
    tv: [[[179.19, -8.5], "Funafuti"], [[176.32, -6.29], "Nanumanga"], [[176.1, -5.67], "Nanumea"], [[179.51, -10.77], "Niulakita"], [[177.34, -6.1], "Niutao"], [[177.16, -7.24], "Nui"], [[178.38, -8.05], "Nukufetau"], [[179.84, -9.4], "Nukulaelae"], [[178.68, -7.48], "Vaitupu"]],
    pw: [[[134.2607, 7.0270], "Peleliu"], [[134.4441, 7.2695], "Koror"], [[134.5595, 7.5315], "Ngeremlengui"], [[134.5352, 7.4765], "Ngatpang"], [[134.5306, 7.4350], "Aimeliik"], [[134.5558, 7.3945], "Airai"], [[134.5934, 7.4580], "Ngchesar"], [[134.6135, 7.5180], "Melekeok"], [[134.6325, 7.5650], "Ngiwal"], [[134.6496, 7.6340], "Ngaraard"], [[134.6402, 7.7080], "Ngarchelong"], [[134.5884, 7.5950], "Ngardmau"], [[133.5426, 7.1115], "Hatohobei"], [[133.7753, 7.6080], "Sonsorol"], [[134.1577, 6.9140], "Angaur"], [[134.7073, 8.0685], "Kayangel"]],
    fm: [[[138.13, 9.52], "Yap"], [[151.8, 7.4], "Chuuk"], [[158.22, 6.88], "Pohnpei"], [[162.97, 5.32], "Kosrae"], [[154.78, 1.07], "Pohnpei"]],
    mh: [[[167.28, 9.06], "Kwajalein"], [[165.55, 11.58], "Bikini and Kili"], [[166.87, 11.16], "Rongelap"], [[169.15, 9.93], "Likiep"], [[167.38, 8.31], "Lib"], [[168.22, 7.96], "Namu"], [[168.76, 7.44], "Ailinglaplap"], [[169.92, 10.34], "Ailuk"], [[171.74, 7.11], "Arno"], [[171.16, 8.31], "Aur"], [[168.71, 4.61], "Ebon"], [[161.65, 10.72], "Enewetak"], [[168.98, 7.76], "Jabat"], [[166.25, 8.94], "Lae"], [[171.21, 7.11], "Majuro"], [[170.87, 10.28], "Mejit"], [[168.11, 5.62], "Namdrik"], [[165.76, 8.93], "Ujae"], [[169.41, 12.92], "Utirik"], [[166.01, 10.1], "Wotho"], [[169.57, 6.02], "Jaluit"], [[171.94, 6.05], "Mili"], [[171.04, 8.8], "Maloelap"], [[170.24, 9.45], "Wotje"]],
    ki: [[[173.0, 1.4], "Gilbert Islands"], [[169.53, -0.86], "Gilbert Islands"], [[187.6, -3.6], "Phoenix Islands"], [[202.5, 1.9], "Line Islands"], [[200.6, 3.9], "Line Islands"]],
    ly: [[[13.49, 32.63], "Tripoli"], [[13.03, 32.51], "Jafara"], [[12.63, 32.55], "Zawiya"]],
    mr: [[[-15.99, 18.12], "Nouakchott-Ouest"], [[-15.92, 18.10], "Nouakchott-Nord"], [[-15.97, 18.01], "Nouakchott-Sud"]],
    pg: [[[147.18, -9.44], "National Capital District"], [[147.0, -2.08], "Manus"], [[151.4, -3.4], "New Ireland"], [[152.0, -4.6], "East New Britain"], [[150.1, -5.7], "West New Britain"], [[155.3, -6.3], "Bougainville"], [[151.0, -8.6], "Milne Bay"]], tw: [[[118.35, 24.45], "Kinmen County"], [[119.95, 26.16], "Lienchiang County"], [[120.49, 26.37], "Lienchiang County"], [[119.58, 23.57], "Penghu County"], [[120.97, 24.8], "Hsinchu City"]] }[D] || [];
  for (const [ll, want] of SPOTS) {
    if (!$("learnCard").hidden) $("lcClose").click();
    await settle(); const p = m.projection()(ll); T.tap(p[0], p[1]); await W(300);
    // (inside a disputed area: the dispute's card, with a link to the part's: Guyana's west, Bhutan's Gasa)
    const viaDispute = $("lcSub").textContent === "Disputed territory" && ($("dspUnder") || {}).textContent === want + "'s card ›";
    T.check(`a tap at ${ll.join(", ")} opens ${want}${viaDispute ? " (through its disputed area's card)" : ""}`, T.card() === want || viaDispute, T.card());
    if (!$("learnCard").hidden) $("lcClose").click();
  }
  // a tap on a neighbour inside the map (the Gambia in Senegal) opens none of the parts
  const NOTS = { sn: [[[-15.4, 13.45], "the Gambia"]], kg: [[[71.09, 40.0], "Sokh (Uzbekistan)"], [[71.73, 39.94], "Shakhimardan (Uzbekistan)"], [[70.58, 39.86], "Vorukh (Tajikistan)"]] }[D] || [];
  for (const NOT of NOTS) {
    if (!$("learnCard").hidden) $("lcClose").click();
    await settle(); const p = m.projection()(NOT[0]); T.tap(p[0], p[1]); await W(300);
    const got = $("learnCard").hidden ? "" : T.card();
    T.check(`a tap on ${NOT[1]} opens none of the parts`, !GG.debug.geo.countries.some(c => c.name === got), got || "(no card)");
    if (!$("learnCard").hidden) $("lcClose").click();
  }
  // 2. names: each part's names, unaccented names and capitals are accepted; the old maps' known cross-matches are a metric
  const fold = s => s.normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/ł/g, "l").replace(/Ł/g, "L");
  const nBad = [], cross = [];
  for (const c of g.countries) {
    for (const s of c.names) { if (!GG.nameMatches(c, s)) nBad.push(`${c.name}: ${s}`); if (!GG.nameMatches(c, fold(s))) nBad.push(`${c.name} unaccented: ${fold(s)}`); }
    for (const s of c.capitals) { if (!GG.nameMatches(c, s, "capitals")) nBad.push(`${c.name} capital: ${s}`); if (!GG.nameMatches(c, fold(s), "capitals")) nBad.push(`${c.name} capital unaccented: ${fold(s)}`); }
    for (const t of c.notTypo || []) if (GG.nameMatches(c, t)) cross.push(`${c.name} accepts ${t}`);
    for (const o of g.countries) if (o !== c) for (const s of o.names) if (GG.nameMatches(c, s)) cross.push(`${c.name} accepts ${o.name}'s ${s}`);
  }
  T.check("every part's names, unaccented names and capitals are accepted", !nBad.length, nBad.slice(0, 8).join(" | "));
  T.metric("names accepted for another part", cross.sort().join(" | ") || "none");
  // 3. capitals and flags
  T.metric("capitals without a dot", g.countries.filter(c => c.capitals.length && !(c.capLL && c.capLL.length)).map(c => c.name).sort().join(", ") || "none");
  let fOk = 0; const fBad = [];
  for (const c of g.countries) if (c.info.flag) { const r = await fetch(`data/flags/${c.flagKey}.webp`); if (r.ok) fOk++; else fBad.push(c.name); }
  T.check("every flag listed loads", !fBad.length, fBad.join(", "));
  T.metric("flags", fOk);
  // 4. the tap test, at the whole map and zoomed in (where the detail level takes over)
  const src = await (await fetch("tools/tap_test.js")).text();
  (0, eval)(src.slice(0, src.indexOf("setTimeout(()=>{try{const m=GG.debug.main")));
  const pct = s => { const x = /([\d.]+)%/.exec(s); return x ? +x[1] : 0; };
  if (!$("learnCard").hidden) $("lcClose").click();
  await settle();
  // each part tapped where it's drawn: where the detail level is on, its detail pieces inside the detail level's window
  // and its light shape outside it (a small map's whole view can have both: San Marino's tiles stop short of its west)
  const asDrawn = label => {
    if (!m.detailOn || !m.detailFcs) return run(m, g, label);
    const saved = new Map(), contains = d3.geoContains;
    for (const c of g.countries) {
      if (!c.feature) continue;
      const light = c.feature, fs = m.detailFcs.flatMap(fc => fc.features.filter(f => f.c === c)), det = { type: "FeatureCollection", features: fs };
      saved.set(c, light);
      c.feature = { type: "FeatureCollection", features: fs.length ? fs : [light], drawn: ll => (m.detailIn && !m.detailIn(ll) ? contains(light, ll) : fs.length > 0 && contains(det, ll)) };
    }
    d3.geoContains = (o, ll) => (o && o.drawn ? o.drawn(ll) : contains(o, ll));
    try { return run(m, g, label); } finally { d3.geoContains = contains; saved.forEach((f, c) => { c.feature = f; }); }
  };
  let r = asDrawn("whole map"); T.info(r);
  T.check("the canvas and the map agree on size", /size OK/.test(r));
  T.metric("tap accuracy, whole map (%)", pct(r));
  const big = g.countries.filter(c => m.active(c) && !c.info.enclave).sort((a, b) => (b.info.pop || 0) - (a.info.pop || 0))[0];
  const zoomIn = f => { const q = pointOf(big); m.sel.call(m.zoom.transform, d3.zoomIdentity.translate(m.w / 2 - (q[0] - m.t.x) * f, m.h / 2 - (q[1] - m.t.y) * f).scale(m.t.k * f)); };
  zoomIn(2.5); await W(1500); m.draw();
  r = asDrawn("zoom x2.5"); T.info(r); T.metric("tap accuracy, zoom x2.5 (%)", pct(r));
  zoomIn(3); for (let i = 0; i < 30 && !m.detailOn; i++) { await W(200); m.draw(); }
  if (!m.detailOn) { zoomIn(3); for (let i = 0; i < 30 && !m.detailOn; i++) { await W(200); m.draw(); } }
  T.metric("detail level loads zoomed in", m.detailOn ? "yes" : "no");
  r = asDrawn("zoomed in"); T.info(r); T.metric("tap accuracy, zoomed in (%)", pct(r));
  // 5b. a new script's names on the cards (Armenian, Georgian): the card shows them and the font subset has every letter
  const SCRIPT = { am: ["Yerevan", "Երևան"], ge: ["Tbilisi", "თბილისი"], mn: ["Ulaanbaatar", "Улаанбаатар"], mm: ["Yangon Region", "ရန်ကုန်တိုင်းဒေသကြီး"], kh: ["Siem Reap", "សៀមរាប"], la: ["Luang Prabang", "ຫຼວງພະບາງ"], tw: ["Taipei", "臺北市", "GQ TC"],
    er: ["Northern Red Sea", "ዞባ ሰሜናዊ ቀይሕ ባሕሪ"], ly: ["Jabal al Gharbi", "ⴰⴷⵔⴰⵔ ⵏ ⵉⵏⴼⵓⵙⵏ"], il: ["Jerusalem", "מחוז ירושלים"], ps: ["Nablus", "محافظة نابلس · שכם"], bt: ["Thimphu", "ཐིམ་ཕུ་རྫོང་ཁག"], tj: ["Gorno-Badakhshan", "Вилояти Мухтори Кӯҳистони Бадахшон"], kp: ["Ryanggang", "량강도"], xk: ["Peja", "Пећки округ"], cy: ["Paphos", "Πάφος"], bn: ["Tutong", "داءيره توتوڠ"], sg: ["Central", "மத்திய வட்டாரம்"], mv: ["Malé", "މާލެ"] }[D];
  if (SCRIPT) {
    const c = g.countries.find(x => x.name === SCRIPT[0]);
    m.sel.call(m.zoom.transform, d3.zoomIdentity); m.draw(); // (back to the whole map: the tap test above left it zoomed in)
    await settle(); const p = pointOf(c); T.tap(p[0], p[1]); await W(300);
    const txt = $("learnCard").textContent;
    const fam = `16px "${SCRIPT[2] || "GQ Scripts"}"`; // (Taiwan's Traditional Chinese has its own family, "GQ TC")
    await document.fonts.load(fam, SCRIPT[1]);
    T.check(`${SCRIPT[0]}'s card shows its name in its own script, and the font has it`, txt.includes(SCRIPT[1]) && document.fonts.check(fam, SCRIPT[1]), txt.slice(0, 80));
    // (and readable in both themes: the name's colour stands out from the card's background, light and dark; Israel's Hebrew, v26)
    const nat = $("learnCard").querySelector(".native"), lum = c => { const v = (c.match(/[\d.]+/g) || []).slice(0, 3).map(Number); return v.length < 3 ? NaN : 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]; };
    const bgOf = el => { for (; el; el = el.parentElement) { const b = getComputedStyle(el).backgroundColor; if (b && !/rgba\(0, 0, 0, 0\)|transparent/.test(b)) return b; } return "rgb(255, 255, 255)"; };
    for (const th of ["light", "dark"]) {
      document.documentElement.dataset.theme = th; await W(150);
      const d = nat ? Math.abs(lum(getComputedStyle(nat).color) - lum(bgOf(nat))) : 0;
      T.check(`…readable in the ${th} theme`, d > 90, `${nat && getComputedStyle(nat).color} on ${nat && bgOf(nat)}`);
    }
    delete document.documentElement.dataset.theme; await W(100);
    if (!$("learnCard").hidden) $("lcClose").click();
  }
  // 5. a map's region filter (Bosnia's two entities): each filter shows just its own parts
  const GRP = { ba: [["fbih", 10], ["rs", 1]], iq: [["krd", 4], ["fed", 15]],
    ly: [["tri", 9], ["cyr", 7], ["fez", 6]],
    ps: [["wb", 11], ["gz", 5]],
    li: [["ob", 6], ["ub", 5]],
    jm: [["cw", 5], ["mx", 5], ["sy", 4]],
    kn: [["sk", 9], ["nv", 5]],
    fj: [["c", 5], ["e", 4], ["n", 3], ["w", 3]],
    mh: [["rt", 10], ["rl", 14]],
    so: [["sl", 5], ["fed", 13]],
    mw: [["n", 6], ["c", 9], ["s", 13]],
    sl: [["e", 3], ["n", 4], ["nw", 3], ["s", 4], ["w", 2]],
    mg: [["tn", 4], ["ts", 2], ["mj", 4], ["tm", 4], ["fn", 6], ["tl", 4]] }[D];
  for (const [key, want] of GRP || []) {
    await T.start("explore", `${R}-${key}`, "flat", D); await W(700);
    const on = GG.debug.geo.countries.filter(c => m.active(c)).length;
    T.check(`the region filter ${key} shows its ${want} part${want === 1 ? "" : "s"}`, on === want, `${on} shown`);
  }
});
