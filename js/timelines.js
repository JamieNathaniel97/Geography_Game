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

  let indexP = null;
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
    // the timeline drawn on a country map's own Learning map, or null
    async onMap(map) { return (await TL.index()).find(i => i.map === map && i.kind !== "story") || null; },
    // the stories about a country (its ISO3) or an empire (its id)
    async storiesOf(subject) { return (await TL.index()).filter(i => i.kind === "story" && i.subjects.includes(subject)); },
    fmtYear,
  });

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
  let boxCrop = null, boxFitted = false;
  const borderCache = new Map();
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
    clearInterval(timer); timer = null;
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
    api.redraw();
  }
  // a land timeline with several holders: each piece in its holder's colour (one holder: the map's own history colour)
  function histColour(f, y) {
    const k = holderAt(f.properties.held, y), H = T && T.holders && T.holders[k];
    return H && H.col ? H.col : null;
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
    const who = whoIn(y) || (H[keys[0]] || {}).n || "";
    if (keys.length <= 1) return `<span><i></i>${api.esc(who.charAt(0).toUpperCase() + who.slice(1))} then</span>${claim}<span><i class="lost"></i>Lost earlier</span>${unf}${sea}<span><i class="now"></i>Today</span>`;
    return keys.map(k => `<span><i style="background:${H[k].col}"></i>${api.esc(H[k].n)}</span>`).join("") + '<span><i class="now"></i>Today</span>';
  }
  function close() {
    stopTimer();
    $("timeline").hidden = true;
    $("tlLegend").hidden = true;
    $("mapwrap").classList.remove("hastl");
    if (api && T) { api.main.setBordersOverride(null); api.main.setHistory(null); }
    if (api && boxCrop && api.main.crop === boxCrop) api.main.setCrop(null); // (unless a game has set its own since)
    boxCrop = null; boxFitted = false;
    T = null; histFC = null; year = 0; borderCache.clear();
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
    const asAt = t => (pr.as && !(pr.as_to && t >= pr.as_to) ? pr.as : "");
    const what = t => asAt(t) || `Part of ${whoIn(t)}`, asNow = asAt(y);
    const cuts = [pr.as && pr.as_to, T.was && T.was[0]].filter(Boolean), spans = new Map();
    pr.held.forEach(h => cuts.reduce((hs, c) => hs.flatMap(([a, b]) => (a < c && (b === null || b > c) ? [[a, c], [c, b]] : [[a, b]])), [h])
      .forEach(s => spans.set(what(s[0]), (spans.get(what(s[0])) || []).concat(span(s)))));
    api.simpleCard({
      name: pr.n,
      sub: st === "held" ? `${what(y)} in ${y}` : st === "annexed" ? `Annexed by ${whoIn(y)}; most countries don't recognise it`
        : asNow ? `No longer ${asNow[0].toLowerCase() + asNow.slice(1)} in ${y}` : `No longer ${whoseIn(y)} in ${y}`,
      rows: [...spans].map(([k, v]) => [k, v.join(", and ")]).concat([[/^Claimed/.test(pr.as || "") && !pr.as_to ? "The claim" : "Gained from", pr.from],
        ["Annexed", pr.annexed
          ? `${pr.annexed}${pr.annexed_to ? `–${pr.annexed_to}` : ""} (not recognised by most countries)` : ""]]),
      note: T.note || "",
    });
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
    if (groups.size === 1 && n0.length === subs.length) return unitWhat(k0, false);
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
  $("tlPrev").onclick = () => { if (!T) return; stopTimer(); const y = stepYears().filter(v => v < year).pop(); setYear(y || T.min); };
  $("tlNext").onclick = () => { if (!T) return; stopTimer(); const y = stepYears().find(v => v > year); setYear(y || T.max); };
  $("tlPlay").onclick = () => {
    if (!T) return;
    if (timer) { stopTimer(); return; }
    const years = stepYears();
    let i = year >= T.max ? 0 : years.findIndex(v => v > year);
    if (i < 0) i = 0;
    setYear(years[i]);
    $("tlPlay").textContent = "❚❚"; $("tlPlay").setAttribute("aria-label", "Pause the timeline");
    timer = setInterval(() => {
      i++;
      if (i >= years.length || !T) { stopTimer(); return; }
      setYear(years[i]);
      if (i === years.length - 1) stopTimer();
    }, T.speed || 700);
  };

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
    // a part that changed in the year shown (highlighted), and is a part of the country in it (not one that left it, or
    // became a territory: Mexico's)
    isNew: c => {
      if (!partsOn()) return false;
      const subs = subsOf(c);
      if (subs) return subs.some(s => T.subs[s].ch.some(([a]) => a === year)) && stateOf(c) === "formed";
      const ch = changesOf(c); return !!ch && ch.some(([a]) => a === year) && stateOf(c) === "formed";
    },
    // the colour key a part is drawn in, or null for its usual one
    fill: c => { if (!partsOn()) return null; const s = stateOf(c); return s === "unformed" ? "unformed" : s === "other" ? "terr" : s === "sea" ? "sea" : null; },
    historyCard, cardNote, setYear: y => T && setYear(y), stepYears: () => (T ? stepYears() : []),
  };

  // ====================================================================================================================
  // Stories, on the time machine's world map
  // ====================================================================================================================
  const S = { T: null, i: 0, timer: null, roll: null, playing: false, shownAt: 0, raf: 0, onExit: null, from: "", before: [], hatch: null };
  // the year the map shows (the time machine's)
  const tmYear = () => (GG.TimeMachine ? GG.TimeMachine.year : 0);
  // the moment's own time, which the story's states and flags follow: a moment can fall within a year (1945.6 for August
  // 1945), so that two moments in one year can differ; the time machine shows the whole year (Math.floor)
  const storyY = () => { const y = tmYear(), s = S.T && S.T.stops[S.i]; return s && Math.floor(s.y) === y ? s.y : y; };
  function prep(t) {
    const H = t.holders || {};
    if (t.pieces && GG.fixWinding) GG.fixWinding(t.pieces);
    // (a piece's name goes on its biggest polygon: the middle of a scattered piece can fall outside it; "lab", from the
    // builder, where the middle of that polygon is off it too, as for a piece wrapped around another)
    const labelAt = f => {
      if (f.properties.lab) return f.properties.lab;
      const g = f.geometry; if (g.type !== "MultiPolygon") return d3.geoCentroid(f);
      let best = null, ba = -1;
      g.coordinates.forEach(c => { const p = { type: "Polygon", coordinates: c }, a = d3.geoArea(p); if (a > ba) { ba = a; best = p; } });
      return d3.geoCentroid(best);
    };
    const pieces = (t.pieces ? t.pieces.features : []).map(f => ({ f, b: d3.geoBounds(f), c: labelAt(f), a: d3.geoArea(f) }));
    const pol = new Map();
    (t.pol || []).forEach(([p, k, a, b]) => { if (!pol.has(p)) pol.set(p, []); pol.get(p).push([a, b === undefined ? null : b, k]); });
    return { ...t, H, pieces, polMap: pol };
  }
  const flagOf = (H, y) => { const fl = (H.flags || []).filter(([a]) => a <= y).pop(); return fl ? fl[1] : null; };
  // the holders on the map in year y, in the order the file lists them
  function activeHolders(y) {
    const on = new Set();
    S.T.pieces.forEach(p => { const k = holderAt(p.f.properties.held, y); if (k) on.add(k); });
    if (S.T.polMap.size && GG.TimeMachine) GG.TimeMachine.rows.forEach(r => { const h = S.T.polMap.get(r.p); if (h) { const k = holderAt(h, y); if (k) on.add(k); } });
    return Object.keys(S.T.H).filter(k => on.has(k));
  }
  function legend() {
    if (!S.T) return; // (the story ended while the year loaded)
    const y = storyY();
    const html = activeHolders(y).map(k => {
      const H = S.T.H[k], fl = flagOf(H, y);
      return `<span class="stchip"><i style="background:${H.col}${H.light ? ";opacity:.5" : ""}"></i>${fl ? `<img src="data/flags/hist/${escH(fl)}.webp" alt="" loading="lazy">` : ""}${escH(H.n)}</span>`;
    }).join("");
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
  function caption(i) {
    const s = S.T.stops[i];
    const flags = freshFlags(i).map(([fl, n]) => `<img class="stflag" src="data/flags/hist/${escH(fl)}.webp" alt="Flag of ${escH(n)}" title="Flag of ${escH(n)}">`).join("");
    $("stCap").innerHTML = `<b>${fmtYear(Math.floor(s.y))}</b> ${flags}${escH(s.t)}`;
    $("stRange").value = i;
    $("stPrev").disabled = i === 0; $("stNext").disabled = i === S.T.stops.length - 1;
  }
  // how long a moment stays: long enough to read its caption
  const dwell = s => s.d || Math.max(3000, Math.min(7500, 2600 + 55 * s.t.length));
  function rollTo(y, ms) {
    clearInterval(S.roll); S.roll = null;
    const TM = GG.TimeMachine, y0 = tmYear();
    if (!ms || y0 === y) { TM.setYear(y).catch(() => {}).then(legend); $("stYear").textContent = fmtYear(y); return; }
    const t0 = performance.now();
    S.roll = setInterval(() => {
      const k = Math.min(1, (performance.now() - t0) / ms), e = k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2;
      const yy = Math.round(y0 + (y - y0) * e);
      if (yy !== tmYear()) TM.setYear(yy).catch(() => {}).then(legend);
      $("stYear").textContent = fmtYear(yy);
      if (k >= 1) { clearInterval(S.roll); S.roll = null; }
    }, 90);
  }
  function go(i, how = "step") {
    const T = S.T; if (!T) return;
    i = Math.max(0, Math.min(T.stops.length - 1, i));
    const s = T.stops[i], prevY = tmYear(), ty = Math.floor(s.y);
    S.i = i; caption(i);
    const main = GG.TimeMachine.api.main;
    if (s.v) main.lookAt(s.v[0], s.v[1], s.v[2], true, how === "jump" ? 0 : 1400);
    const dy = Math.abs(ty - prevY);
    rollTo(ty, how === "jump" || how === "drag" ? 0 : Math.max(500, Math.min(1800, 300 + 25 * dy)));
    S.shownAt = performance.now(); pulse();
    clearTimeout(S.timer);
    if (S.playing) S.timer = setTimeout(() => { if (S.i < T.stops.length - 1) go(S.i + 1); else play(false); }, dwell(s));
  }
  function play(on) {
    S.playing = on; clearTimeout(S.timer);
    $("stPlay").textContent = on ? "❚❚" : "▶";
    $("stPlay").setAttribute("aria-label", on ? "Pause the story" : "Play the story");
    if (on) {
      if (S.i >= S.T.stops.length - 1) go(0); // (at the end: from the start again)
      else S.timer = setTimeout(() => go(S.i + 1), Math.max(800, dwell(S.T.stops[S.i]) - (performance.now() - S.shownAt)));
    }
  }
  // the markers' first moments: a short pulse (the map is redrawn each frame until it ends)
  function pulse() {
    cancelAnimationFrame(S.raf);
    const tick = () => {
      if (!S.T || !GG.TimeMachine.api) return;
      GG.TimeMachine.api.main.requestDraw();
      if (performance.now() - S.shownAt < 900) S.raf = requestAnimationFrame(tick);
    };
    S.raf = requestAnimationFrame(tick);
  }
  // the markers shown now: this moment's, and the ones earlier moments keep (a 5th item, true)
  function markersNow() {
    const T = S.T, out = [];
    T.stops.forEach((s, n) => (s.m || []).forEach(m => { if (n === S.i || (n < S.i && m[4])) out.push([m, n === S.i]); }));
    return out;
  }

  // ---------- drawing (the time machine calls it after the world's states) ----------
  function draw(ctx, pt, proj, path, dark, toLand) {
    const T = S.T; if (!T) return;
    const y = storyY(), TM = GG.TimeMachine;
    ctx.save();
    const fillAs = (k, draw, isl) => { // (isl: a piece of small islands, drawn with no outline, which would hide them)
      const H = T.H[k]; if (!H) return;
      ctx.beginPath(); draw();
      ctx.globalAlpha = H.light ? (dark ? 0.4 : 0.45) : dark ? 0.78 : 0.82;
      ctx.fillStyle = H.col; ctx.fill();
      if (H.hatch) {
        if (!S.hatch) { const c = document.createElement("canvas"); c.width = c.height = 8; const x = c.getContext("2d"); x.strokeStyle = "rgba(0,0,0,.45)"; x.lineWidth = 1.4; x.beginPath(); x.moveTo(-2, 10); x.lineTo(10, -2); x.moveTo(-2, 2); x.lineTo(2, -2); x.moveTo(6, 10); x.lineTo(10, 6); x.stroke(); S.hatch = ctx.createPattern(c, "repeat"); }
        ctx.globalAlpha = 0.9; ctx.fillStyle = S.hatch; ctx.fill();
      }
      if (!isl) { ctx.globalAlpha = 0.95; ctx.lineWidth = 0.8; ctx.strokeStyle = dark ? "#0b1417" : "#ffffff"; ctx.stroke(); }
    };
    // the states drawn as Cliopatria has them (`pol`: they run on out to sea, so they're cut to the land as the map draws
    // it), then the story's own pieces on top (cut to the coast by the builder)
    const polRows = T.polMap.size ? TM.rows.filter(r => { const h = T.polMap.get(r.p); return h && holderAt(h, y); }) : [];
    if (polRows.length) {
      ctx.save(); toLand(ctx);
      polRows.forEach(r => fillAs(holderAt(T.polMap.get(r.p), y), () => path(r.g)));
      ctx.restore();
    }
    const big = new Map(); // holder -> its biggest piece (on the globe: each area is worked out once), for its name
    T.pieces.forEach(p => {
      const k = holderAt(p.f.properties.held, y); if (!k) return;
      fillAs(k, () => path(p.f), p.f.properties.isl);
      if (!big.has(k) || big.get(k).ga < p.a) big.set(k, { ga: p.a, c: p.c, g: p.f });
    });
    if (T.polMap.size) TM.rows.forEach(r => {
      const h = T.polMap.get(r.p); const k = h && holderAt(h, y); if (!k) return;
      if (r.ga === undefined) { r.ga = d3.geoArea(r.g); r.c = d3.geoCentroid(r.g); }
      if (!big.has(k) || big.get(k).ga < r.ga) big.set(k, { ga: r.ga, c: r.c, g: r.g });
    });
    ctx.restore(); ctx.globalAlpha = 1;
    // the moment's markers and their labels come first (where they are matters); then each holder's name once, on its
    // biggest piece, biggest first, if there's room and it doesn't cover a label already placed
    ctx.font = "600 12px Barlow, system-ui, sans-serif"; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.lineJoin = "round";
    const boxes = [], hits = b => boxes.some(o => b[0] < o[2] && b[2] > o[0] && b[1] < o[3] && b[3] > o[1]);
    // the part of the map a name can go: on the canvas, and above the story's bar
    const cv = ctx.canvas, CW = cv.clientWidth || cv.width, bar = $("stBar");
    const CH = bar && !bar.hidden ? Math.min(cv.clientHeight || cv.height, bar.getBoundingClientRect().top - cv.getBoundingClientRect().top - 8) : cv.clientHeight || cv.height;
    const inView = b => b[0] >= 2 && b[2] <= CW - 2 && b[1] >= 2 && b[3] <= CH;
    const age = performance.now() - S.shownAt;
    const marks = markersNow().map(([m, fresh]) => {
      const p = pt([m[1], m[2]]); if (!p) return null;
      const s = fresh && age < 900 ? 1 + 0.6 * Math.sin(Math.PI * age / 900) : 1;
      const lw = m[3] && m[0] !== "flag" ? ctx.measureText(m[3]).width : 0;
      // (an icon's label goes to its right, or to its left if it would run off the map)
      const left = m[0] !== "label" && lw && p[0] + ICON + 6 + lw > CW - 2;
      boxes.push(m[0] === "label" ? [p[0] - lw / 2 - 3, p[1] - 9, p[0] + lw / 2 + 3, p[1] + 9] : left ? [p[0] - ICON - 6 - lw, p[1] - ICON - 2, p[0] + ICON + 2, p[1] + ICON + 2] : [p[0] - ICON - 2, p[1] - ICON - 2, p[0] + ICON + 6 + lw, p[1] + ICON + 2]);
      return [m, p, s, left];
    }).filter(Boolean);
    [...big.entries()].map(([k, b]) => { b.a = path.area(b.g); return [k, b]; }).sort((x, y) => y[1].a - x[1].a).forEach(([k, b]) => {
      if (b.a < 900) return;
      const p0 = pt(b.c); if (!p0) return;
      const name = T.H[k].short || T.H[k].n, w = ctx.measureText(name).width;
      if (w > Math.sqrt(b.a) * 2.2) return;
      // its middle, or, if a label is there already, a spot nearby that's still on the piece
      const s = w * 0.6;
      for (const [dx, dy] of [[0, 0], [0, 22], [0, -22], [0, 44], [0, -44], [s, 0], [-s, 0], [s, 30], [-s, 30], [s, -30], [-s, -30]]) {
        const p = [p0[0] + dx, p0[1] + dy], box = [p[0] - w / 2 - 3, p[1] - 9, p[0] + w / 2 + 3, p[1] + 9];
        if (hits(box) || !inView(box)) continue;
        const ll = dx || dy ? proj.invert && proj.invert(p) : b.c; // (the middle too: a state's can be off it)
        if (!ll || !d3.geoContains(b.g, ll)) continue;
        boxes.push(box);
        ctx.lineWidth = 3; ctx.strokeStyle = dark ? "rgba(11,20,23,0.85)" : "rgba(255,255,255,0.9)"; ctx.strokeText(name, p[0], p[1]);
        ctx.fillStyle = dark ? "#e4ecee" : "#17262b"; ctx.fillText(name, p[0], p[1]);
        break;
      }
    });
    marks.forEach(([m, p, s, left]) => drawMarker(ctx, m[0], p[0], p[1], s, m[3], dark, left));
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
  // (states: the time machine's there, smallest first; none out at sea. at(dx, dy): the place that many pixels from the tap)
  function tap(ll, states, at) {
    const T = S.T; if (!T) return false;
    const y = storyY();
    const inBox = (b, [x, yy]) => (b[0][0] <= b[1][0] ? x >= b[0][0] && x <= b[1][0] : x >= b[0][0] || x <= b[1][0]) && yy >= b[0][1] && yy <= b[1][1];
    const pieceAt = q => T.pieces.filter(p => holderAt(p.f.properties.held, y) && inBox(p.b, q) && d3.geoContains(p.f, q)).sort((a, b) => a.a - b.a)[0];
    let hit = pieceAt(ll);
    if (!hit && T.polMap.size) {
      const r = states.find(r => { const h = T.polMap.get(r.p); return h && holderAt(h, y); });
      if (r) { holderCard(holderAt(T.polMap.get(r.p), y), y, null); return true; }
    }
    // (a tap that just misses is on the nearest piece: their coast is coarser than the map's, and Mogadishu is a hair off it)
    for (let r = 4; at && !hit && r <= 8; r += 4) for (let i = 0; !hit && i < 8; i++) { const q = at(r * Math.cos(i * Math.PI / 4), r * Math.sin(i * Math.PI / 4)); if (q) hit = pieceAt(q); }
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
    $("lcMore").innerHTML = H.flagNote ? `<p class="dspnote">${escH(H.flagNote)}</p>` : "";
    const box = $("lcFollow"); box.textContent = ""; box.dataset.sig = ""; // (the time machine's "Follow ...", from another card)
    if (fl) flagCredits().then(c => { // (the flag's author and licence, from Wikimedia Commons)
      const x = c[fl];
      if (x && $("lcName").textContent === H.n) $("lcMore").insertAdjacentHTML("beforeend", `<p class="flagcredit">Flag: ${escH([x.artist && x.artist.length < 80 ? x.artist : "", x.licence].filter(Boolean).join(" · "))} (<a href="${escH(x.page)}" target="_blank" rel="noopener">Wikimedia Commons</a>)</p>`);
    });
    GG.TimeMachine.api.cardShown();
  }
  let creditsP = null;
  const flagCredits = () => creditsP || (creditsP = getJSON("data/flags/hist/credits.json").catch(() => { creditsP = null; return {}; }));

  async function start(id, opts = {}) {
    const TM = GG.TimeMachine;
    if (!TM || !TM.active()) return false;
    let t;
    try { t = await TL.load(id); } catch (e) { TM.api.toast("This story isn't ready yet", 2600); return false; }
    stop(false);
    S.T = prep(t); S.i = 0; S.onExit = opts.onExit || null; S.from = opts.from || ""; // (from: "list" or "card", js/app.js; an empire's own chip gives none)
    TM.setStory({ draw, tap, muted: t.context !== false, own: t.own || null });
    $("stTitle").textContent = t.title;
    // (its name goes in the box at the top, and its sources in the time machine's credit, which folds away to the ⓘ)
    S.before = [["target", t.title], ["tmCredit", t.credit]].filter(([, x]) => x).map(([id, x]) => { const was = $(id).textContent; $(id).textContent = x; return [id, was]; });
    $("stRange").max = t.stops.length - 1;
    $("stBar").hidden = false;
    $("mapwrap").classList.add("hasst");
    TM.api.hideCard();
    go(0, "jump");
    play(opts.play !== false);
    return true;
  }
  // end the story (from its ✕, or the time machine closing): back to the time machine's own slider
  function stop(callExit = true) {
    if (!S.T) return;
    clearTimeout(S.timer); clearInterval(S.roll); cancelAnimationFrame(S.raf);
    S.T = null; S.playing = false;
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
  $("stQuit").onclick = () => stop(true);

  TL.story = {
    start, stop,
    get on() { return !!S.T; }, get from() { return S.T ? S.from : ""; }, get data() { return S.T; }, get index() { return S.i; }, get playing() { return S.playing; },
    go: i => go(i, "jump"), play, markersNow: () => (S.T ? markersNow() : []), activeHolders: () => (S.T ? activeHolders(storyY()) : []),
  };
})();
