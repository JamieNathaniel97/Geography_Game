// Gaia Quest menu prototypes, round 2 (UX_findings_round2.md, Part 4): the shared engine for examples R, H, M and K.
//  - screens and the phone's back (as round 1), with pop-up cards that back closes first;
//  - a REAL world map (the app's own shapes: data/world-50m.json, data/countries.json) with pinch and + / − zoom; circles
//    for tiny countries, merged into numbered groups that zoom in when tapped; and (Settings) a magnifier when the
//    fingertip touches two or more countries (Shift / TapTap). Kids: only the game's countries bright, near misses count;
//  - the game screen (a sentence saying what to do, progress, Hint, Skip, ✓/✗ marks, a teaching first question, a nudge),
//    the end screen (answers, Practise the ones you missed), review on the map, Learn, Scores and Settings;
//  - the test helper: tasks timed with taps counted and the FIRST tap recorded, notes, the SUS questionnaire (adults) or
//    the Fun Toolkit (children); results gathered on index.html.
(function () {
  "use strict";
  const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
  const UX = (window.UX = {});
  const esc = s => String(s).replace(/[&<>"]/g, ch => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[ch]));
  // hooks for a page that restyles the shared screens (mix.html): UX.on("ask" | "answer" | "end", f). Unused by R, H, M, K
  const hooks = {};
  UX.on = (ev, f) => (hooks[ev] = hooks[ev] || []).push(f);
  const emit = (ev, d) => (hooks[ev] || []).forEach(f => { try { f(d); } catch (e) { console.error(e); } });
  let VERSION = "?", stack = [], sheetOpen = false, ignorePop = false;

  // ---------- settings (per example, kept on the phone) ----------
  let prefs = {};
  const PREFKEY = () => "gqux2.prefs." + VERSION;
  const savePrefs = () => { try { localStorage.setItem(PREFKEY(), JSON.stringify(prefs)); } catch (e) { /* private mode */ } };
  const applyPrefs = () => document.body.classList.toggle("cb", !!prefs.cb);
  UX.prefs = () => prefs;

  // ---------- screens and back ----------
  function show(id) {
    $$("section[data-screen]").forEach(s => s.classList.toggle("on", s.dataset.screen === id));
    window.scrollTo(0, 0);
    const s = $(`section[data-screen="${id}"]`);
    if (s && s.dataset.tab) $$(".tabbar button").forEach(b => b.classList.toggle("on", b.dataset.tab === s.dataset.tab));
    (UX.showHooks || []).forEach(f => f(id));
  }
  UX.onShow = f => (UX.showHooks = UX.showHooks || []).push(f);
  UX.current = () => stack[stack.length - 1];
  UX.go = (id, replace) => {
    if (replace) { stack[stack.length - 1] = id; history.replaceState({ id }, ""); }
    else { stack.push(id); history.pushState({ id }, ""); }
    show(id); log("screen", id);
  };
  UX.back = () => { if (stack.length > 1) history.back(); };
  UX.home = id => { stack = [id]; history.pushState({ id }, ""); show(id); log("screen", id); };
  window.addEventListener("popstate", () => {
    if (ignorePop) { ignorePop = false; return; }
    const sh = $(".sheet"); if (sh) { sh.remove(); sheetOpen = false; log("back", "close card"); return; }
    if (closeLoupe()) { history.pushState({ id: UX.current() }, ""); return; } // (back closes the magnifier first)
    if (UX.backGuard && UX.backGuard()) { history.pushState({ id: UX.current() }, ""); return; } // (a page can keep back for itself: mix.html's game pauses)
    if (stack.length > 1) stack.pop();
    const id = stack[stack.length - 1];
    if (id) { show(id); log("back", id); }
  });
  UX.sheet = html => {
    const old = $(".sheet"); if (old) old.remove();
    const s = document.createElement("div"); s.className = "sheet"; s.innerHTML = html; document.body.appendChild(s);
    const x = s.querySelector("[data-x]"); if (x) x.onclick = () => UX.closeSheet();
    if (!sheetOpen) { history.pushState({ sheet: true }, ""); sheetOpen = true; }
    return s;
  };
  UX.closeSheet = silent => { const s = $(".sheet"); if (s) s.remove(); if (sheetOpen) { sheetOpen = false; if (!silent) { ignorePop = true; history.back(); } } };
  UX.soon = name => UX.sheet(`<button type="button" class="x" data-x aria-label="Close">✕</button><h2>${esc(name)}</h2><p>Not part of this example: the real app has it.</p>`);

  // ---------- the tap log, tasks, first taps, notes, questionnaires ----------
  const KEY = () => "gqux2." + VERSION;
  const data = () => { try { return JSON.parse(localStorage.getItem(KEY())) || { taps: [], tasks: {}, q: {} }; } catch (e) { return { taps: [], tasks: {}, q: {} }; } };
  const save = d => { try { localStorage.setItem(KEY(), JSON.stringify(d)); } catch (e) { /* full */ } };
  let current = null;
  function log(kind, what) {
    const d = data();
    d.taps.push({ t: Date.now(), kind, what: String(what).slice(0, 60), task: current });
    if (current !== null && kind === "tap" && d.tasks[current] && !d.tasks[current].first) d.tasks[current].first = String(what).slice(0, 40);
    if (d.taps.length > 4000) d.taps.splice(0, d.taps.length - 4000);
    save(d);
  }
  UX.log = log;
  document.addEventListener("click", e => {
    const el = e.target.closest("button, a, summary, [data-log], .land, .ring");
    if (!el || el.closest(".uxpanel, .uxtasks, .mxpanel, .mxtab")) return; // (the test helpers' own buttons aren't the app's)
    log("tap", el.dataset.log || (el.classList.contains("land") || el.classList.contains("ring") ? "map: " + (el.dataset.iso || "?") : (el.innerText || el.textContent || "").replace(/\s+/g, " ").trim()) || el.className);
  }, true);

  const SUS = ["I think that I would like to use this app frequently.", "I found the app unnecessarily complex.", "I thought the app was easy to use.",
    "I think that I would need the support of a technical person to be able to use this app.", "I found the various functions in this app were well integrated.",
    "I thought there was too much inconsistency in this app.", "I would imagine that most people would learn to use this app very quickly.",
    "I found the app very awkward to use.", "I felt very confident using the app.", "I needed to learn a lot of things before I could get going with this app."];
  const susScore = a => a.length === 10 && a.every(Boolean) ? a.reduce((s, v, i) => s + (i % 2 === 0 ? v - 1 : 5 - v), 0) * 2.5 : null;
  UX.susScore = susScore;
  const SMILEYS = [["😖", "Awful"], ["🙁", "Not very good"], ["🙂", "Good"], ["😀", "Really good"], ["🤩", "Brilliant"]];

  function tasksPanel(tasks, kids) {
    const wrap = document.createElement("div");
    wrap.innerHTML = `<div class="uxtasks"><button type="button">Tasks</button></div><div class="uxnow"></div>
      <div class="uxpanel"><div class="in"></div></div>`;
    document.body.appendChild(wrap);
    const panel = wrap.querySelector(".uxpanel"), inner = wrap.querySelector(".in"), now = wrap.querySelector(".uxnow");
    const closeBtn = `<button type="button" class="tbtn" data-close style="float:right">Close</button>`;
    const list = () => {
      const d = data();
      inner.innerHTML = `${closeBtn}<h2>Tasks: example ${VERSION}</h2>
        <p>${kids ? "Grown-up: read each task out loud. Let the child do it without help. " : "Try each task without help. "}Tap <b>Start</b>, do it, then come back and tap <b>Done</b> (or <b>Gave up</b>). Times, taps and the <b>first tap</b> are kept on this phone (<a href="index.html#results">results page</a>).</p>
        ${kids ? `<p><button type="button" class="tbtn" data-before>${d.q.before ? "✓ " : ""}Before playing: how good will it be?</button></p>` : ""}
        <ol>${tasks.map((t, i) => { const r = d.tasks[i];
          const st = r && r.end ? `<br><i>${r.gaveUp ? "gave up" : "done"} in ${Math.round((r.end - r.start) / 1000)} s, ${r.taps} taps, first tap: “${esc(r.first || "–")}”</i>` : "";
          return `<li class="${r && r.end ? "done" : current === i ? "now" : ""}">${esc(t)}${st}<br>
            ${current === i ? `<button data-done="${i}">Done</button><button data-gave="${i}">Gave up</button>` : `<button data-start="${i}">${r && r.end ? "Again" : "Start"}</button>`}
            ${r && r.end ? `<textarea data-note="${i}" placeholder="Notes: what happened, what they said">${esc(r.note || "")}</textarea>` : ""}</li>`; }).join("")}</ol>
        <p><button type="button" class="go" data-finish>${kids ? "After playing: smileys" : "Finish: 10 quick questions"}</button></p>
        <p><button type="button" class="tbtn" data-reset>Clear this example's results</button></p>`;
      now.textContent = current === null ? "" : `Task ${current + 1}: ${tasks[current]}`;
      now.classList.toggle("on", current !== null);
    };
    const sus = () => {
      const d = data(), a = d.q.sus || Array(10).fill(0);
      inner.innerHTML = `${closeBtn}<h2>10 quick questions</h2><p>About the whole app you just tried. Go with your first feeling.</p>
        <div class="qn">${SUS.map((s, i) => `<div class="item"><b>${i + 1}.</b> ${esc(s)}<div class="scale">${[1, 2, 3, 4, 5].map(v => `<button type="button" data-q="${i}" data-v="${v}" class="${a[i] === v ? "on" : ""}">${v}</button>`).join("")}</div>
          <div class="ends"><span>Strongly disagree</span><span>Strongly agree</span></div></div>`).join("")}
          <div class="item"><b>What was the most confusing moment?</b><textarea data-open="confusing">${esc((d.q.open || {}).confusing || "")}</textarea></div>
          <div class="item"><b>What did you like most?</b><textarea data-open="liked">${esc((d.q.open || {}).liked || "")}</textarea></div></div>
        <p class="lead" data-score>${susScore(a) !== null ? "Score: " + susScore(a) + " / 100" : "Answer all 10 to get a score."}</p><button type="button" class="go ghost" data-list>Back to the tasks</button>`;
    };
    const smileys = (which) => {
      const d = data(), v = d.q[which];
      inner.innerHTML = `${closeBtn}<h2>${which === "before" ? "How good do you think this game will be?" : "How good was it?"}</h2>
        <div class="smileys">${SMILEYS.map(([f, l], i) => `<button type="button" data-smile="${which}" data-v="${i + 1}" class="${v === i + 1 ? "on" : ""}"><span>${f}</span>${l}</button>`).join("")}</div>
        ${which === "after" ? `<h2 style="margin-top:16px">Would you like to play it again?</h2><div class="chips" style="padding:0;margin-top:8px">${["Yes", "Maybe", "No"].map(x => `<button type="button" class="chip${d.q.again === x ? " on" : ""}" data-again="${x}">${x}</button>`).join("")}</div>` : ""}
        <button type="button" class="go ghost" data-list>Back to the tasks</button>`;
    };
    wrap.querySelector(".uxtasks button").onclick = () => { list(); panel.classList.add("on"); };
    inner.addEventListener("click", e => {
      const b = e.target.closest("button"); if (!b) return;
      const d = data();
      if (b.dataset.close !== undefined) { panel.classList.remove("on"); return; }
      if (b.dataset.list !== undefined) { list(); return; }
      if (b.dataset.finish !== undefined) { kids ? smileys("after") : sus(); return; }
      if (b.dataset.before !== undefined) { smileys("before"); return; }
      if (b.dataset.reset !== undefined) { if (confirm("Clear the results for this example?")) { save({ taps: [], tasks: {}, q: {} }); current = null; list(); } return; }
      if (b.dataset.q !== undefined) { const a = d.q.sus || Array(10).fill(0); a[+b.dataset.q] = +b.dataset.v; d.q.sus = a; d.q.susScore = susScore(a); save(d); sus(); return; }
      if (b.dataset.smile) { d.q[b.dataset.smile] = +b.dataset.v; save(d); smileys(b.dataset.smile); return; }
      if (b.dataset.again) { d.q.again = b.dataset.again; save(d); smileys("after"); return; }
      if (b.dataset.start !== undefined) {
        current = +b.dataset.start; d.tasks[current] = { start: Date.now(), taps: 0 }; save(d);
        panel.classList.remove("on"); UX.restart(); list(); return;
      }
      if (b.dataset.done !== undefined || b.dataset.gave !== undefined) {
        const i = +(b.dataset.done ?? b.dataset.gave), r = d.tasks[i];
        r.end = Date.now(); r.gaveUp = b.dataset.gave !== undefined;
        r.taps = d.taps.filter(x => x.task === i && x.kind === "tap").length;
        save(d); current = null; list();
      }
    });
    inner.addEventListener("input", e => {
      const d = data();
      if (e.target.dataset.note !== undefined) { const r = d.tasks[+e.target.dataset.note]; if (r) r.note = e.target.value; }
      if (e.target.dataset.open) { d.q.open = d.q.open || {}; d.q.open[e.target.dataset.open] = e.target.value; }
      save(d);
    });
  }

  // ---------- the world (the app's own map files) ----------
  let WORLD = null;
  UX.world = () => WORLD || (WORLD = (async () => {
    const [topo, list] = await Promise.all([fetch("../../data/world-50m.json").then(r => r.json()), fetch("../../data/countries.json").then(r => r.json())]);
    const byId = {}; list.forEach(c => { byId[c.id] = c; });
    const groups = {};
    topo.objects.countries.geometries.forEach(g => (groups[g.id] = groups[g.id] || []).push(g));
    const feats = Object.entries(groups).map(([id, gs]) => ({ type: "Feature", id, geometry: gs.length > 1 ? topojson.merge(topo, gs) : topojson.feature(topo, gs[0]).geometry, c: byId[id] || null }));
    feats.forEach(f => { if (f.c) f.c.feature = f; });
    // countries too small for this map file (a few island states): a point at their position
    list.forEach(c => { if (!c.feature && c.ll) { c.feature = { type: "Feature", id: c.id, geometry: { type: "Point", coordinates: [c.ll[1], c.ll[0]] }, c }; } });
    return { feats, list, byIso: Object.fromEntries(list.map(c => [c.iso, c])) };
  })());
  // one country's own map (mix.html's country games): the app's state files, on the country's own projection
  let USA = null;
  UX.usa = () => USA || (USA = (async () => {
    const [topo, list] = await Promise.all([fetch("../../data/us-states.json").then(r => r.json()), fetch("../../data/states.json").then(r => r.json())]);
    const byId = {}; list.forEach(c => { byId[c.id] = c; c.flagSrc = `../../data/flags/us/${c.iso}.webp`; c.info = Object.assign({}, c.info, { area: c.info && c.info.areaSqMi ? Math.round(c.info.areaSqMi * 2.59) : 0 }); });
    const feats = topo.objects.states.geometries.map(g => ({ type: "Feature", id: g.id, geometry: topojson.feature(topo, g).geometry, c: byId[g.id] || null }));
    feats.forEach(f => { if (f.c) f.c.feature = f; });
    return { feats, list, byIso: Object.fromEntries(list.map(c => [c.iso, c])) };
  })());
  // any other country's own map (region "c:fr"): the app's packed files (js/geo.js GG.unpack: whole numbers in steps of
  // 10^-s degrees, each point the step from the one before; shared borders as arcs), drawn on an equal-area view centred on it
  const P10 = [1, 10, 100, 1000, 10000, 100000, 1000000];
  const unLine = (a, d) => { const o = []; for (let i = 0, x = 0, y = 0; i < a.length; i += 2) { x += a[i]; y += a[i + 1]; o.push([x / d, y / d]); } return o; };
  function unpackFile(o) {
    const A = o.arcs && Array.isArray(o.arcs.q) ? o.arcs : null, ad = A ? P10[A.s === undefined ? 3 : A.s] : 1;
    const arcs = A ? A.q.map(a => unLine(a, 1)) : [];
    const join = refs => { const out = []; refs.forEach((r, i) => { const a = arcs[r < 0 ? ~r : r], pts = r < 0 ? a.slice().reverse() : a; (i ? pts.slice(1) : pts).forEach(p => out.push([p[0] / ad, p[1] / ad])); }); return out; };
    const geom = g => {
      if (g.a) return { type: g.type, coordinates: g.type === "MultiPolygon" ? g.a.map(p => p.map(join)) : g.type === "LineString" ? join(g.a) : g.a.map(join) };
      const d = P10[g.s === undefined ? 3 : g.s], q = g.q;
      return { type: g.type, coordinates: g.type === "Point" ? [q[0] / d, q[1] / d] : g.type === "MultiPolygon" ? q.map(p => p.map(r => unLine(r, d))) : g.type === "LineString" || g.type === "MultiPoint" ? unLine(q, d) : q.map(r => unLine(r, d)) };
    };
    return o.features.map(f => ({ type: "Feature", id: f.id, geometry: geom(f.geometry) }));
  }
  // d3 wants each polygon's outer ring clockwise: a ring that covers more than half the globe is the wrong way round
  const fixWinding = f => {
    const fix = rings => (d3.geoArea({ type: "Polygon", coordinates: rings }) > 2 * Math.PI ? rings.map(r => r.slice().reverse()) : rings);
    const g = f.geometry; if (g.type === "Polygon") g.coordinates = fix(g.coordinates); else if (g.type === "MultiPolygon") g.coordinates = g.coordinates.map(fix);
    return f;
  };
  let MAPS = null;
  UX.maps = () => MAPS || (MAPS = fetch("maps.json").then(r => r.json()).then(list => { const by = {}; list.forEach(m => { by[m.r] = m; }); return { list, by }; }));
  const COUNTRY = {};
  UX.countryMap = a2 => COUNTRY[a2] || (COUNTRY[a2] = (async () => {
    const M = (await UX.maps()).by["c:" + a2];
    UX.setNoun("c:" + a2, M.noun);
    const [fc, list] = await Promise.all([fetch(`../../data/${M.shapes}`).then(r => r.json()), fetch(`../../data/${a2}-parts.json`).then(r => r.json())]);
    const byId = {}; list.forEach(c => { byId[c.id] = c; c.info = c.info || {}; if (c.info.flag) c.flagSrc = `../../data/flags/${c.flagKey || a2 + "/" + c.iso}.webp`; });
    const feats = unpackFile(fc).map(f => Object.assign(fixWinding(f), { c: byId[f.id] || null }));
    feats.forEach(f => { if (f.c) f.c.feature = f; });
    const ctr = d3.geoCentroid({ type: "FeatureCollection", features: feats.filter(f => f.c) });
    return { feats, list: list.filter(c => c.feature), byIso: Object.fromEntries(list.map(c => [c.iso, c])), rot: [-ctr[0], -ctr[1]], meta: M };
  })());
  // a region that's a country's own map: how to load it, project it and name its parts
  const LOCAL = { usa: { load: () => UX.usa(), proj: () => d3.geoAlbersUsa(), noun: "state", label: "Map of the United States" } };
  const localOf = r => LOCAL[r] || (typeof r === "string" && r.startsWith("c:") ? (LOCAL[r] = { load: () => UX.countryMap(r.slice(2)), proj: W => d3.geoAzimuthalEqualArea().rotate(W.rot),
    noun: "region", label: "Map" }) : null);
  UX.LOCAL = LOCAL; UX.localOf = localOf;
  UX.dataFor = region => (localOf(region) ? localOf(region).load() : UX.world());
  UX.setNoun = (region, noun) => { const l = localOf(region); if (l) l.noun = noun; };
  UX.noun = region => (localOf(region) ? localOf(region).noun : "country");
  UX.flagSrc = c => c.flagSrc || `../../data/flags/${c.iso}.webp`;
  const BOX = { europe: [[-26, 33], [50, 72]], asia: [[24, -12], [150, 62]], africa: [[-27, -37], [60, 38]], namerica: [[-170, 5], [-50, 75]],
    samerica: [[-93, -57], [-33, 14]], oceania: [[110, -50], [-148, 22]] };
  const CONT = { europe: "Europe", asia: "Asia", africa: "Africa", namerica: "North America", samerica: "South America", oceania: "Oceania" };
  UX.BOX = BOX; UX.CONT = CONT;
  UX.NAMES = { world: "the world", europe: "Europe", asia: "Asia", africa: "Africa", namerica: "North America", samerica: "South America", oceania: "Oceania" };
  UX.inRegion = (c, region) => !region || region === "world" || !!localOf(region) || (c.cont || []).includes(CONT[region]);
  const R = 12; // a tiny country's circle, in screen px
  const SMALL_KM2 = 25000; // countries smaller than this (micro-states, small islands, Luxembourg, Cyprus...) get a circle
  const ringOn = (d, k) => d.ring && (d.simple ? d.pt : d.pt || d.size * k < 24 || d.eq * k < 6); // (or its land is tiny: scattered atolls)
  // (o.simple, mix.html's game: a small plain circle only for a place with no shape on the map, no numbered groups, no magnifier) // ...while they're under 24 px on screen
  const FINGER = 10; // px: about 1.5 mm, how far from its aim a fingertip lands at best (Bi, Li and Zhai 2013)
  const CLUSTER_PX = 16; // circles closer than this on screen merge into one numbered circle: tap it to zoom in (map-app clustering)

  // ---------- the map ----------
  class Map2 {
    // o: { region, pool: Set of iso in play (others greyed), onPick(c), labels: show names on marks }
    constructor(el, o) {
      this.el = el; this.o = o || {}; this.t = d3.zoomIdentity;
      el.classList.add("mapwrap");
      el.innerHTML = `<div class="maploading">Loading the map…</div>`;
      this.ready = UX.dataFor(this.o.region).then(W => { this.W = W; this.build(); return this; });
    }
    build() {
      const el = this.el, o = this.o, W = this.W;
      el.innerHTML = "";
      const w = this.w = Math.max(280, el.clientWidth), h = this.h = Math.max(300, el.clientHeight);
      const loc = localOf(o.region);
      const proj = this.proj = loc ? loc.proj(W) : d3.geoPatterson();
      const box = BOX[o.region];
      // room kept clear at the top and bottom, for a question and buttons floating over the map (mix.html; 0 elsewhere)
      const ins = this.ins = Object.assign({ t: 0, b: 0 }, UX.mapInset ? UX.mapInset(el) : {});
      if (o.region === "oceania") proj.rotate([-160, 0]);
      if (loc) proj.fitExtent([[10, 10 + ins.t], [w - 10, h - 10 - ins.b]], { type: "FeatureCollection", features: W.feats.filter(f => f.c) }); // (the country's own parts: its neighbours are grey context)
      else if (box) { const [[x0, y0], [x1, y1]] = box, mx = (x0 + x1) / 2 + (x1 < x0 ? 180 : 0);
        proj.fitExtent([[6, 6 + ins.t], [w - 6, h - 6 - ins.b]], { type: "MultiPoint", coordinates: [[x0, y0], [x1, y0], [x1, y1], [x0, y1], [mx, y0], [mx, y1]] }); }
      else proj.fitExtent([[4, 4 + ins.t], [w - 4, h - 4 - ins.b]], { type: "Sphere" });
      const path = this.path = d3.geoPath(proj);
      // zoom in until a degree of the earth is 40 px (16x for a continent; much more for the whole world, where at 16x
      // Rwanda is still only 35 px across)
      this.kmax = Math.max(16, Math.round(40 / (proj.scale() * Math.PI / 180)));
      const svg = this.svg = d3.select(el).append("svg").attr("viewBox", `0 0 ${w} ${h}`).attr("role", "img").attr("aria-label", loc ? loc.label : "World map");
      const g = this.g = svg.append("g");
      if (loc) g.append("rect").attr("x", -w).attr("y", -h).attr("width", 3 * w).attr("height", 3 * h).attr("fill", "var(--sea)");
      else g.append("path").attr("d", path({ type: "Sphere" })).attr("fill", "var(--sea)");
      const inPool = c => !!c && (!o.pool || o.pool.has(c.iso));
      this.inPool = inPool;
      const polys = W.feats.filter(f => f.geometry.type !== "Point");
      this.paths = g.selectAll("path.land").data(polys).join("path")
        .attr("class", f => "land" + (inPool(f.c) ? "" : " off")).attr("d", path).attr("data-iso", f => (f.c ? f.c.iso : ""));
      // circles for every country in play that's under 24 px across at this zoom (rule 8)
      // each country's place on THIS map (positions differ between maps: the world, Europe...)
      this.info = new Map(); this.small = [];
      for (const c of W.list) {
        if (!c.feature) continue;
        const pt = c.feature.geometry.type === "Point";
        const b = pt ? null : path.bounds(c.feature), size = pt ? 0 : Math.max(b[1][0] - b[0][0], b[1][1] - b[0][1]);
        const eq = pt ? 0 : Math.sqrt(Math.abs(path.area(c.feature))); // (the side of a square of the same area: Chile is thin)
        const xy = pt ? proj(c.feature.geometry.coordinates) : path.centroid(c.feature);
        if (!xy || !isFinite(xy[0])) continue;
        this.info.set(c, { xy, b, size, pt, eq });
        if (inPool(c) && (pt || size < 24 * 16 || eq < 6) && !UX.kids) this.small.push({ c, x: xy[0], y: xy[1], size, eq, pt, simple: !!o.simple, ring: pt || size < 6 || !!(c.info && c.info.area && c.info.area < SMALL_KM2) });
      }
      this.rings = g.selectAll("circle.ring").data(this.small).join("circle").attr("class", "ring")
        .attr("cx", d => d.x).attr("cy", d => d.y).attr("r", o.simple ? 6 : R).attr("data-iso", d => d.c.iso).style("display", d => (ringOn(d, 1) ? null : "none"));
      this.clusterG = g.append("g");
      this.markG = g.append("g");
      this.recluster(1);
      this.zoom = d3.zoom().scaleExtent([1, this.kmax]).translateExtent([[0, 0], [w, h]]).clickDistance(8)
        .on("start", e => { if (e.sourceEvent) closeLoupe(); }) // (a pinch or drag closes the magnifier; the game's own moves don't)
        .on("zoom", e => this.onZoom(e.transform));
      svg.call(this.zoom).on("dblclick.zoom", null);
      svg.on("click", e => this.onClick(e));
      const zc = document.createElement("div"); zc.className = "zoomctl";
      zc.innerHTML = `<button type="button" data-log="Zoom in" aria-label="Zoom in">+<small>Zoom</small></button><button type="button" data-log="Zoom out" aria-label="Zoom out">−</button>`;
      zc.children[0].onclick = e => { e.stopPropagation(); this.zoomBy(1.8); };
      zc.children[1].onclick = e => { e.stopPropagation(); this.zoomBy(1 / 1.8); };
      el.appendChild(zc);
    }
    onZoom(t) {
      this.t = t; this.g.attr("transform", t);
      const k = t.k;
      this.rings.attr("r", (this.o.simple ? 6 : R) / k);
      this.recluster(k);
      this.markG.selectAll("text").style("font-size", 13 / k + "px").style("stroke-width", 3 / k + "px");
    }
    // circles that would overlap merge into one numbered circle (the closest pair first, until none are closer
    // than CLUSTER_PX); a country that's been answered or hinted always keeps its own circle
    recluster(k) {
      let cl = this.small.filter(d => ringOn(d, k) && !this.cls(d.c)).map(d => ({ m: [d], x: d.x, y: d.y }));
      if (k < this.kmax && !this.o.simple) for (;;) {
        let best = null, bd = CLUSTER_PX / k;
        for (let i = 0; i < cl.length; i++) for (let j = i + 1; j < cl.length; j++) {
          const dd = Math.hypot(cl[i].x - cl[j].x, cl[i].y - cl[j].y);
          if (dd < bd) { bd = dd; best = [i, j]; }
        }
        if (!best) break;
        const m = cl[best[0]].m.concat(cl[best[1]].m);
        cl[best[0]] = { m, x: d3.mean(m, d => d.x), y: d3.mean(m, d => d.y) }; cl.splice(best[1], 1);
      }
      this.clusters = cl.filter(c => c.m.length > 1);
      const grouped = new Set(this.clusters.flatMap(c => c.m));
      this.rings.style("display", d => (ringOn(d, k) && !grouped.has(d) ? null : "none"));
      this.rings.filter(d => this.cls(d.c)).raise();
      const sel = this.clusterG.selectAll("g.cluster").data(this.clusters)
        .join(en => { const e = en.append("g").attr("class", "cluster"); e.append("circle"); e.append("text"); return e; });
      sel.attr("transform", c => `translate(${c.x},${c.y})`).attr("data-log", c => "group of " + c.m.length);
      sel.select("circle").attr("r", (R + 2) / k);
      sel.select("text").style("font-size", 12 / k + "px").text(c => c.m.length);
    }
    // a numbered circle was tapped: zoom in on its countries (they separate as the map grows)
    zoomToCluster(cl) {
      const x0 = d3.min(cl.m, d => d.x), x1 = d3.max(cl.m, d => d.x), y0 = d3.min(cl.m, d => d.y), y1 = d3.max(cl.m, d => d.y), pad = 70;
      let k = Math.min((this.w - 2 * pad) / Math.max(x1 - x0, 1e-6), (this.h - 2 * pad) / Math.max(y1 - y0, 1e-6));
      k = Math.min(this.kmax, Math.max(this.t.k * 2, k));
      const t = d3.zoomIdentity.translate(this.w / 2 - (x0 + x1) / 2 * k, this.cy() - (y0 + y1) / 2 * k).scale(k);
      this.svg.transition().duration(500).call(this.zoom.transform, t);
    }
    setRegion(region) { if (this.o.region === region) return; this.o.region = region; this.t = d3.zoomIdentity; this.state = {}; this.build(); }
    cy() { return (this.h + this.ins.t - this.ins.b) / 2; } // (the middle of the part of the map not under a floating question)
    zoomBy(f) { this.svg.transition().duration(300).call(this.zoom.scaleBy, f); }
    // the screen position of a map point
    scr(xy) { return [xy[0] * this.t.k + this.t.x, xy[1] * this.t.k + this.t.y]; }
    onClick(e) {
      if (e.target.closest(".zoomctl")) return;
      const [sx, sy] = d3.pointer(e, this.svg.node());
      const hit = e.target.dataset && e.target.dataset.iso ? this.W.byIso[e.target.dataset.iso] : null;
      const direct = hit && this.inPool(hit) ? hit : null;
      const pick = c => this.o.onPick && this.o.onPick(c);
      const k = this.t.k, magnify = prefs.small === "magnify" && !this.o.simple && !(this.o.plain && this.o.plain());
      const dist = d => { const p = this.scr([d.x, d.y]); return Math.hypot(p[0] - sx, p[1] - sy); };
      if (hit && !direct) { if (this.o.onOff) this.o.onOff(hit); return; } // a greyed-out country, not in this game
      // children: the country under the finger, or a bright one just off it (their misses land close to the target:
      // Anthony et al. 2013, "increase active area"); no magnifier or groups, which are one more thing to learn
      if (UX.kids) { const c = direct || this.nearBright(e); if (c) pick(c); else if (this.o.onSea) this.o.onSea(); return; }
      // a numbered circle (small countries too close to tell apart): zoom in on them. Its edge has 6 px of slack
      // over the sea, but a country under the finger beside it is that country
      const grp = (this.clusters || []).map(c => ({ c, d: Math.hypot(c.x * k + this.t.x - sx, c.y * k + this.t.y - sy) })).sort((a, b) => a.d - b.d)[0];
      if (grp && (grp.d <= R + 2 || (grp.d <= R + 8 && !hit))) { log("group", grp.c.m.map(d => d.c.iso).join(",")); this.zoomToCluster(grp.c); return; }
      const grouped = new Set((this.clusters || []).flatMap(c => c.m)); // (their own circles are hidden in the group)
      const rings = this.small.filter(d => ringOn(d, k) && !grouped.has(d));
      // the middle of a tiny country's circle is that country (a tap on San Marino's circle, inside Italy, is San Marino)
      const core = rings.filter(d => dist(d) <= R * 0.55).sort((a, b) => dist(a) - dist(b));
      const near = rings.filter(d => dist(d) <= R + 10).sort((a, b) => dist(a) - dist(b));
      if (!magnify) { // "Circles": the best guess, as the app does today: what's under the finger, or a circle close by
        const c = (core[0] && core[0].c) || direct || (near[0] && near[0].c);
        if (c) pick(c); else if (this.o.onSea) this.o.onSea();
        return;
      }
      if (core.length === 1) { pick(core[0].c); return; }
      if (core.length >= 2) { this.openLoupe(sx, sy, core.map(d => d.c), R); return; }
      // "Circles + magnifier": if the fingertip touches two or more countries, ask which one it meant. A finger
      // lands within about 1.5 mm of where it's aimed at best (Bi, Li and Zhai 2013), so that's how far we look
      // ...but a big neighbour (over 60 px) doesn't count: a finger aimed at it aims at its middle, far from here
      const touched = this.touched(e, direct).filter(c => !direct || c === direct || this.info.get(c).eq * k < 60);
      if (touched.length === 1) { pick(touched[0]); return; }
      if (touched.length >= 2) { this.openLoupe(sx, sy, touched, FINGER); return; }
      if (near.length >= 2) { this.openLoupe(sx, sy, near.map(d => d.c), R + 10); return; }
      if (near.length) { pick(near[0].c); return; }
      if (this.o.onSea) this.o.onSea();
    }
    // the countries in play under a fingertip: the one under its middle, and any within FINGER px of it
    touched(e, direct) {
      const out = new Set(direct ? [direct] : []), svg = this.svg.node();
      for (let a = 0; a < 8; a++) {
        const el = document.elementFromPoint(e.clientX + FINGER * Math.cos(a * Math.PI / 4), e.clientY + FINGER * Math.sin(a * Math.PI / 4));
        const c = el && svg.contains(el) && el.dataset && el.dataset.iso && this.W.byIso[el.dataset.iso];
        if (c && this.inPool(c)) out.add(c);
      }
      return [...out];
    }
    // the nearest country in play within 20 px of a tap that missed (probing outwards from the finger)
    nearBright(e) {
      for (const r of [6, 12, 20]) for (let a = 0; a < 12; a++) {
        const el = document.elementFromPoint(e.clientX + r * Math.cos(a * Math.PI / 6), e.clientY + r * Math.sin(a * Math.PI / 6));
        const c = el && el.classList.contains("land") && this.el.contains(el) && this.W.byIso[el.dataset.iso];
        if (c && this.inPool(c)) return c;
      }
      return null;
    }
    // the magnifier: the area under the finger, 4-7x bigger, to pick the country you meant (Shift / TapTap). Tiny
    // countries get the most magnification, as far as it still shows everything the finger touched (reach px away)
    openLoupe(sx, sy, cands, reach) {
      closeLoupe();
      const size = 240, k = this.t.k, gx = (sx - this.t.x) / k, gy = (sy - this.t.y) / k;
      const smallest = Math.min(...cands.map(c => { const inf = this.info.get(c); return inf ? (inf.pt ? 2 : inf.size * k) : 40; }));
      const mag = Math.max(4, Math.min(size / (2 * ((reach || FINGER) + 8)), 48 / Math.max(1, smallest))), span = size / (k * mag);
      const L = document.createElement("div"); L.className = "loupe";
      const left = Math.max(4, Math.min(this.w - size - 4, sx - size / 2)), top = Math.max(4, Math.min(this.h - size - 4, sy - size - 24 > 4 ? sy - size - 24 : sy + 24));
      L.style.left = left + "px"; L.style.top = top + "px";
      const vb = [gx - span / 2, gy - span / 2, span, span];
      const inView = c => { const inf = this.info.get(c), b = inf && inf.b; if (!b) return false; return !(b[1][0] < vb[0] || b[0][0] > vb[0] + span || b[1][1] < vb[1] || b[0][1] > vb[1] + span); };
      const polys = this.W.feats.filter(f => f.geometry.type !== "Point" && f.c && inView(f.c));
      const rr = 20 * span / size; // (a 40 px circle: a finger-sized target, even for the tiniest)
      L.innerHTML = `<svg viewBox="${vb.join(" ")}"><rect x="${vb[0]}" y="${vb[1]}" width="${span}" height="${span}" fill="var(--sea)"/>${polys.map(f => `<path class="land${this.inPool(f.c) ? "" : " off"}${f.c && this.cls(f.c) ? " " + this.cls(f.c) : ""}" data-iso="${f.c.iso}" d="${this.path(f)}" style="stroke-width:.8"/>`).join("")}
        ${cands.filter(c => { const inf = this.info.get(c); return inf && (inf.pt || inf.size * k * mag < 44); }).map(c => { const inf = this.info.get(c); return `<circle class="ring" data-iso="${c.iso}" cx="${inf.xy[0]}" cy="${inf.xy[1]}" r="${rr}"/>`; }).join("")}</svg>
        <span class="lx">Tap the one you mean</span>`;
      L.addEventListener("click", e => {
        e.stopPropagation();
        const iso = e.target.dataset && e.target.dataset.iso, c = iso && this.W.byIso[iso];
        if (c && this.inPool(c)) { log("tap", "magnifier: " + iso); closeLoupe(); this.o.onPick && this.o.onPick(c); }
      });
      this.el.appendChild(L); log("magnifier", cands.map(c => c.iso).join(","));
      setTimeout(() => { if (L.isConnected) document.addEventListener("click", loupeOutside, true); }, 0);
    }
    cls(c) { return (this.state || {})[c.iso] || ""; }
    set(c, cls) {
      this.state = this.state || {}; this.state[c.iso] = cls;
      this.paths.filter(f => f.c === c).attr("class", f => "land " + cls);
      this.rings.filter(d => d.c === c).attr("class", "ring " + cls);
      this.reclusterSoon();
    }
    reclusterSoon() { if (!this._rc) this._rc = requestAnimationFrame(() => { this._rc = 0; this.recluster(this.t.k); }); }
    clear() { this.state = {}; this.paths.attr("class", f => "land" + (this.inPool(f.c) ? "" : " off")); this.rings.attr("class", "ring"); this.markG.selectAll("*").remove(); this.reclusterSoon(); }
    pulse(c) { this.paths.filter(f => f.c === c).classed("pulse", false); void this.el.offsetWidth; this.paths.filter(f => f.c === c).classed("pulse", true); }
    mark(c, cls, text) {
      const inf = this.info.get(c); if (!inf) return;
      const k = this.t.k;
      this.markG.selectAll(`text[data-iso="${c.iso}"]`).remove();
      this.markG.append("text").attr("class", "mark " + cls).attr("data-iso", c.iso).attr("x", inf.xy[0]).attr("y", inf.xy[1] - (inf.size < 24 ? R + 4 : 0) / k)
        .style("font-size", 13 / k + "px").style("stroke-width", 3 / k + "px").text(text);
    }
    flyTo(c, pad = 3) {
      const inf = this.info.get(c); if (!inf) return;
      let k;
      if (inf.b && inf.size > 0) { const [[x0, y0], [x1, y1]] = inf.b; k = Math.max(1, 0.5 / Math.max((x1 - x0) * pad / this.w, (y1 - y0) * pad / this.h)); }
      else k = this.kmax / 2;
      k = Math.min(k, Math.max(10, this.kmax * 0.6));
      const t = d3.zoomIdentity.translate(this.w / 2 - inf.xy[0] * k, this.cy() - inf.xy[1] * k).scale(k);
      this.svg.transition().duration(700).call(this.zoom.transform, t);
    }
    home() { this.svg.transition().duration(500).call(this.zoom.transform, d3.zoomIdentity); }
  }
  UX.Map2 = Map2;
  let loupeEl = null;
  function closeLoupe() { const L = $(".loupe"); if (L) { L.remove(); document.removeEventListener("click", loupeOutside, true); return true; } return false; }
  // a tap outside the magnifier closes it (and is used up); once it's gone the listener removes itself
  function loupeOutside(e) {
    if (!$(".loupe")) { document.removeEventListener("click", loupeOutside, true); return; }
    if (!e.target.closest(".loupe")) { closeLoupe(); e.stopPropagation(); e.preventDefault(); }
  }

  // ---------- the game ----------
  const PEOPLE = [["Napoleon", "FRA"], ["Cleopatra", "EGY"], ["Mahatma Gandhi", "IND"], ["William Shakespeare", "GBR"], ["Frida Kahlo", "MEX"],
    ["Nelson Mandela", "ZAF"], ["Marie Curie", "POL"], ["Albert Einstein", "DEU"], ["Confucius", "CHN"], ["Simón Bolívar", "VEN"]];
  const norm = s => s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase().replace(/[^a-z]/g, "");
  UX.norm = norm;
  UX.last = null;
  let G = null; // the game being played
  UX.play = async (cfg, replace) => {
    UX.last = cfg;
    const sec = $('section[data-screen="game"]');
    const W = await UX.dataFor(cfg.mode === "continent" || cfg.mode === "history" ? "world" : cfg.region);
    const noun = UX.noun(cfg.region), typed = ["name", "namecap", "nameflag"].includes(cfg.mode), shows = cfg.mode === "name" || cfg.mode === "namecap"; // (shows: the one to name is lit on the map)
    const kids = !!cfg.kids, n = cfg.n || (kids ? 3 : 5);
    let pool, asks;
    if (cfg.mode === "continent") {
      const conts = ["Africa", "Europe", "Asia", "South America", "North America", "Oceania"].sort(() => Math.random() - 0.5).slice(0, n);
      asks = conts.map(ct => ({ kind: "continent", cont: ct, name: ct }));
      pool = new Set(W.list.map(c => c.iso));
    } else if (cfg.mode === "history") {
      asks = PEOPLE.slice().sort(() => Math.random() - 0.5).slice(0, n).map(([who, iso]) => ({ kind: "history", who, c: W.byIso[iso], name: W.byIso[iso].name }));
      pool = new Set(W.list.map(c => c.iso));
    } else {
      const needCap = cfg.mode === "capital" || cfg.mode === "namecap", needFlag = cfg.mode === "flag" || cfg.mode === "nameflag";
      let cands = W.list.filter(c => c.feature && UX.inRegion(c, cfg.region) && (!cfg.only || cfg.only.includes(c.iso))
        && (!needCap || (c.capitals && c.capitals[0])) && (!needFlag || !localOf(cfg.region) || c.flagSrc));
      if (cfg.big) cands = cands.filter(c => c.info && c.info.areaRank && c.info.areaRank <= cfg.big);
      pool = new Set((kids && cfg.big ? cands : W.list.filter(c => UX.inRegion(c, cfg.region))).map(c => c.iso)); // (kids: only the game's countries are bright)
      const order = cands.slice().sort(() => Math.random() - 0.5);
      // the first game ever: the first question is a big country, so it teaches itself (rule 7)
      if (!localStorage.getItem("gqux2.played." + VERSION) && !cfg.only) {
        const big = cands.slice().sort((a, b) => ((a.info && a.info.areaRank) || 999) - ((b.info && b.info.areaRank) || 999))[0];
        if (big) { order.splice(order.indexOf(big), 1); order.unshift(big); }
      }
      asks = order.slice(0, cfg.only ? cfg.only.length : n).map(c => ({ kind: cfg.mode, c, name: c.name }));
    }
    const first = !localStorage.getItem("gqux2.played." + VERSION);
    sec.querySelector("h1").textContent = cfg.label || "";
    sec.querySelector(".gamebody").innerHTML = `<div class="qbar"><div class="what"><span>${esc(cfg.what || "")}</span><span class="clock"></span></div>
        <div class="ask"></div><div class="dots">${asks.map(() => "<i></i>").join("")}</div></div>
      <div class="mapzone"><div class="gm"></div><div class="coach" hidden></div></div>
      <div class="gamebtns"><button type="button" class="tbtn" data-hint>💡 Hint</button><button type="button" class="tbtn" data-skip>Skip ›</button></div>
      ${typed ? `<div class="pad" style="margin-top:8px;display:flex;gap:8px"><input class="nameinput" placeholder="${cfg.mode === "namecap" ? "Type the capital" : `Type the ${noun}'s name`}" style="flex:1;min-height:48px;border-radius:12px;border:1px solid var(--line);padding:0 12px;font:inherit;background:var(--panel);color:var(--fg)" autocomplete="off" autocapitalize="off" spellcheck="false"><button type="button" class="tbtn" data-ok>OK</button></div>` : ""}`;
    const gm = sec.querySelector(".gm");
    if (replace) { UX.closeSheet(true); UX.go("game", true); } else UX.go("game");
    const map = new Map2(gm, { region: cfg.mode === "continent" || cfg.mode === "history" ? "world" : cfg.region, pool, onPick: c => answer(c), plain: () => G && G.first && G.q === 0, // (the teaching question: no close-up yet)
      onSea: () => kids && miss("🌊", "That's the sea! Try again."), onOff: c => miss("👉", kids ? `That's ${c.name}. Try a bright country!` : `${c.name} isn't in this game (it's grey).`) });
    await map.ready;
    G = { cfg, asks, q: 0, results: [], map, t0: Date.now(), kids, first, sec };
    const ask = sec.querySelector(".ask"), coach = sec.querySelector(".coach"), dots = [...sec.querySelectorAll(".dots i")];
    coach.onclick = () => { coach.hidden = true; }; // (a tap puts the tip away)
    let nudge = null, clock = null;
    const sayAsk = a => a.kind === "capital" ? `Tap the ${noun} whose capital is ${a.c.capitals[0]}` : a.kind === "flag" ? `Tap the ${noun} with this flag`
      : a.kind === "history" ? `Where was ${a.who} born? Tap the country` : a.kind === "continent" ? `Tap ${a.cont}` : a.kind === "name" ? `What is this ${noun} called? Type it below`
      : a.kind === "namecap" ? `What is the capital of ${a.name}?` : a.kind === "nameflag" ? `Whose flag is this? Type the ${noun}` : `Tap ${a.name} on the map`;
    function say(t) { if (t && kids && prefs.sound) UX.speak(t); }
    function miss(icon, t) { if (G.busy) return; coach.hidden = false; coach.innerHTML = `<span>${icon}</span><span>${esc(t)}</span>`; say(t); }
    const kidsAsk = a => !kids ? sayAsk(a) : a.kind === "find" ? `Where is ${a.name}?` : a.kind === "flag" ? "Which country has this flag? Tap it!" : sayAsk(a);
    // children's world games: each question on its own continent's map, so the countries are 2-4x bigger than on
    // the whole world (a 7-10 year old misses about 30% of 6 mm targets: Anthony et al. 2013)
    const perCont = kids && cfg.region === "world" && (cfg.mode === "find" || cfg.mode === "flag");
    const regionOf = c => Object.keys(CONT).find(r => ((c && c.cont) || [])[0] === CONT[r]) || "world";
    function setAsk() {
      const a = asks[G.q];
      if (perCont) { map.setRegion(regionOf(a.c)); sec.querySelector(".what span").textContent = "In " + UX.NAMES[regionOf(a.c)]; }
      ask.className = "ask"; ask.innerHTML = (a.kind === "flag" || a.kind === "nameflag" ? `<img class="flagq" src="${UX.flagSrc(a.c)}" alt="A flag">` : "") + esc(kidsAsk(a));
      dots.forEach((d, i) => d.classList.toggle("now", i === G.q));
      coach.hidden = true;
      if (typed) { if (shows) { map.set(a.c, "sel"); map.flyTo(a.c, 4); } const inp = sec.querySelector(".nameinput"); inp.value = ""; }
      if (G.first && G.q === 0) { coach.hidden = false; coach.innerHTML = `<span>👆</span><span>${kids ? "Tap the right place on the map!" : a.kind === "name" ? `The yellow ${noun} is the one to name. Type its name and press OK.` : a.kind === "namecap" ? `The yellow ${noun} is the one. Type its capital and press OK.` : a.kind === "nameflag" ? `Type the ${noun} this flag belongs to, then press OK.` : `<b>Tap the ${noun} on the map.</b> Tiny ${noun === "country" ? "countries" : noun + "s"} have a circle. Tap a circle with a number to zoom in.`}</span>`; }
      say(kids ? kidsAsk(a) : "");
      emit("ask", { a, q: G.q, n: asks.length, ask, sec });
      clearTimeout(nudge);
      nudge = setTimeout(() => { if (asks[G.q] !== a) return; const sub = a.c && a.c.info && a.c.info.sub; const where = !sub ? "" : a.kind === "find" ? `${a.name} is in ${sub}. ` : `It's in ${sub}. `;
        coach.hidden = false; coach.innerHTML = `<span>💡</span><span>${esc(kids ? `Look carefully! ${a.kind === "continent" ? "" : where}` : where)}${kids ? "" : "Pinch or tap <b>+</b> to zoom in, or tap <b>Hint</b>."}</span>`; say(kids ? "Look carefully!" : ""); }, 7000);
    }
    if (prefs.timer && !kids) { const ck = sec.querySelector(".clock"); clock = setInterval(() => { if (G && G.map === map) { const s = Math.round((Date.now() - G.t0) / 1000); ck.textContent = `⏱ ${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`; } else clearInterval(clock); }, 500); }
    function next() { G.q++; if (G.q < asks.length) setAsk(); else finish(); }
    function finish() { clearTimeout(nudge); clearInterval(clock); localStorage.setItem("gqux2.played." + VERSION, "1"); UX.end(G); }
    function answer(c, good) {
      const a = asks[G.q]; if (!a || G.busy) return;
      const ok = a.kind === "continent" ? (c.cont || []).includes(a.cont) : typed ? !!good : c === a.c;
      G.results.push({ a, got: c, ok, hinted: G.hinted }); G.hinted = false;
      dots[G.q].classList.add(ok ? "ok" : "no"); dots[G.q].textContent = ok ? "✓" : "✗";
      G.busy = true;
      if (a.kind === "continent") {
        W.list.filter(x => (x.cont || []).includes(a.cont)).forEach(x => map.set(x, "good"));
        if (!ok) map.set(c, "bad");
      } else {
        const target = a.c;
        if (ok) { map.set(target, "good"); map.mark(target, "good", kids || a.kind === "nameflag" ? "✓ " + target.name : "✓"); if (a.kind === "nameflag") map.flyTo(target); }
        else {
          if (!typed) { map.set(c, "bad"); map.mark(c, "bad", "✗"); }
          setTimeout(() => { map.set(target, "good"); map.mark(target, "good", "✓ " + target.name); map.pulse(target); if (!shows) map.flyTo(target); }, 500);
        }
      }
      ask.className = "ask " + (ok ? "ok" : "no");
      const capOf = a.kind === "namecap" ? `${a.c.capitals[0]}, the capital of ${a.name}` : a.name;
      ask.textContent = ok ? (kids ? "✓ Great job! ⭐" : `✓ Right: ${a.kind === "continent" ? a.cont : capOf}`) : typed ? `✗ It's ${capOf}` : (kids ? `✗ Good try! That was ${c.name}. ${a.name} is the ✓ one.` : `✗ That was ${c.name}. ${a.name} is marked ✓`);
      say(ask.textContent.replace(/[✓✗]/g, ""));
      emit("answer", { ok, a, got: c, ask, sec, wait: ok ? 1100 : 2600 });
      setTimeout(() => { G.busy = false; if (a.kind === "continent") map.clear(); if (!shows) map.home(); next(); }, ok ? 1100 : 2600);
    }
    G.answer = answer;
    sec.querySelector("[data-hint]").onclick = () => { const a = asks[G.q]; if (!a || !a.c) return; G.hinted = true; map.flyTo(a.c, 9); coach.hidden = false; coach.innerHTML = `<span>💡</span><span>It's somewhere here${a.c.info && a.c.info.sub ? ", in " + esc(a.c.info.sub) : ""}.</span>`; };
    sec.querySelector("[data-skip]").onclick = () => { const a = asks[G.q]; if (!a || G.busy) return; G.results.push({ a, got: null, ok: false, skipped: true }); dots[G.q].classList.add("no"); dots[G.q].textContent = "–";
      if (a.c) { map.set(a.c, "good"); map.mark(a.c, "good", "✓ " + a.name); map.pulse(a.c); map.flyTo(a.c); }
      ask.className = "ask no"; ask.textContent = `Skipped: ${a.name}${a.c ? " is marked ✓" : ""}`;
      emit("answer", { ok: false, skipped: true, a, got: null, ask, sec, wait: 1800 });
      G.busy = true; setTimeout(() => { G.busy = false; map.home(); next(); }, 1800); };
    const ok = sec.querySelector("[data-ok]");
    if (ok) { const inp = sec.querySelector(".nameinput");
      const check = () => { const a = asks[G.q]; if (!a || !inp.value.trim()) return; const good = (a.kind === "namecap" ? a.c.capitals || [] : [a.c.name, ...(a.c.names || [])]).some(x => norm(x) === norm(inp.value)); answer(good ? a.c : null, good); };
      ok.onclick = check; inp.onkeydown = e => { if (e.key === "Enter") check(); }; }
    setAsk();
  };
  UX.state = () => G; // (for the scripted checks)
  UX.giveUp = () => { if (!G) return; G.asks.slice(G.results.length).forEach(a => G.results.push({ a, got: null, ok: false, skipped: true })); UX.end(G); };
  UX.speak = t => { try { if (!window.speechSynthesis) return; speechSynthesis.cancel(); speechSynthesis.speak(Object.assign(new SpeechSynthesisUtterance(t.replace(/[⭐🎉👆💡]/g, "")), { rate: 0.95 })); } catch (e) { /* none */ } };

  // ---------- the end of a game, review ----------
  UX.end = g => {
    const res = g.results, n = res.filter(r => r.ok).length, missed = res.filter(r => !r.ok && r.a.c);
    const key = "gqux2.best." + VERSION + "." + (g.cfg.label || "") + "." + (g.cfg.region || ""), best = +localStorage.getItem(key) || 0, isBest = !g.demo && n > best;
    if (isBest) localStorage.setItem(key, n);
    if (!g.demo) { const plays = JSON.parse(localStorage.getItem("gqux2.plays." + VERSION) || "[]"); plays.push({ label: g.cfg.label, region: g.cfg.region, n, of: res.length, t: Date.now() }); localStorage.setItem("gqux2.plays." + VERSION, JSON.stringify(plays.slice(-50))); }
    const sec = $('section[data-screen="results"]');
    const praise = g.kids ? (n === res.length ? "Amazing! ⭐⭐⭐" : n ? "Well done! ⭐" : "Good try! Let's play again!")
      : n === res.length ? "Perfect!" + (isBest ? " New best 🎉" : "") : n ? `You found ${n}, and now you know where ${res.length - n} more ${res.length - n === 1 ? "is" : "are"}.${isBest ? " New best 🎉" : ""}` : "Now you know where they are: try them again.";
    sec.querySelector(".resbody").innerHTML = `<div class="results"><div class="big">${n} / ${res.length}</div><p class="best">${esc(praise)}</p></div>
      <div class="sectionlabel">Your answers <small style="text-transform:none;letter-spacing:0;font-weight:400">(tap one to see it on the map)</small></div>
      <ul class="answers">${res.map((r, i) => `<li data-i="${i}" data-log="answer: ${esc(r.a.name)}"><span>${r.ok ? "✓" : r.skipped ? "–" : "✗"} ${esc(r.a.kind === "history" ? r.a.who + " → " + r.a.name : r.a.name)}</span>${r.ok ? `<span class="ok">right</span>` : r.skipped ? `<span class="no">skipped</span>` : `<span class="no">you tapped ${esc(r.got ? r.got.name : "?")}</span>`}</li>`).join("")}</ul>`;
    const prac = sec.querySelector("[data-practise]");
    prac.hidden = !missed.length || g.cfg.mode === "continent" || g.cfg.mode === "history";
    prac.textContent = missed.length === 1 ? "Practise the one you missed" : `Practise the ${missed.length} you missed`;
    prac.onclick = () => UX.play({ ...g.cfg, only: missed.map(r => r.a.c.iso), label: (g.cfg.label || "") + ": practice" });
    sec.querySelectorAll(".answers li").forEach(li => li.onclick = () => UX.review(g, +li.dataset.i));
    UX.go("results", true);
    emit("end", { g, n, of: res.length, praise, isBest, missed, sec });
  };
  UX.review = async (g, i) => {
    const sec = $('section[data-screen="review"]'), box = sec.querySelector(".rvmap");
    UX.go("review");
    const pool = new Set(g.asks.filter(a => a.c).map(a => a.c.iso));
    const m = new Map2(box, { region: g.cfg.mode === "continent" || g.cfg.mode === "history" ? "world" : g.cfg.region, pool: null, onPick: c => UX.card(c, g.kids) });
    await m.ready;
    g.results.forEach(r => { if (!r.a.c) return; m.set(r.a.c, r.ok ? "good" : "bad"); m.mark(r.a.c, r.ok ? "good" : "bad", (r.ok ? "✓ " : "✗ ") + r.a.name); });
    sec.querySelector(".rvlist").innerHTML = g.results.filter(r => r.a.c).map(r => `<button type="button" class="chip" data-iso="${r.a.c.iso}">${r.ok ? "✓" : "✗"} ${esc(r.a.name)}</button>`).join("");
    sec.querySelectorAll(".rvlist .chip").forEach(b => b.onclick = () => m.flyTo(m.W.byIso[b.dataset.iso]));
    const r = g.results[i]; if (r && r.a.c) setTimeout(() => m.flyTo(r.a.c), 300);
  };

  // ---------- Learn, the country card ----------
  const fmt = n => n >= 1e9 ? (n / 1e9).toFixed(1) + " billion" : n >= 1e6 ? (n / 1e6).toFixed(1) + " million" : n >= 1e3 ? Math.round(n / 1e3) + " thousand" : String(n);
  UX.card = (c, kids) => {
    const i = c.info || {};
    const s = UX.sheet(`<button type="button" class="x" data-x aria-label="Close">✕</button><h2><img src="${UX.flagSrc(c)}" alt="" style="height:26px;vertical-align:-4px;border-radius:3px;margin-right:6px">${esc(c.name)}</h2>
      <p style="margin:6px 0">${esc((c.cont || []).join(" and "))}${i.sub && !(c.cont || []).includes(i.sub) ? " · " + esc(i.sub) : ""}</p>
      <p style="margin:6px 0">Capital: <b>${esc(c.capitals[0] || "–")}</b>${i.pop ? ` · ${fmt(i.pop)} people` : ""}</p>
      ${kids ? `<button type="button" class="go ghost" data-say>🔊 Hear about ${esc(c.name)}</button>` : `<details class="adv" style="margin:0"><summary>More facts</summary><p>Area: ${i.area ? i.area.toLocaleString("en-GB") + " km²" : "–"}<br>Languages: ${esc((i.langs || []).join(", ") || "–")}<br>Currency: ${esc(i.currency || "–")}</p></details>`}`);
    const b = s.querySelector("[data-say]"); if (b) b.onclick = () => UX.speak(`${c.name}. It is in ${(c.cont || [])[0] || ""}. Its capital is ${c.capitals[0] || ""}.`);
  };
  UX.learn = async (box, kids) => {
    const m = new Map2(box, { region: "world", onPick: c => { m.clear(); m.set(c, "sel"); m.mark(c, "", c.name); UX.card(c, kids); } });
    await m.ready; return m;
  };

  // ---------- the shared screens ----------
  UX.addShared = o => {
    const app = $(".app"), back = o.backLabel || "Back";
    const top = (title, extra = "") => `<div class="top"><button type="button" class="back">‹ ${back}</button><h1>${title}</h1>${extra}</div>`;
    app.insertAdjacentHTML("beforeend", `
      <section data-screen="game">${top("", `<button type="button" class="tbtn" data-giveup>${o.kids ? "Stop" : "Give up"}</button>`)}<div class="gamebody" style="display:flex;flex-direction:column;flex:1"></div></section>
      <section data-screen="results">${top(o.kids ? "All done!" : "Results")}<div class="resbody"></div>
        <button type="button" class="go" data-again>Play again</button>
        <button type="button" class="go ghost" data-practise hidden>Practise the ones you missed</button>
        <button type="button" class="go ghost" data-another>${o.kids ? "Pick another game" : "Choose another game"}</button></section>
      <section data-screen="review">${top("Your answers on the map")}<div class="chips rvlist" style="margin:4px 0 0"></div><div class="rvmap" style="min-height:440px;display:flex"></div></section>
      <section data-screen="learn">${top(o.kids ? "Explore the world" : "Learn about the world")}<p class="lead">${o.kids ? "Tap a country to hear about it!" : "Tap any country to learn about it. Pinch or tap + to zoom."}</p><div class="lmap" style="min-height:460px;display:flex"></div></section>
      <section data-screen="history">${top("Famous people")}<p class="lead">Where in the world were famous people born?</p>
        <div class="opts"><button type="button" class="opt on"><span class="rec">Start here</span><b>Where were they born?</b><small>A famous person comes up: tap the country they were born in</small></button></div>
        <details class="adv"><summary>More options (difficulty, rounds, era)</summary><p class="lead">Easy · 5 rounds · all eras</p></details>
        <button type="button" class="go" data-histstart>Play</button></section>
      <section data-screen="tm">${top("Time machine")}<div class="tmbody"></div></section>
      <section data-screen="settings">${top("Settings")}<div class="setbody"></div></section>
      <section data-screen="stats">${top(o.kids ? "My stars" : "Your scores")}<div class="statbody"></div></section>
      <section data-screen="help">${top("How to play")}<div class="pad"><p><b>Find</b>: a country's name comes up. Tap it on the map. Small countries have a circle. A circle with a number is a group of small countries close together: tap it to zoom in. Pinch or tap + to zoom.</p><p><b>Name</b>: a country is shown in yellow. Type its name.</p><p>After a game you see every answer, and can practise the ones you missed.</p></div></section>`);
    const sec = id => $(`section[data-screen="${id}"]`);
    sec("game").querySelector("[data-giveup]").onclick = () => UX.giveUp();
    sec("results").querySelector("[data-again]").onclick = () => UX.play(UX.last, true);
    sec("results").querySelector("[data-another]").onclick = () => o.chooseAnother();
    sec("history").querySelector("[data-histstart]").onclick = () => UX.play({ mode: "history", label: "Famous people", what: "Famous people" });
    let learnMap = null;
    UX.onShow(id => {
      if (id === "learn" && !learnMap) learnMap = UX.learn(sec("learn").querySelector(".lmap"), o.kids);
      if (id === "settings") settings(sec("settings"), o.kids);
      if (id === "stats") stats(sec("stats"));
    });
    timemachine(sec("tm"));
    UX.kids = !!o.kids;
  };
  function settings(sec, kids) {
    const row = (k, label, small, opts) => `<div class="row2" style="flex-wrap:wrap;gap:8px"><span style="flex:1 1 200px"><b>${label}</b><br><small style="color:var(--muted)">${small}</small></span>
      <span class="chips" style="padding:0">${opts.map(([v, l]) => `<button type="button" class="chip${String(prefs[k]) === String(v) ? " on" : ""}" data-k="${k}" data-v="${v}" data-log="setting: ${label} = ${l}">${l}</button>`).join("")}</span></div>`;
    sec.querySelector(".setbody").innerHTML = (kids ? "" : row("timer", "Clock", "Show a clock while you play", [[true, "On"], [false, "Off"]])) +
      (kids ? "" : row("small", "Small countries", "Circles: whatever is under your finger counts. With the magnifier: if your finger touches two countries, a close-up pops up to pick from", [["circles", "Circles"], ["magnify", "Circles + magnifier"]])) +
      row("cb", "Colours", "Right and wrong also have ✓ and ✗", [[false, "Standard"], [true, "Colour-blind friendly"]]) +
      row("sound", "Sound and read-aloud", "", [[true, "On"], [false, "Off"]]);
    sec.querySelectorAll("[data-k]").forEach(b => b.onclick = () => { const v = b.dataset.v; prefs[b.dataset.k] = v === "true" ? true : v === "false" ? false : v; savePrefs(); applyPrefs(); settings(sec, kids); });
  }
  function stats(sec) {
    const plays = JSON.parse(localStorage.getItem("gqux2.plays." + VERSION) || "[]");
    const best = {}; plays.forEach(p => { const k = (p.label || "") + " · " + (UX.NAMES[p.region] || p.region || ""); best[k] = Math.max(best[k] || 0, p.n) + 0; best[k + "#of"] = p.of; });
    const rows = Object.keys(best).filter(k => !k.endsWith("#of"));
    sec.querySelector(".statbody").innerHTML = `<div class="stat"><span>Games played</span><b>${plays.length}</b></div>` +
      (rows.length ? rows.map(k => `<div class="stat"><span>Best: ${esc(k)}</span><b>${best[k]} / ${best[k + "#of"]}</b></div>`).join("") : `<p class="lead">Play a game and your best scores appear here.</p>`);
  }
  function timemachine(sec) {
    sec.querySelector(".tmbody").innerHTML = `<p class="lead">Slide through 5,000 years of history, or type a year.</p>
      <div class="map" style="display:grid;place-items:center"><div style="text-align:center"><div style="font:700 56px var(--display)" class="tmyear">1914</div>
      <div class="tmwhat" style="color:var(--muted)">Modern world</div></div><span class="note">Not part of this example: the real time machine draws the map of that year</span></div>
      <div class="pad"><input type="range" min="-3000" max="2024" value="1914" style="width:100%;height:44px" aria-label="Year" class="tmrange">
      <div style="display:flex;gap:8px;margin-top:8px"><input class="tminput" inputmode="numeric" placeholder="Type a year, like 1500" style="flex:1;min-height:48px;border-radius:12px;border:1px solid var(--line);padding:0 12px;font:inherit;background:var(--panel);color:var(--fg)">
      <button type="button" class="tbtn" data-gotoyear>Go</button></div></div>`;
    const set = y => { y = Math.max(-3000, Math.min(2024, Math.round(y))); sec.querySelector(".tmyear").textContent = y < 0 ? `${-y} BC` : y; sec.querySelector(".tmrange").value = y;
      sec.querySelector(".tmwhat").textContent = y < 500 ? "Ancient world" : y < 1500 ? "Medieval world" : y < 1800 ? "Early modern" : "Modern world"; log("year", y); };
    sec.querySelector(".tmrange").oninput = e => set(+e.target.value);
    sec.querySelector("[data-gotoyear]").onclick = () => { const v = sec.querySelector(".tminput").value, m = /(\d+)\s*(bc)?/i.exec(v); if (m) set(m[2] ? -m[1] : +m[1]); };
  }

  // ---------- start ----------
  UX.init = (version, tasks, homeId, opts = {}) => {
    VERSION = version;
    prefs = Object.assign({ timer: !opts.kids, sound: true, small: opts.small || "magnify", cb: false }, JSON.parse(localStorage.getItem(PREFKEY()) || "{}"));
    applyPrefs();
    UX.restart = () => { UX.closeSheet(true); closeLoupe(); UX.home(opts.restartTo ? opts.restartTo() : homeId); };
    stack = [homeId]; history.replaceState({ id: homeId }, ""); show(homeId);
    document.addEventListener("click", e => { if (e.target.closest(".back")) { e.preventDefault(); UX.back(); } });
    tasksPanel(tasks, opts.kids);
    UX.world(); // (start loading the map straight away)
  };
  // tasks worded as situations, without the app's own button names (NN/g: "Tasks that include terms used in the interface bias users")
  UX.TASKS = ["You'd like to practise finding the countries of Africa. Start a game.",
    "Now you'd rather be tested on capital cities instead. Change the game.",
    "Play a game about the flags of Europe.",
    "Find a game about famous people from history, and start it.",
    "Use the app to find out the capital of Japan.",
    "You're in the middle of a game and want to stop and pick something else. Get back to where you choose games.",
    "The clock while you play is putting you off. Make it go away.",
    "See what the world looked like in the year 1500.",
    "Find out what your best score has been.",
    "Play a game, then find out which ones you got wrong and where they really are."];
  UX.KIDS_TASKS = ["Play a game.", "Find 3 places on the map.", "Go back to the beginning.", "Find out about Japan.", "(Grown-up) Make the app quiet."];
})();
