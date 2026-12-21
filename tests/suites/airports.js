// The airport codes games (Misc_games.md; the user's fixes of 2026-12-12): the review gives the city and country; at the
// end, a list of every airport in the game, right and wrong (wrong first, with what was tapped), each row showing that
// airport on the map.
T.run(async () => {
  const { $, W } = T;
  await T.ready();
  const m = GG.debug.main, Q = () => GG.debug.quiz();
  $("menuBtn").click(); await W(300);
  $("moreBtn").click(); await W(300);
  $("apOpen").click(); await W(400);
  $("apGame").querySelector('[data-v="find"]').click(); await W(100);
  $("apLength").querySelector('[data-v="10"]').click(); await W(100);
  $("apDots").querySelector('[data-v="on"]').click(); await W(100);
  $("apStart").click();
  await T.until(() => GG.debug.geo && GG.debug.geo.kind !== "lakes" && $("setup").hidden && Q().target && Q().target.dot, 15000);
  await W(600);
  T.check("an airport game starts", !!(Q().target && Q().target.dot));
  // one right (a tap on the target), one wrong (a tap on another airport), then give up
  const tapOn = async c => { m.lookAt(c.anchor[0], c.anchor[1], 6, false); await W(400); const p = m.projection()(c.anchor); T.tap(p[0], p[1]); await W(500); };
  const first = Q().target; await tapOn(first);
  T.eq("a tap on the airport is right", Q().state[first.iso], "good");
  const second = Q().target, other = Q().order.find(c => c !== second && c.dot && d3.geoDistance(c.anchor, second.anchor) * 6371 > 300);
  await tapOn(other);
  T.eq("a tap on another airport is wrong", Q().state[second.iso], "bad");
  $("pauseBtn").click(); await W(200); $("giveup").click();
  await T.until(() => !$("results").hidden, 5000);
  T.check("the results show a list of the answers", !$("resultsList").hidden && $("resultsList").querySelectorAll(".rlrow").length === Q().total, $("resultsList").querySelectorAll(".rlrow").length + " rows");
  const rows = [...$("resultsList").querySelectorAll(".rlrow")];
  T.eq("the wrong one is first", rows[0].dataset.code, second.code);
  T.check("it says what was tapped instead", rows[0].textContent.includes("you: " + other.code), rows[0].textContent);
  T.check("each row gives the city", rows.every(r => r.querySelector("small").textContent.trim().length > 0));
  T.check("the right one is marked right", rows.some(r => r.dataset.code === first.code && r.classList.contains("ok")));
  // a row shows that airport on the map, with its city in the label
  rows[0].click(); await W(900);
  T.check("a row closes the results and shows the airport on the map", $("results").hidden && m.visible(second.anchor));
  T.check("the review label gives the airport's city", $("target").textContent.includes(second.info.city), $("target").textContent);
});
