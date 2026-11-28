// Earth mode (jobs/geoscience.md, stage 1): the menu tab (the layers chosen before Start), the layers, taps on every kind
// of feature on the globe and the flat map, the card folding to its name, the Layers panel, the Borders chip, leaving
// and coming back.
T.run(async () => {
  const { $, W } = T;
  await T.ready();
  const m = GG.debug.main, E = GG.Earth;
  $("menuBtn").click(); await W(300);
  $("setupTabs").querySelector('[data-v="earth"]').click(); await W(200);
  T.eq("the Earth tab's title", $("setupTitle").textContent, "Earth");
  T.check("the Earth tab shows its panel, not the world games", !$("earthPanel").hidden && $("segData").hidden && $("worldPanel").hidden);
  // the layers are chosen before Start: the same ready-made groups and checkboxes as the map's Layers panel
  const ticked = el => [...el.querySelectorAll("input:checked")].map(i => i.dataset.l).sort().join(",");
  T.eq("the Earth tab lists every layer", [...$("earthLayers").querySelectorAll("input")].map(i => i.dataset.l).join(","), "plates,boundaries,features,volcanoes,hotspots,ring,seas");
  $("earthGroups").querySelector('[data-g="3"]').click(); await W(100);
  T.eq("a group in the Earth tab ticks its layers (Oceans)", ticked($("earthLayers")), "features,seas");
  $("earthLayers").querySelector('[data-l="volcanoes"]').click(); await W(100);
  T.eq("…and a checkbox adds one", [...E.state.on].sort().join(","), "features,seas,volcanoes");
  $("startBtn").click(); await W(400);
  T.eq("Earth mode's banner", $("eyebrow").textContent, "Earth");
  T.eq("Earth mode starts with the layers chosen", [...E.state.on].sort().join(","), "features,seas,volcanoes");
  T.eq("…and the map's Layers panel shows them", ticked($("layerList")), "features,seas,volcanoes");
  T.check("the Layers button and the Borders chip are shown", !$("layersBtn").hidden && !$("bordersBtn").hidden);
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
  T.eq("the Ring of Fire group ticks its layers", [...E.state.on].sort().join(","), "features,ring,volcanoes");
  T.eq("…and the checkboxes follow", ticked($("layerList")), "features,ring,volcanoes");
  T.check("…and the group is lit", $("layerGroups").querySelector('[data-g="1"]').classList.contains("on"));
  T.eq("…in the menu's Earth tab too", ticked($("earthLayers")), "features,ring,volcanoes");
  T.check("no country borders checkbox in the Layers panel", !$("layerList").querySelector('[data-l="countries"]'));
  $("bordersBtn").click(); await W(100);
  T.check("the Borders chip shows the countries in Earth mode", m.borders && $("bordersBtn").classList.contains("on") && E.state.countries);
  $("bordersBtn").click(); await W(100);
  T.check("…and hides them again", !m.borders && !E.state.countries);
  const bk = GG.testBack ? GG.testBack() : false; await W(300);
  T.check("back closes the Layers panel", bk && $("layerPanel").hidden);
  // leaving Earth mode puts the map back
  await T.start("find", "world", "globe", "world");
  T.check("leaving Earth mode: layers off, markers back, the games' borders back", !m.earth && !m.noMarkers && !$("bordersBtn").hidden && $("layersBtn").hidden && m.borders);
  T.check("…and the card can't fold outside Earth mode", getComputedStyle($("lcFold")).display === "none");
  await T.start("earth", "world", "flat", "world");
  $("menuBtn").click(); await W(300);
  T.eq("the menu reopens on the Earth tab", ($("setupTabs").querySelector(".on") || {}).dataset.v, "earth");
});
