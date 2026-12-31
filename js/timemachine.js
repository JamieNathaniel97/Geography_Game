// The time machine (Empires_and_wars.md, T1; prototype from the evening run of 2026-12-11): the world map from 3000 BC to
// today, with the states and empires of each year drawn over it from Cliopatria (Seshat Global History Databank, CC BY 4.0;
// tools/build_history_map.py). A slider (uneven: the centuries of antiquity are short, recent decades long), ‹ › to the
// previous or next year the map changes, Play with three speeds, typing a year, and "Today's borders" drawn faintly on top.
// Tap a state for its card. A page before the map (and "Choose empires" on it) asks what to show: all empires, one alone
// from its birth to its end, or several (see "choosing"). Playing, the borders move between the years the map changes
// instead of jumping (see "movement"), and time slows down when a lot changes at once (see "pace"). The app (js/app.js)
// opens that page from Learn › History and enters with GG.TimeMachine.enter(api, choice); the map draws it through
// main.overlay and passes taps to GG.TimeMachine.onPoint. Stories (js/timelines.js) play on its map: GG.TimeMachine.setStory.
(function () {
  const GG = (window.GG = window.GG || {});
  const $ = id => document.getElementById(id);
  let api = null, idx = null, year = 1914, rows = [], eraCache = new Map(), playing = null, speed = 1, ghost = false, sel = null;
  let empires = null, empiresOf = new Map(); // the featured empires' facts (data/empires.json), by polity number: a list, as one state can be part of two (Macedon: Philip's kingdom, then Alexander's empire)
  // a game on the time machine's map (js/tmgames.js): { fill(p) -> a colour or undefined (the state's own), names: false
  // hides the names, tap(ll, hits) gets the taps (hits: every state under the finger, smallest first) }
  let game = null;
  // a story playing on the map (js/timelines.js): { key() what its land looks like now, paint(c, P, k, dark) its land (P(shape): a
  // path; k: the paths' own scale), cut to the land as drawn, as the states are; draw(ctx, pt, proj, path, dark) its names and
  // markers; tap(ll, hits, land) -> handled (land: the tap is on land); muted: the world's states drawn faintly behind it, nameless }
  let story = null, stories = new Map(); // (stories: a featured empire's id -> the first story about it, for its card)
  // one empire alone, or several (from a card, or the chooser): { name, parts: [{ name, pols, col }], pols: Set of all their
  // polity numbers, cols: Map polity -> colour (several only), from, to (the years they have shapes), changes: the years
  // they change, empty: stretches with none of them on the map (both once their files are in), ended: they've all gone }
  let focus = null;
  let mark = null; // a place named on the map (js/whatshappening.js): { ll, text, year }, until the year moves on or the map is tapped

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
  // (a row's shape and box are made when they're first wanted: a whole era's at once held Play up)
  class Row {
    constructor(q, arcs) { [this.p, this.f, this.t, this.a, this.q] = q; this.arcs = arcs; }
    get g() { return this._g || (this._g = shape(this.q, this.arcs)); }
    // [[west, south], [east, north]] (the data's shapes are cut at the date line)
    get b() {
      if (this._b) return this._b;
      let w = 999, s = 999, e = -999, n = -999;
      for (const poly of this.q) { let i = 0; for (const d of poly[0]) { i += d; const a = this.arcs[i < 0 ? ~i : i], q = a.box || (a.box = boxOf(a));
        if (q[0] < w) w = q[0]; if (q[1] < s) s = q[1]; if (q[2] > e) e = q[2]; if (q[3] > n) n = q[3]; } }
      return (this._b = [[w, s], [e, n]]);
    }
    get keys() { return this._k || (this._k = this.q.map(poly => JSON.stringify(poly))); } // each polygon's arcs: the same arcs are the same shape
  }
  async function loadEra(e) {
    if (!eraCache.has(e.file)) {
      const load = Promise.all([getJSON("data/history/" + e.file), loadArcs()]).then(([d, arcs]) => d.rows.map(q => new Row(q, arcs)));
      load.catch(() => eraCache.delete(e.file)); // (offline: tried again the next time it's wanted)
      eraCache.set(e.file, load);
    }
    return eraCache.get(e.file);
  }
  const strip = n => n.replace(/^\((.*)\)$/, "$1"); // "(British Empire)": a group of states in the data
  // the years on the slider: all of them, or the followed empire's own (its last step: the year after it, when it's gone)
  const firstYear = () => (focus ? focus.from : idx.start);
  const lastYear = () => (focus ? Math.min(idx.end, focus.to + 1) : idx.end);
  const sliderYear = v => (focus ? Math.round(focus.from + (lastYear() - focus.from) * v / 1000) : yearOf(v));
  const sliderValue = y => (focus ? 1000 * (y - focus.from) / Math.max(1, lastYear() - focus.from) : valueOf(y));
  // smooth: the borders move from the year before's to this one's (Play and ‹ ›); else the map is at once this year's
  async function setYear(y, fromSlider, smooth) {
    year = Math.max(firstYear(), Math.min(lastYear(), Math.round(y)));
    const e = eraFor(year), want = year, asked = focus, all = await loadEra(e);
    if (want !== year || asked !== focus || !api) return; // (another year or empire was asked for while this loaded, or it closed)
    const before = rows;
    rows = all.filter(r => r.f <= year && r.t >= year && (!focus || focus.pols.has(r.p))).sort((a, b) => b.a - a.a); // big first, so small ones draw on top
    if (smooth && canMove()) startMoves(before, rows); else moves.clear();
    drawn++;
    const i = idx.eras.indexOf(e); if (idx.eras[i + 1]) loadEra(idx.eras[i + 1]).catch(() => {}); // (the next era, ready for Play)
    if (sel) { // the same state's row this year, or the next part of the same featured empire (the Roman Republic, then the Empire)
      const E = empireAt(sel.p);
      sel = rows.find(r => r.p === sel.p) || (E && rows.find(r => E.pol.includes(r.p))) || null;
    }
    if (focus) focus.ended = year > focus.to;
    if (mark && mark.year !== year) mark = null;
    if (!fromSlider) $("tmRange").value = sliderValue(year);
    $("tmYear").textContent = fmtYear(year);
    const many = focus && focus.parts.length > 1, there = many ? focus.parts.filter(q => q.pols.some(p => rows.some(r => r.p === p))) : [];
    if (!focus) $("tmEra").innerHTML = `${rows.length} states<span class="wide"> and empires · ${eraName(year)}</span>`; // (a phone's bar has room for the first of it, beside "What's happening")
    else $("tmEra").textContent =
      many ? (focus.ended ? "The last of them has gone" : there.length ? `${there.length} of ${focus.parts.length} on the map` : "None of them on the map")
      : focus.ended ? `${focus.name}: its end on this map`
      : rows.length ? `${focus.name} · ${areaText(Math.max(...rows.map(r => r.a)))}` : `${focus.name}: no territory on the map`;
    if (many) [...$("tmKey").children].forEach((b, i) => b.classList.toggle("off", !there.includes(focus.parts[i])));
    focusTools();
    if (sel) showCard(sel, true);
    if (war) warYear();
    api.main.requestDraw();
    if (moves.size) run();
  }
  const areaText = a => `${(Math.round(a / 1000) * 1000).toLocaleString("en-GB")} km²`;
  function step(dir) {
    const c = focus && focus.changes || idx.changes;
    const y = dir > 0 ? c.find(v => v > year) : [...c].reverse().find(v => v < year);
    if (y !== undefined) setYear(y, false, true);
  }
  // Play, and the moving borders: one clock, running while either needs it
  let clock = 0, last = 0, acc = 0, loading = false;
  function run() { if (!clock) { last = performance.now(); clock = requestAnimationFrame(tick); } }
  function tick() {
    clock = 0;
    if (!api) return;
    const now = performance.now(), dt = Math.min(100, now - last) / 1000; last = now;
    if (playing && !loading) {
      acc += dt; // (the time not yet spent, in seconds)
      let y = year;
      for (const end = lastYear(); y < end;) { const d = dwell(y); if (acc < d) break; acc -= d; y++; }
      if (y !== year) {
        loading = true;
        setYear(y, false, true).catch(() => { play(false); if (api) api.toast("These years didn't load: check the connection.", 2600); })
          .finally(() => { loading = false; });
        if (y >= lastYear()) play(false);
      }
    }
    let done = false;
    for (const [p, m] of moves) if (now >= m.t0 + m.ms) { moves.delete(p); done = true; }
    if (moves.size || done) { drawn++; api.main.requestDraw(); }
    const fading = now < namesBusy; // (names on their way in, out or along: see "names")
    if (fading && !moves.size && !done) api.main.requestDraw();
    if (playing || moves.size || fading) { clock = requestAnimationFrame(tick); }
  }
  function play(on) {
    playing = !!on; acc = 0;
    $("tmPlay").textContent = on ? "❚❚" : "▶";
    $("tmPlay").setAttribute("aria-label", on ? "Pause" : "Play");
    if (sel && api) api.main.requestDraw(); // (its outline goes, or comes back)
    if (!on) return;
    if (year >= lastYear()) { if (focus) rows = []; setYear(firstYear(), false, !!focus); }
    run();
  }

  // ---------- pace: how long Play stays on each year ----------
  // As long as the chosen speed gives it, or longer when a lot changes at once: by the share of the land in view that changes
  // hands that year (data/history/pace.json, tools/build_history_pace.py), counting only the followed empires' own changes
  // while following. A faster speed shortens the quiet years more than the busy ones. A stretch with none of the followed
  // empires on the map goes by quickly.
  const HOLD = 2.4, SHARE = 0.17, OWN = 0.11, EMPTY = 1.2; // the longest on one year (s); the share that gets it 63% of that (OWN: following); a whole empty stretch (s)
  let paceData = null, seen = { key: "", at: 0, n: new Map(), land: 0 }, kept = new Map();
  const cellArea = c => { const s = 10 * Math.floor(c / 36) - 90; return 6371 ** 2 * 10 * RAD * (Math.sin((s + 10) * RAD) - Math.sin(s * RAD)) / 1000; };
  // the 10-degree cells of the world on screen, by how many of a grid of points on it fall in each
  function look() {
    const m = api.main, key = [m.mode, m.w, m.h, m.t.x, m.t.y, m.t.k].join(), now = performance.now();
    if (seen.key === key || (seen.key && now - seen.at < 300)) return; // (while the view moves, now and then is enough)
    const gap = Math.max(16, Math.min(40, m.pxPerDeg() * 7)), n = new Map(); let land = 0;
    for (let x = gap / 2; x < m.w; x += gap) for (let y = gap / 2; y < m.h; y += gap) {
      const ll = m.lonLatAt(x, y); if (!ll) continue;
      const c = 36 * Math.min(17, Math.floor((ll[1] + 90) / 10)) + Math.min(35, Math.floor((ll[0] + 180) / 10));
      n.set(c, (n.get(c) || 0) + 1);
    }
    for (const [c, k] of n) land += k * (paceData.land[c] || 0) / cellArea(c);
    seen = { key, at: now, n, land }; kept.clear();
  }
  // how long a year's changes need (s): none, for most years
  function hold(y) {
    if (!paceData || game) return 0;
    look();
    let s = kept.get(y);
    if (s === undefined) {
      const l = paceData.years[y] || []; let sum = 0;
      for (let i = 0; i < l.length; i += 2 + 2 * l[i + 1]) { // (the whole map, -1, comes first)
        if (focus ? !focus.pols.has(l[i]) : l[i] !== -1) continue;
        for (let j = i + 2; j < i + 2 + 2 * l[i + 1]; j += 2) { const k = seen.n.get(l[j]); if (k) sum += k * l[j + 1] / cellArea(l[j]); }
      }
      kept.set(y, (s = seen.land ? HOLD * (1 - Math.exp(-sum / seen.land / (focus ? OWN : SHARE))) : 0));
    }
    return s / Math.sqrt(speed);
  }
  function dwell(y) {
    const s = 1 / (yps(y) * speed), gap = focus && focus.empty && focus.empty.find(([a, b]) => y >= a && y <= b);
    return gap ? Math.min(s, EMPTY / (gap[1] - gap[0] + 1)) : Math.max(s, hold(y));
  }
  // how long from this year to another, playing (ms; "long enough" past 3 s)
  const timeTo = y => { let s = 0; for (let v = year; v < y && s < 3; v++) s += dwell(v); return s * 1000; };

  // ---------- movement: the borders between one year's shapes and the next's ----------
  // A state that changed is drawn part-way for about 0.9 s (up to 2 s in a year with a lot to see) from the year it changed: the land it gains fills outward from
  // its old border (the old shape with an ever wider outline, kept inside the new shape), and land it loses to nobody
  // draws back the same way; land it loses to a neighbour stays until the neighbour's own front has covered it. A new
  // state, or a new piece far from the rest (a colony), grows from its middle. Only the polygons that changed move.
  const moves = new Map(); // polity -> { a (area: its place in the drawing order), keep, F (before), T (after), gain, loss, under, t0, ms }
  let drawn = 0; // (counts the changes to what's drawn, so a still map keeps its picture)
  const RAD = Math.PI / 180, NEAR = 1.5 * RAD;
  const still = window.matchMedia ? matchMedia("(prefers-reduced-motion: reduce)") : { matches: false };
  const canMove = () => !game && !still.matches;
  const piece = (rows, not, want) => { // some of the polygons of a state's rows, as a shape of its own
    const q = rows.flatMap(r => r.q.filter((_, i) => not.has(r.keys[i]) === want));
    return q.length ? new Row([rows[0].p, 0, 0, 0, q], rows[0].arcs) : null; };
  const unit = ([x, y]) => { const c = Math.cos(y * RAD); return [c * Math.cos(x * RAD), c * Math.sin(x * RAD), Math.sin(y * RAD)]; };
  const sample = (list, n) => { if (list.length <= n) return list; const out = []; for (let i = 0; i < n; i++) out.push(list[Math.floor(i * list.length / n)]); return out; };
  const inPoly = (poly, [x, y]) => { let on = false;
    for (const ring of poly) for (let i = 0, j = ring.length - 1; i < ring.length; j = i++) {
      const [xi, yi] = ring[i], [xj, yj] = ring[j];
      if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) on = !on;
    } return on; };
  const boxOf = ring => { let a = 999, b = 999, c = -999, d = -999; for (const [x, y] of ring) { if (x < a) a = x; if (x > c) c = x; if (y < b) b = y; if (y > d) d = y; } return [a, b, c, d]; };
  const inBox = (b, [x, y]) => x >= b[0] && x <= b[2] && y >= b[1] && y <= b[3];
  // how the shape `to` is filled from `from`: { w: how far its front has to go (radians; stretch: the flat map's, at that
  // latitude), seeds: the pieces that grow from their own middle [{ c, r }] }
  function spread(from, to) {
    const out = { w: 0, lat: 0, seeds: [] };
    const fPts = sample(from.flatMap(p => p[0]), 240), fU = fPts.map(unit), fBox = from.map(p => boxOf(p[0]));
    const inFrom = ll => from.some((p, i) => inBox(fBox[i], ll) && inPoly(p, ll));
    for (const poly of to) {
      const pts = sample(poly[0], 60), box = boxOf(poly[0]);
      let far = 0, lat = 0, joined = false;
      if (fPts.length) {
        for (const ll of pts) {
          if (inFrom(ll)) { joined = true; continue; }
          const u = unit(ll); let d = 9;
          for (const v of fU) { const q = (u[0] - v[0]) ** 2 + (u[1] - v[1]) ** 2 + (u[2] - v[2]) ** 2; if (q < d) d = q; }
          d = Math.sqrt(d); if (d < NEAR) joined = true;
          if (d > far) far = d;
          lat = Math.max(lat, Math.abs(ll[1]));
        }
        if (!joined) joined = fPts.some(ll => inBox(box, ll) && inPoly(poly, ll));
      }
      if (joined) { out.w = Math.max(out.w, far * 1.1); out.lat = Math.max(out.lat, lat); continue; }
      const m = [d3.mean(pts, q => q[0]), d3.mean(pts, q => q[1])], u = unit(m);
      out.seeds.push({ c: m, r: Math.max(...pts.map(q => { const v = unit(q); return Math.hypot(u[0] - v[0], u[1] - v[1], u[2] - v[2]); })) * 1.05, lat: Math.max(...pts.map(q => Math.abs(q[1]))) });
    }
    return out;
  }
  // points a little inside a shape's outline (for asking whose land it is now)
  const inside = polys => sample(polys.flatMap(p => { const c = [d3.mean(p[0], q => q[0]), d3.mean(p[0], q => q[1])];
    return sample(p[0], 12).map(([x, y]) => [x * 0.85 + c[0] * 0.15, y * 0.85 + c[1] * 0.15]); }), 16);
  function byPolity(list) {
    const m = new Map();
    for (const r of list) { const o = m.get(r.p); if (o) o.push(r); else m.set(r.p, [r]); }
    return m;
  }
  const holds = (r, ll) => { const b = r.b; const inLon = b[0][0] <= b[1][0] ? ll[0] >= b[0][0] && ll[0] <= b[1][0] : ll[0] >= b[0][0] || ll[0] <= b[1][0];
    return inLon && ll[1] >= b[0][1] && ll[1] <= b[1][1] && r.g.coordinates.some(p => inPoly(p, ll)); };
  function startMoves(before, after) {
    const A = byPolity(before), B = byPolity(after), now = performance.now();
    // (a state under about 8 pixels across changes at once, and so does one due to change again too soon to see it move)
    const small = 64 / (api.main.pxPerDeg() / RAD / 6371) ** 2, brief = playing ? 140 : 0;
    // (how long a move has: until the state's next change, at this speed)
    const gapOf = is => (!playing ? 700 : is.length ? timeTo(Math.min(...is.map(r => r.t)) + 1) : 3000);
    const full = playing ? Math.max(900, 850 * hold(year)) : 900;
    const born = [], gone = [], changed = [];
    for (const [p, rs] of B) { const was = A.get(p); if (!was) born.push(p); else if (was.length !== rs.length || was.some((r, i) => r !== rs[i])) changed.push([p, was, rs]); }
    for (const p of A.keys()) if (!B.has(p)) gone.push(p);
    // a new state that carries on from one that ended (the Roman Republic, then the Empire: the data gives them one
    // colour) starts from its land, so the empire doesn't vanish and grow again
    const used = new Set();
    for (const p of born) {
      const rs = B.get(p), col = idx.polities[p].col, E = empireAt(p), pts = inside(rs.flatMap(r => r.g.coordinates));
      const from = gone.find(q => (idx.polities[q].col === col || (E && E.pol.includes(q)) || (focus && focus.cols && focus.cols.get(q) === focus.cols.get(p))) && pts.filter(ll => A.get(q).some(r => holds(r, ll))).length >= pts.length * 0.3);
      if (from !== undefined) used.add(from);
      changed.push([p, from === undefined ? [] : A.get(from), rs]);
    }
    for (const p of gone) if (!used.has(p)) changed.push([p, A.get(p), []]);
    for (const [p, was, is] of changed) {
      const a = Math.max(...was.map(r => r.a), ...is.map(r => r.a)), gap = gapOf(is);
      if (a < small || gap < brief) { moves.delete(p); continue; }
      const k0 = new Set(was.flatMap(r => r.keys)), k1 = new Set(is.flatMap(r => r.keys));
      const F = piece(was, k1, false), T = piece(is, k0, false), keep = piece(is, k0, true);
      if (!F && !T) { moves.delete(p); continue; }
      const f = F ? F.g.coordinates : [], t = T ? T.g.coordinates : [];
      // the land it loses: under a neighbour now (drawn beneath, until the neighbour covers it), or nobody's (it draws back)
      const lost = inside(f).filter(ll => !t.some(q => inPoly(q, ll)));
      const under = lost.length > 0 && lost.filter(ll => after.some(r => r.p !== p && holds(r, ll))).length * 2 >= lost.length;
      moves.set(p, { a: Math.max(...(is.length ? is : was).map(r => r.a)), keep, F, T, gain: spread(f, t), loss: lost.length && !under ? spread(t, f) : null, under: under ? F : null,
        t0: now, ms: Math.max(120, Math.min(full, gap)) });
    }
  }

  // ---------- drawing (main.overlay): the states, clipped to the map's own land, with names on the big ones ----------
  // The states are drawn solid on a canvas of their own, laid over the map see-through: a moving front then covers what it
  // passes over, instead of mixing with it. A shape's path is kept: on the flat map for as long as the map's size stays
  // (drawn through the zoom), on the globe until the view moves.
  // The layer is then cut to the land exactly as the map drew it (main.landNow: whichever coast this zoom has, less the
  // lakes), kept as a picture of its own (`mask`) for as long as the view stays.
  let marked = false; // (the tapped state is outlined: for the tests)
  let layer = null, layerKey = "", mask = null, maskKey = "", pick = {};
  // the map's land as last drawn, on a canvas scaled by q and shifted: every copy of the world on screen (near the date line
  // the flat map shows two)
  function paintLand(c, q, sx = 0, sy = 0) {
    const main = api.main, t = main.t;
    for (const [dx, L] of main.landNow.copies) {
      c.save(); c.setTransform(q, 0, 0, q, q * sx, q * sy); if (main.mode === "flat") c.transform(t.k, 0, 0, t.k, t.x + dx, t.y);
      c.fill(L.land); if (L.lakes) { c.globalCompositeOperation = "destination-out"; c.fill(L.lakes); }
      c.restore();
    }
  }
  // is there land as drawn within a finger's reach (px) of a point on screen? (The shapes run on out to sea: a tap there is
  // a tap on the sea.)
  let near = null;
  function onLand(x, y, reach = 7) {
    if (!api.main.landNow) return false;
    const w = 4 * reach;
    if (!near) { near = document.createElement("canvas"); near.width = near.height = w; }
    const c = near.getContext("2d", { willReadFrequently: true }); c.clearRect(0, 0, w, w);
    paintLand(c, 2, reach - x, reach - y);
    const d = c.getImageData(0, 0, w, w).data;
    for (let i = 3; i < d.length; i += 4) if (d[i] > 127) return true;
    return false;
  }
  // Paths are kept by polygon, so a state that changed only makes the polygons that are new. Flat map: joined from the
  // border arcs, each projected once (straight between points, as the points are close); globe: js/mapview.js's globePath.
  // (globePath keeps what it worked out about a shape on the shape itself, so each polygon's is kept: made anew at every
  // frame, that was a good part of the time a moving globe took; 2026-12-25)
  let polyPaths = new Map(), polyView = null, arcXY = [], polyShapes = new Map();
  function pathOf(row, view, main) {
    if (row.pv === view) return row.path;
    const flat = main.mode === "flat";
    if (polyView !== view || polyPaths.size > 8000) { polyPaths = new Map(); if (flat && polyView !== view) arcXY = []; polyView = view; }
    const xy = i => { let a = arcXY[i]; if (!a) { a = arcXY[i] = new Float32Array(row.arcs[i].length * 2); row.arcs[i].forEach((ll, k) => { const p = main.flat(ll); a[2 * k] = p[0]; a[2 * k + 1] = p[1]; }); } return a; };
    const make = (poly, n) => {
      if (!flat) {
        const key = row.keys[n]; let g = polyShapes.get(key);
        if (!g) { if (polyShapes.size > 6000) polyShapes = new Map(); polyShapes.set(key, (g = { type: "Polygon", coordinates: row.g.coordinates[n] })); }
        return main.globePath(g, "tier");
      }
      const p = new Path2D();
      for (const ring of poly) {
        let i = 0, begun = false;
        for (const d of ring) {
          i += d; const back = i < 0, a = xy(back ? ~i : i), m = a.length / 2;
          for (let k = 0; k < m - 1; k++) { const j = 2 * (back ? m - 1 - k : k); if (begun) p.lineTo(a[j], a[j + 1]); else { p.moveTo(a[j], a[j + 1]); begun = true; } }
        }
        p.closePath();
      }
      return p;
    };
    const all = row.q.length === 1 ? null : new Path2D(); let one = null;
    row.q.forEach((poly, n) => { const key = row.keys[n]; let p = polyPaths.get(key); if (!p) polyPaths.set(key, (p = make(poly, n))); if (all) all.addPath(p); else one = p; });
    row.pv = view; return (row.path = all || one);
  }
  let taleP = new Map(), taleView = null, taleLayer = null, taleKey = "", named = null; // (a story's shapes as paths, for this view, and its land as drawn)
  function talePath(g, view, main) {
    if (taleView !== view) { taleP = new Map(); taleView = view; }
    let p = taleP.get(g); if (!p) taleP.set(g, (p = main.mode === "flat" ? new Path2D(d3.geoPath(main.flat)(g) || "") : main.globePath(g, "tier")));
    return p;
  }
  function draw(ctx, pt, proj) {
    if (!rows.length && !moves.size && !story) return;
    const main = api.main, dark = !!(GG.isDark && GG.isDark()), flat = main.mode === "flat", t = main.t, now = performance.now();
    const view = flat ? main.flat : `${t.x},${t.y},${t.k},${main.w},${main.h}`, k = flat ? t.k : 1; // (k: the paths' own scale)
    const tr = ctx.getTransform(), dx = tr.e / tr.a; // (this copy of the wrapping flat map: how far along; none of it on screen, nothing to draw)
    if (flat && (t.x + dx > main.w || t.x + dx + main.BW * t.k < 0)) return;
    const path = d3.geoPath(proj, ctx), P = row => pathOf(row, view, main);
    const L = main.landNow && main.landNow.copies.get(flat ? main.copies().find(q => Math.abs(q - dx) < 0.5) : 0);
    if (!L) return;
    const place = c => { if (flat) c.transform(t.k, 0, 0, t.k, t.x, t.y); };
    const edge = dark ? "#0b1417" : "#ffffff", muted = !!story && story.muted;
    const colOf = p => (muted ? (dark ? "#3c4744" : "#dcd8cc") : (game && game.fill && game.fill(p)) || (focus && focus.cols && focus.cols.get(p)) || idx.polities[p].col);
    const px = (rad, lat) => rad * main.pxPerDeg() / RAD / k * (flat ? 1 / Math.cos(Math.min(70, lat) * RAD) : 1);
    const spot = ll => (flat ? main.flat(ll) : main.visible(ll) ? proj(ll) : null);
    // the part of `to` reached so far (e: 0-1) from `from`, with a thin edge along its front
    const front = (c, to, from, s, e, col) => {
      const w = px(s.w, s.lat) * e, target = P(to);
      const far = Math.max(px(s.w, s.lat), ...s.seeds.map(q => px(q.r, q.lat))) * k;
      c.fillStyle = col;
      if (far < 2.5) { if (e > 0.5 || (from && !s.seeds.length)) c.fill(target); return; } // (too small to see it move)
      c.save(); c.clip(target);
      const at = s.seeds.map(q => ({ p: spot(q.c), r: px(q.r, q.lat) * e })).filter(q => q.p);
      const discs = more => { c.beginPath(); at.forEach(q => { c.moveTo(q.p[0] + q.r + more, q.p[1]); c.arc(q.p[0], q.p[1], q.r + more, 0, 2 * Math.PI); }); c.fill(); };
      c.strokeStyle = edge; c.fillStyle = edge; c.lineWidth = 2 * w + 1.6 / k;
      if (from) c.stroke(P(from));
      if (at.length) discs(0.8 / k);
      c.strokeStyle = col; c.fillStyle = col; c.lineWidth = 2 * w;
      if (from) { c.fill(P(from)); if (w > 0) c.stroke(P(from)); }
      if (at.length) discs(0);
      c.restore();
    };
    const outline = (c, g, a = 1) => { c.globalAlpha = a; c.strokeStyle = edge; c.lineWidth = 0.7 / k; c.stroke(P(g)); c.globalAlpha = 1; };
    const state = (c, p, rs) => {
      const m = moves.get(p), col = colOf(p);
      c.fillStyle = col;
      if (!m) { rs.forEach(r => { c.fill(P(r)); outline(c, r); }); return; }
      const e = ease(m, now);
      if (m.keep) { c.fill(P(m.keep)); outline(c, m.keep); }
      if (m.loss) front(c, m.F, m.T, m.loss, 1 - e, col);
      if (m.T) { front(c, m.T, m.F, m.gain, e, col); outline(c, m.T, e * e); }
    };
    const W = main.canvas.width, H = main.canvas.height, at = [W, H, t.x, t.y, t.k, main.mode, main.landNow.key].join(), key = [at, tr.e, dark, drawn, year].join();
    if (!layer) { layer = document.createElement("canvas"); mask = document.createElement("canvas"); maskKey = ""; }
    // a canvas the map's size, cleared, drawn on in the map's own units
    const fresh = (cv, fn) => { if (cv.width !== W || cv.height !== H) { cv.width = W; cv.height = H; }
      const c = cv.getContext("2d"); c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, W, H); c.save(); c.setTransform(tr); place(c); c.lineJoin = "round"; fn(c); c.restore(); };
    if (at !== maskKey) { maskKey = at; fresh(mask, c => paintLand(c, main.dpr)); }
    const cut = c => { c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.globalCompositeOperation = "destination-in"; c.drawImage(mask, 0, 0); c.restore(); };
    if (game || key !== layerKey) { // (a still map keeps its picture; a game's colours change at any time)
      layerKey = key;
      const now2 = byPolity(rows);
      fresh(layer, c => {
      // beneath: land passing to a neighbour, fading at the last
      for (const [p, m] of moves) if (m.under) { c.globalAlpha = Math.min(1, (1 - ease(m, now)) * 3); c.fillStyle = colOf(p); c.fill(P(m.under)); c.globalAlpha = 1; }
      const list = [...now2].map(([p, rs]) => [p, rs, rs[0].a]);
      for (const [p, m] of moves) if (!now2.has(p)) list.push([p, [], m.a]);
      list.sort((a, b) => b[2] - a[2]).forEach(([p, rs]) => state(c, p, rs));
      cut(c);
      });
    }
    // (not while time runs: it went with every move of the borders and came back after it, a flash of bold outline (the user,
    // 2026-12-23); nor with one empire alone, where it's plain which it is)
    const chosen = sel && !game && !playing && !(focus && focus.parts.length === 1) && !moves.has(sel.p) ? rows.filter(r => r.p === sel.p) : [];
    marked = chosen.length > 0;
    // the chosen state: solid, under the rest, and outlined on top: its borders, and the coast as far as it holds it
    // (the shapes run on out to sea, so the coast isn't in their own outline)
    if (chosen.length && pick.key !== key + sel.p + colOf(sel.p)) {
      pick.key = key + sel.p + colOf(sel.p);
      if (!pick.fill) { pick.fill = document.createElement("canvas"); pick.line = document.createElement("canvas"); }
      fresh(pick.fill, c => { c.fillStyle = colOf(sel.p); chosen.forEach(r => c.fill(P(r))); cut(c); });
      fresh(pick.line, c => { c.lineWidth = 2.4 / k; c.strokeStyle = dark ? "#e4ecee" : "#17262b"; chosen.forEach(r => c.stroke(P(r))); cut(c);
        const all = new Path2D(); chosen.forEach(r => all.addPath(P(r))); c.clip(all); c.lineWidth = 1.2 / k; c.stroke(L.coast); });
    }
    const lay = (cv, a) => { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = a; ctx.drawImage(cv, 0, 0); ctx.restore(); };
    if (chosen.length) lay(pick.fill, 1);
    lay(layer, game && game.fill ? 0.92 : muted ? (dark ? 0.5 : 0.6) : dark ? 0.72 : 0.84);
    if (chosen.length) lay(pick.line, 1);
    if (story) {
      const sk = [at, tr.e, dark, story.key()].join();
      if (!taleLayer) taleLayer = document.createElement("canvas");
      if (sk !== taleKey) { taleKey = sk; fresh(taleLayer, c => { story.paint(c, g => talePath(g, view, main), k, dark); cut(c); }); }
      lay(taleLayer, 1);
      named = c => story && story.draw(c, pt, proj, path, dark);
      if (!main.bare) named(ctx);
    }
    if (ghost && api.geo().borders110) { // today's borders, faint, on top
      ctx.beginPath(); path(api.geo().borders110); ctx.globalAlpha = 0.6; ctx.lineWidth = 0.8; ctx.setLineDash([3, 3]);
      ctx.strokeStyle = dark ? "#e4ecee" : "#17262b"; ctx.stroke(); ctx.setLineDash([]); ctx.globalAlpha = 1;
    }
    // names (not in a game that asks for them, nor behind a story, which has its own): see "names" below
    if (!(game && !game.names) && !story) drawNames(ctx, pt, main, dark, flat, now);
    if (mark && !game && !story) drawMark(ctx, pt, main, dark);
    if (game && game.draw) game.draw(ctx, pt, main, dark, path); // (a game's pins, or a country of today)
  }
  // how far a move has got, 0-1 (short ones evenly, so one runs into the next)
  const ease = (m, now) => { const x = Math.max(0, Math.min(1, (now - m.t0) / m.ms)); return m.ms < 600 ? x : d3.easeCubicInOut(x); };

  // ---------- names: each stays put for as long as it can ----------
  // They used to sit at the exact middle of a state's land, so every change of a border moved them. Now a state's name has a
  // spot well inside its largest piece of land and keeps it until the state loses that spot, or the spot becomes a mere
  // corner of a state grown much larger. The colonial powers and a few others are named on their homeland; land on another
  // continent far from there has the name again, on the main land there (the user, 2026-12-24: the British Empire on
  // Britain, then in Asia, Africa...). A short way to a new spot is a slow glide, a long one a fade out and in. Two names
  // never lie across each other: the larger state's shows, with the one already there favoured.
  const HOMES = [[/^British|England|United Kingdom|Great Britain/, [-1.8, 52.8]], [/French|France/, [2.5, 46.8]], [/Spanish|Spain|Castile/, [-3.8, 40]],
    [/Portug|Estado Novo/, [-8, 39.8]], [/Dutch|Netherlands|Batavian/, [5.6, 52.2]], [/Denmark/, [9.3, 56]], [/^German Empire|Nazi Germany/, [10.5, 51]],
    [/Kingdom of Italy|Italian/, [12.7, 42.8]], [/Japan/, [138, 36]], [/^(Western )?Roman /, [12.7, 42.6]], [/Eastern Roman|Byzantine|Ottoman/, [32, 39.5]],
    [/^Russian|Soviet/, [40, 56]], [/United States of America/, [-98, 39.5]]];
  const FAR = 25 * RAD, GLIDE = 12 * RAD, FADE = 350; // (another continent's name is this far from home; the longest glide; ms)
  // which continent a point is on, roughly: enough to sort an empire's lands
  const continent = ([x, y]) => (x < -30 ? (y > (x < -77 ? 8 : 12) ? "NA" : "SA") : (x > 112 && y < -10) || (x > 131 && y < 0) || (x > 150 && y < 25) ? "OC"
    : y < 36 && x < (y > 28 ? 33 : y > 12 ? 43 : 52) ? "AF" : y > (x > 27 ? 41 : 35) && x < 50 ? "EU" : "AS");
  // how much room a name has at a point of a polygon: how far the border is (degrees), sideways counting half, as names are wide
  const roomAt = (o, [x, y]) => { let d = 1e9; for (const [px, py] of o.edge) { const q = ((px - x) * o.cos / 2) ** 2 + (py - y) ** 2; if (q < d) d = q; } return Math.sqrt(d); };
  let lands = new Map(); // a polygon, by its arcs -> { poly, box, area (km2), cont, edge, cos, spots }
  function landOf(row, n) {
    const key = row.keys[n]; let o = lands.get(key); if (o) return o;
    if (lands.size > 4000) lands = new Map();
    const poly = row.g.coordinates[n], ring = poly[0], box = boxOf(ring), mid = [(box[0] + box[2]) / 2, (box[1] + box[3]) / 2];
    let s = 0, cx = 0, cy = 0;
    for (let i = 1; i < ring.length; i++) { const [x0, y0] = ring[i - 1], [x1, y1] = ring[i], q = (x0 - mid[0]) * (y1 - mid[1]) - (x1 - mid[0]) * (y0 - mid[1]); s += q; cx += q * (x0 + x1 - 2 * mid[0]); cy += q * (y0 + y1 - 2 * mid[1]); }
    const cos = Math.cos(mid[1] * RAD), c = s ? [mid[0] + cx / s / 3, mid[1] + cy / s / 3] : mid;
    o = { poly, box, area: Math.abs(s) / 2 * cos * 12364, cont: continent(c), c, cos, edge: poly.flatMap((g, i) => (i && g.length < 12 ? [] : sample(g, i ? 40 : 300))) };
    lands.set(key, o); return o;
  }
  // the spots of a polygon a name could have, each with how good it is: its room, less a little for being off the middle
  function spotsOf(o) {
    if (o.spots) return o.spots;
    const [w, s, e, n] = o.box, out = [], size = Math.hypot((e - w) * o.cos, n - s) || 1;
    const add = ll => { if (inPoly(o.poly, ll)) { const room = roomAt(o, ll); out.push({ ll, room, v: room * (1 - 0.6 * Math.hypot((ll[0] - o.c[0]) * o.cos, ll[1] - o.c[1]) / size) }); } };
    for (let i = 0; i < 14; i++) for (let j = 0; j < 12; j++) add([w + (e - w) * (i + 0.5) / 14, s + (n - s) * (j + 0.5) / 12]);
    add(o.c); if (!out.length) out.push({ ll: o.c, room: 0, v: 0 });
    return (o.spots = out.sort((a, b) => b.v - a.v));
  }
  const within = (o, ll) => inBox(o.box, ll) && inPoly(o.poly, ll);
  const names = new Map(); // "polity:continent" -> { p, text, ll (its spot), from, t0 (a glide), next (its spot after a fade), a (0-1), on, gone, area, at }
  let placed = null, placedAt = 0, namesBusy = 0;
  const landAt = (rec, now) => { // where it is now
    const x = (now - rec.t0) / 900; if (!rec.from || x >= 1) { rec.from = null; return rec.ll; }
    const e = d3.easeCubicInOut(Math.max(0, x)); return [rec.from[0] + (rec.ll[0] - rec.from[0]) * e, rec.from[1] + (rec.ll[1] - rec.from[1]) * e]; };
  function moveName(rec, ll, now) {
    const at = rec.next ? rec.ll : landAt(rec, now); rec.next = null;
    if (still.matches || !rec.a) { rec.ll = ll; rec.from = null; } else if (d3.geoDistance(at, ll) < GLIDE) { rec.from = at; rec.ll = ll; rec.t0 = now; } else { rec.ll = at; rec.from = null; rec.next = ll; }
  }
  // the names' spots, for the states on the map now
  function placeNames(scale, now) {
    const by = byPolity(rows), kept = new Set(), min = 600 / scale; // (smaller than any name needs)
    for (const [p, rs] of by) {
      const total = rs.reduce((q, r) => q + r.a, 0); if (total < min) continue;
      const text = strip(idx.polities[p].n), all = rs.flatMap(r => r.q.map((_, n) => landOf(r, n))), parts = new Map();
      for (const o of all) { const q = parts.get(o.cont); if (q) { q.area += o.area; if (o.area > q.main.area) q.main = o; q.list.push(o); } else parts.set(o.cont, { cont: o.cont, area: o.area, main: o, list: [o] }); }
      const h = HOMES.find(([re]) => re.test(text)), home = h && all.find(o => within(o, h[1])), first = home ? home.cont : [...parts.values()].sort((a, b) => b.area - a.area)[0].cont;
      const over = rows.filter(r => r.p !== p && r.a < total); // (drawn on top: a name of a group of states isn't put on one of its members)
      const free = ll => !over.some(r => holds(r, ll));
      let homeAt = null;
      for (const q of [...parts.values()].sort((a, b) => (b.cont === first) - (a.cont === first))) {
        const isHome = q.cont === first; if (!isHome && q.area < min) continue;
        const key = p + ":" + q.cont; let rec = names.get(key), ll = null;
        if (isHome && home) ll = h[1];
        else {
          const now1 = rec && (rec.next || rec.ll), here = now1 && q.list.find(o => within(o, now1)), spots = spotsOf(q.main);
          const top = spots[0].v, open = spots.filter(s => s.v >= 0.5 * top && free(s.ll));
          if (here && roomAt(here, now1) >= 0.3 * top && (free(now1) || (isHome && !open.length))) ll = now1;
          else if (open.length) { // the best, or if it has to move, the nearest good one
            const best = open[0].v, good = rec ? open.filter(s => s.v >= 0.75 * best) : open;
            ll = rec ? good.reduce((a, b) => (d3.geoDistance(b.ll, now1) < d3.geoDistance(a.ll, now1) ? b : a)).ll : open[0].ll;
          } else if (isHome) ll = spots[0].ll; else continue; // (its members there have their own names)
        }
        if (isHome) homeAt = ll; else if (d3.geoDistance(homeAt, ll) < FAR) continue;
        if (!rec) {
          // a state that carries on from one that ended (the Roman Republic, then the Empire) takes over its name's spot
          const col = idx.polities[p].col, E = empireAt(p);
          const old = [...names].find(([, o]) => !by.has(o.p) && !o.gone && (idx.polities[o.p].col === col || o.text === text || (E && E.pol.includes(o.p))) && q.list.some(l => within(l, o.ll)));
          if (old) { names.delete(old[0]); rec = old[1]; rec.p = p; rec.text = text; if (!(isHome && home) && free(rec.ll)) ll = rec.next || rec.ll; } else rec = { ll, from: null, next: null, t0: 0, a: 0, on: false, at: now };
          rec.text = text; rec.p = p; names.set(key, rec);
        }
        const aim = rec.next || rec.ll; if (aim[0] !== ll[0] || aim[1] !== ll[1]) moveName(rec, ll, now);
        rec.gone = false; rec.cont = q.cont; rec.area = isHome ? total : q.area; kept.add(key);
      }
    }
    for (const [key, rec] of names) if (!kept.has(key)) { if (rec.a > 0) rec.gone = true; else names.delete(key); }
  }
  function drawNames(ctx, pt, main, dark, flat, now) {
    const scale = (main.pxPerDeg() / RAD / 6371) ** 2; // (px2 to a km2)
    if (placed !== rows || Math.abs(scale / placedAt - 1) > 0.1) { placed = rows; placedAt = scale; placeNames(scale, now); }
    ctx.save();
    ctx.font = "600 11px Barlow, system-ui, sans-serif"; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.lineJoin = "round"; ctx.lineWidth = 3;
    const list = [];
    for (const [key, rec] of names) {
      const ll = landAt(rec, now), xy = pt(ll); if (!xy) { if (rec.gone) names.delete(key); continue; }
      // (its size on screen, from its area: near enough, and much quicker than measuring its outline; one that shows stays until well under it)
      const a = rec.area * scale * (flat ? 1 / Math.cos(Math.min(75, Math.abs(ll[1])) * RAD) : Math.cos(d3.geoDistance(ll, main.centre()))) * (rec.on ? 1.5 : 1), m = moves.get(rec.p);
      const w = ctx.measureText(rec.text).width, want = !rec.gone && a >= 1800 && w <= Math.sqrt(a) * 1.6 && !(m && !m.F && !rec.on && ease(m, now) < 0.6); // (a new state: named once it's there)
      list.push({ key, rec, xy, w, want, v: rec.area * (rec.on ? 4 : 1) });
    }
    list.sort((p, q) => q.v - p.v);
    const taken = []; let busy = false;
    for (const { key, rec, xy, w, want } of list) {
      const pad = rec.on ? 0 : 4;
      const on = want && !taken.some(q => (Math.abs(q.xy[0] - xy[0]) < (q.w + w) / 2 + pad && Math.abs(q.xy[1] - xy[1]) < 12 + pad) || (q.rec.text === rec.text && q.rec.cont === rec.cont));
      if (on) taken.push({ xy, w, rec });
      rec.on = on;
      const goal = on && !rec.next ? 1 : 0, dt = Math.min(50, now - rec.at); rec.at = now;
      rec.a = still.matches ? goal : goal > rec.a ? Math.min(1, rec.a + dt / FADE) : Math.max(goal, rec.a - dt / FADE);
      if (!rec.a && rec.next) { rec.ll = rec.next; rec.next = null; busy = true; }
      if (rec.a !== goal || rec.from) busy = true;
      if (!rec.a) { if (rec.gone) names.delete(key); continue; }
      ctx.globalAlpha = rec.a;
      ctx.strokeStyle = dark ? "rgba(11,20,23,0.85)" : "rgba(255,255,255,0.85)"; ctx.strokeText(rec.text, xy[0], xy[1]);
      ctx.fillStyle = dark ? "#e4ecee" : "#17262b"; ctx.fillText(rec.text, xy[0], xy[1]);
    }
    ctx.restore();
    if (busy) { namesBusy = now + 100; run(); }
  }

  // ---------- tapping: the smallest state under the finger ----------
  function rowsAt(ll) {
    const [x, y] = ll;
    const hits = rows.filter(r => { const b = r.b; const inLon = b[0][0] <= b[1][0] ? x >= b[0][0] && x <= b[1][0] : x >= b[0][0] || x <= b[1][0];
      return inLon && y >= b[0][1] && y <= b[1][1] && d3.geoContains(r.g, ll); });
    return hits.sort((a, b) => a.a - b.a);
  }
  const rowAt = ll => rowsAt(ll)[0] || null;
  const setHTML = (el, h) => { if (el.dataset.tm !== h || !el.childElementCount) { el.innerHTML = h; el.dataset.tm = h; } };
  // a state's card. fresh: the year moved on, so only the facts change; a card that was closed stays closed, and a folded one folded
  function showCard(r, fresh) {
    if (fresh && $("learnCard").hidden) return;
    war = null; $("lcFollow").classList.remove("warbtns");
    const P = idx.polities[r.p], esc = api.esc;
    $("lcFlag").hidden = true;
    $("lcName").textContent = strip(P.n);
    $("lcSub").textContent = `${fmtYear(P.from)} – ${P.to >= 2024 ? "today" : fmtYear(P.to)}`;
    const E = empireAt(r.p), big = (E && E.big && E.big[r.p]) || [P.peak, P.peakYear];
    const rows2 = [
      [`Area in ${fmtYear(year)}`, areaText(r.a)],
      ["At its largest", `${areaText(big[0])} (${fmtYear(big[1])})`],
      ["Part of", P.rel ? strip(P.rel) : ""],
    ].filter(x => x[1]);
    if (E) { // a featured empire: its own facts
      const cap = (E.caps || []).filter(([y]) => y <= year).pop();
      rows2.splice(0, 0, ["Capital", cap ? cap[1] : ""]);
      rows2.push(["Government", E.gov], ["Languages", E.lang], ["Religion", E.rel]);
      // (the name set apart, \u2068...\u2069: in Arabic script it turned the years after it round, "1922 – 1299")
      $("lcSub").textContent = [E.own !== E.n ? `\u2068${E.own}\u2069` : "", `${fmtYear(E.years[0])} – ${fmtYear(E.years[1])}`].filter(Boolean).join(" · ");
    }
    $("lcMain").innerHTML = rows2.filter(x => x[1]).map(([k, v]) => `<dt>${esc(k)}</dt><dd>${esc(v)}</dd>`).join("");
    const more = (E ? `<dl class="lcfacts"><dt>How it rose</dt><dd>${esc(E.rose)}</dd><dt>How it fell</dt><dd>${esc(E.fell)}</dd>` +
      (E.after && E.after.length ? `<dt>After it</dt><dd>${esc(E.after.join(", "))}</dd>` : "") + "</dl>" +
      (P.wp ? `<p class="dspnote">Wikipedia: ${esc(P.wp.replace(/_/g, " "))}</p>` : "") : ""); // (no More facts for the others: there was only an article's name)
    if (!fresh) delete $("lcMore").dataset.tm;
    setHTML($("lcMore"), more);
    $("lcMoreBtn").hidden = !more;
    // "Play its story" and "Follow the Roman Empire": rebuilt only when the choices change, so a tap isn't lost while time runs
    const opts = story ? [] : followable(r.p), tale = !story && E && stories.get(E.id), sig = (tale ? `▶${tale.id}|` : "") + opts.map(o => o.name).join("|"), box = $("lcFollow");
    if (box.dataset.sig !== sig) {
      box.dataset.sig = sig; box.textContent = "";
      if (tale) { const b = document.createElement("button"); b.type = "button"; b.className = "chip on stplaybtn"; b.textContent = "▶ Play its story"; b.onclick = () => GG.Timelines.story.start(tale.id); box.appendChild(b); }
      opts.forEach(o => { const b = document.createElement("button"); b.type = "button"; b.className = "chip on"; b.textContent = `Follow ${o.name}`; b.onclick = () => follow([o]); box.appendChild(b); });
    }
    if (!fresh) api.cardShown(!!more);
  }

  // the featured empire a state is part of this year: of two, the one whose years these are, and then the one it's more of
  // (the Golden Horde's own card, not the Mongol Empire's); out of both's years, the first
  function empireAt(p) {
    const L = empiresOf.get(p); if (!L) return undefined;
    const now = L.filter(e => year >= e.years[0] && year <= e.years[1]);
    return now.length ? now.reduce((a, b) => (b.pol.length < a.pol.length ? b : a)) : L[0];
  }

  // ---------- following one empire ----------
  const withParts = p => [p, ...idx.polities.flatMap((q, i) => (i !== p && q.rel === idx.polities[p].n ? [i] : []))];
  // what a tapped state can be followed as: the featured empire it belongs to, the state itself, or the group it's part of
  function followable(p) {
    const P = idx.polities[p], E = empireAt(p), out = [];
    if (E) out.push({ name: E.n, pols: E.pol });
    if (!E || (E.pol.length > 1 && !(strip(P.n) === E.n))) out.push({ name: strip(P.n), pols: withParts(p) });
    if (!E && P.rel) { const i = idx.polities.findIndex(q => q.n === P.rel); if (i >= 0 && strip(P.rel) !== strip(P.n)) out.push({ name: strip(P.rel), pols: withParts(i) }); }
    return out.filter(o => !(focus && focus.name === o.name));
  }
  // several at once each get a colour of their own (none the green of the land), and a key in the bar
  const MIX = ["#c9463d", "#2f74c0", "#e3a21a", "#7d4fb0", "#12938a", "#d9639c", "#8d5a2b", "#5d6f7c"];
  async function follow(chosen) {
    const many = chosen.length > 1, parts = chosen.map((q, i) => ({ name: q.name, pols: q.pols, col: MIX[i % MIX.length] }));
    const pols = new Set(parts.flatMap(q => q.pols)), ps = [...pols].map(p => idx.polities[p]);
    play(false); closeList(); sel = null; api.hideCard(); moves.clear(); kept.clear();
    const f = focus = { name: many ? `${parts.length} empires` : parts[0].name, parts, pols, cols: null, from: d3.min(ps, p => p.from), to: d3.max(ps, p => p.to), changes: null, empty: null, ended: false };
    if (many) { // (a state in two of them, like the Raj in the British Empire, goes with the smaller)
      f.cols = new Map();
      [...parts].sort((a, b) => b.pols.length - a.pols.length).forEach(q => q.pols.forEach(p => f.cols.set(p, q.col)));
    }
    showKey();
    $("tmBar").classList.add("following"); rows = []; year = f.from;
    try {
      // the view: their land, each when it was largest
      const land = (await Promise.all(parts.map(async q => {
        const top = q.pols.map(p => idx.polities[p]).reduce((a, b) => (b.peak > a.peak ? b : a)), all = await loadEra(eraFor(top.peakYear));
        return all.filter(r => q.pols.includes(r.p) && r.f <= top.peakYear && r.t >= top.peakYear);
      }))).flat();
      if (focus !== f || !api) return;
      if (land.length) {
        const g = { type: "MultiPolygon", coordinates: land.flatMap(r => r.g.coordinates) }, [[w, s], [e0, n]] = d3.geoBounds(g), e = e0 < w ? e0 + 360 : e0, c = d3.geoCentroid(g);
        if (api.main.mode === "flat") { if (e - w > 150) api.main.world(); else api.main.fitBox([[w - (e - w) * 0.08 - 1, s - (n - s) * 0.2 - 1], [e + (e - w) * 0.08 + 1, n + (n - s) * 0.08 + 1]]); }
        else api.main.lookAt(c[0], c[1], Math.min(150, Math.max(12, (n - s) * 1.3, (e - w) * Math.cos(c[1] * RAD) * 1.2)));
      }
      await setYear(f.from, false, true);
    } catch (err) {
      if (focus === f && api) { api.toast("These years didn't load: check the connection.", 2600); unfollow(); }
      return;
    }
    await new Promise(r => setTimeout(r, 700)); // (the view gets there first)
    if (focus !== f || !api || year !== f.from) return;
    play(true);
    // the years their shapes change, for ‹ ›, and the stretches with none of them on the map, for Play
    Promise.all(idx.eras.filter(x => x.to >= f.from && x.from <= f.to).map(loadEra)).then(list => {
      if (focus !== f) return;
      const own = list.flat().filter(r => f.pols.has(r.p)).sort((a, b) => a.f - b.f), c = new Set(), empty = [];
      let to = f.from;
      own.forEach(r => { c.add(r.f); if (r.t < f.to) c.add(r.t + 1); if (r.f > to + 2) empty.push([to + 2, r.f - 1]); to = Math.max(to, r.t); });
      c.add(lastYear());
      f.changes = [...c].sort((a, b) => a - b); f.empty = empty;
    }).catch(() => {});
  }
  // the key: each empire's colour, faint while it isn't on the map; a tap opens its card
  function showKey() {
    const box = $("tmKey"), many = !!focus && focus.parts.length > 1;
    box.textContent = ""; box.hidden = !many;
    if (many) focus.parts.forEach(q => {
      const b = document.createElement("button"); b.type = "button"; b.className = "tmkeyb off";
      b.innerHTML = `<i style="background:${q.col}"></i>${api.esc(q.name)}`;
      b.onclick = () => { const r = rows.find(r => q.pols.includes(r.p)); if (!r) return; sel = r; showCard(r); api.main.requestDraw(); };
      box.appendChild(b);
    });
  }
  function unfollow(show = true) {
    if (!focus) return;
    focus = null; sel = null; moves.clear(); kept.clear();
    $("tmBar").classList.remove("following");
    showKey(); focusTools();
    if (show && api) { api.hideCard(); return setYear(year); }
  }
  // the bar's buttons: Choose empires; following, change them or go back to them all; at the end, Replay too
  function focusTools() {
    $("tmFollow").textContent = focus ? "Change" : "Choose empires"; $("tmWars").hidden = $("tmNow").hidden = !!focus;
    $("tmAll").hidden = !focus; $("tmAll").textContent = focus && focus.ended ? "Show all empires" : "✕ All empires";
    $("tmReplay").hidden = !(focus && focus.ended);
    $("tmSpeed").hidden = $("tmGhost").hidden = !!(focus && focus.ended); // (room for the two on one row)
  }
  // ---------- choosing: all empires (from which year), one, or several ----------
  // #tmPanel is Learn › History in the menu (js/app.js, openLearn), and moves into #tmPicker on the map ("Choose
  // empires"). One: a tap follows it. Several: tick them, then Show.
  const MOST = MIX.length, WHICH = { all: "The whole map of that year. Press ▶ to watch it change.", one: "Tap one to follow it alone, from its birth to its end.",
    some: `Tick up to ${MOST}. Each gets its own colour.` };
  const YEARS = [[-3000, "The first states"], [-500, "Persia and Greece"], [117, "Rome at its largest"], [800, "Charlemagne"], [1279, "The Mongols"], [1530, "Incas and Ottomans"], [1700, "The age of sail"], [1914, "The First World War"]];
  const menu = GG.tmMenu; // the app's side: { esc, saved: { which, year }, save(that), start(choice) }
  const choice = { which: "all", year: 1914, picks: [] };
  let left = { which: "all", year: 1914, ...(menu.saved || {}) }; // (as the page was left: the panel on the map changes `choice`)
  function placePanel(onMap) { const box = $(onMap ? "tmPicker" : "pgLearn"); if ($("tmPanel").parentElement !== box) box.appendChild($("tmPanel")); }
  // begin: straight away on the map, or by opening the map from the menu
  function begin(c) {
    if (!api) { left = { which: choice.which, year: choice.year }; menu.save(left); menu.start(c); return; }
    closeList();
    if (c.parts) { follow(c.parts); return; }
    if (focus) unfollow(false);
    setYear(c.year);
  }
  function showChoice() {
    const { which, picks } = choice, box = $("tmChosen");
    $("tmWhich").querySelectorAll("button").forEach(b => { b.classList.toggle("on", b.dataset.v === which); b.setAttribute("aria-pressed", b.dataset.v === which); });
    $("tmWhichHint").textContent = WHICH[which];
    $("tmFrom").hidden = which !== "all"; $("tmFind").hidden = which === "all";
    $("tmYears").querySelectorAll("button").forEach(b => b.classList.toggle("on", +b.dataset.v === choice.year));
    box.hidden = which !== "some" || !picks.length; box.textContent = "";
    picks.forEach((o, i) => {
      const b = document.createElement("button"); b.type = "button"; b.className = "tmchip"; b.setAttribute("aria-label", `Remove ${o.name}`);
      b.innerHTML = `<i style="background:${MIX[i]}"></i>${menu.esc(o.name)}<span aria-hidden="true">✕</span>`;
      b.onclick = () => choose(o); box.appendChild(b);
    });
    const go = $("tmStart"); go.hidden = which === "one"; go.disabled = which === "some" && !picks.length;
    go.textContent = which === "some" ? (picks.length ? `Show ${picks.length === 1 ? "1 empire" : picks.length + " empires"}` : "Show them") : api ? `Show all empires in ${fmtYear(choice.year)}` : "Start";
  }
  function choose(o) {
    if (choice.which === "one") { begin({ parts: [o] }); return; }
    const i = choice.picks.findIndex(q => q.name === o.name);
    if (i >= 0) choice.picks.splice(i, 1);
    else if (choice.picks.length >= MOST) { $("tmWhichHint").textContent = `${MOST} is the most at once: take one off first.`; return; }
    else choice.picks.push(o);
    if ($("tmSearch").value) { $("tmSearch").value = ""; fillList(); $("tmList").scrollTop = 0; } // (ready to look for the next)
    showChoice(); markList();
  }
  const markList = () => $("tmList").querySelectorAll(".tmpick").forEach(b => { const on = choice.which === "some" && choice.picks.some(q => q.name === b.dataset.name);
    b.classList.toggle("on", on); if (choice.which === "some") b.setAttribute("aria-pressed", on); else b.removeAttribute("aria-pressed"); });
  // the list: the featured empires in date order, or every state whose name matches the search
  const plain = s => s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
  let nameList = null;
  function allNames() {
    if (nameList) return nameList;
    const featured = empires ? empires.filter(E => E.pol.length).map(E => ({ name: E.n, pols: E.pol, own: E.own, top: true, years: E.years })) : [];
    const has = new Set(featured.map(o => plain(o.name)));
    const parent = new Set(idx.polities.filter(P => P.n[0] === "(").map(P => strip(P.n)));
    const rest = idx.polities.map((P, p) => ({ name: strip(P.n), p, group: P.n[0] === "(" }))
      .filter(o => !has.has(plain(o.name)) && (o.group || !parent.has(o.name))).map(o => ({ name: o.name, pols: withParts(o.p) }));
    const list = [...featured, ...rest];
    list.forEach(o => { const ps = o.pols.map(p => idx.polities[p]); [o.from, o.to] = o.years || [d3.min(ps, p => p.from), d3.max(ps, p => p.to)]; o.key = plain(o.name + " " + (o.own || "")); });
    if (empires) nameList = list; // (the featured ones not in yet: made again next time)
    return list;
  }
  function fillList() {
    if (!idx) { $("tmList").textContent = ""; return; } // (its files aren't in yet)
    const q = plain($("tmSearch").value.trim()), all = allNames(), box = $("tmList");
    const start = o => (o.key.startsWith(q) ? 0 : o.key.includes(" " + q) ? 1 : 2);
    const hits = q ? all.filter(o => o.key.includes(q)).sort((a, b) => start(a) - start(b) || (b.top ? 1 : 0) - (a.top ? 1 : 0) || a.from - b.from)
      : all.filter(o => o.top).sort((a, b) => a.from - b.from);
    box.textContent = "";
    hits.slice(0, 80).forEach(o => {
      const b = document.createElement("button"); b.type = "button"; b.className = "tmpick"; b.dataset.name = o.name;
      b.innerHTML = `<b>${menu.esc(o.name)}</b><small>${fmtYear(o.from)} – ${o.to >= 2024 ? "today" : fmtYear(o.to)}</small>`;
      b.onclick = () => choose(o); box.appendChild(b);
    });
    markList();
    if (!hits.length || hits.length > 80) { const p = document.createElement("p"); p.className = "hint2"; p.textContent = hits.length ? `And ${hits.length - 80} more: keep typing.` : "No state or empire by that name."; box.appendChild(p); }
  }
  // on the map: over it, at the year it's on, and at the list
  function openList() {
    play(false); sel = null; api.hideCard(); placePanel(true);
    choice.year = Math.min(year, idx.end); if (choice.which === "all") choice.which = "one";
    if (focus && focus.parts.length > 1) { choice.which = "some"; choice.picks = focus.parts.map(q => ({ name: q.name, pols: q.pols })); }
    $("tmSearch").value = ""; $("tmFromYear").value = ""; $("tmPicker").hidden = false; $("tmPanel").hidden = false;
    showChoice(); fillList(); $("tmList").scrollTop = 0; api.main.requestDraw();
  }
  function closeList() { $("tmPicker").hidden = $("tmWarBox").hidden = $("tmNowBox").hidden = true; }

  // ---------- the wars that have a story (data/war-cards.json, tools/build_war_cards.py) ----------
  // "Wars" in the bar opens their list, those being fought in the slider's year first. A war's card has its sides, who won, what it cost and what
  // changed, "Play its story", and the map Before (the year before it began) and After (the year after it ended).
  let wars = null, war = null; // (war: the one whose card is open)
  const warTime = w => (w.from === w.to ? fmtYear(w.from) : `${fmtYear(w.from)} – ${fmtYear(w.to)}`);
  const count = n => (n >= 1e6 ? `${+(n / 1e6).toFixed(1)} million` : n.toLocaleString("en-GB"));
  const deaths = ([a, b]) => (a === b ? `about ${count(a)}` : `${b >= 1e6 && a >= 1e6 ? +(a / 1e6).toFixed(1) : count(a)} to ${count(b)}`);
  async function loadWars() {
    try { wars = wars || (await getJSON("data/war-cards.json")).wars; } catch (e) { if (api) api.toast("The wars didn't load: check the connection.", 2600); return false; }
    return !!api;
  }
  async function openWars() {
    play(false); sel = war = null; api.hideCard(); closeList(); api.main.requestDraw();
    if (!(await loadWars())) return;
    const box = $("tmWarList"), now = wars.filter(w => w.from <= year && year <= w.to), row = w => `<button type="button" class="tmpick" data-id="${w.id}"><b>${menu.esc(w.n)}</b><small>${warTime(w)}</small></button>`;
    box.innerHTML = (now.length ? `<p class="hint2">Being fought in ${fmtYear(year)}</p>${now.map(row).join("")}<p class="hint2">The others, oldest first</p>` : "") + wars.filter(w => !now.includes(w)).map(row).join("");
    $("tmWarBox").hidden = false; box.scrollTop = 0;
  }
  // a side in a few names; the whole of it, with the years of those that came late or left early, is under More facts
  const FEW = 5, side = s => s.slice(0, s.length > FEW + 1 ? FEW : s.length).map(q => q[0]).join(", ") + (s.length > FEW + 1 ? ` and ${s.length - FEW} more` : "");
  const wholeSide = s => (s.length > FEW + 1 || s.some(q => q[1]) ? s.map(q => q[0] + (q[1] ? ` (${q[1]})` : "")).join(", ") : "");
  function showWar(w) {
    const esc = api.esc, won = w.won === 0 || w.won === 1, box = $("lcFollow"), label = won ? (w.won ? ["Other side", "Winning side"] : ["Winning side", "Other side"]) : ["One side", "Other side"];
    closeList(); if (focus) unfollow(false);
    sel = null; war = w;
    $("lcFlag").hidden = true; $("lcName").textContent = w.n; $("lcSub").textContent = warTime(w);
    $("lcMain").innerHTML = [[label[0], side(w.sides[0])], [label[1], side(w.sides[1])],
      ["Who won", won ? "" : w.won === "draw" ? "Nobody: a draw" : "No clear winner"], ["Ended with", w.treaty || ""], ["Deaths", w.deaths ? deaths(w.deaths) + (w.unsure ? "; the sources disagree" : "") : ""]]
      .filter(x => x[1]).map(([k, v]) => `<dt>${esc(k)}</dt><dd>${esc(v)}</dd>`).join("");
    delete $("lcMore").dataset.tm;
    setHTML($("lcMore"), '<dl class="lcfacts">' + [["Why it started", w.why], ["What changed", w.changed], ["Key battles", (w.battles || []).join(", ")], [label[0] + ", in full", wholeSide(w.sides[0])], [label[1] + ", in full", wholeSide(w.sides[1])]].filter(x => x[1]).map(([k, v]) => `<dt>${k}</dt><dd>${esc(v)}</dd>`).join("") +
      '</dl><p class="dspnote">Deaths: soldiers and civilians together, as most histories give them. A story\'s front lines are approximate.</p>');
    box.dataset.sig = "war|" + w.id; box.textContent = ""; box.classList.add("warbtns"); // (at the top of the card, and there when it's folded: css)
    const chip = (text, cls, on) => { const b = document.createElement("button"); b.type = "button"; b.className = cls; b.textContent = text; b.onclick = on; box.appendChild(b); return b; };
    w.stories.forEach(([id, title]) => chip(w.stories.length > 1 ? `▶ ${title.split(",")[0]}` : "▶ Play its story", "chip on stplaybtn", () => GG.Timelines.story.start(id)));
    [["Before", w.from - 1], ["After", w.to + 1]].forEach(([t, y]) => { if (y >= idx.start && y <= idx.end) chip(`${t}: ${fmtYear(y)}`, "chip tmflip", () => { play(false); api.fold(true); lookWar(); setYear(y, false, true); }).dataset.y = y; }); // (the card folds: the map is what these are for)
    api.fold(false); $("lcMoreBtn").hidden = false; api.cardShown(true); lookWar();
    return setYear(year >= w.from - 1 && year <= w.to + 1 ? year : w.from, false, true);
  }
  // its story's first view, in the part of the map that the card leaves free (as js/timelines.js, viewOf)
  function lookWar() {
    const [, , , w, s, e, n] = war.v, m = api.main, mid = (s + n) / 2, cos = Math.cos(mid * RAD), f = m.mode === "flat" ? 1 / cos : 1;
    const foot = Math.max(60, m.canvas.getBoundingClientRect().bottom - $("learnCard").getBoundingClientRect().top + 6), H = Math.max(90, m.h - foot - 8);
    const ppd = Math.min(0.94 * m.w / ((e - w) * cos * f), 0.96 * H / ((n - s) * f));
    m.lookAt((w + e) / 2, Math.max(-85, mid - (foot - 8) / 2 / (ppd * f)), Math.min(m.w, m.h) * 0.9 / ppd);
  }
  // which of Before and After the slider is at
  const warYear = () => $("lcFollow").querySelectorAll(".tmflip").forEach(b => { const on = +b.dataset.y === year; b.classList.toggle("on", on); b.setAttribute("aria-pressed", on); });

  // ---------- a place named on the map (js/whatshappening.js) ----------
  function setMark(m) {
    mark = m && { ...m, year }; sel = war = null; play(false); api.hideCard();
    if (mark) { const v = api.main, bar = $("tmBar").offsetHeight, span = 50; // (in the middle of the map that the bar leaves free)
      v.lookAt(m.ll[0], Math.max(-80, m.ll[1] - bar / 2 / v.h * span * (v.h / Math.min(v.w, v.h))), span); }
    api.main.requestDraw();
  }
  function drawMark(ctx, pt, main, dark) {
    const p = pt(mark.ll); if (!p) return;
    const [x, y] = p, right = x < main.w / 2; ctx.save();
    ctx.beginPath(); ctx.arc(x, y, 6, 0, 2 * Math.PI); ctx.fillStyle = "#d3352b"; ctx.fill(); ctx.lineWidth = 2.2; ctx.strokeStyle = "#fff"; ctx.stroke();
    ctx.font = "700 14px Barlow, system-ui, sans-serif"; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.lineJoin = "round";
    const w = ctx.measureText(mark.text).width / 2, tx = Math.max(w + 8, Math.min(main.w - w - 8, x)), ty = y - 19;
    ctx.fillStyle = dark ? "rgba(11,20,23,.88)" : "rgba(255,255,255,.92)"; ctx.beginPath(); (ctx.roundRect || ctx.rect).call(ctx, tx - w - 6, ty - 11, 2 * w + 12, 21, 6); ctx.fill();
    ctx.fillStyle = dark ? "#e4ecee" : "#17262b"; ctx.fillText(mark.text, tx, ty + 0.5); ctx.restore();
  }

  // the states, the featured empires' facts, and how much changes each year (Play manages without the last two)
  async function loadIndex() {
    idx = idx || await getJSON("data/history/index.json");
    if (!empires) getJSON("data/empires.json").then(list => { empires = list; list.forEach(e => e.pol.forEach(p => { if (empiresOf.has(p)) empiresOf.get(p).push(e); else empiresOf.set(p, [e]); })); if (!$("tmPanel").hidden) fillList(); }).catch(() => {});
    if (!paceData) getJSON("data/history/pace.json").then(d => { paceData = d; kept.clear(); seen.key = ""; }).catch(() => {});
    if (!stories.size && GG.Timelines) GG.Timelines.index().then(list => list.forEach(s => { if (s.kind === "story") s.subjects.forEach(k => { if (!stories.has(k)) stories.set(k, s); }); }));
  }

  GG.TimeMachine = {
    active: () => !!api,
    // the page before the map, shown or put away
    page(on) {
      if (!on) { if (!api) $("tmPanel").hidden = true; return; }
      placePanel(false); Object.assign(choice, left); $("tmPanel").hidden = false; $("tmSearch").value = ""; $("tmFromYear").value = "";
      showChoice(); fillList();
      loadIndex().then(() => { if (!$("tmPanel").hidden) fillList(); }).catch(() => { $("tmWhichHint").textContent = "The time machine's map didn't load: connect to the internet and try again."; });
    },
    // choice: { year } for every state then, or { parts: [{ name, pols }] } to follow one or several from the start
    async enter(a, { year: startYear = 1914, parts } = {}) {
      api = a; sel = null;
      try { await loadIndex(); }
      catch (e) { api.toast("The time machine's map isn't ready yet", 3000); api = null; return false; }
      api.main.overlay = draw; api.main.wantLand = true;
      api.main.noMarkers = api.main.opts.noScaleBar = true; api.main.disputes = null; // (no small-country circles or disputed outlines: the states are the map; and its bar would cover all but the edge of a scale bar)
      $("tmBar").hidden = false; $("mapwrap").classList.add("tmmode");
      $("tmCredit").hidden = false; $("tmExit").hidden = false;
      if (parts) follow(parts); else await setYear(startYear);
      return true;
    },
    leave() {
      if (!api) return;
      if (story && GG.Timelines) GG.Timelines.story.stop(false); // (it ends with the time machine)
      story = null; taleP = new Map(); taleLayer = null; taleKey = "";
      play(false); closeList(); placePanel(false); $("tmPanel").hidden = true; unfollow(false); moves.clear(); rows = [];
      cancelAnimationFrame(clock); clock = 0;
      if (game && game.leave) game.leave();
      game = null;
      $("mapwrap").classList.remove("tmmode"); layer = mask = null; layerKey = maskKey = ""; pick = {};
      api.main.overlay = null; api.main.wantLand = false; api.main.landNow = null; api.main.noMarkers = api.main.opts.noScaleBar = false; api.main.requestDraw();
      GG.tmOn = false; mark = null;
      $("tmBar").hidden = true; $("tmCredit").hidden = true; $("tmExit").hidden = true;
      api = null; sel = war = null;
    },
    onPoint(view, x, y) {
      const ll = view.lonLatAt(x, y); if (!ll) return true;
      const land = onLand(x, y), hits = land ? rowsAt(ll) : [];
      if (game) { if (game.tap) game.tap(ll, hits); return true; }
      if (story && story.tap(ll, hits, land)) { sel = null; api.main.requestDraw(); return true; }
      const r = hits[0] || null;
      sel = r; war = mark = null; closeList();
      if (r) showCard(r); else api.hideCard();
      api.main.requestDraw();
      return true;
    },
    setYear: (y, fromSlider, smooth) => setYear(y, fromSlider, smooth), preload: y => loadEra(eraFor(y)), drawNames: c => named && named(c), get year() { return year; }, get rows() { return rows; }, rowAt, rowsAt, yearOf, valueOf, fmtYear,
    homeOf: p => { const h = HOMES.find(([re]) => re.test(strip(idx.polities[p].n))); return h ? h[1] : null; },
    get index() { return idx; }, get api() { return api; },
    // a game takes over the map (null gives it back): the slider is hidden while it plays
    setGame(g) {
      game = g; sel = null; play(false); closeList(); moves.clear();
      if (focus) unfollow(!g);
      $("tmBar").hidden = !!g;
      if (api) { api.hideCard(); api.main.requestDraw(); }
    },
    get game() { return game; },
    // a story takes over the map, and its bar the slider's place (null gives them back)
    setStory(st) {
      story = st; taleP = new Map(); taleKey = ""; sel = null; play(false); closeList(); moves.clear(); drawn++;
      if (focus) unfollow(!st);
      $("tmBar").hidden = !!st || !!game;
      if (api) { api.hideCard(); api.main.requestDraw(); }
    },
    get story() { return story; },
    clearSel() { war = null; if (sel && api) { sel = null; api.main.requestDraw(); } }, // (its card was closed)
    follow: (...names) => { const list = names.map(n => allNames().find(x => x.name === n)); return list.every(Boolean) ? follow(list) : null; }, unfollow,
    closeList, get listOpen() { return !!api && !($("tmPicker").hidden && $("tmWarBox").hidden && $("tmNowBox").hidden); },
    // "What's happening" (js/whatshappening.js): a place named on the map, a war's card, and a state's: the first of these polities on the map
    mark: setMark, get marking() { return mark; }, openWar: async id => { if (await loadWars()) { const w = wars.find(q => q.id === id); if (w) { mark = null; return showWar(w); } } },
    pick(pols) { const r = pols.map(p => rows.find(q => q.p === p)).find(Boolean) || rows.find(q => pols.some(p => idx.polities[q.p].rel === idx.polities[p].n)); closeList(); if (r) { sel = r; war = mark = null; showCard(r); api.main.requestDraw(); } },
    openWars, get war() { return war; }, // (for the tests)
    // (for the tests)
    get following() { return focus; }, get playing() { return !!playing; }, get moving() { return moves.size; }, get layer() { return layer; }, get mask() { return mask; }, play, step, dwell, hold, get marked() { return marked; }, get names() { return [...names.values()]; },
    featured: p => empiresOf.has(p), get ready() { return !!(idx && empires && paceData); }, set speed(v) { speed = v; },
  };

  // ---------- the bar's controls ----------
  $("tmRange").addEventListener("input", e => { play(false); setYear(sliderYear(+e.target.value), true); });
  $("tmPrev").onclick = () => { play(false); step(-1); };
  $("tmNext").onclick = () => { play(false); step(1); };
  $("tmPlay").onclick = () => play(!playing);
  $("tmFollow").onclick = () => ($("tmPicker").hidden ? openList() : closeList());
  $("tmPickClose").onclick = $("tmWarClose").onclick = closeList;
  $("tmWars").onclick = openWars;
  $("tmWarList").addEventListener("click", e => { const b = e.target.closest("button[data-id]"); if (b) showWar(wars.find(w => w.id === b.dataset.id)); });
  $("tmSearch").addEventListener("input", fillList);
  $("tmWhich").addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; choice.which = b.dataset.v; showChoice(); markList(); });
  $("tmYears").innerHTML = YEARS.map(([y, t]) => `<button type="button" data-v="${y}"><b>${fmtYear(y)}</b><small>${t}</small></button>`).join("");
  $("tmYears").addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; choice.year = +b.dataset.v; $("tmFromYear").value = ""; showChoice(); });
  $("tmFromYear").addEventListener("input", e => { const y = readYear(e.target.value); if (y !== null) { choice.year = Math.max(-3000, Math.min(2024, y)); showChoice(); } });
  $("tmFromYear").addEventListener("keydown", e => { if (e.key === "Enter") $("tmStart").click(); });
  $("tmStart").onclick = () => begin(choice.which === "some" ? { parts: [...choice.picks] } : { year: choice.year });
  $("tmAll").onclick = () => unfollow();
  $("tmReplay").onclick = () => play(true);
  $("tmSpeed").onclick = () => { speed = speed === 1 ? 3 : speed === 3 ? 10 : 1; $("tmSpeed").textContent = speed + "×"; };
  $("tmGhost").onclick = () => { ghost = !ghost; $("tmGhost").classList.toggle("on", ghost); $("tmGhost").setAttribute("aria-pressed", ghost); api && api.main.requestDraw(); };
  // a year as typed ("1066", "44 BC", "AD 117", "-44"), or null
  function readYear(s) {
    const m = s.trim().toUpperCase().match(/^(?:AD\s*)?(-?\d{1,4})\s*(BC|BCE|AD|CE)?$/); if (!m) return null;
    return m[2] === "BC" || m[2] === "BCE" ? -Math.abs(+m[1]) : +m[1];
  }
  // tap the year to type one
  $("tmYear").onclick = () => {
    const box = $("tmYearInput"); box.hidden = false; $("tmYear").hidden = true; box.value = ""; box.focus();
  };
  const typed = () => {
    const box = $("tmYearInput"), y = readYear(box.value);
    box.hidden = true; $("tmYear").hidden = false;
    if (y !== null) { play(false); setYear(y); }
  };
  $("tmYearInput").addEventListener("keydown", e => { if (e.key === "Enter") typed(); if (e.key === "Escape") { $("tmYearInput").hidden = true; $("tmYear").hidden = false; } });
  $("tmYearInput").addEventListener("blur", typed);
})();
