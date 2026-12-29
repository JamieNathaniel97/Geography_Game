// The wars on the time machine's map (Empires_and_wars.md, T3; js/timemachine.js, data/war-cards.json): "Wars" opens the list of those with a story, the
// ones being fought in the slider's year first; a war's card has its facts, Before and After, and plays its story.
T.run(async () => {
  const { $, W } = T;
  await T.ready();
  const m = GG.debug.main, TM = () => GG.TimeMachine, rows = () => [...$("tmWarList").querySelectorAll(".tmpick")], chips = () => [...$("lcFollow").children];
  const facts = id => Object.fromEntries([...$(id).querySelectorAll("dt")].map(d => [d.textContent, d.nextElementSibling.textContent]));
  const { wars } = await (await fetch("data/war-cards.json")).json(), items = await GG.Timelines.index(), ids = new Set(items.map(i => i.id));
  // the file
  T.check("every war story has a card, and every card's stories are there", items.filter(i => i.war).every(i => wars.some(w => w.id === i.war && w.stories.some(s => s[0] === i.id))) && wars.every(w => w.stories.length && w.stories.every(s => ids.has(s[0]))));
  T.check("every card: its sides, why, what changed, and a view", wars.every(w => w.n && w.sides.length === 2 && w.sides.every(s => s.length) && w.why && w.changed && w.v.length === 7), wars.filter(w => !(w.why && w.changed)).map(w => w.id).join(", "));
  T.check("deaths are a low and a high number", wars.every(w => !w.deaths || (w.deaths.length === 2 && w.deaths[0] <= w.deaths[1])));
  // the list
  await GG.tmMenu.start({ year: 1916 }); await T.until(() => TM().active() && TM().rows.length, 15000);
  T.check("the bar has a Wars button, on one row with the others", $("tmWars").offsetHeight > 0 && Math.abs($("tmWars").offsetTop - $("tmFollow").offsetTop) < 3, `${$("tmFollow").offsetTop} and ${$("tmWars").offsetTop}`);
  $("tmWars").click(); await T.until(() => !$("tmWarBox").hidden, 8000);
  T.check("the list has them all, the First World War first in 1916", rows().length === wars.length && /First World War/.test(rows()[0].textContent) && /Being fought in 1916/.test($("tmWarList").textContent), rows()[0] && rows()[0].textContent);
  { const b = $("tmWarBox").getBoundingClientRect(), w = $("mapwrap").getBoundingClientRect(); T.check("…inside the map, scrolling", b.top >= w.top && b.bottom <= w.bottom && $("tmWarList").scrollHeight > $("tmWarList").clientHeight); }
  GG.testBack(); await W(200); T.check("the back button closes it", $("tmWarBox").hidden && TM().active());
  // a card
  const open = async id => { $("tmWars").click(); await T.until(() => !$("tmWarBox").hidden, 8000); rows().find(b => b.dataset.id === id).click(); await W(900); };
  await open("ww1");
  T.eq("a tap opens its card", T.card(), "First World War");
  T.check("…at the slider's year, as it's in the war", TM().year === 1916 && $("tmWarBox").hidden);
  { const f = facts("lcMain"); T.check("both sides, who won, the treaty and the deaths", /France/.test(f["Winning side"]) && /German Empire/.test(f["Other side"]) && /Versailles/.test(f["Ended with"]) && /15 to 22 million/.test(f.Deaths), JSON.stringify(f)); }
  { const f = facts("lcMore"); T.check("why, what changed, and its battles", !!f["Why it started"] && !!f["What changed"] && /Verdun/.test(f["Key battles"]), JSON.stringify(f)); }
  const chip = re => chips().find(b => re.test(b.textContent));
  T.check("Play its story, Before: 1913, After: 1919", !!chip(/Play its story/) && !!chip(/^Before: 1913$/) && !!chip(/^After: 1919$/), chips().map(b => b.textContent).join(" | "));
  const lit = async re => { chip(re).click(); await T.until(() => chip(re).getAttribute("aria-pressed") === "true", 8000); await W(300); };
  await lit(/^Before/);
  const named = re => TM().rows.some(r => re.test(TM().index.polities[r.p].n));
  T.check("Before: the map in 1913, with Austria-Hungary; the button is lit", TM().year === 1913 && named(/Austri/) && chip(/^Before/).getAttribute("aria-pressed") === "true", TM().year + ", " + chip(/^Before/).getAttribute("aria-pressed"));
  T.check("…the card makes room for the map, and its buttons stay", !$("learnCard").hidden && $("lcMain").offsetHeight === 0 && $("lcFollow").offsetHeight > 0);
  await lit(/^After/);
  T.check("After: 1919; only that one is lit", TM().year === 1919 && chip(/^After/).getAttribute("aria-pressed") === "true" && chip(/^Before/).getAttribute("aria-pressed") === "false");
  // one that a story from before tells, one with two stories, one before Christ, one that nobody won
  await open("napoleonic"); T.check("Napoleon's wars: the story that was there already", !!chip(/Play its story/) && T.card() === "Napoleonic Wars" && TM().year === 1803);
  await open("ww2"); T.eq("the Second World War: two stories to choose from", chips().filter(b => /^▶/.test(b.textContent)).length, 2);
  await open("second-punic"); T.check("years before Christ", /218 BC – 201 BC/.test($("lcSub").textContent) && !!chip(/^Before: 219 BC$/) && !!chip(/^After: 200 BC$/), $("lcSub").textContent);
  await open("korean"); T.check("a draw says so", /draw/.test(facts("lcMain")["Who won"] || ""), JSON.stringify(facts("lcMain")));
  // a tap on a state takes the card's place, buttons and all
  T.check("a state's card has no Before and After", await (async () => { const c = $("mapwrap").getBoundingClientRect(), foot = $("learnCard").getBoundingClientRect().top - c.top, p = [[127, 40], [128, 36.5], [115, 38], [105, 35]].map(ll => T.screenOf(ll)).find(q => q[1] > 80 && q[1] < foot - 10); T.tap(p[0], p[1]); await T.until(() => T.card() !== "Korean War", 4000); return T.card() !== "Korean War" && !chips().some(b => /^(Before|After)/.test(b.textContent)); })());
  // the story plays from it, and the card comes back with the bar
  await open("falklands"); chip(/Play its story/).click();
  T.check("Play its story plays it", await T.until(() => GG.Timelines.story.on && GG.Timelines.story.data.id === "falklandswar" && $("learnCard").hidden, 10000));
  GG.Timelines.story.stop(); await W(300);
  T.check("…and ends back on the time machine", TM().active() && !$("tmBar").hidden && !TM().story);
  $("tmExit").click(); await W(300);
});
