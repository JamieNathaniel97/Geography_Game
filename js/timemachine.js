// The time machine (Empires_and_wars.md, T1; prototype from the evening run of 2026-12-11): the world map from 3000 BC to
// today, with the states and empires of each year drawn over it from Cliopatria (Seshat Global History Databank, CC BY 4.0;
// tools/build_history_map.py). A slider (uneven: the centuries of antiquity are short, recent decades long), ‹ › to the
// previous or next year the map changes, Play with three speeds, typing a year, and "Today's borders" drawn faintly on top.
// Tap a state for its card. The app (js/app.js) enters it from More games › History › Time machine with
// GG.TimeMachine.enter(api); the map draws it through main.overlay and passes taps to GG.TimeMachine.onPoint.
(function () {
  const GG = (window.GG = window.GG || {});
  const $ = id => document.getElementById(id);
  let api = null, idx = null, year = 1914, rows = [], eraCache = new Map(), playing = null, speed = 1, ghost = false, sel = null;
  let landFC = null, empires = null, empireOf = new Map(); // the featured empires' facts (data/empires.json), by polity number
  // a game on the time machine's map (js/tmgames.js): { fill(p) -> a colour or undefined (the state's own), names: false
  // hides the names, tap(ll, hits) gets the taps (hits: every state under the finger, smallest first) }
  let game = null;
  // a story playing on the map (js/timelines.js): { draw(ctx, pt, proj, path, dark) its own layer, tap(ll) -> handled,
  // muted: the world's states drawn faintly behind it, nameless; own: land the story draws itself at a finer coast (a
  // GeoJSON geometry, without holes), where no state is drawn, so the map's coarser land doesn't show past that coast }
  let story = null;

  // the slider's scale: v (0-1000) <-> year, piecewise linear between these anchors
  const ANCHORS = [[0, -3000], [180, -500], [330, 500], [480, 1000], [620, 1500], [770, 1800], [880, 1900], [1000, 2024]];
  const yearOf = v => { for (let i = 1; i < ANCHORS.length; i++) { const [v1, y1] = ANCHORS[i], [v0, y0] = ANCHORS[i - 1];
    if (v <= v1) return Math.round(y0 + (y1 - y0) * (v - v0) / (v1 - v0)); } return 2024; };
  const valueOf = y => { for (let i = 1; i < ANCHORS.length; i++) { const [v1, y1] = ANCHORS[i], [v0, y0] = ANCHORS[i - 1];
    if (y <= y1) return v0 + (v1 - v0) * (y - y0) / (y1 - y0); } return 1000; };
  const ERA_NAMES = [[-3000, "Ancient"], [-500, "Classical"], [500, "Medieval"], [1500, "Early modern"], [1800, "Modern"], [1900, "20th century"], [2000, "21st century"]];
  const eraName = y => ERA_NAMES.filter(([s]) => y >= s).pop()[1];
  const fmtYear = y => (y < 0 ? `${-y} BC` : y < 1000 ? `AD ${y}` : String(y));
  // how many years a second Play moves, by era (then times the speed)
  const yps = y => (y < -500 ? 100 : y < 500 ? 50 : y < 1500 ? 25 : y < 1800 ? 10 : y < 1900 ? 4 : 2);

  async function getJSON(u) { const r = await fetch(u); if (!r.ok) throw new Error(u + ": " + r.status); return r.json(); }
  const eraFor = y => idx.eras.find(e => y >= e.from && y <= e.to) || idx.eras[idx.eras.length - 1];
  // every stretch of border, once (data/history/arcs.json): whole grid steps, each point as the step from the one before
  let arcsP = null;
  const loadArcs = () => arcsP || (arcsP = getJSON("data/history/arcs.json").then(d => d.arcs.map(q => {
    const pts = []; let x = 0, y = 0;
    for (let i = 0; i < q.length; i += 2) { x += q[i]; y += q[i + 1]; pts.push([x * d.grid, y * d.grid]); }
    return pts;
  })));
  // a shape: polygons of rings of arc numbers (each but the first as the change from the one before; ~i is arc i backwards)
  function shape(polys, arcs) {
    return { type: "MultiPolygon", coordinates: polys.map(poly => poly.map(ring => {
      const pts = []; let i = 0;
      for (const d of ring) { i += d; const a = i >= 0 ? arcs[i] : arcs[~i].slice().reverse(); for (let k = 0; k < a.length - 1; k++) pts.push(a[k]); }
      pts.push(pts[0]);
      return pts;
    })) };
  }
  async function loadEra(e) {
    if (!eraCache.has(e.file)) eraCache.set(e.file, Promise.all([getJSON("data/history/" + e.file), loadArcs()]).then(([d, arcs]) =>
      d.rows.map(([p, f, t, a, polys]) => { const g = shape(polys, arcs); return { p, f, t, a, g, b: d3.geoBounds(g) }; })));
    return eraCache.get(e.file);
  }
  async function setYear(y, fromSlider) {
    year = Math.max(idx.start, Math.min(idx.end, Math.round(y)));
    const e = eraFor(year), want = year, all = await loadEra(e);
    if (want !== year || !api) return; // (a later year was asked for while this loaded, or the time machine was closed)
    rows = all.filter(r => r.f <= year && r.t >= year).sort((a, b) => b.a - a.a); // big first, so small ones draw on top
    const i = idx.eras.indexOf(e); if (idx.eras[i + 1]) loadEra(idx.eras[i + 1]); // (the next era, ready for Play)
    if (sel && !rows.some(r => r.p === sel.p)) sel = null;
    if (!fromSlider) $("tmRange").value = valueOf(year);
    $("tmYear").textContent = fmtYear(year);
    $("tmEra").textContent = `${eraName(year)} · ${rows.length} states and empires`;
    if (sel) showCard(sel);
    api.main.requestDraw();
  }
  function step(dir) {
    const c = idx.changes;
    const y = dir > 0 ? c.find(v => v > year) : [...c].reverse().find(v => v < year);
    if (y !== undefined) setYear(y);
  }
  function play(on) {
    clearInterval(playing); playing = null;
    $("tmPlay").textContent = on ? "❚❚" : "▶";
    $("tmPlay").setAttribute("aria-label", on ? "Pause" : "Play");
    if (!on) return;
    if (year >= idx.end) setYear(idx.start);
    let acc = 0;
    playing = setInterval(() => {
      acc += yps(year) * speed * 0.1;
      if (acc < 1) return;
      const n = Math.floor(acc); acc -= n;
      if (year + n >= idx.end) { setYear(idx.end); play(false); return; }
      setYear(year + n);
    }, 100);
  }

  // ---------- drawing (main.overlay): the states, clipped to the map's own land, with names on the big ones ----------
  function draw(ctx, pt, proj) {
    if (!rows.length) return;
    const path = d3.geoPath(proj, ctx), dark = GG.isDark && GG.isDark();
    ctx.save();
    ctx.beginPath(); path(landFC); ctx.clip();
    if (story && story.own) { ctx.beginPath(); ctx.rect(-1e6, -1e6, 2e6, 2e6); path(story.own); ctx.clip("evenodd"); }
    const muted = story && story.muted;
    for (const r of rows) {
      const P = idx.polities[r.p];
      ctx.beginPath(); path(r.g);
      const gc = game && game.fill ? game.fill(r.p) : undefined;
      ctx.globalAlpha = sel && sel.p === r.p ? 1 : gc ? 0.92 : muted ? (dark ? 0.5 : 0.6) : dark ? 0.7 : 0.82;
      ctx.fillStyle = gc || (muted ? (dark ? "#3c4744" : "#dcd8cc") : P.col); ctx.fill();
      ctx.globalAlpha = 0.9; ctx.lineWidth = sel && sel.p === r.p ? 2 : 0.6; ctx.strokeStyle = dark ? "#0b1417" : "#ffffff"; ctx.stroke();
    }
    ctx.restore(); ctx.globalAlpha = 1;
    if (story) story.draw(ctx, pt, proj, path, dark);
    if (ghost && api.geo().borders110) { // today's borders, faint, on top
      ctx.beginPath(); path(api.geo().borders110); ctx.globalAlpha = 0.6; ctx.lineWidth = 0.8; ctx.setLineDash([3, 3]);
      ctx.strokeStyle = dark ? "#e4ecee" : "#17262b"; ctx.stroke(); ctx.setLineDash([]); ctx.globalAlpha = 1;
    }
    // names: the states big enough on screen to hold one (not in a game that asks for them, nor behind a story)
    if ((game && !game.names) || story) return;
    ctx.font = "600 11px Barlow, system-ui, sans-serif"; ctx.textAlign = "center"; ctx.textBaseline = "middle";
    ctx.lineJoin = "round";
    for (const r of rows) {
      const a = path.area(r.g); if (a < 1800) continue;
      if (!r.c) r.c = d3.geoCentroid(r.g);
      const p = pt(r.c); if (!p) continue;
      const name = idx.polities[r.p].n.replace(/^\((.*)\)$/, "$1");
      if (ctx.measureText(name).width > Math.sqrt(a) * 1.6) continue;
      ctx.lineWidth = 3; ctx.strokeStyle = dark ? "rgba(11,20,23,0.85)" : "rgba(255,255,255,0.85)"; ctx.strokeText(name, p[0], p[1]);
      ctx.fillStyle = dark ? "#e4ecee" : "#17262b"; ctx.fillText(name, p[0], p[1]);
    }
  }

  // ---------- tapping: the smallest state under the finger ----------
  function rowsAt(ll) {
    const [x, y] = ll;
    const hits = rows.filter(r => { const b = r.b; const inLon = b[0][0] <= b[1][0] ? x >= b[0][0] && x <= b[1][0] : x >= b[0][0] || x <= b[1][0];
      return inLon && y >= b[0][1] && y <= b[1][1] && d3.geoContains(r.g, ll); });
    return hits.sort((a, b) => a.a - b.a);
  }
  const rowAt = ll => rowsAt(ll)[0] || null;
  function showCard(r) {
    const P = idx.polities[r.p], esc = api.esc, num = n => n.toLocaleString("en-GB");
    $("lcFlag").hidden = true;
    $("lcName").textContent = P.n.replace(/^\((.*)\)$/, "$1");
    $("lcSub").textContent = `${fmtYear(P.from)} – ${P.to >= 2024 ? "today" : fmtYear(P.to)}`;
    const rows2 = [
      [`Area in ${fmtYear(year)}`, `${num(Math.round(r.a / 1000) * 1000)} km²`],
      ["At its largest", `${num(Math.round(P.peak / 1000) * 1000)} km² (${fmtYear(P.peakYear)})`],
      ["Part of", P.rel ? P.rel.replace(/^\((.*)\)$/, "$1") : ""],
    ].filter(x => x[1]);
    const E = empireOf.get(r.p);
    if (E) { // a featured empire: its own facts
      const cap = (E.caps || []).filter(([y]) => y <= year).pop();
      rows2.splice(0, 0, ["Capital", cap ? cap[1] : ""]);
      rows2.push(["Government", E.gov], ["Languages", E.lang], ["Religion", E.rel]);
      $("lcSub").textContent = [E.own !== E.n ? E.own : "", `${fmtYear(E.years[0])} – ${fmtYear(E.years[1])}`].filter(Boolean).join(" · ");
    }
    $("lcMain").innerHTML = rows2.filter(x => x[1]).map(([k, v]) => `<dt>${esc(k)}</dt><dd>${esc(v)}</dd>`).join("");
    $("lcMore").innerHTML = (E ? `<dl class="lcfacts"><dt>How it rose</dt><dd>${esc(E.rose)}</dd><dt>How it fell</dt><dd>${esc(E.fell)}</dd>` +
      (E.after && E.after.length ? `<dt>After it</dt><dd>${esc(E.after.join(", "))}</dd>` : "") + "</dl>" : "") +
      (P.wp ? `<p class="dspnote">Wikipedia: ${esc(P.wp.replace(/_/g, " "))}</p>` : "");
    api.cardShown();
    // a featured empire with a story (js/timelines.js, Timelines.md): play it from its card
    if (E && GG.Timelines && !(GG.Timelines.story && GG.Timelines.story.on)) GG.Timelines.storiesOf(E.id).then(list => {
      if (!list.length || !sel || sel.p !== r.p || $("learnCard").hidden) return;
      const b = document.createElement("button");
      b.className = "btn primary stplaybtn"; b.type = "button"; b.textContent = "▶ Play its story";
      b.onclick = () => GG.Timelines.story.start(list[0].id);
      $("lcMain").appendChild(b);
    });
  }

  GG.TimeMachine = {
    active: () => !!api,
    async enter(a, startYear = 1914) {
      api = a; sel = null;
      try { idx = idx || await getJSON("data/history/index.json"); }
      catch (e) { api.toast("The time machine's map isn't ready yet", 3000); api = null; return false; }
      landFC = { type: "FeatureCollection", features: api.geo().f110 };
      if (!empires) getJSON("data/empires.json").then(list => { empires = list; list.forEach(e => e.pol.forEach(p => { if (!empireOf.has(p)) empireOf.set(p, e); })); }).catch(() => {});
      api.main.overlay = draw;
      api.main.noMarkers = true; api.main.disputes = null; // (no small-country circles or disputed outlines: the states are the map)
      $("tmBar").hidden = false;
      $("tmCredit").hidden = false; $("tmExit").hidden = false;
      await setYear(startYear);
      return true;
    },
    leave() {
      if (!api) return;
      play(false);
      if (game && game.leave) game.leave();
      game = null;
      if (story && GG.Timelines) GG.Timelines.story.stop(false);
      story = null;
      api.main.overlay = null; api.main.noMarkers = false; api.main.requestDraw();
      GG.tmOn = false;
      $("tmBar").hidden = true; $("tmCredit").hidden = true; $("tmExit").hidden = true;
      api = null; sel = null;
    },
    onPoint(view, x, y) {
      const ll = view.lonLatAt(x, y); if (!ll) return true;
      if (game) { if (game.tap) game.tap(ll, rowsAt(ll)); return true; }
      if (story && story.tap(ll)) { sel = null; api.main.requestDraw(); return true; }
      const r = rowAt(ll);
      sel = r;
      if (r) showCard(r); else api.hideCard();
      api.main.requestDraw();
      return true;
    },
    setYear: y => setYear(y), get year() { return year; }, get rows() { return rows; }, rowAt, rowsAt, yearOf, valueOf, fmtYear,
    get index() { return idx; }, get api() { return api; },
    // a game takes over the map (null gives it back): the slider is hidden while it plays
    setGame(g) {
      game = g; sel = null;
      $("tmBar").hidden = !!g;
      if (api) { api.hideCard(); api.main.requestDraw(); }
    },
    get game() { return game; },
    // a story takes over the slider (null gives it back); the map stays the time machine's
    setStory(st) {
      story = st; sel = null; play(false);
      $("tmBar").hidden = !!st || !!game;
      if (api) { api.hideCard(); api.main.requestDraw(); }
    },
    get story() { return story; },
  };

  // ---------- the bar's controls ----------
  $("tmRange").addEventListener("input", e => { play(false); setYear(yearOf(+e.target.value), true); });
  $("tmPrev").onclick = () => { play(false); step(-1); };
  $("tmNext").onclick = () => { play(false); step(1); };
  $("tmPlay").onclick = () => play(!playing);
  $("tmSpeed").onclick = () => { speed = speed === 1 ? 3 : speed === 3 ? 10 : 1; $("tmSpeed").textContent = speed + "×"; };
  $("tmGhost").onclick = () => { ghost = !ghost; $("tmGhost").classList.toggle("on", ghost); $("tmGhost").setAttribute("aria-pressed", ghost); api && api.main.requestDraw(); };
  // tap the year to type one ("1066", "44 BC", "-44")
  $("tmYear").onclick = () => {
    const box = $("tmYearInput"); box.hidden = false; $("tmYear").hidden = true; box.value = ""; box.focus();
  };
  const typed = () => {
    const box = $("tmYearInput"), s = box.value.trim().toUpperCase();
    box.hidden = true; $("tmYear").hidden = false;
    const m = s.match(/^(-?\d{1,4})\s*(BC|BCE|AD|CE)?$/); if (!m) return;
    let y = +m[1]; if (m[2] === "BC" || m[2] === "BCE") y = -Math.abs(y);
    play(false); setYear(y);
  };
  $("tmYearInput").addEventListener("keydown", e => { if (e.key === "Enter") typed(); if (e.key === "Escape") { $("tmYearInput").hidden = true; $("tmYear").hidden = false; } });
  $("tmYearInput").addEventListener("blur", typed);
})();
