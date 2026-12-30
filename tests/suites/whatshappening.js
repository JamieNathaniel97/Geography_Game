// "What's happening" on the time machine's map, and "On this day" on Learn's History page (Empires_and_wars.md, T4; js/whatshappening.js, data/years.json).
T.run(async () => {
  const { $, W } = T;
  await T.ready();
  const TM = () => GG.TimeMachine, N = GG.Now, box = $("tmNowBox"), list = $("tmNowList"), json = async f => (await fetch(f)).json();
  const facts = i => Object.fromEntries([...(list.querySelectorAll("dl")[i] || document.createElement("dl")).querySelectorAll("dt")].map(d => [d.textContent, d.nextElementSibling.textContent.trim()]));
  const heads = () => [...list.querySelectorAll("h4")].map(h => h.textContent), rowOf = re => [...list.querySelectorAll(".nowrow")].find(b => re.test(b.textContent));
  const see = async y => { await TM().setYear(y); box.hidden || TM().closeList(); await N.open(); };

  // ---------- the file ----------
  const D = await N.load(), [battles, people, wrecks, marks, cards, empires, index] = await Promise.all(["battles", "people", "wrecks", "landmarks", "war-cards", "empires", "history/index"].map(f => json(`data/${f}.json`)));
  T.check("every battle and shipwreck of the app is in it (tools/build_years.py after a change)", battles.every(b => D.battles.some(r => r[0] === b.name && r[4][0] === b.year)) && wrecks.every(w => D.wrecks.some(r => r[0] === w.name)) && D.battles.length === battles.length && D.wrecks.length === wrecks.length,
    battles.filter(b => !D.battles.some(r => r[0] === b.name && r[4][0] === b.year)).map(b => b.name).join(", "));
  { const by = new Map(people.map(p => [p.name, p])), off = D.people.filter(([n, , b, d]) => { const p = by.get(n); return !p || (b && b[0] !== p.born) || (d && d[0] !== p.died); }); T.check("the people's years are the ones the people game has", !off.length && D.people.length > 900, off.map(p => p[0]).join(", ")); }
  { const names = new Set((marks.list || marks).map(m => m.name)); T.check("its landmarks are the app's", D.marks.every(m => names.has(m[0])), D.marks.filter(m => !names.has(m[0])).map(m => m[0]).join(", ")); }
  { const ids = new Set(cards.wars.map(w => w.id)), with_ = D.wars.filter(w => w[3]); T.check("a war with a card opens one that's there, and every card has its war", with_.every(w => ids.has(w[3])) && cards.wars.every(w => with_.some(x => x[3] === w.id)), cards.wars.filter(w => !with_.some(x => x[3] === w.id)).map(w => w.id).join(", ")); }
  T.check("the lists by year run forwards", ["pop", "city", "un"].every(k => D[k].every((r, i) => !i || r[0] > D[k][i - 1][0])) && D.big.at.every((r, i) => !i || r[0] > D.big.at[i - 1][0]) && D.rulers.every(r => r[4].every((x, i) => !i || x[0] >= r[4][i - 1][0])));
  T.check("the largest empire is one of the map's states, and never more than half the land", D.big.n.every(n => n[1].every(p => index.polities[p])) && D.big.at.every(r => r[1] < 0 || (r[3] > 0 && r[3] < 50)));
  { const real = e => { const d = e.d; if (d.length < 3) return true; const t = new Date(Date.UTC(2000, d[1] - 1, d[2])); return t.getUTCMonth() === d[1] - 1; }; let bad = [], back = []; for (let y = -3000; y <= 2026; y++) N.eventsOf(y).forEach(e => { if (!real(e)) bad.push(e.name); if (e.end && (e.end[0] - e.d[0]) * 400 + ((e.end[1] || 0) - (e.d[1] || 0)) * 32 + ((e.end[2] || 0) - (e.d[2] || 0)) < 0 && e.end.length === e.d.length) back.push(e.name); });
    T.check("every day is a real one, and nothing ends before it begins", !bad.length && !back.length, bad.concat(back).join(", ")); }

  // ---------- who ruled ----------
  { const of = (y, st) => N.rulersOf(y).filter(r => r.state === st).map(r => r.names.join(" / ")).join(" + ");
    T.eq("rulers: a year with a change has both", of(1901, "The United States"), "William McKinley / Theodore Roosevelt");
    T.eq("…a year without has one", of(1810, "Russia"), "Alexander I");
    T.eq("…a gap has nobody", of(-1700, "Egypt"), "");
    T.eq("…the last of an office shows in its last year", of(1453, "The Byzantine Empire"), "Constantine XI");
    T.eq("…and not after it", of(1454, "The Byzantine Empire"), ""); }

  // ---------- the box ----------
  await GG.tmMenu.start({ year: 1815 }); await T.until(() => TM().active() && TM().rows.length, 15000);
  T.check("the bar has the button, inside it", $("tmNow").offsetHeight > 0 && $("tmNow").getBoundingClientRect().right <= $("tmBar").getBoundingClientRect().right + 0.5);
  $("tmNow").click(); await T.until(() => !box.hidden && list.children.length, 8000);
  T.eq("it opens at the slider's year", $("tmNowYear").textContent, "1815");
  { const f = facts(0); T.check("the world: people, the largest empire, the biggest city, the states on the map", /about 1\.1 billion/.test(f.People) && /Russian Empire.*million km².*13%/.test(f["Largest empire"]) && /Beijing/.test(f["Biggest city"]) && f["On this map"] === `${TM().rows.length} states and empires`, JSON.stringify(f)); }
  { const f = facts(1); T.check("who ruled", /Alexander I/.test(f.Russia) && /James Madison/.test(f["The United States"]) && /Napoleon/.test(f.France), JSON.stringify(f)); }
  T.eq("its parts, in order", heads().join(", "), "The world, Who ruled, Wars being fought, What happened, Born"); // (nobody it knows of died in 1815)
  T.check("the Battle of Waterloo with its day; Tambora's eruption", /18 June/.test(rowOf(/Waterloo/).textContent) && !!rowOf(/Tambora/), rowOf(/Waterloo/) && rowOf(/Waterloo/).textContent);
  { const w = $("mapwrap").getBoundingClientRect(), b = box.getBoundingClientRect(), r = [...list.querySelectorAll(".nowrow")].map(e => e.getBoundingClientRect()).filter(x => x.height);
    T.check("inside the map; it scrolls; no row covers the next", b.top >= w.top - 0.5 && b.bottom <= w.bottom + 0.5 && list.scrollHeight > list.clientHeight && list.scrollWidth <= list.clientWidth && r.every((x, i) => !i || x.top >= r[i - 1].bottom - 0.5)); }
  $("tmNowNext").click(); await T.until(() => $("tmNowYear").textContent === "1816", 8000);
  T.check("› steps the year, and the map's with it", TM().year === 1816 && N.shown === 1816 && !box.hidden);
  $("tmNowPrev").click(); await T.until(() => $("tmNowYear").textContent === "1815", 8000);
  GG.testBack(); await W(200); T.check("the back button closes it, not the map", box.hidden && TM().active());
  // a place, on the map
  $("tmNow").click(); await T.until(() => !box.hidden, 8000);
  rowOf(/Waterloo/).click(); await W(500);
  { const k = TM().marking, p = k && T.screenOf(k.ll), bar = $("tmBar").getBoundingClientRect(), c = $("mapwrap").getBoundingClientRect();
    T.check("a tap on the battle shows its place, named, above the bar", box.hidden && k && k.text === "Battle of Waterloo" && Math.abs(k.ll[0] - 4.4) < 0.2 && p && p[1] > 20 && p[1] + c.top < bar.top, JSON.stringify([k, p])); }
  await TM().setYear(1816); await W(300); T.check("…until the year changes", !TM().marking);
  // the largest empire's card, a war's card
  await see(1920); list.querySelector(".nowbig").click(); await W(400);
  T.check("the largest empire opens its card (the British Empire in 1920, about 27%)", box.hidden && /British|United Kingdom/.test(T.card() || ""), T.card());
  await see(1916); rowOf(/First World War/).click(); await T.until(() => T.card() === "First World War", 8000);
  T.check("a war opens its card", box.hidden && T.card() === "First World War");
  // what can be tapped says so
  await see(1942);
  { const r = [...list.querySelectorAll(".nowrow")], says = b => /Show on map|About it/.test(b.textContent); T.check("every row that can be tapped says what it does, and no other does", r.length > 10 && r.every(b => says(b) === (b.tagName === "BUTTON")) && /Show on map/.test(rowOf(/Midway/).textContent) && /About it/.test(rowOf(/Second World War/).textContent)); }
  // more, less, nothing
  await see(1942);
  { const more = list.querySelector(".nowall"), hid = list.querySelector(".nowmore"); T.check("a long list shows six and a button for the rest", !!more && hid.hidden && /Show \d+ more/.test(more.textContent)); if (more) { const n = list.scrollHeight; more.click(); T.check("…which opens it", !hid.hidden && list.scrollHeight > n && !list.contains(more)); } }
  await see(-1000);
  { const b = [...list.querySelectorAll("[data-y]")]; T.check("a year with nothing says so, and offers the nearest ones", /1000 BC/.test(list.querySelector(".hint2").textContent) && b.length === 2 && +b[0].dataset.y < -1000 && +b[1].dataset.y > -1000, b.map(x => x.textContent).join(" | "));
    b[1].click(); await T.until(() => N.shown === +b[1].dataset.y, 8000); T.check("…a tap goes there", TM().year === +b[1].dataset.y && !!list.querySelector(".nowrow")); }
  await see(2024);
  { const f = facts(0); T.check("2024: 8.1 billion people, Russia the largest country, 193 countries in the UN; no year after it", /8\.1 billion/.test(f.People) && /Russia/.test(f["Largest country"]) && /193/.test(f["In the UN"]) && $("tmNowNext").disabled, JSON.stringify(f)); }
  await see(-3000); T.check("3000 BC: no year before it", $("tmNowPrev").disabled && heads()[0] === "The world");
  // every hundredth year has the world's numbers, and shows no "undefined"
  { const bad = []; for (let y = -3000; y <= 2024; y += 157) { await see(y); if (/undefined|NaN|null/.test(list.textContent) || !/million|billion/.test(facts(0).People)) bad.push(y); } T.check("years all along the slider read properly", !bad.length, bad.join(", ")); }
  await see(1900); await TM().follow("Roman Empire"); await W(500);
  T.check("following an empire hides it", box.hidden && $("tmNow").offsetHeight === 0); TM().unfollow(); await W(300);
  T.check("…and it's back afterwards", $("tmNow").offsetHeight > 0);
  $("tmExit").click(); await W(400);

  // ---------- on this day ----------
  { const names = (m, d) => N.onDay(m, d).map(e => e.name);
    T.check("18 June: Waterloo", names(6, 18).includes("Battle of Waterloo"), names(6, 18).join(", "));
    T.check("6 June: the Normandy landings", names(6, 6).some(n => /Normandy/.test(n)), names(6, 6).join(", "));
    const none = []; for (let m = 1; m <= 12; m++) for (let d = 1; d <= new Date(2000, m, 0).getDate(); d++) if (!N.onDay(m, d).length) none.push(`${d}/${m}`);
    T.check("nearly every day of the year has something, three at most", none.length <= 2, none.join(", ")); }
  await N.onThisDay(new Date(2026, 5, 18));
  T.check("on the History page: its date, and what happened", $("dayD").value === "18" && $("dayM").value === "6" && $("dayToday").hidden && $("dayList").querySelectorAll(".nowrow").length >= 1 && $("dayList").querySelectorAll(".nowrow").length <= 3 && !$("dayBox").hidden, $("dayBox").textContent);
  // any day
  const day = () => `${$("dayD").value}/${$("dayM").value}`, pick = (id, v) => { $(id).value = v; $(id).dispatchEvent(new Event("change")); };
  $("dayNext").click(); T.check("› goes to the next day, and Back to today comes up", day() === "19/6" && !$("dayToday").hidden, day());
  pick("dayM", 2); pick("dayD", 28); $("dayNext").click(); T.eq("29 February is a day", day(), "29/2"); $("dayNext").click(); T.eq("…and 1 March comes after it", day(), "1/3"); $("dayPrev").click(); T.eq("‹ goes back", day(), "29/2");
  pick("dayM", 1); pick("dayD", 31); pick("dayM", 4); T.check("31 January to April: the 30th, the last there is", day() === "30/4" && $("dayD").length === 30, day());
  pick("dayM", 12); pick("dayD", 31); $("dayNext").click(); T.eq("after 31 December, 1 January", day(), "1/1");
  pick("dayM", 6); pick("dayD", 6);
  { const n = $("dayList").querySelectorAll(".nowrow").length, more = $("dayList").querySelector(".nowall"); more.click(); const ys = N.onDay(6, 6, 999).map(e => e.d[0]), r = $("dayList").querySelectorAll(".nowrow");
    T.check("Show more: all the day has, in the order of their years", n === 3 && r.length > 3 && r.length === ys.length && ys.every((y, i) => !i || y >= ys[i - 1]) && !$("dayList").querySelector(".nowall"), `${n}, ${r.length}`); }
  await N.onThisDay(new Date(2026, 5, 18)); T.eq("the menu opening again keeps the day chosen", day(), "6/6");
  $("dayToday").click(); T.check("Back to today", day() === "18/6" && $("dayToday").hidden, day());
  [...$("dayList").querySelectorAll("button")].find(b => /Waterloo/.test(b.textContent)).click();
  await T.until(() => TM().active() && TM().marking, 15000);
  T.check("a tap opens the time machine in its year, at its place", TM().year === 1815 && TM().marking.text === "Battle of Waterloo");
  $("tmExit").click(); await W(300);
});
