// Games on the time machine's map (Empires_and_wars.md, T5): Find the empire (T5d), Who's at war? (T5a) and Pick the
// sides (T5b). Each runs inside the time machine (js/timemachine.js, setGame): it sets the year, colours the states it
// asks about, hides the names and takes the taps; the slider is hidden while it plays. The wars' sides as the map's own
// states come from data/history/war-sides.json (tools/build_war_sides.py); the empires from data/empires.json (the 108
// featured ones) and the map's biggest states.
(function () {
  const GG = (window.GG = window.GG || {});
  const $ = id => document.getElementById(id);
  const TM = () => GG.TimeMachine;
  const RED = "#d64541", BLUE = "#2f6fd6", GREEN = "#2e9e5b", GREY_L = "#d5dad8", GREY_D = "#3a4548";
  const ROUND = { find: 10, war: 10, sides: 5 };
  const TITLE = { find: "Find the empire", war: "Who's at war?", sides: "Pick the sides" };
  let kind = null, qs = [], qi = 0, good = 0, bad = 0, q = null, done = false, wars = null, empires = null;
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

  // ---------- the bar ----------
  // the top bar shows the game (and the time machine's own words again after it); the map's credit moves into the panel
  function header(on) {
    $("eyebrow").textContent = "History";
    $("target").textContent = on ? TITLE[kind] : "Time machine";
    $("score").textContent = on ? "The map of the year asked. Pinch to zoom." : "Tap a state or empire to learn about it.";
    $("tmCredit").hidden = on;
  }
  function setBar(prompt, sub) {
    $("tqTitle").textContent = TITLE[kind];
    $("tqScore").textContent = `${Math.min(qi + 1, ROUND[kind])} / ${ROUND[kind]} · ${good} right`;
    $("tqPrompt").innerHTML = prompt;
    $("tqSub").textContent = sub || "";
  }
  function setButtons(html) { $("tqChoices").innerHTML = html; }

  // zoom to the states (their boxes), or the whole world
  function lookAtStates(ps) {
    const rs = TM().rows.filter(r => ps.includes(r.p));
    if (!rs.length) return;
    let w = 180, s = 90, e = -180, n = -90;
    for (const r of rs) { const b = r.b; if (b[0][0] > b[1][0]) { w = -180; e = 180; } else { w = Math.min(w, b[0][0]); e = Math.max(e, b[1][0]); } s = Math.min(s, b[0][1]); n = Math.max(n, b[1][1]); }
    const lat = (s + n) / 2, span = Math.max((e - w) * Math.cos(lat * Math.PI / 180), n - s) * 1.5;
    TM().api.main.lookAt((w + e) / 2, lat, Math.max(14, Math.min(300, span)), true);
  }

  // ---------- one question ----------
  async function ask() {
    if (qi >= ROUND[kind] || !qs.length) return finish();
    done = false; picks = new Map(); q = null;
    // the question is set once its year is on the map (a tap before then counts for nothing)
    const c = qs.shift();
    await TM().setYear(c.y);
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

  // ---------- answers ----------
  function answered(right, note) {
    done = true;
    if (right) good++; else bad++;
    $("tqScore").textContent = `${Math.min(qi + 1, ROUND[kind])} / ${ROUND[kind]} · ${good} right`;
    $("tqSub").textContent = note;
    setButtons(`<button class="chip on" type="button" id="tqNext">${qi + 1 >= ROUND[kind] ? "See score" : "Next ›"}</button>`);
    $("tqNext").onclick = () => { qi++; ask(); };
    TM().api.main.requestDraw();
  }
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
    if (kind === "find") {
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

  function finish() {
    q = null; done = true;
    const n = good + bad;
    $("tqScore").textContent = "";
    setBar(`<b>${good} / ${n}</b> right`, n ? (good === n ? "Perfect!" : good >= n * 0.7 ? "Well done." : "Try another round.") : "");
    setButtons(`<button class="chip on" type="button" id="tqAgain">Play again</button><button class="chip" type="button" id="tqMap">Back to the time machine</button>`);
    $("tqAgain").onclick = () => start(kind);
    $("tqMap").onclick = () => stop();
    TM().api.main.requestDraw();
  }

  async function start(k) {
    kind = k; qi = 0; good = 0; bad = 0; done = false; q = null;
    $("tqBar").hidden = false;
    TM().setGame({ fill, tap, names: false, leave: () => { $("tqBar").hidden = true; kind = null; } });
    header(true);
    setBar("Loading…", "");
    setButtons("");
    try { qs = k === "find" ? await findQuestions() : await warQuestions(k === "sides" ? 3 : 2); }
    catch (e) { setBar("This game's data didn't load.", "Check your connection and try again."); return; }
    ask();
  }
  function stop() {
    header(false);
    $("tqBar").hidden = true; kind = null; q = null;
    TM().setGame(null);
  }

  GG.TmGames = { start, stop, get state() { return { kind, qi, good, bad, done, q }; }, tap: (ll, hits) => tap(ll, hits) };
  $("tqQuit").onclick = () => stop();
})();
