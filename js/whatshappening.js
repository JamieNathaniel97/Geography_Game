// "What's happening" (Empires_and_wars.md, T4): the world in the time machine's year. A button beside the year opens a box over the map: how many people there
// were, the largest empire, the biggest city, who ruled, the wars being fought, and the battles, disasters, landmarks, shipwrecks, births and deaths of that year
// that this app knows of (data/years.json: tools/build_years.py). ‹ › step a year, and take the map with them. A tap on something with a place shows it on the
// map (GG.TimeMachine.mark), on a war opens its card, on the largest empire its card. And "On this day" on Learn's History page: today's date in other years.
(function () {
  const GG = (window.GG = window.GG || {}), TM = GG.TimeMachine, $ = id => document.getElementById(id), esc = s => GG.tmMenu.esc(s);
  const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  const FEW = 6, FIRST = -3000, LAST = 2024; // (how many of a list show before "more")
  let D = null, byYear = null;
  const load = async () => {
    if (D) return D;
    const r = await fetch("data/years.json"); if (!r.ok) throw new Error("years.json: " + r.status);
    D = await r.json(); return D;
  };
  const at = (list, y) => { let v = null; for (const r of list) { if (r[0] > y) break; v = r; } return v; }; // (the last line that has begun)
  const num = n => n.toLocaleString("en-GB");
  // millions of people, as roughly as they are known: two figures that count
  function people(y) {
    const a = at(D.pop, y), i = D.pop.indexOf(a), b = D.pop[i + 1], m = b ? a[1] + (b[1] - a[1]) * (y - a[0]) / (b[0] - a[0]) : a[1];
    if (m >= 1000) return `about ${(m / 1000).toFixed(1)} billion`;
    const step = m >= 100 ? 10 : 5; return `about ${Math.round(m / step) * step} million`;
  }
  const thousands = n => (n >= 1000 ? `${+(n / 1000).toFixed(1)} million` : num(n * 1000));
  const range = (a, b) => (a === b ? `about ${thousands(a)}` : `${a >= 1000 ? +(a / 1000).toFixed(1) : num(a * 1000)} to ${thousands(b)}`);
  // [{ kind, d (its day), name, what, ll, fame }] of every year that has any
  function events() {
    if (byYear) return byYear;
    byYear = new Map();
    const add = (kind, d, name, what, lon, lat, end) => { if (!d) return; const y = d[0]; if (!byYear.has(y)) byYear.set(y, []); byYear.get(y).push({ kind, d, name, what, end, ll: lon || lat ? [lon, lat] : null }); };
    D.battles.forEach(([n, w, x, y, a, b]) => add("battle", a, n, w, x, y, b || null));
    D.nature.forEach(([k, n, w, x, y, d]) => add(k, d, n, w, x, y));
    D.marks.forEach(([n, w, x, y, yr]) => add("mark", [yr], n, w, x, y));
    D.wrecks.forEach(([n, w, x, y, d]) => add("wreck", d, n, w, x, y));
    D.people.forEach(([n, w, b, d, bx, by, dx, dy]) => { add("born", b, n, w, bx, by); add("died", d, n, w, dx, dy); });
    return byYear;
  }
  const day = d => (d.length === 3 ? `${d[2]} ${MONTHS[d[1] - 1]}` : d.length === 2 ? MONTHS[d[1] - 1] : "");
  // "5 – 12 September", "16 December – 28 January 1945"
  const days = e => { const a = e.d, b = e.end; if (!b) return day(a); if (b[0] === a[0] && b[1] === a[1] && b[2]) return `${a[2]} – ${day(b)}`; return b.length === 1 ? `to ${TM.fmtYear(b[0])}` : `${day(a)} – ${day(b)}${b[0] !== a[0] ? " " + b[0] : ""}`; };
  const TITLE = { battle: e => e.name, quake: e => `Earthquake: ${e.name}`, eruption: e => `Eruption: ${e.name}`, mark: e => e.name, wreck: e => `Lost at sea: ${e.name}`, born: e => e.name, died: e => e.name };
  // what the map says beside its place
  const LABEL = { battle: e => e.name, quake: e => `${e.name}: earthquake`, eruption: e => `${e.name}: eruption`, mark: e => e.name, wreck: e => e.name, born: e => `${e.name}, born here`, died: e => `${e.name}, died here` };

  // ---------- the rulers ----------
  // [{ state, office, names }] of a year: in a year with a change, the one who went and the one who came
  function rulersOf(y) {
    return D.rulers.map(([first, office, about, last, rows]) => {
      if (y < rows[0][0] || (last && y > last)) return null;
      let state = first; const names = [];
      rows.forEach(([from, name, st], i) => {
        if (from <= y && st) state = st;
        const to = i + 1 < rows.length ? rows[i + 1][0] : last || 9999;
        if (name && from <= y && y <= to && names[names.length - 1] !== name) names.push(name);
      });
      return names.length ? { state, office, about, names } : null;
    }).filter(Boolean);
  }

  // "pharaoh (dates approximate)"; nothing where the name says it already ("Emperor Meiji"), or where the office is only a general word
  const officeOf = r => [/^(ruler|leader|king or queen|emperor or king)$/.test(r.office) || r.names.some(n => n.toLowerCase().includes(r.office)) ? "" : r.office, r.about ? "(dates approximate)" : ""].filter(Boolean).join(" ");

  // ---------- the box ----------
  let shown = null; // (the year it's showing)
  const section = (title, html) => (html ? `<h4>${title}</h4>${html}` : "");
  const GO = '<span class="nowgo">Show on map ›</span>', CARD = '<span class="nowgo">About it ›</span>'; // (what a tap does)
  const row = (e, i) => { const small = e.kind === "mark" ? "" : days(e), what = e.kind === "mark" ? "" : e.what, tag = e.ll ? "button" : "div";
    return `<${tag}${e.ll ? ` type="button" data-e="${i}"` : ""} class="tmpick nowrow"><span><b>${esc(TITLE[e.kind](e))}${e.kind === "mark" ? ` <span class="nowdid">${esc(e.what)}</span>` : ""}</b>${what ? `<i>${esc(what)}</i>` : ""}</span>${small || e.ll ? `<small>${esc(small)}${e.ll ? GO : ""}</small>` : ""}</${tag}>`; };
  const list = (rows, noun) => rows.slice(0, FEW).join("") + (rows.length > FEW ? `<div class="nowmore" hidden>${rows.slice(FEW).join("")}</div><button type="button" class="linkbtn nowall">Show ${rows.length - FEW} more ${noun}</button>` : "");
  let here = [];
  function fill(y) {
    const all = events().get(y) || [], order = e => (e.d[1] || 13) * 40 + (e.d[2] || 0);
    const big = at(D.big.at, y), city = at(D.city, y), un = y >= 1945 ? at(D.un, y) : null;
    const f = [["People", people(y)]];
    if (big && big[1] >= 0) f.push([y >= 1932 ? "Largest country" : "Largest empire", `<button type="button" class="linkbtn nowbig">${esc(D.big.n[big[1]][0])}</button>: about ${+(big[2] / 10).toFixed(1)} million km², ${big[3]}% of the world's land`]);
    if (city) f.push(["Biggest city", `${esc(city[1])}: ${range(city[2], city[3])} people`]);
    if (TM.index && !TM.following) f.push(["On this map", `${num(TM.rows.length)} states and empires`]);
    if (un) f.push(["In the UN", `${un[1]} countries`]);
    const byDay = l => l.sort((a, b) => order(a) - order(b)), folk = kind => { const l = all.filter(e => e.kind === kind); return byDay(l.slice(0, FEW)).concat(byDay(l.slice(FEW))); }; // (people: the best known, whom the file has first, are the ones that show)
    here = byDay(all.filter(e => !/born|died/.test(e.kind))).concat(folk("born"), folk("died"));
    const rowsOf = (test) => here.map((e, i) => (test(e) ? row(e, i) : "")).filter(Boolean);
    const wars = D.wars.filter(w => w[1] <= y && y <= (w[2] || 9999)), now = rulersOf(y);
    const did = rowsOf(e => !/born|died/.test(e.kind)), born = rowsOf(e => e.kind === "born"), died = rowsOf(e => e.kind === "died");
    let none = "";
    if (!here.length) { // the nearest years that have something
      const ys = [...events().keys()].filter(v => v <= LAST).sort((a, b) => a - b), b = ys.filter(v => v < y).pop(), n = ys.find(v => v > y);
      none = `<p class="hint2">No battle, disaster, landmark or famous life in this app falls in ${TM.fmtYear(y)}. The nearest years with one:</p><div class="nownear">` +
        [b, n].filter(v => v !== undefined).map(v => `<button type="button" class="chip" data-y="${v}">${v < y ? "‹ " : ""}${TM.fmtYear(v)}${v > y ? " ›" : ""}</button>`).join("") + "</div>";
    }
    $("tmNowList").innerHTML = section("The world", `<dl class="lcfacts">${f.map(([k, v]) => `<dt>${k}</dt><dd>${v}</dd>`).join("")}</dl>`) +
      section("Who ruled", now.length ? `<dl class="lcfacts">${now.map(r => `<dt>${esc(r.state)}</dt><dd>${esc(r.names.slice(0, 5).join(", then "))} <small class="nowoffice">${esc(officeOf(r))}</small></dd>`).join("")}</dl>` : "") +
      section("Wars being fought", list(wars.map(w => { const t = `<span><b>${esc(w[0])}</b></span><small>${w[1] === w[2] ? TM.fmtYear(w[1]) : `${w[2] ? TM.fmtYear(w[1]) + " – " + TM.fmtYear(w[2]) : "since " + TM.fmtYear(w[1])}`}${w[3] ? CARD : ""}</small>`;
        return w[3] ? `<button type="button" class="tmpick nowrow" data-war="${esc(w[3])}">${t}</button>` : `<div class="tmpick nowrow">${t}</div>`; }), "wars")) +
      section("What happened", list(did, "events")) + section("Born", list(born, "births")) + section("Died", list(died, "deaths")) + none +
      `<p class="hint2 nownote">Old numbers are historians' estimates. The empire's land is measured on this map, and Antarctica isn't counted in the world's. Days before 1582, and later in some countries, are by the calendar of their time. Population: HYDE, Gapminder and the UN, through Our World in Data (CC BY 4.0).</p>`;
  }
  function show(y) {
    if (y !== shown) $("tmNowList").scrollTop = 0;
    shown = y; $("tmNowYear").textContent = TM.fmtYear(y);
    $("tmNowPrev").disabled = y <= FIRST; $("tmNowNext").disabled = y >= LAST;
    fill(y);
  }
  async function open() {
    if (!TM.api) return;
    TM.play(false); TM.closeList(); TM.api.hideCard(); TM.clearSel();
    try { await load(); } catch (e) { if (TM.api) TM.api.toast("This didn't load: check the connection.", 2600); return; }
    if (!TM.api) return;
    shown = null; $("tmNowBox").hidden = false; show(TM.year);
  }
  async function go(y) { y = Math.max(FIRST, Math.min(LAST, y)); await TM.setYear(y); if (!$("tmNowBox").hidden) show(TM.year); }
  // on the map: its place, named
  function place(e) {
    TM.closeList(); TM.mark({ ll: e.ll, text: LABEL[e.kind](e) });
  }
  $("tmNow").onclick = () => ($("tmNowBox").hidden ? open() : TM.closeList());
  $("tmNowClose").onclick = () => TM.closeList();
  $("tmNowPrev").onclick = () => go(shown - 1);
  $("tmNowNext").onclick = () => go(shown + 1);
  $("tmNowList").addEventListener("click", ev => {
    const b = ev.target.closest("button"); if (!b) return;
    if (b.dataset.e) place(here[+b.dataset.e]);
    else if (b.dataset.war) TM.openWar(b.dataset.war);
    else if (b.dataset.y) go(+b.dataset.y);
    else if (b.classList.contains("nowbig")) TM.pick(D.big.n[at(D.big.at, shown)[1]][1]);
    else if (b.classList.contains("nowall")) { b.previousElementSibling.hidden = false; b.remove(); }
  });

  // ---------- "On this day", on Learn's History page ----------
  const TOLD = { battle: e => (e.last ? `${e.name} ends` : e.end ? `${e.name} begins` : e.name), quake: e => `Earthquake: ${e.name}`, eruption: e => `Eruption: ${e.name}`, wreck: e => `${e.name} is lost at sea`, born: e => `${e.name} is born`, died: e => `${e.name} dies` };
  function onDay(m, d, few = 3) {
    const out = [];
    events().forEach(list => list.forEach(e => {
      if (e.d[1] === m && e.d[2] === d) out.push(e);
      if (e.end && e.end[1] === m && e.end[2] === d) out.push({ ...e, d: e.end, last: true });
    }));
    // the events first, then the best known people (the file has them in that order): three, two of a kind at most, or as many as asked for
    const rank = e => (/born|died/.test(e.kind) ? 1 : 0), kinds = {}, fame = new Map(D.people.map((p, i) => [p[0], i]));
    out.sort((a, b) => rank(a) - rank(b) || (fame.get(a.name) || 0) - (fame.get(b.name) || 0) || a.d[0] - b.d[0]);
    return (few > 3 ? out : out.filter(e => (kinds[e.kind] = (kinds[e.kind] || 0) + 1) <= 2)).slice(0, few).sort((a, b) => a.d[0] - b.d[0]);
  }
  let now = null, day_ = null, dayList = []; // (today, and the day it's showing, which stays until another is picked: [month, day])
  const lastDay = m => new Date(2000, m, 0).getDate(); // (29 February is a day too)
  for (let m = 1; m <= 12; m++) $("dayM").add(new Option(MONTHS[m - 1], m));
  async function onThisDay(when = new Date()) {
    const t = [when.getMonth() + 1, when.getDate()], same = now && now + "" === t + "";
    if (same && day_) { $("dayBox").hidden = false; return; }
    try { await load(); } catch (e) { $("dayBox").hidden = true; return; } // (offline before it was kept: the page is as it was)
    now = t; showDay(...t); $("dayBox").hidden = false;
  }
  function showDay(m, d, all) {
    d = Math.min(d, lastDay(m)); day_ = [m, d]; dayList = onDay(m, d, all ? 999 : 3); const more = all ? 0 : onDay(m, d, 999).length - dayList.length;
    $("dayTitle").textContent = "On this day"; $("dayToday").hidden = day_ + "" === now + "";
    if ($("dayD").length !== lastDay(m)) { $("dayD").length = 0; for (let i = 1; i <= lastDay(m); i++) $("dayD").add(new Option(i, i)); }
    $("dayM").value = m; $("dayD").value = d;
    const rows = dayList.map((e, i) => `<button type="button" class="tmpick nowrow" data-e="${i}"><span><b>${esc(TOLD[e.kind](e))}</b>${e.what ? `<i>${esc(e.what)}</i>` : ""}</span><small>${TM.fmtYear(e.d[0])}${GO}</small></button>`);
    $("dayList").innerHTML = !rows.length ? `<p class="hint2">Nothing in this app is dated ${d} ${MONTHS[m - 1]}.</p>`
      : rows.join("") + (more ? `<button type="button" class="linkbtn nowall">Show ${more} more</button>` : "");
  }
  const stepDay = n => { const t = new Date(2000, day_[0] - 1, day_[1] + n); showDay(t.getMonth() + 1, t.getDate()); };
  $("dayPrev").onclick = () => stepDay(-1); $("dayNext").onclick = () => stepDay(1);
  $("dayM").onchange = $("dayD").onchange = () => showDay(+$("dayM").value, +$("dayD").value);
  $("dayToday").onclick = () => showDay(...now);
  $("dayList").addEventListener("click", async ev => {
    if (ev.target.closest(".nowall")) return showDay(...day_, true);
    const b = ev.target.closest("button[data-e]"); if (!b) return;
    const e = dayList[+b.dataset.e];
    await GG.tmMenu.start({ year: Math.min(LAST, e.d[0]) }); // (the map ends in 2024)
    if (TM.active() && e.ll) place(e);
  });
  GG.Now = { open, onThisDay, load, rulersOf, eventsOf: y => events().get(y) || [], onDay, people, get data() { return D; }, get shown() { return $("tmNowBox").hidden ? null : shown; } };
})();
