// The fixes of 2026-11-27 (and 2026-12-06: capitals two parts share are one question; the menu goes back to the country
// you were playing): a missed (red) country doesn't count as a guess; Ireland has its own page; the Countries list
// is alphabetical in each continent; the historic counties are in Learning mode only.
T.run(async () => {
  const { $, W } = T;
  await T.ready();
  const m = GG.debug.main;
  if ($("setup").hidden) $("menuBtn").click(); await W(300);
  $("setupTabs").querySelector('[data-v="game"]').click(); await W(200);
  $("segData").querySelector('[data-v="countries"]').click(); await W(300);
  for (let i = 0; i < 6; i++) { const h = $("countryList").querySelector(".chead:not(.open)"); if (!h) break; h.click(); await W(80); } // (they fold)
  for (const grp of $("countryList").querySelectorAll(".cgrp")) {
    const ct = grp.querySelector(".chead b").textContent, names = [...grp.querySelectorAll(".crow b")].map(s => s.textContent);
    const sorted = [...names].sort((a, b) => a.localeCompare(b, "en"));
    T.check(`the Countries list is alphabetical (${ct})`, names.length > 0 && JSON.stringify(names) === JSON.stringify(sorted), names.join(", "));
  }
  // a country: its row, then Next (its Choose a game page)
  const openCountry = async k => { $("countryList").querySelector(`.crow[data-v="${k}"]`).click(); await W(300); $("startBtn").click(); await W(300); };
  const tile = v => $("segGame").querySelector(`[data-v="${v}"]`);
  await openCountry("IRL");
  T.eq("Ireland's page title", $("stepChosen").textContent, "Ireland");
  T.check("Ireland's page has no UK options", $("cpOpts").hidden);
  T.check("Ireland's page has no flag games (greyed)", tile("findflag").disabled);
  tile("find").click(); await W(150); $("startBtn").click();
  await T.until(() => GG.debug.geo && /^uk/.test(GG.debug.geo.kind || ""), 8000); await W(1200);
  T.eq("an Ireland game uses the ceremonial counties' map", GG.debug.geo.kind, "ukc");
  T.eq("an Ireland game has its 32 counties", GG.debug.geo.countries.filter(c => m.active(c)).length, 32);
  $("menuBtn").click(); await W(300); $("segData").querySelector('[data-v="countries"]').click(); await W(300);
  await openCountry("GBR");
  T.eq("the UK page title", $("stepChosen").textContent, "Britain & Ireland");
  T.check("the UK page has its options", !$("cpOpts").hidden);
  T.check("the UK page has no county-set switch (games: ceremonial only)", $("cpSetField").hidden);
  T.eq("the UK page's regions", [...$("cpRegion").querySelectorAll("button")].map(b => b.textContent).join("/"), "All/England/Scotland/Wales/Ireland");
  $("setupClose").click(); await W(300);
  // a missed (red) country: tapping it again counts nothing
  await T.start("find", "europe", "flat", "world"); await W(700);
  const g = GG.debug.geo, tgt = () => g.countries.find(c => c.name === $("target").textContent.trim());
  const tapC = async c => { const p = T.screenOf(c.anchor || d3.geoCentroid(c.feature)); T.tap(p[0], p[1]); await W(400); };
  const missed = [], used = new Set();
  for (let i = 0; i < 5; i++) {
    const t = tgt(); missed.push(t); used.add(t);
    const w = g.countries.find(c => m.active(c) && !used.has(c) && c !== t && c.feature && c.name !== "Russia" && d3.geoArea(c.feature) > 3e-4);
    used.add(w); await tapC(w);
  }
  const before = $("score").textContent;
  const red = missed.filter(c => c.feature).sort((a, b) => d3.geoArea(b.feature) - d3.geoArea(a.feature))[0];
  await tapC(red);
  T.eq(`tapping a missed (red) country (${red.name}) counts nothing`, $("score").textContent, before);
  // Learning mode: Ireland from the Countries list opens its counties; back goes to the world map
  $("menuBtn").click(); await W(300); $("setupTabs").querySelector('[data-v="learn"]').click(); await W(100); $("learnTiles").querySelector('[data-v="countries"]').click(); await W(200);
  T.check("Learn: The world is ready to Discover", $("segLearnData").querySelector(".on").dataset.v === "world" && !$("startBtn").classList.contains("off"));
  $("segLearnData").querySelector('[data-v="countries"]').click(); await W(200);
  T.check("Learn: One country greys Discover until one is chosen", $("startBtn").classList.contains("off"));
  $("learnSearch").value = "Ireland"; $("learnSearch").dispatchEvent(new Event("input")); await W(200);
  $("learnList").querySelector('[data-v="IRL"]').click(); await W(200);
  T.check("…Ireland chosen (a chip), Discover ready", !$("learnChip").hidden && $("learnChip").textContent.includes("Ireland") && !$("startBtn").classList.contains("off"), $("learnChip").textContent);
  $("startBtn").click();
  await T.until(() => GG.debug.geo && /^uk/.test(GG.debug.geo.kind || ""), 8000); await W(1200);
  T.check("Learning mode: Ireland opens on its counties", /^ukc?$/.test(GG.debug.geo.kind), GG.debug.geo.kind);
  T.eq("Learning mode: Ireland's back button", $("worldBtn").textContent, "‹ World map");
  T.eq("stats: the UK has one tab", [...$("statsData").querySelectorAll("button")].map(b => b.dataset.v).filter(v => /^uk/.test(v)).join(","), "ukc");
  // 2026-12-06: in the capitals games, parts that share a capital are one question (Minsk City and Minsk Region, run from
  // Minsk; Greater London and the City of London), either part answers it and both turn green
  const byRegion = (GG.debug.datasets().find(d => d[0] === "by") || [])[1];
  await T.start("findcap", byRegion, "flat", "by"); await W(500);
  let q = GG.debug.quiz();
  T.eq("Belarus by capital: 6 questions for 7 parts (Minsk once)", q.total, 6);
  const minskCity = GG.debug.geo.countries.find(c => c.name === "Minsk City"), minskReg = GG.debug.geo.countries.find(c => c.name === "Minsk Region");
  T.eq("…Minsk City and Minsk Region are one question", q.twins(minskCity).length, 2);
  for (let i = 0; i < 8 && !q.twins(GG.debug.quiz().target).includes(minskReg); i++) { $("fwd").click(); await W(100); }
  q = GG.debug.quiz();
  if (T.check("…Minsk comes round", q.twins(q.target).includes(minskReg))) {
    const other = q.target === minskReg ? minskCity : minskReg;
    m.lookAt(other.anchor[0], other.anchor[1], 1.2, false); await W(500);
    const pt = T.screenOf(other.anchor); T.tap(pt[0], pt[1]); await W(400);
    T.check("…a tap on the other part answers it, and both turn green", q.state[minskCity.iso] === "good" && q.state[minskReg.iso] === "good",
      `${q.state[minskCity.iso]} / ${q.state[minskReg.iso]}`);
  }
  // the menu after a country's game: nothing chosen; Belarus first in One country's Recent (the user, 2026-12-21)
  const recentFirst = async () => { $("menuBtn").click(); await W(300); $("segData").querySelector('[data-v="countries"]').click(); await W(300);
    const r = $("countryList").querySelector(".crecent .crow"); if (r) { r.click(); await W(200); $("startBtn").click(); await W(300); } return r ? r.dataset.v : "no Recent"; };
  T.eq("the menu's Recent: Belarus first", await recentFirst(), "BLR");
  T.check("…which opens Belarus's games, none chosen", !$("pgGames").hidden && $("stepChosen").textContent === "Belarus" && $("startBtn").classList.contains("off"), $("stepChosen").textContent);
  $("setupClose").click(); await W(300);
  const ukcRegion = (GG.debug.datasets().find(d => d[0] === "ukc") || [])[1] || "ukc";
  await T.start("findcap", ukcRegion, "flat", "ukc"); await W(500);
  const twinNames = n => { const c = GG.debug.geo.countries.find(x => x.name === n); return c ? GG.debug.quiz().twins(c).map(t => t.name).sort().join(" + ") : "(none)"; };
  T.check("Britain by county town: London is one question", /City of London/.test(twinNames("Greater London")) && /Greater London/.test(twinNames("Greater London")), twinNames("Greater London"));
  T.check("…and Aberdeen", twinNames("Aberdeenshire").includes("City of Aberdeen"), twinNames("Aberdeenshire"));
  T.eq("…after a Britain game: Britain first", await recentFirst(), "GBR");
  T.check("…which opens the UK's games", !$("pgGames").hidden && $("stepChosen").textContent === "Britain & Ireland", $("stepChosen").textContent);
  $("setupClose").click(); await W(300);
  // 2026-12-06: the world map's grey territories open a card in Learning mode (a disputed one its dispute card), and the
  // small disputed islands are drawn and tappable
  await T.start("explore", "world", "flat", "world"); await W(1500);
  const tapAt = async (lo, la, span, tlo = lo, tla = la) => { m.lookAt(lo, la, span, false); await W(900); const p = T.screenOf([tlo, tla]); T.tap(p[0], p[1]); await W(700); return T.card(); };
  T.eq("Learning mode: a tap on Greenland (grey) opens its card", await tapAt(-42, 72, 40), "Greenland");
  T.eq("…which says whose it is", $("lcMain").textContent.includes("Denmark"), true);
  T.check("…and Greenland is highlighted", m.selGrey === "T-304", m.selGrey);
  T.eq("a tap on the Falklands' grey opens their dispute card", await tapAt(-59, -51.7, 8), "Falkland Islands (Malvinas)");
  T.eq("a tap on one of the Paracel Islands opens their card", await tapAt(111.6, 16.2, 1.5, 111.201, 15.783), "Paracel Islands");
  const fk = (m.disputes || []).find(d => d.id === "D-31");
  m.world(false); await W(300); m.draw();
  T.check("the world map's disputed areas follow its own borders (the Falklands: fitted to the 1:50m map)", !!fk && !!fk.s50 && m.disputeShapes(fk).fill === fk.s50, fk && Object.keys(fk).join(","));
  // 2026-12-06: a map's own heading that uses a shared fact's key (Iraq's "Tigris or Euphrates" is `river`) shows it once, not twice
  const iqRegion = (GG.debug.datasets().find(d => d[0] === "iq") || [])[1] || "iq";
  await T.start("explore", iqRegion, "flat", "iq"); await W(1200);
  const riv = GG.debug.geo.countries.find(c => (c.info.facts || {}).river);
  if (riv) {
    m.lookAt(riv.anchor[0], riv.anchor[1], 1.5, false); await W(600);
    const rp = T.screenOf(riv.anchor); T.tap(rp[0], rp[1]); await W(600);
    const n = [...$("lcMore").querySelectorAll("dd")].filter(x => x.textContent.trim() === riv.info.facts.river).length;
    T.eq(`${riv.name}'s river fact shows once on its card`, n, 1);
  } else T.check("Iraq has a part with a river fact", false);
});
