// The History games (History_games.md; jobs/history_games.md): H1 historical figures, H2 famous battles, H3 famous
// shipwrecks. Two kinds of game for each:
//   "where": a person, battle or ship comes up; tap where (H1: where they were born, then where they died)
//   "which": the symbols are shown on the map; name the person, battle or ship (typing, or 4 choices)
// Shared: distance scoring (100 within 25 km, 0 from 12,500 km, log scale), Hint (zooms to the area, halves the
// round; landmarks: a second one names the country, for a third), rounds of 10, 20, 50 or the whole set (Marathon), personal bests, and the end-of-game summary.
// The app (js/app.js) starts a game with GG.History.start(cfg, api); the map (js/mapview.js) draws this file's marks
// through main.overlay, and passes taps to GG.History.onPoint.
(function () {
  const GG = (window.GG = window.GG || {});
  const $ = id => document.getElementById(id);
  const esc = s => String(s).replace(/[&<>"]/g, ch => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[ch]));
  const R_EARTH = 6371;

  // ---------- the games ----------
  const TOPICS = {
    people: { file: "data/people.json", noun: "person", nouns: "people", title: "Historical figures",
      kinds: [["all", "All"], ["leader", "Leaders"], ["scientist", "Scientists and inventors"], ["artist", "Artists and architects"],
        ["writer", "Writers and poets"], ["composer", "Composers and musicians"], ["philosopher", "Philosophers"], ["explorer", "Explorers"]],
      kindLabel: "Category", whichBtn: "Who?", levels: true,
      where: "Where were they born, and where did they die?", which: "Who is it?" },
    battles: { file: "data/battles.json", noun: "battle", nouns: "battles", title: "Famous battles",
      kinds: [["all", "All"], ["land", "Land"], ["naval", "Naval"], ["siege", "Sieges"]],
      kindLabel: "Type", whichBtn: "Which battle?",
      where: "Where was it fought?", which: "Which battle was it?" },
    wrecks: { file: "data/wrecks.json", noun: "ship", nouns: "shipwrecks", title: "Famous shipwrecks",
      kinds: [["all", "All"], ["war", "Sunk in war"], ["peace", "Sunk in peace"]],
      kindLabel: "Type", whichBtn: "Which ship?", eras: ["all", "early", "1800s", "1900s"], // (too few ancient or medieval wrecks)
      where: "Where did it sink?", which: "Which ship was it?" },
    // F7 landmarks (World_features_games.md; data/landmarks.json, tools/build_landmarks.py): no eras (the built years from
    // Wikidata are patchy, so the game doesn't use them); a third game, the photo: tap where the place in the picture is
    landmarks: { file: "data/landmarks.json", noun: "landmark", nouns: "landmarks", title: "Landmarks",
      kinds: [["all", "All"], ["ancient7", "Ancient Seven Wonders"], ["new7", "New Seven Wonders"], ["natural", "Natural wonders"],
        ["religious", "Religious sites"], ["ruins", "Ancient ruins"], ["castle", "Castles and palaces"], ["tower", "Towers and skyscrapers"],
        ["monument", "Monuments and statues"], ["building", "Famous buildings"], ["bridge", "Bridges"], ["wonder-site", "Old towns and sites"]],
      kindLabel: "Set", whichBtn: "Which landmark?", eras: ["all"], photo: true,
      levels: true, fresh: true, hint2: true, // (Easy: well known, Hard: obscure; the ones not met lately come first; a second hint)
      where: "Where is it?", which: "Which landmark is it?", photoText: "A photo comes up, without its name: tap where it is." },
  };
  // the landmarks' kinds as words (the card), and the sets
  const LM_KIND = { natural: "Natural wonder", religious: "Religious site", ruins: "Ancient ruins", castle: "Castle or palace", tower: "Tower",
    monument: "Monument", statue: "Statue", building: "Building", bridge: "Bridge", "wonder-site": "Historic place" };
  const LM_SET = { ancient7: "One of the Seven Wonders of the Ancient World", new7: "One of the New Seven Wonders of the World (2007)" };
  // landmarks outside the world map's countries: what the card and the second hint call the place
  const TERRITORY = { ATA: "Antarctica", GIB: "Gibraltar", GRL: "Greenland", HKG: "Hong Kong", MAC: "Macau", PRI: "Puerto Rico", PYF: "French Polynesia" };
  const isWhere = () => cfg.game === "where" || cfg.game === "photo"; // (the photo game is a "where" game with a picture)
  const ERAS = [["all", "All"], ["ancient", "Ancient (before 500)"], ["medieval", "Medieval (500–1500)"], ["early", "1500–1800"],
    ["1800s", "1800s"], ["1900s", "1900 and later"]];
  const eraOf = y => (y < 500 ? "ancient" : y < 1500 ? "medieval" : y < 1800 ? "early" : y < 1900 ? "1800s" : "1900s");
  const yearText = y => (y < 0 ? `${-y} BC` : String(y));

  // ---------- scoring ----------
  // the user's curve (2026-12-22, chosen on a globe of the points): 100 within 25 km, then from 99 down a log scale to 0 at
  // 12,500 km and beyond. SOFT (km) is how gently it starts to fall: 25 would be a plain log of the distance.
  const FULL_KM = 25, ZERO_KM = 12500, SOFT = 700;
  const score = d => (d <= FULL_KM ? 100
    : Math.max(0, Math.round(99 * (1 - Math.log(1 + (d - FULL_KM) / SOFT) / Math.log(1 + (ZERO_KM - FULL_KM) / SOFT)))));
  const km = (a, b) => d3.geoDistance(a, b) * R_EARTH;
  // distance to a battle's area: 0 inside, else to its nearest edge point
  function kmToArea(ll, area) {
    if (d3.geoContains(area, ll)) return 0;
    let best = Infinity;
    const walk = c => { if (typeof c[0] === "number") best = Math.min(best, km(ll, c)); else c.forEach(walk); };
    walk(area.geometry ? area.geometry.coordinates : area.coordinates);
    return best;
  }
  const fmtKm = d => (d < 1 ? "spot on" : d < 10 ? `${d.toFixed(1)} km away` : `${Math.round(d).toLocaleString("en-GB")} km away`);

  // ---------- forgiving names for "which" games ----------
  const SHIP_PREFIX = /^(rms|hms|ss|uss|mv|ms|hmhs|hmas|hmcs|sms|km|rv|ssn|ts|mts)\s+/i;
  function namesOf(topic, it) {
    const n = it.name.replace(/\s*\(.*\)\s*$/, "");
    const out = [n];
    if (topic === "people") {
      // the part before a comma ("Diana, Princess of Wales"), or before " of " after a number ("Henry VIII of England");
      // the last name, but not a number, a title or an epithet ("VIII", "Jr.", "the Great", "Malcolm X"); the single names
      // people are known by ("Jesus", "Galileo") are in the data's "also" (tools/people_aliases.py)
      const head = n.split(",")[0].trim(), numbered = head.match(/^(.+?\s[IVXL]+)\s+of\s+/);
      if (head !== n) out.push(head);
      if (numbered) out.push(numbered[1]);
      const parts = head.split(/\s+/), last = parts[parts.length - 1];
      if (parts.length > 1 && !/\s(the|of)\s/i.test(head) && !/^([IVXL]+|Jr\.?|Sr\.?|fils|.)$/.test(last)) out.push(last);
    }
    if (topic === "battles") out.push(n.replace(/^(battle|siege|sack|bombing|raid|attack|fall|capture)\s+(of|on|at)\s+(the\s+)?/i, ""));
    if (topic === "wrecks") out.push(n.replace(SHIP_PREFIX, ""));
    if (topic === "landmarks") { out.push(n.replace(/^the\s+/i, "")); if (it.title && it.title !== it.name) out.push(it.title.replace(/\s*\(.*\)\s*$/, "")); }
    return [...new Set(out.concat(it.also || []))].filter(Boolean);
  }

  // ---------- state ----------
  let api = null, cfg = null, T = null, items = [], rounds = [], round = 0, total = 0, results = [], phase = "idle";
  let guesses = [], hinted = 0, typed = null; // hinted: how many hints this round has had
  const data = {};

  async function load(topic) {
    if (!data[topic]) {
      const r = await fetch(TOPICS[topic].file);
      if (!r.ok) throw new Error("no data");
      data[topic] = GG.unpack(await r.json()); // (a battle's area: coordinates packed, tools/geopack.py)
    }
    return data[topic];
  }
  // which items a game draws from: kind, era, region (the continent boxes of the app's regions)
  function pick(all, c = cfg) {
    const cfg = c; // (the menu counts what each choice would give: GG.History.count)
    const inBox = (ll, box) => !box || (ll && ll[0] >= box[0][0] && ll[0] <= box[1][0] && ll[1] >= box[0][1] && ll[1] <= box[1][1]);
    return all.filter(it => {
      if (TOPICS[cfg.topic].levels && cfg.level && (it.level || "obscure") !== (cfg.level === "easy" ? "famous" : "obscure")) return false;
      const y = cfg.topic === "people" ? it.born : it.year;
      if (cfg.era !== "all" && eraOf(y) !== cfg.era) return false;
      if (cfg.kind !== "all") {
        if (cfg.topic === "people" && it.kind !== cfg.kind) return false;
        if (cfg.topic === "battles" && (cfg.kind === "naval" ? !it.naval : cfg.kind === "siege" ? !it.siege : it.naval || it.siege)) return false;
        if (cfg.topic === "wrecks" && (cfg.kind === "war") !== !!it.war) return false;
        if (cfg.topic === "landmarks" && !(it.sets.includes(cfg.kind) || it.kind === cfg.kind || (cfg.kind === "monument" && it.kind === "statue"))) return false;
      }
      if (cfg.topic === "landmarks" && cfg.game === "photo" && !it.img) return false; // (the photo game: only those with a photo)
      const lls = cfg.topic === "people" ? [it.bll, it.dll] : [it.ll];
      return lls.every(ll => ll) && lls.some(ll => inBox(ll, cfg.box));
    });
  }

  // the ones already met, oldest first, kept on the device (one list per topic)
  const seenKey = () => `gg.hist.seen.${cfg.topic}`;
  function seenIds() { try { const a = JSON.parse(localStorage.getItem(seenKey()) || "[]"); return Array.isArray(a) ? a : []; } catch (e) { return []; } }
  function markSeen(x) {
    try { localStorage.setItem(seenKey(), JSON.stringify(seenIds().filter(id => id !== x.id).concat(x.id))); } catch (e) { /* no storage */ }
  }

  // ---------- starting and ending ----------
  GG.History = {
    TOPICS, ERAS,
    // how many a choice would give (the menu greys out choices with too few: fewer than 4)
    async count(c) { try { return pick(await load(c.topic), c).length; } catch (e) { return 0; } },
    MIN: 4,
    // (tests: the wrong choices the game would offer for a person, by name, in the game being played)
    choicesFor(name) { const x = (data[cfg.topic] || []).find(o => o.name === name); return x ? wrongChoices(x, 3).map(o => o.name) : null; },
    async start(c, a) {
      api = a; cfg = c; T = TOPICS[cfg.topic];
      let all;
      try { all = await load(cfg.topic); } catch (e) { api.toast(`The ${T.nouns} aren't ready yet`, 3000); return false; }
      items = pick(all);
      if (items.length < 4) { api.toast(`Not enough ${T.nouns} for that choice: try All`, 3000); return false; }
      rounds = d3.shuffle(items.slice());
      // fewer repeats (the user, 2026-12-22): the ones never met first, then the ones met longest ago
      if (T.fresh) { const at = new Map(seenIds().map((id, i) => [id, i + 1])); rounds.sort((a, b) => (at.get(a.id) || 0) - (at.get(b.id) || 0)); }
      rounds = d3.shuffle(rounds.slice(0, cfg.length === "all" ? items.length : +cfg.length));
      round = 0; total = 0; results = []; pics = new Map(); got = new Set(); closeReview();
      api.main.overlay = draw; api.main.noMarkers = true;
      $("histBar").hidden = false;
      newRound();
      return true;
    },
    onPoint(view, x, y) {
      if (phase === "review") { const at = view.lonLatAt(x, y); if (at) reviewTap(view, at); return true; }
      if (phase !== "where") return true;   // between rounds, taps do nothing (but are used up)
      const ll = view.lonLatAt(x, y);
      if (!ll) return true;
      guesses.push(ll);
      if (guesses.length >= (cfg.topic === "people" ? 2 : 1)) reveal(); else { prompt(); api.main.requestDraw(); }
      return true;
    },
    stop() { phase = "idle"; closeReview(); layout(); if (api) { api.main.overlay = null; api.main.noMarkers = false; api.main.requestDraw(); } $("histBar").hidden = true; $("histEnd").hidden = true; $("histScore").hidden = true; },
    active: () => phase !== "idle",
  };

  // the points: on the map, top left (the score row under the banner is left free for a long name's second line)
  function setScore() {
    $("score").textContent = "";
    $("histScore").innerHTML = `Round <b>${round + 1}</b> of ${rounds.length}<br><b>${total}</b> points`;
    $("histScore").hidden = false;
  }
  // ---------- a round ----------
  const it = () => rounds[round];
  function newRound() {
    guesses = []; hinted = 0; typed = null;
    phase = isWhere() ? "where" : "which";
    $("histHint").hidden = !isWhere(); $("histHint").disabled = false; hintLabel("Hint (half points)");
    if (T.fresh) markSeen(it());
    $("histSkip").hidden = phase !== "which"; // (Don't know: shows the answer and moves on, 0 points; UX_PORT.md)
    hidePhoto(); if (GG.Photo) GG.Photo.close();
    rounds.slice(round, round + 3).forEach(ready); // (this round's picture and the next two)
    $("histNext").hidden = true;
    $("histChoices").innerHTML = ""; $("histChoices").hidden = true;
    $("histInput").hidden = true; $("histInput").value = "";
    $("histCard").hidden = true;
    folded = false; if (cfg.game === "photo") $("histPhotoBox").hidden = false; // (its room is there before the map is placed)
    layout();
    api.unlockZoom();
    if (isWhere()) api.home();
    else fitTo(answerPoints(), 0.5, MIN_VIEW);
    if (cfg.game === "which") setupAnswer();
    api.lockZoom(isWhere());
    prompt();
    api.main.requestDraw();
  }
  function answerPoints() { const x = it(); return cfg.topic === "people" ? [x.bll, x.dll] : [x.ll]; }
  // never closer than this many degrees across, so the land around a place shows where it is (the user, 2026-12-12:
  // "battles sometimes zoom too much"; it was 4° for the answer, enough to lose the country around a close guess)
  const MIN_VIEW = 12;
  function fitTo(pts, padFrac, minDeg = MIN_VIEW) {
    const lons = pts.map(p => p[0]), lats = pts.map(p => p[1]);
    let w = Math.min(...lons), e = Math.max(...lons), s = Math.min(...lats), n = Math.max(...lats);
    const span = Math.max(e - w, n - s, minDeg), pad = span * padFrac;
    w -= pad; e += pad; s -= pad; n += pad;
    const cx = (w + e) / 2, cy = (s + n) / 2, half = Math.max(e - w, n - s) / 2;
    api.main.fitBox([[cx - half, Math.max(-85, cy - half)], [cx + half, Math.min(85, cy + half)]]);
  }
  // Wikidata's descriptions often end with the years, "(1882–1971)", which the prompt already shows
  const plainDesc = d => (d || "").replace(/\s*\([^()]*\d{3,4}[^()]*\)\s*$/, "");
  function prompt() {
    const x = it(), where = isWhere();
    let step = where ? T.where : T.which;
    if (where && phase === "where" && cfg.topic === "people") step = guesses.length ? "Now tap where they died" : "Tap where they were born";
    $("eyebrow").innerHTML = `${esc(T.title)}<span class="beta">Beta</span> · ${esc(step)}`;
    let t;
    if (cfg.topic === "people") t = where ? `${x.name} · ${yearText(x.born)}–${yearText(x.died)}` : "Who was born and died here?";
    else if (cfg.topic === "battles") t = where ? `${x.name} · ${yearText(x.year)}${x.end && x.end !== x.year ? "–" + yearText(x.end) : ""}` : `⚔ ${yearText(x.year)}: which battle?`;
    else if (cfg.topic === "landmarks") {
      t = cfg.game === "photo" ? "Where is this?" : where ? x.name : "Which landmark is this?";
      if (cfg.game === "photo" && phase === "where") showPhoto(x);
    }
    else t = where ? `${x.name} · ${yearText(x.year)}` : `Sunk in ${yearText(x.year)}: which ship?`;
    $("target").textContent = t;
    $("target").hidden = false;
    setScore();
  }

  const hintLabel = s => { $("histHint").lastChild.textContent = " " + s; };
  // the country a landmark is in, as the card and the second hint say it ("Israel*": a disputed place)
  // (on a border: every country it's in)
  const countryOf = x => {
    const names = (x.isos || [x.iso]).map(i => (i && api.countryName && api.countryName(i)) || TERRITORY[i] || "").filter(Boolean);
    const n = names.length > 1 ? `${names.slice(0, -1).join(", ")} and ${names[names.length - 1]}` : names[0] || "";
    return n && n + (x.disputed ? "*" : "");
  };
  // the second hint (landmarks; the user, 2026-12-22): names the country, and the round is worth a third
  function hint2() {
    hinted = 2; $("histHint").disabled = true; $("histHint").hidden = true; // (no more hints: its message shows there)
    const c = countryOf(it());
    $("target").textContent += ` · ${c}`;
    api.toast(`It's in ${c}: this round is worth a third`, 2600);
  }
  // Hint: zoom to the area (a generous frame, slightly random, so the frame doesn't give the answer away); halves the round
  function hint() {
    if (phase !== "where") return;
    const more = T.hint2 && countryOf(it());
    if (hinted) { if (hinted === 1 && more) hint2(); return; }
    hinted = 1;
    if (more) hintLabel("Country (⅓ points)"); else $("histHint").disabled = true;
    const pts = answerPoints(), lons = pts.map(p => p[0]), lats = pts.map(p => p[1]);
    const cx = (Math.min(...lons) + Math.max(...lons)) / 2, cy = (Math.min(...lats) + Math.max(...lats)) / 2;
    const span = Math.max(14, (Math.max(...lons) - Math.min(...lons)) * 1.8, (Math.max(...lats) - Math.min(...lats)) * 1.8);
    const jx = (Math.random() - 0.5) * span * 0.4, jy = (Math.random() - 0.5) * span * 0.4;
    api.unlockZoom();
    api.main.fitBox([[cx + jx - span / 2, Math.max(-85, cy + jy - span / 2)], [cx + jx + span / 2, Math.min(85, cy + jy + span / 2)]]);
    setTimeout(() => api.lockZoom(true), 900);
    api.toast("Hint: this round is worth half", 1800);
  }

  // the answer: symbols, lines, distances, the round's score
  function reveal() {
    const x = it();
    let pts, dists;
    if (cfg.topic === "people") { dists = [km(guesses[0], x.bll), km(guesses[1], x.dll)]; pts = dists.map(score); }
    else if (cfg.topic === "battles" && x.area) { dists = [kmToArea(guesses[0], x.area)]; pts = dists.map(score); }
    else if (cfg.topic === "landmarks" && x.r) { dists = [Math.max(0, km(guesses[0], x.ll) - x.r)]; pts = dists.map(score); } // (a big area: anywhere in it counts)
    else { dists = [km(guesses[0], x.ll)]; pts = dists.map(score); }
    let s = Math.round(pts.reduce((a, b) => a + b, 0) / pts.length);
    if (hinted) s = Math.round(s / (hinted + 1)); // (one hint: half; two: a third)
    total += s;
    results.push({ item: x, score: s, dist: dists.reduce((a, b) => a + b, 0) / dists.length, dists, guesses, answers: answerPoints(), hinted });
    popScore(s);
    phase = "shown";
    hidePhoto(); // (the card shows the photo, with the name)
    $("histHint").hidden = true;
    $("target").textContent = `${x.name}: ${dists.map(fmtKm).join(" · ")} → ${s} points${hinted ? (hinted > 1 ? " (2 hints)" : " (hint)") : ""}`;
    setScore();
    showCard(x);
    $("histNext").hidden = false;
    $("histNext").textContent = round + 1 < rounds.length ? "Next ›" : "See results ›";
    layout();
    api.unlockZoom();
    fitTo(guesses.concat(answerPoints()), 0.25, MIN_VIEW); // (after the card is up: the map may have made room for it)
    api.main.requestDraw();
  }

  // "which": type the name, or choose from 4 (others of the same kind and era)
  // the wrong choices (the user, 2026-12-12: "more choices (4) and more related: all Greek philosophers or all US Founding
  // Fathers"): first from a group the answer is in (tools/people_groups.py: one of its groups, at random; from everyone in
  // the topic, not only this game's pick), then the same kind from the same era born nearby (within about 2,500 km), the
  // same kind and era, the same kind, then anyone; never two with one name
  function wrongChoices(x, n) {
    const people = cfg.topic === "people", when = o => (people ? o.born : o.year), where = o => (people ? o.bll : o.ll);
    const near = o => where(o) && where(x) && d3.geoDistance(where(o), where(x)) < 0.4;
    const g = people && x.grp && x.grp.length ? x.grp[Math.floor(Math.random() * x.grp.length)] : null;
    const everyone = data[cfg.topic] || items;
    const tiers = [
      [everyone, o => g && o.grp && o.grp.includes(g)],
      [items, o => (!people || o.kind === x.kind) && eraOf(when(o)) === eraOf(when(x)) && near(o)],
      [items, o => (!people || o.kind === x.kind) && eraOf(when(o)) === eraOf(when(x))],
      [items, o => !people || o.kind === x.kind],
      [items, () => true]];
    const out = [], names = new Set([x.name]);
    for (const [pool, t] of tiers) {
      for (const o of d3.shuffle(pool.filter(o => o !== x && !names.has(o.name) && t(o)))) {
        if (out.length >= n) break;
        out.push(o); names.add(o.name);
      }
      if (out.length >= n) break;
    }
    return out;
  }
  function setupAnswer() {
    const x = it();
    if (cfg.mc === "on") {
      const opts = d3.shuffle(wrongChoices(x, 3).concat([x])); // 4 choices: the answer and 3 related wrong ones
      $("histChoices").innerHTML = opts.map((o, i) => `<button type="button" data-i="${i}">${esc(o.name)}</button>`).join("");
      $("histChoices").hidden = false;
      $("histChoices").onclick = e => {
        const b = e.target.closest("button"); if (!b || phase !== "which") return;
        const o = opts[+b.dataset.i];
        b.classList.add(o === x ? "good" : "bad");
        if (o !== x) $("histChoices").querySelectorAll("button").forEach((bb, i) => { if (opts[i] === x) bb.classList.add("good"); });
        answered(o === x);
      };
    } else {
      const inp = $("histInput");
      inp.hidden = false; inp.placeholder = `Type the ${T.noun === "person" ? "name" : T.noun === "ship" ? "ship's name" : "battle"}`;
      // (no keyboard until the box is tapped: it would cover the map, 2026-11-29)
      inp.oninput = () => {
        if (phase !== "which") return;
        const m = GG.nameMatches({ names: namesOf(cfg.topic, x), name: x.name }, inp.value, "names");
        if (m) answered(true, m);
      };
    }
  }
  function answered(right, m) {
    const x = it(), s = right ? 100 : 0;
    total += s;
    results.push({ item: x, score: s, right, guesses: [], answers: answerPoints() });
    phase = "shown";
    $("histSkip").hidden = true;
    $("histInput").blur();
    $("target").textContent = right ? `Right: ${x.name}${m && !m.exact ? ` (you typed “${$("histInput").value.trim()}”)` : ""}` : `It was ${x.name}`;
    setScore();
    showCard(x);
    $("histNext").hidden = false;
    $("histNext").textContent = round + 1 < rounds.length ? "Next ›" : "See results ›";
  }
  function giveUpRound() {
    if (phase === "which") { answered(false); return true; }
    return false;
  }

  // the card under the map: the facts, plainly
  function showCard(x) {
    const rows = [];
    if (cfg.topic === "people") {
      const det = (pl, d) => (pl || "?") + (d ? ` (${d})` : ""); // the town, then the building or district ("London (Maida Vale)")
      rows.push(["Born", `${det(x.bp, x.bdet)}, ${yearText(x.born)}`], ["Died", `${det(x.dp, x.ddet)}, ${yearText(x.died)}`]);
    } else if (cfg.topic === "battles") {
      // who fought, who won, the losses on each side, and the war (from the Wikipedia infobox: tools/history_wiki.py)
      const side = t => (t || "").split(", ")[0].replace(/…$/, "").slice(0, 34);
      rows.push(["When", yearText(x.year) + (x.end && x.end !== x.year ? "–" + yearText(x.end) : "")]);
      if (x.war) rows.push(["War", x.war]);
      if (x.sides && x.sides.length === 2) rows.push(["Fought", `${x.sides[0]} vs ${x.sides[1]}`]);
      if (x.result) rows.push(["Result", x.result]);
      else if (x.winners && x.winners.length) rows.push(["Won by", x.winners.join(", ")]);
      if (x.strength && x.strength.some(Boolean) && x.sides && x.sides.length === 2)
        rows.push(["Strength", x.strength.map((v, i) => v ? `${side(x.sides[i])}: ${v}` : "").filter(Boolean).join(" · ")]);
      if (x.losses && x.losses.some(Boolean) && x.sides && x.sides.length === 2)
        rows.push(["Losses", x.losses.map((v, i) => v ? `${side(x.sides[i])}: ${v}` : "").filter(Boolean).join(" · ")]);
    } else if (cfg.topic === "landmarks") {
      // the country (a disputed place under the country that controls it, with an asterisk and a note: decided
      // 2026-12-12), what it is, and its set; no built year (Wikidata's are patchy and not checked by hand yet)
      const cn = countryOf(x);
      if (cn) rows.push([x.isos ? "Countries" : "Country", cn]);
      if (LM_KIND[x.kind]) rows.push(["What it is", LM_KIND[x.kind]]);
      const set = x.sets.map(s => LM_SET[s]).find(Boolean); if (set) rows.push(["", set]);
      if (x.disputed) rows.push(["*", x.disputed]);
    } else {
      rows.push(["Sank", yearText(x.year)]);
      if (x.cause) rows.push(["How it sank", x.cause]);
      if (x.warName) rows.push(["War", x.warName]);
      rows.push(["Lives lost", x.deaths === 0 ? "No lives lost" : x.deaths ? x.deaths.toLocaleString("en-GB") : "Not known"]);
      if (x.found) rows.push(["Wreck found", String(x.found)]);
      if (x.raised) rows.push(["Raised", typeof x.raised === "string" ? x.raised : "Yes: the ship is now ashore"]);
      if (x.grave) rows.push(["War grave", "Yes: protected as a war grave"]);
    }
    // portraits (people): data/people/<id>.webp, with the picture's credit and licence (tools/build_people.py --images)
    // (not loading="lazy": on phones the picture could wait for a touch before it appeared; the user, 2026-12-22)
    const img = x.img ? `<button class="hcphoto" type="button" aria-label="Look at the photo full screen"><img src="${esc(pictureOf(x))}" alt=""></button><small>${esc([x.img.credit, x.img.licence].filter(Boolean).join(" · "))}</small>` : "";
    $("histCard").innerHTML = `<div class="hcimg">${img}</div><div><b>${esc(x.name)}</b>${x.desc ? `<p>${esc(plainDesc(x.desc))}</p>` : ""}` +
      rows.map(([k, v]) => `<div class="hcrow"><span>${esc(k)}</span><span>${esc(v)}</span></div>`).join("") + `</div>`;
    $("histCard").hidden = false;
  }

  const photoOf = x => `data/landmarks/${x.id}.avif`; // (loaded a round or two ahead; the offline cache keeps the ones seen)
  const pictureOf = x => (cfg.topic === "landmarks" ? photoOf(x) : (window.GG_PORTRAITS && window.GG_PORTRAITS[x.id]) || `data/people/${x.id}.webp`); // (the preview build carries them in the page)
  // a picture fetched before it's needed, so it shows at once: a promise, kept while the game lasts. It waits for the file,
  // never for decode(): that can hang for seconds while the page draws nothing, so the photo waited for a touch (2026-12-23)
  let pics = new Map(), got = new Set();
  function ready(x) {
    if (!x || !x.img) return Promise.resolve();
    if (!pics.has(x.id)) {
      const im = new Image();
      const p = new Promise((ok, no) => { im.onload = () => { got.add(x.id); ok(im); }; im.onerror = no; });
      im.fetchPriority = "high"; // (before the map's detail, which a zoom asks for by the dozen)
      im.src = pictureOf(x); if (im.decode) im.decode().catch(() => {}); // (decoding early only makes it quicker)
      pics.set(x.id, p); p.catch(() => { if (pics.get(x.id) === p) pics.delete(x.id); }); // (failed: the next ask tries again)
    }
    return pics.get(x.id);
  }
  function hidePhoto() { $("histPhotoBox").hidden = true; $("histPhoto").hidden = true; }

  // ---------- the photo game's layout (the user, 2026-12-23: the photo covered half the globe) ----------
  // While guessing (.fold), the photo slides down to a strip when the map is dragged. The map ends where that strip starts,
  // folded or not, so it doesn't jump, and its middle is about 2/5 of the way down. Then (.split) it ends above the answer's card
  let folded = false;
  function layout() {
    const bar = $("histBar"), map = $("map"), photo = phase !== "idle" && cfg.game === "photo", guess = photo && phase === "where", split = photo && !guess;
    bar.classList.toggle("split", split); bar.classList.toggle("fold", guess); bar.classList.toggle("folded", guess && folded);
    $("histFold").hidden = !guess;
    $("histFold").textContent = folded ? "Show photo" : "Hide photo"; $("histFold").setAttribute("aria-expanded", String(!folded));
    $("histPhotoBox").setAttribute("aria-label", guess && folded ? "Show the photo" : "Look at the photo full screen");
    // (STRIP: the folded photo's height, as in the CSS; 8: the bar's gaps)
    const foot = guess ? $("mapwrap").clientHeight - STRIP - 8 - $("histFold").offsetHeight : bar.offsetTop;
    const h = photo && !bar.hidden && bar.offsetHeight ? `${Math.max(120, foot - 8)}px` : "";
    if (map.style.height === h) return;
    // (the same place stays in the middle, at the same scale)
    const m = api.main, c = m.centre(), ppd = m.pxPerDeg();
    map.style.height = h; m.resize();
    m.lookAt(c[0], c[1], Math.min(m.w, m.h) * 0.9 / ppd, false); m.requestDraw();
  }
  const STRIP = 60;
  function fold(on) { if (folded === on || phase !== "where" || cfg.game !== "photo") return; folded = on; layout(); }
  // the photo game's picture: never the last round's while this one loads; tries twice, then a tap tries again
  function showPhoto(x, tries = 0) {
    const here = () => phase === "where" && it() === x;
    const show = () => { $("histPhoto").src = pictureOf(x); $("histPhoto").hidden = false; };
    $("histPhotoBox").hidden = false; $("histPhoto").hidden = true; $("histPhotoNote").textContent = "Loading the photo…";
    if (got.has(x.id)) { show(); return; }
    ready(x).then(() => { if (here()) show(); }, () => {
      if (!here()) return;
      if (tries < 1) setTimeout(() => { if (here()) showPhoto(x, tries + 1); }, 1200);
      else $("histPhotoNote").textContent = "The photo didn't load. Tap to try again.";
    });
  }

  // ---------- the points just scored, in the middle of the map (the user, 2026-12-22) ----------
  const grade = s => (s >= 70 ? "good" : s >= 35 ? "fair" : "");
  let popT = null;
  function popScore(s) {
    const p = $("histPop"); clearTimeout(popT);
    p.hidden = true; p.className = `histpop ${grade(s)}`; p.innerHTML = `<b>+${s}</b>${s === 1 ? "point" : "points"}`;
    void p.offsetWidth; p.hidden = false; // (the reflow starts the animation again)
    popT = setTimeout(hidePop, 1700);
  }
  function hidePop() { clearTimeout(popT); $("histPop").hidden = true; }

  // ---------- the review (the user, 2026-12-22): every answer and its score, then a map of the guesses and the answers ----------
  let revSel = -1; // on the review's map: the answer picked, or -1
  const howFar = r => (r.dists ? (r.dists.length > 1 ? `Born: ${fmtKm(r.dists[0])} · Died: ${fmtKm(r.dists[1])}` : fmtKm(r.dists[0])) : r.right ? "Right" : "Not named");
  const hintText = r => (r.hinted ? ` · ${r.hinted} hint${r.hinted > 1 ? "s" : ""}` : "");
  function openReview() {
    phase = "done"; hidePop();
    $("histBar").hidden = true; $("histRevRow").hidden = true; $("histCard").hidden = true;
    $("histReview").innerHTML = `<header><button class="btn" id="histRevBack" type="button">‹ Results</button><b>${total.toLocaleString("en-GB")} points</b><button class="btn primary" id="histRevMap" type="button">Map</button></header>
      <ol>${results.map((r, i) => {
        const c = cfg.topic === "landmarks" ? countryOf(r.item) : "";
        return `<li><button type="button" data-i="${i}">${r.item.img ? `<img src="${esc(pictureOf(r.item))}" alt=""${i > 30 ? ' loading="lazy"' : ""}>` : "<i></i>"}<span>${esc(r.item.name)}` +
          `<small>${esc([c, howFar(r)].filter(Boolean).join(" · ") + hintText(r))}</small></span><strong class="${grade(r.score)}">${r.score}</strong></button></li>`;
      }).join("")}</ol>`;
    $("histReview").hidden = false; $("histEnd").hidden = true;
    $("histRevBack").onclick = () => { $("histReview").hidden = true; $("histEnd").hidden = false; };
    $("histRevMap").onclick = () => reviewMap(-1);
    $("histReview").querySelector("ol").onclick = e => { const b = e.target.closest("button"); if (b) reviewMap(+b.dataset.i); };
    if (revSel >= 0) { const b = $("histReview").querySelector(`[data-i="${revSel}"]`); if (b) b.scrollIntoView({ block: "center" }); }
    $("target").textContent = `Finished: ${total} points`;
    api.main.requestDraw();
  }
  // the map: all of them, or one picked (from the list, the arrows, or a tap on it): then its card, and the map goes to it
  function reviewMap(i, go = true) {
    phase = "review"; revSel = i;
    $("histReview").hidden = true; $("histEnd").hidden = true; $("histBar").hidden = false; $("histRevRow").hidden = false;
    ["histHint", "histSkip", "histNext", "histChoices", "histInput"].forEach(id => { $(id).hidden = true; });
    hidePhoto(); api.unlockZoom();
    const r = results[i];
    if (r) {
      showCard(r.item); $("histCard").scrollTop = 0; layout();
      $("target").textContent = `${r.item.name}: ${howFar(r)} → ${r.score} points${hintText(r).replace(" · ", ", ")}`;
      if (go) fitTo(r.guesses.concat(r.answers), 0.35, MIN_VIEW);
    } else {
      $("histCard").hidden = true; layout(); $("target").textContent = `Tap any ${T.noun} to see how you did`;
      if (go) api.home();
    }
    api.main.requestDraw();
  }
  const revStep = d => reviewMap(revSel < 0 ? (d > 0 ? 0 : results.length - 1) : (revSel + d + results.length) % results.length);
  // a tap on the review's map: the nearest guess or answer, within a finger's width
  function reviewTap(view, ll) {
    let best = -1, bd = 28 / view.pxPerDeg() * Math.PI / 180;
    results.forEach((r, i) => r.guesses.concat(r.answers).forEach(p => { const d = d3.geoDistance(ll, p); if (d < bd) { bd = d; best = i; } }));
    if (best >= 0) reviewMap(best, false);
    else if (revSel >= 0) reviewMap(-1, false);
  }
  function closeReview() { revSel = -1; $("histReview").hidden = true; $("histRevRow").hidden = true; hidePop(); if (GG.Photo) GG.Photo.close(); }
  function next() {
    if (phase !== "shown") return;
    round++;
    if (round >= rounds.length) { end(); return; }
    newRound();
  }
  function end(gaveUp) {
    phase = "done"; hidePhoto(); hidePop();
    api.unlockZoom();
    const n = results.length || 1, maxPts = rounds.length * 100;
    const where = isWhere(), dists = results.filter(r => r.dist !== undefined);
    const best = where && dists.length ? dists.reduce((a, b) => (b.dist < a.dist ? b : a)) : null;
    const worst = where && dists.length ? dists.reduce((a, b) => (b.dist > a.dist ? b : a)) : null;
    const key = `${cfg.topic}.${cfg.game}.${cfg.length}${T.fresh && cfg.level === "hard" ? ".hard" : ""}`; // (landmarks: Hard has its own best)
    let pb = {};
    try { pb = JSON.parse(localStorage.getItem("gg.hist.v1") || "{}"); } catch (e) { /* no storage */ }
    const value = cfg.length === "all" ? Math.round(total / n) : total;
    const isBest = !gaveUp && (pb[key] === undefined || value > pb[key]);
    if (isBest) { pb[key] = value; try { localStorage.setItem("gg.hist.v1", JSON.stringify(pb)); } catch (e) { /* no storage */ } }
    $("histEnd").innerHTML = `<h3>${esc(T.title)}</h3>
      <p class="big"><b>${total.toLocaleString("en-GB")}</b> of ${maxPts.toLocaleString("en-GB")}${isBest ? ' <span class="pb">New best!</span>' : ""}</p>
      <p>Average ${Math.round(total / n)} a round${where && dists.length ? ` · average distance ${Math.round(dists.reduce((a, r) => a + r.dist, 0) / dists.length).toLocaleString("en-GB")} km` : ""}</p>
      ${best ? `<p>Best: ${esc(best.item.name)} (${fmtKm(best.dist)})<br>Worst: ${esc(worst.item.name)} (${fmtKm(worst.dist)})</p>` : ""}
      ${!where ? `<p>${results.filter(r => r.right).length} of ${rounds.length} right</p>` : ""}
      <div class="row">${results.length ? '<button class="btn" id="histReviewBtn" type="button">Review answers</button>' : ""}<button class="btn primary" id="histAgain" type="button">Play again</button><button class="btn" id="histMenu" type="button">Menu</button></div>`;
    $("histEnd").hidden = false;
    if ($("histReviewBtn")) $("histReviewBtn").onclick = () => { revSel = -1; openReview(); };
    $("histAgain").onclick = () => { $("histEnd").hidden = true; GG.History.start(cfg, api); };
    $("histMenu").onclick = () => { $("histEnd").hidden = true; api.openMenu(); };
    $("histNext").hidden = true; $("histHint").hidden = true; $("histSkip").hidden = true;
    $("target").textContent = `Finished: ${total} points`;
  }

  // ---------- drawing: guesses (green, then red), answers (symbols), lines, areas ----------
  function draw(ctx, pt, proj) {
    if (phase === "review") { drawReview(ctx, pt, proj); return; }
    if (phase === "idle" || !rounds.length || round >= rounds.length) return;
    const x = it(), col = api.main.col, path = d3.geoPath(proj, ctx);
    const showAnswer = phase === "shown" || phase === "which" || phase === "done";
    // a battle's area
    if (cfg.topic === "battles" && x.area && showAnswer) {
      ctx.beginPath(); path(x.area); ctx.globalAlpha = 0.3; ctx.fillStyle = col.bad; ctx.fill(); ctx.globalAlpha = 1;
      ctx.lineWidth = 1.5; ctx.strokeStyle = col.bad; ctx.stroke();
    }
    const answers = answerPoints();
    // lines from each guess to its answer
    if (phase === "shown" && isWhere()) {
      ctx.setLineDash([5, 4]); ctx.lineWidth = 1.5; ctx.strokeStyle = col.fg;
      guesses.forEach((g, i) => { ctx.beginPath(); path({ type: "LineString", coordinates: [g, answers[Math.min(i, answers.length - 1)]] }); ctx.stroke(); });
      ctx.setLineDash([]);
    }
    // the guesses: first green, second red (H1: birth, then death)
    guesses.forEach((g, i) => {
      const p = pt(g); if (!p) return;
      ctx.beginPath(); ctx.arc(p[0], p[1], 7, 0, 2 * Math.PI);
      ctx.fillStyle = i === 0 ? col.good : col.bad; ctx.fill(); ctx.lineWidth = 2; ctx.strokeStyle = "#fff"; ctx.stroke();
    });
    if (!showAnswer) return;
    // the answer symbols, with their labels
    const syms = cfg.topic === "people" ? [["baby", x.bll, `${x.bp || ""}, ${yearText(x.born)}`], ["skull", x.dll, `${x.dp || ""}, ${yearText(x.died)}`]]
      : cfg.topic === "battles" ? [[x.naval ? "anchor" : x.siege ? "castle" : "swords", x.ll, yearText(x.year)]]
      : cfg.topic === "landmarks" ? [[x.kind === "natural" ? "mountain" : "castle", x.ll, x.name]]
      : [["wreck", x.ll, yearText(x.year)]];
    // labels: the birth place's under its symbol, the death place's above (so two close places don't overlap)
    syms.forEach(([kind, ll, text]) => {
      const p = pt(ll); if (!p) return;
      symbol(ctx, kind, p[0], p[1], col);
      const above = kind === "skull", y = above ? p[1] - 15 : p[1] + 15;
      ctx.font = "600 12px Barlow, system-ui, sans-serif"; ctx.textAlign = "center"; ctx.textBaseline = above ? "bottom" : "top";
      ctx.lineWidth = 3; ctx.strokeStyle = col.halo || col.panel; ctx.strokeText(text, p[0], y);
      ctx.fillStyle = col.fg; ctx.fillText(text, p[0], y);
    });
  }
  // the review's map: each guess (a dot) joined by a dotted line to its answer; the one picked on top, the others fainter.
  // Names where they fit without covering each other; small dots, not symbols, when there are many
  function drawReview(ctx, pt, proj) {
    const col = api.main.col, path = d3.geoPath(proj, ctx), many = results.length > 25, boxes = [];
    const order = results.map((r, i) => i).filter(i => i !== revSel); if (revSel >= 0) order.push(revSel);
    ctx.save();
    for (const i of order) {
      const r = results[i], on = i === revSel;
      ctx.globalAlpha = revSel < 0 || on ? 1 : 0.4;
      ctx.lineCap = "round"; ctx.lineWidth = on ? 3 : 2; ctx.strokeStyle = col.fg; ctx.setLineDash([0.1, on ? 7 : 6]);
      r.guesses.forEach((g, k) => { ctx.beginPath(); path({ type: "LineString", coordinates: [g, r.answers[Math.min(k, r.answers.length - 1)]] }); ctx.stroke(); });
      ctx.setLineDash([]);
      r.guesses.forEach(g => {
        const p = pt(g); if (!p) return;
        ctx.beginPath(); ctx.arc(p[0], p[1], on ? 7 : many ? 4 : 5.5, 0, 2 * Math.PI); ctx.fillStyle = r.score >= 70 ? col.good : col.bad; ctx.fill();
        ctx.lineWidth = many && !on ? 1 : 2; ctx.strokeStyle = "#fff"; ctx.stroke();
      });
      r.answers.forEach((a, k) => {
        const p = pt(a); if (!p) return;
        if (many && !on) { ctx.beginPath(); ctx.rect(p[0] - 4, p[1] - 4, 8, 8); ctx.fillStyle = col.fg; ctx.fill(); ctx.lineWidth = 1; ctx.strokeStyle = "#fff"; ctx.stroke(); }
        else symbol(ctx, cfg.topic === "people" ? (k ? "skull" : "baby") : cfg.topic === "battles" ? (r.item.naval ? "anchor" : r.item.siege ? "castle" : "swords")
          : cfg.topic === "wrecks" ? "wreck" : r.item.kind === "natural" ? "mountain" : "castle", p[0], p[1], col);
      });
    }
    ctx.font = "600 12px Barlow, system-ui, sans-serif"; ctx.textAlign = "center"; ctx.textBaseline = "top";
    for (const i of order.slice().reverse()) { // (the picked one's name first)
      const p = pt(results[i].answers[0]); if (!p) continue;
      const name = results[i].item.name, w = ctx.measureText(name).width / 2 + 3, y = p[1] + 15, b = [p[0] - w, y - 1, p[0] + w, y + 14];
      if (boxes.some(o => b[0] < o[2] && b[2] > o[0] && b[1] < o[3] && b[3] > o[1])) continue;
      boxes.push(b); ctx.globalAlpha = revSel < 0 || i === revSel ? 1 : 0.55;
      ctx.lineWidth = 3; ctx.strokeStyle = col.halo || col.panel; ctx.strokeText(name, p[0], y); ctx.fillStyle = col.fg; ctx.fillText(name, p[0], y);
    }
    ctx.restore();
  }
  // small drawn symbols (not emoji, so they look the same everywhere): baby, skull, crossed swords, anchor, castle, wreck
  function symbol(ctx, kind, x, y, col) {
    ctx.save(); ctx.translate(x, y);
    ctx.beginPath(); ctx.arc(0, 0, 13, 0, 2 * Math.PI); ctx.fillStyle = col.panel || "#fff"; ctx.fill();
    ctx.lineWidth = 2; ctx.strokeStyle = col.fg; ctx.stroke();
    ctx.fillStyle = col.fg; ctx.strokeStyle = col.fg; ctx.lineWidth = 1.6; ctx.lineCap = "round";
    if (kind === "baby") {
      ctx.beginPath(); ctx.arc(0, 1, 7, 0, 2 * Math.PI); ctx.stroke();                 // face
      ctx.beginPath(); ctx.arc(-2.5, 0, 1, 0, 2 * Math.PI); ctx.arc(2.5, 0, 1, 0, 2 * Math.PI); ctx.fill(); // eyes
      ctx.beginPath(); ctx.arc(0, 3, 2, 0.15 * Math.PI, 0.85 * Math.PI); ctx.stroke(); // smile
      ctx.beginPath(); ctx.moveTo(0, -6); ctx.quadraticCurveTo(3, -9, 1, -10); ctx.stroke(); // curl
    } else if (kind === "skull") {
      ctx.beginPath(); ctx.arc(0, -1.5, 6.5, Math.PI * 0.85, Math.PI * 2.15); ctx.lineTo(3.5, 7); ctx.lineTo(-3.5, 7); ctx.closePath(); ctx.fill();
      ctx.fillStyle = col.panel || "#fff";
      ctx.beginPath(); ctx.arc(-2.6, -1, 1.8, 0, 2 * Math.PI); ctx.arc(2.6, -1, 1.8, 0, 2 * Math.PI); ctx.fill();
      ctx.fillRect(-0.6, 2, 1.2, 2.2);
    } else if (kind === "swords") {
      [[-1, 1], [1, 1]].forEach(([sx]) => {
        ctx.beginPath(); ctx.moveTo(-7 * sx, -7); ctx.lineTo(6 * sx, 6); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(2.5 * sx, 6.5); ctx.lineTo(6.5 * sx, 2.5); ctx.stroke();
      });
    } else if (kind === "anchor") {
      ctx.beginPath(); ctx.arc(0, -6, 2, 0, 2 * Math.PI); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(0, -4); ctx.lineTo(0, 7); ctx.moveTo(-4, -1); ctx.lineTo(4, -1); ctx.stroke();
      ctx.beginPath(); ctx.arc(0, 1, 6, 0.15 * Math.PI, 0.85 * Math.PI); ctx.stroke();
    } else if (kind === "castle") {
      ctx.beginPath(); ctx.moveTo(-7, 7); ctx.lineTo(-7, -5); ctx.lineTo(-4.5, -5); ctx.lineTo(-4.5, -2); ctx.lineTo(-1.5, -2); ctx.lineTo(-1.5, -5);
      ctx.lineTo(1.5, -5); ctx.lineTo(1.5, -2); ctx.lineTo(4.5, -2); ctx.lineTo(4.5, -5); ctx.lineTo(7, -5); ctx.lineTo(7, 7); ctx.closePath(); ctx.fill();
      ctx.fillStyle = col.panel || "#fff"; ctx.beginPath(); ctx.arc(0, 4, 2.2, Math.PI, 0); ctx.lineTo(2.2, 7); ctx.lineTo(-2.2, 7); ctx.fill();
    } else if (kind === "mountain") { // a natural wonder: two peaks
      ctx.beginPath(); ctx.moveTo(-8, 6); ctx.lineTo(-2.5, -5); ctx.lineTo(1, 1); ctx.lineTo(3.5, -2); ctx.lineTo(8, 6); ctx.closePath(); ctx.fill();
    } else { // a sunken ship: a hull tilted under a wave line
      ctx.beginPath(); ctx.moveTo(-8, -6); ctx.quadraticCurveTo(-4, -8, 0, -6); ctx.quadraticCurveTo(4, -4, 8, -6); ctx.stroke();
      ctx.save(); ctx.rotate(-0.35);
      ctx.beginPath(); ctx.moveTo(-7, 1); ctx.lineTo(7, 1); ctx.lineTo(4.5, 5.5); ctx.lineTo(-5, 5.5); ctx.closePath(); ctx.fill();
      ctx.fillRect(-1, -3, 2, 4);
      ctx.restore();
    }
    ctx.restore();
  }

  // buttons
  document.addEventListener("DOMContentLoaded", () => {
    $("histHint").onclick = hint;
    $("histNext").onclick = next;
    $("histSkip").onclick = giveUpRound;
    $("histRevList").onclick = openReview;
    $("histRevAll").onclick = () => reviewMap(-1);
    $("histRevPrev").onclick = () => revStep(-1);
    $("histRevNext").onclick = () => revStep(1);
    // folding the photo game's photo: its button, a swipe, or dragging the map
    $("histFold").onclick = () => fold(!folded);
    let from = null, swiped = false;
    $("map").addEventListener("pointerdown", e => { from = [e.clientX, e.clientY]; });
    $("map").addEventListener("pointermove", e => { if (from && e.buttons && Math.hypot(e.clientX - from[0], e.clientY - from[1]) > 12) { from = null; fold(true); } });
    $("map").addEventListener("wheel", () => fold(true), { passive: true });
    let y0 = null;
    $("histPhotoBox").addEventListener("pointerdown", e => { y0 = e.isPrimary ? e.clientY : null; swiped = false; });
    $("histPhotoBox").addEventListener("pointermove", e => { if (y0 !== null && e.buttons && Math.abs(e.clientY - y0) > 24) { swiped = true; fold(e.clientY > y0); y0 = null; } });
    // (folded, a tap brings it back; the tap at the end of a swipe does nothing)
    $("histPhotoBox").addEventListener("click", e => { if (swiped || folded) { if (!swiped) fold(false); swiped = false; e.stopImmediatePropagation(); } });
    // the bar's height changes (a hint used up, a turned phone): the map follows
    if (window.ResizeObserver) new ResizeObserver(() => requestAnimationFrame(() => { if (api && phase !== "idle") layout(); })).observe($("histBar"));
    window.addEventListener("resize", () => { if (api && phase !== "idle") layout(); });
    // the pictures open full screen (js/photoview.js): the photo game's without its name
    GG.Photo.zoomable($("histPhotoBox"), () => {
      if (!$("histPhoto").hidden) return [$("histPhoto").src, ""];
      if (phase === "where" && /try again/.test($("histPhotoNote").textContent)) showPhoto(it());
      return null;
    });
    GG.Photo.zoomable($("histCard"), e => { const b = e.target.closest(".hcphoto"); return b ? [b.querySelector("img").src, $("histCard").querySelector("b").textContent] : null; });
  });
  GG.History.giveUp = () => { if (!giveUpRound()) end(true); };
  // the app's Pause card (UX_PORT.md): how far the game has got; Give up ends the whole game (no personal best)
  GG.History.over = () => phase === "done" || phase === "review";
  // the phone's back button in the review: its map -> the list -> the summary
  GG.History.back = () => {
    if (phase === "review") { openReview(); return true; }
    if (!$("histReview").hidden) { $("histRevBack").click(); return true; }
    return false;
  };
  GG.History.quit = () => { if (phase !== "idle" && phase !== "done" && phase !== "review") end(true); };
  GG.History.progress = () => ({ round: Math.min(round + 1, rounds.length), rounds: rounds.length, done: results.length, total });
  GG.History.score = score; // (for tests)
  // every landmark photo's file (the Landmarks menu's "Download photos for offline")
  GG.History.photoFiles = async () => (await load("landmarks")).filter(x => x.img).map(photoOf);
  GG.History.countryOf = x => countryOf(x); // (for tests)
  GG.History.namesOf = namesOf; // (for tests: the names accepted for an item)
  GG.History.current = () => (phase === "idle" ? null : it()); // (the tutorial demos: where to tap)
})();
