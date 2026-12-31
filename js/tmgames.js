// Games on the time machine's map (Empires_and_wars.md, T5): Find the empire (T5d), Who's at war? (T5a) and Pick the
// sides (T5b), which start at once; and Enemies of... (T5c), Name the empire (T5e), Which year is it? (T5g), Who ruled here?
// (T5h), Who won? (T5i), Order them (T5j), Bigger empire? (T5k), Free from whom? (T5l) and Empire capitals (T5m), with a page of settings first (js/app.js, showTqPanel: SETUP below says which it has) and up to 100 points a question. Each runs
// inside the time machine (js/timemachine.js, setGame): it sets the year, colours the states it asks about, hides the
// names and takes the taps; the slider is hidden while it plays. At the end, a review: every answer, and each on the map again.
// The wars' sides as the map's own states come from data/history/war-sides.json (tools/build_war_sides.py); the empires to
// find from data/empires.json (the 108 featured ones) and the map's biggest states; the rest from data/quizzes.json
// (tools/build_quizzes.py).
(function () {
  const GG = (window.GG = window.GG || {});
  const $ = id => document.getElementById(id);
  const TM = () => GG.TimeMachine;
  const RED = "#d64541", BLUE = "#2f6fd6", GREEN = "#2e9e5b", AMBER = "#e3a21a", PINK = "#e39a97", GREY_L = "#d5dad8", GREY_D = "#3a4548";
  const ROUND = { find: 10, war: 10, sides: 5 };
  const TITLE = { find: "Find the empire", war: "Who's at war?", sides: "Pick the sides", foes: "Enemies of…", name: "Name the empire", year: "Which year is it?",
    ruler: "Who ruled here?", won: "Who won?", order: "Order them", bigger: "Bigger empire?", free: "Free from whom?", capital: "Empire capitals" };
  // the games with settings: what they are, and which settings they have (era and region: from their questions)
  const SETUP = {
    foes: { hint: "A state comes up, and a year. Tap everyone it was at war with. A wrong tap costs 10 points.", region: true, rounds: [5, 10, 20] },
    name: { hint: "An empire is coloured in: say which it is.", region: true, answer: [["pick", "Choose from 4"], ["type", "Type the name"]], rounds: [10, 20, 50] },
    year: { hint: "A map with no names: say which year it shows. The closer you are, the more points.", rounds: [5, 10, 20] },
    ruler: { hint: "A place and a year: say who held it then.", region: true, rounds: [10, 20, 50] },
    won: { hint: "A war or a battle, and its two sides: say who won.", region: true, rounds: [10, 20, 50], what: [["all", "Both"], ["wars", "Wars"], ["battles", "Battles"]] },
    order: { hint: "Five things that happened: drag them into order, the earliest at the top.", rounds: [3, 5, 10], per: 5,
      what: [["all", "A mix"], ["events", "Events"], ["wars", "Wars"], ["battles", "Battles"], ["empires", "Empires"]] },
    bigger: { hint: "Two empires, each at its largest: say which was the bigger. Their sizes are historians' estimates.", region: true, rounds: [10, 20, 50] },
    free: { hint: "A country of today: say who it became independent from, and then in which year. Half the points for each.", region: true, rounds: [10, 20, 50] },
    capital: { hint: "An empire and a year: say what its capital was then.", region: true, answer: [["pick", "Choose from 4"], ["type", "Type the name"], ["tap", "Tap the map"]], rounds: [10, 20, 50] },
  };
  const ERAS = [["all", "All", -3000, 2024], ["ancient", "Ancient (before 500)", -3000, 499], ["medieval", "Medieval (500–1500)", 500, 1499], ["early", "1500–1800", 1500, 1799],
    ["1800s", "1800s", 1800, 1899], ["1900s", "1900 and later", 1900, 2024]];
  const MIN = 3; // (fewer questions than this: the choice is greyed out)
  const pointed = () => !!SETUP[kind]; // (points, not just right and wrong)
  let kind = null, qs = [], qi = 0, good = 0, bad = 0, q = null, done = false, wars = null, empires = null, quizzes = null;
  let cfg = null, rounds = 0, total = 0, results = [], reviewing = -1; // reviewing: the answer shown again on the map, or -1
  let picks = new Map(); // Pick the sides: state -> 1 (red side) or 2 (blue side)

  async function getJSON(u) { const r = await fetch(u); if (!r.ok) throw new Error(u + ": " + r.status); return r.json(); }
  const shuffle = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const nameOf = p => TM().index.polities[p].n.replace(/^\((.*)\)$/, "$1");
  const grey = () => (GG.isDark && GG.isDark() ? GREY_D : GREY_L);
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);

  // ---------- the questions ----------
  async function findQuestions() {
    const idx = TM().index;
    empires = empires || await getJSON("data/empires.json").catch(() => []);
    const out = [];
    for (const E of empires) {
      const y = E.peak && E.peak[1] !== undefined ? E.peak[1] : Math.round((E.years[0] + E.years[1]) / 2);
      out.push({ n: E.n, y, pol: E.pol });
    }
    // and the map's own big empires at their largest (not the groupings in brackets, nor big countries like Denmark
    // with Greenland)
    const have = new Set(out.flatMap(x => x.pol)), EMPIRE = /empire|caliphate|dynasty|khanate|khaganate|sultanate|horde|shogunate|\braj\b|kingdom of/i;
    idx.polities.forEach((P, i) => {
      if (P.peak >= 1000000 && EMPIRE.test(P.n) && !P.n.startsWith("(") && !have.has(i)) out.push({ n: P.n, y: P.peakYear, pol: [i] });
    });
    return shuffle(out);
  }
  async function warQuestions(minStates) {
    wars = wars || (await getJSON("data/history/war-sides.json")).wars;
    return shuffle(wars.filter(w => w.a.length + w.b.length >= minStates));
  }

  async function loadQuizzes() { return (quizzes = quizzes || await getJSON("data/quizzes.json")); }
  const eraOf = c => ERAS.find(e => e[0] === c.era) || ERAS[0];
  // the questions a choice gives (for Which year is it?, the stretches of years with a map that has enough on it to go by)
  function pool(k, c) {
    const [, , from, to] = eraOf(c);
    if (k === "year") return quizzes.years.filter(([a, b, n]) => n >= 10 && b >= from && a <= to);
    return quizzes[k].filter(x => x.y >= from && x.y <= to && (!SETUP[k].what || !c.what || c.what === "all" || x.t === c.what) && (!SETUP[k].region || !c.region || c.region === "world" || x.r.includes(c.region)) && (!x.e || c.answer === "tap"));
  }
  // how many questions that makes (Order them uses five things in each, Bigger empire? every pair with a clear answer)
  const howMany = (k, c) => (k === "bigger" ? pairs(pool(k, c)).length : Math.floor(pool(k, c).length / (SETUP[k].per || 1)));
  // two empires whose sizes are a quarter apart at least (they're estimates)
  const ratio = (a, b) => Math.max(a.k, b.k) / Math.min(a.k, b.k);
  const pairs = all => all.flatMap((a, i) => all.slice(i + 1).filter(b => ratio(a, b) >= 1.25).map(b => [a, b]));
  function pairQuestions(all) { // the ones shown least so far first, and not too easy while there are others
    const out = [], n = new Map(), left = shuffle(pairs(all)), cost = ([a, b]) => (n.get(a) || 0) + (n.get(b) || 0) + (ratio(a, b) > 6 ? 1.5 : 0);
    while (out.length < rounds && left.length) {
      let i = 0; for (let j = 1; j < left.length; j++) if (cost(left[j]) < cost(left[i])) i = j;
      const two = shuffle(left.splice(i, 1)[0].slice()); two.forEach(x => n.set(x, (n.get(x) || 0) + 1));
      out.push({ y: 2024, two });
    }
    return out;
  }
  async function pointQuestions() {
    await loadQuizzes();
    const all = pool(kind, cfg);
    if (kind === "order") return orderQuestions(all);
    if (kind === "bigger") return pairQuestions(all);
    // (the map of today, for a country of today: the question's own year would give the answer away)
    if (kind === "free") return shuffle(all.slice()).slice(0, rounds).map(x => ({ ...x, when: x.y, y: 2024 }));
    if (kind === "ruler") { // (a place comes up again only when every other one has)
      const n = new Map(), nth = x => { n.set(x.n, (n.get(x.n) || 0) + 1); return n.get(x.n); };
      return shuffle(all.slice()).map(x => ({ ...x, nth: nth(x) })).sort((a, b) => a.nth - b.nth).slice(0, rounds);
    }
    if (kind !== "year") return shuffle(all.slice()).slice(0, rounds).map(x => ({ ...x }));
    // years: spread along the slider, so antiquity's long stretches and the last century's short ones both come up
    const [, , from, to] = eraOf(cfg), T = TM(), out = [], left = all.map(([a, b]) => [Math.max(a, from), Math.min(b, to)]);
    while (out.length < rounds && left.length) {
      const w = left.map(([a, b]) => T.valueOf(b + 1) - T.valueOf(a)); let r = Math.random() * w.reduce((x, y) => x + y, 0), i = 0;
      while (i < w.length - 1 && r >= w[i]) r -= w[i++];
      const [a, b] = left.splice(i, 1)[0];
      out.push({ y: a + Math.floor(Math.random() * (b - a + 1)), same: [a, b] });
    }
    return out;
  }
  // Order them: five things at a time, none twice while there are others, and none so close in time that it's a toss-up
  // (three years apart at least, thirty where one began at a time not known so well: an empire, or "about")
  function orderQuestions(all) {
    const out = [], used = new Set(), loose = x => x.u || x.t === "empires", apart = (a, b) => Math.abs(a.y - b.y) >= (loose(a) || loose(b) ? 30 : 3);
    for (let r = 0; r < rounds; r++) {
      let best = [];
      for (let k = 0; k < 40 && best.length < 5; k++) {
        const five = [];
        for (const x of [...shuffle(all.filter(o => !used.has(o))), ...shuffle([...used])]) if (five.length < 5 && five.every(o => apart(o, x))) five.push(x);
        if (five.length > best.length) best = five;
      }
      if (best.length < 5) break;
      best.forEach(x => used.add(x));
      const right = best.slice().sort((a, b) => a.y - b.y); let now = shuffle(best.slice());
      if (now.every((x, i) => x === right[i])) now = [...now.slice(1), now[0]]; // (not in order already)
      out.push({ y: 2024, right, now, letters: new Map(now.map((x, i) => [x, "ABCDE"[i]])) });
    }
    return out;
  }
  // points for a year: 100 when it's right (or the map was the same), about 70 ten years out, 10 five hundred years out
  const yearPoints = d => Math.max(0, Math.round(100 - 16 * Math.log(1 + d / 1.812)));
  const years = d => `${d.toLocaleString("en-GB")} year${d === 1 ? "" : "s"}`;

  // ---------- the bar ----------
  // the top bar shows the game (and the time machine's own words again after it); the map's credit moves into the panel
  function header(on) {
    $("eyebrow").textContent = "History";
    $("target").textContent = on ? TITLE[kind] : "Time machine";
    $("score").textContent = on ? (({ order: "What came first? Pinch to zoom.", bigger: "Two empires at their largest. Pinch to zoom.", free: "A country of today. Pinch to zoom." }[kind] || "The map of the year asked. Pinch to zoom.")) : "Tap a state or empire to learn about it.";
    $("tmCredit").hidden = on;
  }
  const setScore = () => { $("tqScore").textContent = reviewing >= 0 ? `${reviewing + 1} of ${results.length}` : `${Math.min(qi + 1, rounds)} / ${rounds} · ${pointed() ? `${total} points` : `${good} right`}`; };
  function setBar(prompt, sub) {
    $("tqTitle").textContent = TITLE[kind];
    setScore();
    $("tqPrompt").innerHTML = prompt;
    $("tqSub").textContent = sub || "";
  }
  function setButtons(html) { $("tqChoices").innerHTML = html; }

  // zoom to the states (their boxes) in the part of the map the bar leaves free. home: only each one's main land, not its colonies,
  // and not those that are right round the world (Russia) or far from the first (Japan, for Germany's enemies)
  const mainLand = r => { // the box of its homeland (the British Empire: Britain), else of its largest piece
    const home = TM().homeOf(r.p), at = home && r.g.coordinates.find(p => d3.polygonContains(p[0], home));
    const size = g => { let a = 0; for (let i = 1; i < g.length; i++) a += (g[i][0] - g[i - 1][0]) * (g[i][1] + g[i - 1][1]); return Math.abs(a); };
    const g = at ? at[0] : r.g.coordinates.map(p => p[0]).reduce((a, b) => (size(b) > size(a) ? b : a)), x = g.map(c => c[0]), y = g.map(c => c[1]);
    return [[Math.min(...x), Math.min(...y)], [Math.max(...x), Math.max(...y)]];
  };
  // two: two sides' first states' homelands (of one right round the world, the part nearest to the other). When those are too
  // far apart to see together (the US and Iraq), the two states nearest to each other; if none are near, the one that isn't
  // a power with a homeland elsewhere (Britain and Argentina: Argentina)
  const twoLands = (as, bs) => {
    const of = p => { const r = TM().rows.find(x => x.p === p); return r && mainLand(r); }, mid = b => [(b[0][0] + b[1][0]) / 2, (b[0][1] + b[1][1]) / 2], far = (a, b) => d3.geoDistance(mid(a), mid(b));
    const L = [as, bs].map(g => g.map(p => ({ p, b: of(p) })).filter(x => x.b)); if (!L[0].length || !L[1].length) return [...L[0], ...L[1]].map(x => x.b);
    let [a, b] = [L[0][0], L[1][0]];
    if (far(a.b, b.b) > 1.35) for (const x of L[0]) for (const y of L[1]) if (far(x.b, y.b) < far(a.b, b.b)) [a, b] = [x, y];
    const A = a.b, B = b.b; if (far(A, B) > 1.35) return [TM().homeOf(a.p) ? B : A];
    const cut = (box, o) => {
      if (box[1][0] - box[0][0] <= 70) return box;
      const c = [(o[0][0] + o[1][0]) / 2, (o[0][1] + o[1][1]) / 2], x = Math.max(box[0][0], Math.min(box[1][0], c[0])), y = Math.max(box[0][1], Math.min(box[1][1], c[1]));
      return [[Math.max(box[0][0], x - 15), Math.max(box[0][1], y - 8)], [Math.min(box[1][0], x + 15), Math.min(box[1][1], y + 8)]];
    };
    return [cut(A, B), cut(B, A)];
  };
  function lookAtStates(ps, home, two) {
    let boxes = ps.flatMap(p => TM().rows.filter(r => r.p === p).map(r => (home ? mainLand(r) : r.b)));
    if (two) boxes = twoLands(...two);
    else if (home && boxes.length) {
      const size = b => b[1][0] - b[0][0], mid = b => [(b[0][0] + b[1][0]) / 2, (b[0][1] + b[1][1]) / 2], near = boxes.filter(b => size(b) <= 70), from = near[0];
      if (from) boxes = near.filter(b => d3.geoDistance(mid(from), mid(b)) < 0.8);
    }
    lookAtBoxes(boxes);
  }
  function lookAtBoxes(boxes) {
    let w = 180, s = 90, e = -180, n = -90, any = false;
    for (const b of boxes) {
      any = true;
      if (b[0][0] > b[1][0]) { w = -180; e = 180; } else { w = Math.min(w, b[0][0]); e = Math.max(e, b[1][0]); }
      s = Math.min(s, b[0][1]); n = Math.max(n, b[1][1]);
    }
    if (!any) return;
    const m = TM().api.main, mid = (s + n) / 2, cos = Math.max(0.2, Math.cos(mid * Math.PI / 180)), f = m.mode === "flat" ? 1 / cos : 1;
    const foot = Math.max(60, m.canvas.getBoundingClientRect().bottom - $("tqBar").getBoundingClientRect().top + 6), side = Math.min(m.w, m.h), H = Math.max(90, m.h - foot - 8);
    const wide = Math.max(14 / cos, (e - w) * 1.35), high = Math.max(14, (n - s) * 1.35);
    const ppd = Math.max(side * 0.9 / 300, Math.min(m.w / (wide * cos * f), H / (high * f)));
    m.lookAt((w + e) / 2, Math.max(-80, Math.min(80, mid - (m.mode === "flat" ? (foot - 8) / 2 / (ppd * f) : Math.min(tilt((foot - 8) / 2, ppd), Math.max(0, 65 - (n - s) / 2))))), side * 0.9 / ppd, true);
  }
  // zoom to an empire's lands, its small far-off pieces left out but a place (its capital) always in it: round the world, the
  // globe turned to the middle of them
  function lookAtLands(ps, ll) {
    const all = TM().rows.filter(r => ps.includes(r.p)).flatMap(r => r.g.coordinates).map(p => ({ p, a: d3.geoArea({ type: "Polygon", coordinates: [p[0]] }) }));
    all.forEach(x => { if (x.a > 2 * Math.PI) x.a = 4 * Math.PI - x.a; }); // (a ring wound the other way: the rest of the world)
    const sum = d3.sum(all, x => x.a), big = all.filter(x => x.a >= sum * 0.02).map(x => { const X = x.p[0].map(c => c[0]), Y = x.p[0].map(c => c[1]); return { a: x.a, b: [[d3.min(X), d3.min(Y)], [d3.max(X), d3.max(Y)]] }; });
    const boxes = [...big.map(x => x.b), ...(ll ? [[ll, ll]] : [])], w = d3.min(boxes, b => b[0][0]), e = d3.max(boxes, b => b[1][0]);
    if (e - w < 130) return lookAtBoxes(boxes);
    const rad = Math.PI / 180, v = [0, 0, 0]; for (const { a, b } of big) { const x = (b[0][0] + b[1][0]) / 2 * rad, y = (b[0][1] + b[1][1]) / 2 * rad; v[0] += a * Math.cos(y) * Math.cos(x); v[1] += a * Math.cos(y) * Math.sin(x); v[2] += a * Math.sin(y); }
    let mid = [Math.atan2(v[1], v[0]) / rad, Math.atan2(v[2], Math.hypot(v[0], v[1])) / rad];
    const far = ll ? d3.geoDistance(mid, ll) / rad : 0; if (far > 60) mid = d3.geoInterpolate(mid, ll)((far - 60) / far);
    // (where the bar covers much of a phone's map, the globe is a little larger, with the middle of them above the bar)
    const m = TM().api.main, foot = m.canvas.getBoundingClientRect().bottom - $("tqBar").getBoundingClientRect().top + 6, side = Math.min(m.w, m.h), lat = Math.max(-30, Math.min(45, mid[1]));
    if (m.mode === "flat" || foot < m.h * 0.35) return m.lookAt(mid[0], lat - 8, 300, true);
    const ppd = Math.max(side * 0.5, m.h * 0.36) * Math.PI / 180; m.lookAt(mid[0], lat - tilt(foot / 2, ppd), side * 0.9 / ppd, true);
  }
  // how far the globe turns for a place to move up the screen by so many pixels
  const tilt = (px, ppd) => Math.asin(Math.min(0.6, px * Math.PI / 180 / ppd)) * 180 / Math.PI;
  // the world with Order them's pins. Its list covers half a phone's map, the globe's middle with it: so there the globe is
  // drawn larger, turned to where most of the pins are, with that part in the space above the list
  function lookAtPins() {
    const m = TM().api.main, foot = m.canvas.getBoundingClientRect().bottom - $("tqBar").getBoundingClientRect().top + 6, side = Math.min(m.w, m.h), pins = q.right.filter(x => x.ll).map(x => x.ll);
    if (foot < m.h * 0.35) return m.lookAt(15, 25, 300, true);
    if (m.mode === "flat") return m.lookAt(15, -80, 300, true);
    const R = Math.max(side * 0.6, m.h * 0.45), ppd = R * Math.PI / 180, near = lon => pins.filter(p => Math.abs(((p[0] - lon + 540) % 360) - 180) < 48);
    const lon = d3.range(-180, 180, 10).map(l => [l, near(l).length - Math.abs(l - 15) / 1000]).reduce((a, b) => (b[1] > a[1] ? b : a))[0], seen = near(lon);
    const lat = Math.max(5, Math.min(40, seen.length ? d3.mean(seen, p => p[1]) : 25));
    m.lookAt(seen.length ? d3.mean(seen, p => p[0] + (p[0] - lon > 180 ? -360 : p[0] - lon < -180 ? 360 : 0)) : 15, lat - tilt(foot / 2, ppd), side * 0.9 / ppd, true);
  }

  // zoom to a place, in the middle of the map that the bar leaves free
  function lookAtPlace(ll, span) {
    const v = TM().api.main, bar = Math.max(60, v.canvas.getBoundingClientRect().bottom - $("tqBar").getBoundingClientRect().top + 6);
    v.lookAt(ll[0], Math.max(-80, ll[1] - bar / 2 / v.h * span * (v.h / Math.min(v.w, v.h))), span, true);
  }
  // pins: the place asked about, or Order them's five (a letter each, then its year)
  function pin(ctx, pt, main, dark, ll, text, small, colour) {
    const p = pt(ll); if (!p || p[0] < -4 || p[0] > main.w + 4) return;
    const [x, y] = p; ctx.save();
    ctx.beginPath(); ctx.arc(x, y, small ? 5 : 6, 0, 2 * Math.PI); ctx.fillStyle = colour || "#d3352b"; ctx.fill(); ctx.lineWidth = 2; ctx.strokeStyle = "#fff"; ctx.stroke();
    ctx.font = `700 ${small ? 13 : 14}px Barlow, system-ui, sans-serif`; ctx.textAlign = "center"; ctx.textBaseline = "middle";
    const w = ctx.measureText(text).width / 2, tx = Math.max(w + 8, Math.min(main.w - w - 8, x)), ty = y - 18;
    ctx.fillStyle = dark ? "rgba(11,20,23,.88)" : "rgba(255,255,255,.92)"; ctx.beginPath(); (ctx.roundRect || ctx.rect).call(ctx, tx - w - 6, ty - 10, 2 * w + 12, 20, 6); ctx.fill();
    ctx.fillStyle = dark ? "#e4ecee" : "#17262b"; ctx.fillText(text, tx, ty + 0.5); ctx.restore();
  }
  const landOf = i => TM().api.geo().byIso[i]; // (a country of today: its shape is c.feature, its middle c.anchor)
  function draw(ctx, pt, main, dark, path) {
    if (!q) return;
    if (kind === "free") {
      const c = landOf(q.i);
      ctx.save(); ctx.beginPath(); path(c.feature); ctx.lineJoin = "round";
      if (!done) { ctx.fillStyle = RED; ctx.fill(); }
      ctx.lineWidth = done ? 4 : 2.5; ctx.strokeStyle = "#fff"; ctx.stroke(); ctx.lineWidth = done ? 2 : 1; ctx.strokeStyle = "#a02620"; ctx.stroke(); ctx.restore();
      // (its name by a pin, if it's too small to see)
      const a = pt(c.anchor), b = pt([c.anchor[0], c.anchor[1] + c.sizeDeg * (c.anchor[1] > 0 ? -1 : 1)]);
      if (a && (!b || Math.hypot(a[0] - b[0], a[1] - b[1]) < 16)) pin(ctx, pt, main, dark, c.anchor, cap(q.n));
    }
    if (kind === "bigger" && !q.at) q.two.forEach((x, i) => pin(ctx, pt, main, dark, x.ll, x.n, true, i ? BLUE : RED));
    if (kind === "capital") {
      if (q.guessAt) {
        const a = pt(q.ll), b = pt(q.guessAt);
        if (done && a && b) { ctx.save(); ctx.beginPath(); path({ type: "LineString", coordinates: [q.guessAt, q.ll] }); ctx.setLineDash([5, 4]); ctx.lineWidth = 2; ctx.strokeStyle = dark ? "#e4ecee" : "#17262b"; ctx.stroke(); ctx.restore(); }
        pin(ctx, pt, main, dark, q.guessAt, done ? "You" : "Here?", true, BLUE);
      }
      if (done) pin(ctx, pt, main, dark, q.ll, q.a);
    }
    if (kind === "ruler" || (kind === "won" && q.ll)) pin(ctx, pt, main, dark, q.ll, done || !q.ask ? q.n : "Here");
    if (kind === "order") {
      if (q.at) { if (q.at.ll) pin(ctx, pt, main, dark, q.at.ll, said(q.at)); }
      else for (const x of q.right) if (x.ll) pin(ctx, pt, main, dark, x.ll, done ? said(x) : q.letters.get(x), true);
    }
  }

  // ---------- one question ----------
  async function ask() {
    if (qi >= rounds || !qs.length) return finish();
    done = false; picks = new Map(); q = null;
    // the question is set once its year is on the map (a tap before then counts for nothing)
    const c = qs.shift(), playing = kind;
    await TM().setYear(c.y);
    if (kind !== playing) return; // (stopped while its map loaded)
    if (pointed()) { q = c; askPoints(); TM().api.main.requestDraw(); return; }
    const T = TM(), here = new Set(T.rows.map(r => r.p));
    if (kind === "find") {
      if (!c.pol.some(p => here.has(p))) return ask(); // (not on the map that year)
      q = c;
      T.api.main.lookAt(15, 25, 300, true);
      setBar(`Find <b>${esc(q.n)}</b>`, `in ${T.fmtYear(q.y)} · tap it on the map`);
      setButtons(`<button class="chip" type="button" id="tqSkip">Show me</button>`);
      $("tqSkip").onclick = () => reveal(false);
    } else {
      q = { ...c, a: c.a.filter(p => here.has(p)), b: c.b.filter(p => here.has(p)) }; // (a copy: the list is used again)
      if (!q.a.length || !q.b.length) return ask();
      lookAtStates([...q.a, ...q.b]);
      if (kind === "war") {
        // the war and three others from about the same time
        const near = wars.filter(w => w.id !== q.id && w.n !== q.n).sort((x, y) => Math.abs(x.y - q.y) - Math.abs(y.y - q.y)).slice(0, 8);
        q.choices = shuffle([q, ...shuffle(near).slice(0, 3)]);  // (q itself: choose() compares with it)
        setBar(`<span class="tqdot" style="background:${RED}"></span>${esc(nameOf(q.a[0]))} <i>and</i> <span class="tqdot" style="background:${BLUE}"></span>${esc(nameOf(q.b[0]))}`,
          `${T.fmtYear(q.y)} · which war were they fighting?`);
        setButtons(q.choices.map((w, i) => `<button class="chip tqc" type="button" data-i="${i}">${esc(w.n)}</button>`).join(""));
        document.querySelectorAll("#tqChoices .tqc").forEach(b => (b.onclick = () => choose(+b.dataset.i, b)));
      } else {
        // one state on each side is coloured to start with; tap the rest: once red, twice blue, three times neither
        picks.set(q.a[0], 1); picks.set(q.b[0], 2);
        const left = q.a.length + q.b.length - 2;
        setBar(`<b>${esc(q.n)}</b>, ${T.fmtYear(q.y)}`,
          `${nameOf(q.a[0])} is red and ${nameOf(q.b[0])} blue. Colour the ${left} other${left === 1 ? "" : "s"} in the war: tap once for red, twice for blue.`);
        setButtons(`<button class="chip on" type="button" id="tqCheck">Check</button>`);
        $("tqCheck").onclick = check;
      }
    }
    T.api.main.requestDraw();
  }

  // ---------- Enemies of..., Name the empire, Which year is it? ----------
  function askPoints() {
    const T = TM();
    if (kind === "foes") {
      q.got = new Set(); q.also = new Set(); q.wrong = new Set(); // (which enemies are found; the other states tapped)
      setBar(`Enemies of <span class="tqdot" style="background:${BLUE}"></span><b>${esc(q.n)}</b>, ${T.fmtYear(q.y)}`, `Tap everyone it was at war with: ${q.f.length} to find.`);
      setButtons(`<button class="chip" type="button" id="tqGive">Show the rest</button>`);
      $("tqGive").onclick = foesDone;
      lookAtStates([q.p[0], ...q.f.map(f => f[0])], true);
    } else if (kind === "name") {
      setBar(`<span class="tqdot" style="background:${RED}"></span><b>Which empire is this?</b>`, `${T.fmtYear(q.y)}`);
      // (three others from near it: the same part of the world first, then the same time)
      const near = o => Math.abs(o.y - q.y) + (o.r.some(r => q.r.includes(r)) ? 0 : 700);
      pickOrType(q.n, q.a, () => quizzes.name.filter(o => o.n !== q.n).sort((a, b) => near(a) - near(b)).slice(0, 8).map(o => o.n), "The empire's name");
      lookAtStates(q.p);
    } else if (kind === "capital") {
      setBar(`<span class="tqdot" style="background:${RED}"></span><b>${esc(q.n)}</b>, ${T.fmtYear(q.y)}`, cfg.answer === "tap" ? "Tap where its capital was then. The nearer, the more points." : "What was its capital then?");
      if (cfg.answer === "tap") {
        setButtons('<button class="chip on" type="button" id="tqHere" disabled>It was here</button><button class="chip" type="button" id="tqSkip">Don\'t know</button>');
        $("tqHere").onclick = () => placed(q.guessAt); $("tqSkip").onclick = () => placed(null);
      } else pickOrType(q.a, q.b, () => q.c, "The capital's name");
      lookAtLands(q.p, q.ll);
    } else if (kind === "free") {
      const four = shuffle([q.a, ...shuffle(q.c.slice()).slice(0, 3)]);
      setBar(`Who did <b>${esc(q.n)}</b> become independent from?`, "Then: in which year?");
      setButtons(four.map((n, i) => `<button class="chip tqc" type="button" data-i="${i}">${esc(cap(n))}</button>`).join(""));
      document.querySelectorAll("#tqChoices .tqc").forEach((b, i) => (b.onclick = () => freedFrom(four[i])));
      lookAtLand(1);
    } else if (kind === "bigger") {
      setBar("<b>Which was bigger?</b>", "Each at its largest.");
      setButtons(q.two.map((x, i) => `<button class="chip tqc" type="button" data-i="${i}"><span class="tqdot" style="background:${i ? BLUE : RED}"></span>${esc(x.n)}, ${T.fmtYear(x.y)}</button>`).join(""));
      document.querySelectorAll("#tqChoices .tqc").forEach((b, i) => (b.onclick = () => sized(i)));
      lookAtTwo();
    } else if (kind === "ruler") {
      const four = shuffle([q.a, ...shuffle(q.c.slice()).slice(0, 3)]);
      setBar(`Who ruled <b>${esc(q.n)}</b>?`, T.fmtYear(q.y));
      setButtons(four.map((n, i) => `<button class="chip tqc" type="button" data-i="${i}">${esc(n)}</button>`).join(""));
      document.querySelectorAll("#tqChoices .tqc").forEach((b, i) => (b.onclick = () => ruled(four[i] === q.a, four[i])));
      lookAtPlace(q.ll, 40);
    } else if (kind === "won") {
      q.flip = Math.random() < 0.5; // (which side is said first, and red)
      const [i, j] = q.flip ? [1, 0] : [0, 1], dot = c => (q.p ? `<span class="tqdot" style="background:${c}"></span>` : "");
      setBar(`<b>${esc(q.ask || q.n)}</b>`, `${q.d || T.fmtYear(q.y)} · who won?`);
      setButtons([[i, RED], [j, BLUE]].map(([s, c]) => `<button class="chip tqc" type="button" data-w="${s}">${dot(c)}${esc(cap(q.s[s]))}</button>`).join("") + '<button class="chip tqc" type="button" data-w="-1">Neither side</button>');
      document.querySelectorAll("#tqChoices .tqc").forEach(b => (b.onclick = () => winner(+b.dataset.w)));
      if (q.p) lookAtStates(q.p.flat(), true, q.p); else lookAtPlace(q.ll, 40);
    } else if (kind === "order") {
      setBar("<b>Put these in order</b>", "Earliest at the top: drag them, or use the arrows.");
      setButtons(""); rows(); lookAtPins();
    } else {
      const [, , from, to] = eraOf(cfg), v0 = T.valueOf(from), v1 = T.valueOf(to);
      const at = v => T.yearOf(v0 + (v1 - v0) * v / 1000), back = y => 1000 * (T.valueOf(y) - v0) / (v1 - v0);
      q.guess = Math.max(from, Math.min(to, at(500)));
      setBar("<b>Which year is it?</b>", "Slide to the year this map shows.");
      yearSlider(from, to, at, back, y => `It's ${T.fmtYear(y)}`, yearSaid, '<button class="chip" type="button" id="tqHint">Hint (half points)</button>');
      $("tqHint").onclick = () => { // the largest state's name
        const r = T.rows.find(x => !T.index.polities[x.p].n.startsWith("(")); q.hint = r.p; $("tqHint").disabled = true;
        $("tqSub").innerHTML = `<span class="tqdot" style="background:${RED}"></span>The largest state: ${esc(nameOf(r.p))}.`; T.api.main.requestDraw();
      };
      T.api.main.lookAt(15, 25, 300, true);
    }
  }
  // a slider for a year (q.guess), with a step each way and a button that says it. at, back: from the slider's 0–1000 to a year, and back
  function yearSlider(from, to, at, back, words, say, more = "") {
    const T = TM();
    setButtons(`<div class="tqyear"><button class="btn tlstep" id="tqDown" type="button" aria-label="A year earlier">‹</button><input type="range" id="tqRange" min="0" max="1000" step="1" value="500" aria-label="Year"><button class="btn tlstep" id="tqUp" type="button" aria-label="A year later">›</button></div>
        <button class="chip on" type="button" id="tqSay"></button>${more}`);
    const show = () => { $("tqSay").textContent = words(q.guess); $("tqRange").setAttribute("aria-valuetext", T.fmtYear(q.guess)); };
    const by = d => { q.guess = Math.max(from, Math.min(to, q.guess + d)); if (q.guess === 0) q.guess = d; $("tqRange").value = back(q.guess); show(); }; // (there was no year 0)
    $("tqRange").oninput = () => { q.guess = at(+$("tqRange").value) || 1; show(); };
    $("tqDown").onclick = () => by(-1); $("tqUp").onclick = () => by(1); $("tqSay").onclick = say;
    show();
  }
  // a name to type, or to pick from four. others: the wrong ones, three of which come up
  function pickOrType(right, also, others, label) {
    if (cfg.answer === "type") {
      setButtons(`<input class="tqtype" id="tqType" type="text" placeholder="Type its name" aria-label="${label}" autocomplete="off" autocapitalize="words" spellcheck="false"><button class="chip" type="button" id="tqSkip">Don't know</button>`);
      const c = { name: right, names: [right, ...also] };
      $("tqType").oninput = () => { if (done) return; const m = GG.nameMatches(c, $("tqType").value); if (m) { const said = $("tqType").value.trim(); $("tqType").blur(); named(right, true, m.exact ? "" : said); } };
      $("tqSkip").onclick = () => named(right, false, "");
      return;
    }
    const four = shuffle([right, ...shuffle(others().slice()).slice(0, 3)]);
    setButtons(four.map((n, i) => `<button class="chip tqc" type="button" data-i="${i}">${esc(n)}</button>`).join(""));
    document.querySelectorAll("#tqChoices .tqc").forEach((b, i) => (b.onclick = () => named(right, four[i] === right, four[i], b)));
  }
  const cap = s => s[0].toUpperCase() + s.slice(1);
  // an answer picked from a few: the right one goes green, a wrong one red, and they stay on show
  function mark(isRight, isPicked) {
    const all = [...$("tqChoices").querySelectorAll(".tqc")];
    all.forEach(b => { b.disabled = true; if (isRight(b)) b.classList.add("right"); else if (isPicked(b)) b.classList.add("wrong"); });
    return all.map(b => b.outerHTML).join("");
  }
  function ruled(right, said) {
    if (done) return;
    const kept = mark(b => b.textContent === q.a, b => b.textContent === said);
    q.said = right ? "Right" : `You said ${said}`;
    answered(right, `${right ? "Right" : "It was"}: ${q.full || q.a}. ${q.l}`, right ? 100 : 0);
    $("tqChoices").insertAdjacentHTML("afterbegin", kept);
  }
  function winner(w) {
    if (done) return;
    const won = q.w === null ? -1 : q.w, right = w === won, kept = mark(b => +b.dataset.w === won, b => +b.dataset.w === w), who = won < 0 ? "Neither side won" : `${cap(q.s[won])} won`;
    q.said = right ? "Right" : `You said ${w < 0 ? "neither side" : q.s[w]}`;
    answered(right, `${right ? "Right: " + (won < 0 ? "neither side won" : `${q.s[won]} won`) : who}. ${q.ask ? `${/^(Norman|Spanish|Umayyad) conquest|^Battle|^Fall|^Siege|^Greek|^Wars/.test(q.n) ? "The " : ""}${q.n}. ` : ""}${q.l}`, right ? 100 : 0);
    $("tqChoices").insertAdjacentHTML("afterbegin", kept);
  }

  // ---------- Order them ----------
  // a thing's year in words
  const said = x => `${x.u ? "about " : ""}${TM().fmtYear(x.y)}`;
  // the five rows. Before the answer they move: dragged, or with the arrows. After it they're in the right order, with their
  // years, and a tap shows each on the map of its time
  function rows() {
    const list = done ? q.right : q.now;
    let ol = $("tqOrder");
    if (!ol) {
      setButtons(`<ol class="tqorder" id="tqOrder"></ol>${done ? "" : '<button class="chip on" type="button" id="tqCheck">Check</button>'}`);
      ol = $("tqOrder"); if (!done) $("tqCheck").onclick = ordered;
    }
    ol.classList.toggle("done", done);
    ol.innerHTML = list.map((x, i) => (done
      ? `<li><button type="button" class="tqrow ${q.now[i] === x ? "right" : "wrong"}${q.at === x ? " on" : ""}" data-i="${i}"><b>${esc(x.d && x.t !== "battles" ? x.d : said(x))}</b><span>${esc(x.n)}</span><i aria-hidden="true">${q.now[i] === x ? "✓" : "✕"}</i><em class="tqsr">${q.now[i] === x ? "right place" : `you had it ${["first", "second", "third", "fourth", "last"][q.now.indexOf(x)]}`}</em></button></li>`
      : `<li class="tqrow" data-i="${i}"><b class="tqlet">${q.letters.get(x)}</b><span>${esc(x.n)}</span><button type="button" class="tqmv" data-d="-1" aria-label="Move up: ${esc(x.n)}"${i ? "" : " disabled"}>▲</button><button type="button" class="tqmv" data-d="1" aria-label="Move down: ${esc(x.n)}"${i < 4 ? "" : " disabled"}>▼</button></li>`)).join("");
    if (done) ol.querySelectorAll("button").forEach((b, i) => (b.onclick = () => showThing(q.at === q.right[i] ? null : q.right[i])));
    else {
      ol.querySelectorAll(".tqmv").forEach(b => (b.onclick = () => { const i = +b.closest("li").dataset.i, d = +b.dataset.d; move(i, i + d); const again = $("tqOrder").children[i + d].querySelector(`[data-d="${d}"]`); (again.disabled ? $("tqOrder").children[i + d].querySelector(".tqmv:not(:disabled)") : again).focus({ preventScroll: true }); }));
      ol.onpointerdown = drag;
    }
  }
  function move(i, j) { if (done || j < 0 || j > 4) return; q.now.splice(j, 0, ...q.now.splice(i, 1)); rows(); }
  function drag(e) {
    const li = e.target.closest("li"); if (!li || done || e.target.closest(".tqmv") || (e.button || 0) > 0) return;
    e.preventDefault();
    const ol = $("tqOrder"), all = [...ol.children], from = all.indexOf(li), tops = all.map(x => x.offsetTop), step = tops[1] - tops[0], y0 = e.clientY; let to = from;
    li.classList.add("held"); try { li.setPointerCapture(e.pointerId); } catch (x) { /* (a made-up event) */ }
    const go = ev => {
      const dy = Math.max(tops[0] - tops[from], Math.min(tops[4] - tops[from], ev.clientY - y0));
      li.style.transform = `translateY(${dy}px)`; to = Math.max(0, Math.min(4, Math.round(from + dy / step)));
      all.forEach((x, i) => { if (x !== li) x.style.transform = i > from && i <= to ? `translateY(${-step}px)` : i < from && i >= to ? `translateY(${step}px)` : ""; });
    };
    const end = ev => {
      li.removeEventListener("pointermove", go); li.removeEventListener("pointerup", end); li.removeEventListener("pointercancel", end);
      if (!$("tqOrder") || done) return;
      if (ev.type === "pointerup" && to !== from) move(from, to); else rows();
    };
    li.addEventListener("pointermove", go); li.addEventListener("pointerup", end); li.addEventListener("pointercancel", end);
  }
  function ordered() {
    if (done) return;
    let pairs = 0; for (let i = 0; i < 5; i++) for (let j = i + 1; j < 5; j++) if (q.now[i].y < q.now[j].y) pairs++;
    const right = pairs === 10; q.said = right ? "All in order" : `${pairs} of 10 pairs in order`;
    answered(right, `${right ? "All in order!" : `${q.said}.`} Tap one to see it on the map.`, pairs * 10);
    keepRows();
  }
  // (the rows, above whatever buttons the bar has now)
  function keepRows() { $("tqChoices").insertAdjacentHTML("afterbegin", '<ol class="tqorder" id="tqOrder"></ol>'); rows(); }
  // one of the five on the map of its time (null: the world again, with all of them)
  async function showThing(x) {
    const was = q; q.at = x; rows();
    await TM().setYear(x ? x.m || x.y : was.y);
    if (q !== was || q.at !== x) return;
    if (!x) lookAtPins();
    else if (x.ll) lookAtPlace(x.ll, 40);
    else if (x.p[1].length) lookAtStates(x.p.flat(), true, x.p);
    else lookAtStates(x.p[0]);
    TM().api.main.requestDraw();
  }

  function named(name, right, said, btn) {
    if (done) return;
    const kept = $("tqChoices").querySelectorAll(".tqc");
    kept.forEach(b => { b.disabled = true; if (b.textContent === name) b.classList.add("right"); });
    if (btn && !right) btn.classList.add("wrong");
    const marked = [...kept].map(b => b.outerHTML).join("");
    q.said = right ? "Right" : said ? `You said ${said}` : "Not named";
    answered(right, `${right ? "Right" : "It was"}: ${name}${right && !btn && said ? ` (you typed “${said}”)` : ""}. ${q.l}`, right ? 100 : 0);
    if (marked) $("tqChoices").insertAdjacentHTML("afterbegin", marked);
  }
  // ---------- Empire capitals, on the map ----------
  // points for a tap: 100 within 75 km of the place, about 55 at 300, none from 1,500
  const nearPoints = km => (km <= 75 ? 100 : Math.max(0, Math.round(100 * (1 - Math.log(km / 75) / Math.log(20)))));
  function placed(ll) {
    if (done) return;
    const km = ll ? d3.geoDistance(ll, q.ll) * 6371 : null, s = ll ? nearPoints(km) : 0, near = km !== null && km <= 75, far = km === null ? "" : `${(km < 100 ? Math.round(km) : Math.round(km / 10) * 10).toLocaleString("en-GB")} km`;
    q.said = near ? "Right" : ll ? `${far} away` : "Not placed";
    answered(near, `${near ? "Right:" : "It was"} ${q.a}${ll && !near ? `, ${far} from where you tapped` : ""}. ${q.l}`, s);
  }

  // ---------- Free from whom? ----------
  // the map on the country: all of it, and the more around it the smaller it is
  function lookAtLand(wide) {
    const c = landOf(q.i); lookAtPlace(c.anchor, Math.min(95, Math.max(35, c.sizeDeg * 2.6) * wide));
  }
  function freedFrom(who) {
    if (done || q.who) return;
    q.who = who; const ok = who === q.a, [, , a, b] = eraOf(cfg), from = Math.max(1770, a), to = Math.min(2015, b), kept = mark(x => x.textContent === cap(q.a), x => x.textContent === cap(who));
    q.guess = Math.round((from + to) / 2);
    setBar(`When did <b>${esc(q.n)}</b> become independent?`, "");
    $("tqSub").innerHTML = `<b class="tqpts ${ok ? "good" : ""}">+${ok ? 50 : 0}</b> ${ok ? "Right" : "It was"}: from ${esc(q.a)}. Now the year.`;
    yearSlider(from, to, v => Math.round(from + (to - from) * v / 1000), y => 1000 * (y - from) / (to - from), y => `In ${y}`, freedIn);
    q.kept = kept; TM().api.main.requestDraw();
  }
  async function freedIn() {
    if (done) return;
    const off = Math.min(...[q.when, ...(q.also || [])].map(y => Math.abs(y - q.guess))), ok = q.who === q.a, s = Math.max(0, Math.round(50 - 2.5 * off));
    q.said = `${ok ? "Right who" : `You said ${q.who}`}, ${off ? `${years(off)} out` : "right year"}`;
    answered(ok && !off, `${ok ? "From" : "It was from"} ${q.a}, in ${q.when}. ${off ? `You said ${q.guess}: ${years(off)} out. ` : q.guess === q.when ? "" : `${q.guess} counts as right too. `}${q.l}`, (ok ? 50 : 0) + s);
    $("tqChoices").insertAdjacentHTML("afterbegin", q.kept);
    const was = q; await TM().setYear(q.m); if (q === was) lookAtLand(1.3);
  }

  // ---------- Bigger empire? ----------
  // both of them on the globe if they can be
  function lookAtTwo() { const [a, b] = q.two.map(x => x.ll), m = d3.geoInterpolate(a, b)(0.5); TM().api.main.lookAt(m[0], Math.max(-30, Math.min(45, m[1])) - 8, 300, true); }
  const area = k => (k >= 1 ? `${k >= 10 ? Math.round(k) : +k.toFixed(1)} million km²` : `${(Math.round(k * 100) * 10000).toLocaleString("en-GB")} km²`);
  function sized(i) {
    if (done) return;
    const [a, b] = q.two, big = a.k > b.k ? 0 : 1, right = i === big, r = ratio(a, b);
    q.big = big; q.said = right ? "Right" : `You said ${q.two[i].n}`;
    answered(right, `${right ? "Right" : "It was the other one"}: ${q.two[big].n}, about ${r >= 10 ? Math.round(r) : +r.toFixed(1)} times the size. Tap one to see it.`);
    sizes(); showSize(q.two[big]);
  }
  // the two, with their sizes: a tap shows each at its largest
  function sizes() {
    let ol = $("tqOrder"); if (!ol) { $("tqChoices").insertAdjacentHTML("afterbegin", '<ol class="tqorder done" id="tqOrder"></ol>'); ol = $("tqOrder"); }
    ol.innerHTML = q.two.map((x, i) => `<li><button type="button" class="tqrow ${i === q.big ? "right" : ""}${q.at === x ? " on" : ""}"><b>${area(x.k)}</b><span><span class="tqdot" style="background:${i ? BLUE : RED}"></span>${esc(x.n)}, ${TM().fmtYear(x.y)}</span></button></li>`).join("");
    ol.querySelectorAll("button").forEach((b, i) => (b.onclick = () => showSize(q.two[i])));
  }
  async function showSize(x) {
    const was = q; q.at = x; sizes();
    await TM().setYear(x.m); if (q !== was || q.at !== x) return;
    lookAtLands(x.p); TM().api.main.requestDraw();
  }

  function foesTap(hits) {
    // the smallest state under the finger that means something here, else the smallest
    const which = r => q.f.findIndex(f => f.includes(r.p)), r = hits.find(h => which(h) >= 0 || q.a.includes(h.p) || q.p.includes(h.p)) || hits[0]; if (!r) return;
    const i = which(r), say = t => { $("tqSub").textContent = t; }, left = () => `${q.got.size} of ${q.f.length} found.`;
    if (i >= 0) {
      if (q.got.has(i)) return;
      q.got.add(i);
      if (q.got.size === q.f.length) return foesDone();
      say(`Right: ${nameOf(q.f[i][0])}. ${left()}`);
    } else if (q.p.includes(r.p)) say(`That's ${q.n} itself. ${left()}`);
    else if (q.a.includes(r.p)) { q.also.add(r.p); say(`${nameOf(r.p)} was in it too, but isn't one of the ${q.f.length} asked for. ${left()}`); }
    else if (!q.wrong.has(r.p)) { q.wrong.add(r.p); say(`${nameOf(r.p)} isn't one of them: 10 points off. ${left()}`); }
    TM().api.main.requestDraw();
  }
  function foesDone() {
    if (done) return;
    const names = f => f.map(x => nameOf(x[0])).join(", "), got = q.f.filter((_, i) => q.got.has(i)), missed = q.f.filter((_, i) => !q.got.has(i));
    q.said = `${got.length} of ${q.f.length} found${q.wrong.size ? `, ${q.wrong.size} wrong` : ""}`;
    answered(!missed.length && !q.wrong.size, `${missed.length ? `${q.said}. Missed (yellow): ${names(missed)}.` : `All ${q.f.length} found${q.wrong.size ? `, ${q.wrong.size} wrong` : ""}: ${names(got)}.`} ${q.w}. ${q.l}`,
      Math.max(0, Math.round(100 * got.length / q.f.length) - 10 * q.wrong.size));
  }
  function yearSaid() {
    if (done) return;
    const [a, b] = q.same, T = TM(), g = q.guess, off = g < a ? a - g - (g < 0 && a > 0 ? 1 : 0) : g > b ? g - b - (b < 0 && g > 0 ? 1 : 0) : 0;
    let s = yearPoints(off); if (q.hint !== undefined) s = Math.round(s / 2);
    q.said = off ? `You said ${T.fmtYear(g)}: ${years(off)} out${q.hint !== undefined ? " (hint)" : ""}` : `Right${q.hint !== undefined ? " (hint)" : ""}`;
    answered(!off, `It was ${T.fmtYear(q.y)}. ${off ? q.said + "." : g === q.y ? "Exactly right!" : `You said ${T.fmtYear(g)}, when the map was the same: right!`}`, s);
  }

  // ---------- answers ----------
  const grade = p => (p >= 70 ? "good" : p >= 35 ? "fair" : ""); // (the points' colour)
  function answered(right, note, points = right ? 100 : 0) {
    done = true;
    if (right) good++; else bad++;
    total += points;
    results.push({ q, picks, right, note, points, title: titleOf(), said: q.said || (right ? "Right" : "Wrong") });
    setScore();
    $("tqSub").innerHTML = `${pointed() ? `<b class="tqpts ${grade(points)}">+${points}</b> ` : ""}${esc(note)}`;
    setButtons(`<button class="chip on" type="button" id="tqNext">${qi + 1 >= rounds || !qs.length ? "See score" : "Next ›"}</button>`);
    $("tqNext").onclick = () => { qi++; ask(); };
    TM().api.main.requestDraw();
  }
  // a question in a few words, for the review
  const titleOf = () => (kind === "find" || kind === "name" ? `${q.n}, ${TM().fmtYear(q.y)}` : kind === "foes" ? `${q.n.replace(/^the /, "The ")}, ${TM().fmtYear(q.y)}` : kind === "year" ? TM().fmtYear(q.y) : kind === "order" ? `${TM().fmtYear(q.right[0].y)} to ${TM().fmtYear(q.right[4].y)}` : kind === "bigger" ? `${q.two[0].n} or ${q.two[1].n}` : kind === "free" ? `${cap(q.n)}, ${q.when}` : `${q.n}, ${q.d || TM().fmtYear(q.y)}`);
  function reveal(gaveUp) {
    if (done) return;
    lookAtStates(q.pol);
    answered(false, gaveUp ? "" : `Here it is: ${q.n} in ${TM().fmtYear(q.y)}.`);
  }
  function choose(i, btn) {
    if (done) return;
    const right = q.choices[i] === q;
    document.querySelectorAll("#tqChoices .tqc").forEach((b, j) => { b.disabled = true; if (q.choices[j] === q) b.classList.add("right"); });
    if (!right) btn.classList.add("wrong");
    const btns = $("tqChoices").innerHTML;
    answered(right, right ? "Right!" : `It was the ${q.n}.`);
    $("tqChoices").insertAdjacentHTML("afterbegin", btns.replace(/id="[^"]*"/g, "")); // (keep the choices showing, marked)
  }
  function check() {
    if (done) return;
    const want = new Map([...q.a.map(p => [p, 1]), ...q.b.map(p => [p, 2])]);
    let ok = 0, wrong = 0;
    for (const [p, s] of want) if (picks.get(p) === s) ok++;
    for (const [p, s] of picks) if (want.get(p) !== s) wrong++;
    q.result = { want };
    const all = want.size, right = ok === all && !wrong;
    const missed = [...want.keys()].filter(p => picks.get(p) !== want.get(p)).map(nameOf);
    answered(right, right ? `All ${all} right!` : `${ok} of ${all} right${wrong ? `, ${wrong} wrong` : ""}.` +
      (missed.length ? ` Missed: ${missed.join(", ")}.` : ""));
  }

  function tap(ll, hits) {
    if (done || !q) return;
    if (kind === "capital" && cfg.answer === "tap") { q.guessAt = ll; $("tqHere").disabled = false; TM().api.main.requestDraw(); }
    else if (kind === "foes") foesTap(hits);
    else if (kind === "find") {
      if (!hits.length) return;
      const right = hits.some(r => q.pol.includes(r.p));
      q.tapped = right ? null : hits[0].p;
      if (right) answered(true, `Right: ${q.n}.`);
      else { lookAtStates(q.pol); answered(false, `That's ${nameOf(hits[0].p)}. ${q.n} is in green.`); }
    } else if (kind === "sides") {
      const r = hits[0]; if (!r) return;
      const v = ((picks.get(r.p) || 0) + 1) % 3;
      if (v) picks.set(r.p, v); else picks.delete(r.p);
      TM().api.main.requestDraw();
    }
  }

  // the states' colours in each game
  function fill(p) {
    if (!q) return undefined;
    if (kind === "name" || kind === "capital") return q.p.includes(p) ? (done && kind === "name" ? GREEN : RED) : grey();
    if (kind === "free") return done && q.p.includes(p) ? GREEN : grey();
    if (kind === "bigger") return q.at && q.at.p.includes(p) ? (q.at === q.two[1] ? BLUE : RED) : grey();
    if (kind === "foes") {
      if (q.p.includes(p)) return BLUE;
      const i = q.f.findIndex(f => f.includes(p));
      return i >= 0 && q.got.has(i) ? RED : i >= 0 && done ? AMBER : q.also.has(p) ? PINK : q.wrong.has(p) ? "#8a8f8d" : grey();
    }
    if (kind === "year") return !done && p === q.hint ? RED : undefined;
    if (kind === "ruler") return done && q.p.includes(p) ? GREEN : undefined;
    if (kind === "won") return q.p ? (q.p[q.flip ? 1 : 0].includes(p) ? RED : q.p[q.flip ? 0 : 1].includes(p) ? BLUE : grey()) : undefined;
    if (kind === "order") return q.at && q.at.p ? (q.at.p[0].includes(p) ? (q.at.p[1].length ? RED : GREEN) : q.at.p[1].includes(p) ? BLUE : grey()) : undefined;
    if (kind === "find") {
      if (!done) return undefined; // (the map as it was, with no names)
      if (q.pol.includes(p)) return GREEN;
      if (p === q.tapped) return RED;
      return undefined;
    }
    if (kind === "war") return q && p === q.a[0] ? RED : q && p === q.b[0] ? BLUE : q && done && q.a.includes(p) ? RED : q && done && q.b.includes(p) ? BLUE : grey();
    if (kind === "sides") {
      if (done && q.result) { const s = q.result.want.get(p); return s === 1 ? RED : s === 2 ? BLUE : picks.has(p) ? "#8a8f8d" : grey(); }
      const s = picks.get(p); return s === 1 ? RED : s === 2 ? BLUE : grey();
    }
  }

  // ---------- the end, and the review: every answer, and each on the map again ----------
  function finish() {
    q = null; done = true; reviewing = -1;
    const n = good + bad, most = results.length * 100;
    setBar(pointed() ? `<b>${total.toLocaleString("en-GB")}</b> of ${most.toLocaleString("en-GB")} points${best() ? ' <span class="tqbest">New best!</span>' : ""}` : `<b>${good} / ${n}</b> right`,
      n ? (pointed() ? `${good} of ${n} fully right.` : good === n ? "Perfect!" : good >= n * 0.7 ? "Well done." : "Try another round.") : "");
    $("tqScore").textContent = "";
    setButtons(`<button class="chip on" type="button" id="tqAgain">Play again</button>${n ? '<button class="chip" type="button" id="tqReviewBtn">Review answers</button>' : ""}<button class="chip" type="button" id="tqMap">Back to the time machine</button>`);
    $("tqAgain").onclick = () => start(kind, cfg);
    $("tqMap").onclick = () => stop();
    if (n) $("tqReviewBtn").onclick = openReview;
    TM().api.main.requestDraw();
  }
  // the best score, kept on the device for each game and length (whether this one is it: worked out once a game)
  let isBest = null;
  function best() {
    if (isBest !== null) return isBest;
    const key = `${kind}.${rounds}${cfg.answer !== "pick" ? `.${cfg.answer}` : ""}`; let all = {};
    try { all = JSON.parse(localStorage.getItem("gg.tq.v1") || "{}"); } catch (e) { /* no storage */ }
    isBest = results.length === rounds && total > 0 && !(all[key] >= total);
    if (isBest) { all[key] = total; try { localStorage.setItem("gg.tq.v1", JSON.stringify(all)); } catch (e) { /* no storage */ } }
    return isBest;
  }
  function openReview() {
    const at = reviewing;
    $("tqReview").innerHTML = `<header><button class="btn" id="tqRevBack" type="button">‹ Results</button><b>${pointed() ? `${total.toLocaleString("en-GB")} points` : `${good} of ${results.length} right`}</b></header>
      <ol>${results.map((r, i) => `<li><button type="button" data-i="${i}"><span>${esc(r.title)}<small>${esc(r.said)}</small></span><strong class="${grade(r.points)}">${pointed() ? r.points : r.right ? "✓" : "✕"}</strong></button></li>`).join("")}</ol>`;
    $("tqReview").hidden = false;
    $("tqRevBack").onclick = () => { $("tqReview").hidden = true; finish(); };
    $("tqReview").querySelector("ol").onclick = e => { const b = e.target.closest("button"); if (b) reviewAt(+b.dataset.i); };
    if (at >= 0) $("tqReview").querySelector(`[data-i="${at}"]`).scrollIntoView({ block: "center" });
  }
  async function reviewAt(i) {
    const n = results.length, r = results[(i + n) % n], playing = kind; reviewing = (i + n) % n;
    $("tqReview").hidden = true; q = null; done = true;
    await TM().setYear(kind === "free" ? r.q.m : r.q.y);
    if (kind !== playing || reviewing !== (i + n) % n) return;
    q = r.q; picks = r.picks;
    setBar(`<b>${esc(r.title)}</b>`, "");
    $("tqSub").innerHTML = `${pointed() ? `<b class="tqpts ${grade(r.points)}">${r.points}</b> ` : ""}${esc(r.note)}`;
    setButtons('<button class="chip" type="button" id="tqRevPrev" aria-label="The answer before">‹</button><button class="chip" type="button" id="tqRevList">All answers</button><button class="chip" type="button" id="tqRevNext" aria-label="The next answer">›</button>');
    $("tqRevPrev").onclick = () => reviewAt(reviewing - 1); $("tqRevNext").onclick = () => reviewAt(reviewing + 1); $("tqRevList").onclick = openReview;
    if (kind === "order") { q.at = null; keepRows(); }
    if (kind === "year") TM().api.main.lookAt(15, 25, 300, true);
    else if (kind === "bigger") { sizes(); showSize(q.two[q.big]); }
    else if (kind === "free") lookAtLand(1.3);
    else if (kind === "capital") lookAtLands(q.p, q.ll);
    else if (kind === "order") lookAtPins();
    else if (q.ll) lookAtPlace(q.ll, 40);
    else if (kind === "won") lookAtStates(q.p.flat(), true, q.p);
    else lookAtStates(kind === "find" ? q.pol : kind === "name" ? q.p : kind === "foes" ? [q.p[0], ...q.f.map(f => f[0])] : [...q.a, ...q.b], kind === "foes");
    TM().api.main.requestDraw();
  }

  async function start(k, c = {}) {
    kind = k; cfg = { era: "all", region: "world", answer: "pick", what: "all", ...c }; qi = 0; good = 0; bad = 0; done = false; q = null; total = 0; results = []; reviewing = -1; isBest = null;
    rounds = SETUP[k] ? +cfg.rounds || SETUP[k].rounds[0] : ROUND[k];
    $("tqBar").hidden = false; $("tqReview").hidden = true;
    // (the names come on with the answer in the games with points: they say what's around it)
    TM().setGame({ fill, tap, draw, get names() { return pointed() && !!q && done; }, leave: () => { $("tqBar").hidden = $("tqReview").hidden = true; kind = null; } });
    header(true);
    setBar("Loading…", "");
    setButtons("");
    try { qs = SETUP[k] ? await pointQuestions() : k === "find" ? await findQuestions() : await warQuestions(k === "sides" ? 3 : 2); }
    catch (e) { if (kind === k) setBar("This game's data didn't load.", "Check your connection and try again."); return; }
    if (kind !== k) return;
    if (pointed()) rounds = Math.min(rounds, qs.length);
    ask();
  }
  function stop() {
    header(false);
    $("tqBar").hidden = $("tqReview").hidden = true; kind = null; q = null;
    TM().setGame(null);
  }
  // the phone's back button: an answer on the map -> the list -> the score
  function back() {
    if (!kind) return false;
    if (!$("tqReview").hidden) { $("tqRevBack").click(); return true; }
    if (reviewing >= 0 && q) { openReview(); return true; }
    return false;
  }

  GG.TmGames = { start, stop, back, SETUP, TITLE, ERAS, MIN, async count(k, c) { await loadQuizzes(); return howMany(k, c); }, yearPoints,
    get state() { return { kind, qi, good, bad, done, q, total, rounds, results, reviewing }; }, tap: (ll, hits) => tap(ll, hits) };
  $("tqQuit").onclick = () => stop();
})();
