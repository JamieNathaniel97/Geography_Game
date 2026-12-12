// Gaia Quest menu prototypes (UX_research_plan.md, stage 3): the shared engine for versions A–E.
//  - screens: <section data-screen="id">; UX.go(id) moves forward and the phone's back gesture (or any .back button)
//    goes to the screen before, exactly like the in-app back;
//  - the pretend game (3 questions on a skeleton map), Learn, stats, settings and the time machine, the same in every
//    version so only the menus differ;
//  - the test helper: the Tasks tab on the right lists the tasks; "Start" and "Done" time each one and count the taps
//    in between; everything is kept on the phone (localStorage) for the results page (index.html).
(function () {
  "use strict";
  const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
  const UX = (window.UX = {});
  let VERSION = "?", stack = [];

  // ---------- screens ----------
  function show(id) {
    $$("section[data-screen]").forEach(s => s.classList.toggle("on", s.dataset.screen === id));
    window.scrollTo(0, 0);
    const s = $(`section[data-screen="${id}"]`);
    if (s && s.dataset.tab) $$(".tabbar button").forEach(b => b.classList.toggle("on", b.dataset.tab === s.dataset.tab));
    if (UX.onShow) UX.onShow(id);
  }
  UX.go = (id, replace) => {
    if (replace) { stack[stack.length - 1] = id; history.replaceState({ id, n: stack.length }, ""); }
    else { stack.push(id); history.pushState({ id, n: stack.length }, ""); }
    show(id); log("screen", id);
  };
  UX.back = () => { if (stack.length > 1) history.back(); };
  UX.home = id => { stack = [id]; history.pushState({ id, n: 1 }, ""); show(id); log("screen", id); };
  let ignorePop = false, sheetOpen = false;
  window.addEventListener("popstate", e => {
    if (ignorePop) { ignorePop = false; return; }          // (the sheet's own history entry, closed by its ✕)
    const sh = $(".sheet"); if (sh) { sh.remove(); sheetOpen = false; log("back", "close card"); return; } // back closes a card first
    if (stack.length > 1) stack.pop();
    const id = stack[stack.length - 1] || (e.state && e.state.id);
    if (id) { show(id); log("back", id); }
  });

  // ---------- the tap log and tasks ----------
  const KEY = () => "gqux." + VERSION;
  const data = () => { try { return JSON.parse(localStorage.getItem(KEY())) || { taps: [], tasks: {} }; } catch (e) { return { taps: [], tasks: {} }; } };
  const save = d => { try { localStorage.setItem(KEY(), JSON.stringify(d)); } catch (e) { /* private mode */ } };
  let current = null; // the task being timed
  function log(kind, what) {
    const d = data();
    d.taps.push({ t: Date.now(), kind, what: String(what).slice(0, 60), task: current });
    if (d.taps.length > 3000) d.taps.splice(0, d.taps.length - 3000);
    save(d);
  }
  document.addEventListener("click", e => {
    const el = e.target.closest("button, a, .blob, summary");
    if (!el || el.closest(".uxpanel, .uxtasks")) return;
    log("tap", (el.dataset.log || el.textContent || "").replace(/\s+/g, " ").trim() || el.className);
  }, true);

  function tasksPanel(tasks) {
    const wrap = document.createElement("div");
    wrap.innerHTML = `<div class="uxtasks"><button type="button">Tasks</button></div><div class="uxnow"></div>
      <div class="uxpanel"><div class="in"><button type="button" class="tbtn" data-close style="float:right">Close</button>
      <h2>Tasks: version ${VERSION}</h2><p>Try each task without help. Tap <b>Start</b>, do it, then come back here and tap <b>Done</b>
      (or <b>Gave up</b>). Times and taps are kept on this phone; the <a href="index.html#results">results page</a> shows them.</p>
      <ol></ol><p><button type="button" class="tbtn" data-reset>Clear this version's results</button></p></div></div>`;
    document.body.appendChild(wrap);
    const panel = wrap.querySelector(".uxpanel"), list = wrap.querySelector("ol"), now = wrap.querySelector(".uxnow");
    const draw = () => {
      const d = data();
      list.innerHTML = tasks.map((t, i) => {
        const r = d.tasks[i];
        const st = r && r.end ? `<i> ${r.gaveUp ? "gave up" : "done"} in ${Math.round((r.end - r.start) / 1000)} s, ${r.taps} taps</i>` : "";
        return `<li class="${r && r.end ? "done" : current === i ? "now" : ""}">${t}${st}
          ${current === i ? `<button data-done="${i}">Done</button><button data-gave="${i}">Gave up</button>` : `<button data-start="${i}">${r && r.end ? "Again" : "Start"}</button>`}</li>`;
      }).join("");
      now.textContent = current === null ? "" : `Task ${current + 1}: ${tasks[current]}`;
      now.classList.toggle("on", current !== null);
    };
    wrap.querySelector(".uxtasks button").onclick = () => { draw(); panel.classList.add("on"); };
    wrap.querySelector("[data-close]").onclick = () => panel.classList.remove("on");
    wrap.querySelector("[data-reset]").onclick = () => { if (confirm("Clear the results for this version?")) { save({ taps: [], tasks: {} }); current = null; draw(); } };
    list.addEventListener("click", e => {
      const b = e.target.closest("button"); if (!b) return;
      const d = data();
      if (b.dataset.start !== undefined) {
        current = +b.dataset.start; d.tasks[current] = { start: Date.now(), taps: 0 }; save(d);
        panel.classList.remove("on"); UX.restart(); draw(); return;
      }
      const i = +(b.dataset.done ?? b.dataset.gave), r = d.tasks[i];
      r.end = Date.now(); r.gaveUp = b.dataset.gave !== undefined;
      r.taps = d.taps.filter(x => x.task === i && x.kind === "tap").length;
      save(d); current = null; draw();
    });
    draw();
  }

  // ---------- the pretend game ----------
  const PLACES = {
    world: [["Brazil", 18, 52, 30, 26, "BRA", "Brasília"], ["Japan", 82, 22, 10, 16, "JPN", "Tokyo"], ["Kenya", 54, 50, 14, 14, "KEN", "Nairobi"],
      ["France", 47, 18, 12, 12, "FRA", "Paris"], ["Canada", 16, 10, 30, 18, "CAN", "Ottawa"], ["Australia", 76, 66, 22, 18, "AUS", "Canberra"]],
    europe: [["France", 20, 40, 22, 22, "FRA", "Paris"], ["Spain", 10, 64, 22, 18, "ESP", "Madrid"], ["Germany", 44, 26, 18, 20, "DEU", "Berlin"],
      ["Italy", 46, 56, 12, 26, "ITA", "Rome"], ["Poland", 66, 22, 18, 16, "POL", "Warsaw"], ["Norway", 44, 2, 16, 20, "NOR", "Oslo"]],
    africa: [["Egypt", 58, 6, 18, 16, "EGY", "Cairo"], ["Nigeria", 26, 34, 18, 16, "NGA", "Abuja"], ["Kenya", 64, 44, 14, 14, "KEN", "Nairobi"],
      ["Congo", 42, 50, 18, 16, "COD", "Kinshasa"], ["South Africa", 42, 76, 24, 16, "ZAF", "Pretoria"], ["Morocco", 16, 6, 18, 14, "MAR", "Rabat"]],
  };
  const flagSrc = p => `../../data/flags/${p[5]}.webp`; // (the app's own flags: flag emoji don't show on Windows)
  const NAMES = { world: "the world", europe: "Europe", africa: "Africa", asia: "Asia", namerica: "North America", samerica: "South America", oceania: "Oceania" };
  UX.NAMES = NAMES;
  UX.prefs = { timer: true, sound: true };
  UX.last = null; // the last game played, for "Play again"
  // opts: { mode: "find"|"capital"|"flag"|"name"|"continent", region, into: section element, kids, onEnd }
  UX.game = opts => {
    UX.last = opts;
    const sec = opts.into, region = PLACES[opts.region] ? opts.region : opts.region === "europe" ? "europe" : opts.region === "africa" ? "africa" : "world";
    const places = PLACES[region], order = places.slice().sort(() => Math.random() - 0.5).slice(0, 3), results = [];
    const first = !localStorage.getItem("gqux.tip." + VERSION + opts.mode);
    let q = 0;
    const askText = p => opts.mode === "capital" ? `Which country's capital is ${p[6]}?` : opts.mode === "flag" ? "Which country has this flag?"
      : opts.mode === "name" ? "Tap any country, then type its name" : `Tap ${p[0]} on the map`;
    const draw = (picked) => {
      const p = order[q];
      sec.querySelector(".gamebody").innerHTML = `
        <div class="banner"><div class="what">${opts.kids ? "" : { find: "Find the country", capital: "Find by capital", flag: "Find by flag", name: "Name the countries", continent: "Find the place" }[opts.mode] + " · " + NAMES[opts.region || "world"]}</div>
          ${opts.mode === "flag" ? `<img class="flagimg" src="${flagSrc(p)}" alt="A flag">` : ""}
          <div class="ask">${opts.kids ? `Where is ${p[0]}?` : askText(p)}</div>
          <div class="row"><span>Question ${q + 1} of 3</span>${UX.prefs.timer && !opts.kids ? "<span>⏱ 0:0" + (q * 7 + 4) + "</span>" : ""}</div></div>
        ${first && q === 0 ? `<div class="tip">👆 ${opts.kids ? "Tap the right place on the map!" : "Tap the country on the map. Small countries have a circle round them."}</div>` : ""}
        <div class="map">${places.map(c => `<button type="button" class="blob" data-log="map: ${c[0]}" data-n="${c[0]}" style="left:${c[1]}%;top:${c[2]}%;width:${c[3]}%;height:${c[4]}%${opts.kids ? ";font-size:15px" : ""}">${c[0]}</button>`).join("")}
          <span class="note">Skeleton map: the real game uses the real map</span></div>`;
      sec.querySelectorAll(".blob").forEach(b => b.onclick = () => answer(b.dataset.n));
    };
    const answer = n => {
      if (q >= order.length) return;
      localStorage.setItem("gqux.tip." + VERSION + opts.mode, "1");
      const p = order[q], ok = n === p[0];
      results.push({ want: p[0], got: n, ok }); UX.lastResults = results;
      sec.querySelectorAll(".blob").forEach(b => { if (b.dataset.n === p[0]) b.classList.add("good"); else if (b.dataset.n === n) b.classList.add("bad"); });
      const msg = sec.querySelector(".ask");
      msg.textContent = ok ? (opts.kids ? "Great job! ⭐" : "Right!") : (opts.kids ? `Good try! That was ${n}. ${p[0]} is the green one.` : `That was ${n}. ${p[0]} is in green.`);
      if (opts.kids && UX.prefs.sound) UX.say(msg.textContent);
      q++;
      setTimeout(() => { if (q < order.length) draw(); else opts.onEnd(results); }, ok ? 900 : 1900);
    };
    draw();
  };
  // the end of a game: the score, a new best, the answers, and the three next steps
  UX.results = (sec, results, kids) => {
    const n = results.filter(r => r.ok).length;
    sec.querySelector(".resbody").innerHTML = `<div class="results"><div class="big">${n} / ${results.length}</div>
      ${kids ? `<p style="font-size:22px">${n === results.length ? "Amazing! ⭐⭐⭐" : n ? "Well done! ⭐" : "Good try! Let's go again!"}</p>` : `<p class="best">${n === results.length ? "Perfect! New best score 🎉" : n ? `${n} right first time` : "Keep going: you'll get them next time"}</p>`}</div>
      <ul class="answers">${results.map(r => `<li><span>${r.want}</span>${r.ok ? `<span class="ok">✓</span>` : `<span class="no">✗ you tapped ${r.got}</span>`}</li>`).join("")}</ul>`;
  };
  UX.say = t => { try { if (!UX.prefs.sound || !window.speechSynthesis) return; speechSynthesis.cancel(); speechSynthesis.speak(Object.assign(new SpeechSynthesisUtterance(t.replace(/[⭐🎉👆]/g, "")), { rate: 0.95 })); } catch (e) { /* no speech */ } };

  // ---------- Learn: tap a country for its card ----------
  UX.learn = (sec, kids) => {
    const places = PLACES.world;
    sec.querySelector(".learnbody").innerHTML = `<p class="lead">${kids ? "Tap a country to hear about it!" : "Tap any country to learn about it."}</p>
      <div class="map">${places.map(c => `<button type="button" class="blob" data-log="learn: ${c[0]}" data-n="${c[0]}" style="left:${c[1]}%;top:${c[2]}%;width:${c[3]}%;height:${c[4]}%">${c[0]}</button>`).join("")}
      <span class="note">Skeleton map</span></div>`;
    sec.querySelectorAll(".blob").forEach(b => b.onclick = () => {
      const c = places.find(p => p[0] === b.dataset.n);
      sec.querySelectorAll(".blob").forEach(x => x.classList.toggle("sel", x === b));
      UX.sheet(`<button type="button" class="x" data-x aria-label="Close">✕</button><h2><img class="flagimg sm" src="${flagSrc(c)}" alt=""> ${c[0]}</h2>
        <p>Capital: <b>${c[6]}</b></p>${kids ? `<button type="button" class="go ghost" data-say>🔊 Hear about ${c[0]}</button>` : `<button type="button" class="more">More facts ›</button>`}`);
      if (kids) document.querySelector("[data-say]").onclick = () => UX.say(`${c[0]}. Its capital is ${c[6]}.`);
    });
  };
  UX.sheet = html => {
    UX.closeSheet();
    const s = document.createElement("div"); s.className = "sheet"; s.innerHTML = html; document.body.appendChild(s);
    const x = s.querySelector("[data-x]"); if (x) x.onclick = UX.closeSheet;
    if (!sheetOpen) { history.pushState({ sheet: true }, ""); sheetOpen = true; }
  };
  // close a card: with its ✕ (its history entry goes too) or silently (restart)
  UX.closeSheet = silent => {
    const s = $(".sheet"); if (s) s.remove();
    if (sheetOpen) { sheetOpen = false; if (!silent) { ignorePop = true; history.back(); } }
  };

  // ---------- the other shared screens ----------
  UX.timemachine = sec => {
    sec.querySelector(".tmbody").innerHTML = `<p class="lead">Slide through 5,000 years of history, or type a year.</p>
      <div class="map" style="display:grid;place-items:center"><div style="text-align:center"><div style="font:700 56px var(--display)" class="tmyear">1914</div>
      <div class="tmwhat" style="color:var(--muted)">20th century · 84 states and empires</div></div><span class="note">Skeleton map</span></div>
      <div class="pad"><input type="range" min="-3000" max="2024" value="1914" style="width:100%" aria-label="Year" class="tmrange">
      <div style="display:flex;gap:8px;margin-top:8px"><input class="tminput" inputmode="numeric" placeholder="Type a year, like 1500" style="flex:1;min-height:44px;border-radius:10px;border:1px solid var(--line);padding:0 10px;font:inherit;background:var(--panel);color:var(--fg)">
      <button type="button" class="tbtn" data-gotoyear>Go</button></div></div>`;
    const set = y => { y = Math.max(-3000, Math.min(2024, Math.round(y))); sec.querySelector(".tmyear").textContent = y < 0 ? `${-y} BC` : y; sec.querySelector(".tmrange").value = y;
      sec.querySelector(".tmwhat").textContent = y < 500 ? "Ancient world" : y < 1500 ? "Medieval world" : y < 1800 ? "Early modern" : "Modern world"; log("year", y); };
    sec.querySelector(".tmrange").oninput = e => set(+e.target.value);
    sec.querySelector("[data-gotoyear]").onclick = () => { const v = sec.querySelector(".tminput").value, m = /(\d+)\s*(bc)?/i.exec(v); if (m) set(m[2] ? -m[1] : +m[1]); };
  };
  UX.settings = sec => {
    const row = (k, label, small) => `<div class="row2"><span><b>${label}</b><br><small style="color:var(--muted)">${small}</small></span><button type="button" class="switch${UX.prefs[k] ? " on" : ""}" data-k="${k}" aria-label="${label}" data-log="setting: ${label}"></button></div>`;
    sec.querySelector(".setbody").innerHTML = row("timer", "Timer", "Show a clock while you play") + row("sound", "Sound", "Sounds and read-aloud") +
      `<div class="row2"><span><b>Theme</b><br><small style="color:var(--muted)">Follows your phone</small></span><span>Auto</span></div>`;
    sec.querySelectorAll(".switch").forEach(b => b.onclick = () => { UX.prefs[b.dataset.k] = !UX.prefs[b.dataset.k]; b.classList.toggle("on", UX.prefs[b.dataset.k]); });
  };
  UX.stats = sec => {
    sec.querySelector(".statbody").innerHTML = [["Games played", 23], ["Best: Countries of Europe", "44 / 47"], ["Best: Flags of the world", "131 / 197"], ["Countries you know well", 112], ["Day streak", "4 days 🔥"]]
      .map(([k, v]) => `<div class="stat"><span>${k}</span><b>${v}</b></div>`).join("");
  };

  // ---------- the shared screens, added to the page ----------
  // o: { kids, backLabel, chooseAnother(): where "Choose another game" goes, extraTop(id): extra top-bar html }
  UX.addShared = o => {
    const app = $(".app"), top = (title, extra = "") => `<div class="top"><button type="button" class="back">‹ ${o.backLabel || "Back"}</button><h1>${title}</h1>${extra}</div>`;
    app.insertAdjacentHTML("beforeend", `
      <section data-screen="game">${top("", `<button type="button" class="tbtn" data-giveup>${o.kids ? "Stop" : "Give up"}</button>`)}<div class="gamebody"></div></section>
      <section data-screen="results">${top(o.kids ? "All done!" : "Results")}<div class="resbody"></div>
        <button type="button" class="go" data-again>Play again</button>
        <button type="button" class="go ghost" data-another>${o.kids ? "Pick another game" : "Choose another game"}</button></section>
      <section data-screen="learn">${top(o.kids ? "Explore the world" : "Learn about the world")}<div class="learnbody"></div></section>
      <section data-screen="history">${top("Historical figures")}<p class="lead">Famous people from history. Where were they born, and where did they die?</p>
        <div class="opts" data-pick><button type="button" class="opt on" data-v="where"><span class="rec">Start here</span><b>Where?</b><small>A person comes up: tap where they were born, then where they died</small></button>
        <button type="button" class="opt" data-v="who"><b>Who?</b><small>Two places are shown: name the person</small></button></div>
        <details class="adv"><summary>More options (difficulty, rounds, category, era)</summary><p class="lead">Easy · 10 rounds · all categories · all eras</p></details>
        <button type="button" class="go" data-histstart>Start</button></section>
      <section data-screen="tm">${top("Time machine")}<div class="tmbody"></div></section>
      <section data-screen="settings">${top("Settings")}<div class="setbody"></div></section>
      <section data-screen="stats">${top(o.kids ? "My stars" : "Your scores")}<div class="statbody"></div></section>`);
    const sec = id => $(`section[data-screen="${id}"]`);
    sec("game").querySelector("[data-giveup]").onclick = () => { if (UX.lastResults) UX.end(UX.lastResults.concat()); };
    sec("results").querySelector("[data-again]").onclick = () => UX.play(UX.last, true);
    sec("results").querySelector("[data-another]").onclick = () => o.chooseAnother();
    sec("history").querySelector("[data-pick]").onclick = e => { const b = e.target.closest(".opt"); if (b) sec("history").querySelectorAll(".opt").forEach(x => x.classList.toggle("on", x === b)); };
    sec("history").querySelector("[data-histstart]").onclick = () => UX.play({ mode: "find", region: "world", label: "Historical figures" });
    UX.timemachine(sec("tm")); UX.settings(sec("settings")); UX.stats(sec("stats")); UX.learn(sec("learn"), o.kids);
    UX.onShow = id => { if (id === "settings") UX.settings(sec("settings")); };
    UX.kids = !!o.kids;
  };
  // start a game (replace: Play again, so back still goes to the menu, not the old results)
  UX.play = (g, replace) => {
    const s = $('section[data-screen="game"]');
    s.querySelector("h1").textContent = g.label || "";
    UX.lastResults = [];
    UX.game({ ...g, kids: UX.kids, into: s, onEnd: r => UX.end(r) });
    if (replace) { UX.closeSheet(true); history.back(); setTimeout(() => UX.go("game"), 60); } else UX.go("game");
  };
  UX.end = r => { UX.results($('section[data-screen="results"]'), r, UX.kids); UX.go("results", true); };

  // ---------- start ----------
  UX.init = (version, tasks, homeId) => {
    VERSION = version;
    UX.restart = () => { UX.closeSheet(true); UX.home(homeId); };
    stack = [homeId]; history.replaceState({ id: homeId, n: 1 }, ""); show(homeId);
    document.addEventListener("click", e => { if (e.target.closest(".back")) { e.preventDefault(); UX.back(); } });
    tasksPanel(tasks);
  };
  UX.TASKS = ["Start a game: find the countries of Africa.", "Change it to finding capitals instead.", "Play the flags of Europe.",
    "Find the Historical figures game and start it.", "Look up facts about Japan.", "Get back to the main menu from a game.",
    "Turn the timer off.", "Open the time machine and go to the year 1500.", "Find your best scores.", "After a game, see which answers you got wrong."];
  UX.KIDS_TASKS = ["Start a game.", "Find 3 countries.", "Go back to the start.", "Hear about Japan.", "(Grown-up) Turn the sound off."];
})();
