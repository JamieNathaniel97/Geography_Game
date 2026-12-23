// Earth mode (jobs/geoscience.md, stage 1): the menu tab (the layers chosen before Start), the layers, taps on every kind
// of feature on the globe and the flat map, the card folding to its name, the Layers panel, the Borders chip, leaving
// and coming back; offline (2026-12-12): every layer's files are in the offline cache or saved by Download for offline.
T.run(async () => {
  const { $, W } = T;
  await T.ready();
  const m = GG.debug.main, E = GG.Earth;
  $("menuBtn").click(); await W(300);
  $("setupTabs").querySelector('[data-v="learn"]').click(); await W(150); $("learnTiles").querySelector('[data-v="earth"]').click(); await W(200);
  T.eq("Learn › The Earth opens", $("learnTitle").textContent, "The Earth");
  T.check("it shows its panel, not Learning mode's or the main page", $("earthPanel").offsetHeight > 0 && $("learnPanel").hidden && $("pgMain").hidden);
  // the layers are chosen before Start: the same ready-made groups and checkboxes as the map's Layers panel
  const ticked = el => [...el.querySelectorAll("input:checked")].map(i => i.dataset.l).sort().join(",");
  T.eq("the Earth tab lists every layer", [...$("earthLayers").querySelectorAll("input")].map(i => i.dataset.l).join(","), "plates,boundaries,features,volcanoes,hotspots,ring,seas,straits,currents,winds,storms,quakes,live,ranges,places,craters,fossils,seafloor,climate,rivers,basins,sealevel,glaciers,iceage");
  $("earthGroups").querySelector('[data-g="3"]').click(); await W(100);
  T.eq("a group in the Earth tab ticks its layers (Oceans)", ticked($("earthLayers")), "currents,features,seas,straits");
  $("earthLayers").querySelector('[data-l="volcanoes"]').click(); await W(100);
  T.eq("…and a checkbox adds one", [...E.state.on].sort().join(","), "currents,features,seas,straits,volcanoes");
  $("startBtn").click(); await W(400);
  T.eq("Earth mode's banner", $("eyebrow").textContent, "Earth");
  T.eq("Earth mode starts with the layers chosen", [...E.state.on].sort().join(","), "currents,features,seas,straits,volcanoes");
  T.eq("…and the map's Layers panel shows them", ticked($("layerList")), "currents,features,seas,straits,volcanoes");
  T.check("the Layers button and the Borders chip are shown", !$("layersBtn").hidden && !$("bordersBtn").hidden);
  { // a clear way back at the top left (the user, 2026-12-12); the month bar, when it shows, sits below it
    const b = $("earthBack").getBoundingClientRect(), mw = $("mapwrap").getBoundingClientRect();
    T.check("Earth mode's back button is at the top left", !$("earthBack").hidden && b.left - mw.left < 30 && b.top - mw.top < 30);
    const mb = $("monthBar"), was = mb.hidden; mb.hidden = false;
    const r = mb.getBoundingClientRect(); mb.hidden = was;
    T.check("the month bar sits below the back button", r.top >= b.bottom - 1, `${Math.round(r.top)} vs ${Math.round(b.bottom)}`); }
  T.check("the map is in Earth mode (layers drawn, no country markers, no borders)", m.earth === E && m.noMarkers && !m.borders);
  const all = ["plates", "boundaries", "features", "volcanoes", "hotspots", "ring", "seas"];
  E.state.on = new Set(all);
  await Promise.all(all.map(id => E.need(id)));
  m.requestDraw(); await W(500);
  // every plate and sea the right way round: the plates add up to the whole sphere
  const pa = E.state.data.plates.features.map(f => d3.geoArea(f));
  T.check("the plates cover the sphere exactly once", Math.abs(pa.reduce((a, b) => a + b, 0) / (4 * Math.PI) - 1) < 0.001);
  const inside = E.state.data.seas.features.filter(f => d3.geoArea(f) > 2 * Math.PI).map(f => f.properties.name);
  T.check("no sea is inside out", !inside.length, inside.join(", "));
  T.metric("named features", E.state.data.features.features.length);
  T.metric("volcanoes", E.state.data.volcanoes.length);
  const tapLL = async ll => { m.lookAt(ll[0], ll[1], 40, false); await W(450); const p = T.screenOf(ll); T.tap(p[0], p[1]); await W(350); return T.card(); };
  const lineMid = f => { const g = f.geometry, l = g.type === "LineString" ? g.coordinates : g.coordinates.slice().sort((a, b) => b.length - a.length)[0]; return l[Math.floor(l.length / 2)]; };
  const feat = id => E.state.data.features.features.find(f => f.properties.id === id);
  const layers = ids => { E.state.on = new Set(ids); m.requestDraw(); return W(300); };
  for (const view of ["globe", "flat"]) {
    if (m.mode !== view) { m.setMode(view); await W(500); }
    await layers(all);
    m.lookAt(15, 37.7, 6, false); await W(600);
    const h = E.state.hits.volc.find(h => h.v.name === "Etna");
    if (T.check(`${view}: Etna is drawn`, !!h)) { T.tap(h.x, h.y); await W(400); T.eq(`${view}: a tap on Etna`, T.card(), "Etna"); }
    await T.until(() => /Sicily|Etna/.test($("lcMore").textContent), 5000);
    T.check(`${view}: Etna's card has the Smithsonian's summary`, /Sicily|Etna/.test($("lcMore").textContent));
    T.eq(`${view}: a hotspot over a volcano (Hawaii)`, await tapLL([-155.3, 19.4]), "Hawaii hotspot");
    for (const [id, name] of [["mar", "Mid-Atlantic Ridge"], ["mariana", "Mariana Trench"], ["sanandreas", "San Andreas Fault"], ["ear", "East African Rift"], ["epr", "East Pacific Rise"]])
      T.eq(`${view}: ${name}`, await tapLL(lineMid(feat(id))), name);
    await layers(all.filter(id => id !== "features"));
    const b = E.state.data.boundaries.features.find(f => f.properties.plates.includes("NZ") && f.properties.plates.includes("PA"));
    T.eq(`${view}: a plain boundary`, await tapLL(lineMid(b)), "Nazca–Pacific boundary");
    await layers(["ring"]);
    T.eq(`${view}: the Ring of Fire`, await tapLL([142.2, 11.3]), "Ring of Fire");
    await layers(["plates", "seas"]);
    T.eq(`${view}: a sea`, await tapLL([-75, 15]), "Caribbean Sea");
    T.eq(`${view}: an ocean`, await tapLL([-40, 35]), "North Atlantic Ocean");
    T.eq(`${view}: a plate, on land`, await tapLL([20, 5]), "Africa plate");
    await layers(["plates"]);
    T.eq(`${view}: the Pacific plate`, await tapLL([-150, 0]), "Pacific plate");
    T.eq(`${view}: the Nazca plate`, await tapLL([-90, -15]), "Nazca plate");
    await layers(["volcanoes"]);
    T.eq(`${view}: empty sea with only Volcanoes on`, await tapLL([-30, -40]), "(no card)");
  }
  // stage 2: the moving currents and winds (dashes on their own canvas over the map), and their cards
  await Promise.all(["currents", "winds"].map(id => E.need(id)));
  await layers(["currents", "winds"]);
  m.lookAt(-45, 30, 70, false); await W(700);
  const anim = $("earthAnim"), sum = () => { const d = anim.getContext("2d").getImageData(0, 0, anim.width, anim.height).data; let h = 0; for (let i = 3; i < d.length; i += 4 * 7) h = (h * 31 + d[i]) | 0; return h; };
  T.check("the currents and winds have their moving canvas", !!anim && !anim.hidden && anim.width === m.canvas.width);
  const f1 = sum(); await W(400); const f2 = sum();
  T.check("…and they move (two frames differ)", f1 !== f2);
  T.eq("a tap on the Gulf Stream", await tapLL(E.state.data.currents.features.find(f => f.properties.id === "gulf").geometry.coordinates[30]), "Gulf Stream");
  T.check("…a warm current's card", /Warm current/.test($("lcSub").textContent));
  // the seasons: the month bar, the monsoons coming and going, the Somali Current turning round
  T.check("the month bar shows with the currents and winds", !$("monthBar").hidden && /^[A-Z][a-z]+$/.test($("monthName").textContent));
  const somaliStart = m0 => { E.setMonth(m0); const f = E.flowsFor(m0).currents.find(x => x.properties.id === "somali"); return f.geometry.coordinates[0][1]; };
  T.check("the Somali Current flows north in July and south in January", somaliStart(7) < 0 && somaliStart(1) > 5);
  T.check("the south-west monsoon blows in July, not in January", E.flowsFor(7).winds.some(f => f.properties.id === "monsoon-sw") && !E.flowsFor(1).winds.some(f => f.properties.id === "monsoon-sw"));
  const tradeLat = m0 => E.flowsFor(m0).winds.find(f => f.properties.id === "trades-n").geometry.coordinates[0][0][1];
  T.check("the trade winds move north in July and south in January", tradeLat(7) > tradeLat(1) + 7);
  $("monthNext").click(); await W(1100); // (it glides there in about 0.6 s)
  T.check("tapping a month on glides to it and stops the months playing", $("monthName").textContent === "February" && !E.state.playing && E.state.monthF === 2);
  await layers(["winds"]);
  const tw = E.flowsFor(E.state.month).winds.find(f => f.properties.id === "trades-n").geometry.coordinates[3];
  T.eq("a tap on the trade winds", await tapLL(tw[Math.floor(tw.length / 2)]), "North-east trade winds");
  T.check("…its card shows the circulation cells", !!$("lcMain").querySelector("svg.cells"));
  // stage 3: earthquakes (USGS, M7+ since 1900 and famous smaller ones), the live feed, mountain ranges (GMBA)
  await Promise.all(["quakes", "ranges", "plates"].map(id => E.need(id)));
  T.metric("earthquakes", E.state.data.quakes.length);
  T.metric("mountain ranges", E.state.data.ranges.features.length);
  T.check("over 1,600 earthquakes of M7+ since 1900", E.state.data.quakes.filter(q => q.mag >= 6.95).length >= 1600);
  const famous = n => E.state.data.quakes.find(q => q.name === n);
  T.check("the famous ones have their names and notes (Valdivia, Tōhoku, Kobe)", ["1960 Valdivia earthquake", "2011 Tōhoku earthquake", "1995 Kobe earthquake"].every(n => famous(n) && famous(n).note));
  T.check("the 2004 quake is on the Sunda subduction zone", (famous("2004 Indian Ocean earthquake").boundary || [])[2] === "SUB");
  await layers(["quakes"]);
  T.eq("a tap on the biggest quake ever recorded", await tapLL(famous("1960 Valdivia earthquake").ll), "1960 Valdivia earthquake");
  T.check("…its card: magnitude, depth, the boundary, its energy", /9\.5/.test($("lcMain").textContent) && /shallow/.test($("lcMain").textContent)
    && /Nazca–South America/.test($("lcMain").textContent) && /times an M7\.0/.test($("lcMain").textContent), $("lcMain").textContent.slice(0, 200));
  await layers(["ranges"]);
  T.eq("a tap on the Himalayas", await tapLL([84.5, 28.6]), "Himalayas");
  T.check("…its card: how it formed and Everest", /colliding/.test($("lcSub").textContent) && /Everest/.test($("lcMain").textContent));
  T.eq("a tap on the Appalachians", await tapLL([-83.18, 35.49]), "Appalachians");
  T.eq("…ancient mountains", $("lcSub").textContent, "Ancient, worn-down mountains");
  T.eq("a tap on the Alps", await tapLL([10, 46.5]), "Alps");
  // the geological wonders and the extremes
  await E.need("places");
  T.metric("geological wonders", E.state.data.places.wonders.length);
  T.metric("extremes", E.state.data.places.extremes.length);
  const place = (list, n) => E.state.data.places[list].find(o => o.name === n).ll;
  await layers(["places"]);
  T.eq("a tap on the Grand Canyon", await tapLL(place("wonders", "Grand Canyon")), "Grand Canyon");
  T.check("…its card says how it formed", /Colorado River/.test($("lcMain").textContent));
  T.eq("a tap on the Challenger Deep", await tapLL(place("extremes", "Challenger Deep")), "Challenger Deep");
  T.check("…the deepest point in the oceans", /Deepest point/.test($("lcSub").textContent) && /10,935/.test($("lcMain").textContent));
  T.eq("a tap on Mawsynram (a weather record)", await tapLL(place("extremes", "Mawsynram")), "Mawsynram");
  // impact craters and the fossils of drift
  await Promise.all(["craters", "fossils"].map(id => E.need(id)));
  T.metric("impact craters", E.state.data.craters.length);
  await layers(["craters"]);
  const crater = n => E.state.data.craters.find(o => o.name === n).ll;
  T.eq("a tap on Chicxulub", await tapLL(crater("Chicxulub")), "Chicxulub");
  T.check("…its size, age and the dinosaurs", /180 km/.test($("lcMain").textContent) && /66 million/.test($("lcMain").textContent) && /dinosaurs/.test($("lcMain").textContent));
  T.eq("a tap on Meteor Crater", await tapLL(crater("Meteor Crater (Barringer)")), "Meteor Crater (Barringer)");
  T.eq("a tap on Tunguska (an airburst)", await tapLL(crater("Tunguska")), "Tunguska");
  await layers(["fossils"]);
  T.eq("a tap in Brazil's Mesosaurus area", await tapLL([-50, -24]), "Mesosaurus");
  T.eq("a tap in India: Glossopteris", await tapLL([78, 20]), "Glossopteris");
  T.metric("fossil sites", E.state.data.fossils.sites.length);
  T.eq("a tap on the Burgess Shale", await tapLL(E.state.data.fossils.sites.find(s => s.name === "Burgess Shale").ll), "Burgess Shale");
  T.check("…its card: the Cambrian explosion", /Cambrian/.test($("lcMain").textContent));
  // the age of the ocean floor: young at a ridge, old far from it
  await E.need("seafloor");
  const S0 = E.state.data.seafloor, dated = S0.ages.reduce((n, a) => n + (a <= 200), 0) / S0.ages.length;
  T.check(`the ocean floor ages cover the ocean floor (${Math.round(dated * 100)}% of the world)`, dated > 0.45 && dated < 0.65);
  await layers(["seafloor"]);
  const ageOf = async ll => { await tapLL(ll); const m0 = /about ([\d,]+) million/.exec($("lcName").textContent); return m0 ? +m0[1].replace(/,/g, "") : -1; };
  const ridge = await ageOf([-30, 50]), far = await ageOf([-69, 31]);
  T.check(`young on the Mid-Atlantic Ridge (${ridge} Myr), old off North America (${far} Myr)`, ridge >= 0 && ridge < 15 && far > 140);
  T.check("…its card has the age scale", !!$("lcMain").querySelector("svg.agebar"));
  T.eq("a tap on land gives no seafloor card", await tapLL([10, 50]), "(no card)");
  T.check("a tap on the North Sea: a continental shelf, its crust Caledonian (about 420 million years)", /Continental shelf: crust about 420 million/.test(await tapLL([3, 56])) && /Caledonian/.test($("lcMain").textContent), T.card());
  T.check("Hudson Bay's crust is about 1.85 billion years old", /1\.85 billion/.test(await tapLL([-85, 60])), T.card());
  // stage 4: the climate zones (Köppen-Geiger, Beck et al. 2023)
  await E.need("climate");
  await layers(["climate"]);
  T.eq("the Sahara is a hot desert", await tapLL([10, 24]), "Hot desert");
  T.eq("London is oceanic", await tapLL([-0.5, 51.8]), "Oceanic");
  T.eq("the Amazon is tropical rainforest", await tapLL([-62, -3]), "Tropical rainforest");
  T.check("…its card shows the family's zones, its own lit", !!$("lcMain").querySelector(".climsw span.on"));
  T.eq("a tap at sea gives no climate card", await tapLL([-30, 30]), "(no card)");
  T.eq("…but a tap on the Arctic Ocean gives the polar climate's card", await tapLL([0, 80]), "The Arctic");
  { const was = m.mode; if (was !== "globe") { m.setMode("globe"); await W(500); } // (the flat map stops short of Antarctica)
    T.eq("…and the Southern Ocean's, the Antarctic's", await tapLL([-120, -68]), "The Antarctic");
    if (was !== "globe") { m.setMode(was); await W(500); } }
  // the straits (tools/earth5_straits.py)
  await E.need("straits");
  await layers(["straits"]);
  T.check("the straits: 37, Hormuz and the Drake Passage among them", E.state.data.straits.length === 37 && E.state.data.straits.some(o => o.name === "Drake Passage"));
  T.eq("a tap on the Strait of Hormuz", await tapLL([56.45, 26.55]), "Strait of Hormuz");
  T.check("…what it joins, and why it matters", /Persian Gulf/.test($("lcSub").textContent) && /oil/.test($("lcMain").textContent));
  // rivers (Natural Earth), the great ones with their facts
  await E.need("rivers");
  T.metric("rivers", E.state.data.rivers.features.length);
  await layers(["rivers"]);
  const riv = n => { const f = E.state.data.rivers.features.find(x => x.properties.name === n), g = f.geometry; const l = g.type === "LineString" ? g.coordinates : g.coordinates.slice().sort((a, b) => b.length - a.length)[0]; return l[Math.floor(l.length / 2)]; };
  T.eq("a tap on the Nile", await tapLL(riv("Nile")), "Nile");
  T.check("…its length and the sea it reaches", /6,650 km/.test($("lcMain").textContent) && /Mediterranean/.test($("lcSub").textContent));
  T.eq("a tap on the Amazon", await tapLL(riv("Amazon")), "Amazon");
  // drain the ocean (NOAA ETOPO 2022): the sea level at its lowest, with the sea floor's relief over the dry ground
  // ("Drain the ocean" was a layer of its own until 2026-12-05; now a ready-made group that sets the level)
  await E.need("sealevel"); await E.need("drain");
  const dg = [...$("layerGroups").querySelectorAll("button")].find(b => b.textContent === "Drain the ocean");
  dg.click(); await W(600);
  T.check("the Drain the ocean group: the sea level at its lowest", E.state.on.has("sealevel") && E.state.level === -10500 && !$("levelBar").hidden);
  m.lookAt(-35, 30, 40, false); await W(1200);
  const px = (() => { const c = m.canvas.getContext("2d"), p = T.screenOf([-35, 30]); return [...c.getImageData(Math.round(p[0] * m.dpr), Math.round(p[1] * m.dpr), 1, 1).data]; })();
  T.check(`the drained ocean is drawn over the sea: the deep Atlantic's floor brown, not sea blue (${px.slice(0, 3)})`, px[0] > px[2] + 15);
  // its ridges and plains show, on a canvas whose blend modes draw nothing (like the user's phone's), on the graphics card
  // or without it, on the globe and the flat map
  { const phone = T.noBlend(), gl = GG.glRaster, was = m.mode, got = {};
    const rough = () => { // how much the lightness varies over the Mid-Atlantic Ridge
      const c = m.canvas.getContext("2d"), p = T.screenOf([-38, 28]), n = 60, d = c.getImageData(Math.round(p[0] * m.dpr) - n, Math.round(p[1] * m.dpr) - n, 2 * n, 2 * n).data, L = [];
      for (let i = 0; i < d.length; i += 4) L.push(0.2126 * d[i] + 0.7152 * d[i + 1] + 0.0722 * d[i + 2]);
      const a = L.reduce((s, v) => s + v, 0) / L.length; return { a, sd: Math.sqrt(L.reduce((s, v) => s + (v - a) ** 2, 0) / L.length) };
    };
    for (const mode of ["globe", "flat"]) for (const card of [true, false]) {
      if (m.mode !== mode) { m.setMode(mode); await W(500); }
      GG.glRaster = card ? gl : null; m.lookAt(-38, 28, 20, false); await W(card ? 1500 : 2500); m.draw();
      got[mode + (card ? "" : ", no card")] = rough();
    }
    GG.glRaster = gl; phone.undo(); if (m.mode !== was) { m.setMode(was); await W(500); } m.lookAt(-35, 30, 40, false); await W(600);
    const say = Object.entries(got).map(([k, v]) => `${k}: ${v.sd.toFixed(1)} about ${v.a.toFixed(0)}`).join("; ");
    T.check("the dry sea floor's ridges and plains show, whatever the canvas can do", Object.values(got).every(v => v.sd > 10) && !phone.seen.size, say);
    T.check("…the same with the graphics card or without it", ["globe", "flat"].every(k => Math.abs(got[k].a - got[k + ", no card"].a) < 12), say); }
  T.eq("a tap on the Mariana Trench, drained", await tapLL([142.2, 11.35]), "Sea level −10,500 m");
  T.check("…its depth", /about ([\d,]+) m under today's sea/.test($("lcMain").textContent) && +/about ([\d,]+) m under/.exec($("lcMain").textContent)[1].replace(/,/g, "") > 7000, $("lcMain").textContent.slice(0, 120));
  // with WebGL 2 (tests/run.py --gl): drawn on the graphics card, with a detail picture from the finer tiles once zoomed in
  if (GG.glRaster && GG.glRaster.ok()) {
    const S = E.state.data.drain;
    T.check("the drained ocean is drawn on the graphics card", !!(S.pic && S.pic._gl && S.pic._gl.tex));
    const was = m.mode; if (was !== "flat") { m.setMode("flat"); await W(500); }
    m.lookAt(150, -20, 12, false); await W(2500); m.requestDraw(); await W(400);
    const d = S.pic._gl.dets.get(m);
    T.check("zoomed in on the flat map, the finer tiles make a detail picture", !!(d && d.tex && d.L.ppd === 30), d ? `${d.cw}x${d.ch}` : "none");
    const c = m.canvas.getContext("2d"), q = T.screenOf([153.5, -21]), v = [...c.getImageData(Math.round(q[0] * m.dpr), Math.round(q[1] * m.dpr), 1, 1).data];
    T.check(`…and the Coral Sea's floor is drawn dry, brown (${v.slice(0, 3)})`, v[0] > v[2] + 15);
    if (was !== "flat") { m.setMode(was); await W(500); }
  } else T.check("(no WebGL 2 here: the pictures are drawn the old way)", true);
  // the sea level: a slider from the ice age to all the ice melted
  await E.need("sealevel");
  await layers(["sealevel"]);
  T.check("the sea-level bar shows with the layer", !$("levelBar").hidden);
  $("levelBar").querySelector('[data-lv="-120"]').click(); await W(400);
  T.check("the ice age: -120 m", E.state.level === -120 && /−120 m/.test($("levelName").textContent));
  T.eq("a tap on the North Sea at the ice age", await tapLL([3, 55]), "Sea level −120 m");
  T.check("…Doggerland was dry land", /dry land at this level/.test($("lcMain").textContent) && /Doggerland/.test($("lcMain").textContent), $("lcMain").textContent.slice(0, 160));
  $("levelBar").querySelector('[data-lv="70"]').click(); await W(400);
  T.eq("all the ice melted: a tap on London", await tapLL([-0.1, 51.5]), "Sea level +70 m");
  T.check("…London flooded", /flooded at this level/.test($("lcMain").textContent), $("lcMain").textContent.slice(0, 160));
  // a rising sea colours only the land, a falling one only the sea (each cut to the map's own coasts)
  const pxAt = ll => { const c = m.canvas.getContext("2d"), q = T.screenOf(ll); return [...c.getImageData(Math.round(q[0] * m.dpr), Math.round(q[1] * m.dpr), 1, 1).data].slice(0, 3).join(); };
  const bareThen = async (ll, lv) => { await layers([]); await W(300); const bare = pxAt(ll); await layers(["sealevel"]); $("levelBar").querySelector(`[data-lv="${lv}"]`).click(); await W(500); return [bare, pxAt(ll)]; };
  m.lookAt(-4, 49, 30, false); await W(500);
  let [b0, b1] = await bareThen([-8, 48], 70);
  T.eq("all the ice melted: the open sea off Brittany is left alone", b1, b0);
  [b0, b1] = await bareThen([2.3, 46.5], -120);
  T.eq("the ice age: the middle of France is left alone", b1, b0);
  // all the way down and all the way up (the steps: fine near today, coarser further off)
  const rng = $("levelRange");
  rng.value = 0; rng.dispatchEvent(new Event("input")); await W(400);
  T.check("the slider's bottom: the ocean drained", E.state.level === -10500 && /−10,500 m/.test($("levelName").textContent), $("levelName").textContent);
  T.eq("a tap in the mid-Pacific, drained", await tapLL([-150, 10]), "Sea level −10,500 m");
  T.check("…dry land", /dry land at this level/.test($("lcMain").textContent), $("lcMain").textContent.slice(0, 160));
  rng.value = rng.max; rng.dispatchEvent(new Event("input")); await W(400);
  T.check("the slider's top: +6,500 m", E.state.level === 6500 && /\+6,500 m/.test($("levelName").textContent), $("levelName").textContent);
  T.eq("a tap on Tibet, all flooded", await tapLL([88, 32]), "Sea level +6,500 m");
  T.check("…under water", /flooded at this level/.test($("lcMain").textContent), $("lcMain").textContent.slice(0, 160));
  // the arrows: a step each press
  $("levelBar").querySelector('[data-lv="0"]').click(); await W(200);
  const press = s => { const b = $("levelBar").querySelector(`[data-step="${s}"]`); b.dispatchEvent(new PointerEvent("pointerdown", { bubbles: true })); b.dispatchEvent(new PointerEvent("pointerup", { bubbles: true })); };
  press(1); press(1); await W(200);
  T.check("the › arrow raises the sea a step at a time (+2 m)", E.state.level === 2, String(E.state.level));
  press(-1); press(-1); press(-1); await W(200);
  T.check("the ‹ arrow lowers it (−1 m)", E.state.level === -1, String(E.state.level));
  T.check("near today the steps are a metre", (rng.value = String(+rng.max >> 1), rng.dispatchEvent(new Event("input")), true) && Math.abs(E.state.level) <= 60);
  await layers(["plates"]);
  T.check("the bar goes with the layer", $("levelBar").hidden);
  // glaciers today, and the ice age's ice sheets and coasts
  await Promise.all(["glaciers", "iceage", "sealevel"].map(id => E.need(id)));
  await layers(["glaciers"]);
  T.eq("a tap on the Greenland ice sheet", await tapLL([-40, 72]), "Glacier or ice sheet");
  // the sea ice (NSIDC Sea Ice Index v4): every month since 1978, a year at a time, with the month bar
  for (let i = 0; i < 30 && !E.state.seaice.index; i++) await W(200);
  T.check("the sea ice's index loads with the glaciers", !!E.state.seaice.index && E.state.seaice.index.years[0] === 1978);
  T.check("…and its bar shows, with the month bar", !$("iceBar").hidden && !$("monthBar").hidden);
  E.setMonth(3); const ir = $("iceRange"); ir.value = 1979; ir.dispatchEvent(new Event("input"));
  for (let i = 0; i < 30 && !(E.state.seaice.years.get(1979) || {}).data; i++) await W(200);
  m.requestDraw(); await W(300);
  T.check("the bar says March 1979, and how much ice", /March 1979/.test($("iceName").textContent) && /Arctic 1\d\.\d/.test($("iceAreas").textContent), $("iceName").textContent + " | " + $("iceAreas").textContent);
  T.eq("a tap on the Arctic's sea ice in March 1979", await tapLL([0, 80]), "Arctic sea ice");
  T.check("…its card: the month, the area, the least and most", /March 1979/.test($("lcSub").textContent) && /Least/.test($("lcMain").textContent), $("lcSub").textContent);
  E.setMonth(9); await W(300);
  const sep79 = +/Arctic ([\d.]+)/.exec($("iceAreas").textContent)[1];
  ir.value = ir.max; ir.dispatchEvent(new Event("input")); await W(200);
  const last = E.state.seaice.index.years[1];
  for (let i = 0; i < 30 && !(E.state.seaice.years.get(last) || {}).data; i++) await W(200);
  const sepNow = +((/Arctic ([\d.]+)/.exec($("iceAreas").textContent) || [0, 99])[1]);
  T.check(`the slider's end: the latest year, with less September ice than 1979 (${sep79} -> ${sepNow} million km²)`, +ir.value === last && sepNow < sep79);
  await layers(["iceage"]);
  T.eq("a tap on Hudson Bay in the ice age", await tapLL([-85, 60]), "Laurentide and Cordilleran ice sheets");
  T.eq("a tap on Sweden in the ice age", await tapLL([16, 62]), "Eurasian ice sheet");
  T.check("…its card says how thick", /3 km/.test($("lcMain").textContent));
  // the live feed: parsed and drawn as rings, its card (a made-up feed, so the test doesn't need the internet)
  E.state.data.live = GG.QuakesLive.parse({ metadata: { generated: Date.now() }, features: [
    { id: "t1", properties: { mag: 6.4, place: "Test place, Chile", time: Date.now() - 3 * 3600e3, url: "https://earthquake.usgs.gov/x", felt: 12, tsunami: 0 }, geometry: { coordinates: [-71, -30, 40] } }] }).quakes;
  E.state.liveAt = Date.now();
  E.state.on = new Set(["live", "plates"]); E.state.loading.live = Promise.resolve(E.state.data.live);
  T.eq("a tap on a live earthquake", await tapLL([-71, -30]), "Magnitude 6.4 earthquake");
  T.check("…its card: how long ago, the plate, a link to USGS", /3 hours ago/.test($("lcMain").textContent) && /South America/.test($("lcMain").textContent)
    && !!$("lcMain").querySelector('a[href="https://earthquake.usgs.gov/x"]'), $("lcMain").textContent.slice(0, 200));
  // the card folds away to just its name, stays folded for the next one, and opens again (the fold button, or the name)
  await layers(["plates"]);
  T.eq("a card to fold", await tapLL([-150, 0]), "Pacific plate");
  const cardH = () => Math.round($("learnCard").getBoundingClientRect().height), openH = cardH();
  $("lcFold").click(); await W(200);
  T.check(`the fold button folds the card to its name (${openH} -> ${cardH()} px)`, $("lcWrap").classList.contains("folded") && cardH() < 60 && !$("lcMain").offsetHeight && $("lcName").offsetHeight > 0);
  T.eq("the next card stays folded, with its name", await tapLL([-90, -15]), "Nazca plate");
  T.check("…still folded", $("lcWrap").classList.contains("folded") && cardH() < 60);
  $("lcName").click(); await W(200);
  T.check("a tap on the name opens it again", !$("lcWrap").classList.contains("folded") && $("lcMain").offsetHeight > 0);
  // the Layers panel: a group, the checkboxes, the back button (no country borders there: the Borders chip)
  $("layersBtn").click(); await W(200);
  $("layerGroups").querySelector('[data-g="1"]').click(); await W(200);
  T.eq("the Ring of Fire group ticks its layers", [...E.state.on].sort().join(","), "features,quakes,ring,volcanoes");
  T.eq("…and the checkboxes follow", ticked($("layerList")), "features,quakes,ring,volcanoes");
  T.check("…and the group is lit", $("layerGroups").querySelector('[data-g="1"]').classList.contains("on"));
  T.eq("…in the menu's Earth tab too", ticked($("earthLayers")), "features,quakes,ring,volcanoes");
  T.check("no country borders checkbox in the Layers panel", !$("layerList").querySelector('[data-l="countries"]'));
  $("bordersBtn").click(); await W(100);
  T.check("the Borders chip shows the countries in Earth mode", m.borders && $("bordersBtn").classList.contains("on") && E.state.countries);
  $("bordersBtn").click(); await W(100);
  T.check("…and hides them again", !m.borders && !E.state.countries);
  const bk = GG.testBack ? GG.testBack() : false; await W(300);
  T.check("back closes the Layers panel", bk && $("layerPanel").hidden);
  // leaving Earth mode puts the map back (the sea level on, so its bar is showing as it's left)
  $("layerList").querySelector('[data-l="sealevel"]').click(); await W(1000);
  T.check("(the sea-level bar is showing before leaving)", !$("levelBar").hidden);
  await T.start("find", "world", "globe", "world");
  T.check("leaving Earth mode: layers off, markers back, the games' borders back", !m.earth && !m.noMarkers && !$("bordersBtn").hidden && $("layersBtn").hidden && m.borders);
  T.check("…and the card can't fold outside Earth mode", getComputedStyle($("lcFold")).display === "none");
  T.check("…and the moving currents and winds have gone", (!$("earthAnim") || $("earthAnim").hidden) && $("monthBar").hidden);
  T.check("…and the sea-level bar has gone (it stayed over the games until 2026-12-05)", $("levelBar").hidden);
  T.check("…and the sea ice's bar", $("iceBar").hidden);
  await T.start("earth", "world", "flat", "world");
  $("menuBtn").click(); await W(300);
  T.check("the menu reopens on Learn › The Earth", $("earthPanel").offsetHeight > 0 && $("learnTitle").textContent === "The Earth");
  // offline (the user, 2026-12-12): every file a layer needs is in the install's list (sw.js) or saved by "Download for
  // offline", which puts them all in the app's cache
  const swText = await (await fetch("sw.js", { cache: "no-store" })).text();
  const shell = new Set([...swText.match(/const SHELL = \[([\s\S]*?)\];/)[1].matchAll(/"([^"]+)"/g)].map(x => x[1]));
  const offline = new Set(await E.offlineFiles());
  const FILES = ["plates", "boundaries", "features", "volcanoes", "seas", "straits", "hotspots", "ring", "currents", "winds", "quakes",
    "ranges", "places", "craters", "rivers", "ice"].map(f => `data/earth/${f}.json`).concat(["seafloor.png", "climate.png", "level.png", "depth.png",
    "drain/world.jpg", "drain/1/index.json", "seaice/index.json"].map(f => "data/earth/" + f));
  for (let i = 21; i <= 39; i++) FILES.push(`data/earth/vnotes/${i}.json`);
  const missing = FILES.concat([...offline]).filter(f => !shell.has(f) && !offline.has(f));
  T.check(`every Earth layer's files are cached at install or by Download for offline (${FILES.length} + ${offline.size})`, !missing.length, missing.slice(0, 5).join(", "));
  T.check("Download for offline covers every sea-ice year and drain tile", offline.size > 550 && offline.has("data/earth/seaice/1990.json"), offline.size + " files");
  if (window.caches) {
    const NAME = "gaia-quest-test-earth-offline";
    await caches.delete(NAME);
    const r = await E.saveOffline(null, NAME), st = await E.offlineStatus(NAME);
    T.check("Download for offline saves them all", !r.failed && st.have === st.total && st.total === offline.size, `${st.have} of ${st.total}, ${r.failed} failed`);
    await caches.delete(NAME);
  }
  T.check("the Layers panel has the Download for offline button", !!$("earthOffline"));
});
