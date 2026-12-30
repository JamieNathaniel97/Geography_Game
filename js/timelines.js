// Timelines and stories (Timelines.md; jobs/OVERNIGHT6.md T0). One engine for every timeline, each a file in
// data/timelines/ (tools/build_timelines.py; data/timelines/index.json lists them all):
//   "parts" a country map's own parts forming, joining, splitting and merging, year by year (the US statehood timeline,
//           Australia, Brazil, Nigeria's state splits): each part's unit at a year; borders only between different units
//           (with "subs": parts made of sub-parts that moved between units on their own, the Philippines' provinces
//           between its regions: each sub-part's unit, and the borders between sub-parts in different units)
//   "land"  land a country held, drawn on its own map (Russia's timeline): pieces with the years they were held
//   "story" a guided story on the time machine's world map (js/timemachine.js): the camera moves between moments, a
//           caption for each, markers (battles, a white flag, a radiation symbol...), the states of the story in their
//           colours with their flags, over the world of that year (Cliopatria, drawn faintly)
// The first two show in a bar under a country's own map in Learning mode (the app calls GG.Timelines.bar.openFor);
// stories play in the time machine (GG.Timelines.story.start), from the stories list, an empire's card or a country's.
(function () {
  const GG = (window.GG = window.GG || {});
  const $ = id => document.getElementById(id);
  async function getJSON(u) { const r = await fetch(u); if (!r.ok) throw new Error(u + ": " + r.status); return r.json(); }
  const fmtYear = y => (y < 0 ? `${-y} BC` : y < 1000 ? `AD ${y}` : String(y));
  const escH = s => String(s == null ? "" : s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);

  let indexP = null, worldP = null;
  const fileP = new Map();
  const TL = (GG.Timelines = {
    // every timeline and story: [{id, title, kind, map, group, subjects, min, max, stops, kb}]
    index() {
      return indexP || (indexP = getJSON("data/timelines/index.json").then(d => d.items).catch(() => { indexP = null; return []; }));
    },
    load(id) {
      if (!fileP.has(id)) fileP.set(id, getJSON(`data/timelines/${id}.json`).then(GG.unpack).catch(e => { fileP.delete(id); throw e; }));
      return fileP.get(id);
    },
    // today's countries, run out past the coast (data/story-world.json, tools/build_story_world.py): the world stories' shapes, kept once
    world() { return worldP || (worldP = getJSON("data/story-world.json").then(GG.unpack).then(d => { if (GG.fixWinding) GG.fixWinding(d); return new Map(d.features.map(f => [f.id, f])); }).catch(e => { worldP = null; throw e; })); },
    // the timeline drawn on a country map's own Learning map, or null
    async onMap(map) { return (await TL.index()).find(i => i.map === map && i.kind !== "story") || null; },
    // the stories about a country (its ISO3) or an empire (its id)
    async storiesOf(subject) { return (await TL.index()).filter(i => i.kind === "story" && i.subjects.includes(subject)); },
    fmtYear,
  });

  // ---------- land too small to see: a ring in its new holder's colour spreads from it as it changes hands ----------
  // a shape's small places, [[lon, lat, size, how far its nearest bigger land is (degrees)]]: its own small polygons that aren't beside a big one,
  // nor a scrap of a shape with far more land elsewhere, which moves with that: a bit of a border, no place of its own
  // (a story's come with its file: "dots", tools/storycoast.py; its shapes run on out to sea)
  function specks(f) {
    if (f._specks) return f._specks;
    const g = f.geometry || f, ps = (g.type === "Polygon" ? [g.coordinates] : g.type === "MultiPolygon" ? g.coordinates : []).map(c => {
      const b = d3.geoBounds({ type: "Polygon", coordinates: c }), w = b[1][0] - b[0][0] + (b[1][0] < b[0][0] ? 360 : 0), lat = (b[0][1] + b[1][1]) / 2;
      return { ring: c[0], ll: [b[0][0] + w / 2, lat], s: Math.max(w * Math.cos(lat * Math.PI / 180), b[1][1] - b[0][1]) };
    });
    const top = Math.max(...ps.map(p => p.s)), big = ps.filter(p => p.s >= 1), beside = p => big.some(q => q.ring.some(v => Math.abs(v[1] - p.ll[1]) < 0.35 && Math.abs(v[0] - p.ll[0]) * Math.cos(p.ll[1] * Math.PI / 180) < 0.35));
    const gap = p => { let d = 9; const k = Math.cos(p.ll[1] * Math.PI / 180); for (const q of ps) if (q.s > 2 * p.s) for (const v of q.ring) d = Math.min(d, Math.hypot((v[0] - p.ll[0]) * k, v[1] - p.ll[1])); return d; };
    return (f._specks = ps.filter(p => p.s < 1 && p.s > top / 5 && !beside(p)).map(p => [...p.ll, p.s, gap(p)]));
  }
  // (px: smaller than this gets a ring, unless bigger land that changes with it is this near; at most so many at once, the
  // biggest places first)
  const SPECK = 9, BESIDE = 34, RINGS = 12;
  // list: [{ f, dots, col, skip(ll) }]: the land that changes, its small places, its colour; skip: a place whose holder doesn't change
  // land: the land as drawn (js/timemachine.js, mask), for shapes that run on out to sea
  function pulse(main, list, land) {
    unpulse();
    // whether plenty of the land round a place changes too, so there's no missing it
    let bits = null; const Q = 4;
    const obvious = (x, y) => {
      if (land && !bits) { // (the picture of it, made small: quick to read)
        const c = document.createElement("canvas"); c.width = Math.ceil(main.w / Q); c.height = Math.ceil(main.h / Q);
        const g = c.getContext("2d", { willReadFrequently: true }); g.drawImage(land, 0, 0, c.width, c.height); bits = { w: c.width, h: c.height, d: g.getImageData(0, 0, c.width, c.height).data };
      }
      let n = 0;
      for (let k = 0; k < 16 && n < 4; k++) {
        const r = k < 8 ? 15 : 28, a = (k + (k < 8 ? 0 : 0.5)) * Math.PI / 4, u = x + r * Math.cos(a), v = y + r * Math.sin(a), i = Math.floor(u / Q), j = Math.floor(v / Q);
        if (bits && (i < 0 || j < 0 || i >= bits.w || j >= bits.h || bits.d[4 * (j * bits.w + i) + 3] < 128)) continue;
        const ll = main.lonLatAt(u, v);
        if (ll && list.some(({ f }) => { const b = f._box || (f._box = d3.geoBounds(f)); return ll[1] >= b[0][1] && ll[1] <= b[1][1] && (b[0][0] > b[1][0] || (ll[0] >= b[0][0] && ll[0] <= b[1][0])) && d3.geoContains(f, ll); })) n++;
      }
      return n >= 4;
    };
    const ppd = main.pxPerDeg(), P = main.projection(), bars = ["timeline", "stBar"].map(i => $(i)).filter(e => e && e.offsetHeight), cv = main.canvas.getBoundingClientRect();
    const foot = Math.min(main.h, ...bars.map(e => e.getBoundingClientRect().top - cv.top)), got = [];
    const all = list.flatMap(({ f, dots, col, skip }) => dots.filter(d => d[2] * ppd < SPECK && !(d[3] * ppd < BESIDE)).map(d => ({ d, col, skip }))).sort((a, b) => b.d[2] - a.d[2]);
    for (const { d, col, skip } of all) {
      if (got.length >= RINGS) break;
      const ll = [d[0], d[1]]; if (main.mode !== "flat" && !main.visible(ll)) continue;
      const p = P(ll); if (!p) continue;
      const dx = main.copies().find(q => p[0] + q > 0 && p[0] + q < main.w); if (dx === undefined || p[1] < 0 || p[1] > foot) continue;
      const x = p[0] + dx, y = p[1];
      if (got.some(q => Math.hypot(q[0] - x, q[1] - y) < 20) || (skip && skip(ll)) || obvious(x, y)) continue;
      got.push([x, y, col]);
    }
    if (!got.length) return 0;
    const box = document.createElement("div"); box.id = "tlPulses"; box.setAttribute("aria-hidden", "true");
    got.forEach(([x, y, col]) => { const i = document.createElement("i"); i.style.left = `${x}px`; i.style.top = `${y}px`; if (col) i.style.setProperty("--c", col); box.appendChild(i); });
    main.canvas.after(box);
    box.timer = setTimeout(() => box.remove(), 2700);
    return got.length;
  }
  function unpulse() { const b = $("tlPulses"); if (b) { clearTimeout(b.timer); b.remove(); } }
  // (the map moved by hand: they'd stay behind)
  ["pointerdown", "wheel"].forEach(e => $("map").addEventListener(e, unpulse, { passive: true }));

  // a part's unit in year y: [[year, unit], ...] in order; null before the first (not yet formed)
  function unitAt(changes, y) {
    let u = null;
    for (const [a, v] of changes) { if (a <= y) u = v; else break; }
    return u;
  }
  // which holder has a piece in year y: held = [[from, to or null, holder], ...] (to: the year it was lost)
  function holderAt(held, y) {
    for (const h of held) if (h[0] <= y && (h[1] === null || y < h[1])) return h[2] === undefined ? "" : h[2];
    return null;
  }
  TL.unitAt = unitAt; TL.holderAt = holderAt;

  // ====================================================================================================================
  // The bar under a country's own map: parts and land timelines
  // ====================================================================================================================
  let api = null, T = null, year = 0, timer = null, openSeq = 0, histFC = null;
  // a land timeline's wider view (its "box": Bolivia's lost coast, Acre and the Chaco lie off Bolivia's own map): the
  // crop it set on the map (so the map can zoom out that far), and whether it has zoomed out to it yet
  let boxCrop = null, boxFitted = false, stepSeq = 0;
  const borderCache = new Map(), markCache = new Map();
  const changesOf = c => (T && T.parts && c ? T.parts[c.id] || T.parts[c.iso] : undefined);
  // a part made of sub-parts that moved between units on their own (the Philippines' regions, whose provinces moved
  // between regions): its sub-parts' ids, or null. T.subs = {id: {p: part id, n: name, ch: [[year, unit], ...]}}
  const subsOf = c => (T && T.subsBy && c ? T.subsBy[c.id] || T.subsBy[c.iso] || null : null);
  const kindOf = u => (u === null ? "unformed" : u === "#sea" ? "sea" : u[0] === "~" ? "other" : "formed");
  // "formed", "unformed" (not yet formed: the sand colour), "other" (another country's then), "sea" (under the sea then)
  // (a part with sub-parts: formed if any of them is)
  function stateOf(c, y = year) {
    const subs = subsOf(c);
    if (subs) { const st = subs.map(s => kindOf(unitAt(T.subs[s].ch, y))); return st.includes("formed") ? "formed" : st[0]; }
    const ch = changesOf(c); if (!ch) return "formed";
    return kindOf(unitAt(ch, y));
  }
  // the unit a part is in (parts in the same unit have no border between them); null: not formed
  function unitKey(c, y = year) {
    if (!c) return null;
    const ch = changesOf(c); if (!ch) return "@" + c.id;
    const u = unitAt(ch, y);
    return u === null ? null : u === "@" ? "@" + c.id : u;
  }
  const unitName = u => (T.units && T.units[u.replace(/^~/, "")]) || u;
  const partsOn = () => !!T && !!T.parts && year < T.max; // (a land timeline can carry parts too: Mexico's states)
  const stopYears = () => (T.stops || []).map(s => s.y);
  // the years ‹ › and Play move between: the captions' years, or else every year a part changed
  function stepYears() {
    if (T.kind === "land") return stopYears().concat(T.max);
    if (T.stops && T.stops.length) return stopYears();
    return [...new Set(Object.values(T.parts).flatMap(ch => ch.map(c => c[0])))].sort((a, b) => a - b);
  }
  function stopTimer() {
    clearTimeout(timer); timer = null; stepSeq++; unpulse();
    $("tlPlay").textContent = "▶"; $("tlPlay").setAttribute("aria-label", "Play the timeline");
  }
  // the borders that existed in year y: between parts in different units (or a unit and land not yet formed), and the
  // file's own lines for that year (borders inside a part: Baden-Württemberg's three Länder of 1945–1952, divided Berlin)
  const lineCoords = g => (g.type === "LineString" ? [g.coordinates] : g.coordinates);
  function bordersAt(y) {
    const geo = api.geo();
    const test = (a, b) => { const ua = unitKey(a, y), ub = unitKey(b, y); return ua !== ub && (ua !== null || ub !== null); };
    const extra = (T.lines || []).filter(([a, b]) => a <= y && y < b).flatMap(([, , g]) => lineCoords(g));
    let base;
    if (T.subpairs) { // (sub-parts: the borders between sub-parts in different units, which include the parts' own)
      const uk = id => {
        if (/^T-/.test(id)) return id; // (a country next door: its borders stay)
        const s = T.subs[id]; if (!s) return unitKey(geo.byIso[id], y);
        const u = unitAt(s.ch, y); return u === "@" ? "@" + s.p : u;
      };
      base = { type: "MultiLineString", coordinates: T.subpairs.filter(([a, b]) => { const ua = uk(a), ub = uk(b); return ua !== ub && (ua !== null || ub !== null); }).flatMap(([, , g]) => lineCoords(g)) };
    } else if (geo.bordersWhere) base = geo.bordersWhere(test);
    else if (T.pairs) {
      const by = id => geo.byIso[id];
      base = { type: "MultiLineString", coordinates: T.pairs.filter(([a, b]) => test(by(a), by(b))).flatMap(([, , g]) => lineCoords(g)) };
    } else return null;
    return extra.length ? { type: "MultiLineString", coordinates: lineCoords(base).concat(extra) } : base;
  }
  // the sub-parts coloured on their own in year y, where a timeline gives their shapes (New Zealand's regions, Brazil's
  // states): those that weren't what the rest of their part was (Mato Grosso's side of a captaincy's line, in 1534:
  // "other", and the state is "formed"), then, lit, those that joined a unit that year, or became the country's though not yet
  // a state (the Louisiana Purchase, in 1803). For main.setMarks
  const GROUND = { other: "terr", unformed: "unformed", sea: "sea" };
  // whether a sub-part became the country's in year y, but not yet a state of its own (or part of one)
  const gained = (s, y) => { const ch = T.subs[s].ch, i = ch.findIndex(([a]) => a === y); return i > 0 && kindOf(ch[i][1]) === "unformed" && kindOf(ch[i - 1][1]) === "other"; };
  function marksAt(y) {
    if (!T.subshapes || y >= T.max) return null;
    if (!markCache.has(y)) {
      const by = {}, put = (col, s) => (by[col] = by[col] || []).push(T.subshapes[s]), of = p => kindOf(unitAt(T.subs[p].ch, y));
      const lit = []; // (the pieces of parts that change on their own: the map rings them when they're all too small to see)
      Object.values(T.subsBy).forEach(subs => {
        const all = subs.map(of), part = all.includes("formed") ? "formed" : all[0];
        subs.forEach((s, i) => { if (all[i] !== part) put(GROUND[all[i]], s); });
        subs.forEach((s, i) => { if (all[i] === "formed" ? T.subs[s].ch.some(([a]) => a === y) : gained(s, y)) { put("sel", s); lit.push(subs.length > 1); } });
      });
      markCache.set(y, Object.keys(by).sort((a, b) => (a === "sel") - (b === "sel")).map(col => ({ col, gs: by[col], specks: col === "sel" && lit.every(Boolean) })));
    }
    return markCache.get(y);
  }
  // a stop's flags, dated and in context: the flags of that year's changes (in its own year only)
  const flagsOf = (stop, y) => (stop && stop.y === y && stop.f ? stop.f.map(([k, n]) => `<img class="stflag" src="data/flags/hist/${api.esc(k)}.webp" alt="Flag of ${api.esc(n)}" title="Flag of ${api.esc(n)}">`).join("") : "");
  function labelParts(y) {
    const esc = api.esc;
    if (T.stops && T.stops.length) {
      const ys = stopYears(), stop = ys.filter(s => s <= y).pop();
      if (stop === undefined) return `<b>${y}</b>`;
      const s = T.stops[ys.indexOf(stop)];
      return `<b>${y}</b> ${flagsOf(s, y)}${esc(stop === y ? s.t : `No change since ${stop}`)}`;
    }
    const geo = api.geo(), listed = geo.countries.filter(c => changesOf(c));
    const n = listed.filter(c => stateOf(c, y) === "formed").length;
    const joined = listed.filter(c => changesOf(c).some(([a]) => a === y)).sort((a, b) => ((a.info || {}).order || 0) - ((b.info || {}).order || 0));
    const [one, many, all] = T.count || ["part", "parts", "All of them"];
    const note = joined.length ? `${joined.map(c => c.name).join(", ")} joined` : "";
    return `<b>${y}</b> ${n === listed.length ? all : `${n} ${n === 1 ? one : many}`}${note ? " · " + esc(note) : ""}`;
  }
  // zoom out to a land timeline's box, above the bar (which covers the foot of the map): the box (and the crop, which
  // keeps the view centred on it) is stretched south by the share of the map the bar covers, so its south edge clears it
  function fitBoxAboveBar() {
    const main = api.main, [[w, s], [e, n]] = T.box;
    const cv = main.canvas.getBoundingClientRect(), bar = $("timeline").getBoundingClientRect();
    const cover = cv.height > 0 ? Math.max(0, Math.min(0.5, (cv.bottom - bar.top) / cv.height)) : 0;
    const b = [[w, n - (n - s) / (1 - cover)], [e, n]];
    if (main.crop === boxCrop) { main.setCrop(b, false); boxCrop = main.crop; }
    main.fitBox(b);
  }
  function setYear(y) {
    year = y;
    $("tlRange").value = y;
    const main = api.main;
    if (T.kind === "land") {
      const today = y >= T.max, esc = api.esc;
      const stop = (T.stops || []).filter(s => s.y <= y).pop();
      $("tlLabel").innerHTML = today ? `<b>Today</b> ${esc(T.intro || "")}`
        : `<b>${y}</b> ${flagsOf(stop, y)}${stop ? esc(stop.y === y ? stop.t : `No change since ${stop.y}`) : ""}`;
      $("tlLegend").hidden = today;
      if (T.was && !today) $("tlLegend").innerHTML = legendHTML(y); // (the country's name then: Siam until 1939)
      if (!today && boxCrop && !boxFitted) { boxFitted = true; fitBoxAboveBar(); } // (once: then the view is yours)
      main.setHistory(today ? null : { fc: histFC, year: y, colourOf: histColour });
      if (T.parts) { // its parts forming, as a parts timeline shows them
        if (today) main.setBordersOverride(null);
        else { if (!borderCache.has(y)) borderCache.set(y, bordersAt(y)); main.setBordersOverride(borderCache.get(y)); }
        main.setMarks(marksAt(y));
        api.redraw();
      }
      if (!today) api.hideCard();
      return;
    }
    $("tlLabel").innerHTML = labelParts(y);
    const geo = api.geo();
    if (y >= T.max || !(geo.bordersWhere || T.pairs || T.subpairs)) main.setBordersOverride(null);
    else {
      if (!borderCache.has(y)) borderCache.set(y, bordersAt(y));
      main.setBordersOverride(borderCache.get(y));
    }
    main.setMarks(marksAt(y));
    api.redraw();
  }
  // ---------- moving on (Play and ‹ ›): the land that changes spreads or shrinks from the year shown to the next ----------
  const MOVE = 1000, PAUSE = 1500, PAUSE_COUNT = 700; // ms (PAUSE_COUNT: a timeline with no captions to read, the US states')
  function changesTo(y1) {
    const y0 = year, main = api.main, done = y => y >= T.max;
    const gain = [], loss = [];
    if (T.kind === "land" && done(y0) !== done(y1)) return { gain, loss }; // (to or from today's plain map: it fades)
    if (T.kind === "land") {
      const st = (f, y) => { const s = GG.heldIn(f, y); return s === "held" ? histColour(f, y) || "own" : f.properties.sea ? null : s === "annexed" ? s : null; };
      const F = histFC.features.filter(f => !f.properties.sea), by = new Map();
      F.forEach(f => { const a = st(f, y0), b = st(f, y1); if (a === b) return; const k = b ? "g" + b : "l" + a; if (!by.has(k)) by.set(k, []); by.get(k).push(f); });
      by.forEach((to, k) => { const own = k.slice(1); if (k[0] === "g") gain.push({ to, from: F.filter(f => st(f, y0) === own) }); else loss.push({ to, from: F.filter(f => st(f, y1) === own) }); });
    }
    if (T.parts) { // (sub-parts by their own shapes, where the timeline has them)
      const A = T.subshapes ? Object.keys(T.subs) : main.geo.f50.filter(f => f.c && changesOf(f.c)), kind = (a, y) => (T.subshapes ? kindOf(unitAt(T.subs[a].ch, y)) : stateOf(a.c, y));
      const on = y => A.filter(a => done(y) || kind(a, y) === "formed"), shapes = as => (T.subshapes ? as.map(a => T.subshapes[a]) : as);
      const was = on(y0), is = on(y1), born = is.filter(f => !was.includes(f)), gone = was.filter(f => !is.includes(f));
      if (born.length && born.length < A.length) gain.push({ to: shapes(born), from: shapes(was) });
      if (gone.length && !done(y0)) loss.push({ to: shapes(gone), from: shapes(is) });
      if (T.subshapes && !done(y0) && !done(y1)) { // (land that became the country's, but not yet a state: from all that was its own)
        const own = (a, y) => ["formed", "unformed"].includes(kind(a, y)), joins = (a, b) => A.filter(s => kind(s, a) === "other" && kind(s, b) === "unformed");
        const got = joins(y0, y1), left = joins(y1, y0);
        if (got.length) gain.push({ to: shapes(got), from: shapes(A.filter(a => own(a, y0))) });
        if (left.length) loss.push({ to: shapes(left), from: shapes(A.filter(a => own(a, y1))) });
      }
    }
    return { gain, loss };
  }
  async function moveTo(y) {
    const mine = T, seq = ++stepSeq, y0 = year, shapes = changesTo(y);
    const rings = (list, at) => list.flatMap(g => g.to.filter(f => f.properties && f.properties.held).map(f => ({ f, dots: specks(f), col: histColour(f, at) }))); // (land only: a map's parts are big enough)
    pulse(api.main, T.kind === "land" ? [...rings(shapes.gain, y), ...rings(shapes.loss, y0)] : []);
    await api.main.morph({ ms: MOVE, shapes, apply: () => { if (T === mine && stepSeq === seq) setYear(y); } });
    return T === mine && stepSeq === seq;
  }
  // whether a piece was what its "as" says in year y ("In union with Sweden"): from "as_from" (Trøndelag, 1814), until "as_to"
  const asHolds = (pr, y) => !!pr.as && !(pr.as_from && y < pr.as_from) && !(pr.as_to && y >= pr.as_to);
  // a land timeline with several holders: each piece in its holder's colour (one holder: the map's own history colour); land
  // that wasn't the country's own ("tint": Norway, also ruled by Denmark's king) in a second colour, while its "as" holds
  function histColour(f, y) {
    const pr = f.properties, k = holderAt(pr.held, y), H = T && T.holders && T.holders[k];
    if (H && H.col) return H.col;
    const t = pr.tint && T && T.tints && asHolds(pr, y) ? T.tints[pr.tint] : null;
    return t ? t.col : null;
  }
  // a land timeline's country by its name in year y: its old name before the year it changed (Siam, which took the
  // name Thailand in 1939: the timeline's "was")
  const whoIn = y => (T.was && y < T.was[0] ? T.was[1] : T.who);
  const whoseIn = y => (T.was && y < T.was[0] ? T.was[2] : T.whose);
  function legendHTML(y) {
    const H = T.holders || {}, keys = Object.keys(H);
    const unf = T.unformed ? `<span><i class="unf"></i>${api.esc(T.unformed)}</span>` : "";
    // (land that was water then: the Dutch polders before they were drained)
    const sea = T.pieces && T.pieces.features.some(f => f.properties.sea) ? '<span><i class="sea"></i>Water then</span>' : "";
    // (land it only claimed: hatched)
    const claim = T.pieces && T.pieces.features.some(f => f.properties.held.some(([a]) => GG.claimedIn(f, a))) ? '<span><i class="claim"></i>Claimed</span>' : "";
    const who = whoIn(y) || (H[keys[0]] || {}).n || "", lost = '<span><i class="lost"></i>Lost earlier</span>';
    const now = T.today ? '<span><i class="now"></i>Today</span>' : ""; // (its border, dashed: not for Australia, all of an island)
    const key = h => `<span><i style="background:${h.col}"></i>${api.esc(h.n)}</span>`, tints = Object.values(T.tints || {}).map(key).join("");
    // (a country that never held land beyond today's borders, the US on its own map: nothing in the history colour, no old
    // border to compare; the land that wasn't its own yet is named instead, T.others)
    if (T.others) return `${claim}${unf}<span><i class="oth"></i>${api.esc(T.others)}</span>${sea}`;
    if (keys.length <= 1) return `<span><i></i>${api.esc(who.charAt(0).toUpperCase() + who.slice(1))} then</span>${tints}${claim}${lost}${unf}${sea}${now}`;
    return keys.map(k => key(H[k])).join("") + claim + (T.pieces.features.some(f => f.properties.held.every(h => h[1] !== null)) ? lost : "") + now;
  }
  function close() {
    stopTimer();
    $("timeline").hidden = true;
    $("tlLegend").hidden = true;
    $("mapwrap").classList.remove("hastl");
    if (api && T) { api.main.setBordersOverride(null); api.main.setHistory(null); api.main.setMarks(null); }
    if (api && boxCrop && api.main.crop === boxCrop) api.main.setCrop(null); // (unless a game has set its own since)
    boxCrop = null; boxFitted = false;
    T = null; histFC = null; year = 0; borderCache.clear(); markCache.clear();
  }
  async function openFor(map) {
    const seq = ++openSeq;
    close();
    if (!map || !api) return null;
    const item = await TL.onMap(map);
    if (!item || seq !== openSeq) return null;
    let t;
    try { t = await TL.load(item.id); } catch (e) { return null; }
    if (seq !== openSeq || api.mapKey() !== map) return null;
    T = t;
    if (T.subs && !T.subsBy) { // (each part's sub-parts, once per file)
      T.subsBy = {};
      Object.entries(T.subs).forEach(([id, s]) => (T.subsBy[s.p] = T.subsBy[s.p] || []).push(id));
    }
    if (T.kind === "land") histFC = { type: "FeatureCollection", features: T.pieces.features, today: T.today };
    if (T.box && !api.main.crop) { api.main.setCrop(T.box, false); boxCrop = api.main.crop; }
    $("timeline").hidden = false;
    $("timeline").classList.toggle("tl2", !!T.two_line);
    $("tlLegend").innerHTML = legendHTML();
    $("mapwrap").classList.add("hastl");
    if (T.credit) { // (its sources, in the map's own credit, which js/app.js sets afresh for every map it opens)
      const c = $("mapCredit");
      if (c.hidden) c.textContent = T.credit; else if (!c.textContent.includes(T.credit)) c.insertAdjacentText("beforeend", " " + T.credit);
      c.hidden = false;
    }
    const r = $("tlRange");
    r.min = T.min; r.max = T.max;
    $("tlPrev").setAttribute("aria-label", T.prev || "Previous change");
    $("tlNext").setAttribute("aria-label", T.next || "Next change");
    setYear(T.max);
    return T;
  }
  // a piece of a land timeline (a tap on it): when it was held and who it came from
  function historyCard(f) {
    const pr = f.properties, y = year;
    // (a polder while it was water: when it became land)
    if (pr.sea) { api.simpleCard({ name: pr.n, sub: `Water in ${y}`, rows: [["Land from", pr.sea]], note: T.note || "" }); return; }
    const st = GG.heldIn(f, y);
    const span = h => (h[1] === null ? `${h[0]} to today` : h[1] === h[0] ? `${h[0]}` : `${h[0]}–${h[1]}`);
    const H = T.holders || {};
    if (Object.keys(H).length > 1) { // several holders (Poland's partitions): who held it, when
      const k = holderAt(pr.held, y);
      api.simpleCard({
        name: pr.n,
        sub: k ? `${H[k].n} in ${y}` : `Not held in ${y}`,
        rows: [["Held", pr.held.map(h => `${span(h)}${h[2] && H[h[2]] ? ` (${H[h[2]].n})` : ""}`).join(", and ")], ["Before", pr.from]],
        note: T.note || "",
      });
      return;
    }
    // (pr.as: land run but not made part of the country, "Run by Greece": the Smyrna zone of 1919–1922; until pr.as_to
    // when it became part of the country later: Arica, held by Chile from 1880 and Chile's from 1929. Each span it was
    // held goes under what it was then, cut at as_to and at the country's change of name: "A vassal state of Siam:
    // 1867–1904" and "Part of Thailand: 1941–1946")
    const asAt = t => (asHolds(pr, t) ? pr.as : "");
    const what = t => asAt(t) || `Part of ${whoIn(t)}`, asNow = asAt(y);
    const cuts = [pr.as && pr.as_from, pr.as && pr.as_to, T.was && T.was[0]].filter(Boolean), spans = new Map();
    pr.held.forEach(h => cuts.reduce((hs, c) => hs.flatMap(([a, b]) => (a < c && (b === null || b > c) ? [[a, c], [c, b]] : [[a, b]])), [h])
      .forEach(([a, b]) => { // (two spans that meet under one name are one: a name change in the middle of an "as")
        const k = what(a), v = spans.get(k) || [], last = v[v.length - 1];
        if (last && last[1] === a) last[1] = b; else v.push([a, b]);
        spans.set(k, v);
      }));
    // (land it only ever claimed, not land it claimed first and held later)
    const claimed = /^Claimed/.test(pr.as || "") && (!pr.as_to || pr.held.every(h => h[1] !== null && h[1] <= pr.as_to));
    api.simpleCard({
      name: pr.n,
      sub: st === "held" ? `${what(y)} in ${y}` : st === "annexed" ? `Annexed by ${whoIn(y)}; most countries don't recognise it`
        : asNow ? `No longer ${asNow[0].toLowerCase() + asNow.slice(1)} in ${y}` : `No longer ${whoseIn(y)} in ${y}`,
      rows: [...spans].map(([k, v]) => [k, v.map(span).join(", and ")]).concat([[claimed ? "The claim" : "Gained from", pr.from],
        ["Annexed", pr.annexed
          ? `${pr.annexed}${pr.annexed_to ? `–${pr.annexed_to}` : ""} (not recognised by most countries)` : ""]]),
      note: T.note || "",
    });
  }
  // a tap on land that wasn't the country's in the year shown, or wasn't a state yet, on a timeline that colours its sub-parts
  // on their own: what it was then, and how it was gained (T.gains, for the sub-parts that name one: the US's purchases)
  function groundCard(ll) {
    if (!partsOn() || !T.subshapes || !ll) return false;
    const y = year, id = Object.keys(T.subs).find(s => kindOf(unitAt(T.subs[s].ch, y)) !== "formed" && d3.geoContains(T.subshapes[s], ll));
    if (!id) return false;
    const s = T.subs[id], u = unitAt(s.ch, y), c = api.geo().byIso[s.p] || { name: s.n }, [last] = s.ch[s.ch.length - 1], all = T.subsBy[s.p];
    // (a corner added to a state that was there already: Missouri's north-west)
    const joins = all.some(k => { const ch = T.subs[k].ch; return ch[ch.length - 1][0] < last; }), there = stateOf(c, y) === "formed";
    api.simpleCard({
      name: c.name,
      sub: kindOf(u) === "other" ? `Not part of ${whoIn(y) || "the country"} in ${y}` : there ? `Not yet part of ${c.name} in ${y}` : `${T.unformed || "Not yet formed"} in ${y}`,
      rows: [["Here", all.length < 2 ? "" : s.n], [`In ${y}`, kindOf(u) === "other" ? unitName(u) : ""], ["Gained", (T.gains || {})[s.g] || ""],
        [joins ? `Part of ${c.name} from` : T.became || "", T.became && last > y ? `${last}` : ""]],
      note: T.note || "",
    });
    return true;
  }
  // the unformed text, for a card's note: it keeps its capitals after the first letter ("outside the colonies and Boer
  // republics")
  const unformedText = () => { const unf = T.unformed || "Not yet formed"; return unf[0].toLowerCase() + unf.slice(1); };
  // what a unit was, for a card's note: "part of X", "X (not part of the country then)", "not yet formed"...
  function unitWhat(u, never) {
    return u === null ? unformedText() : u === "#sea" ? "under the sea"
      : u[0] === "~" ? `${unitName(u)} (not part of ${T.who || "the country"}${never ? "" : " then"})` : `part of ${unitName(u)}`;
  }
  const andList = ns => (ns.length < 2 ? ns.join("") : `${ns.slice(0, -1).join(", ")} and ${ns[ns.length - 1]}`);
  // a part with sub-parts: which of them were where ("Abra, Benguet and Mountain Province were in Region I (Ilocos);
  // Apayao, Ifugao and Kalinga in Region II (Cagayan Valley)"), leaving out those already in the part's own unit
  // (T.self[part]); "part of X" when all of them were in one other unit
  function subsNote(c, subs) {
    const self = T.self ? T.self[c.id] || T.self[c.iso] : undefined, groups = new Map();
    for (const s of subs) {
      const u = unitAt(T.subs[s].ch, year), k = u === "@" ? self : u;
      if (k === self) continue;
      if (!groups.has(k)) groups.set(k, []);
      groups.get(k).push(T.subs[s].n);
    }
    if (!groups.size) return "";
    const [[k0, n0]] = groups;
    if (groups.size === 1 && n0.length === subs.length) {
      // (all of it, and nothing else: an older form of its own, as Canberra's Federal Capital Territory was; not "part of" it)
      const p = T.subs[subs[0]].p, unit = s => { const u = unitAt(s.ch, year); return u === "@" ? (T.self || {})[s.p] : u; };
      return kindOf(k0) === "formed" && !Object.values(T.subs).some(s => s.p !== p && unit(s) === k0) ? unitName(k0) : unitWhat(k0, false);
    }
    return [...groups].map(([k, ns], i) => {
      ns.sort((a, b) => a.localeCompare(b));
      const where = k === null ? unformedText() : k === "#sea" ? "under the sea" : `in ${unitName(k)}`;
      return `${andList(ns)}${i ? "" : ns.length > 1 ? " were" : " was"} ${where}`;
    }).join("; ");
  }
  // the note on a part's card while a parts timeline shows an earlier year: what it was part of then
  function cardNote(c) {
    if (!partsOn()) return "";
    const esc = api.esc, subs = subsOf(c);
    if (subs) { const what = subsNote(c, subs); return what ? `<p class="lcnote tlnote">In ${year}: ${esc(what)}</p>` : ""; }
    const ch = changesOf(c); if (!ch) return "";
    const u = unitAt(ch, year);
    if (u === "@") return ""; // (itself then too: nothing to say)
    // (a part whose last unit is another country's never joined: Lesotho and Eswatini on South Africa's map)
    const last = ch[ch.length - 1][1], never = typeof last === "string" && last[0] === "~";
    return `<p class="lcnote tlnote">In ${year}: ${esc(unitWhat(u, never))}</p>`;
  }
  $("tlRange").addEventListener("input", e => { if (!T) return; stopTimer(); setYear(+e.target.value); });
  const stepBy = y => { stopTimer(); api.main.endMorph(); moveTo(y); };
  $("tlPrev").onclick = () => { if (T) stepBy(stepYears().filter(v => v < year).pop() || T.min); };
  $("tlNext").onclick = () => { if (T) stepBy(stepYears().find(v => v > year) || T.max); };
  $("tlPlay").onclick = () => {
    if (!T) return;
    if (timer) { stopTimer(); return; }
    stopTimer(); api.main.endMorph();
    const years = stepYears(), rest = T.stops && T.stops.length ? PAUSE : PAUSE_COUNT;
    let i = year >= T.max ? 0 : years.findIndex(v => v > year);
    if (i < 0) i = 0;
    // (each year's rest starts once the map has got there, so they're all as long)
    const step = async () => {
      if (!(await moveTo(years[i])) || !timer) return;
      if (++i >= years.length) { stopTimer(); return; }
      timer = setTimeout(step, rest);
    };
    $("tlPlay").textContent = "❚❚"; $("tlPlay").setAttribute("aria-label", "Pause the timeline");
    timer = setTimeout(step, 0);
  };
  // folded: the year and its caption alone, without the key and the slider
  $("tlFold").onclick = () => { const on = $("timeline").classList.toggle("folded"); $("tlFold").setAttribute("aria-expanded", String(!on)); $("tlFold").setAttribute("aria-label", on ? "Show the key and the slider" : "Fold the key and the slider away"); };

  // the card, the map's credit (css/app.css, --tlh) and its scale bar go above the bar, whatever its height
  if (window.ResizeObserver) new ResizeObserver(() => {
    const h = $("timeline").offsetHeight, foot = h && h + 9;
    if (h) $("mapwrap").style.setProperty("--tlh", h + "px");
    if (api && (api.main.foot || 0) !== foot) { api.main.foot = foot; api.main.requestDraw(); }
  }).observe($("timeline"));
  TL.bar = {
    // api: { main, geo(), mapKey(), redraw(), hideCard(), esc, simpleCard({name, sub, rows, note}) }
    init(a) { api = a; },
    openFor, close,
    get on() { return !!T; }, get year() { return year; }, get data() { return T; },
    partsOn,
    // a part not yet formed (or another country's, or under the sea) in the year shown: not part of the game's region
    hides: c => partsOn() && stateOf(c) !== "formed",
    // a small part before it was a place of its own (Canberra, in New South Wales until 1911): no ring round it yet
    ringless: c => partsOn() && !!T.rings && year < (T.rings[c.id] || 0),
    // a part that changed in the year shown (highlighted), and is a part of the country in it (not one that left it, or
    // became a territory: Mexico's)
    isNew: c => {
      if (!partsOn()) return false;
      const subs = subsOf(c);
      if (subs) { // (with shapes of their own, setYear lights the sub-parts: the whole part only when all of them change)
        const now = s => T.subs[s].ch.some(([a]) => a === year);
        return (T.subshapes ? subs.every(now) : subs.some(now)) && stateOf(c) === "formed";
      }
      const ch = changesOf(c); return !!ch && ch.some(([a]) => a === year) && stateOf(c) === "formed";
    },
    // the colour key a part is drawn in, or null for its usual one
    fill: c => { if (!partsOn()) return null; const s = stateOf(c); return s === "unformed" ? "unformed" : s === "other" ? "terr" : s === "sea" ? "sea" : null; },
    historyCard, groundCard, cardNote, setYear: y => T && setYear(y), stepYears: () => (T ? stepYears() : []),
  };

  // ====================================================================================================================
  // Stories, on the time machine's world map
  // ====================================================================================================================
  // i: the moment asked for (its caption shows at once); at: the one the map shows (it gets there by moving the camera, then the borders)
  const S = { T: null, i: 0, at: 0, seq: 0, since: 0, timer: null, playing: false, moving: false, onExit: null, from: "", before: [], hatch: null, names: null, sail: null };
  // the moment's own time, which the story's states and flags follow: a moment can fall within a year (1945.6 for August
  // 1945), so that two moments in one year can differ; the time machine shows the whole year (Math.floor)
  const storyY = () => (S.T ? S.T.stops[S.at].y : 0);
  function prep(t) {
    const H = t.holders || {};
    if (t.pieces && GG.fixWinding && !t.iso) GG.fixWinding(t.pieces);
    else if (t.pieces && GG.fixWinding) GG.fixWinding({ type: "FeatureCollection", features: t.pieces.features.filter(f => !f.shared) }); // (the shared countries' is right already)
    // (a piece's name goes on its biggest polygon: the middle of a scattered piece can fall outside it; "lab", from the
    // builder, where the middle of that polygon is off it too, as for a piece wrapped around another)
    const labelAt = f => {
      if (f.properties.lab) return f.properties.lab;
      const g = f.geometry; if (g.type !== "MultiPolygon") return d3.geoCentroid(f);
      let best = null, ba = -1;
      g.coordinates.forEach(c => { const p = { type: "Polygon", coordinates: c }, a = d3.geoArea(p); if (a > ba) { ba = a; best = p; } });
      return d3.geoCentroid(best);
    };
    // (points well inside each piece, by its biggest polygon: whose land it was, and is)
    const inside = (f, c) => { const g = f.geometry, ps = g.type === "Polygon" ? [g.coordinates] : g.coordinates, r = ps.reduce((a, b) => (b[0].length > a[0].length ? b : a))[0];
      const out = [0, 1, 2, 3, 4, 5, 6].map(i => r[Math.floor(i * (r.length - 1) / 7)]).map(q => [q[0] * 0.6 + c[0] * 0.4, q[1] * 0.6 + c[1] * 0.4]).filter(ll => d3.geoContains(f, ll)); return out.concat([c]); };
    const figures = f => { const c = labelAt(f); return { b: d3.geoBounds(f), c, a: d3.geoArea(f), in: inside(f, c) }; };
    const pieces = (t.pieces ? t.pieces.features : []).map(f => ({ f, ...(f.shared ? f.shared.figures || (f.shared.figures = figures(f)) : figures(f)) }));
    // the routes: each one's length so far at each of its points (0-1)
    const routes = Object.entries(t.routes || {}).map(([k, r]) => { let d = 0; const l = r.pts.map((p, i) => (d += i ? d3.geoDistance(r.pts[i - 1], p) : 0)); return { k, ...r, l: l.map(x => x / (d || 1)) }; });
    const pol = new Map();
    (t.pol || []).forEach(([p, k, a, b]) => { if (!pol.has(p)) pol.set(p, []); pol.get(p).push([a, b === undefined ? null : b, k]); });
    return { ...t, H, pieces, routes, polMap: pol };
  }
  const flagOf = (H, y) => { const fl = (H.flags || []).filter(([a]) => a <= y).pop(); return fl ? fl[1] : null; };
  // the holders on the map in year y, in the order the file lists them
  const activeHolders = y => { const on = holdersIn(y); return Object.keys(S.T.H).filter(k => on.has(k)); };
  // how much of a route has been travelled in year y (0-1): its "at" is [[year, how far], ...], up to its "to"
  // (a moment that sums a story up, "sum", has every route there has been, all bright)
  const sums = y => S.T.stops.some(s => s.sum && s.y === y);
  // (a slim arrow that had stopped by the moment that tells of it is there for that moment)
  const cameIn = (r, y) => { const y0 = S.T.stops.reduce((m, s) => (s.y < y ? s.y : m), -1e9); return r.at.some(([a, x]) => x > 0 && a > y0 && a <= y); };
  function sailed(r, y) { let f = 0; if (r.to !== undefined && y >= r.to && !sums(y) && !(r.slim && cameIn(r, y))) return 0; for (const [a, x] of r.at) if (a <= y) f = x; return f; }
  // the routes for the key: all so far, or, when that's more than three, those travelled since the moment before (each name once)
  function routesNamed(y) {
    const once = R => R.filter((r, i) => R.findIndex(q => q.n === r.n) === i), all = S.T.routes.filter(r => r.n && sailed(r, y) > 0), named = once(all);
    if (named.length < 4) return named;
    const y0 = S.T.stops.reduce((m, s) => (s.y < y ? s.y : m), -1e9); return once(all.filter(r => sailed(r, y) !== sailed(r, y0)));
  }
  function legend(y) {
    const html = activeHolders(y).map(k => {
      const H = S.T.H[k], fl = flagOf(H, y);
      return `<span class="stchip"><i style="background:${H.hatch ? "repeating-linear-gradient(-45deg,rgba(0,0,0,.5) 0 1px,transparent 1px 3px)," : ""}${H.col}${H.light ? ";opacity:.5" : ""}"></i>${fl ? `<img src="data/flags/hist/${escH(fl)}.webp" alt="" loading="lazy">` : ""}${escH(H.short || H.n)}</span>`;
    }).join("") + (frontsAt(y).length ? `<span class="stchip"><i class="stline" style="background:${FRONT}"></i>Front line</span>` : "") + routesNamed(y).map(r => `<span class="stchip"><i class="stline" style="background:${r.col}"></i>${escH(r.n)}</span>`).join("");
    if ($("stLegend").innerHTML !== html) $("stLegend").innerHTML = html;
  }
  // the holders with land in year y (from the file alone: the time machine may not have reached y yet)
  function holdersIn(y) {
    const on = new Set();
    S.T.pieces.forEach(p => { const k = holderAt(p.f.properties.held, y); if (k) on.add(k); });
    S.T.polMap.forEach(h => { const k = holderAt(h, y); if (k) on.add(k); });
    return on;
  }
  // the flags shown beside a moment's caption: of each state that first appears then, or whose flag has changed since the
  // moment before (dated and in context, as Timelines.md asks)
  function freshFlags(i) {
    const T = S.T, s = T.stops[i], y0 = i ? T.stops[i - 1].y : null;
    const before = i ? holdersIn(y0) : new Set(), seen = new Set(), out = [];
    holdersIn(s.y).forEach(k => {
      const H = T.H[k], fl = flagOf(H, s.y);
      if (!fl || seen.has(fl) || (before.has(k) && flagOf(H, y0) === fl)) return;
      seen.add(fl); out.push([fl, H.n]);
    });
    return out.slice(0, 4);
  }
  // a step's date: its year, and its month if the story has more than one step in that year (mo: tools/story_months.py); short, on the short pane
  const MONTHS = "January February March April May June July August September October November December".split(" ");
  const when = (s, short) => (s.mo ? (short ? MONTHS[s.mo - 1].slice(0, 3) : MONTHS[s.mo - 1]) + " " : "") + fmtYear(Math.floor(s.y));
  function caption(i) {
    const s = S.T.stops[i];
    const flags = freshFlags(i).map(([fl, n]) => `<img class="stflag" src="data/flags/hist/${escH(fl)}.webp" alt="Flag of ${escH(n)}" title="Flag of ${escH(n)}">`).join("");
    $("stYear").textContent = when(s, isShort());
    $("stCap").innerHTML = flags + escH(s.t);
    $("stBrief").textContent = s.b || s.t;
    legend(s.y);
    $("stRange").value = i;
    $("stPrev").disabled = i === 0; $("stNext").disabled = i === S.T.stops.length - 1;
  }
  // ---------- the pane: open (the caption, the whole key, the slider) or short (a few words, one line of the key, the slider,
  // as the country timelines have it). Every story starts open; the arrow switches between the two ----------
  const isShort = () => $("stBar").classList.contains("slim");
  function pane(short) {
    $("stBar").classList.toggle("slim", short); if (S.T) $("stYear").textContent = when(S.T.stops[$("stRange").value], short);
    $("stFold").setAttribute("aria-expanded", String(!short)); $("stFold").setAttribute("aria-label", short ? "Show the whole story text" : "Shorten the story text");
  }
  // ---------- moving on: the camera first, then the borders, then a rest that's the same for every moment ----------
  // ms: the camera's move, the borders' change, and each moment in all while playing, whether or not the camera has to move (EACH_SHORT:
  // with only a few words to read); at least REST of it once the map has stopped, on a slow device too
  // (FIRST: the first moment, when a story starts by itself: at the full time it looked as if it wasn't playing; the user, 2026-12-25)
  const CAMERA = 800, CHANGE = 1100, EACH = 5200, EACH_SHORT = 3800, REST = 1500, FIRST = 2200;
  const main = () => GG.TimeMachine.api.main;
  // where the camera goes for a moment: its box, in the part of the map the pane leaves free; or as the file has it
  function viewOf(s) {
    const m = main(), v = s.v; if (!v) return null;
    if (v.length < 7) return { c: [v[0], v[1]], span: v[2] };
    const [, , , w, so, e, n] = v, mid = (so + n) / 2, cos = Math.cos(mid * Math.PI / 180), f = m.mode === "flat" ? 1 / cos : 1;
    const bar = $("stBar").offsetHeight + 14, H = m.h - bar - 12, deg = Math.PI / 180;
    let ppd = Math.min(0.9 * m.w / ((e - w) * cos * f), 0.92 * H / ((n - so) * f)), lat = mid - (bar - 12) / 2 / (ppd * f);
    // (a box so wide that the whole globe shows: the globe as big as fits, turned only as far as the caption makes it)
    if (m.mode !== "flat" && ppd < 0.5 * m.w * deg) {
      ppd = Math.max(ppd, Math.min(0.47 * m.w * deg, 0.46 * H / Math.sin(Math.min(90, (n - so) / 2) * deg) * deg));
      lat = Math.max(lat, Math.min(mid, so + Math.asin(Math.max(0, Math.min(1, (m.h / 2 - bar) / (ppd / deg)))) / deg));
    }
    return { c: [(w + e) / 2, lat], span: Math.min(m.w, m.h) * 0.9 / ppd, box: [w, so, e, n], ppd };
  }
  // is a moment's box in sight already, at about the right size? (then the camera stays: small nudges only distract)
  function inSight(V) {
    const m = main(); if (!V.box) { const c = m.centre(), k = m.pxPerDeg() * V.span / (Math.min(m.w, m.h) * 0.9); return Math.abs(k - 1) < 0.08 && d3.geoDistance(c, V.c) * 180 / Math.PI < 0.05 * V.span; }
    const P = m.projection(), [w, s, e, n] = V.box, r = m.pxPerDeg() / V.ppd, bottom = m.h - $("stBar").offsetHeight - 8;
    return r > 0.75 && r < 1.12 && [[w, s], [w, n], [e, s], [e, n], [(w + e) / 2, n], [(w + e) / 2, s]].every(ll => { const q = P(ll); return q && (m.mode === "flat" || m.visible(ll)) && q[0] > -6 && q[0] < m.w + 6 && q[1] > -6 && q[1] < bottom; });
  }
  const wait = ms => new Promise(r => setTimeout(r, ms));
  const inBox = (b, [x, y]) => (b[0][0] <= b[1][0] ? x >= b[0][0] && x <= b[1][0] : x >= b[0][0] || x <= b[1][0]) && y >= b[0][1] && y <= b[1][1];
  // the piece at a place in year y (its box first: whether a place is in a whole country's outline takes long to work out)
  const pieceIn = (y, ll) => S.T.pieces.find(p => holderAt(p.f.properties.held, y) && inBox(p.b, ll) && d3.geoContains(p.f, ll));
  async function atRest(seq) { for (let n = 0; n < 60 && S.seq === seq && main().moving; n++) await wait(30); }
  // the pieces of land that change hands from one moment to another, for the map's movement (js/mapview.js, morph)
  function changesBetween(y0, y1) {
    const own = (y, k) => S.T.pieces.filter(p => holderAt(p.f.properties.held, y) === k).map(p => p.f), gain = new Map(), loss = new Map();
    const at = (y, ll) => { const p = pieceIn(y, ll); return p ? holderAt(p.f.properties.held, y) : null; };
    const add = (m, k, f) => { if (!m.has(k)) m.set(k, []); m.get(k).push(f); };
    for (const p of S.T.pieces) {
      const a = holderAt(p.f.properties.held, y0), b = holderAt(p.f.properties.held, y1); if (a === b) continue;
      // (a piece may only be cut differently now, with the same holder before and after: nothing moves there)
      if (b && !p.in.every(ll => at(y0, ll) === b)) add(gain, b, p.f);
      if (a && !p.in.some(ll => at(y1, ll))) add(loss, a, p.f);
    }
    return { gain: [...gain].map(([k, to]) => ({ to, from: own(y0, k) })), loss: [...loss].map(([k, to]) => ({ to, from: own(y1, k) })) };
  }
  async function go(i, how = "step") {
    const T = S.T; if (!T) return;
    const TM = GG.TimeMachine, seq = ++S.seq; clearTimeout(S.timer); unpulse(); main().endMorph(); S.sail = null;
    i = Math.max(0, Math.min(T.stops.length - 1, i));
    const s = T.stops[i], y = Math.floor(s.y), mine = () => S.T === T && S.seq === seq && !!TM.api;
    S.i = i; S.since = performance.now(); caption(i);
    const V = viewOf(s), move = V && !(how === "step" && inSight(V));
    S.moving = false; // (a change this one breaks off doesn't get to its own end)
    if (how !== "step") {
      S.at = i; S.names = null;
      if (move) main().lookAt(V.c[0], V.c[1], V.span, how === "drag", how === "drag" ? 300 : 0);
      TM.setYear(y).catch(() => {});
      if (S.playing) next(seq);
      return;
    }
    S.moving = true;
    const ready = TM.preload(y).catch(() => {}); // (the world of that year: fetched before anything on the map changes)
    if (move) { main().lookAt(V.c[0], V.c[1], V.span, true, CAMERA); await wait(CAMERA + 40); }
    await ready; if (!mine()) return;
    await atRest(seq); if (!mine()) return;
    const was = T.stops[S.at].y, shapes = changesBetween(was, s.y);
    // (rings where the land is too small to see: a part of a bigger land only at the moments its place in the file names; not where the
    // colour stays, a place that had this holder already, in another piece, or whose new holder looks the same)
    const holder = (yy, ll) => { const p = pieceIn(yy, ll); return p ? holderAt(p.f.properties.held, yy) : null; };
    const alike = (a, b) => a === b || !!(T.H[a] && T.H[b]) && ["col", "light", "hatch", "soft"].every(q => T.H[a][q] === T.H[b][q]);
    const [from, to] = [S.at, i].sort((a, b) => a - b), now = d => !d[4] || d[4].some(n => n > from && n <= to);
    const rings = (list, yy) => list.flatMap(g => g.to.map(f => { const k = holderAt(f.properties.held, yy); return { f, dots: (f.properties.dots || []).filter(now), col: T.H[k] && T.H[k].col, skip: ll => alike(holder(yy === was ? s.y : was, ll), k) }; }));
    pulse(main(), [...rings(shapes.gain, s.y), ...rings(shapes.loss, was)], TM.mask);
    await main().morph({ ms: CHANGE, shapes, names: TM.drawNames, land: () => TM.mask, apply: async () => {
      S.at = i; S.names = null;
      if (mine() && travels(was, s.y)) S.sail = { y0: was, e: 0 }; // (its routes wait where they were till the land has changed: drawn whole at once, they flashed up before they set off)
      await TM.setYear(y).catch(() => {});
    } });
    if (!mine()) return;
    await sail(seq, was, s.y); if (!mine()) return;
    S.moving = false;
    if (S.playing) next(seq);
  }
  // the routes' own movement: each goes from as far as it had come to as far as it gets in this moment. The map stands still behind
  // (a picture of it), with the names, markers and routes drawn over it: the whole map at every frame would be slow
  const SAIL = 1500;
  const travels = (y0, y1) => y1 > y0 && !sums(y1) && !document.hidden && S.T.routes.some(r => sailed(r, y1) !== sailed(r, y0)) && !(window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches);
  function sail(seq, y0, y1) {
    const m = main();
    if (!travels(y0, y1)) { if (S.sail) { S.sail = null; m.requestDraw(); } return Promise.resolve(); }
    const view = () => [m.mode, m.w, m.h, m.t.x, m.t.y, m.t.k].join(), v0 = view(), cv = m.canvas, still = document.createElement("canvas");
    S.sail = { y0, e: 0 };
    m.bare = true; m.draw(); m.bare = false; // (without the names and routes)
    still.width = cv.width; still.height = cv.height; still.getContext("2d").drawImage(cv, 0, 0);
    const t0 = performance.now();
    return new Promise(done => {
      const step = () => {
        const x = Math.min(1, (performance.now() - t0) / SAIL);
        if (S.seq !== seq || !S.T || view() !== v0 || x >= 1) { S.sail = null; m.requestDraw(); done(); return; }
        S.sail.e = x < 0.5 ? 2 * x * x : 1 - (2 - 2 * x) ** 2 / 2;
        const c = m.ctx; c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.drawImage(still, 0, 0); c.setTransform(m.dpr, 0, 0, m.dpr, 0, 0);
        GG.TimeMachine.drawNames(c);
        requestAnimationFrame(step);
      };
      step();
    });
  }
  // the wait for the next moment
  function next(seq, each = isShort() ? EACH_SHORT : EACH) {
    clearTimeout(S.timer);
    const n = S.T.stops[S.i + 1]; if (n) GG.TimeMachine.preload(Math.floor(n.y)).catch(() => {});
    S.timer = setTimeout(() => { if (S.seq !== seq || !S.T) return; if (n) go(S.i + 1); else play(false); }, n ? Math.max(REST, S.since + each - performance.now()) : 400);
  }
  function play(on) {
    S.playing = on; clearTimeout(S.timer);
    $("stPlay").textContent = on ? "❚❚" : "▶";
    $("stPlay").setAttribute("aria-label", on ? "Pause the story" : "Play the story");
    if (!on) return;
    if (S.i >= S.T.stops.length - 1) go(0, "jump"); // (at the end: from the start again)
    else if (!S.moving) { const seq = S.seq; S.timer = setTimeout(() => { if (S.seq === seq && S.T) go(S.i + 1); }, 700); }
  }
  // the markers shown now: this moment's, and the ones earlier moments keep (a 5th item, true)
  function markersNow() {
    const T = S.T, out = [];
    T.stops.forEach((s, n) => (s.m || []).forEach(m => { if (n === S.at || (n < S.at && m[4])) out.push([m, n === S.at]); }));
    return out;
  }

  // ---------- drawing (the time machine calls it after the world's states) ----------
  const key = () => (S.T ? `${S.T.id}|${S.at}` : "");
  function paint(c, P, k, dark) {
    const T = S.T; if (!T) return;
    const y = storyY(), TM = GG.TimeMachine;
    const edge = dark ? "#0b1417" : "#ffffff";
    const hatch = p => {
      if (!S.hatch) { const q = document.createElement("canvas"); q.width = q.height = 8; const x = q.getContext("2d"); x.strokeStyle = "rgba(0,0,0,.45)"; x.lineWidth = 1.4; x.beginPath(); x.moveTo(-2, 10); x.lineTo(10, -2); x.moveTo(-2, 2); x.lineTo(2, -2); x.moveTo(6, 10); x.lineTo(10, 6); x.stroke(); S.hatch = c.createPattern(q, "repeat"); }
      S.hatch.setTransform(new DOMMatrix([1 / k, 0, 0, 1 / k, 0, 0])); c.globalAlpha = 0.9; c.fillStyle = S.hatch; c.fill(p); // (the hatching keeps its size on screen)
    };
    // Each holder's pieces are one shape: its land with a hairline of its colour round it (SEAM px: it closes the slivers between
    // them), and an outline round the lot; then faint lines between the pieces if they were states or provinces of their own (a
    // holder's `inner`: true, or a list of pieces). All the holders go on the same few canvases, each laid down once: laid down
    // holder by holder they took three times as long (the Soviet Union, 1991).
    const SEAM = 1.2, W = c.canvas.width, h0 = c.canvas.height, tr = c.getTransform(), sheets = [];
    const sheet = n => {
      if (sheets[n]) return sheets[n];
      const cv = (S.sheets = S.sheets || [])[n] || (S.sheets[n] = document.createElement("canvas")); if (cv.width !== W || cv.height !== h0) { cv.width = W; cv.height = h0; }
      const x = cv.getContext("2d"); x.setTransform(1, 0, 0, 1, 0, 0); x.globalCompositeOperation = "source-over"; x.clearRect(0, 0, W, h0); x.setTransform(tr); return (sheets[n] = x);
    };
    const lay = (n, al) => { if (!sheets[n]) return; c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = al; c.drawImage(sheets[n].canvas, 0, 0); c.restore(); };
    const SOLID = 0, LIGHT = 1, EDGE = 2, SOFT = 3;
    const landOf = (x, ps) => { ps.forEach(q => x.fill(q.p)); if (ps.length > 1) { x.lineWidth = SEAM / k; ps.forEach(q => { if (!q.isl) x.stroke(q.p); }); } };
    const holder = (h, ps) => { // (isl: a piece of small islands, drawn with no outline, which would hide them)
      const H = T.H[h]; if (!H) return;
      if (H.soft) { // (an area with no real border, a faith or a sickness spreading: it thins out at the edge, and other land goes over it)
        const x = sheet(SOFT); x.fillStyle = x.strokeStyle = H.col; x.lineJoin = "round"; // (a pointed corner on so wide a line is a long spike)
        [[26, 0.16], [17, 0.22], [9, 0.3]].forEach(([w, al]) => { x.globalAlpha = al; x.lineWidth = w / k; ps.forEach(q => x.stroke(q.p)); });
        x.globalAlpha = 1; x.lineWidth = 2 / k; ps.forEach(q => { x.fill(q.p); x.stroke(q.p); });
        return;
      }
      const a = sheet(H.light ? LIGHT : SOLID), other = sheets[H.light ? SOLID : LIGHT], b = sheet(EDGE);
      const less = x => { x.globalCompositeOperation = "destination-out"; landOf(x, ps); x.globalCompositeOperation = "source-over"; };
      a.fillStyle = a.strokeStyle = H.col; landOf(a, ps); if (other) less(other);
      // (outlines on a sheet of their own: on the land's they were doubled where a light holder meets another)
      b.strokeStyle = edge; b.lineWidth = (ps.length > 1 ? SEAM + 1.6 : 1.6) / k; ps.forEach(q => { if (!q.isl) b.stroke(q.p); }); less(b);
    };
    const over = (h, ps) => { // (on the land, once it's down)
      const H = T.H[h]; if (!H) return;
      if (H.hatch) ps.forEach(q => hatch(q.p));
      if (H.inner && ps.length > 1) { c.globalAlpha = dark ? 0.32 : 0.45; c.lineWidth = 0.5 / k; c.strokeStyle = edge; ps.forEach(q => { if (!q.isl && (H.inner === true || H.inner.includes(q.id))) c.stroke(q.p); }); }
    };
    // each holder's land is one shape, whatever pieces it's in: with their own outlines, the seams between them looked like borders
    const all = new Map(), add = (h, p, id, isl) => { if (!all.has(h)) all.set(h, []); all.get(h).push({ p, id, isl }); };
    if (T.polMap.size) TM.rows.forEach(r => { const h = T.polMap.get(r.p), q = h && holderAt(h, y); if (q) add(q, P(r.g)); });
    T.pieces.forEach(p => { const h = holderAt(p.f.properties.held, y); if (h) add(h, P(p.f), p.f.id, p.f.properties.isl); });
    all.forEach((ps, h) => holder(h, ps));
    lay(SOFT, dark ? 0.55 : 0.6); lay(SOLID, dark ? 0.78 : 0.82); lay(LIGHT, dark ? 0.4 : 0.45);
    all.forEach((ps, h) => over(h, ps));
    lay(EDGE, 0.95);
    c.globalAlpha = 1;
  }
  function draw(ctx, pt, proj, path, dark) {
    const T = S.T; if (!T) return;
    const y = storyY(), TM = GG.TimeMachine;
    if (T.fronts) drawFronts(ctx, pt, dark, y);
    if (T.routes.length) drawRoutes(ctx, pt, dark, y);
    const big = new Map(); // holder -> its biggest piece (on the globe: each area is worked out once), for its name
    T.pieces.forEach(p => {
      const k = holderAt(p.f.properties.held, y); if (!k) return;
      if (!big.has(k) || big.get(k).ga < p.a) big.set(k, { ga: p.a, c: p.c, g: p.f });
    });
    if (T.polMap.size) TM.rows.forEach(r => {
      const h = T.polMap.get(r.p); const k = h && holderAt(h, y); if (!k) return;
      if (r.ga === undefined) { r.ga = d3.geoArea(r.g); r.c = d3.geoCentroid(r.g); }
      if (!big.has(k) || big.get(k).ga < r.ga) big.set(k, { ga: r.ga, c: r.c, g: r.g });
    });
    // the moment's markers and their labels come first (where they are matters); then each holder's name once, on its
    // biggest piece, biggest first, if there's room and it doesn't cover a label already placed
    ctx.font = "600 12px Barlow, system-ui, sans-serif"; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.lineJoin = "round";
    const boxes = [], hits = b => boxes.some(o => b[0] < o[2] && b[2] > o[0] && b[1] < o[3] && b[3] > o[1]);
    // the part of the map a name can go: on the canvas, and above the story's bar
    // (the map's own canvas: the names are also drawn on one off the page, while one moment turns into the next)
    const cv = main().canvas, CW = cv.clientWidth || cv.width, bar = $("stBar");
    const CH = bar && !bar.hidden ? Math.min(cv.clientHeight || cv.height, bar.getBoundingClientRect().top - cv.getBoundingClientRect().top - 8) : cv.clientHeight || cv.height;
    const inView = b => b[0] >= 2 && b[2] <= CW - 2 && b[1] >= 2 && b[3] <= CH;
    // (the map's buttons are over it, and its credit until that folds away: nothing is written under them. Looked up once a
    // moment, and when the map's size changes or the credit folds)
    const bk = [S.at, CW, CH, $("mapwrap").classList.contains("creditoff")].join();
    if (S.btnKey !== bk) {
      const o = cv.getBoundingClientRect(); S.btnKey = bk;
      S.btns = [...document.querySelectorAll("#mapwrap .mapctl > button, #mapwrap .zoomctl, #mapwrap > .credit")].filter(b => b.offsetParent).map(b => { const r = b.getBoundingClientRect(); return [r.left - o.left - 2, r.top - o.top - 2, r.right - o.left + 2, r.bottom - o.top + 2]; });
    }
    boxes.push(...S.btns);
    const spots = markersNow().map(([m]) => [m, pt([m[1], m[2]])]).filter(q => q[1]);
    spots.forEach(([m, p]) => { if (m[0] !== "label") boxes.push([p[0] - ICON - 2, p[1] - ICON - 2, p[0] + ICON + 2, p[1] + ICON + 2]); });
    // (nor is a name written on a slim arrow's point, where it is when it has arrived)
    T.routes.forEach(r => {
      const f = r.slim && sailed(r, y); if (!f) return;
      const [runs, end] = slimPath(pt, r, f), R = end && runs[runs.length - 1]; if (!R || R.length < 2) return;
      const e = R[R.length - 1], q = R.find((p, i) => Math.hypot(p[0] - e[0], p[1] - e[1]) < 14 || i === R.length - 2), d = Math.hypot(e[0] - q[0], e[1] - q[1]) || 1, b = [e[0] - (e[0] - q[0]) / d * 13, e[1] - (e[1] - q[1]) / d * 13];
      boxes.push([Math.min(e[0], b[0]) + 1, Math.min(e[1], b[1]) - 2, Math.max(e[0], b[0]) - 1, Math.max(e[1], b[1]) + 2]);
    });
    // (an icon's label goes to its right; to its left if on the right it would run off the map, or into another icon, label or
    // button, and on the left it wouldn't. While the map moves it stays on its side)
    const sides = main().moving && S.sides || new Map(); S.sides = sides;
    const marks = spots.map(([m, p]) => {
      const lw = m[3] && m[0] !== "flag" ? ctx.measureText(m[3]).width : 0;
      if (m[0] === "label") { boxes.push([p[0] - lw / 2 - 3, p[1] - 9, p[0] + lw / 2 + 3, p[1] + 9]); return [m, p, 1, false]; }
      if (!lw) return [m, p, 1, false];
      const right = [p[0] + ICON + 2, p[1] - 8, p[0] + ICON + 6 + lw, p[1] + 8], left = [p[0] - ICON - 6 - lw, p[1] - 8, p[0] - ICON - 2, p[1] + 8];
      const bad = b => (b[0] < 2 || b[2] > CW - 2 ? 2 : 0) + (hits(b) ? 1 : 0);
      if (!sides.has(m)) sides.set(m, bad(left) < bad(right));
      boxes.push(sides.get(m) ? left : right);
      return [m, p, 1, sides.get(m)];
    });
    const write = (name, p) => { ctx.lineWidth = 3; ctx.strokeStyle = dark ? "rgba(11,20,23,0.85)" : "rgba(255,255,255,0.9)"; ctx.strokeText(name, p[0], p[1]); ctx.fillStyle = dark ? "#e4ecee" : "#17262b"; ctx.fillText(name, p[0], p[1]); };
    // (while the map moves, the names go along with it, each on its spot; where they fit best is worked out when it stops)
    if (S.names && main().moving) S.names.forEach(([name, ll]) => { const p = pt(ll); if (p) write(name, p); });
    else { S.names = [];
    const said = new Set(spots.map(([m]) => m[0] === "flag" ? "" : m[3])); // (a state named after its city, which is marked: once is enough)
    [...big.entries()].map(([k, b]) => { b.a = path.area(b.g); return [k, b]; }).sort((x, y) => y[1].a - x[1].a).forEach(([k, b]) => {
      if (b.a < 900) return;
      const p0 = pt(b.c); if (!p0) return;
      const name = T.H[k].short || T.H[k].n, w = ctx.measureText(name).width;
      if (said.has(name) || w > Math.sqrt(b.a) * 2.2) return;
      // its middle, or, if a label is there already, a spot nearby that's still on the piece
      const s = w * 0.6;
      for (const [dx, dy] of [[0, 0], [0, 22], [0, -22], [0, 44], [0, -44], [s, 0], [-s, 0], [s, 30], [-s, 30], [s, -30], [-s, -30]]) {
        const p = [p0[0] + dx, p0[1] + dy], box = [p[0] - w / 2 - 3, p[1] - 9, p[0] + w / 2 + 3, p[1] + 9];
        if (hits(box) || !inView(box)) continue;
        const ll = dx || dy ? proj.invert && proj.invert(p) : b.c; // (the middle too: a state's can be off it)
        if (!ll || !d3.geoContains(b.g, ll)) continue;
        boxes.push(box); S.names.push([name, ll]); write(name, p);
        break;
      }
    });
    }
    marks.forEach(([m, p, s, left]) => drawMarker(ctx, m[0], p[0], p[1], s, m[3], dark, left));
  }
  // a war's front lines (tools/warstory.py), where the two sides' land meets: [[from, to, [x, y, dx, dy, dx, dy, ...] in hundredths of a degree], ...]
  const FRONT = "#ffd84d", frontsAt = y => (S.T.fronts || []).filter(([a, b]) => a <= y && y < b).map(f => f.ll || (f.ll = unpacked(f[2])));
  function unpacked(q) { const out = []; let x = 0, y = 0; for (let i = 0; i < q.length; i += 2) out.push([(x += q[i]) / 100, (y += q[i + 1]) / 100]); return out; }
  function drawFronts(ctx, pt, dark, y) {
    const W = main().w;
    ctx.save(); ctx.lineCap = ctx.lineJoin = "round"; ctx.beginPath();
    for (const L of frontsAt(y)) {
      let last = null;
      for (const ll of L) { const p = pt(ll); if (p) { if (last && Math.abs(p[0] - last[0]) < W * 0.6) ctx.lineTo(p[0], p[1]); else ctx.moveTo(p[0], p[1]); } last = p; }
    }
    ctx.lineWidth = 5; ctx.strokeStyle = dark ? "rgba(8,16,19,0.8)" : "rgba(23,38,43,0.75)"; ctx.stroke();
    ctx.lineWidth = 2.4; ctx.strokeStyle = FRONT; ctx.stroke(); ctx.restore();
  }
  // the routes as far as they've come: a line, brighter while it's being travelled in this moment, with a ship (or an arrow) at its end.
  // The slim ones (the user, 2026-12-28; the partition of India and the slave trade so far) are arrows all along, all alike: new in this
  // moment, bright; still going, faded; stopped, gone
  function drawRoutes(ctx, pt, dark, y) {
    const T = S.T, prev = S.at ? T.stops[S.at - 1].y : -1e9, W = main().w, tips = [], sum = sums(y), slim = [];
    ctx.save(); ctx.lineCap = ctx.lineJoin = "round";
    for (const r of T.routes) {
      const to = sailed(r, y); if (!to) continue;
      const from = sum ? to : S.sail ? sailed(r, S.sail.y0) : sailed(r, prev), f = S.sail ? from + (to - from) * S.sail.e : to, now = sum || to !== sailed(r, prev);
      if (f <= 0) continue;
      if (r.slim) { slim.push([r, f, now]); continue; }
      ctx.beginPath();
      let last = null, end = null;
      for (let i = 0; i < r.pts.length; i++) {
        let ll = r.pts[i];
        const over = r.l[i] > f;
        if (over) { const g = (f - r.l[i - 1]) / (r.l[i] - r.l[i - 1]); ll = d3.geoInterpolate(r.pts[i - 1], ll)(g); }
        const p = pt(ll);
        // (broken where it goes behind the globe, or round the edge of the flat map)
        if (p) { if (last && Math.abs(p[0] - last[0]) < W * 0.6) ctx.lineTo(p[0], p[1]); else ctx.moveTo(p[0], p[1]); }
        end = p ? [p, last || end && end[1]] : null; last = p;
        if (over) break;
      }
      const w = r.w || 2.4;
      ctx.globalAlpha = now ? 0.95 : 0.6;
      ctx.setLineDash([]); ctx.lineWidth = w + 2.4; ctx.strokeStyle = dark ? "rgba(11,20,23,0.7)" : "rgba(255,255,255,0.8)"; ctx.stroke();
      if (r.dash) ctx.setLineDash([w * 0.5, w * 2.6]);
      ctx.lineWidth = w; ctx.strokeStyle = r.col; ctx.stroke(); ctx.setLineDash([]);
      if (now && end && r.kind !== "line") tips.push([r, end]);
    }
    ctx.globalAlpha = 1;
    tips.forEach(([r, [p, q]]) => {
      if (r.kind === "ship") return drawMarker(ctx, "ship", p[0], p[1], 1, "", dark);
      if (!q) return;
      const a = Math.atan2(p[1] - q[1], p[0] - q[0]), s = 5 + (r.w || 2.4) * 1.3; // (an arrow, the way it's going)
      ctx.save(); ctx.translate(p[0], p[1]); ctx.rotate(a); ctx.beginPath(); ctx.moveTo(s, 0); ctx.lineTo(-s * 0.6, s * 0.75); ctx.lineTo(-s * 0.6, -s * 0.75); ctx.closePath();
      ctx.lineWidth = 3; ctx.strokeStyle = dark ? "rgba(11,20,23,0.85)" : "rgba(255,255,255,0.95)"; ctx.stroke(); ctx.fillStyle = r.col; ctx.fill(); ctx.restore();
    });
    ctx.restore();
    if (!slim.length) return;
    // (the faded ones on a sheet of their own, laid on in one go: see-through one by one, their points and lines showed through each other.
    // While the new ones set off the map stands still, and the sheet is kept)
    const old = slim.filter(q => !q[2]), cv = ctx.canvas;
    if (old.length) {
      const c = S.sheet || (S.sheet = document.createElement("canvas")), key = S.sail && [T.id, S.at, cv.width, cv.height, dark].join();
      if (!key || S.sheetKey !== key) {
        if (c.width !== cv.width || c.height !== cv.height) { c.width = cv.width; c.height = cv.height; }
        const x = c.getContext("2d"); x.setTransform(1, 0, 0, 1, 0, 0); x.clearRect(0, 0, c.width, c.height); x.setTransform(ctx.getTransform());
        old.forEach(([r, f]) => slimArrow(x, pt, r, f, dark)); S.sheetKey = key;
      }
      ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 0.5; ctx.drawImage(c, 0, 0); ctx.restore();
    }
    slim.filter(q => q[2]).forEach(([r, f]) => slimArrow(ctx, pt, r, f, dark));
  }
  const SLIM = 2.2, TIP = 10.3, DOT = 1.5; // the line's width, its point's length, and the radius of the dot where it sets off, px
  // its points on the screen as far as f, broken where it goes behind the globe, or round the edge of the flat map; and whether its end shows. One
  // that comes to a marker of this moment stops beside it: under it, its point couldn't be seen
  function slimPath(pt, r, f) {
    const W = main().w, runs = [[]]; let last = null, end = null;
    for (let i = 0; i < r.pts.length; i++) {
      const over = r.l[i] > f, p = pt(over ? d3.geoInterpolate(r.pts[i - 1], r.pts[i])((f - r.l[i - 1]) / (r.l[i] - r.l[i - 1])) : r.pts[i]);
      if (last && (!p || Math.abs(p[0] - last[0]) >= W * 0.6)) runs.push([]);
      if (p) runs[runs.length - 1].push([p[0], p[1], Math.min(1, r.l[i] / f)]);
      last = end = p; if (over) break;
    }
    if (end) {
      const R = runs[runs.length - 1], e = R[R.length - 1];
      const near = (S.T.stops[S.at].m || []).filter(m => m[0] !== "label").map(m => [pt([m[1], m[2]]), m[0] === "city" || m[0] === "capital" ? 8 : ICON + 3]).find(([q, d]) => q && Math.hypot(q[0] - e[0], q[1] - e[1]) < d);
      if (near) {
        const [q, d] = near, off = p => Math.hypot(p[0] - q[0], p[1] - q[1]);
        let n = R.length - 1; while (n > 0 && off(R[n]) < d) n--;
        if (off(R[n]) >= d) { let a = R[n], b = R[n + 1]; for (let k = 0; k < 12; k++) { const c = [0, 1, 2].map(j => (a[j] + b[j]) / 2); if (off(c) >= d) a = c; else b = c; } R.splice(n + 1, R.length, a); }
      }
    }
    return [runs, !!end];
  }
  function slimArrow(ctx, pt, r, f, dark) {
    const [runs, end] = slimPath(pt, r, f);
    const halo = dark ? "rgba(8,16,19,0.75)" : "rgba(23,38,43,0.8)";
    const paint = () => { ctx.lineJoin = "round"; ctx.lineWidth = 2; ctx.strokeStyle = halo; ctx.stroke(); ctx.fillStyle = r.col; ctx.fill(); };
    let tip = null;
    ctx.save();
    runs.forEach((R, k) => {
      if (R.length < 2) return;
      if (end && k === runs.length - 1) { // (the line stops inside the point, and the point goes the way the line has gone over its length)
        const e = R[R.length - 1]; let q = null, n = 0, back = 0;
        const at = L => { let d = 0; for (let i = R.length - 1; i > 0; i--) { const s = Math.hypot(R[i][0] - R[i - 1][0], R[i][1] - R[i - 1][1]); if (d + s >= L) { const g = (L - d) / s; return [i, [0, 1, 2].map(j => R[i][j] + (R[i - 1][j] - R[i][j]) * g)]; } d += s; } return [0, R[0]]; };
        q = at(TIP)[1]; [n, back] = at(TIP * 0.65);
        if (q[0] !== e[0] || q[1] !== e[1]) tip = [e, Math.atan2(e[1] - q[1], e[0] - q[0])];
        R = n ? R.slice(0, n).concat([back]) : [];
      }
      if (R.length < 2) return;
      const L = [], M = [];
      R.forEach((p, i) => { const a = R[Math.max(0, i - 1)], b = R[Math.min(R.length - 1, i + 1)], n = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, h = SLIM * (0.35 + 0.85 * p[2]) / 2 / n; L.push([p[0] - (b[1] - a[1]) * h, p[1] + (b[0] - a[0]) * h]); M.unshift([p[0] + (b[1] - a[1]) * h, p[1] - (b[0] - a[0]) * h]); });
      ctx.beginPath(); L.concat(M).forEach((p, i) => (i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]))); ctx.closePath(); paint();
    });
    if (tip) {
      const [e, a] = tip, H = SLIM * 1.1 + 2.2;
      ctx.save(); ctx.translate(e[0], e[1]); ctx.rotate(a); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(-TIP, H); ctx.lineTo(-TIP * 0.7, 0); ctx.lineTo(-TIP, -H); ctx.closePath(); paint(); ctx.restore();
    }
    const p0 = r.dot && pt(r.pts[0]); if (p0) { ctx.beginPath(); ctx.arc(p0[0], p0[1], DOT, 0, 2 * Math.PI); paint(); }
    ctx.restore();
  }
  const ICON = 9; // half an icon's size, px
  function drawMarker(ctx, kind, x, y, s, label, dark, left) {
    const r = ICON * s, ink = "#17262b", halo = dark ? "rgba(11,20,23,0.85)" : "rgba(255,255,255,0.95)";
    ctx.save(); ctx.translate(x, y); ctx.lineJoin = "round"; ctx.lineCap = "round";
    const both = (fn, fill, lw = 1.6) => { ctx.beginPath(); fn(); ctx.lineWidth = lw + 3; ctx.strokeStyle = halo; ctx.stroke(); if (fill) { ctx.fillStyle = fill; ctx.fill(); } ctx.lineWidth = lw; ctx.strokeStyle = ink; ctx.stroke(); };
    if (kind === "battle") { // crossed swords
      both(() => { ctx.moveTo(-r, -r); ctx.lineTo(r, r); ctx.moveTo(r, -r); ctx.lineTo(-r, r); ctx.moveTo(-r * 0.75, r * 0.15); ctx.lineTo(-r * 0.15, r * 0.75); ctx.moveTo(r * 0.75, r * 0.15); ctx.lineTo(r * 0.15, r * 0.75); }, null, 2.2);
      ctx.beginPath(); ctx.moveTo(-r, -r); ctx.lineTo(r, r); ctx.moveTo(r, -r); ctx.lineTo(-r, r); ctx.lineWidth = 2.2; ctx.strokeStyle = "#a3271f"; ctx.stroke();
    } else if (kind === "capital") {
      both(() => ctx.arc(0, 0, r * 0.6, 0, 2 * Math.PI), "#ffffff", 1.6);
      ctx.beginPath(); ctx.arc(0, 0, r * 0.28, 0, 2 * Math.PI); ctx.fillStyle = ink; ctx.fill();
    } else if (kind === "city") {
      both(() => ctx.arc(0, 0, r * 0.38, 0, 2 * Math.PI), ink, 1);
    } else if (kind === "whiteflag") {
      both(() => { ctx.moveTo(-r * 0.6, r); ctx.lineTo(-r * 0.6, -r); }, null, 1.8);
      both(() => { ctx.moveTo(-r * 0.6, -r); ctx.lineTo(r, -r * 0.7); ctx.lineTo(r * 0.75, -r * 0.1); ctx.lineTo(-r * 0.6, -r * 0.15); ctx.closePath(); }, "#ffffff", 1.4);
    } else if (kind === "radiation") {
      both(() => ctx.arc(0, 0, r, 0, 2 * Math.PI), "#f2c400", 1.4);
      ctx.fillStyle = ink;
      for (let k = 0; k < 3; k++) { const a = -Math.PI / 2 + k * 2 * Math.PI / 3; ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, r * 0.82, a - Math.PI / 6, a + Math.PI / 6); ctx.closePath(); ctx.fill(); }
      ctx.beginPath(); ctx.arc(0, 0, r * 0.26, 0, 2 * Math.PI); ctx.fillStyle = "#f2c400"; ctx.fill();
      ctx.beginPath(); ctx.arc(0, 0, r * 0.16, 0, 2 * Math.PI); ctx.fillStyle = ink; ctx.fill();
    } else if (kind === "treaty") { // a scroll
      both(() => { ctx.rect(-r * 0.75, -r, r * 1.5, r * 2); }, "#f6ecd2", 1.4);
      ctx.beginPath(); for (let k = -1; k <= 1; k++) { ctx.moveTo(-r * 0.45, k * r * 0.45); ctx.lineTo(r * 0.45, k * r * 0.45); } ctx.lineWidth = 1; ctx.strokeStyle = ink; ctx.stroke();
    } else if (kind === "crown") {
      both(() => { ctx.moveTo(-r, r * 0.6); ctx.lineTo(-r, -r * 0.5); ctx.lineTo(-r * 0.45, r * 0.05); ctx.lineTo(0, -r * 0.8); ctx.lineTo(r * 0.45, r * 0.05); ctx.lineTo(r, -r * 0.5); ctx.lineTo(r, r * 0.6); ctx.closePath(); }, "#e3b23c", 1.4);
    } else if (kind === "ship") {
      both(() => { ctx.moveTo(-r, r * 0.2); ctx.lineTo(r, r * 0.2); ctx.lineTo(r * 0.6, r * 0.8); ctx.lineTo(-r * 0.6, r * 0.8); ctx.closePath(); }, "#8a5a3b", 1.2);
      both(() => { ctx.moveTo(0, r * 0.2); ctx.lineTo(0, -r); ctx.lineTo(r * 0.7, -r * 0.1); ctx.lineTo(0, -r * 0.1); }, "#ffffff", 1.2);
    } else if (kind === "star") {
      both(() => { for (let k = 0; k < 10; k++) { const a = -Math.PI / 2 + k * Math.PI / 5, rr = k % 2 ? r * 0.45 : r; ctx.lineTo(Math.cos(a) * rr, Math.sin(a) * rr); } ctx.closePath(); }, "#e3b23c", 1.2);
    } else if (kind === "wall") {
      both(() => { ctx.rect(-r, -r * 0.6, r * 2, r * 1.2); }, "#b9b2a6", 1.4);
      ctx.beginPath(); ctx.moveTo(-r, 0); ctx.lineTo(r, 0); ctx.moveTo(0, -r * 0.6); ctx.lineTo(0, 0); ctx.moveTo(-r * 0.5, 0); ctx.lineTo(-r * 0.5, r * 0.6); ctx.moveTo(r * 0.5, 0); ctx.lineTo(r * 0.5, r * 0.6);
      ctx.lineWidth = 1; ctx.strokeStyle = ink; ctx.stroke();
    } else if (kind === "flag") { // a historical flag (label = its file in data/flags/hist/)
      const img = flagImg(label);
      if (img && img.complete && img.naturalWidth) {
        const h = r * 1.6, w = h * img.naturalWidth / img.naturalHeight;
        ctx.fillStyle = halo; ctx.fillRect(-w / 2 - 2, -h / 2 - 2, w + 4, h + 4); ctx.drawImage(img, -w / 2, -h / 2, w, h);
      }
      label = "";
    }
    ctx.restore();
    if (label) {
      ctx.font = "600 12px Barlow, system-ui, sans-serif"; ctx.textAlign = "left"; ctx.textBaseline = "middle"; ctx.lineJoin = "round";
      const lw = ctx.measureText(label).width, lx = kind === "label" ? x - lw / 2 : left ? x - ICON * s - 4 - lw : x + ICON * s + 4;
      ctx.lineWidth = 3; ctx.strokeStyle = halo; ctx.strokeText(label, lx, y);
      ctx.fillStyle = dark ? "#e4ecee" : "#17262b"; ctx.fillText(label, lx, y);
    }
  }
  const flagImgs = new Map();
  function flagImg(file) {
    if (!file) return null;
    if (!flagImgs.has(file)) { const im = new Image(); im.onload = () => GG.TimeMachine && GG.TimeMachine.api && GG.TimeMachine.api.main.requestDraw(); im.src = `data/flags/hist/${file}.webp`; flagImgs.set(file, im); }
    return flagImgs.get(file);
  }

  // ---------- taps: a piece of the story (its holder's card); anything else goes to the time machine's own card ----------
  // (states: the time machine's there, smallest first; land: the tap is on land, or within a finger's reach of it: the pieces run on out to sea)
  function tap(ll, states, land) {
    const T = S.T; if (!T || !land) return false;
    const y = storyY();
    const pieceAt = q => T.pieces.filter(p => holderAt(p.f.properties.held, y) && inBox(p.b, q) && d3.geoContains(p.f, q)).sort((a, b) => a.a - b.a)[0];
    const hit = pieceAt(ll);
    if (!hit && T.polMap.size) {
      const r = states.find(r => { const h = T.polMap.get(r.p); return h && holderAt(h, y); });
      if (r) { holderCard(holderAt(T.polMap.get(r.p), y), y, null); return true; }
    }
    if (hit) pieceCard(hit.f, y);
    return !!hit;
  }
  function pieceCard(f, y) { holderCard(holderAt(f.properties.held, y), y, f); }
  function holderCard(k, y, f) {
    const T = S.T, H = T.H[k] || { n: k }, fl = flagOf(H, y);
    const img = $("lcFlag");
    const fy = y => fmtYear(Math.floor(y)); // (a moment within a year shows as its year)
    if (fl) { img.hidden = false; img.src = `data/flags/hist/${fl}.webp`; img.alt = `Flag of ${H.n} in ${fy(y)}`; } else img.hidden = true;
    $("lcName").textContent = H.n;
    $("lcSub").textContent = f ? `${f.properties.n} · ${fy(y)}` : fy(y);
    const span = h => { const a = fy(h[0]), b = h[1] === null ? "today" : fy(h[1]); return (a === b ? a : `${a}–${b}`) + (h[2] && T.H[h[2]] ? ": " + T.H[h[2]].n : ""); };
    const rows = [];
    if (H.years) rows.push(["Years", H.years]);
    if (H.cap) rows.push(["Capital", H.cap]);
    // (a piece cut for one moment, whose own years are only that moment's, has its land's history in words: "land")
    if (f && f.properties.held.length) rows.push(["This land", f.properties.land || f.properties.held.map(span).join("; ")]);
    if (f && f.properties.from) rows.push(["Before", f.properties.from]);
    $("lcMain").innerHTML = rows.map(([a, b]) => `<dt>${escH(a)}</dt><dd>${escH(b)}</dd>`).join("") +
      `<p class="lcnote">${escH(H.note || T.note || "Borders are approximate.")}</p>`;
    // (More facts: about the flag, with its author and licence from Wikimedia Commons; only if there's something to say. Every
    // flag whose licence asks for a credit has it in credits.html)
    $("lcMore").innerHTML = H.flagNote ? `<p class="dspnote">${escH(H.flagNote)}</p>` : "";
    const box = $("lcFollow"); box.textContent = ""; box.dataset.sig = ""; // (the time machine's "Follow ...", from another card)
    if (fl && H.flagNote) flagCredits().then(c => {
      const x = c[fl];
      if (x && $("lcName").textContent === H.n) $("lcMore").insertAdjacentHTML("beforeend", `<p class="flagcredit">Flag: ${escH([x.artist && x.artist.length < 80 ? x.artist : "", x.licence].filter(Boolean).join(" · "))} (<a href="${escH(x.page)}" target="_blank" rel="noopener">Wikimedia Commons</a>)</p>`);
    });
    GG.TimeMachine.api.cardShown(!!H.flagNote);
  }
  let creditsP = null;
  const flagCredits = () => creditsP || (creditsP = getJSON("data/flags/hist/credits.json").catch(() => { creditsP = null; return {}; }));

  async function start(id, opts = {}) {
    const TM = GG.TimeMachine;
    if (!TM || !TM.active()) return false;
    let t;
    try {
      t = await TL.load(id);
      // (a story that colours today's countries has only their years: "iso", {code: [[from, to, holder]]})
      if (t.iso) { const W = await TL.world(), fs = Object.entries(t.iso).map(([k, held]) => { const f = W.get(k); return { type: "Feature", id: k, geometry: f.geometry, properties: { ...f.properties, held }, shared: f }; });
        t = { ...t, pieces: { type: "FeatureCollection", features: (t.pieces ? t.pieces.features : []).concat(fs) } }; }
    } catch (e) { TM.api.toast("This story isn't ready yet", 2600); return false; }
    stop(false);
    S.T = prep(t); S.i = S.at = 0; S.names = null; S.onExit = opts.onExit || null; S.from = opts.from || ""; // (from: "list" or "card", js/app.js; an empire's own chip gives none)
    TM.setStory({ key, paint, draw, tap, muted: t.context !== false });
    // (its name goes in the box at the top, and its sources in the time machine's credit, which folds away to the ⓘ)
    S.before = [["target", t.title], ["score", S.T.pieces.length ? "" : "Press Play, or use the arrows."], ["tmCredit", t.credit]].filter(([, x]) => x).map(([id, x]) => { const was = $(id).textContent; $(id).textContent = x; return [id, was]; });
    $("stRange").max = t.stops.length - 1;
    $("stBar").hidden = false;
    $("mapwrap").classList.add("hasst");
    TM.api.hideCard();
    pane(false);
    go(0, "jump");
    t.stops.reduce((p, s) => p.then(() => (S.T && S.T.id === t.id ? TM.preload(Math.floor(s.y)) : null)).catch(() => {}), Promise.resolve()); // (the story's years, one after another)
    if (opts.play !== false) { S.playing = true; play(true); clearTimeout(S.timer); next(S.seq, FIRST); } else play(false);
    return true;
  }
  // end the story (from ‹ Menu, the back button, or the time machine closing): back to the time machine's own slider
  function stop(callExit = true) {
    if (!S.T) return;
    clearTimeout(S.timer); S.seq++; unpulse();
    if (GG.TimeMachine && GG.TimeMachine.api) main().endMorph();
    S.T = null; S.playing = S.moving = false;
    $("stBar").hidden = true;
    $("mapwrap").classList.remove("hasst");
    S.before.forEach(([id, was]) => { $(id).textContent = was; });
    if (GG.TimeMachine && GG.TimeMachine.story) GG.TimeMachine.setStory(null);
    const f = S.onExit; S.onExit = null;
    if (callExit && f) f();
  }
  // (the card of a state tapped during a story sits above the bar, whatever its height)
  if (window.ResizeObserver) new ResizeObserver(() => { const h = $("stBar").offsetHeight; if (h) $("mapwrap").style.setProperty("--sth", h + "px"); }).observe($("stBar"));
  $("stPlay").onclick = () => S.T && play(!S.playing);
  $("stPrev").onclick = () => { if (!S.T) return; play(false); go(S.i - 1); };
  $("stNext").onclick = () => { if (!S.T) return; play(false); go(S.i + 1); };
  $("stRange").addEventListener("input", e => { if (!S.T) return; play(false); go(+e.target.value, "drag"); });
  $("stFold").onclick = () => S.T && pane(!isShort());
  $("stBrief").onclick = () => S.T && pane(false);

  TL.story = {
    start, stop,
    get on() { return !!S.T; }, get from() { return S.T ? S.from : ""; }, get data() { return S.T; }, get index() { return S.i; }, get playing() { return S.playing; },
    sailed: k => { const r = S.T && S.T.routes.find(q => q.k === k); return r ? sailed(r, storyY()) : 0; }, get sailing() { return !!S.sail; }, get shown() { return S.at; }, get moving() { return S.moving; }, get pane() { return isShort() ? "short" : "open"; }, setPane: k => pane(k === "short"), changesBetween,
    go: (i, how) => go(i, how || "jump"), play, markersNow: () => (S.T ? markersNow() : []), activeHolders: () => (S.T ? activeHolders(S.T.stops[S.i].y) : []),
  };
})();
