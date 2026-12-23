// Gaia Quest – tutorial demos for every game (the user, 2026-12-12: "make more tutorial videos for each game; don't add
// to the game, just create them for me to review"). Storyboards in Tutorial_clips.md. Each runs only with
// ?demo=<name> in the address, using js/tutorial.js's kit (the pretend fingertip, the captions, the eased moves);
// tools/record_clip.py records them. Nothing in the app links to them.
(function () {
  "use strict";
  if (!/[?&]demo=/.test(location.search) || /[?&]demo=learning\b/.test(location.search)) return;
  const GG = (window.GG = window.GG || {});
  const $ = id => document.getElementById(id);
  const m = () => GG.debug.main, Q = () => GG.debug.quiz();
  const RAD = Math.PI / 180;

  // ----- shared moves -----
  // turn and zoom the map to a place: the globe in one continuous move, the flat map with its own easing
  async function flyTo(K, ll, span = 40) {
    const v = m();
    if (v.mode === "globe") await K.fly(ll[0], ll[1], Math.max(1, Math.min(v.w, v.h) * 0.9 / (span * v.R0 * RAD)), 1600);
    else { v.lookAt(ll[0], ll[1], span, true); await K.W(800); }
  }
  const anchorOf = c => c.anchorLL || c.anchor;
  // one round of a Find game: fly to the target, tap it (right), wait
  async function tapTarget(K, span = 40) {
    const t = Q().target; if (!t) return null;
    await flyTo(K, anchorOf(t), t.ring || t.dot ? Math.min(span, 12) : span);
    await K.tapMap(anchorOf(t), 700);
    await K.W(900);
    return t;
  }
  // a wrong tap: the nearest other part to the target
  async function tapWrong(K, span = 40) {
    const t = Q().target; if (!t) return;
    const others = GG.debug.geo.countries.filter(c => c !== t && !Q().twins(t).includes(c) && Q().state[c.iso] !== "good" && anchorOf(c));
    others.sort((a, b) => d3.geoDistance(anchorOf(a), anchorOf(t)) - d3.geoDistance(anchorOf(b), anchorOf(t)));
    const o = others[0]; if (!o) return;
    await flyTo(K, anchorOf(t), span);
    await K.tapMap(anchorOf(o), 700);
    await K.W(1200);
  }
  const start = async (mode, region, view, data) => { await GG.debug.startGame(mode, region, view, data); await K0.W(600); };
  let K0 = null;
  const regionOf = data => (GG.debug.datasets().find(([d]) => d === data) || [])[1];
  // the More games menu: open it on a panel, choose the options, Start
  async function moreGames(K, openId, picks, startId) {
    $("menuBtn").click(); await K.W(400);
    $("moreBtn").click(); await K.W(400);
    (typeof openId === "string" ? $(openId) : openId).click(); await K.W(600);
    for (const [seg, v] of picks) { const b = $(seg) && $(seg).querySelector(`[data-v="${v}"]`); if (b) { b.click(); await K.W(250); } }
    $(startId).click();
  }
  const findGame = (cap1, cap2) => async (K, begin) => {
    begin(); K.fingerFade(1, 500);
    K.caption(1, cap1); await K.W(1600);
    K.caption(2, cap2); await tapTarget(K);
    K.caption(3, "Right: it turns green"); await tapTarget(K);
    K.caption(4, "Wrong: it turns red"); await tapWrong(K);
    K.caption(5, "Until they're all done"); await tapTarget(K);
  };

  GG.DEMOS = {
    // Find the country (the world, on the globe)
    async find(K, begin) { K0 = K; await start("find", "world", "globe", "world"); await findGame("A country comes up", "Tap it on the map")(K, begin); },
    // Name the countries (Europe): tap one, type its name
    async name(K, begin) {
      K0 = K; await start("name", "europe", "flat", "world");
      begin(); K.fingerFade(1, 500);
      for (const [n, iso, label] of [[1, "FRA", "France"], [3, "DEU", "Germany"]]) {
        const c = GG.debug.geo.byIso[iso];
        K.caption(n, "Tap any country"); await flyTo(K, anchorOf(c), 22); await K.tapMap(anchorOf(c), 700); await K.W(600);
        K.caption(n + 1, "Type its name"); await K.typeText($("nameInput"), label); await K.W(900);
      }
      K.caption(5, "It turns green when it's right"); await K.W(1500);
    },
    // Find by capital (Europe)
    async capitals(K, begin) { K0 = K; await start("findcap", "europe", "flat", "world"); await findGame("A capital city comes up", "Tap its country")(K, begin); },
    // Find by flag (the world)
    async flags(K, begin) { K0 = K; await start("findflag", "world", "globe", "world"); await findGame("A flag comes up", "Tap its country")(K, begin); },
    // the US states and the UK's counties (their own maps)
    async us(K, begin) { K0 = K; await start("find", regionOf("us"), "flat", "us"); await findGame("A state comes up", "Tap it on the map")(K, begin); },
    async uk(K, begin) { K0 = K; await start("find", regionOf("uk"), "flat", "uk"); await findGame("A county comes up", "Tap it on the map")(K, begin); },
    // History: where was this person born, and where did they die?
    async people(K, begin) { K0 = K; await historyWhere(K, begin, "people", "A famous person comes up", true); },
    async battles(K, begin) { K0 = K; await historyWhere(K, begin, "battles", "A battle comes up", false); },
    async wrecks(K, begin) { K0 = K; await historyWhere(K, begin, "wrecks", "A shipwreck comes up", false); },
    async landmarks(K, begin) { K0 = K; await historyWhere(K, begin, "landmarks", "A photo comes up", false, "photo"); },
    // Airport codes: Find the airport, with the location dots on
    async airports(K, begin) {
      K0 = K;
      await moreGames(K, "apOpen", [["apGame", "find"], ["apLength", "10"], ["apDots", "on"]], "apStart");
      await K.until(() => GG.debug.geo && Q().target && Q().target.dot); await K.W(600);
      await findGame("An airport code comes up", "Tap its airport")(K, begin);
    },
    // Lakes: the Great Lakes
    async lakes(K, begin) {
      K0 = K;
      await moreGames(K, "lkOpen", [["lkGame", "find"], ["lkSet", "great"]], "lkStart");
      await K.until(() => GG.debug.geo && GG.debug.geo.kind === "lakes" && Q().target); await K.W(600);
      await findGame("A lake comes up", "Tap it on the map")(K, begin);
    },
    // the Countries of 1914
    async hc(K, begin) {
      K0 = K;
      await moreGames(K, "hcOpen", [["hcGame", "find"], ["hcYear", "1914"]], "hcStart");
      await K.until(() => GG.debug.geo && GG.debug.geo.kind === "hc" && Q().target); await K.W(600);
      await findGame("A country of 1914 comes up", "Tap it: colonies count as their ruler")(K, begin);
    },
    // the time machine: the years go by, a change, then Rome's card in AD 117
    async timemachine(K, begin) {
      K0 = K;
      $("menuBtn").click(); await K.W(400); $("setupTabs").querySelector('[data-v="learn"]').click(); await K.W(400); $("learnTiles").querySelector('[data-v="history"]').click(); await K.W(400);
      $("tmWhich").querySelector('[data-v="all"]').click(); $("tmYears").querySelector('[data-v="1914"]').click(); $("tmStart").click();
      await K.until(() => GG.TimeMachine.active() && GG.TimeMachine.rows.length); await K.W(800);
      begin(); K.fingerFade(1, 500);
      K.caption(1, "Slide through 5,000 years");
      await K.tapEl($("tmRange"), 700);
      for (const y of [-500, -200, 0, 117]) { await GG.TimeMachine.setYear(y); await K.W(700); }
      K.caption(2, "Tap a state for its story");
      await flyTo(K, [12.5, 41.9], 30); await K.tapMap([12.5, 41.9], 700); await K.W(1800);
      K.caption(3, "‹ › jump to the next change");
      await K.tapEl($("tmNext"), 700); await K.W(1200); await K.tapEl($("tmNext"), 500); await K.W(1200);
      K.caption(4, "Or press Play"); await K.tapEl($("tmPlay"), 700); await K.W(3000); await K.tapEl($("tmPlay"), 500);
    },
    // Earth mode: the layers, then a tap on a volcano
    async earth(K, begin) {
      K0 = K; await start("earth", "world", "globe", "world");
      begin(); K.fingerFade(1, 500);
      K.caption(1, "Choose the layers"); await K.tapEl($("layersBtn"), 700); await K.W(700);
      for (const l of ["plates", "volcanoes"]) { const b = $("layerList").querySelector(`[data-l="${l}"]`); if (b) { await K.tapEl(b, 600); await K.W(700); } }
      await K.tapEl($("layerClose"), 600); await K.W(500);
      K.caption(2, "Spin the globe"); await K.fly(-160, 10, 1.4, 2500);
      K.caption(3, "Tap anything for its card"); await K.tapMap([-155.29, 19.41], 800); await K.W(2200); // Kīlauea
    },
    // Rewind to Pangea: the slider back to 230 million years ago
    async pangea(K, begin) {
      K0 = K; await start("earth", "world", "globe", "world");
      $("layersBtn").click(); await K.W(500);
      begin(); K.fingerFade(1, 500);
      K.caption(1, "Rewind to Pangea"); await K.tapEl($("pangeaBtn2"), 700);
      await K.until(() => !$("pangea").hidden); await K.W(1500);
      K.caption(2, "Drag back through time");
      const s = $("pgSlider");
      await K.tapEl(s, 700);
      await K.tween(5000, e => { s.value = String(230 * (1 - e)); s.dispatchEvent(new Event("input", { bubbles: true })); });
      K.caption(3, "230 million years ago"); await K.W(1800);
    },
  };

  // the History games: start one from the menu, then tap where (people: born, then died); then the answer
  async function historyWhere(K, begin, topic, cap1, two, game = "where") {
    $("menuBtn").click(); await K.W(400); $("moreBtn").click(); await K.W(400);
    document.querySelector(`#tabMore [data-topic="${topic}"]`).click(); await K.W(700);
    for (const [seg, v] of [["hGame", game], ["hRegion", "world"], ["hLength", "10"]]) { const b = $(seg).querySelector(`[data-v="${v}"]`); if (b && !b.disabled) { b.click(); await K.W(250); } }
    $("hStart").click();
    await K.until(() => GG.History.active() && GG.History.current()); await K.W(700);
    begin(); K.fingerFade(1, 500);
    for (let round = 0; round < 2; round++) {
      const x = GG.History.current();
      K.caption(round * 2 + 1, round ? "The next one" : cap1); await K.W(1500);
      const pts = two ? [x.bll, x.dll] : [x.ll];
      K.caption(round * 2 + 2, two ? "Tap where they were born, then died" : "Tap where it is");
      for (const ll of pts) { await flyTo(K, ll, 35); await K.tapMap(ll, 700); await K.W(500); }
      await K.W(2200); // the answer: the distance and the points, and the card
      if (round === 0) { await K.tapEl($("histNext"), 700); await K.W(600); }
    }
    K.caption(5, "Closer is more points"); await K.W(1500);
  }
})();
