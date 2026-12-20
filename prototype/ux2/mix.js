// Example M+, mix and match (prototype/ux2/mix.html): example M (today's structure with the audit's fixes) with a
// Variants panel that switches each part on its own: the look, the title, how a game is chosen, where Play / Learn /
// Earth and Help / Settings sit, the game screen, progress, right-or-wrong feedback, the zoom buttons, the end screen,
// text size and motion. Ready-made mixes set several parts at once; ♥ marks the options you like. Everything is kept
// on this phone (localStorage "gqux2.mix"); "Copy my picks" puts them in a message, and index.html's results show them.
// Each part is an attribute on <html> (data-look="atlas", data-game="full"...) that mix.css styles; the menu is drawn
// here; the game, end screen and other screens come from ux2.js, restyled through its hooks (UX.on, UX.mapInset).
(function () {
  "use strict";
  const $ = (s, el = document) => el.querySelector(s), $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const esc = s => String(s).replace(/[&<>"]/g, ch => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[ch]));
  const root = document.documentElement;
  const still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // ---------- the parts that switch (the first option of each is the starting point) ----------
  const ASPECTS = [
    { group: "Everywhere" },
    { k: "look", name: "Look", opts: [
      ["glass", "Glass / Night", "Light: frosted panels over a soft colourful background. Dark: Night, like the splash screen's globe, with a soft green glow. Both have a faint map behind."],
      ["clean", "Clean", "Whiter and flatter, with soft shadows instead of outlines, and more space."],
      ["atlas", "Atlas", "An old printed atlas: parchment, ink blue, a serif title font and a faint map behind."]] },
    { k: "mode", name: "Light or dark", opts: [
      ["dark", "Dark", "Night. (Clean and Atlas are always light.)"],
      ["light", "Light", "Glass. (Clean and Atlas are always light.)"]] },
    { k: "size", name: "Text size", opts: [
      ["normal", "Normal", "As today."],
      ["large", "Large", "Bigger words, and buttons at least 52 px tall."]] },
    { k: "motion", name: "Motion", opts: [
      ["off", "Still", "Screens switch instantly, as today."],
      ["on", "Gentle", "Screens fade in, buttons dip when pressed, pop-up cards slide up."]] },
    { group: "The menu", show: "menu", showLabel: "Show the menu" },
    { k: "title", name: "Title", opts: [
      ["logo", "Logo", "A small spinning globe and \"Gaia Quest\"."],
      ["globe", "Big globe", "The splash screen's globe turning above the menu, with the name under it."]] },
    { k: "menu", name: "Choosing a game", opts: [
      ["tiles", "Tiles", "Tiles for the games (Find it and Type it), the continents' shapes to choose where, or one country's own map."],
      ["list", "List", "As in M: the game, then where, then Start."],
      ["pinned", "Start at the bottom", "The same, but Start is always on screen at the bottom, under your thumb."],
      ["map", "Tap the map", "Choose where by tapping a continent on a little world map."]] },
    { k: "sections", name: "Play, Learn, Earth", opts: [
      ["segment", "Switch", "One bar split in three, like a light switch."],
      ["bottom", "Bottom bar", "Along the bottom of the screen, with icons, within thumb reach."]] },
    { k: "hdr", name: "Help and Settings", opts: [
      ["stack", "Icons with words", "Top right: an icon with its word underneath."]] },
    { group: "In a game", show: "game", showLabel: "▶ Try a game" },
    { k: "game", name: "Game screen", opts: [
      ["full", "Full-screen map", "The map fills the screen; the question and buttons float over it."]] },
    { k: "progress", name: "Progress", opts: [
      ["count", "Count", "\"Question 3 of 5 · ✓ 2 right\"."]] },
    { k: "fb", name: "Right or wrong", opts: [
      ["text", "In the question", "As in M: the question changes into what happened."],
      ["stamp", "Big ✓ or ✗", "A big mark pops up on the map, as well."],
      ["banner", "Banner", "A strip slides up from the bottom saying what happened; the question stays."]] },
    { k: "zoom", name: "Zoom buttons", opts: [
      ["right", "Right", "Bottom right, as today."],
      ["left", "Left", "Bottom left, for left thumbs."],
      ["none", "None", "Pinch to zoom only."]] },
    { group: "After a game", show: "end", showLabel: "Show an example" },
    { k: "end", name: "End screen", opts: [
      ["list", "List", "As in M: the score, your answers, then the buttons."],
      ["first", "Buttons first", "The score and Play again at the top; your answers below."],
      ["ring", "Score ring", "A ring and stars, answers as tiles with flags, buttons always on screen."],
      ["party", "Celebration", "A medal, confetti for a good score, answers folded away, buttons always on screen."]] },
  ];
  const PARTS = ASPECTS.filter(a => a.k);
  const DEFAULTS = Object.fromEntries(PARTS.map(a => [a.k, a.opts[0][0]]));
  const MIXES = [
    ["Your picks", {}],
    ["Your picks, light", { mode: "light" }],
  ];

  // ---------- kept on this phone ----------
  const KEY = "gqux2.mix";
  const stored = (() => { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } })();
  const S = Object.assign({}, DEFAULTS, stored.pick || {});
  if (S.look === "night") { S.look = "glass"; S.mode = "dark"; } // (Night is now Glass's dark mode)
  PARTS.forEach(a => { if (!a.opts.some(o => o[0] === S[a.k])) S[a.k] = DEFAULTS[a.k]; }); // (an option since renamed)
  const likes = stored.likes || {};
  PARTS.forEach(a => { if (likes[a.k]) likes[a.k] = likes[a.k].filter(v => a.opts.some(o => o[0] === v)); }); // (options since removed)
  const pick = Object.assign({ mode: "find", region: "world" }, stored.game || {});
  let recent = stored.recent || [];
  const optName = (a, v) => (a.opts.find(o => o[0] === v) || [v, v])[1];
  function picksText() {
    return ["Gaia Quest, M+ mix and match: my picks"].concat(PARTS.map(a => {
      const lk = (likes[a.k] || []).map(v => optName(a, v));
      return `${a.name}: ${optName(a, S[a.k])}${lk.length ? `  (♥ ${lk.join(", ")})` : ""}`;
    })).join("\n");
  }
  function save() {
    try {
      localStorage.setItem(KEY, JSON.stringify({ pick: S, likes, game: pick, recent }));
      localStorage.setItem(KEY + ".summary", picksText()); // (for the results page)
    } catch (e) { /* private mode */ }
  }

  // ---------- the games and places ----------
  // {n} {ns} {Ns}: the map's own word (country, countries; state, states...). grp: find (tap the map) or type (type the answer)
  const GAMES = [
    { v: "find", grp: "find", name: "Find the {n}", tile: "{Ns}", seg: "{Ns}", ic: "🌍", line: "A {n}'s name comes up: tap it on the map", say: "Find {ns}", label: "{Ns}" },
    { v: "capital", grp: "find", name: "Find by capital", tile: "Capitals", seg: "Capitals", ic: "🏛️", line: "A capital city comes up: tap its {n}", say: "Find capitals", label: "Capitals" },
    { v: "flag", grp: "find", name: "Find by flag", tile: "Flags", seg: "Flags", ic: "🚩", line: "A flag comes up: tap its {n}", say: "Find flags", label: "Flags" },
    { v: "name", grp: "type", name: "Name the {ns}", tile: "{Ns}", seg: "Name", ic: "🌍", line: "A {n} lights up on the map: type its name", say: "Name {ns}", label: "Name the {ns}" },
    { v: "namecap", grp: "type", name: "Name the capitals", tile: "Capitals", seg: "Name caps", ic: "🏛️", line: "A {n} lights up on the map: type its capital", say: "Name capitals", label: "Name the capitals" },
    { v: "nameflag", grp: "type", name: "Name the flags", tile: "Flags", seg: "Name flags", ic: "🚩", line: "A flag comes up: type the {n} it belongs to", say: "Name flags", label: "Name the flags" },
  ];
  const NOUNS = { world: ["country", "countries", "Countries"], usa: ["state", "states", "States"] };
  const words = r => NOUNS[r] || NOUNS.world;
  const local = (g, r) => { const [n, ns, Ns] = words(r), f = t => t.replace(/\{Ns\}/g, Ns).replace(/\{ns\}/g, ns).replace(/\{n\}/g, n); return Object.fromEntries(Object.entries(g).map(([k, v]) => [k, f(v)])); };
  const games = () => GAMES.map(g => local(g, pick.region));
  // [key, chip, name, in a sentence]
  const WHERE = [["world", "World", "The world", "the world"], ["europe", "Europe", "Europe", "Europe"], ["africa", "Africa", "Africa", "Africa"],
    ["asia", "Asia", "Asia", "Asia"], ["namerica", "N. America", "North America", "North America"], ["samerica", "S. America", "South America", "South America"],
    ["oceania", "Oceania", "Oceania", "Oceania"]];
  // one country's own map (the real app has them for most countries; this example has the United States)
  const COUNTRIES = [["usa", "USA", "The United States", "the United States", "50 states"]];
  const game = v => local(GAMES.find(g => g.v === v) || GAMES[0], pick.region);
  const place = r => WHERE.concat(COUNTRIES).find(w => w[0] === r) || WHERE[0];
  const what = () => `${game(pick.mode).name} · ${place(pick.region)[2]}`;
  function start() {
    const g = game(pick.mode);
    recent = [{ mode: pick.mode, region: pick.region }].concat(recent.filter(r => r.mode !== pick.mode || r.region !== pick.region)).slice(0, 3);
    save();
    UX.play({ mode: pick.mode, region: pick.region, label: g.label, what: what() });
  }

  // ---------- drawn icons (the same line style everywhere, instead of a mix of emoji and symbols) ----------
  const GEAR = (() => {
    let d = "";
    for (let k = 0; k < 8; k++) [-14, -7, 7, 14].forEach((da, i) => { const t = (k * 45 + da) * Math.PI / 180, r = i === 0 || i === 3 ? 7.3 : 10;
      d += (k || i ? "L" : "M") + (12 + r * Math.cos(t)).toFixed(2) + " " + (12 + r * Math.sin(t)).toFixed(2); });
    return d + "Z";
  })();
  const svg = (inner, fill) => `<svg class="ico" viewBox="0 0 24 24" aria-hidden="true" fill="${fill ? "currentColor" : "none"}" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">${inner}</svg>`;
  const ICON = {
    help: svg(`<circle cx="12" cy="12" r="9.2"/><path d="M9.4 9.4a2.7 2.7 0 0 1 5.2 1c0 1.8-2.6 2.2-2.6 4"/><path d="M12 17.7h.01" stroke-width="2.6"/>`),
    scores: svg(`<path d="M4 20.5h16M7 17v-6M12 17V6.5M17 17v-4"/>`),
    settings: svg(`<path d="${GEAR}"/><circle cx="12" cy="12" r="3"/>`),
    play: svg(`<path d="M8 5.2v13.6L19 12z"/>`, true),
    learn: svg(`<path d="M12 6.6C10 5.1 7 4.6 4 5v13c3-.4 6 0 8 1.5 2-1.5 5-1.9 8-1.5V5c-3-.4-6 .1-8 1.6zM12 6.6v13"/>`),
    earth: svg(`<circle cx="12" cy="12" r="9"/><path d="M3.3 10h4.2l2 2.3-1 3 1.6 2.6M14 3.4l-.8 2.9 2.6 1.5 3.6-.6M15.5 20.2l.5-3.6 2.8-1.7"/>`),
    dice: svg(`<rect x="4" y="4" width="16" height="16" rx="3.5"/><path d="M8.6 8.6h.01M15.4 15.4h.01M15.4 8.6h.01M8.6 15.4h.01M12 12h.01" stroke-width="2.8"/>`),
  };

  // ---------- the small world map (for the continents' shapes, the little map, the spinning globe and backgrounds) ----------
  let T110 = null;
  const topo110 = () => T110 || (T110 = Promise.all([fetch("../../data/world-110m.json").then(r => r.json()), UX.world()]).then(([topo, W]) => {
    const byId = {}; W.list.forEach(c => { byId[c.id] = c; });
    const feats = topojson.feature(topo, topo.objects.countries).features;
    feats.forEach(f => { f.c = byId[f.id] || null; });
    return { feats, noAnt: feats.filter(f => f.id !== "010"), W };
  }));
  // the continent a tap on country c means (Russia and Türkiye: by which side of the Urals or the Bosporus it landed)
  const regionAt = (c, lon) => {
    if (!c || !c.cont || !c.cont.length) return "world";
    const name = c.cont.length > 1 ? (lon < (c.iso === "TUR" ? 29.5 : 60) ? "Europe" : "Asia") : c.cont[0];
    return Object.keys(UX.CONT).find(k => UX.CONT[k] === name) || "world";
  };
  const regionProj = (r, w, h, pad = 3) => {
    const proj = d3.geoPatterson();
    if (r === "world" || !UX.BOX[r]) proj.fitExtent([[pad, pad], [w - pad, h - pad]], { type: "Sphere" });
    else {
      if (r === "oceania") proj.rotate([-160, 0]);
      const [[x0, y0], [x1, y1]] = UX.BOX[r], mx = (x0 + x1) / 2 + (x1 < x0 ? 180 : 0);
      proj.fitExtent([[pad, pad], [w - pad, h - pad]], { type: "MultiPoint", coordinates: [[x0, y0], [x1, y0], [x1, y1], [x0, y1], [mx, y0], [mx, y1]] });
    }
    return proj.clipExtent([[0, 0], [w, h]]);
  };

  // the splash screen's globe, turning (js/splash.js's colours); one drawing loop for every globe on screen
  const Globe = (() => {
    const GRAT = d3.geoGraticule10();
    let feats = null, lit = [], raf = 0, last = 0;
    const t0 = performance.now();
    const pal = () => S.look === "atlas"
      ? { sea: "#8fb0ab", lo: "#c9b27c", hi: "#f2e3bd", grat: "rgba(80,60,30,.16)", out: "rgba(110,85,50,.5)", rim: "rgba(90,70,40,.5)", glow: "rgba(170,130,60,.22)" }
      : { sea: "#1c3c47", lo: "#2e464c", hi: "#3fbf6a", grat: "rgba(127,208,234,.12)", out: "#1c3c47", rim: "rgba(127,208,234,.35)", glow: "rgba(79,179,212,.26)" };
    function draw(cv, t) {
      const r = cv.getBoundingClientRect(); if (!r.width) return;
      const dpr = Math.min(window.devicePixelRatio || 1, 2), px = Math.round(r.width * dpr);
      if (cv.width !== px) { cv.width = px; cv.height = px; }
      const ctx = cv.getContext("2d"), W = r.width, c = W / 2, R = W * 0.43, P = pal();
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, W, W);
      const proj = d3.geoOrthographic().rotate([-((10 + t * 9) % 360), -20]).scale(R).translate([c, c]).clipAngle(90), path = d3.geoPath(proj, ctx);
      const glow = ctx.createRadialGradient(c, c, R * 0.92, c, c, W / 2); glow.addColorStop(0, P.glow); glow.addColorStop(1, "rgba(0,0,0,0)");
      ctx.fillStyle = glow; ctx.fillRect(0, 0, W, W);
      ctx.beginPath(); path({ type: "Sphere" }); ctx.fillStyle = P.sea; ctx.fill();
      ctx.beginPath(); path(GRAT); ctx.strokeStyle = P.grat; ctx.lineWidth = 0.6; ctx.stroke();
      // most countries lit, a few dimmer (as in the splash's picture); grouped by shade, so a handful of fills a frame
      const shades = [0.5, 0.65, 0.8, 1].map(s => d3.interpolateRgb(P.lo, P.hi)(s)), groups = shades.map(() => []);
      feats.forEach((f, i) => groups[lit[i]].push(f));
      groups.forEach((fs, s) => { ctx.beginPath(); fs.forEach(f => path(f)); ctx.fillStyle = shades[s]; ctx.fill(); });
      ctx.beginPath(); feats.forEach(f => path(f)); ctx.strokeStyle = P.out; ctx.lineWidth = W < 60 ? 0.3 : 0.5; ctx.stroke();
      const sh = ctx.createRadialGradient(c - R * 0.35, c - R * 0.4, R * 0.1, c, c, R); sh.addColorStop(0, "rgba(255,255,255,.16)"); sh.addColorStop(1, "rgba(0,0,0,.2)");
      ctx.beginPath(); path({ type: "Sphere" }); ctx.fillStyle = sh; ctx.fill(); ctx.strokeStyle = P.rim; ctx.lineWidth = 1; ctx.stroke();
    }
    function frame(now) {
      raf = 0;
      const cvs = $$("canvas.spin").filter(cv => cv.offsetParent !== null);
      if (!cvs.length || !feats) return;
      if (now - last >= 33) { last = now; const t = still ? 0 : (now - t0) / 1000; cvs.forEach(cv => draw(cv, t)); }
      if (!still) raf = requestAnimationFrame(frame);
    }
    return {
      refresh() {
        if (!feats) { topo110().then(T => { feats = T.feats; lit = feats.map(() => (Math.random() < 0.7 ? 3 : Math.floor(Math.random() * 3))); Globe.refresh(); }); return; }
        if (!raf) { last = 0; raf = requestAnimationFrame(frame); }
      },
    };
  })();

  // a faint world map behind everything (Atlas, Night and Glass)
  let bgDone = false;
  async function drawBg() {
    if (bgDone || !["atlas", "glass", "night"].includes(S.look)) return;
    bgDone = true;
    const T = await topo110(), w = 1000;
    const proj = d3.geoPatterson().rotate([-15, 0]).fitWidth(w, { type: "Sphere" }), path = d3.geoPath(proj), b = path.bounds({ type: "Sphere" });
    $(".mxbg").innerHTML = `<svg viewBox="0 ${Math.floor(b[0][1])} ${w} ${Math.ceil(b[1][1] - b[0][1])}" preserveAspectRatio="xMidYMid slice">
      <path class="bgg" d="${path(d3.geoGraticule10())}"/><path class="bgl" d="${path({ type: "FeatureCollection", features: T.feats })}"/></svg>`;
  }

  // ---------- the menu ----------
  let pane = "play";
  const scoresUp = () => S.sections !== "chips" && S.sections !== "bottom"; // (Scores is a chip in M; elsewhere it joins Help and Settings)
  function renderTop() {
    const items = [["help", "Help", "help"]].concat(scoresUp() ? [["scores", "Scores", "stats"]] : [], [["settings", "Settings", "settings"]]);
    const btns = S.hdr === "footer" ? "" : items.map(([ic, word, to]) =>
      `<button type="button" class="tbtn hb ${S.hdr}" data-go="${to}">${S.hdr === "plain" ? "" : ICON[ic]}<span>${word}</span></button>`).join("");
    const title = S.title === "plain" ? `<h1>New game</h1>`
      : S.title === "logo" ? `<h1 class="logo"><canvas class="spin" aria-hidden="true"></canvas><span>Gaia Quest</span></h1>`
      : `<h1 class="vh">Gaia Quest: new game</h1><span class="sp"></span>`;
    $(".mtop").innerHTML = title + btns;
    const hero = $(".mhero");
    hero.hidden = S.title !== "globe";
    hero.innerHTML = S.title === "globe" ? `<canvas class="spin" aria-hidden="true"></canvas><div class="mname">Gaia Quest</div><div class="mtag">Choose a game, then where in the world</div>` : "";
    fitTop();
    Globe.refresh();
  }
  // a title and three buttons can be too wide for a phone: drop the pills' icons, then shrink, rather than wrap
  function fitTop() {
    const top = $(".mtop"); if (!top.offsetParent) return;
    top.classList.remove("tight", "tighter");
    if (top.scrollWidth > top.clientWidth + 1) top.classList.add("tight");
    if (top.scrollWidth > top.clientWidth + 1) top.classList.add("tighter");
  }
  window.addEventListener("resize", () => fitTop());
  const SECTIONS = [["play", "Play"], ["learn", "Learn"], ["earth", "Earth"]];
  function renderSections() {
    const on = v => (pane === v ? " on" : "");
    $(".msec").innerHTML = S.sections === "chips"
      ? `<div class="chips mtabs">${SECTIONS.map(([v, w]) => `<button type="button" class="chip${on(v)}" data-t="${v}">${w}</button>`).join("")}<button type="button" class="chip" data-go="stats">📊 Scores</button></div>`
      : S.sections === "segment" ? `<div class="seg" role="tablist">${SECTIONS.map(([v, w]) => `<button type="button" role="tab" aria-selected="${pane === v}" class="${on(v).trim()}" data-t="${v}">${w}</button>`).join("")}</div>`
      : S.sections === "tabs" ? `<div class="utabs" role="tablist">${SECTIONS.map(([v, w]) => `<button type="button" role="tab" aria-selected="${pane === v}" class="${on(v).trim()}" data-t="${v}">${w}</button>`).join("")}</div>`
      : "";
    $(".mxbar").innerHTML = `<div>${SECTIONS.map(([v, w]) => `<button type="button" class="${on(v).trim()}" data-t="${v}"><span class="ic">${ICON[v]}</span>${w}</button>`).join("")}<button type="button" data-go="stats"><span class="ic">${ICON.scores}</span>Scores</button></div>`;
    $$("[data-pane]").forEach(d => { d.hidden = d.dataset.pane !== pane; });
    showBar();
  }
  const showBar = () => { $(".mxbar").hidden = !(S.sections === "bottom" && UX.current && UX.current() === "menu"); };
  function renderFoot() {
    const rows = (scoresUp() ? [["scores", "Your scores", "stats"]] : []).concat([["settings", "Settings", "settings"], ["help", "How to play", "help"]]);
    $(".mfoot").innerHTML = S.hdr !== "footer" ? "" : `<div class="sectionlabel">Also</div><div class="frows">${rows.map(([ic, w, to]) =>
      `<button type="button" class="frow" data-go="${to}">${ICON[ic]}<b>${w}</b><i>›</i></button>`).join("")}</div>`;
  }

  const gameOpts = (cls = "", withMore) => `<div class="opts ${cls}" data-pick="mode">${games().map(g =>
      `<button type="button" class="opt${pick.mode === g.v ? " on" : ""}" data-v="${g.v}">${g.v === "find" ? `<span class="rec">Start here</span>` : ""}<b>${g.name}</b><small>${g.line}</small></button>`).join("")}
    ${withMore ? `<button type="button" class="opt morerow" data-go="more"><b>More games ›</b><small>History, lakes, landmarks, airports</small></button>` : ""}</div>`;
  const whereChips = () => `<div class="chips" data-pick="region">${WHERE.map(([v, chip]) => `<button type="button" class="chip${pick.region === v ? " on" : ""}" data-v="${v}">${chip}</button>`).join("")}</div>`;
  const moreBtn = cls => `<button type="button" class="${cls || "go ghost"}" data-go="more">More games: history, lakes, landmarks, airports ›</button>`;
  const startBar = () => `<div class="startbar"><button type="button" class="go" data-start><span>▶ Start</span><small data-what>${esc(what())}</small></button></div>`;
  const best = () => +localStorage.getItem(`gqux2.best.MX.${game(pick.mode).label}.${pick.region}`) || 0;
  const MENUS = {
    list: () => `<div class="sectionlabel">1. Choose a game</div>${gameOpts()}<div class="sectionlabel">2. Where</div>${whereChips()}
      <button type="button" class="go" data-start>Start: <span data-what>${esc(what())}</span></button>${moreBtn()}`,
    pinned: () => `<div class="sectionlabel">Choose a game</div>${gameOpts("", true)}<div class="sectionlabel">Where?</div>${whereChips()}${startBar()}`,
    tiles: () => {
      const tile = g => `<button type="button" class="gtile${pick.mode === g.v ? " on" : ""}" data-v="${g.v}"><span class="gic">${g.ic}</span><b>${g.tile}</b></button>`;
      return `<div class="sectionlabel">Find it on the map</div>
      <div class="gtiles g3" data-pick="mode">${games().filter(g => g.grp === "find").map(tile).join("")}</div>
      <div class="sectionlabel">Type the answer</div>
      <div class="gtiles g3" data-pick="mode">${games().filter(g => g.grp === "type").map(tile).join("")}</div>
      <p class="lead gline">${game(pick.mode).line}.</p>
      <div class="gtiles"><button type="button" class="gtile wide" data-go="more"><span class="gic">🧭</span><span class="gtx"><b>More games</b><small>History, lakes, landmarks, airports</small></span><i class="chev">›</i></button></div>
      <div class="sectionlabel">Where?</div>
      <div class="rtiles" data-pick="region">${WHERE.map(([v, , full]) => `<button type="button" class="rtile${v === "world" ? " wide" : ""}${pick.region === v ? " on" : ""}" data-v="${v}"><svg class="sil" data-r="${v}" aria-hidden="true"></svg><b>${v === "world" ? "The whole world" : full}</b></button>`).join("")}</div>
      <div class="sectionlabel">Or one country's own map</div>
      <div class="rtiles" data-pick="region">${COUNTRIES.map(([v, , full, , sub]) => `<button type="button" class="rtile wide${pick.region === v ? " on" : ""}" data-v="${v}"><svg class="sil" data-r="${v}" aria-hidden="true"></svg><span class="rtx"><b>${full}</b><small>${sub}</small></span></button>`).join("")}
        <button type="button" class="rtile wide moremaps" data-countries><span class="rtx"><b>More countries ›</b><small>Canada, the UK, India, China and 180 more</small></span></button></div>
      ${startBar()}`;
    },
    map: () => `<div class="sectionlabel">Which game?</div>
      <div class="seg seg6" data-pick="mode">${games().map(g => `<button type="button" class="${pick.mode === g.v ? "on" : ""}" data-v="${g.v}">${g.seg}</button>`).join("")}</div>
      <p class="lead gline">${game(pick.mode).line}.</p>
      <div class="sectionlabel">Where? Tap a continent</div>
      <div class="pickmap"><svg role="img" aria-label="World map: tap a continent"></svg></div>
      <div class="pkrow"><span class="pkname" aria-live="polite"></span><button type="button" class="chip worldchip" data-world>🌍 The whole world</button></div>
      ${moreBtn("more")}${startBar()}`,
    sentence: () => `<div class="sent"><div class="slabel">What would you like to play?</div>
        <p class="sline"><button type="button" class="pill" data-sheet="mode">${game(pick.mode).say}<i> ▾</i></button> in <button type="button" class="pill" data-sheet="region">${esc(place(pick.region)[3])}<i> ▾</i></button></p>
        <p class="sdesc">${game(pick.mode).line}. Tap the words to change them.</p>
        <button type="button" class="go" data-start>▶ Play</button>
        <button type="button" class="go ghost" data-surprise>${ICON.dice}<span>Surprise me</span></button></div>${moreBtn("more")}`,
    quick: () => `<button type="button" class="qhero" data-start><span class="qplay">${ICON.play}</span><span class="qtxt"><b>Play now</b><small data-what>${esc(what())}</small>
        <em>${best() ? `Your best: ${best()} / 5` : "5 questions · about a minute"}</em></span></button>
      ${recent.length ? `<div class="sectionlabel">Play again</div><div class="chips recents">${recent.map((r, i) => `<button type="button" class="chip" data-recent="${i}">▶ ${esc(game(r.mode).tile)} · ${esc(place(r.region)[1])}</button>`).join("")}</div>` : ""}
      <div class="sectionlabel">Or choose a game</div>${gameOpts("compact")}<div class="sectionlabel">Where</div>${whereChips()}${moreBtn("more")}`,
  };
  function renderPlay() {
    const p = $(".playpane");
    p.innerHTML = MENUS[S.menu](); shownNoun = words(pick.region)[0];
    p.classList.toggle("haspin", !!$(".startbar", p));
    if (S.menu === "tiles") drawShapes(p);
    if (S.menu === "map") drawPicker(p);
  }
  // after a new choice: mark it, and rewrite the labels that name it
  let shownNoun = null;
  function updatePick() {
    const nn = words(pick.region)[0];
    if (S.menu === "quick" || S.menu === "sentence" || (shownNoun && nn !== shownNoun)) { renderPlay(); return; } // (a country's map: the games' words change)
    $$("[data-pick]").forEach(box => $$("[data-v]", box).forEach(b => b.classList.toggle("on", b.dataset.v === pick[box.dataset.pick])));
    $$("[data-what]").forEach(el => { el.textContent = what(); });
    const gl = $(".gline"); if (gl) gl.textContent = game(pick.mode).line + ".";
    paintPicker();
  }
  // Tiles: each continent's shape, from the map
  async function drawShapes(p) {
    const T = await topo110();
    $$("svg.sil", p).forEach(async el => {
      const r = el.dataset.r;
      if (r === "usa") { const U = await UX.usa(), w = el.clientWidth || 104, h = el.clientHeight || 54, path = d3.geoPath(d3.geoAlbersUsa().fitExtent([[3, 3], [w - 3, h - 3]], { type: "FeatureCollection", features: U.feats }));
        el.setAttribute("viewBox", `0 0 ${w} ${h}`); el.innerHTML = U.feats.map(f => `<path class="in" d="${path(f) || ""}"/>`).join(""); return; }
      const w = el.clientWidth || 100, h = el.clientHeight || 54, path = d3.geoPath(regionProj(r, w, h));
      el.setAttribute("viewBox", `0 0 ${w} ${h}`);
      el.innerHTML = T.noAnt.map(f => { const d = path(f); if (!d) return ""; const inside = !!f.c && (r === "world" || UX.inRegion(f.c, r)); return `<path class="${inside ? "in" : "out"}" d="${d}"/>`; }).join("");
    });
  }
  // Tap the map: a little world map whose continents are the buttons
  async function drawPicker(p) {
    const T = await topo110(), box = $(".pickmap", p); if (!box || !box.isConnected) return;
    const w = box.clientWidth || 358, proj = d3.geoPatterson().fitWidth(w, { type: "Sphere" }), path = d3.geoPath(proj);
    const y0 = proj([0, 84])[1], y1 = proj([0, -57])[1], el = $("svg", box);
    el.setAttribute("viewBox", `0 ${y0.toFixed(1)} ${w} ${(y1 - y0).toFixed(1)}`); el.style.height = Math.round(y1 - y0) + "px";
    el.innerHTML = `<rect x="0" y="${y0}" width="${w}" height="${y1 - y0}" fill="var(--sea)"/>` + T.noAnt.map(f => `<path class="pk" d="${path(f)}" data-iso="${f.c ? f.c.iso : ""}"/>`).join("");
    el.onclick = e => {
      const iso = e.target.dataset && e.target.dataset.iso, c = iso && T.W.byIso[iso], ll = proj.invert(d3.pointer(e, el));
      pick.region = c ? regionAt(c, ll ? ll[0] : 0) : "world"; save(); updatePick();
    };
    paintPicker();
  }
  function paintPicker() {
    const box = $(".pickmap"); if (!box) return;
    $$("path.pk", box).forEach(el => {
      const c = el.dataset.iso && topoC(el.dataset.iso);
      el.classList.toggle("on", !!c && (pick.region === "world" || UX.inRegion(c, pick.region)));
    });
    $(".worldchip").classList.toggle("on", pick.region === "world");
    $(".pkname").textContent = pick.region === "world" ? "The whole world" : place(pick.region)[2];
  }
  let byIso = null;
  const topoC = iso => (byIso ? byIso[iso] : null);
  UX.world().then(W => { byIso = W.byIso; });

  // the Sentence menu's words: a card to change them
  function pillSheet(kind) {
    const list = kind === "mode"
      ? games().map(g => `<button type="button" class="opt${pick.mode === g.v ? " on" : ""}" data-v="${g.v}"><b>${g.say}</b><small>${g.line}</small></button>`)
      : WHERE.map(([v, , full]) => `<button type="button" class="opt${pick.region === v ? " on" : ""}" data-v="${v}"><b>${v === "world" ? "The whole world" : full}</b></button>`);
    const s = UX.sheet(`<button type="button" class="x" data-x aria-label="Close">✕</button><h2>${kind === "mode" ? "Which game?" : "Where?"}</h2><div class="opts sheetopts">${list.join("")}</div>`);
    $$("[data-v]", s).forEach(b => { b.onclick = () => { pick[kind] = b.dataset.v; save(); UX.closeSheet(); renderPlay(); }; });
  }
  const anyOf = a => a[Math.floor(Math.random() * a.length)];

  function onMenuClick(e) {
    const t = e.target;
    const go = t.closest("[data-go]"); if (go) { UX.go(go.dataset.go); return; }
    const tab = t.closest("[data-t]"); if (tab) { pane = tab.dataset.t; renderSections(); return; }
    if (t.closest("[data-start]")) { start(); return; }
    if (t.closest("[data-surprise]")) { pick.mode = anyOf(GAMES).v; pick.region = anyOf(WHERE)[0]; save(); renderPlay(); const sl = $(".sline"); if (sl) { sl.classList.remove("flash"); void sl.offsetWidth; sl.classList.add("flash"); } return; }
    const rc = t.closest("[data-recent]"); if (rc) { Object.assign(pick, recent[+rc.dataset.recent]); start(); return; }
    const sh = t.closest("[data-sheet]"); if (sh) { pillSheet(sh.dataset.sheet); return; }
    if (t.closest("[data-countries]")) { UX.sheet(`<button type="button" class="x" data-x aria-label="Close">✕</button><h2>One country's own map</h2><p>The real app has its own map for most countries: Canada's provinces, the UK's counties, India's states and many more. Each has the same six games, in its own words (provinces, counties, regions...).</p><p>This example has the United States, to show how they'd look.</p>`); return; }
    if (t.closest("[data-world]")) { pick.region = "world"; save(); updatePick(); return; }
    const opt = t.closest("[data-pick] [data-v]"); if (opt) { pick[opt.closest("[data-pick]").dataset.pick] = opt.dataset.v; save(); updatePick(); }
  }

  // ---------- in a game: room for a floating question, a big ✓ or ✗, a banner ----------
  UX.mapInset = el => {
    const sec = S.game === "full" && el.closest('section[data-screen="game"]'); if (!sec) return {};
    const r = el.getBoundingClientRect(), qb = $(".qbar", sec);
    const low = [$(".gamebtns", sec), $(".nameinput", sec) && $(".nameinput", sec).parentElement].filter(Boolean);
    const extra = UX.last && (UX.last.mode === "flag" || UX.last.mode === "nameflag") ? 96 : 34; // (the question isn't written yet: a line, or a flag and a line)
    return { t: qb ? Math.max(0, qb.getBoundingClientRect().bottom - r.top + extra) : 0,
      b: low.length ? Math.max(0, r.bottom - Math.min(...low.map(x => x.getBoundingClientRect().top)) + 6) : 0 };
  };
  let askHTML = "", fbTimer = 0;
  UX.on("ask", d => { askHTML = d.ask.innerHTML; $$(".fbanner").forEach(x => x.remove()); });
  UX.on("answer", d => {
    if (S.fb === "stamp") {
      const zone = $(".mapzone", d.sec); if (!zone) return;
      const el = document.createElement("div"); el.className = "stamp " + (d.ok ? "ok" : d.skipped ? "skip" : "no"); el.setAttribute("aria-hidden", "true");
      el.textContent = d.ok ? "✓" : d.skipped ? "–" : "✗"; zone.appendChild(el); setTimeout(() => el.remove(), 1050);
    }
    if (S.fb === "banner") {
      const a = d.a; d.ask.className = "ask"; d.ask.innerHTML = askHTML; // (the question stays; the banner says what happened)
      const head = d.ok ? "Right!" : d.skipped ? "Skipped" : "Not quite";
      const nm = a.kind === "namecap" ? `${a.c.capitals[0]}, the capital of ${a.name}` : a.name, typed = ["name", "namecap", "nameflag"].includes(a.kind);
      const line = d.ok ? (a.kind === "continent" ? a.cont : nm) : d.skipped ? `${a.name} is marked ✓ on the map`
        : typed ? `It's ${nm}` : `That was ${d.got ? d.got.name : "?"}. ${a.kind === "continent" ? a.cont : a.name} is marked ✓`;
      $$(".fbanner").forEach(x => x.remove());
      const el = document.createElement("div"); el.className = "fbanner " + (d.ok ? "ok" : "no"); el.setAttribute("role", "status");
      el.innerHTML = `<span class="fbic">${d.ok ? "✓" : d.skipped ? "–" : "✗"}</span><span><b>${head}</b><br>${esc(line)}</span>`;
      d.sec.appendChild(el); clearTimeout(fbTimer); fbTimer = setTimeout(() => el.remove(), d.wait - 60);
    }
  });

  // ---------- the end screen ----------
  let lastEnd = null;
  UX.on("end", d => { lastEnd = d; renderEnd(); });
  function renderEnd() {
    const d = lastEnd; if (!d) return;
    const sec = d.sec, g = d.g, res = g.results, n = d.n, of = d.of, frac = of ? n / of : 0;
    let btns = $(".endbtns", sec);
    if (!btns) { btns = document.createElement("div"); btns.className = "endbtns"; ["[data-again]", "[data-practise]", "[data-another]"].forEach(s => btns.appendChild($(s, sec))); sec.appendChild(btns); }
    let list = $(".reslist", sec);
    if (!list) { list = document.createElement("div"); list.className = "reslist"; sec.appendChild(list); }
    const body = $(".resbody", sec);
    const mark = r => (r.ok ? "✓" : r.skipped ? "–" : "✗"), nameOf = r => (r.a.kind === "history" ? r.a.who + " → " + r.a.name : r.a.kind === "namecap" ? `${r.a.c.capitals[0]} (${r.a.name})` : r.a.name);
    const note = r => (r.ok ? "right" : r.skipped ? "skipped" : ["name", "namecap", "nameflag"].includes(r.a.kind) ? "not this time" : "you tapped " + (r.got ? r.got.name : "?"));
    const rows = `<ul class="answers">${res.map((r, i) => `<li data-i="${i}" data-log="answer: ${esc(r.a.name)}"><span>${mark(r)} ${esc(nameOf(r))}</span><span class="${r.ok ? "ok" : "no"}">${esc(note(r))}</span></li>`).join("")}</ul>`;
    const head = `<div class="sectionlabel">Your answers <small>(tap one to see it on the map)</small></div>`;
    if (S.end === "ring") {
      const C = 2 * Math.PI * 52, stars = frac === 1 ? 3 : frac >= 0.6 ? 2 : frac > 0 ? 1 : 0;
      body.innerHTML = `<div class="ringbox"><svg class="scorering" viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="52" class="bg"/><circle cx="60" cy="60" r="52" class="fg" transform="rotate(-90 60 60)" style="stroke-dasharray:0 ${C}" data-to="${(C * frac).toFixed(1)} ${C.toFixed(1)}"/></svg>
          <div class="ringtxt"><b>${n}</b><small>of ${of} right</small></div></div>
        <div class="stars" role="img" aria-label="${stars} stars out of 3">${[1, 2, 3].map(i => `<span class="${i <= stars ? "lit" : ""}">★</span>`).join("")}</div><p class="praise">${esc(d.praise)}</p>`;
      list.innerHTML = head + `<div class="atiles">${res.map((r, i) => `<button type="button" class="atile ${r.ok ? "ok" : "no"}${r.a.c ? "" : " noimg"}" data-i="${i}" data-log="answer: ${esc(r.a.name)}">${r.a.c ? `<img src="${UX.flagSrc(r.a.c)}" alt="">` : ""}<span class="nm">${esc(nameOf(r))}</span><span class="mk">${mark(r)}</span><small>${esc(note(r))}</small></button>`).join("")}</div>`;
      requestAnimationFrame(() => requestAnimationFrame(() => { const fg = $(".scorering .fg", body); if (fg) fg.style.strokeDasharray = fg.dataset.to; }));
    } else if (S.end === "party") {
      const medal = frac === 1 ? "🏆" : frac >= 0.8 ? "🥇" : frac >= 0.5 ? "🥈" : frac > 0 ? "🥉" : "🌱";
      body.innerHTML = `<div class="party"><div class="medal">${medal}</div><div class="big">${n} / ${of}</div><p class="praise">${esc(d.praise)}</p></div>`;
      list.innerHTML = `<details class="adv fold"><summary>See your answers (${res.length})</summary>${rows}</details>`;
      if ((frac >= 0.5 || d.isBest) && UX.current() === "results") confetti(sec);
    } else {
      body.innerHTML = `<div class="results"><div class="big">${n} / ${of}</div><p class="best">${esc(d.praise)}</p></div>`;
      list.innerHTML = head + rows;
    }
    $$("[data-i]", list).forEach(el => { el.onclick = () => UX.review(g, +el.dataset.i); });
  }
  function confetti(sec) {
    if (still) return;
    $$(".confetti").forEach(x => x.remove());
    const box = document.createElement("div"); box.className = "confetti"; box.setAttribute("aria-hidden", "true");
    const cols = ["var(--accent)", "var(--good)", "var(--flash)", "var(--bad)", "#7c5cff", "#2bb3c0"];
    box.innerHTML = Array.from({ length: 44 }, (_, i) => `<i style="left:${(Math.random() * 100).toFixed(1)}%;background:${cols[i % cols.length]};--dx:${Math.round(Math.random() * 80 - 40)}px;--r:${Math.round(360 + Math.random() * 540)}deg;animation-delay:${(Math.random() * 0.5).toFixed(2)}s;animation-duration:${(1.7 + Math.random() * 1.3).toFixed(2)}s"></i>`).join("");
    sec.appendChild(box); setTimeout(() => box.remove(), 3800);
  }
  // an example end screen (4 of 6 right), not counted as a game
  async function demoEnd() {
    const W = await UX.world(), by = iso => W.byIso[iso];
    const plan = [["FRA", "FRA"], ["ITA", "ITA"], ["LUX", "BEL"], ["ALB", "ALB"], ["MDA", null], ["NOR", "NOR"]];
    const asks = plan.map(([iso]) => ({ kind: "find", c: by(iso), name: by(iso).name }));
    const results = plan.map(([iso, got], i) => ({ a: asks[i], got: got ? by(got) : null, ok: got === iso, skipped: !got }));
    UX.last = { mode: "find", region: "europe", label: "Countries", what: "Find the country · Europe" };
    if (UX.current() !== "results") UX.go("results");
    UX.end({ cfg: UX.last, asks, results, kids: false, demo: true });
  }
  const tryGame = () => UX.play({ mode: "find", region: "europe", label: "Countries", what: "Find the country · Europe" }, UX.current() === "game");

  // ---------- switching ----------
  function apply(k) {
    PARTS.forEach(a => { root.dataset[a.k] = S[a.k]; });
    if (S.look === "glass" && S.mode === "dark") root.dataset.look = "night"; // (Night is Glass's dark mode)
    if (!k || k === "title" || k === "hdr" || k === "sections") { renderTop(); renderSections(); renderFoot(); }
    if (!k || k === "menu") renderPlay();
    if (!k || k === "look" || k === "mode") { drawBg(); Globe.refresh(); }
    if (k === "end") renderEnd();
    if (k === "game" && UX.current() === "game" && UX.last) UX.play(UX.last, true); // (the map is sized for its layout: start again)
    showBar();
  }
  const set = (k, v) => { S[k] = v; save(); apply(k); };
  const isMix = i => PARTS.every(a => S[a.k] === Object.assign({}, DEFAULTS, MIXES[i][1])[a.k]);
  function useMix(i) {
    const before = Object.assign({}, S);
    Object.assign(S, DEFAULTS, MIXES[i][1]); save();
    apply();
    if (before.end !== S.end) renderEnd();
    if (before.game !== S.game && UX.current() === "game" && UX.last) UX.play(UX.last, true);
  }

  // ---------- the Variants panel (a test helper, like Tasks: not part of the design) ----------
  function panel() {
    const wrap = document.createElement("div");
    wrap.innerHTML = `<div class="mxtab"><button type="button" aria-expanded="false">Variants</button></div><div class="mxpanel" hidden><div class="in" role="dialog" aria-label="Variants"></div></div>`;
    document.body.appendChild(wrap);
    const P = $(".mxpanel", wrap), inner = $(".in", P), tab = $(".mxtab button", wrap);
    const html = () => {
      let out = `<div class="mxhead"><b>Mix and match</b><button type="button" data-hide>Hide</button></div>
        <p class="mxnote">Tap an option to see it straight away. Tap <b>♡ Like</b> to mark the option you like for that part (you can like more than one). Everything is kept on this phone.</p>
        <div class="mxsec">Ready-made mixes</div><div class="mxchips">${MIXES.map(([n], i) => `<button type="button" data-mix="${i}" class="${isMix(i) ? "on" : ""}">${n}</button>`).join("")}</div>`;
      for (const a of ASPECTS) {
        if (a.group) { out += `<div class="mxsec"><span>${a.group}</span>${a.show ? `<button type="button" class="mxshow" data-show="${a.show}">${a.showLabel}</button>` : ""}</div>`; continue; }
        const cur = a.opts.find(o => o[0] === S[a.k]), lk = likes[a.k] || [], liked = lk.includes(S[a.k]);
        out += `<div class="mxrow"><div class="mxrh"><b>${a.name}</b><button type="button" class="mxlike${liked ? " on" : ""}" data-like="${a.k}" aria-pressed="${liked}">${liked ? "♥ Liked" : "♡ Like"}</button></div>
          <div class="mxchips">${a.opts.map(([v, l]) => `<button type="button" data-k="${a.k}" data-v="${v}" class="${S[a.k] === v ? "on" : ""}">${lk.includes(v) ? "♥ " : ""}${l}</button>`).join("")}</div>
          <p class="mxdesc">${cur[2]}</p></div>`;
      }
      return out + `<div class="mxfoot"><button type="button" data-copy>Copy my picks</button><button type="button" data-reset>Back to the starting point</button></div>
        <p class="mxnote">Your picks and likes also show on the <a href="index.html#results">results page</a>.</p>`;
    };
    const open = on => { P.hidden = !on; tab.setAttribute("aria-expanded", on); if (on) { const st = inner.scrollTop; inner.innerHTML = html(); inner.scrollTop = st; } };
    tab.onclick = () => open(P.hidden);
    inner.addEventListener("click", async e => {
      const b = e.target.closest("button"); if (!b) return;
      if (b.dataset.hide !== undefined) { open(false); return; }
      if (b.dataset.show) { open(false); if (b.dataset.show === "menu") { if (UX.current() !== "menu") UX.home("menu"); } else if (b.dataset.show === "game") tryGame(); else demoEnd(); return; }
      if (b.dataset.copy !== undefined) {
        const text = picksText();
        try { await navigator.clipboard.writeText(text); } catch (err) { const ta = document.createElement("textarea"); ta.value = text; document.body.appendChild(ta); ta.select(); document.execCommand("copy"); ta.remove(); }
        b.textContent = "Copied ✓"; return;
      }
      if (b.dataset.k) set(b.dataset.k, b.dataset.v);
      else if (b.dataset.like) { const k = b.dataset.like, lk = likes[k] = likes[k] || [], i = lk.indexOf(S[k]); if (i >= 0) lk.splice(i, 1); else lk.push(S[k]); save(); }
      else if (b.dataset.mix !== undefined) useMix(+b.dataset.mix);
      else if (b.dataset.reset !== undefined) useMix(0);
      open(true);
    });
  }

  // ---------- start ----------
  UX.addShared({ backLabel: "Menu", chooseAnother: () => UX.home("menu") });
  $('section[data-screen="menu"]').addEventListener("click", onMenuClick);
  $(".mxbar").addEventListener("click", onMenuClick);
  UX.onShow(id => { showBar(); if (id === "menu") { renderPlay(); fitTop(); Globe.refresh(); } });
  apply();
  panel();
  UX.init("MX", UX.TASKS, "menu", { small: "circles" });
  save();
  window.MX = { S, set, useMix, demoEnd, tryGame, pick, MIXES }; // (for the scripted checks)
})();
