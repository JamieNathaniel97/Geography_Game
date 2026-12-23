// The New game menu and the country maps around it: the Countries list, Belgium's two sets, Spain's, a Belgium regions
// game, the stats tabs, Focus on Austria from the world Learning map, South Africa's enclaves, Sweden's coats of arms,
// the US and Russia timelines.
T.run(async () => {
  const { $, W } = T;
  await T.ready();
  if ($("setup").hidden) $("menuBtn").click(); await W(300);
  T.check("nothing is chosen when the menu opens: Next is greyed", $("startBtn").classList.contains("off") && !$("regions").querySelector(".on"));
  $("startBtn").click(); await W(200);
  T.eq("…and it says what to choose", $("startWarn").hidden ? "" : $("startWarn").textContent, "Please choose a place");
  $("segData").querySelector('[data-v="countries"]').click(); await W(300);
  for (let i = 0; i < 6; i++) { const h = $("countryList").querySelector(".chead:not(.open)"); if (!h) break; h.click(); await W(80); } // (they fold)
  const want = ["AUT", "CZE", "POL", "NLD", "BEL", "SWE", "ZAF", "NZL", "PRT", "COL", "CHE", "CHL", "MYS", "KOR", "PER", "EGY",
    "USA", "CAN", "GBR", "IRL", "IND", "CHN", "RUS", "AUS", "MEX", "BRA", "DEU", "JPN", "FRA", "ITA", "ESP", "NGA", "ARG"];
  const missing = want.filter(k => !$("countryList").querySelector(`.crow[data-v="${k}"]`));
  T.check("every country map is listed and can be opened", !missing.length, missing.join(", "));
  T.check("Belgium's regions set isn't listed on its own", !$("countryList").querySelector('[data-v="ber"]'));
  // a country: its row, then Next (its Choose a game page)
  const open = async k => { $("countryList").querySelector(`.crow[data-v="${k}"]`).click(); await W(300); $("startBtn").click(); await W(300); };
  const tile = v => $("segGame").querySelector(`[data-v="${v}"]`);
  const setTxt = () => [...$("cpES").querySelectorAll("button")].map(b => b.textContent + (b.classList.contains("on") ? "*" : "")).join(" | ");
  await open("BEL");
  T.check("Belgium's page shows the set switch", !$("cpESField").hidden);
  T.eq("Belgium's sets", setTxt(), "Provinces (11)* | Regions (3)");
  T.check("Belgium's flag games are shown", !tile("findflag").disabled);
  $("cpES").querySelector('[data-v="ber"]').click(); await W(300);
  T.eq("Belgium's sets after choosing Regions", setTxt(), "Provinces (11) | Regions (3)*");
  T.eq("the Find tile says Regions", tile("find").querySelector("b").textContent, "Regions");
  tile("find").click(); await W(200);
  $("startBtn").click();
  await T.until(() => GG.debug.geo && GG.debug.geo.kind === "ber", 8000); await W(800);
  T.eq("a Belgium regions game loads the regions map", GG.debug.geo.kind, "ber");
  $("statsBtn").click(); await W(400);
  T.eq("stats open on that game's map, labelled", $("statsSkill").querySelector('[data-v="country"]').textContent, "Regions");
  for (const d of ["at", "cz", "pl", "nl", "be"]) { $("statsData").querySelector(`[data-v="${d}"]`).click(); await W(150); }
  T.eq("stats tabs switch (last: Belgium's provinces)", $("statsSkill").querySelector('[data-v="country"]').textContent, "Provinces");
  $("statsClose").click(); await W(200);
  // after a game on a country's map: the menu opens with nothing chosen, and the country is first in One country's
  // Recent, with the set and region played (the user, 2026-12-21)
  $("menuBtn").click(); await W(300);
  T.check("the menu opens with nothing chosen", $("segData").querySelector(".on").dataset.v === "world" && !$("regions").querySelector(".on") && $("startBtn").classList.contains("off"));
  $("segData").querySelector('[data-v="countries"]').click(); await W(300);
  const rec = $("countryList").querySelector(".crecent .crow");
  T.check("One country: Belgium first in Recent", !!rec && rec.dataset.v === "BEL", rec ? rec.textContent : "no Recent");
  rec.click(); await W(200); $("startBtn").click(); await W(300);
  T.eq("…its games, with the regions set played", setTxt(), "Provinces (11) | Regions (3)*");
  T.check("…and no game chosen", $("startBtn").classList.contains("off") && !$("segGame").querySelector(".on"));
  $("stepBack").click(); await W(200);
  $("segData").querySelector('[data-v="countries"]').click(); await W(300);
  await open("ESP");
  T.eq("Spain's sets", setTxt(), "Communities (19)* | Provinces (52)");
  $("setupClose").click(); await W(300);
  // the world Learning map: a tap on Austria, then Focus on Austria
  await T.start("explore", "world", "flat", "world"); await W(800);
  const m = GG.debug.main, at = GG.debug.geo.byIso.AUT;
  // (twice, with a longer wait: under load the map could still be settling from the start, and the tap landed elsewhere)
  m.lookAt(14, 47.5, 20, false); await W(1000); m.lookAt(14, 47.5, 20, false); await W(500);
  const p = T.screenOf(d3.geoCentroid(at.feature)); T.tap(p[0], p[1]); await W(500);
  T.eq("a tap on Austria opens its card", T.card(), "Austria");
  T.eq("the Focus button", $("focusBtn").hidden ? "hidden" : $("focusBtn").textContent, "Focus on Austria ›");
  $("focusBtn").click(); await T.until(() => GG.debug.geo.kind === "at", 8000); await W(500);
  T.eq("Focus opens Austria's map", GG.debug.geo.kind, "at");
  T.eq("the back button", $("worldBtn").hidden ? "hidden" : $("worldBtn").textContent, "‹ World map");
  { // (the user, 2026-12-12: a clear back button on the left) at the top left of the map, clear of the map's chips
    const b = $("worldBtn").getBoundingClientRect(), mw = $("mapwrap").getBoundingClientRect();
    const chips = [...document.querySelectorAll(".mapctl > :not([hidden])")].map(e => e.getBoundingClientRect());
    const overlaps = chips.filter(c => c.width && !(c.right < b.left || c.left > b.right || c.bottom < b.top || c.top > b.bottom));
    T.check("the back button is at the top left of the map, clear of the chips", b.left - mw.left < 30 && b.top - mw.top < 30 && b.width > 60 && !overlaps.length,
      `${Math.round(b.left - mw.left)},${Math.round(b.top - mw.top)} ${Math.round(b.width)}px, ${overlaps.length} overlaps`); }
  // South Africa: Lesotho and Eswatini are in Learning mode only
  await T.start("find", "southafrica", "flat", "za"); await W(400);
  { const g = GG.debug.geo, mm = GG.debug.main;
    T.check("South Africa's game leaves out Lesotho and Eswatini", !mm.active(g.byIso["ZA-LS"]) && !mm.active(g.byIso["ZA-SZ"]) && mm.active(g.byIso["ZA-GT"])); }
  await T.start("explore", "southafrica", "flat", "za"); await W(400);
  T.check("South Africa's Learning map has Lesotho", GG.debug.main.active(GG.debug.geo.byIso["ZA-LS"]));
  // Sweden: coats of arms, not flags
  await T.start("findflag", "sweden", "flat", "se"); await W(400);
  T.eq("Sweden's emblem game is by coat of arms", $("eyebrow").textContent, "Find by coat of arms · Sweden");
  // the US and Russia Learning maps have their timelines
  for (const [reg, d] of [["usa", "us"], ["russia", "ru"]]) {
    await T.start("explore", reg, "flat", d); await W(400);
    T.eq(`${d}: the Learning map loads`, GG.debug.geo.kind, d);
    T.check(`${d}: the timeline is shown`, !$("timeline").hidden);
  }
  // More games: each game's settings open at the top, however far down the list it is (the user, 2026-12-23: Landmarks opened
  // at the end); a choice in them leaves the page where it is; Back returns to the same place in the list
  if ($("setup").hidden) $("menuBtn").click(); await W(300);
  if ($("tabMore").hidden) { $("setupTabs").querySelector('[data-v="game"]').click(); await W(100); $("moreBtn").click(); await W(200); }
  { const col = document.querySelector("#setup .mcol"), rows = [...document.querySelectorAll("#tabMore .mrow")].filter(b => b.dataset.topic || /^(tm|hc|lk|sea|st|rv|isl|rg|ap)Open$/.test(b.id));
    const late = [], lost = [];
    for (const b of rows) {
      col.scrollTop = 1e5; await W(60);
      const was = col.scrollTop, name = b.querySelector("b").firstChild.textContent;
      if (!was) { late.push(`${name}: the list doesn't scroll`); continue; }
      b.click(); await W(250);
      if (col.scrollTop > 0 || !document.querySelector("#tabMore .moregames").hidden) late.push(`${name}: ${Math.round(col.scrollTop)}px`);
      $("moreBack").click(); await W(100);
      if (Math.abs(col.scrollTop - was) > 1) lost.push(`${name}: ${Math.round(col.scrollTop)}, was ${Math.round(was)}`);
    }
    T.check(`More games: all ${rows.length} games' settings open at the top`, rows.length === 13 && !late.length, late.join("; "));
    T.check("…and Back returns to the same place in the list", !lost.length, lost.join("; "));
    document.querySelector('#tabMore [data-topic="landmarks"]').click(); await W(300);
    col.scrollTop = 1e5; await W(60); const at0 = col.scrollTop;
    $("hRegion").querySelector('[data-v="europe"]').click(); await W(300);
    T.check("…a choice further down doesn't move the page", at0 > 0 && Math.abs(col.scrollTop - at0) < 2, `${at0} -> ${col.scrollTop}`);
    $("hRegion").querySelector('[data-v="world"]').click(); await W(200); $("moreBack").click(); await W(100); }
});
