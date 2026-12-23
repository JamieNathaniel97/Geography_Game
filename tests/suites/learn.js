// The menu's Play / Learn (the user, 2026-12-22: Play has a score, Learn doesn't): Learn's three tiles, each its own page;
// ‹ Back and the phone's back button go page, tiles; ‹ Menu on a map returns to the page it was opened from; the scored
// history games stay in Play › More games.
T.run(async () => {
  const { $, W } = T;
  await T.ready();
  const seen = id => $(id).offsetHeight > 0;
  const tap = async (box, v, ms = 250) => { $(box).querySelector(`[data-v="${v}"]`).click(); await W(ms); };
  const press = () => { document.body.dispatchEvent(new PointerEvent("pointerdown", { bubbles: true })); return GG.testBack(); };
  const tiles = async () => { if ($("setup").hidden) { $("menuBtn").click(); await W(300); } if (!seen("pgMain")) { $("learnBack").click(); await W(150); } await tap("setupTabs", "learn"); };
  const PAGES = [["countries", "Countries today", "learnPanel"], ["history", "History", "tmPanel"], ["earth", "The Earth", "earthPanel"]];
  const only = id => PAGES.every(([, , p]) => seen(p) === (p === id));
  if ($("setup").hidden) { $("menuBtn").click(); await W(300); }

  T.eq("two tabs", [...$("setupTabs").children].map(b => b.textContent).join(", "), "Play, Learn");
  await tap("setupTabs", "learn");
  T.eq("Learn has three tiles", [...$("learnTiles").querySelectorAll(".ltile b")].map(b => b.firstChild.textContent).join(", "), "Countries today, History, The Earth");
  T.check("…large, and nothing to start until one is opened", [...$("learnTiles").querySelectorAll(".ltile")].every(b => b.offsetHeight >= 96) && !seen("startBar") && !seen("tabGame"));
  for (const [v, title, id] of PAGES) {
    await tap("learnTiles", v, 400);
    T.check(`${title}: its own page`, only(id) && !seen("pgMain") && $("learnTitle").textContent === title && document.querySelector("#setup .mcol").scrollTop === 0);
    T.check(`${title}: one Start`, [$("startBtn"), $("tmStart")].filter(b => b.offsetHeight > 0).length === 1, $("startLabel").textContent);
    $("learnBack").click(); await W(200);
    T.check(`${title}: ‹ Back to the tiles`, seen("learnTiles") && only(null));
    await tap("learnTiles", v, 300); press(); await W(300);
    T.check(`${title}: the phone's back button too`, seen("learnTiles") && only(null) && !$("setup").hidden);
  }
  press(); await W(300);
  T.eq("back on the tiles: the exit message", $("menuToast").hidden ? "" : $("menuToast").textContent, "Press back again to exit");

  // Countries today: the world's map, then ‹ Menu
  await tap("learnTiles", "countries"); $("startBtn").click();
  T.check("Countries today opens the map", await T.until(() => $("setup").hidden && seen("map"), 8000)); await W(1500);
  $("menuBtn").click(); await W(400);
  T.check("‹ Menu: back to Countries today", only("learnPanel") && $("learnTitle").textContent === "Countries today");
  // a chosen country: the back button clears it first, then the page
  await tap("segLearnData", "countries"); $("learnSearch").value = "France"; $("learnSearch").dispatchEvent(new Event("input")); await W(200);
  await tap("learnList", "FRA"); press(); await W(300);
  T.check("the back button takes the chosen country off first", only("learnPanel") && $("learnChip").hidden && !$("learnSearch").hidden);
  press(); await W(300); T.check("…then goes to the tiles", seen("learnTiles"));

  // The Earth
  await tap("learnTiles", "earth"); $("startBtn").click();
  T.check("The Earth opens Earth mode", await T.until(() => $("setup").hidden && seen("layersBtn"), 10000)); await W(500);
  $("menuBtn").click(); await W(400);
  T.check("‹ Menu: back to The Earth", only("earthPanel"));

  // History: a typed year; one empire
  await tiles(); await tap("learnTiles", "history", 500);
  $("tmFromYear").value = "44 BC"; $("tmFromYear").dispatchEvent(new Event("input")); await W(150); $("tmStart").click();
  T.check("History opens at a typed year", await T.until(() => GG.TimeMachine.active() && GG.TimeMachine.year === -44, 12000), GG.TimeMachine.year);
  $("menuBtn").click(); await W(500);
  T.check("‹ Menu: back to History", only("tmPanel") && !GG.TimeMachine.active());

  // the scored ones: in Play
  $("learnBack").click(); await W(150); await tap("setupTabs", "game"); $("moreBtn").click(); await W(300);
  T.check("More games keeps the four scored history games, and no time machine", ["tgFind", "tgWar", "tgSides", "hcOpen"].every(seen) && !$("tmOpen") && !/time machine/i.test($("tabMore").textContent));
  $("tgFind").click();
  T.check("Find the empire starts from there", await T.until(() => GG.TimeMachine.active() && GG.TmGames.state && GG.TmGames.state.q, 20000));
  $("menuBtn").click(); await W(500);
  T.check("…and returns there", seen("tabMore") && seen("tgFind") && !seen("pgLearn"));
  // Help says where things are
  $("moreBack").click(); await W(150); $("helpBtn").click(); await W(200);
  T.check("Help: Learn's three parts", ["Countries today", "History", "The Earth"].every(t => $("tabHelp").textContent.includes(t)));
});
