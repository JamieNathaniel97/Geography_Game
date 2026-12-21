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
      ["globe", "Big globe", "The splash screen's globe turning above the menu, with the name under it."],
      ["logo", "Logo", "A small spinning globe and \"Gaia Quest\"."]] },
    { k: "menu", name: "Choosing a game", opts: [
      ["steps", "Two steps", "Choose where (a continent or one country) and press Next; then choose the game and press Start, as in the app."],
      ["tiles", "Tiles, one screen", "The game tiles and the places on one screen, with Start at the bottom."],
      ["list", "List", "As in M: the game, then where, then Start."],
      ["pinned", "Start at the bottom", "The same, but Start is always on screen at the bottom, under your thumb."],
      ["map", "Tap the map", "Choose where by tapping a continent on a little world map."]] },
    { k: "icons", name: "Game icons", opts: [
      ["line", "Outline", "Drawn lines, one weight, like the Help and Settings icons."],
      ["solid", "Solid", "Filled shapes."],
      ["duo", "Two-tone", "Lines over a soft fill."],
      ["badge", "Coloured circles", "A white icon in a circle: a colour for each kind of game."],
      ["sketch", "Hand-drawn", "Wobbly pencil lines."],
      ["maps", "Real pictures", "A continent's shape, the shape with a capital's star, and real flags."],
      ["none", "Words only", "No icons: bigger words."]] },
    { k: "where", name: "One country (on the Where screen)", opts: [
      ["toggle", "Switch at the top", "Continents | One country: the second shows a searchable list of countries."],
      ["search", "A search box", "Type a country's name under the continents; popular ones shown until you type."],
      ["tile", "A tile with the continents", "A \"One country\" tile under the continents opens the list."],
      ["cards", "A row of cards", "Popular countries in a row you swipe sideways; the last card opens the full list."]] },
    { k: "sections", name: "Play, Learn, Earth", opts: [
      ["segment", "Switch", "One bar split in three, like a light switch."],
      ["bottom", "Bottom bar", "Along the bottom of the screen, with icons, within thumb reach."]] },
    { k: "hdr", name: "Help and Settings", opts: [
      ["stack", "Icons with words", "Top right: an icon with its word underneath."]] },
    { group: "In a game", show: "game", showLabel: "▶ Try a game" },
    { k: "gbox", name: "Count, clock and arrows", opts: [
      ["in", "In the box", "The arrows either side of the name; the count and the clock under it."],
      ["out", "Under the box", "The box has only the name; the arrows, count and clock sit in a strip under it."],
      ["split", "Arrows in, numbers under", "The arrows either side of the name; the count and the clock in a strip under the box."]] },
    { k: "zoom", name: "Zoom buttons", opts: [
      ["right", "Right", "Bottom right, as today."],
      ["left", "Left", "Bottom left, for left thumbs."],
      ["none", "None", "Pinch to zoom only."]] },
  ];
  const PARTS = ASPECTS.filter(a => a.k);
  const DEFAULTS = Object.fromEntries(PARTS.map(a => [a.k, a.opts[0][0]]));
  const MIXES = [
    ["Your picks", { title: "globe", icons: "line", where: "toggle", gbox: "in" }],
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
  // the countries' own maps (maps.json, from tools/build_mix_maps.py): their names and their parts' words
  let MAPS = null;
  const mapOf = r => (MAPS && MAPS.by[r]) || null;
  const words = r => { const m = mapOf(r); return m ? [m.noun, m.nouns, m.Nouns] : r === "usa" ? ["state", "states", "States"] : ["country", "countries", "Countries"]; };
  const local = (g, r) => { const [n, ns, Ns] = words(r), f = t => t.replace(/\{Ns\}/g, Ns).replace(/\{ns\}/g, ns).replace(/\{n\}/g, n); return Object.fromEntries(Object.entries(g).map(([k, v]) => [k, f(v)])); };
  const games = () => GAMES.map(g => local(g, pick.region));
  // [key, chip, name, in a sentence]
  const WHERE = [["world", "World", "The world", "the world"], ["europe", "Europe", "Europe", "Europe"], ["africa", "Africa", "Africa", "Africa"],
    ["asia", "Asia", "Asia", "Asia"], ["namerica", "N. America", "North America", "North America"], ["samerica", "S. America", "South America", "South America"],
    ["oceania", "Oceania", "Oceania", "Oceania"]];
  // one country's own map (the real app has them for most countries; this example has the United States)
  const COUNTRIES = [["usa", "USA", "The United States", "the United States", "50 states"]];
  const POPULAR = ["usa", "c:ca", "c:au", "c:fr", "c:de", "c:it", "c:es", "c:br", "c:in", "c:cn", "c:jp", "c:mx"];
  const game = v => local(GAMES.find(g => g.v === v) || GAMES[0], pick.region);
  const place = r => { const m = mapOf(r); if (m) return [r, m.name, m.name, m.name, `${m.n} ${m.nouns}`]; return WHERE.concat(COUNTRIES).find(w => w[0] === r) || WHERE[0]; };
  const what = () => `${game(pick.mode).name} · ${place(pick.region)[2]}`;
  function start() {
    const g = game(pick.mode);
    recent = [{ mode: pick.mode, region: pick.region }].concat(recent.filter(r => r.mode !== pick.mode || r.region !== pick.region)).slice(0, 3);
    save();
    playReal({ mode: pick.mode, region: pick.region, label: g.label, what: what() });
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
    hero.innerHTML = S.title === "globe" ? `<canvas class="spin" aria-hidden="true"></canvas><div class="mname">Gaia Quest</div>` : "";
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
  // ---------- the games' icons, in the style chosen (Variants: Game icons) ----------
  // each game shows what it's about: a place (a folded map), a capital (a columned building) or a flag; More games a compass
  const SUBJ = { find: "place", name: "place", capital: "capital", namecap: "capital", flag: "flag", nameflag: "flag", more: "more" };
  const GLYPH = {
    place: { line: `<path d="M3.5 6.5 9 4.5l6 2 5.5-2v13L15 19.5l-6-2-5.5 2z"/><path d="M9 4.5v13M15 6.5v13"/>`,
      fill: `<path d="M3 6.3 8.6 4.2v14.6L3 20.9zM10 4.2l4.6 1.7v14.6L10 18.8zM16 5.9l5-1.8v14.6l-5 1.8z"/>` },
    capital: { line: `<path d="M3.5 9.5 12 4.5l8.5 5z"/><path d="M5.5 10.5v7M10 10.5v7M14 10.5v7M18.5 10.5v7M3.5 19.5h17"/>`,
      fill: `<path d="M12 3.4 21.2 9.2H2.8z"/><rect x="4.3" y="10.6" width="3" height="7" rx=".7"/><rect x="8.8" y="10.6" width="2.6" height="7" rx=".7"/><rect x="12.6" y="10.6" width="2.6" height="7" rx=".7"/><rect x="16.7" y="10.6" width="3" height="7" rx=".7"/><rect x="2.8" y="18.6" width="18.4" height="2.6" rx=".9"/>` },
    flag: { line: `<path d="M5.5 21V3.8"/><path d="M5.5 4.5h12l-2.6 4 2.6 4h-12"/>`,
      fill: `<rect x="4.2" y="2.8" width="2.4" height="18.8" rx="1.1"/><path d="M7.4 3.9h11.4l-2.9 4.4 2.9 4.4H7.4z"/>` },
    more: { line: `<circle cx="12" cy="12" r="8.8"/><path d="m15.6 8.4-2.2 5-5 2.2 2.2-5z"/>`,
      fill: `<path fill-rule="evenodd" d="M12 2.5a9.5 9.5 0 1 1 0 19 9.5 9.5 0 0 1 0-19zm3.9 5.6-5.6 2.2-2.2 5.6 5.6-2.2z"/>` },
  };
  const BADGE = { place: "#2a9d8f", capital: "#d9902b", flag: "#d8483a", more: "#6c63d9" };
  const SAMPLE_FLAGS = ["FRA", "JPN", "BRA"];
  const gsvg = (inner, attrs = "") => `<svg class="gico" viewBox="0 0 24 24" aria-hidden="true" ${attrs}>${inner}</svg>`;
  function gicon(v) {
    const k = SUBJ[v] || "place", G = GLYPH[k], st = `fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"`;
    switch (S.icons) {
      case "solid": return `<span class="gic gi-solid">${gsvg(G.fill, `fill="currentColor"`)}</span>`;
      case "duo": return `<span class="gic gi-duo">${gsvg(`<g fill="currentColor" opacity=".28">${G.fill}</g><g ${st}>${G.line}</g>`)}</span>`;
      case "badge": return `<span class="gic gi-badge" style="background:${BADGE[k]}">${gsvg(G.line, st.replace("1.8", "2"))}</span>`;
      case "sketch": return `<span class="gic gi-sketch">${gsvg(`<g ${st.replace("1.8", "2.1")} filter="url(#gq-rough)">${G.line}</g><g ${st.replace("1.8", ".9")} opacity=".45" transform="translate(.7 .5)" filter="url(#gq-rough2)">${G.line}</g>`)}</span>`;
      case "maps":
        if (k === "flag") return `<span class="gic gi-flags">${SAMPLE_FLAGS.map(f => `<img src="../../data/flags/${f}.webp" alt="">`).join("")}</span>`;
        if (k === "more") return `<span class="gic gi-line">${gsvg(G.line, st)}</span>`;
        return `<span class="gic gi-map"><svg class="sil mini" data-r="africa" aria-hidden="true"></svg>${k === "capital" ? `<b class="star">★</b>` : ""}</span>`;
      case "none": return "";
      default: return `<span class="gic gi-line">${gsvg(G.line, st)}</span>`;
    }
  }
  // the pencil lines' wobble (SVG filters, once)
  document.body.insertAdjacentHTML("beforeend", `<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="gq-rough"><feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="2.4"/></filter><filter id="gq-rough2"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="1" seed="9"/><feDisplacementMap in="SourceGraphic" scale="3"/></filter></svg>`);

  // ---------- two steps: where (Next), then the game (Start), as in the app ----------
  // can this map play this game? (flags and capitals: not every country's parts have them)
  const fits = (r, mode) => { const m = mapOf(r); if (!m) return true; const have = SUBJ[mode] === "flag" ? m.flags : SUBJ[mode] === "capital" ? m.caps : m.n; return have >= Math.min(5, m.n); };
  const noFit = mode => (SUBJ[mode] === "flag" ? "No flags here" : "No capitals here");
  const tileOf = g => { const ok = fits(pick.region, g.v);
    return `<button type="button" class="gtile${pick.mode === g.v && ok ? " on" : ""}" ${ok ? `data-v="${g.v}"` : "disabled"}>${gicon(g.v)}<b>${g.tile}</b>${ok ? "" : `<small class="nofit">${noFit(g.v)}</small>`}</button>`; };
  const gameRows = list => `<div class="sectionlabel">Find it on the map</div>
      <div class="gtiles g3 icons-${S.icons}" data-pick="mode">${list.filter(g => g.grp === "find").map(tileOf).join("")}</div>
      <div class="sectionlabel">Type the answer</div>
      <div class="gtiles g3 icons-${S.icons}" data-pick="mode">${list.filter(g => g.grp === "type").map(tileOf).join("")}</div>`;
  const flagImg = iso => `<img class="cflag" src="../../data/flags/${iso}.webp" alt="" loading="lazy">`;
  const placeLine = () => { const m = mapOf(pick.region); return m ? `${m.name} · ${m.n} ${m.nouns}` : place(pick.region)[2]; };
  const nextBar = () => `<div class="startbar"><button type="button" class="go" data-next><span>Next ›</span><small>${esc(placeLine())}</small></button></div>`;
  let wtab = "cont", cq = "";
  const openConts = new Set();
  // a continent's heading: open or close its countries (no redraw, so the list stays where it is)
  function toggleCont(h) {
    const ct = h.dataset.cont, open = !openConts.has(ct);
    if (open) openConts.add(ct); else openConts.delete(ct);
    h.classList.toggle("open", open); h.setAttribute("aria-expanded", open); h.nextElementSibling.hidden = !open;
  }
  // step 1: the continents, and one country's own map (in the layout chosen: Variants, One country)
  function whereBody() {
    const m = mapOf(pick.region), isC = !!m;
    const contTiles = () => `<div class="rtiles" data-pick="region">${WHERE.map(([v, , full]) => `<button type="button" class="rtile${v === "world" ? " wide" : ""}${pick.region === v ? " on" : ""}" data-v="${v}"><svg class="sil" data-r="${v}" aria-hidden="true"></svg><b>${v === "world" ? "The whole world" : full}</b></button>`).join("")}</div>`;
    const chosen = isC ? `<div class="rtiles" data-pick="region"><button type="button" class="rtile wide on cchosen" data-v="${pick.region}">${flagImg(m.iso)}<span class="rtx"><b>${esc(m.name)}</b><small>${m.n} ${esc(m.nouns)}</small></span>${S.where === "toggle" ? "" : `<span class="chg" data-picker>Change</span>`}</button></div>` : "";
    const chip = isC ? `<div class="cchip">${flagImg(m.iso)}<b>${esc(m.name)}</b><button type="button" class="cx" data-clear aria-label="Clear: play the whole world instead">×</button></div>` : "";
    if (S.where === "toggle") return `<div class="seg wseg"><button type="button" class="${wtab === "cont" ? "on" : ""}" data-wtab="cont">Continents</button><button type="button" class="${wtab === "one" ? "on" : ""}" data-wtab="one">One country</button></div>
        ${wtab === "cont" ? contTiles() : chip + countryList(false)}`;
    if (S.where === "tile") return contTiles() + `<div class="sectionlabel">Or one country's own map</div>${chosen || `<div class="rtiles"><button type="button" class="rtile wide onec" data-picker><span class="fstrip">${["USA", "FRA", "JPN", "BRA", "IND"].map(flagImg).join("")}</span><span class="rtx"><b>One country ›</b><small>Its states, provinces or regions</small></span></button></div>`}`;
    if (S.where === "cards") {
      const pop = POPULAR.filter(mapOf), order = isC ? [pick.region].concat(pop.filter(r => r !== pick.region)) : pop;
      return contTiles() + `<div class="sectionlabel">Or one country's own map</div>
        <div class="ccards" data-pick="region">${order.map(r => { const c = mapOf(r); return `<button type="button" class="ccard${pick.region === r ? " on" : ""}" data-v="${r}">${flagImg(c.iso)}<b>${esc(c.name)}</b><small>${c.n} ${esc(c.nouns)}</small></button>`; }).join("")}
          <button type="button" class="ccard all" data-picker><span class="allic">›</span><b>All countries</b><small>${MAPS ? MAPS.list.length : ""} maps</small></button></div>`;
    }
    return contTiles() + `<div class="sectionlabel">Or one country's own map</div>${chip}${countryList(true)}`;
  }
  // step 2: the six games, in the chosen map's own words; the ones it can't play are greyed
  function renderGames() {
    const sec = $('section[data-screen="games"]'); if (!sec) return;
    if (!fits(pick.region, pick.mode)) { pick.mode = (GAMES.find(g => fits(pick.region, g.v)) || GAMES[0]).v; save(); }
    const m = mapOf(pick.region), pic = m ? flagImg(m.iso) : `<svg class="sil" data-r="${pick.region}" aria-hidden="true"></svg>`;
    sec.innerHTML = `<div class="top"><button type="button" class="back">‹ Back</button><h1>Choose a game</h1></div>
      <div class="wgame"><span class="wpic">${pic}</span><div class="wtx"><small>You're playing</small><b>${esc(m ? m.name : place(pick.region)[2])}</b></div><button type="button" class="chip" data-stepback>Change</button></div>
      ${gameRows(games())}<p class="lead gline">${esc(game(pick.mode).line)}.</p>
      ${startBar()}`;
    drawShapes(sec);
  }
  function wireSearch(box, popularFirst) {
    const inp = $(".csearch", box); if (!inp) return;
    inp.value = cq;
    inp.oninput = () => { cq = inp.value; $(".clist", box).outerHTML = countryItems(popularFirst); };
  }
  // the countries with their own map: a search box and a list, by continent (or the popular ones until you type)
  const countryList = popularFirst => `<div class="cpick"><input class="csearch" type="search" placeholder="Search for a country" autocomplete="off" spellcheck="false">${countryItems(popularFirst)}</div>`;
  const fold = x => x.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
  function countryItems(popularFirst) {
    if (!MAPS) return `<div class="clist"><p class="lead">Loading the countries…</p></div>`;
    const q = fold(cq.trim());
    const row = c => `<button type="button" class="crow${pick.region === c.r ? " on" : ""}" data-v="${c.r}">${flagImg(c.iso)}<span class="rtx"><b>${esc(c.name)}</b><small>${c.n} ${esc(c.nouns)}</small></span></button>`;
    if (q) { const hits = MAPS.list.filter(c => fold(c.name).includes(q)).slice(0, 30); return `<div class="clist" data-pick="region">${hits.length ? hits.map(row).join("") : `<p class="lead">No country by that name has its own map yet.</p>`}</div>`; }
    if (popularFirst) return `<div class="clist" data-pick="region"><div class="clabel">Popular</div>${POPULAR.map(mapOf).filter(Boolean).slice(0, 6).map(row).join("")}</div>`;
    const conts = ["Europe", "Asia", "Africa", "North America", "South America", "Oceania"];
    return `<div class="clist" data-pick="region">${conts.map(ct => { const L = MAPS.list.filter(c => (c.cont || [])[0] === ct), open = openConts.has(ct);
      return `<button type="button" class="chead${open ? " open" : ""}" data-cont="${ct}" aria-expanded="${open}"><b>${ct}</b><small>${L.length}</small><i>›</i></button><div class="cgrp"${open ? "" : " hidden"}>${L.map(row).join("")}</div>`; }).join("")}</div>`;
  }
  // the full list in a card (the tile and the cards layouts, and Change)
  function pickerSheet() {
    cq = "";
    const s = UX.sheet(`<button type="button" class="x" data-x aria-label="Close">✕</button><h2>One country's own map</h2><p class="lead">Play its states, provinces or regions.</p>${countryList(false)}`);
    s.classList.add("tall");
    wireSearch(s, false);
    s.addEventListener("click", e => { const h = e.target.closest("[data-cont]"); if (h) { toggleCont(h); return; } const b = e.target.closest("[data-v]"); if (b) { pick.region = b.dataset.v; save(); UX.closeSheet(); renderPlay(); } });
  }
  // step 1's taps (the menu's own handler passes them here first)
  function onWhereTap(t) {
    const h = t.closest("[data-cont]"); if (h) { toggleCont(h); return true; }
    if (t.closest("[data-clear]")) { pick.region = "world"; save(); renderPlay(); return true; }
    if (t.closest("[data-picker]")) { pickerSheet(); return true; }
    const wt = t.closest("[data-wtab]"); if (wt) { wtab = wt.dataset.wtab; renderPlay(); return true; }
    const opt = t.closest('[data-pick="region"] [data-v]'); if (opt) { pick.region = opt.dataset.v; save(); const y = window.scrollY; renderPlay(); window.scrollTo(0, y); return true; }
    return false;
  }
  function onGamesClick(e) {
    const t = e.target;
    if (t.closest("[data-stepback]")) { UX.back(); return; }
    const go = t.closest("[data-go]"); if (go) { UX.go(go.dataset.go); return; }
    if (t.closest("[data-start]")) { start(); return; }
    const opt = t.closest('[data-pick="mode"] [data-v]'); if (opt) { pick.mode = opt.dataset.v; save(); const y = window.scrollY; renderGames(); window.scrollTo(0, y); }
  }
  const MENUS = {
    steps: () => `<div class="sectionlabel">Where would you like to play?</div>${whereBody()}
      <div class="sectionlabel">Or something different</div>
      <div class="gtiles"><button type="button" class="gtile wide" data-go="more">${gicon("more")}<span class="gtx"><b>More games</b><small>History, lakes, landmarks, airports</small></span><i class="chev">›</i></button></div>
      ${nextBar()}`,
    list: () => `<div class="sectionlabel">1. Choose a game</div>${gameOpts()}<div class="sectionlabel">2. Where</div>${whereChips()}
      <button type="button" class="go" data-start>Start: <span data-what>${esc(what())}</span></button>${moreBtn()}`,
    pinned: () => `<div class="sectionlabel">Choose a game</div>${gameOpts("", true)}<div class="sectionlabel">Where?</div>${whereChips()}${startBar()}`,
    tiles: () => {
      return `${gameRows(games())}
      <p class="lead gline">${game(pick.mode).line}.</p>
      <div class="gtiles"><button type="button" class="gtile wide" data-go="more">${gicon("more")}<span class="gtx"><b>More games</b><small>History, lakes, landmarks, airports</small></span><i class="chev">›</i></button></div>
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
    if (S.menu === "tiles" || S.menu === "steps") drawShapes(p);
    if (S.menu === "steps") wireSearch(p, S.where === "search");
    if (S.menu === "map") drawPicker(p);
  }
  // after a new choice: mark it, and rewrite the labels that name it
  let shownNoun = null;
  function updatePick() {
    const nn = words(pick.region)[0];
    if (S.menu !== "steps" && shownNoun && nn !== shownNoun) { renderPlay(); return; } // (a country's map: the games' words change)
    $$("[data-pick]").forEach(box => $$("[data-v]", box).forEach(b => b.classList.toggle("on", b.dataset.v === pick[box.dataset.pick])));
    $$("[data-what]").forEach(el => { el.textContent = what(); });
    const wg = local(GAMES.find(g => g.v === pick.mode) || GAMES[0], S.menu === "steps" ? "world" : pick.region);
    $$("[data-gname]").forEach(el => { el.textContent = wg.name; });
    const gl = $(".gline"); if (gl) gl.textContent = wg.line + ".";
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
  UX.maps().then(M => { MAPS = M; if (mapOf(pick.region)) wtab = "one"; if (UX.current() === "games") renderGames(); else renderPlay(); });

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
    if (t.closest("[data-next]")) { UX.go("games"); return; }
    if (S.menu === "steps" && onWhereTap(t)) return;
    if (t.closest("[data-surprise]")) { pick.mode = anyOf(GAMES).v; pick.region = anyOf(WHERE)[0]; save(); renderPlay(); const sl = $(".sline"); if (sl) { sl.classList.remove("flash"); void sl.offsetWidth; sl.classList.add("flash"); } return; }
    const rc = t.closest("[data-recent]"); if (rc) { Object.assign(pick, recent[+rc.dataset.recent]); start(); return; }
    const sh = t.closest("[data-sheet]"); if (sh) { pillSheet(sh.dataset.sheet); return; }
    if (t.closest("[data-countries]")) { UX.sheet(`<button type="button" class="x" data-x aria-label="Close">✕</button><h2>One country's own map</h2><p>The real app has its own map for most countries: Canada's provinces, the UK's counties, India's states and many more. Each has the same six games, in its own words (provinces, counties, regions...).</p><p>This example has the United States, to show how they'd look.</p>`); return; }
    if (t.closest("[data-world]")) { pick.region = "world"; save(); updatePick(); return; }
    const opt = t.closest("[data-pick] [data-v]"); if (opt) { pick[opt.closest("[data-pick]").dataset.pick] = opt.dataset.v; save(); updatePick(); }
  }

  // ---------- in a game: room for a floating question, a big ✓ or ✗, a banner ----------
  UX.mapInset = el => {
    const rg = el.closest('section[data-screen="rgame"]');
    if (rg) { const r = rg.getBoundingClientRect(), low = [$(".rstrip", rg), $(".rbox", rg)].filter(x => x && x.offsetParent).map(x => x.getBoundingClientRect().bottom);
      return { t: Math.max(0, Math.max(...low) - r.top + 4), b: 64 }; }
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
  const tryGame = () => playReal({ mode: pick.mode, region: pick.region });

  // ---------- the game, played as the app plays it (round 4: the user's own gameplay, only the look is new) ----------
  // Find games: the whole region; a right tap goes green; a wrong one turns the asked country red, flashes the tapped one
  // and says "Missed" at the bottom, then the next one comes straight away (no marks, no flying to it). ‹ › go round the
  // ones left. Name games: tap any country, then type (no OK: it's taken as soon as it's right). Name the flags: a grid of
  // flags with a box under each. Give up asks twice; at the end tap any country to see its name. (The ✓ / ✗ marks and the
  // flying map stay in ux2.js, for a kids' mode.)
  let R = null;
  const capOf = c => (c.capitals || [])[0] || "";
  const shuffle = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const fmtClock = s => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`;
  const BULB = `<svg viewBox="0 0 24 24" width="17" height="17" aria-hidden="true"><path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.6 10.8c.7.6 1.1 1.3 1.1 2.2h5c0-.9.4-1.6 1.1-2.2A6 6 0 0 0 12 3z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/></svg>`;
  async function playReal(cfg) {
    const sec = $('section[data-screen="rgame"]');
    if (R) { clearInterval(R.clock); R = null; }
    const W = await UX.dataFor(cfg.region), local = !!UX.localOf(cfg.region);
    const [noun] = words(cfg.region), mode = cfg.mode, find = SUBJ[mode] && ["find", "capital", "flag"].includes(mode);
    const needCap = SUBJ[mode] === "capital", needFlag = SUBJ[mode] === "flag";
    const pool = W.list.filter(c => c.feature && UX.inRegion(c, cfg.region) && (!needCap || capOf(c)) && (!needFlag || !local || c.flagSrc));
    R = { cfg, W, mode, find, noun, hints: 0, order: shuffle(pool.slice()), total: pool.length, idx: 0, nGood: 0, nBad: 0, state: {}, finished: false, selected: null, hinted: false, t0: Date.now(), sec };
    const title = `${game(mode).name} · ${place(cfg.region)[2]}`;
    const arrows = d => `<button type="button" class="rarrow" data-rstep="${d}" aria-label="${d < 0 ? "Previous" : "Next"} ${noun}">${d < 0 ? "‹" : "›"}</button>`;
    const stats = `<span class="rscore"></span><span class="rclock">0:00</span>`;
    sec.innerHTML = `<div class="rmap"></div>
      <div class="rtop"><button type="button" class="rpause" data-rpause aria-label="Pause"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><rect x="6.5" y="5" width="3.8" height="14" rx="1.2" fill="currentColor"/><rect x="13.7" y="5" width="3.8" height="14" rx="1.2" fill="currentColor"/></svg><span>Pause</span></button><button type="button" class="back rmenu" hidden>‹ Menu</button><div class="rtitle">${esc(title)}</div><button type="button" class="rgive" data-ragain hidden>Play again</button></div>
      <div class="rhead"><div class="rbox">
        <div class="rrow">${arrows(-1)}<div class="rmid"><div class="rtarget"></div><img class="rflag" alt="Which ${noun} has this flag?" hidden>
          <div class="rinput" hidden><input type="text" autocomplete="off" autocorrect="off" autocapitalize="off" spellcheck="false" enterkeyhint="done"><button type="button" class="rclose" data-rclose aria-label="Stop naming this ${noun}">✕</button></div></div>${arrows(1)}</div>
        <div class="rstats rin">${stats}</div>
      </div>
      <div class="rstrip">${arrows(-1)}<div class="rstats rout">${stats}</div>${arrows(1)}</div>
      <div class="rctl"><button type="button" class="chip">Flat map</button><button type="button" class="chip on" aria-pressed="true">Borders</button><button type="button" class="chip" aria-pressed="false">Terrain</button></div>
      ${mode === "nameflag" ? `<div class="rflags"><div class="rowpick"><span>Flags per row</span><div class="seg rperrow">${[3, 4, 5, 6, 7].map(n => `<button type="button" data-per="${n}" class="${n === 4 ? "on" : ""}">${n}</button>`).join("")}</div></div><div class="rgrid">${R.order.map(c => `<div class="fcard" data-iso="${c.iso}"><img src="${UX.flagSrc(c)}" alt="A flag" loading="lazy"><input type="text" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="${noun[0].toUpperCase() + noun.slice(1)}"></div>`).join("")}</div></div>` : ""}</div>
      <button type="button" class="chip rhint" data-rhint>${BULB} Hint</button>
      <div class="rtoast" hidden></div>
      <div class="rpaused" hidden><div class="rpcard" role="dialog" aria-label="Paused">
        <div class="rpeyebrow">Paused</div><div class="rptitle">${esc(title)}</div>
        <div class="rpstats"></div>
        <button type="button" class="go" data-rresume>▶ Resume</button>
        <button type="button" class="go ghost rpgive" data-rgiveup>Give up</button>
        <p class="rpnote">Give up ends this game and shows your score.</p></div></div>
      <div class="rresults" hidden><div class="rpcard rrcard" role="dialog" aria-label="Results"></div></div>`;
    if (UX.current() !== "rgame") UX.go("rgame"); else window.scrollTo(0, 0);
    const map = R.map = new UX.Map2($(".rmap", sec), { region: cfg.region, pool: new Set(pool.map(c => c.iso)), simple: true, onPick: c => rTap(c) });
    await map.ready;
    R.clock = setInterval(() => { if (!R || R.finished || R.paused) return; $$(".rclock", sec).forEach(el => { el.textContent = fmtClock(rSecs()); }); }, 500);
    rShow();
  }
  const rSecs = () => Math.round(((R.paused || Date.now()) - R.t0) / 1000);
  // Pause: the clock stops and the map is hidden (so it can't be studied); Resume carries on; Give up ends it and goes to the menu
  function rPause() {
    if (!R || R.finished || R.paused) return;
    R.paused = Date.now();
    const inp = $(".rinput input", R.sec); if (inp) inp.blur();
    const left = R.order.length, done = R.total - left;
    $(".rpstats", R.sec).innerHTML = `<div class="rpbar"><i style="width:${(100 * done / Math.max(1, R.total)).toFixed(1)}%"></i></div>
      <div class="rpnums"><span><b>${R.nGood}</b> / ${R.total} ${R.find ? `· ${R.nBad} wrong` : "named"}</span><span>⏱ ${fmtClock(rSecs())}</span></div>
      <div class="rpleft">${left} ${left === 1 ? R.noun : words(R.cfg.region)[1]} to go${R.hints ? ` · 💡 ${R.hints} hint${R.hints === 1 ? "" : "s"} used` : ""}</div>`;
    $(".rpaused", R.sec).hidden = false; R.sec.classList.add("paused");
  }
  function rResume() {
    if (!R || !R.paused) return;
    R.t0 += Date.now() - R.paused; R.paused = 0;
    $(".rpaused", R.sec).hidden = true; R.sec.classList.toggle("paused", false);
  }
  function rGiveUp() { if (!R || R.finished) return; rResume(); rFinish(true); }
  // the phone's back button pauses a game (a second back while paused does nothing: Resume or Give up)
  UX.backGuard = () => { if (UX.current() !== "rgame" || !R || R.finished) return false; rPause(); return true; };
  const target = () => (R && R.find && !R.finished ? R.order[R.idx] || null : null);
  function rShow() {
    const sec = R.sec, t = $(".rtarget", sec), flag = $(".rflag", sec), box = $(".rinput", sec), inp = $("input", box), c = target();
    const typing = (R.mode === "name" || R.mode === "namecap") && R.selected && !R.finished;
    flag.hidden = !(R.mode === "flag" && c); if (c && R.mode === "flag") flag.src = UX.flagSrc(c);
    box.hidden = !typing; t.hidden = typing;
    if (typing) inp.placeholder = R.mode === "namecap" ? `Capital of ${R.selected.name}` : "Type the name";
    $$("[data-rstep]", sec).forEach(b => { b.hidden = !R.find || R.finished; });
    $("[data-rhint]", sec).hidden = !R.find || R.finished; $("[data-rhint]", sec).disabled = R.hinted;
    const score = R.finished ? `<b>${R.nGood}</b> / ${R.total} · ${R.nBad} wrong · tap any ${R.noun} to see it`
      : R.find ? `<b>${R.nGood}</b> / ${R.total} <span class="wrong">· ${R.nBad} wrong</span>` : `<b>${R.nGood}</b> / ${R.total} named`;
    $$(".rscore", sec).forEach(el => { el.innerHTML = score; });
    if (R.finished) t.textContent = R.find ? `${R.nGood} of ${R.total} right` : `${R.nGood} of ${R.total} named`;
    else if (R.find) t.textContent = R.mode === "flag" ? "" : R.mode === "capital" ? capOf(c) : c.name;
    else if (!typing) t.textContent = R.mode === "nameflag" ? `Type each flag's ${R.noun}` : `Tap a ${R.noun}`;
    t.className = "rtarget";
  }
  function rToast(text, ms) {
    const el = $(".rtoast", R.sec); el.textContent = text; el.hidden = false;
    clearTimeout(rToast.t); rToast.t = setTimeout(() => { el.hidden = true; }, ms);
  }
  function rTap(c) {
    if (!R) return;
    const sec = R.sec, map = R.map;
    if (R.finished) { const t = $(".rtarget", sec); t.textContent = R.mode === "capital" || R.mode === "namecap" ? `${capOf(c)} · ${c.name}` : c.name; return; }
    if (R.mode === "name" || R.mode === "namecap") { // tap any country, then type
      if (R.state[c.iso] === "good") return;
      if (R.selected && !R.state[R.selected.iso]) map.set(R.selected, "");
      R.selected = c; map.set(c, "sel"); rShow();
      const inp = $(".rinput input", sec); inp.value = ""; inp.focus(); return;
    }
    if (!R.find) return;
    const tg = target(); if (!tg || R.state[c.iso] === "good" || R.state[c.iso] === "bad") return;
    if (c === tg) { R.state[tg.iso] = "good"; map.set(tg, "good"); R.nGood++; }
    else {
      R.state[tg.iso] = "bad"; map.set(tg, "bad"); R.nBad++;
      map.set(c, "sel"); setTimeout(() => { if (R && !R.state[c.iso]) map.set(c, ""); }, 450); // the tapped one flashes once
      rToast(R.mode === "flag" ? `Missed: that was the flag of ${tg.name}` : R.mode === "capital" ? `Missed: ${capOf(tg)} is in ${tg.name}` : `Missed: that was ${c.name}`, R.mode === "find" ? 1800 : 2400);
    }
    rNext();
  }
  function rNext() {
    R.order.splice(R.idx, 1); R.hinted = false;
    if (R.idx >= R.order.length) R.idx = 0;
    if (!R.order.length) { rFinish(); return; }
    rShow();
  }
  function rStep(d) { if (!R.find || R.order.length < 2) return; R.idx = (R.idx + d + R.order.length) % R.order.length; R.hinted = false; rShow(); }
  function rFinish(gaveUp) {
    R.finished = true; R.end = Date.now(); clearInterval(R.clock);
    if (gaveUp) R.order.forEach(c => { if (!R.state[c.iso]) { R.state[c.iso] = "bad"; R.map.set(c, "bad"); R.nBad++; } });
    if (R.mode === "nameflag") $$(".rgrid .fcard", R.sec).forEach(card => { if (card.classList.contains("good")) return; card.classList.add("bad"); const inp = $("input", card); if (inp) inp.replaceWith(Object.assign(document.createElement("div"), { className: "fname", textContent: R.W.byIso[card.dataset.iso].name })); });
    if (R.selected && R.state[R.selected.iso] !== "good") R.map.set(R.selected, R.state[R.selected.iso] || "");
    R.selected = null; R.order = [];
    $("[data-rpause]", R.sec).hidden = true; $(".rmenu", R.sec).hidden = false; $("[data-ragain]", R.sec).hidden = false;
    $(".rtitle", R.sec).textContent = `Finished · ${place(R.cfg.region)[2]}`;
    rShow();
    rResults(gaveUp);
  }
  // personal bests, per game and place, on this phone; a game with hints can't set one
  const BESTKEY = "gqux2.mxbest";
  const bests = () => { try { return JSON.parse(localStorage.getItem(BESTKEY)) || {}; } catch (e) { return {}; } };
  function rResults(gaveUp) {
    const secs = Math.round(((R.end = R.end || Date.now()) - R.t0) / 1000), pct = Math.round(100 * R.nGood / Math.max(1, R.total));
    const named = !R.find, missed = R.total - R.nGood, key = `${R.mode}.${R.cfg.region}`, B = bests(), best = B[key] || 0;
    const beat = R.nGood > best, newBest = beat && !R.hints && R.nGood > 0;
    if (newBest) { B[key] = R.nGood; try { localStorage.setItem(BESTKEY, JSON.stringify(B)); } catch (e) { /* private mode */ } }
    const what = named ? (R.mode === "nameflag" ? "flags named" : R.mode === "namecap" ? "capitals named" : `${words(R.cfg.region)[1]} named`) : "right first time";
    const bestLine = newBest ? `<p class="rrbest">🎉 New personal best!</p>`
      : beat && R.hints ? `<p class="rrnobest">No new personal best: hints were used</p>${best ? `<p class="rrmuted">Personal best: ${best} / ${R.total}</p>` : ""}`
      : best ? `<p class="rrmuted">Personal best: ${best} / ${R.total}</p>` : "";
    $(".rrcard", R.sec).innerHTML = `<div class="rpeyebrow">${esc(game(R.mode).name)} · ${esc(place(R.cfg.region)[2])}</div>
      <h2 class="rrtitle">${gaveUp ? "Game over" : pct === 100 ? "Perfect!" : "Finished!"}</h2>
      <div class="rrscore"><b>${R.nGood} / ${R.total}</b><small>${what}</small></div>
      <p class="rrdetail">${pct}% · ${missed} ${named ? "not named" : "missed"} · ${fmtClock(secs)}</p>
      <p class="rrhints">💡 ${R.hints ? `${R.hints} hint${R.hints === 1 ? "" : "s"} used` : "No hints used"}</p>
      ${bestLine}
      <div class="rrbtns"><button type="button" class="go ghost" data-rreview>Review</button><button type="button" class="go" data-ragain>Play again</button><button type="button" class="go ghost" data-rmenu>Menu</button></div>`;
    $(".rresults", R.sec).hidden = false;
  }
  // a typed name (or capital): taken as soon as it's right
  function rTyped(inp) {
    const c = R && R.selected; if (!c) return;
    const list = R.mode === "namecap" ? c.capitals || [] : [c.name, ...(c.names || [])];
    if (!list.some(x => UX.norm(x) === UX.norm(inp.value))) return;
    R.state[c.iso] = "good"; R.map.set(c, "good"); R.nGood++; R.selected = null; inp.value = "";
    R.order = R.order.filter(x => x !== c);
    if (!R.order.length) { rFinish(); return; }
    rShow();
  }
  // Hint: a small note saying where it is, once per question (no zooming). The world and the continents: its part of
  // the world (Western Europe...); a country's own map: its part of the country where the data has one (the US: the
  // South...), or else which way from the middle (the north-east...)
  function rHint() {
    const c = target(); if (!c || R.hinted) return;
    R.hinted = true; R.hints++; $("[data-rhint]", R.sec).disabled = true;
    let where = "";
    if (!UX.localOf(R.cfg.region)) where = (c.info && c.info.sub) || (c.cont || [])[0] || "";
    else if (c.info && typeof c.info.region === "string" && c.info.region) where = "the " + c.info.region.replace(/^the /i, "");
    if (!where) {
      const all = d3.geoCentroid({ type: "FeatureCollection", features: R.W.feats.filter(f => f.c) }), me = d3.geoCentroid(c.feature);
      const dx = me[0] - all[0], dy = me[1] - all[1], b = d3.geoBounds({ type: "FeatureCollection", features: R.W.feats.filter(f => f.c) });
      const sx = dx / Math.max(1e-6, (b[1][0] - b[0][0]) / 2), sy = dy / Math.max(1e-6, (b[1][1] - b[0][1]) / 2);
      const ns = sy > 0.25 ? "north" : sy < -0.25 ? "south" : "", ew = sx > 0.25 ? "east" : sx < -0.25 ? "west" : "";
      where = ns || ew ? `the ${ns}${ns && ew ? "-" : ""}${ew}` : "the middle";
    }
    rToast(`💡 It's in ${where}`, 3500);
  }
  function onRgameClick(e) {
    const t = e.target;
    const st = t.closest("[data-rstep]"); if (st) { rStep(+st.dataset.rstep); return; }
    if (t.closest("[data-rhint]")) { rHint(); return; }
    if (t.closest("[data-rclose]")) { if (R.selected && !R.state[R.selected.iso]) R.map.set(R.selected, ""); R.selected = null; rShow(); return; }
    const per = t.closest("[data-per]"); if (per) { $(".rgrid", R.sec).style.setProperty("--per-row", per.dataset.per); $(".rgrid", R.sec).classList.toggle("dense", +per.dataset.per >= 6); $$("[data-per]", R.sec).forEach(b => b.classList.toggle("on", b === per)); return; }
    const img = t.closest(".fcard img"); if (img) { const i = $("input", img.closest(".fcard")); if (i) i.focus(); return; }
    if (t.closest("[data-rpause]")) { rPause(); return; }
    if (t.closest("[data-rresume]")) { rResume(); return; }
    if (t.closest("[data-rgiveup]")) { rGiveUp(); return; }
    if (t.closest("[data-ragain]")) { playReal(R.cfg); return; }
    if (t.closest("[data-rreview]")) { $(".rresults", R.sec).hidden = true; return; } // the map, every one right or wrong: tap any to see it
    if (t.closest("[data-rmenu]")) { UX.home("menu"); return; }
  }
  function onRgameInput(e) {
    const inp = e.target; if (!R || R.finished) return;
    const card = inp.closest(".fcard");
    if (!card) { rTyped(inp); return; }
    const c = R.W.byIso[card.dataset.iso];
    if (![c.name, ...(c.names || [])].some(x => UX.norm(x) === UX.norm(inp.value))) return; // no reaction until it's right
    R.state[c.iso] = "good"; R.map.set(c, "good"); R.nGood++; R.order = R.order.filter(x => x !== c);
    card.classList.add("good"); inp.replaceWith(Object.assign(document.createElement("div"), { className: "fname", textContent: c.name }));
    if (!R.order.length) { rFinish(); return; }
    const cards = $$(".rgrid .fcard", R.sec), i = cards.indexOf(card), nx = cards.slice(i + 1).concat(cards.slice(0, i)).find(k => !k.classList.contains("good"));
    const ni = nx && $("input", nx); if (ni) { ni.focus({ preventScroll: true }); nx.scrollIntoView({ block: "nearest", behavior: "smooth" }); }
    rShow();
  }

  // ---------- switching ----------
  function apply(k) {
    PARTS.forEach(a => { root.dataset[a.k] = S[a.k]; });
    if (S.look === "glass" && S.mode === "dark") root.dataset.look = "night"; // (Night is Glass's dark mode)
    if (!k || k === "title" || k === "hdr" || k === "sections") { renderTop(); renderSections(); renderFoot(); }
    if (!k || k === "menu" || k === "icons" || k === "where") renderPlay();
    if (k === "icons") renderGames();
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
  $('section[data-screen="games"]').addEventListener("click", onGamesClick);
  $('section[data-screen="rgame"]').addEventListener("click", onRgameClick);
  $('section[data-screen="rgame"]').addEventListener("input", onRgameInput);
  UX.onShow(id => { showBar(); if (id === "menu") { renderPlay(); fitTop(); Globe.refresh(); } if (id === "games") { renderGames(); window.scrollTo(0, 0); } });
  apply();
  panel();
  UX.init("MX", UX.TASKS, "menu", { small: "circles" });
  save();
  window.MX = { S, set, useMix, demoEnd, tryGame, pick, MIXES, R: () => R, rTap: c => rTap(c) }; // (for the scripted checks)
})();
