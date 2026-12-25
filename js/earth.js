// Earth mode (jobs/geoscience.md, stage 1): the solid Earth's layers on the world map, each with its own checkbox.
// Plates, plate boundaries, named ridges and trenches, volcanoes, seas, hotspots and the Ring of Fire; tap anything
// for its card (the Learning card, filled by the app's hooks). Data: data/earth/ (tools/build_earth.py), loaded the
// first time a layer is switched on. The map (js/mapview.js) calls draw(view) after the base map and tap(view, x, y)
// for every tap while Earth mode is on (view.earth = this module).
(function () {
  const GG = (window.GG = window.GG || {});
  const $ = id => document.getElementById(id);
  // (desc: the line under each in the menu's Earth tab)
  const LAYERS = [
    { id: "plates", label: "Plates", desc: "the pieces of the Earth's shell" },
    { id: "boundaries", label: "Plate boundaries", desc: "where plates part, collide or slide past" },
    { id: "features", label: "Ridges & trenches", desc: "42 named ones, along the boundaries" },
    { id: "volcanoes", label: "Volcanoes", desc: "1,200 of them, with their last eruption" },
    { id: "hotspots", label: "Hotspots", desc: "and the island chains they leave" },
    { id: "ring", label: "Ring of Fire", desc: "round the Pacific" },
    { id: "seas", label: "Seas & oceans", desc: "161 named seas, gulfs and bays" },
    { id: "straits", label: "Straits & passages", desc: "37 narrow seas between lands, and why they matter" },
    { id: "currents", label: "Ocean currents", desc: "28 warm and cold currents, flowing" },
    { id: "winds", label: "Winds", desc: "the wind belts and jet streams, flowing" },
    { id: "storms", label: "Hurricanes", desc: "the strongest tropical storms since 1980, month by month; famous storms named" },
    { id: "quakes", label: "Earthquakes", desc: "every one of magnitude 7 or more since 1900" },
    { id: "live", label: "Live earthquakes", desc: "the last 30 days, magnitude 4.5 and up (needs the internet)" },
    { id: "ranges", label: "Mountain ranges", desc: "45 great ranges, by how they formed" },
    { id: "places", label: "Wonders & records", desc: "famous landforms (stars) and the highest, deepest, hottest… (badges)" },
    { id: "craters", label: "Impact craters", desc: "29 craters and 3 airbursts, at their real size" },
    { id: "fossils", label: "Fossils", desc: "31 famous fossil sites, and the fossils that show the continents were joined" },
    { id: "seafloor", label: "Seafloor age", desc: "young at the ridges, oldest by the trenches" },
    { id: "climate", label: "Climate zones", desc: "the Köppen climate zones, 1991-2020" },
    { id: "rivers", label: "Rivers", desc: "the world's rivers, the great ones named; zoom in for many more" },
    { id: "basins", label: "Drainage basins", desc: "where the rain goes: the land coloured by the ocean its rivers reach" },
    { id: "sealevel", label: "Sea level", desc: "raise or lower the sea: down to the drained ocean floor, up to all the ice melted" },
    { id: "glaciers", label: "Glaciers & ice", desc: "the ice on land and the ice shelves; the sea ice, month by month since 1979" },
    { id: "iceage", label: "Ice age", desc: "the ice sheets and coasts of 20,000 years ago" },
  ];
  // ready-made groups: each ticks exactly its layers (every layer still has its own checkbox)
  const GROUPS = [
    { label: "Plates", on: ["plates", "boundaries", "features"] },
    { label: "Ring of Fire", on: ["ring", "features", "volcanoes", "quakes"] },
    { label: "Volcanoes", on: ["volcanoes", "hotspots"] },
    { label: "Oceans", on: ["seas", "straits", "features", "currents"] },
    { label: "Currents & winds", on: ["currents", "winds"] },
    { label: "Earthquakes", on: ["quakes", "live", "boundaries"] },
    { label: "Mountains", on: ["ranges", "boundaries"] },
    { label: "Drift evidence", on: ["fossils", "ranges", "boundaries"] },
    { label: "Seafloor spreading", on: ["seafloor", "features", "boundaries"] },
    { label: "Drain the ocean", on: ["sealevel", "features"], level: -10500 }, // (the sea level at its lowest: the drained sea floor)
    { label: "Water & ice", on: ["rivers", "glaciers"] },
    { label: "Ice age", on: ["iceage"] },
    { label: "Storms", on: ["storms", "winds"] },
    { label: "Rivers & basins", on: ["rivers", "basins"] },
  ];
  const DEFAULT = ["plates", "boundaries", "features"];
  const FILES = { plates: "plates.json", boundaries: "boundaries.json", features: "features.json", volcanoes: "volcanoes.json",
    seas: "seas.json", straits: "straits.json", hotspots: "hotspots.json", ring: "ring.json", currents: "currents.json", winds: "winds.json", storms: "storms.json",
    quakes: "quakes.json", ranges: "ranges.json", places: "places.json", craters: "craters.json", fossils: "craters.json", seafloor: "seafloor.png", climate: "climate.png", rivers: "rivers.json", basins: "basins.json", seaice: "seaice/<year>.json", sealevel: "level.png (and drain/world.jpg below today's level)", glaciers: "ice.json", iceage: "ice.json", live: "(USGS live feed: js/quakes-live.js)" };
  const KEY = "gq.earth";
  const saved = (() => { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } })();
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify({ on: [...E.on], countries: E.countries, level: E.level, iceYear: E.iceYear })); } catch (e) { /* private mode */ } };

  const wasDrained = Array.isArray(saved.on) && saved.on.includes("drain"); // ("Drain the ocean" was a layer of its own until 2026-12-05)
  const E = {
    on: new Set(Array.isArray(saved.on) ? saved.on.map(id => (id === "wonders" || id === "extremes" ? "places" : id === "drain" ? "sealevel" : id)).filter(id => FILES[id]) : DEFAULT), // (the wonders and the extremes were two layers until 2026-11-29)
    countries: !!saved.countries, // country borders over the Earth layers (off: coasts only)
    level: wasDrained ? -10500 : typeof saved.level === "number" ? saved.level : -120,
    iceYear: typeof saved.iceYear === "number" ? saved.iceYear : null, // the sea ice's year (null: the latest with this month)
    seaice: { index: null, years: new Map() }, // the sea ice: index.json (each month's area), and each year's outlines as they load // the sea-level layer's level, metres from today's
    data: {}, loading: {}, sel: null, view: null, hooks: {}, col: {}, month: new Date().getMonth() + 1, monthF: new Date().getMonth() + 1, playing: false,
    hits: { volc: [], hot: [], quake: [], live: [], place: [], crater: [] },
  };

  // ----- data -----
  // the Hurricanes layer: Saffir-Simpson categories by the wind in knots (0: a tropical storm or weaker), their usual colours
  const STORM_COLS = ["#7cc4e4", "#f2d64b", "#f5ac3b", "#f07c2a", "#e04848", "#b44fc9"];
  const stormCat = w => (w >= 137 ? 5 : w >= 113 ? 4 : w >= 96 ? 3 : w >= 83 ? 2 : w >= 64 ? 1 : 0);
  // HydroSHEDS' licence (Exhibit B) asks for this statement, word for word, with the data (also in CREDITS.md)
  const HYDRO_CREDIT = "This product Gaia Quest incorporates data from the HydroSHEDS version 1 database which is © World Wildlife Fund, Inc. (2006-2022) and has been used herein under license. WWF has not evaluated the data as altered and incorporated within Gaia Quest, and therefore gives no warranty regarding its accuracy, completeness, currency or suitability for any particular purpose. Portions of the HydroSHEDS v1 database incorporate data which are the intellectual property rights of © USGS (2006-2008), NASA (2000-2005), ESRI (1992-1998), CIAT (2004-2006), UNEP-WCMC (1993), WWF (2004), Commonwealth of Australia (2007), and Her Royal Majesty and the British Crown and are used under license. The HydroSHEDS v1 database and more information are available at https://www.hydrosheds.org. Lehner, B., Verdin, K., Jarvis, A. (2008), Eos 89(10): 93-94.";
  const RIVER_DETAIL = 8, RIVER_FINE = 30; // px per degree: zoomed in past these, HydroRIVERS' network, then its finer tiles
  const HYDRO_W = [0, 0.6, 0.9, 1.3, 1.9, 2.6]; // line width by flow class (tools/build_hydro.py)
  // the finer rivers' tiles (30°), each loaded the first time it's on screen while zoomed in
  function needHydroTile(id) {
    E.loading[id] = fetch(`data/earth/hydrorivers/${id.slice(6)}.json`).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(d => { E.data[id] = GG.unpack(d); if (E.view) E.view.requestDraw(); return E.data[id]; })
      .catch(() => { delete E.loading[id]; });
    return E.loading[id];
  }
  function hydroTilesOnScreen(view) {
    const H = E.data.hydro; if (!H) return [];
    const pts = [[0, 0], [view.w, 0], [0, view.h], [view.w, view.h], [view.w / 2, view.h / 2], [view.w / 2, 0], [view.w / 2, view.h], [0, view.h / 2], [view.w, view.h / 2]]
      .map(([x, y]) => view.lonLatAt(x, y)).filter(Boolean);
    if (!pts.length) return [];
    const T = H.tile, xs = pts.map(p => Math.floor(p[0] / T)), ys = pts.map(p => Math.floor(p[1] / T)), out = [];
    for (let x = Math.min(...xs); x <= Math.max(...xs); x++) for (let y = Math.min(...ys); y <= Math.max(...ys); y++)
      if (H.tileSet.has(`${x}_${y}`)) out.push(`${x}_${y}`);
    return out;
  }
  // drainage basins: by the ocean the water reaches (tools/build_hydro.py)
  const BASIN_COLS = { atlantic: "#5b8fd6", pacific: "#3fb3a8", indian: "#e3a34a", arctic: "#a58ad6", southern: "#9aa7b0", inland: "#c9b27a" };
  const BASIN_NAMES = { atlantic: "the Atlantic Ocean", pacific: "the Pacific Ocean", indian: "the Indian Ocean", arctic: "the Arctic Ocean", southern: "the Southern Ocean", inland: "no sea: an inland basin" }; // px per degree: zoomed in past this, the detailed rivers come in
  function need(id) {
    if (E.data[id] || E.loading[id]) return E.loading[id];
    // (not while the splash plays: the pictures' loading held it up for most of a second; after it, behind the menu)
    if (GG.splashShowing && GG.afterSplash) return (E.loading[id] = new Promise(ok => GG.afterSplash(() => { delete E.loading[id]; ok(need(id)); })));
    if (id === "live") return needLive();
    if (id === "seafloor") return needSeafloor();
    if (id === "climate") return loadRaster("climate", "data/earth/climate.png", CLIMATE_LUT);
    if (id === "drain") return needDrain();
    if (id === "iceage") need("sealevel"); // (the ice age's coasts: the sea at -120 m)
    if (id === "sealevel") { E.loading.sealevel = pixelsOf("data/earth/level.png", true).then(px => {
      // (from the worker: the heights already carried across the coast both ways; otherwise worked out when first needed)
      const S = { W: px.W, H: px.H, codes: px.codes || codesOf(px) };
      if (px.land) { S.codes._land = px.land; S.codes._sea = px.sea; } E.data.sealevel = Object.assign(S, { flat: null, flatFor: null, globe: null, globeKey: "", at: null });
      if (E.view) E.view.requestDraw(); return S; }).catch(() => { delete E.loading.sealevel; if (E.hooks.toast) E.hooks.toast("That layer didn't load. Check your connection.", 2600); }); return E.loading.sealevel; }
    if (id.startsWith("hydro:")) return needHydroTile(id);
    E.loading[id] = fetch("data/earth/" + (id === "hydro" ? "hydrorivers.json" : FILES[id])).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(d => { E.data[id] = prep(id, GG.unpack(d)); if (E.view) E.view.requestDraw(); return E.data[id]; })
      .catch(() => { delete E.loading[id]; if (E.hooks.toast) E.hooks.toast("That layer didn't load. Check your connection.", 2600); });
    return E.loading[id];
  }
  // the live earthquakes (USGS's feed, the last 30 days of M4.5+; the last good copy is kept for offline use)
  function needLive() {
    if (!GG.QuakesLive) return Promise.resolve(null);
    E.loading.live = GG.QuakesLive.load({ range: "month", mag: "4.5" }).then(d => {
      if (d.offline) { delete E.loading.live; if (E.hooks.toast) E.hooks.toast("Live earthquakes need the internet.", 2600); return null; }
      E.data.live = d.quakes; E.liveAt = d.generated;
      if (d.stale && E.hooks.toast) E.hooks.toast("Offline: showing the live earthquakes from " + GG.QuakesLive.ago(d.generated) + ".", 3000);
      setTimeout(() => { delete E.loading.live; delete E.data.live; }, 10 * 60 * 1000); // (fetched afresh after 10 minutes, if still on)
      if (E.view) E.view.requestDraw();
      return d.quakes;
    });
    return E.loading.live;
  }
  const plateName = code => { const p = E.data.plates && E.data.plates.byCode[code]; return p ? p.properties.name.replace(/ plate$/, "") : code; };
  // a shape d3 reads inside out (more than half the sphere: the Southern Ocean, which rings the globe) is turned round
  function fixWinding(f) {
    if (d3.geoArea(f) <= 2 * Math.PI) return;
    const g = f.geometry, polys = g.type === "Polygon" ? [g.coordinates] : g.coordinates;
    polys.forEach(rings => rings.forEach(r => r.reverse()));
  }
  function prep(id, d) {
    if (id === "plates" || id === "seas") d.features.forEach(fixWinding);
    // seas: the area as d3 measures it (the build's figure is wrong for the ring-shaped Southern Ocean)
    if (id === "seas") d.features.forEach(f => { f.properties.area = Math.round(d3.geoArea(f) * 6371 * 6371 / 100) * 100; });
    if (id === "plates") {
      d.byCode = {}; d.byColour = [[], [], [], [], [], []];
      d.features.forEach(f => { d.byCode[f.properties.code] = f; d.byColour[f.properties.colour].push(f); });
      d.features.sort((a, b) => a.properties.area - b.properties.area); // (taps: the smallest plate that holds the point)
    }
    if (id === "boundaries") {
      d.byType = { divergent: [], convergent: [], transform: [] };
      d.features.forEach(f => d.byType[f.properties.type].push(f));
    }
    if (id === "features") {
      d.byGroup = { divergent: [], convergent: [], transform: [] };
      d.features.forEach(f => { f.properties.group = groupOf(f.properties.kind); d.byGroup[f.properties.group].push(f); });
    }
    if (id === "volcanoes") {
      const c = d.cols.reduce((o, k, i) => (o[k] = i, o), {});
      return d.rows.map(r => ({ num: r[c.num], name: r[c.name], ll: [r[c.lon], r[c.lat]], elev: r[c.elev], type: d.types[r[c.type]],
        last: r[c.last], country: d.countries[r[c.country]], pri: r[c.pri], setting: d.settings[r[c.setting]], rock: d.rocks[r[c.rock]],
        famous: r[c.famous] }));
    }
    if (id === "quakes") {
      const c = d.cols.reduce((o, k, i) => (o[k] = i, o), {});
      return d.rows.map(r => ({ mag: r[c.mag], ll: [r[c.lon], r[c.lat]], depth: r[c.depth], date: r[c.date], place: r[c.place],
        boundary: r[c.boundary], plate: r[c.plate], name: r[c.name], note: r[c.note] }));
    }
    if (id === "ranges") {
      d.byKind = {}; RANGE_KINDS.forEach(k => { d.byKind[k] = d.features.filter(f => f.properties.kind === k); });
      d.small = d.features.slice().sort((a, b) => a.properties.area - b.properties.area); // (taps: the smallest that holds the point)
    }
    if (id === "craters") return d.craters;
    if (id === "straits") return d.straits;
    if (id === "fossils") { d.fossils.sites = d.sites; return d.fossils; }
    if (id === "rivers") { // (thinned by rank: the great rivers at world zoom, more as you zoom in)
      d.byRank = [[], [], []]; d.features.forEach(f => d.byRank[f.properties.rank <= 3 ? 0 : f.properties.rank <= 5 ? 1 : 2].push(f));
      d.named = d.features.filter(f => f.properties.name && (f.properties.length || f.properties.rank <= 4));
    }
    if (id === "basins") {
      d.features.forEach(fixWinding);
      d.rest = d.features.filter(f => f.properties.rest);
      d.big = d.features.filter(f => !f.properties.rest).sort((a, b) => a.properties.area - b.properties.area); // (taps: the smallest)
      d.big.forEach(f => { f.properties.label = d3.geoCentroid(f); });
      d.byOcean = {}; d.features.forEach(f => (d.byOcean[f.properties.ocean] = d.byOcean[f.properties.ocean] || []).push(f));
    }
    if (id === "hydro") { d.tileSet = new Set(d.tiles); d.byQ = [[], [], [], [], [], []]; d.features.forEach(f => d.byQ[f.properties.q].push(f)); }
    if (id === "storms") { // (tools/build_storms.py: each storm's track in runs of one Saffir-Simpson category)
      d.byMonth = Array.from({ length: 13 }, () => STORM_COLS.map(() => [])); d.famous = STORM_COLS.map(() => []); d.labels = [];
      d.storms.forEach(st => {
        const t = st.t, n = t.length / 3, runs = [];
        for (let i = 0; i + 1 < n; i++) {
          const k = stormCat(Math.max(t[3 * i + 2], t[3 * i + 5]) || st.w), a = [t[3 * i], t[3 * i + 1]], b = [t[3 * i + 3], t[3 * i + 4]];
          const last = runs[runs.length - 1];
          if (last && last.k === k) last.c.push(b); else runs.push({ k, c: [a, b] });
        }
        st.runs = runs.map(r => ({ type: "Feature", geometry: { type: "LineString", coordinates: r.c }, properties: { s: st } }));
        st.runs.forEach((f, i) => (st.famous ? d.famous : d.byMonth[st.m])[runs[i].k].push(f));
        if (st.famous && n > 1) d.labels.push({ type: "Feature", geometry: { type: "LineString", coordinates: Array.from({ length: n }, (_, i) => [t[3 * i], t[3 * i + 1]]) }, properties: { name: st.n.replace(/^(Hurricane|Typhoon|Cyclone) /, "") } });
      });
    }
    if (id === "glaciers") { d.today.features.forEach(fixWinding); needIceIndex(); return d.today; }
    if (id === "iceage") { d.lgm.features.forEach(f => { fixWinding(f); f.properties.label = d3.geoCentroid(f); }); return d.lgm; }
    if (id === "currents") d.byKind = { warm: d.features.filter(f => f.properties.kind === "warm"), cold: d.features.filter(f => f.properties.kind === "cold") };
    if (id === "winds") { d.belts = d.features.filter(f => f.properties.kind !== "jet"); d.jets = d.features.filter(f => f.properties.kind === "jet"); }
    if (id === "hotspots") {
      d.forEach(h => { h.line = h.chain ? { type: "LineString", coordinates: h.chain.map(p => [p[0], p[1]]) } : null; });
    }
    return d;
  }
  const RANGE_KINDS = ["ancient", "collision", "subduction", "rift", "volcanic"];
  const FOSSIL_IDS = ["glossopteris", "mesosaurus", "lystrosaurus", "cynognathus"];
  // ----- the age of the ocean floor (data/earth/seafloor.png: 0.2° pixels whose grey level is the age in million years;
  // 255 where there's no oceanic crust). Coloured smoothly from red (new, at the ridges) to blue (old: 180 million years
  // and more), and drawn over the map at the screen's own resolution: on the flat map once into the map's shape (a
  // cylindrical projection: each row one latitude), on the globe pixel by pixel (coarser while it turns).
  const AGE_MAX = 180, AGE_YOUNG = [214, 48, 39], AGE_OLD = [33, 82, 176], AGE_SHELF = [17, 33, 80], AGE_ANCIENT = 3000;
  // the continental crust under the shelves (codes 201+ in the image: Hasterok et al. 2022's provinces' last mountain-building
  // event): [name in the data, rounded age in million years, what it was, a few words] (as tools/earth3_craters.py OROGENS)
  const OROGENS = [["Afar", 25, "the Afar rifting", "where Africa and Arabia are splitting apart"], ["Alpine-Himalayan", 40, "the Alpine-Himalayan mountain-building", "Africa, Arabia and India pushing into Eurasia"],
    ["Antilles", 50, "the Caribbean's island arcs", ""], ["Baikal", 600, "the Baikalian mountain-building", "at the edge of Siberia, about 600 million years ago"],
    ["Birimian", 2100, "the Birimian mountain-building", "West Africa's ancient crust"], ["Brasiliano", 600, "the Brasiliano mountain-building", "South America's part of the gathering of Gondwana"],
    ["Caledonian", 420, "the Caledonian mountain-building", "when the old continents of Laurentia, Baltica and Avalonia collided"],
    ["Cordilleran", 80, "the Cordilleran mountain-building", "the long growth of western America's mountains"], ["East African", 600, "the East African mountain-building", "part of the gathering of Gondwana"],
    ["Grenvillian", 1000, "the Grenvillian mountain-building", "as the supercontinent Rodinia came together"], ["Indo-Sinian", 220, "the Indosinian mountain-building", "South-East Asia's pieces joining together"],
    ["Kazakh", 320, "the Kazakh mountain-building", "Central Asia's islands and arcs joining"], ["Kuunga", 530, "the Kuunga mountain-building", "the last joining of Gondwana"],
    ["Limpopo", 2000, "the Limpopo mountain-building", "southern Africa's ancient crust"], ["Mongol", 170, "the Mongol-Okhotsk mountain-building", "an ocean closing between Siberia and Mongolia"],
    ["Picuris", 1450, "the Picuris mountain-building", "North America's ancient interior"], ["Saharide", 600, "the Pan-African mountain-building", "part of the gathering of Gondwana"],
    ["Scotian", 30, "the Scotia arc", "the island arc between South America and Antarctica"], ["Tasmanide", 300, "the Tasmanide mountain-building", "eastern Australia's growth"],
    ["Tasmanides", 300, "the Tasmanide mountain-building", "eastern Australia's growth"], ["Trans Hudson", 1850, "the Trans-Hudson mountain-building", "which welded together North America's ancient core"],
    ["Uralian", 280, "the Uralian mountain-building", "Siberia colliding with Europe"], ["Variscan-Hercynian", 320, "the Variscan mountain-building", "as Pangea came together"],
    ["Wopmay", 1880, "the Wopmay mountain-building", "in Canada's far north-west"], ["Yavapai-Mazatzal", 1700, "the Yavapai-Mazatzal mountain-building", "North America's ancient south-west"],
    ["cratonic", 2700, "a craton: the continent's oldest core", "rock more than 2.5 billion years old, untouched by mountain-building since"]];
  const ageT = a => Math.pow(Math.min(1, a / AGE_MAX), 0.6); // (stretched: most ocean floor is under 100 million years old)
  // past 180 million years (only continental crust is that old): on from blue to the darkest navy at 3 billion (log scale)
  const ancientT = a => Math.max(0, Math.min(1, Math.log(a / AGE_MAX) / Math.log(AGE_ANCIENT / AGE_MAX)));
  const ageRGB = (() => { const f = d3.interpolateLab(`rgb(${AGE_YOUNG})`, `rgb(${AGE_OLD})`), g = d3.interpolateLab(`rgb(${AGE_OLD})`, `rgb(${AGE_SHELF})`);
    return a => d3.rgb(a <= AGE_MAX ? f(ageT(a)) : g(ancientT(a))); })();
  const AGE_LUT = (() => { // (through a soft violet in the middle: interpolated in Lab, so the middle isn't muddy)
    const lut = new Uint8ClampedArray(256 * 4);
    for (let a = 0; a <= 200; a++) { const c = ageRGB(a); lut.set([c.r, c.g, c.b, 255], a * 4); } // (ocean floor, 200: 200+)
    OROGENS.forEach((o, i) => { const c = ageRGB(o[1]); lut.set([c.r, c.g, c.b, 255], (201 + i) * 4); }); // (continental crust)
    lut.set([...AGE_SHELF, 255], 255 * 4); // (255: neither known: the darkest; the land is cut out as it's drawn)
    return lut;
  })();
  // the Köppen-Geiger zones (Beck et al. 2023; the codes 1-30 of its legend): [code, name, what it means, typical places,
  // colour]. Five families of colour, a few shades in each: tropical greens, arid oranges, temperate yellows, cold blues
  // and violets, polar greys.
  const CLIMATES = [null,
    ["Af", "Tropical rainforest", "Tropical, wet all year", "the Amazon, the Congo Basin, Borneo, Singapore", "#0b7a3e"],
    ["Am", "Tropical monsoon", "Tropical, with a short dry season", "Miami, southern India's west coast, Myanmar's coast", "#2f9547"],
    ["Aw", "Tropical savanna", "Tropical, with a long dry season", "the Serengeti, northern Australia, Bangkok, Brazil's cerrado", "#6fbb4f"],
    ["BWh", "Hot desert", "Arid desert, hot", "the Sahara, the Arabian Desert, the Australian Outback", "#d4572c"],
    ["BWk", "Cold desert", "Arid desert, cold", "the Gobi, Patagonia, the Great Basin, the Taklamakan", "#e2916a"],
    ["BSh", "Hot steppe", "Semi-arid, hot", "the Sahel, much of inland Australia, northern Mexico", "#e9a03f"],
    ["BSk", "Cold steppe", "Semi-arid, cold", "Mongolia, the western Great Plains, central Spain, Kazakhstan", "#f0c579"],
    ["Csa", "Mediterranean", "Temperate, dry hot summers", "Rome, Athens, Los Angeles, Perth", "#f2dc47"],
    ["Csb", "Warm-summer Mediterranean", "Temperate, dry warm summers", "Porto, San Francisco, Cape Town", "#e2d15c"],
    ["Csc", "Cool-summer Mediterranean", "Temperate, dry cool summers", "rare: high slopes in Chile and the Cascades", "#cfc56f"],
    ["Cwa", "Monsoon subtropical", "Temperate, dry winters, hot summers", "Hong Kong, much of northern India, southern China", "#c5df62"],
    ["Cwb", "Subtropical highland", "Temperate, dry winters, warm summers", "Mexico City, Johannesburg, Addis Ababa", "#aed167"],
    ["Cwc", "Cold subtropical highland", "Temperate, dry winters, cool summers", "rare: the high Andes and Himalayas", "#9cc06b"],
    ["Cfa", "Humid subtropical", "Temperate, wet all year, hot summers", "Shanghai, Atlanta, Buenos Aires, Sydney", "#d6ea6a"],
    ["Cfb", "Oceanic", "Temperate, wet all year, warm summers", "London, Paris, Auckland, Melbourne", "#bde189"],
    ["Cfc", "Subpolar oceanic", "Temperate, wet all year, cool summers", "Reykjavík, the Faroe Islands, Tierra del Fuego", "#a3cf95"],
    ["Dsa", "Dry-summer continental, hot", "Cold winters, dry hot summers", "parts of eastern Türkiye, Iran and Central Asia", "#a46fcc"],
    ["Dsb", "Dry-summer continental, warm", "Cold winters, dry warm summers", "eastern Türkiye, the mountains of the western US", "#9061bc"],
    ["Dsc", "Dry-summer subarctic", "Cold winters, dry cool summers", "high valleys in the Rockies and Central Asia", "#7d58a8"],
    ["Dsd", "Dry-summer subarctic, very cold", "Very cold winters, dry summers", "rare: a few valleys of eastern Siberia", "#6c5192"],
    ["Dwa", "Monsoon continental, hot", "Cold dry winters, hot summers", "Beijing, Seoul", "#86a3ec"],
    ["Dwb", "Monsoon continental, warm", "Cold dry winters, warm summers", "Vladivostok, North Korea", "#708cdb"],
    ["Dwc", "Monsoon subarctic", "Cold dry winters, cool summers", "eastern Siberia, northern Mongolia", "#5c75c4"],
    ["Dwd", "Monsoon subarctic, very cold", "Extremely cold dry winters", "around Yakutsk", "#4b5ca8"],
    ["Dfa", "Hot-summer continental", "Cold winters, hot summers, wet all year", "Chicago, Bucharest, the American Midwest", "#74cbe9"],
    ["Dfb", "Warm-summer continental", "Cold winters, warm summers, wet all year", "Moscow, Toronto, Stockholm, Warsaw", "#52addf"],
    ["Dfc", "Subarctic", "Long cold winters, short cool summers", "most of Siberia and Canada, Fairbanks, northern Scandinavia", "#3a89c4"],
    ["Dfd", "Subarctic, extreme winters", "Extremely cold winters", "Verkhoyansk and Oymyakon", "#2c6aa1"],
    ["ET", "Tundra", "Polar: the warmest month above 0 °C", "the Arctic coasts, Greenland's edges, high mountains", "#7d8b99"],
    ["EF", "Ice cap", "Polar: frozen all year", "Antarctica, Greenland's interior", "#c4b3ea"]];
  // the lines the climate belts follow, drawn with the climate zones (the polar circles: where the sun doesn't set on
  // midsummer's day; the tropics: where it's overhead at noon on midsummer's day)
  const CLIMATE_LINES = [[66.56, "Arctic Circle"], [23.44, "Tropic of Cancer"], [-23.44, "Tropic of Capricorn"], [-66.56, "Antarctic Circle"]]
    .map(([lat, name]) => ({ type: "Feature", properties: { lat, name }, geometry: { type: "LineString", coordinates: d3.range(-180, 180.1, 2).map(lon => [lon, lat]) } }));
  const CLIMATE_GROUPS = {
    A: ["Tropical", "Every month averages over 18 °C."], B: ["Arid", "More water evaporates than falls as rain."],
    C: ["Temperate", "The coldest month is between about 0 °C and 18 °C."], D: ["Continental (cold)", "The coldest month is below about 0 °C and the warmest over 10 °C."],
    E: ["Polar", "Even the warmest month averages under 10 °C."] };
  const CLIMATE_LUT = (() => { const lut = new Uint8ClampedArray(256 * 4);
    CLIMATES.forEach((c, i) => { if (c) { const r = d3.rgb(c[4]); lut.set([r.r, r.g, r.b, 255], i * 4); } }); return lut; })();
  const ageColour = a => { const c = ageRGB(a); return `rgb(${c.r},${c.g},${c.b})`; };
  // ----- world images (the seafloor age, the climate zones): a grey PNG, one code per pixel (0.1°, north at the top, from
  // 180°W), coloured by a 256-entry table as it's drawn: on the flat map once into the map's own shape (a cylindrical
  // projection: each row one latitude), on the globe pixel by pixel (coarser while it turns). `keep`: "sea" cuts the land
  // and lakes out with the map's own outlines (the seafloor), "land" keeps only the land (the climate zones).
  // A picture's pixels (RGBA), read in a worker where the browser has OffscreenCanvas, so the page doesn't stop while a big
  // picture is decoded and read back (a tenth of a second or more each); otherwise on the page, as before.
  // (for the sea level's heights, `spread`: the worker also carries them across the coast both ways, levelSpread below)
  const pixWorker = () => `const LEVEL_TODAY = ${LEVEL_TODAY};
  ${levelSpread}
  self.onmessage = async e => {
    const { id, url, spread } = e.data;
    try {
      const b = await (await fetch(url)).blob();
      const bm = await createImageBitmap(b, { premultiplyAlpha: "none", colorSpaceConversion: "none" });
      const W = bm.width, H = bm.height, c = new OffscreenCanvas(W, H), x = c.getContext("2d", { willReadFrequently: true });
      x.drawImage(bm, 0, 0);
      const d = x.getImageData(0, 0, W, H).data;
      if (!spread) { self.postMessage({ id, W, H, data: d.buffer }, [d.buffer]); return; }
      const codes = new Uint8Array(W * H); for (let i = 0; i < codes.length; i++) codes[i] = d[i * 4];
      const land = levelSpread(codes, W, H, true), sea = levelSpread(codes, W, H, false);
      self.postMessage({ id, W, H, codes: codes.buffer, land: land.buffer, sea: sea.buffer }, [codes.buffer, land.buffer, sea.buffer]);
    } catch (err) { self.postMessage({ id, error: String(err) }); }
  };`;
  let pixW = null, pixN = 0;
  const pixWait = new Map();
  const loadImg = src => new Promise((ok, no) => { const img = new Image(); img.onload = () => ok(img); img.onerror = no; img.src = src; });
  function pixelsHere(src) {
    return loadImg(src).then(img => {
      const W = img.width, H = img.height, cv = document.createElement("canvas"); cv.width = W; cv.height = H;
      const cx = cv.getContext("2d", { willReadFrequently: true }); cx.drawImage(img, 0, 0);
      return { W, H, data: cx.getImageData(0, 0, W, H).data };
    });
  }
  function pixelsOf(src, spread) {
    if (pixW === null) {
      try {
        pixW = typeof OffscreenCanvas === "function" && typeof Worker === "function" && typeof createImageBitmap === "function"
          ? new Worker(URL.createObjectURL(new Blob([pixWorker()], { type: "text/javascript" }))) : false;
      } catch (err) { pixW = false; }
      if (pixW) {
        pixW.onmessage = e => {
          const w = pixWait.get(e.data.id); if (!w) return;
          pixWait.delete(e.data.id);
          const m = e.data;
          if (m.error) w.no(new Error(m.error));
          else if (m.codes) w.ok({ W: m.W, H: m.H, codes: new Uint8Array(m.codes), land: new Uint8Array(m.land), sea: new Uint8Array(m.sea) });
          else w.ok({ W: m.W, H: m.H, data: new Uint8ClampedArray(m.data) });
        };
        pixW.onerror = () => { pixW = false; pixWait.forEach(w => w.no(new Error("worker"))); pixWait.clear(); };
      }
    }
    if (!pixW) return pixelsHere(src);
    const id = ++pixN;
    return new Promise((ok, no) => { pixWait.set(id, { ok, no }); pixW.postMessage({ id, url: new URL(src, location.href).href, spread: !!spread }); })
      .catch(() => pixelsHere(src));
  }
  const codesOf = px => { const n = px.W * px.H, c = new Uint8Array(n), d = px.data; for (let i = 0, o = 0; i < n; i++, o += 4) c[i] = d[o]; return c; };
  function loadRaster(id, src, lut) {
    E.loading[id] = pixelsOf(src).then(px => {
      const W = px.W, H = px.H, codes = codesOf(px), cv = document.createElement("canvas"); cv.width = W; cv.height = H;
      const cx = cv.getContext("2d"), col = cx.createImageData(W, H), out = new Uint32Array(col.data.buffer), lut32 = new Uint32Array(lut.buffer, lut.byteOffset, 256);
      for (let i = 0; i < codes.length; i++) out[i] = lut32[codes[i]]; // (each pixel's colour from its code: four bytes at a time)
      cx.putImageData(col, 0, 0);
      E.data[id] = { W, H, codes, ages: codes, lut, world: cv, flat: null, flatFor: null, globe: null, globeKey: "" };
      if (E.view) E.view.requestDraw();
      return E.data[id];
    }).catch(err => { delete E.loading[id]; if (E.hooks.toast) E.hooks.toast("That layer didn't load. Check your connection.", 2600); throw err; });
    return E.loading[id];
  }
  const needSeafloor = () => loadRaster("seafloor", "data/earth/seafloor.png", AGE_LUT);
  const loadCodes = src => pixelsOf(src).then(px => ({ W: px.W, H: px.H, codes: codesOf(px) })); // (a grey PNG's codes)
  // the drained ocean: the world image (0.1°) for the globe and zoomed out, finer tiles (2 arc-minutes, 10° each) on the
  // flat map zoomed in, loaded as they come on screen; the depth grid for taps
  function needDrain() {
    E.loading.drain = Promise.all([pixelsOf("data/earth/drain/world.jpg"), loadCodes("data/earth/depth.png"),
      fetch("data/earth/drain/1/index.json").then(r => r.json()).catch(() => null)]).then(([px, depth, ix]) => {
      const W = px.W, H = px.H, cv = document.createElement("canvas"); cv.width = W; cv.height = H;
      cv.getContext("2d").putImageData(new ImageData(px.data, W, H), 0, 0);
      E.data.depth = depth;
      E.data.drain = { W, H, rgba: px.data, world: cv, flat: null, flatFor: null, globe: null, globeKey: "",
        ink: [0, 0, 0, 1], gain: DRAIN_GAIN, paint() { // (drawn without the graphics card: turned into that shade here, once)
          if (this.shade) return;
          this.shade = document.createElement("canvas"); this.shade.width = W; this.shade.height = H;
          this.shade.getContext("2d").putImageData(new ImageData(shadeOf(this.rgba), W, H), 0, 0);
        },
        tiles: ix ? { set: new Set(ix.tiles), size: ix.size, deg: ix.deg, img: new Map() } : null };
      if (E.view) E.view.requestDraw();
      return E.data.drain;
    }).catch(() => { delete E.loading.drain; if (E.hooks.toast) E.hooks.toast("That layer didn't load. Check your connection.", 2600); });
    return E.loading.drain;
  }
  // ----- the sea ice (NSIDC Sea Ice Index v4, every month since November 1978, both poles): index.json has each month's
  // area; a year's outlines load when it's shown. Each polygon put the right way round on its own (they come from a
  // polar projection, and the ones round a pole are easy to get inside out).
  function needIceIndex() {
    if (E.seaice.index || E.seaice.loadingIndex) return E.seaice.loadingIndex;
    return (E.seaice.loadingIndex = fetch("data/earth/seaice/index.json").then(r => r.json()).then(ix => {
      E.seaice.index = ix; if (E.iceYear == null || E.iceYear > ix.years[1] || E.iceYear < ix.years[0]) E.iceYear = null;
      syncIceBar(); if (E.view) E.view.requestDraw(); return ix;
    }).catch(() => { delete E.seaice.loadingIndex; }));
  }
  function iceYearData(y) {
    const Y = E.seaice.years;
    if (Y.has(y)) return Y.get(y).data || null;
    const rec = { data: null };
    Y.set(y, rec);
    fetch(`data/earth/seaice/${y}.json`).then(r => r.json()).then(d => {
      GG.unpack(d); // (packed coordinates: tools/geopack.py)
      for (const H of ["N", "S"]) d[H] = d[H].map(g => {
        if (!g) return null;
        g.coordinates.forEach(rings => { if (d3.geoArea({ type: "Polygon", coordinates: rings }) > 2 * Math.PI) rings.forEach(r => r.reverse()); });
        return { type: "Feature", properties: {}, geometry: g };
      });
      rec.data = d; if (E.view) E.view.requestDraw();
    }).catch(() => { Y.delete(y); if (!navigator.onLine && E.hooks.toast) E.hooks.toast(`${y}'s sea ice isn't saved for offline: Layers › Download for offline, when you're online.`, 3600); });
    return null;
  }
  const iceArea = (H, y, m) => { const ix = E.seaice.index; if (!ix) return null; const r = ix[H][y - ix.years[0]]; return r ? r[m - 1] : null; };
  // the year shown: the one chosen, or the latest with this month's figures
  function iceYearNow() {
    const ix = E.seaice.index; if (!ix) return null;
    if (E.iceYear != null) return E.iceYear;
    for (let y = ix.years[1]; y >= ix.years[0]; y--) if (iceArea("N", y, E.month) != null) return y;
    return ix.years[1];
  }
  const iceShown = () => !!E.view && E.on.has("glaciers") && !!E.seaice.index;
  function syncIceBar() {
    const show = iceShown();
    $("iceBar").hidden = !show; if (!show) return;
    const ix = E.seaice.index, y = iceYearNow(), m = E.month, n = iceArea("N", y, m), sth = iceArea("S", y, m);
    $("iceName").textContent = `Sea ice: ${MONTHS[m - 1]} ${y}`;
    $("iceAreas").textContent = n == null && sth == null ? "no satellite data this month" : `Arctic ${n == null ? "–" : n.toFixed(1)} · Antarctic ${sth == null ? "–" : sth.toFixed(1)} million km²`;
    const r = $("iceRange"); r.min = ix.years[0]; r.max = ix.years[1]; if (+r.value !== y) r.value = y;
    $("icePlay").classList.toggle("on", !!icePlaying);
    $("icePlay").setAttribute("aria-label", icePlaying ? "Stop" : "Play through the years, month by month");
    $("icePlayIcon").setAttribute("d", icePlaying ? "M8 5v14M16 5v14" : "M8 5l11 7-11 7z");
  }
  function setIceYear(y) {
    const ix = E.seaice.index; if (!ix) return;
    E.iceYear = Math.max(ix.years[0], Math.min(ix.years[1], y)); save();
    iceYearData(E.iceYear);
    if (E.sel && E.sel.kind === "seaice") { E.sel = null; if (E.hooks.hideCard) E.hooks.hideCard(); }
    syncIceBar(); if (E.view) E.view.requestDraw();
  }
  // playing: on a month at a time through the years, from where it is (back to the start at the end)
  let icePlaying = 0;
  function iceStep() {
    const ix = E.seaice.index; if (!ix || document.hidden) return;
    let y = iceYearNow(), m = E.month + 1;
    if (m > 12) { m = 1; y++; }
    if (y > ix.years[1] || (y === ix.years[1] && iceArea("N", y, m) == null)) { y = ix.years[0]; m = 11; } // (the record starts in November 1978)
    E.iceYear = y; iceYearData(y); if (m === 12 || m === 1) iceYearData(y + 1);
    setMonth(m);
    syncIceBar();
  }
  function toggleIcePlay(on) {
    if (on && !icePlaying) { E.playing = false; syncMonthBar(); icePlaying = setInterval(iceStep, 450); }
    else if (!on && icePlaying) { clearInterval(icePlaying); icePlaying = 0; save(); }
    syncIceBar();
  }
  // (the year read before the playing stops: stopping redraws the bar, which would put the slider back)
  $("iceRange").addEventListener("input", e => { const y = +e.target.value; toggleIcePlay(false); setIceYear(y); });
  $("iceBar").querySelectorAll("[data-ystep]").forEach(b => { b.onclick = () => { const y = iceYearNow() + +b.dataset.ystep; toggleIcePlay(false); setIceYear(y); }; });
  $("icePlay").onclick = () => toggleIcePlay(!icePlaying);
  // ----- the sea level (data/earth/level.png: the height at 0.1° as a step of LEVEL_EDGES, code i = a height from
  // LEVEL_EDGES[i] to LEVEL_EDGES[i + 1]; tools/build_earth4.py has the same list). The slider moves through the same steps:
  // fine near today's level, coarser further off, from the deepest trench to above the highest ground. At a level L, the
  // land below it is flooded (blue, darker the deeper the water) and the sea floor above it is dry land (sand, browner the
  // deeper it was); coloured afresh when the level changes.
  const LEVEL_EDGES = [[-10500, -2000, 500], [-2000, -500, 100], [-500, -150, 25], [-150, -50, 5], [-50, 50, 1], [50, 200, 5],
    [200, 500, 25], [500, 2000, 100], [2000, 6500, 500]].flatMap(([a, b, s]) => d3.range(a, b, s)).concat([6500]);
  const LEVEL_TODAY = LEVEL_EDGES.indexOf(0), LEVEL_MIN = LEVEL_EDGES[0], LEVEL_MAX = LEVEL_EDGES[LEVEL_EDGES.length - 1];
  const levelIndex = L => { let i = d3.bisectRight(LEVEL_EDGES, L) - 1; if (i < LEVEL_EDGES.length - 1 && L - LEVEL_EDGES[i] > LEVEL_EDGES[i + 1] - L) i++; return Math.max(0, i); };
  const levelHeight = code => Math.round((LEVEL_EDGES[code] + LEVEL_EDGES[Math.min(code + 1, LEVEL_EDGES.length - 1)]) / 2); // (a step's middle)
  const LEVEL_FLOOD = d3.scaleLinear([0, 30, 300, 2000, 6000], ["#5fa8d3", "#3c8dbb", "#1f6aa0", "#123f75", "#0a2450"]).clamp(true);
  const LEVEL_LAND = d3.scaleLinear([0, 150, 2000, 6000, 10500], ["#d9d29c", "#c9c38f", "#b39a6a", "#8e6f48", "#5e4630"]).clamp(true);
  // The heights carried a few pixels across the coast (the 0.1° grid's coast and the map's own don't quite meet): `land`, the
  // land's heights carried out over the sea (each sea pixel by the coast takes its lowest land neighbour's), for a rising
  // sea, drawn only on the map's land; `sea`, the sea's depths carried in over the land (the shallowest neighbour's), for a
  // falling one, drawn only on the map's sea. So the colours reach right to the coast on their own side and never cross it.
  function levelSpread(codes, W, H, fromLand) {
    const T = LEVEL_TODAY, N = W * H, out = new Uint8Array(codes), have = new Uint8Array(N);
    for (let i = 0; i < N; i++) have[i] = fromLand ? (codes[i] >= T ? 1 : 0) : (codes[i] < T ? 1 : 0);
    // (tight loops over typed arrays: this ran for a fifth of a second as it was first written)
    const best = (x, y) => { // the lowest (or highest) of the pixel's neighbours that have a value, or -1
      let b = -1;
      const xl = x === 0 ? W - 1 : x - 1, xr = x === W - 1 ? 0 : x + 1;
      for (let yy = y - 1; yy <= y + 1; yy++) {
        if (yy < 0 || yy >= H) continue;
        const r = yy * W;
        let j = r + xl; if (have[j]) { const v = out[j]; if (b < 0 || (fromLand ? v < b : v > b)) b = v; }
        j = r + x; if (have[j]) { const v = out[j]; if (b < 0 || (fromLand ? v < b : v > b)) b = v; }
        j = r + xr; if (have[j]) { const v = out[j]; if (b < 0 || (fromLand ? v < b : v > b)) b = v; }
      }
      return b;
    };
    let todo = null;
    for (let pass = 0; pass < 3; pass++) {
      const fill = [];
      if (!todo) { // (first, which pixels are by the coast: the pixels with a value, grown by one each way, row then column)
        const row = new Uint8Array(N);
        for (let y = 0; y < H; y++) {
          const r = y * W;
          for (let x = 0; x < W; x++) row[r + x] = have[r + x] | have[r + (x === 0 ? W - 1 : x - 1)] | have[r + (x === W - 1 ? 0 : x + 1)];
        }
        for (let y = 0; y < H; y++) {
          const r = y * W, up = y > 0 ? r - W : r, dn = y < H - 1 ? r + W : r;
          for (let x = 0; x < W; x++) {
            const i = r + x;
            if (!have[i] && (row[i] | row[up + x] | row[dn + x])) { const b = best(x, y); if (b >= 0) fill.push(i, b); }
          }
        }
      }
      else for (let k = 0; k < todo.length; k++) { const i = todo[k]; if (have[i]) continue; const x = i % W, b = best(x, (i - x) / W); if (b >= 0) fill.push(i, b); }
      for (let k = 0; k < fill.length; k += 2) { out[fill[k]] = fill[k + 1]; have[fill[k]] = 1; }
      // (the next pass looks only at the pixels next to the ones just filled)
      const next = [];
      for (let k = 0; k < fill.length; k += 2) {
        const i = fill[k], x = i % W, y = (i - x) / W, xl = x === 0 ? W - 1 : x - 1, xr = x === W - 1 ? 0 : x + 1;
        for (let yy = y - 1; yy <= y + 1; yy++) {
          if (yy < 0 || yy >= H) continue;
          const r = yy * W;
          if (!have[r + xl]) next.push(r + xl); if (!have[r + x]) next.push(r + x); if (!have[r + xr]) next.push(r + xr);
        }
      }
      todo = next;
    }
    return out;
  }
  // Rising, everything lower than the sea is coloured (and only the map's land kept: keep "land"); falling, everything higher
  // (only the map's sea kept: keep "sea"). On the graphics card (js/glraster.js, kind "level") the heights themselves are
  // the picture and the shader draws the water's edge, blended between pixels, so it's a smooth line at any zoom and the
  // slider only moves a number; without one, each pixel is coloured from its step, when it's needed (S.paint).
  function levelWorld(S, L) {
    if (S.at === L) return;
    S.at = L; S.flatFor = null; S.globeKey = ""; S.ver = (S.ver || 0) + 1;
    const W = S.W, H = S.H, m = levelIndex(L), rise = L > 0;
    const lut = new Uint8ClampedArray(256 * 4); // (every step's colour on its side of the water's edge)
    for (let i = 0; i < LEVEL_EDGES.length - 1; i++) {
      const h = levelHeight(i);
      if (rise) { const c = d3.rgb(LEVEL_FLOOD(L - Math.max(0, h))); lut.set([c.r, c.g, c.b, 235], i * 4); } // (land under the sea)
      else if (L < 0) { const c = d3.rgb(LEVEL_LAND(-Math.min(0, h))); lut.set([c.r, c.g, c.b, 255], i * 4); } // (sea floor in the air)
    }
    const base = S.codes, key = rise ? "_land" : "_sea";
    if (!base[key]) base[key] = levelSpread(base, W, H, rise);
    const codes = base[key];
    if (!base[key + "Cv"]) { // (the heights as a picture for the graphics card, once a side)
      const cv = document.createElement("canvas"); cv.width = W; cv.height = H;
      const im = new ImageData(W, H);
      const px32 = new Uint32Array(im.data.buffer); // (grey, opaque: four bytes at a time, little-endian)
      for (let i = 0; i < codes.length; i++) { const v = codes[i]; px32[i] = (0xff000000 | (v << 16) | (v << 8) | v) >>> 0; }
      cv.getContext("2d").putImageData(im, 0, 0); base[key + "Cv"] = cv;
    }
    S.pic = Object.assign(S.pic || {}, { kind: "level", src: base[key + "Cv"], ver: key, lut, lutVer: S.ver, cut: m, rise });
    S.paint = () => {
      if (S.painted === S.ver) return;
      S.painted = S.ver;
      if (!S.world) { S.world = document.createElement("canvas"); S.world.width = W; S.world.height = H; S.rgba = new Uint8ClampedArray(W * H * 4); }
      const d = S.rgba;
      for (let i = 0, o = 0; i < codes.length; i++, o += 4) {
        const v = codes[i], k = v * 4;
        if (rise ? v < m : v >= m) { d[o] = lut[k]; d[o + 1] = lut[k + 1]; d[o + 2] = lut[k + 2]; d[o + 3] = lut[k + 3]; } else d[o + 3] = 0;
      }
      S.world.getContext("2d").putImageData(new ImageData(d, W, H), 0, 0);
      S.flatFor = null; S.globeKey = "";
    };
  }
  const LEVEL_TEXT = [ // [up to this level, what it was or would be like, the places]
    [-10000, "The ocean drained to the last drop", "With all the water gone, the sea floor is one great dry landscape: mountain ridges longer than any on land, wide flat plains of mud, and the trenches, the deepest of them the Challenger Deep, about 10,935 m down (the map's depths are averaged over about 10 km, so it shows a little less). Only for imagining: there's nowhere for the water to go."],
    [-3000, "Only the deep ocean basins left", "The continental shelves and slopes are dry, and the ridges where plates part stand up as long mountain chains; the water lies in the deep basins and trenches. Only for imagining: the sea has never been anywhere near this low."],
    [-135, "Lower than the sea has been for millions of years", "Even at the coldest of the ice ages the sea was only about 120-130 m lower than today. Lower than that the wide continental shelves dry out, and the oceans pull back towards the steep continental slopes. Only for imagining."],
    [-100, "The last ice age, about 20,000 years ago", "Britain was joined to Europe across Doggerland, Asia to America by the Bering land bridge, Australia to New Guinea (Sahul), and Indonesia's islands to Asia (Sundaland). People walked into the Americas this way."],
    [-50, "The ice melting, about 15,000 to 11,000 years ago", "The great ice sheets melted and the sea rose fast, sometimes several metres a century. The Bering land bridge went under."],
    [-10, "About 10,000 to 8,000 years ago", "Doggerland's last hills sank under the North Sea about 8,000 years ago, making Britain an island; the Black Sea may have flooded then too."],
    [0, "Today's sea level, near enough", "The sea has stayed within a few metres of today's level for about 6,000 years, while the first cities grew."],
    [10, "A rise within reach of this century and the next", "Today's sea is rising about 4 mm a year and speeding up; a metre or more is possible by 2100-2150. A few metres would flood low-lying deltas and coasts: Bangladesh, the Nile delta, the Netherlands, Florida, Shanghai."],
    [40, "If Greenland and West Antarctica melted", "Greenland's ice holds about 7 m of sea-level rise and West Antarctica's about 3-5 m: many coastal cities would be underwater."],
    [70, "If all the ice melted", "All the ice on Earth would raise the sea by about 70 m: London, New York, Shanghai and much of Florida, the Netherlands, Bangladesh and the Amazon basin would be under the sea. It would take thousands of years."],
    [300, "As high as the seas of the dinosaurs' time", "In warm ages with no ice at all, like the Cretaceous about 90 million years ago, the sea was up to about 250 m higher than today, and a shallow sea split North America in two. Melting today's ice can't do it: above +70 m it's only for imagining."],
    [2000, "Only the uplands above water", "The lowlands and plains of every continent are under the sea; what's left are islands of high ground: plateaus and mountain ranges. There isn't this much water on Earth: only for imagining."],
    [6500, "The last peaks", "Above about 4,000 m only Tibet, the Himalayas and the highest Andes are left above water; Everest, 8,849 m, would be the last land of all. The map's heights are averaged over about 10 km, so its highest ground goes under sooner, at about 6,400 m."]];
  const levelText = L => LEVEL_TEXT.find(x => L <= x[0]) || LEVEL_TEXT[LEVEL_TEXT.length - 1];
  function syncLevelBar() {
    const show = !!E.view && E.on.has("sealevel");
    $("levelBar").hidden = !show; if (!show) return;
    const L = E.level;
    $("levelName").textContent = `Sea level: ${L > 0 ? "+" : L < 0 ? "−" : ""}${Math.abs(L).toLocaleString("en-GB")} m`;
    const i = levelIndex(L); if (+$("levelRange").value !== i) $("levelRange").value = i;
    $("levelBar").querySelectorAll("[data-lv]").forEach(b => b.classList.toggle("on", +b.dataset.lv === L));
  }
  function setLevel(L) {
    E.level = LEVEL_EDGES[levelIndex(Math.max(LEVEL_MIN, Math.min(LEVEL_MAX, Math.round(L))))]; save();
    if (E.sel && E.sel.kind === "sealevel") showCard(E.sel);
    syncLevelBar(); if (E.view) E.view.requestDraw();
  }
  $("levelRange").max = LEVEL_EDGES.length - 1;
  $("levelRange").addEventListener("input", e => setLevel(LEVEL_EDGES[+e.target.value]));
  $("levelBar").querySelectorAll("[data-lv]").forEach(b => { b.onclick = () => setLevel(+b.dataset.lv); });
  // the arrows: a step at a time, and on and on while held
  $("levelBar").querySelectorAll("[data-step]").forEach(b => {
    let hold = 0;
    const step = () => setLevel(LEVEL_EDGES[Math.max(0, Math.min(LEVEL_EDGES.length - 1, levelIndex(E.level) + +b.dataset.step))]);
    const stop = () => { clearTimeout(hold); clearInterval(hold); hold = 0; };
    b.addEventListener("pointerdown", e => { e.preventDefault(); step(); stop(); hold = setTimeout(() => { hold = setInterval(step, 70); }, 400); });
    ["pointerup", "pointerleave", "pointercancel"].forEach(ev => b.addEventListener(ev, stop));
    b.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); step(); } });
  });
  // The drained ocean's picture is laid over the sand as a shade: black, clear where the picture (in grey, brightened by
  // DRAIN_GAIN) is white, and thicker the darker it is. The same sum as multiplying by it, without the canvas's blend
  // modes, which draw nothing on some phones (js/mapview.js, INKS).
  const DRAIN_GAIN = 1.8;
  function shadeOf(d) { // (pixels, changed where they are)
    for (let i = 0; i < d.length; i += 4) {
      d[i + 3] = 255 - Math.min(255, DRAIN_GAIN * (0.2126 * d[i] + 0.7152 * d[i + 1] + 0.0722 * d[i + 2]));
      d[i] = d[i + 1] = d[i + 2] = 0;
    }
    return d;
  }
  // the finer tiles on screen, drawn into the layer in the flat map's shape (a strip per degree of latitude), each in place
  // of what's there and on whole pixels, so no lines show between the strips
  function drawDrainTiles(view, ctx, S) {
    const T = S.tiles, t = view.t, dpr = view.dpr, Wk = view.BW * t.k;
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    view.copies().filter(dx => t.x + dx + Wk > 0 && t.x + dx < view.w).forEach(dx => {
      const X = x => Math.round(dpr * (t.x + dx + x * t.k)), Y = y => Math.round(dpr * (t.y + y * t.k));
      for (const key of T.set) {
        const [tx, ty] = key.split("_").map(Number), lon0 = -180 + tx * T.deg, latT = 90 - ty * T.deg;
        const a = view.flat([lon0, latT]), b = view.flat([lon0 + T.deg, Math.max(-89.9, latT - T.deg)]);
        if (!a || !b) continue;
        const sx0 = t.x + dx + a[0] * t.k, sx1 = t.x + dx + b[0] * t.k, sy0 = t.y + a[1] * t.k, sy1 = t.y + b[1] * t.k;
        if (sx1 < 0 || sx0 > view.w || sy1 < 0 || sy0 > view.h) continue;
        let im = T.img.get(key);
        if (!im) {
          im = { cv: null }; T.img.set(key, im);
          loadImg(`data/earth/drain/1/${key}.jpg`).then(img => {
            const c = document.createElement("canvas"), cx = c.getContext("2d"); c.width = img.naturalWidth; c.height = img.naturalHeight;
            cx.drawImage(img, 0, 0);
            const p = cx.getImageData(0, 0, c.width, c.height); shadeOf(p.data); cx.putImageData(p, 0, 0);
            im.cv = c; view.requestDraw();
          }).catch(() => {});
        }
        if (!im.cv) continue;
        const per = T.size / T.deg;
        for (let s = 0; s < T.deg; s++) {
          const lat = latT - s; if (lat - 1 < -85) break;
          const y0 = view.flat([lon0, lat])[1], y1 = view.flat([lon0, lat - 1])[1];
          const l = X(a[0]), top = Y(y0), w = X(b[0]) - l, h = Y(y1) - top;
          if (w > 0 && h > 0) { ctx.clearRect(l, top, w, h); ctx.drawImage(im.cv, 0, s * per, T.size, per, l, top, w, h); }
        }
      }
    });
  }
  const rasterCode = (S, ll) => { // (the code at a place)
    const j = Math.min(S.H - 1, Math.max(0, Math.floor((90 - ll[1]) / 180 * S.H))), i = ((Math.floor((ll[0] + 180) / 360 * S.W) % S.W) + S.W) % S.W;
    return S.codes[j * S.W + i];
  };
  function ageAt(ll) {
    const S = E.data.seafloor; if (!S) return null;
    const v = rasterCode(S, ll);
    if (v <= 200) return { age: v, ocean: true };
    const o = OROGENS[v - 201];
    return o ? { age: o[1], ocean: false, orogen: o } : null;
  }
  const AGE_ALPHA = 0.72;
  const drawSeafloor = view => drawRaster(view, E.data.seafloor, AGE_ALPHA, "sea");
  function drawRaster(view, S, alpha, keep, how) {
    const main = view.ctx, dpr = view.dpr, t = view.t, W0 = view.canvas.width, H0 = view.canvas.height, LUT = S.lut;
    let RGBA = S.rgba;
    // drawn on a layer of its own, cut to the sea or the land with the map's own outlines (so the coast stays sharp), then
    // laid on the map
    if (!S.layer) S.layer = document.createElement("canvas");
    if (S.layer.width !== W0 || S.layer.height !== H0) { S.layer.width = W0; S.layer.height = H0; }
    const ctx = S.layer.getContext("2d");
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalCompositeOperation = "source-over"; ctx.clearRect(0, 0, W0, H0);
    ctx.save(); ctx.imageSmoothingEnabled = true;
    // on the graphics card if it can be (js/glraster.js: smooth at any zoom, sharper tiles where there are some)
    if (!S.pic) S.pic = { src: null, ver: 0, ink: S.ink, gain: S.gain, tiles: S.tiles ? { levels: [{ ppd: S.tiles.size / S.tiles.deg, deg: S.tiles.deg, has: k => S.tiles.set.has(k), url: k => `data/earth/drain/1/${k}.jpg` }] } : null };
    if (S.pic.kind !== "level" && (S.pic.src !== S.world || S.pic.ver !== S.ver)) { S.pic.src = S.world; S.pic.ver = S.ver; }
    const glc = GG.glRaster && GG.glRaster.render(view, S.pic);
    if (!glc && S.paint) { S.paint(); RGBA = S.rgba; } // (the sea level the old way: coloured now)
    if (glc) { ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(glc, 0, 0); }
    else if (view.mode === "flat") {
      if (S.flatFor !== view.flat) { // (the coloured world re-drawn into the flat map's own shape, row by row)
        const TW = Math.min(4096, Math.round(view.BW * 4)), TH = Math.round(TW * view.BH / view.BW);
        const cv = document.createElement("canvas"); cv.width = TW; cv.height = TH; const cx = cv.getContext("2d");
        for (let y = 0; y < TH; y++) {
          const ll = view.flat.invert([view.BW / 2, (y + 0.5) * view.BH / TH]); if (!ll) continue;
          const sy = Math.max(0, Math.min(S.H - 1, Math.floor((90 - ll[1]) / 180 * S.H)));
          const x0 = view.flat([-180, ll[1]])[0], x1 = view.flat([180, ll[1]])[0];
          cx.drawImage(S.shade || S.world, 0, sy, S.W, 1, x0 / view.BW * TW, y, (x1 - x0) / view.BW * TW, 1);
        }
        S.flat = cv; S.flatFor = view.flat;
      }
      const Wk = view.BW * t.k;
      view.copies().filter(dx => t.x + dx + Wk > 0 && t.x + dx < view.w).forEach(dx => {
        ctx.setTransform(dpr * t.k, 0, 0, dpr * t.k, dpr * (t.x + dx), dpr * t.y);
        ctx.drawImage(S.flat, 0, 0, view.BW, view.BH);
      });
      if (S.tiles && view.pxPerDeg() > 7) drawDrainTiles(view, ctx, S); // (zoomed in: the finer tiles over it)
    } else {
      const step = view.moving ? 2.5 : 1, g = view.globeState(), Rg = g.scale;
      const key = [g.rotate[0], g.rotate[1], Rg, view.w, view.h, step].join(",");
      if (S.globeKey !== key) {
        S.globeKey = key;
        const cw = Math.ceil(view.w / step), ch = Math.ceil(view.h / step);
        if (!S.globe || S.globe.width !== cw || S.globe.height !== ch) { S.globe = document.createElement("canvas"); S.globe.width = cw; S.globe.height = ch; S.gimg = S.globe.getContext("2d").createImageData(cw, ch); }
        const d = S.gimg.data, RAD = Math.PI / 180, lon0 = -g.rotate[0], phi0 = -g.rotate[1] * RAD, sp = Math.sin(phi0), cp = Math.cos(phi0);
        const cxs = view.w / 2, cys = view.h / 2, W = S.W, H = S.H, ages = S.codes;
        d.fill(0);
        for (let j = 0, i = 0; j < ch; j++) {
          const y = (cys - (j + 0.5) * step) / Rg;
          for (let k = 0; k < cw; k++, i += 4) {
            const x = ((k + 0.5) * step - cxs) / Rg, rho2 = x * x + y * y;
            if (rho2 >= 1) continue;
            const cc = Math.sqrt(1 - rho2), lat = Math.asin(cc * sp + y * cp) / RAD;
            let lon = lon0 + Math.atan2(x, cc * cp - y * sp) / RAD; lon = ((lon + 180) % 360 + 360) % 360;
            const n = Math.min(H - 1, Math.floor((90 - lat) / 180 * H)) * W + Math.min(W - 1, Math.floor(lon / 360 * W));
            if (RGBA) { const o = n * 4; d[i] = RGBA[o]; d[i + 1] = RGBA[o + 1]; d[i + 2] = RGBA[o + 2]; d[i + 3] = RGBA[o + 3]; continue; }
            const o = ages[n] * 4; d[i] = LUT[o]; d[i + 1] = LUT[o + 1]; d[i + 2] = LUT[o + 2]; d[i + 3] = LUT[o + 3];
          }
        }
        S.globe.getContext("2d").putImageData(S.gimg, 0, 0);
      }
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.drawImage(S.globe, 0, 0, view.w, view.h);
    }
    ctx.restore();
    // (the same land as the map under it, at its level: on the world map zoomed in, its finer level's tiles, by `key`)
    const G = view.geo, L = G ? view.landSet() : null;
    if (G && keep !== "none") {
      ctx.globalCompositeOperation = keep === "land" ? "destination-in" : "destination-out";
      paint(view, "mask:" + (L.key || L.level), L.feats, { fill: "#000" }, ctx);
      ctx.globalCompositeOperation = "destination-out"; // (the lakes are never either layer's)
      if (L.lakes) paint(view, "masklk:" + (L.key || L.level), [].concat(L.lakes), { fill: "#000" }, ctx);
    }
    if (how && how.mask) { ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalCompositeOperation = "destination-in"; ctx.drawImage(how.mask, 0, 0); }
    ctx.globalCompositeOperation = "source-over";
    main.save(); main.setTransform(1, 0, 0, 1, 0, 0); main.globalAlpha = alpha;
    main.drawImage(S.layer, 0, 0); main.restore();
  }
  const groupOf = kind => (/ridge|rift/i.test(kind) ? "divergent" : /transform/i.test(kind) ? "transform" : "convergent");

  // ----- colours (CSS tokens, light and dark) -----
  function readColours() {
    const cs = getComputedStyle(document.documentElement), v = n => cs.getPropertyValue(n).trim();
    E.col = { plates: [0, 1, 2, 3, 4, 5].map(i => v("--e-plate-" + i)), divergent: v("--e-div"), convergent: v("--e-conv"),
      transform: v("--e-trans"), volc: v("--e-volc"), hot: v("--e-hot"), ring: v("--e-ring"), sea: v("--e-sea"),
      fg: v("--fg"), halo: v("--halo"), panel: v("--panel"), sel: v("--flash"), bg: v("--bg"),
      warm: v("--e-warm"), cold: v("--e-cold"), wind: v("--e-wind"), jet: v("--e-jet"),
      shallow: v("--e-q-shallow"), intermediate: v("--e-q-mid"), deep: v("--e-q-deep"),
      ranges: RANGE_KINDS.reduce((o, k) => (o[k] = v("--e-r-" + k), o), {}),
      crater: v("--e-crater"), fossils: FOSSIL_IDS.reduce((o, k) => (o[k] = v("--e-f-" + k), o), {}),
      wonder: v("--e-wonder"), fossil: v("--e-fossil"), river: v("--e-river"), ice: v("--e-ice"), iceEdge: v("--e-ice-edge"), seaIce: v("--e-sea-ice"), x: ["high", "low", "deep", "climate", "other"].reduce((o, k) => (o[k] = v("--e-x-" + k), o), {}) };
  }

  // ----- drawing helpers -----
  // Flat map: each group's shapes as one Path2D in the flat map's own (zoom 1) coordinates, made once per map size
  // and drawn into every copy on screen; globe: one Path2D per group for the view (the map's globePath).
  let cacheFor = null, cache = new Map();
  function flatPath(view, key, objs) {
    if (cacheFor !== view.flat || cache.size > 60) { cacheFor = view.flat; cache = new Map(); } // (a finer level's masks: a new key as tiles come and go)
    let p = cache.get(key);
    if (!p) {
      const path = d3.geoPath(view.flat); p = new Path2D();
      objs.forEach(o => { const s = path(o); if (s) p.addPath(new Path2D(s)); });
      cache.set(key, p);
    }
    return p;
  }
  // fill or stroke a group of shapes; widths and dashes in screen pixels (offset: how far the dashes have moved along the
  // lines, for the moving currents and winds); on the map's canvas, or another the same size (`ctx`)
  function paint(view, key, objs, st, ctx = view.ctx) {
    if (!objs || !objs.length) return;
    const dpr = view.dpr, t = view.t;
    ctx.save();
    ctx.globalAlpha = st.alpha == null ? 1 : st.alpha;
    ctx.lineJoin = "round"; ctx.lineCap = "round";
    const go = (k, p) => {
      if (st.fill) { ctx.fillStyle = st.fill; if (p) ctx.fill(p); else ctx.fill(); }
      if (st.stroke) {
        ctx.strokeStyle = st.stroke; ctx.lineWidth = st.width / k; ctx.setLineDash(st.dash ? st.dash.map(d => d / k) : []);
        if (st.offset) ctx.lineDashOffset = st.offset / k;
        if (p) ctx.stroke(p); else ctx.stroke();
      }
    };
    if (view.mode === "flat") {
      const p = flatPath(view, key, objs), Wk = view.BW * t.k;
      view.copies().filter(dx => t.x + dx + Wk > 0 && t.x + dx < view.w).forEach(dx => {
        ctx.setTransform(dpr * t.k, 0, 0, dpr * t.k, dpr * (t.x + dx), dpr * t.y); go(t.k, p);
      });
    } else {
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      go(1, view.globePath(key, "earth", objs, !st.stroke)); // (this view's path for them: made fast, kept while the globe is still)
    }
    ctx.restore();
  }
  // a point's places on screen: one per flat copy, or one on the globe's near side
  function screenPts(view, ll, margin = 40) {
    if (view.mode === "flat") {
      const b = view.flat(ll); if (!b || b[1] < 0 || b[1] > view.BH) return [];
      const t = view.t, out = [];
      view.copies().forEach(dx => {
        const x = t.x + dx + b[0] * t.k, y = t.y + b[1] * t.k;
        if (x > -margin && x < view.w + margin && y > -margin && y < view.h + margin) out.push([x, y]);
      });
      return out;
    }
    const p = view.globePoint(ll, 0.01); // (as view.visible(ll) and the projection, faster: js/mapview.js)
    return p ? [p] : [];
  }
  // a line feature's pieces on screen, as lists of [x, y] (split where the globe hides it)
  function linesOf(g) { return g.type === "LineString" ? [g.coordinates] : g.type === "MultiLineString" ? g.coordinates : []; }
  function screenLines(view, f) {
    const out = [];
    if (view.mode === "flat") {
      if (f._bv !== view.flat) { // (cut where a line would jump across the map: it crosses the map's edge there)
        f._b = []; f._bv = view.flat;
        linesOf(f.geometry || f).forEach(l => { let cur = [];
          l.forEach(p => { const b = view.flat(p); if (cur.length && Math.abs(b[0] - cur[cur.length - 1][0]) > view.BW / 2) { f._b.push(cur); cur = []; } cur.push(b); });
          if (cur.length > 1) f._b.push(cur); });
      }
      const t = view.t;
      view.copies().forEach(dx => f._b.forEach(l => out.push(l.map(b => [t.x + dx + b[0] * t.k, t.y + b[1] * t.k]))));
      return out;
    }
    linesOf(f.geometry || f).forEach(l => {
      let cur = [];
      l.forEach(p => {
        const q = view.globePoint(p, 0.02); // (d3.geoDistance(p, centre) < π/2 - 0.02, and projected: js/mapview.js)
        if (q) { cur.push(q); return; }
        if (cur.length > 1) out.push(cur); cur = [];
      });
      if (cur.length > 1) out.push(cur);
    });
    return out;
  }
  function segDist(x, y, a, b) {
    const ex = b[0] - a[0], ey = b[1] - a[1], L = ex * ex + ey * ey;
    const u = L ? Math.max(0, Math.min(1, ((x - a[0]) * ex + (y - a[1]) * ey) / L)) : 0;
    return Math.hypot(a[0] + u * ex - x, a[1] + u * ey - y);
  }
  function nearestLine(view, feats, x, y, reach) {
    let best = null, bd = reach;
    feats.forEach(f => screenLines(view, f).forEach(l => {
      for (let i = 1; i < l.length; i++) {
        const a = l[i - 1], b = l[i];
        if (Math.min(a[0], b[0]) > x + bd || Math.max(a[0], b[0]) < x - bd || Math.min(a[1], b[1]) > y + bd || Math.max(a[1], b[1]) < y - bd) continue;
        const d = segDist(x, y, a, b); if (d < bd) { bd = d; best = f; }
      }
    }));
    return best;
  }

  // ----- the layers, in drawing order -----
  function draw(view) {
    if (GG.splashShowing) return; // (the map is behind the splash)
    if (!E.col.fg) readColours();
    const D = E.data, on = id => E.on.has(id) && D[id], col = E.col, ppd = view.pxPerDeg(), sel = E.sel;
    const drained = on("sealevel") && E.level < 0; // (below today's level: the dry sea floor shows its relief)
    if (drained && !D.drain) need("drain");
    if (on("seafloor")) drawSeafloor(view);
    if (on("iceage") && D.sealevel) { // (the coasts of the ice age: the sea 120 m lower; its own copy of the heights' colours)
      if (!E.iceSea) E.iceSea = { W: D.sealevel.W, H: D.sealevel.H, codes: D.sealevel.codes, flat: null, flatFor: null, globe: null, globeKey: "", at: null };
      levelWorld(E.iceSea, -120); drawRaster(view, E.iceSea, 0.85, "sea");
    }
    if (on("iceage")) {
      paint(view, "lgm", D.iceage.features, { fill: col.ice, alpha: 0.82 });
      paint(view, "lgm", D.iceage.features, { stroke: col.iceEdge, width: 1.4, alpha: 0.9, dash: [6, 3] });
      if (sel && sel.kind === "icesheet") paint(view, "sel:lgm" + sel.id, [sel.o], { stroke: col.sel, width: 3, alpha: 0.9 });
    }
    if (on("glaciers") && E.seaice.index) { // (the sea ice this month and year, both poles)
      const y = iceYearNow(), d = iceYearData(y), m = E.month;
      if (d) ["N", "S"].forEach(H => { const f = d[H][m - 1]; if (!f) return;
        const sel = E.sel && E.sel.kind === "seaice" && E.sel.o.H === H;
        paint(view, `seaice-${H}-${y}-${m}`, [f], { fill: col.seaIce, alpha: sel ? 0.9 : 0.72 });
        paint(view, `seaice-${H}-${y}-${m}`, [f], { stroke: sel ? col.sel : col.iceEdge, width: sel ? 2.5 : 1, alpha: 0.85, dash: sel ? null : [4, 3] }); });
    }
    if (on("glaciers")) {
      paint(view, "ice-today", D.glaciers.features, { fill: col.ice, alpha: 0.95 });
      paint(view, "ice-today", D.glaciers.features, { stroke: col.iceEdge, width: 0.8, alpha: 0.9 });
    }
    if (on("sealevel")) {
      levelWorld(D.sealevel, E.level);
      if (E.level !== 0) drawRaster(view, D.sealevel, drained ? 1 : 0.85, E.level > 0 ? "land" : "sea");
      // (the drained ocean's picture, as a shade over the sand (shadeOf): the ridges, plains and trenches of the dry sea
      // floor, cut to where it's dry; the water that's left stays the map's own sea)
      if (drained && D.drain) drawRaster(view, D.drain, 0.8, "sea", { mask: D.sealevel.layer });
    }
    if (on("climate")) {
      drawRaster(view, D.climate, 0.7, "land");
      paint(view, "climlines", CLIMATE_LINES, { stroke: col.fg, width: 1.1, alpha: 0.55, dash: [5, 4] });
    }
    if (sel && sel.kind === "seafloor") screenPts(view, sel.ll, 10).forEach(([x, y]) => {
      const c = view.ctx; c.save(); c.setTransform(view.dpr, 0, 0, view.dpr, 0, 0);
      c.beginPath(); c.arc(x, y, 7, 0, 2 * Math.PI); c.lineWidth = 3; c.strokeStyle = col.panel; c.stroke(); c.lineWidth = 2; c.strokeStyle = col.sel; c.stroke(); c.restore();
    });
    if (on("plates")) {
      D.plates.byColour.forEach((fs, i) => paint(view, "plates" + i, fs, { fill: col.plates[i], alpha: 0.24 }));
      if (!E.on.has("boundaries")) paint(view, "plateEdges", D.plates.features, { stroke: col.fg, width: 0.8, alpha: 0.35 });
    }
    if (on("ranges")) RANGE_KINDS.forEach(k => {
      paint(view, "r-" + k, D.ranges.byKind[k], { fill: col.ranges[k], alpha: 0.4 });
      paint(view, "r-" + k, D.ranges.byKind[k], { stroke: col.ranges[k], width: 1, alpha: 0.85 });
    });
    if (on("fossils")) D.fossils.features.forEach(f => {
      const c = col.fossils[f.properties.id], s = sel && sel.kind === "fossil" && sel.o === f;
      paint(view, "fo-" + f.properties.id, [f], { fill: c, alpha: s ? 0.5 : 0.28 });
      paint(view, "fo-" + f.properties.id, [f], { stroke: c, width: s ? 3 : 1.6, alpha: 0.95, dash: [5, 3] });
    });
    if (sel && sel.kind === "range") paint(view, "sel:range" + sel.id, [sel.o], { fill: col.sel, alpha: 0.25, stroke: col.sel, width: 2.5 });
    if (sel && (sel.kind === "plate" || sel.kind === "sea")) paint(view, "sel:" + sel.kind + sel.id, [sel.o], { fill: col.sel, alpha: 0.22, stroke: col.sel, width: 2 });
    if (on("ring")) paint(view, "ring", [D.ring], { stroke: col.ring, width: ringWidth(ppd), alpha: sel && sel.kind === "ring" ? 0.55 : 0.3 });
    if (on("boundaries")) ["divergent", "convergent", "transform"].forEach(t => paint(view, "b-" + t, D.boundaries.byType[t], { stroke: col[t], width: 1.5, alpha: 0.85 }));
    if (on("features")) {
      const all = D.features.features;
      const thin = on("sealevel") && E.level <= -2000; // (with the sea drained the relief shows the ridges and trenches: the lines become thin guides)
      paint(view, "f-halo", all, { stroke: col.halo, width: thin ? 2.6 : 5, alpha: thin ? 0.35 : 0.55 });
      ["divergent", "convergent", "transform"].forEach(g => paint(view, "f-" + g, D.features.byGroup[g], { stroke: col[g], width: thin ? 1.3 : 2.8, alpha: thin ? 0.75 : 0.95 }));
    }
    if (sel && (sel.kind === "feature" || sel.kind === "boundary")) {
      paint(view, "sel:" + sel.kind + sel.id, [sel.o], { stroke: col.sel, width: 6, alpha: 0.9 });
    }
    if (on("basins")) {
      const B = D.basins;
      Object.entries(B.byOcean).forEach(([oc, fs]) => paint(view, "basin:" + oc, fs, { fill: BASIN_COLS[oc], alpha: 0.42 }));
      paint(view, "basinLines", B.big, { stroke: col.fg, width: ppd < 3 ? 0.5 : 0.8, alpha: 0.45 });
      if (sel && sel.kind === "basin") paint(view, "sel:basin" + sel.id, [sel.o], { stroke: col.sel, width: 2.5, alpha: 0.9 });
    }
    if (on("rivers")) {
      const R = D.rivers.byRank;
      paint(view, "riv0", R[0], { stroke: col.river, width: ppd < 3 ? 1.6 : 2.4, alpha: 0.9 });
      if (ppd > 1.6) paint(view, "riv1", R[1], { stroke: col.river, width: ppd < 5 ? 1 : 1.6, alpha: 0.85 });
      if (ppd > 4) paint(view, "riv2", R[2], { stroke: col.river, width: 1, alpha: 0.75 });
      // zoomed in further: HydroSHEDS' river network (tools/build_hydro.py), each line as wide as its flow; further in,
      // its smaller rivers in tiles (each loaded the first time it's on screen)
      if (ppd > RIVER_DETAIL) {
        if (!D.hydro) need("hydro");
        else {
          if (ppd > RIVER_FINE) hydroTilesOnScreen(view).forEach(k => { const t = E.data["hydro:" + k]; if (t) paint(view, "hyt" + k, t.features, { stroke: col.river, width: 0.5, alpha: 0.6 }); else need("hydro:" + k); });
          D.hydro.byQ.forEach((fs, q) => q && paint(view, "hyq" + q, fs, { stroke: col.river, width: HYDRO_W[q] * (ppd > 20 ? 1.4 : 1), alpha: 0.8 }));
        }
      }
      if (sel && sel.kind === "river") paint(view, "sel:river" + sel.id, [sel.o], { stroke: col.sel, width: 4.5, alpha: 0.85 });
    }
    if (on("storms")) { // (this month's major storms since 1980, and the famous storms of any month, bolder)
      const S = D.storms, M = E.month;
      S.byMonth[M].forEach((fs, k) => paint(view, `storm${M}c${k}`, fs, { stroke: STORM_COLS[k], width: ppd < 3 ? 1 : 1.5, alpha: 0.75 }));
      S.famous.forEach((fs, k) => paint(view, `stormFc${k}`, fs, { stroke: STORM_COLS[k], width: ppd < 3 ? 2.2 : 3, alpha: 0.95 }));
      if (sel && sel.kind === "storm") paint(view, "sel:storm" + sel.id, sel.o.properties.s.runs, { stroke: col.sel, width: 5, alpha: 0.6 });
    }
    if (on("hotspots")) paint(view, "chains", D.hotspots.filter(h => h.line).map(h => h.line), { stroke: col.hot, width: 1.6, dash: [1, 4], alpha: 0.85 });
    // (the currents and winds are drawn on their own canvas, as the months glide by: drawFlows; their names here)
    const F = flowsFor(E.month);
    const ctx = view.ctx;
    ctx.save(); ctx.setTransform(view.dpr, 0, 0, view.dpr, 0, 0);
    const boxes = [];
    const fits = (x0, y0, x1, y1) => {
      if (boxes.some(b => x0 < b[2] && x1 > b[0] && y0 < b[3] && y1 > b[1])) return false;
      boxes.push([x0, y0, x1, y1]); return true;
    };
    E.hits = { volc: [], hot: [], quake: [], live: [], place: [], crater: [] };
    if (on("craters")) drawCraters(view, ctx, ppd);
    if (on("quakes")) drawQuakes(view, ctx, ppd);
    if (on("live")) drawLive(view, ctx, ppd);
    if (on("volcanoes")) drawVolcanoes(view, ctx, ppd);
    if (on("hotspots")) drawHotspots(view, ctx, ppd);
    if (on("places")) { drawPlaces(view, ctx, D.places.wonders, "wonder"); drawPlaces(view, ctx, D.places.extremes, "extreme"); }
    if (on("fossils")) drawFossilSites(view, ctx);
    if (on("straits")) drawStraits(view, ctx);
    // labels: oceans and plates first, then the named lines, the seas, the volcanoes
    if (on("climate")) {
      const mid = view.mode === "flat" ? view.flat.invert([((view.w / 2 - view.t.x) / view.t.k % view.BW + view.BW) % view.BW, view.BH / 2]) : [-view.globeState().rotate[0], 0];
      CLIMATE_LINES.forEach(f => screenPts(view, [mid ? mid[0] : 0, f.properties.lat], 0).forEach(([x, y]) =>
        label(ctx, f.properties.name, x, y - 8, fits, { size: 10.5, italic: true, colour: col.fg, alpha: 0.85 })));
    }
    if (on("seas")) drawSeaLabels(view, ctx, ppd, fits, true);
    if (on("plates")) drawPlateLabels(view, ctx, ppd, fits);
    if (on("ranges")) drawRangeLabels(view, ctx, ppd, fits);
    if (on("iceage") && ppd > 1.2) D.iceage.features.forEach(f => screenPts(view, f.properties.label, 0).forEach(([x, y]) =>
      label(ctx, f.properties.name.replace(/ \(ice age\)$/, ""), x, y, fits, { size: 11, italic: true, colour: col.iceEdge })));
    if (on("fossils") && ppd > 1.5) D.fossils.features.forEach(f => f.properties.labels.forEach(ll => screenPts(view, ll, 0).forEach(([x, y]) =>
      label(ctx, f.properties.name, x, y, fits, { size: 10.5, italic: true, colour: col.fossils[f.properties.id] }))));
    if (on("craters") && ppd > 2.5) E.hits.crater.forEach(h => label(ctx, h.o.name, h.x + Math.max(8, h.r + 3), h.y, fits, { colour: col.fg, align: "left", size: 10.5 }));
    if (on("features")) drawLineLabels(view, ctx, fits, D.features.features);
    if (on("currents")) drawLineLabels(view, ctx, fits, F.currents, f => col[f.properties.kind]);
    if (on("rivers")) drawLineLabels(view, ctx, fits, D.rivers.named.filter(f => f.properties.rank <= (ppd < 2 ? 2 : ppd < 5 ? 4 : 9)), () => col.river);
    if (on("seas")) drawSeaLabels(view, ctx, ppd, fits, false);
    if (on("basins") && ppd > 1.4) D.basins.big.forEach(f => { if (f.properties.name && (f.properties.area > 1e6 || ppd > 3)) screenPts(view, f.properties.label, 0).forEach(([x, y]) =>
      label(ctx, f.properties.name.replace(/ basin$/, ""), x, y, fits, { size: 10.5, italic: true, colour: col.fg })); });
    if (on("storms") && ppd > 1.2) drawLineLabels(view, ctx, fits, D.storms.labels, () => col.fg);
    if (on("hotspots") && ppd > 5) E.hits.hot.forEach(h => label(ctx, h.o.name.replace(/ hotspot$/, ""), h.x + 9, h.y, fits, { colour: col.hot, align: "left" }));
    E.hits.place.forEach(h => { if (h.kind === "strait" && (h.o.pri === 0 ? ppd > 1.2 : ppd > 3)) label(ctx, h.o.name, h.x + 10, h.y, fits, { colour: col.sea, align: "left", size: 10.5, italic: true }); });
    if (ppd > 3.5) E.hits.place.forEach(h => { if (h.kind !== "strait") label(ctx, h.o.name, h.x + 9, h.y, fits, { colour: col.fg, align: "left", size: 10.5 }); });
    if (on("volcanoes") && ppd > 6) E.hits.volc.forEach(h => { if (h.v.pri === 0 || ppd > 25) label(ctx, h.v.name, h.x + 7, h.y + 1, fits, { colour: col.fg, align: "left", size: 10 }); });
    ctx.restore();
    kick(); // (the moving dashes follow the map)
    syncMonthBar(); syncLevelBar(); syncIceBar();
  }
  // ----- the moving currents and winds, on a canvas of their own over the map, so only they are drawn again each frame
  // (about 30 a second; none while the app is hidden; still when the phone asks for less motion). Water: a ribbon with
  // dashes moving along it and solid arrowheads; air: trails of dots moving along a faint track, with open arrowheads.
  let anim = null, raf = 0, lastT = 0, prevT = 0;
  const still = window.matchMedia ? window.matchMedia("(prefers-reduced-motion: reduce)") : { matches: false };
  const flowsOn = () => !!E.view && ((E.on.has("currents") && E.data.currents) || (E.on.has("winds") && E.data.winds));
  function drawFlows(view, ctx, ms, dt) {
    const D = E.data, col = E.col, F = flowsAt(E.monthF), P = projector(view), ppd = view.pxPerDeg();
    for (const k in E.ph) E.ph[k] = (E.ph[k] + dt * FLOW_SPEED[k] / ppd) % 4096; // (4096: a power of two, so no jump)
    // the steady ones as groups (one path each); the ones fading in or out (a season starting or ending) each on its own
    const layer = (list, key, style, colourOf, arrows) => {
      const full = list.filter(o => o.p >= 1), fading = list.filter(o => o.p > 0 && o.p < 1);
      if (full.length) style(full.map(o => o.f), key + ":" + full.map(o => o.v).join(","), 1);
      fading.forEach(o => style([o.f], key + ":" + o.v, o.p));
      ctx.save(); ctx.setTransform(view.dpr, 0, 0, view.dpr, 0, 0);
      list.forEach(o => { if (o.p > 0) flowArrows(view, ctx, P, o.f, 0, arrows[0], E.ph.cur, colourOf(o.f), arrows[1], o.p); });
      ctx.restore();
    };
    if (E.on.has("winds") && D.winds) {
      const sh = 5 * Math.cos(2 * Math.PI * (wrapM(E.monthF) - 7.5) / 12), selId = E.sel && E.sel.kind === "wind" ? E.sel.id : null;
      ctx.save(); ctx.setTransform(view.dpr, 0, 0, view.dpr, 0, 0); ctx.lineCap = "round"; ctx.lineJoin = "round";
      for (const o of variantsOf().wins) {
        const p = presence(o.months, E.monthF); if (p <= 0) continue;
        const f = o.f, jet = f.properties.kind === "jet", c = jet ? col.jet : col.wind, ls = windLines(view, f, sh * (f.properties.shift || 0));
        if (f.properties.id === selId) { ctx.globalAlpha = 0.75 * p; ctx.strokeStyle = col.sel; ctx.lineWidth = 6; strokeLines(ctx, ls); }
        ctx.globalAlpha = 0.28 * p; ctx.strokeStyle = c; ctx.lineWidth = 1.2; strokeLines(ctx, ls);
        const fsh = sh * (f.properties.shift || 0), ph = jet ? E.ph.jet : E.ph.wind;
        ctx.fillStyle = c; flowDots(view, ctx, P, f, fsh, jet ? 10 : 11, ph, jet ? 2 : 1.5, 0.95 * p);
        flowArrows(view, ctx, P, f, fsh, 150, ph, c, false, p);
      }
      ctx.restore();
    }
    if (E.on.has("currents") && D.currents) ["warm", "cold"].forEach(k => {
      const cur = (fs, key, a) => {
        paint(view, "c" + key, fs, { stroke: col[k], width: 4.5, alpha: 0.38 * a }, ctx);
        paint(view, "c" + key, fs, { stroke: col[k], width: 2.6, alpha: a, dash: [10, 12], offset: -ms * 0.02 }, ctx);
      };
      layer(F.currents.filter(o => o.f.properties.kind === k), k, cur, () => col[k], [120, true]);
    });
    // the tapped one, where it is now
    const sel = E.sel;
    if (sel && sel.kind === "current") {
      const o = F.currents.filter(x => x.f.properties.id === sel.id && x.p > 0).sort((a, b) => b.p - a.p)[0];
      if (o) paint(view, "sel:current" + o.v, [o.f], { stroke: col.sel, width: 6, alpha: 0.75 * o.p }, ctx);
    }
  }

  // a wind's lines on screen now (CSS px), moved `sh` degrees north for the season: cut where the globe hides them or a
  // line crosses the flat map's edge, and on every copy of the world on screen
  function windLines(view, f, sh) {
    const out = [], ls = lines(f.geometry), lat = y => Math.max(-89, Math.min(89, y + sh));
    if (view.mode === "flat") {
      const t = view.t, W = view.BW, base = [];
      ls.forEach(l => {
        let cur = [];
        for (const [x, y] of l) { const b = view.flat([x, lat(y)]); if (cur.length && Math.abs(b[0] - cur[cur.length - 1][0]) > W / 2) { base.push(cur); cur = []; } cur.push(b); }
        if (cur.length > 1) base.push(cur);
      });
      view.copies().filter(dx => t.x + dx + W * t.k > 0 && t.x + dx < view.w).forEach(dx => base.forEach(l => out.push(l.map(b => [t.x + dx + b[0] * t.k, t.y + b[1] * t.k]))));
      return out;
    }
    const V = view.gpCache().V, M = V.M, R = Math.PI / 180, edge = Math.sin(0.01); // (the globe's view, as globePoint)
    ls.forEach(l => {
      let cur = [];
      for (const [x, y0] of l) {
        const y = lat(y0) * R, cl = Math.cos(y), u0 = cl * Math.cos(x * R), u1 = cl * Math.sin(x * R), u2 = Math.sin(y);
        if (M[0] * u0 + M[1] * u1 + M[2] * u2 > edge) cur.push([V.tx + V.k * (M[3] * u0 + M[4] * u1 + M[5] * u2), V.ty - V.k * (M[6] * u0 + M[7] * u1 + M[8] * u2)]);
        else { if (cur.length > 1) out.push(cur); cur = []; }
      }
      if (cur.length > 1) out.push(cur);
    });
    return out;
  }
  function strokeLines(ctx, ls) {
    ctx.beginPath();
    for (const l of ls) { ctx.moveTo(l[0][0], l[0][1]); for (let i = 1; i < l.length; i++) ctx.lineTo(l[i][0], l[i][1]); }
    ctx.stroke();
  }
  // ----- dots and arrowheads flowing along a line, placed by distance along it on the ground (degrees), not on screen: they
  // stay on the same stretch of a line as it moves with the seasons, is cut by the globe's edge or the screen, or is zoomed,
  // and move on with the flow (E.ph: how far each kind has flowed, in degrees). Their spacing is a power of two in degrees
  // nearest `gapPx` on screen, so zooming in keeps the marks already there and adds more between them. They fade in at the
  // start of a line and out at its end (no popping on and off).
  E.ph = { wind: 0, jet: 0, cur: 0 };
  const FLOW_SPEED = { wind: 0.014, jet: 0.028, cur: 0.02 }; // px a millisecond on screen, whatever the zoom
  // a feature's lines on the ground, with the distance along each: the pieces cut at the date line joined up again
  // (longitudes running on past 180), and a line that comes back to its start (a jet stream, all round the world) a loop
  function groundLines(f) {
    if (f._gl) return f._gl;
    const joined = [];
    for (const l of lines(f.geometry)) {
      const prev = joined[joined.length - 1], end = prev && prev[prev.length - 1];
      const r = end ? (((end[0] - l[0][0]) % 360) + 360) % 360 : 1; // (0: the same longitude, 180 and -180 alike)
      if (end && Math.abs(Math.abs(l[0][0]) - 180) < 1e-6 && (r < 1e-6 || r > 360 - 1e-6) && Math.abs(end[1] - l[0][1]) < 1e-3) {
        const dx = end[0] - l[0][0]; // (the same point, 360 degrees on)
        for (let i = 1; i < l.length; i++) prev.push([l[i][0] + dx, l[i][1]]);
      } else joined.push(l.map(q => [q[0], q[1]]));
    }
    f._gl = joined.map(l => {
      const c = [0];
      for (let i = 1; i < l.length; i++) {
        let dx = Math.abs(l[i][0] - l[i - 1][0]); if (dx > 180) dx = 360 - dx;
        c.push(c[i - 1] + Math.hypot(dx * Math.cos((l[i][1] + l[i - 1][1]) / 2 * Math.PI / 180), l[i][1] - l[i - 1][1]));
      }
      const a = l[0], z = l[l.length - 1], span = Math.abs(z[0] - a[0]);
      return { l, c, L: c[c.length - 1], loop: Math.abs(span - 360) < 0.5 && Math.abs(z[1] - a[1]) < 0.05 };
    }).filter(g => g.L > 0);
    return f._gl;
  }
  function groundAt(g, s) { // [lon, lat] at distance s along a ground line
    const { l, c } = g; let lo = 1, hi = c.length - 1;
    while (lo < hi) { const m = (lo + hi) >> 1; if (c[m] < s) lo = m + 1; else hi = m; }
    const u = c[lo] > c[lo - 1] ? (s - c[lo - 1]) / (c[lo] - c[lo - 1]) : 0;
    let x0 = l[lo - 1][0], x1 = l[lo][0]; if (x1 - x0 > 180) x1 -= 360; else if (x0 - x1 > 180) x1 += 360;
    return [x0 + (x1 - x0) * u, l[lo - 1][1] + (l[lo][1] - l[lo - 1][1]) * u];
  }
  // lon/lat -> the points on screen (CSS px): one for each copy of the world on the flat map, none behind the globe
  function projector(view) {
    if (view.mode === "flat") {
      const t = view.t, W = view.BW, dxs = view.copies().filter(dx => t.x + dx + W * t.k > 0 && t.x + dx < view.w);
      return (lon, lat) => { const b = view.flat([((lon % 360) + 540) % 360 - 180, lat]); return b ? dxs.map(dx => [t.x + dx + b[0] * t.k, t.y + b[1] * t.k]) : []; };
    }
    const V = view.gpCache().V, M = V.M, R = Math.PI / 180, edge = Math.sin(0.01); // (the globe's view, as globePoint)
    return (lon, lat) => {
      const y = lat * R, cl = Math.cos(y), u0 = cl * Math.cos(lon * R), u1 = cl * Math.sin(lon * R), u2 = Math.sin(y);
      return M[0] * u0 + M[1] * u1 + M[2] * u2 > edge ? [[V.tx + V.k * (M[3] * u0 + M[4] * u1 + M[5] * u2), V.ty - V.k * (M[6] * u0 + M[7] * u1 + M[8] * u2)]] : [];
    };
  }
  const pow2 = x => Math.pow(2, Math.round(Math.log2(x)));
  // each mark on a feature's lines: cb(x, y, fade, angle (angled only)) at every `G` degrees, `phase` on; sh: degrees north (the season)
  function marksAlong(view, P, f, sh, G, phase, fadeDeg, minMarks, angled, cb) {
    const lat = y => Math.max(-89, Math.min(89, y + sh)), m = 8, w = view.w + m, h = view.h + m;
    for (const g of groundLines(f)) {
      let gg = G;
      if (g.loop) gg = g.L / Math.max(1, Math.round(g.L / G)); // (a whole number of marks round a loop: no seam)
      else while (minMarks && gg > g.L / (minMarks + 0.5) && gg > 1e-3) gg /= 2; // (short lines get one or more)
      const fd = Math.min(fadeDeg, g.L / 3), e = Math.min(gg, g.L) * 0.05;
      const at = s => { if (g.loop) s = ((s % g.L) + g.L) % g.L; else s = Math.max(0, Math.min(g.L, s)); const q = groundAt(g, s); return P(q[0], lat(q[1])); };
      for (let s = ((phase % gg) + gg) % gg; s < g.L - 1e-9; s += gg) {
        const fade = g.loop ? 1 : Math.min(1, s / fd, (g.L - s) / fd); if (fade <= 0.02) continue;
        const ps = at(s);
        if (!ps.length) continue;
        let qa = null, qb = null;
        ps.forEach((p, i) => {
          if (p[0] < -m || p[0] > w || p[1] < -m || p[1] > h) return;
          if (!angled) { cb(p[0], p[1], fade); return; }
          if (!qa) { qa = at(s - e); qb = at(s + e); } // (the way it flows here: from a little behind to a little ahead)
          const A = qa[i], B = qb[i]; if (!A || !B || Math.abs(B[0] - A[0]) + Math.abs(B[1] - A[1]) > 80) return; // (across the map's edge)
          cb(p[0], p[1], fade, Math.atan2(B[1] - A[1], B[0] - A[0]));
        });
      }
    }
  }
  // dots, faded in 4 steps (one path each)
  function flowDots(view, ctx, P, f, sh, gapPx, phase, r, alpha) {
    const ppd = view.pxPerDeg(), G = pow2(gapPx / ppd), paths = [new Path2D(), new Path2D(), new Path2D(), new Path2D()];
    marksAlong(view, P, f, sh, G, phase, G * 3, 0, false, (x, y, fade) => { const p = paths[Math.min(3, Math.floor(fade * 4))]; p.moveTo(x + r, y); p.arc(x, y, r, 0, 2 * Math.PI); });
    paths.forEach((p, i) => { ctx.globalAlpha = alpha * (i + 1) / 4; ctx.fill(p); });
  }
  // arrowheads, solid (currents) or open (winds), moving on with the flow
  function flowArrows(view, ctx, P, f, sh, gapPx, phase, colour, filled, alpha) {
    const ppd = view.pxPerDeg(), G = pow2(gapPx / ppd), s = filled ? 7 : 5.5;
    ctx.lineWidth = 2; ctx.lineCap = "round"; ctx.lineJoin = "round"; ctx.strokeStyle = ctx.fillStyle = colour;
    marksAlong(view, P, f, sh, G, phase, 30 / ppd, 1, true, (x, y, fade, a) => {
      ctx.globalAlpha = alpha * fade;
      ctx.beginPath(); ctx.moveTo(x - s * Math.cos(a - 0.6), y - s * Math.sin(a - 0.6)); ctx.lineTo(x, y);
      ctx.lineTo(x - s * Math.cos(a + 0.6), y - s * Math.sin(a + 0.6));
      if (filled) { ctx.closePath(); ctx.fill(); } else ctx.stroke();
    });
  }

  // ----- seasons. The month shown glides on (E.monthF: 1 is the start of January, 1.5 the middle; 13 wraps to 1): the
  // wind belts and jet streams move north and south with the tropical rain belt (about 5 degrees each way, furthest north
  // in July and August), redrawn every eighth of a month; a current or wind only there in some months (the monsoons,
  // the monsoon currents, each way of the Somali Current) fades in or out over the last third of the month. The month
  // bar names the month, plays through the year (a month every 2.5 s) and steps back or on (gliding there).
  const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  const STEPS = 8, MONTH_MS = 2500;
  const lines = g => (g.type === "LineString" ? [g.coordinates] : g.coordinates);
  const withLines = (f, ls) => ({ type: "Feature", id: f.id, properties: f.properties,
    geometry: ls.length === 1 ? { type: "LineString", coordinates: ls[0] } : { type: "MultiLineString", coordinates: ls } });
  const wrapM = m => ((m - 1) % 12 + 12) % 12 + 1; // (1 to 12.999)
  // every way a current or wind can be: a current that turns round is two (the other way only in its "rev" months)
  let variants = null;
  function variantsOf() {
    const D = E.data;
    if (variants && variants.cur === D.currents && variants.win === D.winds) return variants;
    const all = m => Array.from({ length: 12 }, (_, i) => i + 1).filter(x => !m.includes(x));
    const curs = [];
    (D.currents ? D.currents.features : []).forEach(f => {
      const r = f.properties.rev;
      if (!r) { curs.push({ f, v: f.properties.id, months: f.properties.months }); return; }
      curs.push({ f, v: f.properties.id, months: all(r) });
      curs.push({ f: withLines(f, lines(f.geometry).map(l => l.slice().reverse()).reverse()), v: f.properties.id + "~", months: r });
    });
    const wins = (D.winds ? D.winds.features : []).map(f => ({ f, v: f.properties.id, months: f.properties.months }));
    return (variants = { cur: D.currents, win: D.winds, curs, wins, shifted: new Map() });
  }
  // how much of a thing there is at month position mf: 1 in its months, 0 out of them, fading over the last third
  const presence = (months, mf) => {
    if (!months) return 1;
    const m0 = Math.floor(wrapM(mf)), m1 = m0 % 12 + 1, t = Math.max(0, Math.min(1, (wrapM(mf) - m0 - 0.667) / 0.333));
    return (months.includes(m0) ? 1 - t : 0) + (months.includes(m1) ? t : 0);
  };
  // the currents and winds at month position mf: each with its presence (p); winds moved to the nearest eighth of a month
  function flowsAt(mf) {
    const V = variantsOf(), q = Math.round((wrapM(mf) - 1) * STEPS) % (12 * STEPS), mq = 1 + q / STEPS;
    let w = V.shifted.get(q);
    if (!w) {
      const sh = 5 * Math.cos(2 * Math.PI * (mq - 7.5) / 12);
      w = V.wins.map(o => ({ ...o, f: o.f.properties.shift
        ? withLines(o.f, lines(o.f.geometry).map(l => l.map(([x, y]) => [x, Math.max(-89, Math.min(89, y + sh * o.f.properties.shift))]))) : o.f }));
      V.shifted.set(q, w);
    }
    return { q, currents: V.curs.map(o => ({ ...o, p: presence(o.months, mf) })), winds: w.map(o => ({ ...o, p: presence(o.months, mf) })) };
  }
  // a month's currents and winds (its start): those there, as features (the card and the taps, the names, the tests)
  function flowsFor(m) {
    const F = flowsAt(m), cur = F.currents.filter(o => o.p > 0.5).map(o => o.f), win = F.winds.filter(o => o.p > 0.5).map(o => o.f);
    return { currents: cur, winds: win, byKind: { warm: cur.filter(f => f.properties.kind === "warm"), cold: cur.filter(f => f.properties.kind === "cold") },
      belts: win.filter(f => f.properties.kind !== "jet"), jets: win.filter(f => f.properties.kind === "jet") };
  }
  let playTimer = 0, target = null;
  const seasonsShown = () => !!E.view && (E.on.has("currents") || E.on.has("winds") || E.on.has("glaciers") || E.on.has("storms"));
  // the month position changed: a new month's name, its current names and taps
  function monthMoved() {
    const m = Math.floor(wrapM(E.monthF));
    if (m === E.month) return;
    E.month = m;
    if (E.sel && E.sel.kind === "seaice") { E.sel = null; if (E.hooks.hideCard) E.hooks.hideCard(); }
    if (E.sel && (E.sel.kind === "current" || E.sel.kind === "wind")) { // (a tapped one gone this month: its card closes)
      const F = flowsFor(m);
      if (!(E.sel.kind === "current" ? F.currents : F.winds).some(f => f.properties.id === E.sel.id)) { E.sel = null; if (E.hooks.hideCard) E.hooks.hideCard(); }
    }
    syncMonthBar();
    if (E.view) E.view.requestDraw();
  }
  // straight to a month (the start of it)
  function setMonth(m) { target = null; E.monthF = wrapM(m); monthMoved(); kick(); }
  // a month back or on: gliding there (straight there when nothing moves)
  function stepMonth(d) {
    E.playing = false;
    if (still.matches) { setMonth(Math.floor(E.monthF) + d); return; }
    target = (target != null ? target : Math.floor(E.monthF)) + d;
    syncMonthBar(); kick();
  }
  // (called on every draw as well: it changes only what's out of date; when nothing moves, the months step on a timer)
  let barState = "";
  function syncMonthBar() {
    const show = seasonsShown(), state = `${show}|${E.month}|${E.playing}`;
    if (state !== barState) {
      barState = state;
      $("monthBar").hidden = !show;
      $("monthName").textContent = MONTHS[E.month - 1];
      $("monthPlay").setAttribute("aria-label", E.playing ? "Pause the months" : "Play through the months");
      $("monthPlay").classList.toggle("on", E.playing);
      $("monthPlayIcon").setAttribute("d", E.playing ? "M8 5v14M16 5v14" : "M8 5l11 7-11 7z");
    }
    const want = show && E.playing && (still.matches || !flowsOn());
    if (want && !playTimer) playTimer = setInterval(() => { if (!document.hidden) setMonth(Math.floor(E.monthF) + 1); }, MONTH_MS);
    else if (!want && playTimer) { clearInterval(playTimer); playTimer = 0; }
  }
  $("monthPrev").onclick = () => stepMonth(-1);
  $("monthNext").onclick = () => stepMonth(1);
  $("monthPlay").onclick = () => { E.playing = !E.playing; target = null; if (E.playing) toggleIcePlay(false); syncMonthBar(); kick(); };
  function frame(now) {
    raf = 0;
    if (!flowsOn()) { clearAnim(); return; }
    const moving = !still.matches && !document.hidden;
    if (moving && now - lastT < 30) { raf = requestAnimationFrame(frame); return; } // (about 30 frames a second)
    const dt = Math.min(100, prevT ? now - prevT : 0); prevT = now; lastT = now;
    if (moving) { // the months glide on (playing), or to the month stepped to
      if (target != null) {
        const d = target - E.monthF, step = dt / 600;
        if (Math.abs(d) <= step) { E.monthF = target; target = null; E.monthF = wrapM(E.monthF); } else E.monthF += Math.sign(d) * step;
      } else if (E.playing) E.monthF = wrapM(E.monthF + dt / MONTH_MS);
      monthMoved();
    }
    const view = E.view, src = view.canvas;
    if (!anim) { anim = document.createElement("canvas"); anim.id = "earthAnim"; anim.setAttribute("aria-hidden", "true"); src.after(anim); }
    if (anim.width !== src.width || anim.height !== src.height) { anim.width = src.width; anim.height = src.height; }
    anim.hidden = false;
    const ctx = anim.getContext("2d");
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.clearRect(0, 0, anim.width, anim.height);
    drawFlows(view, ctx, still.matches ? 0 : now, moving ? dt : 0);
    if (moving) raf = requestAnimationFrame(frame); else prevT = 0;
  }
  function kick() { if (!raf) raf = requestAnimationFrame(frame); }
  function clearAnim() { if (raf) cancelAnimationFrame(raf); raf = 0; prevT = 0; if (anim) anim.hidden = true; }
  document.addEventListener("visibilitychange", () => { prevT = 0; if (!document.hidden && flowsOn()) kick(); });
  if (still.addEventListener) still.addEventListener("change", () => { if (flowsOn()) kick(); });

  const ringWidth = ppd => Math.max(9, Math.min(22, ppd * 1.6));
  // earthquakes: circles sized by magnitude (each step about twice as wide), coloured by depth (shallow quakes do the
  // most damage); a little bigger zoomed in. The famous ones have a ring round them.
  const depthBand = d => (d < 70 ? "shallow" : d < 300 ? "intermediate" : "deep");
  const quakeR = (mag, ppd) => Math.max(2, 2.6 * Math.pow(1.9, mag - 7)) * Math.min(1.7, Math.max(1, Math.pow(ppd / 3, 0.3)));
  function drawQuakes(view, ctx, ppd) {
    const col = E.col;
    for (const q of E.data.quakes) {
      const r = quakeR(q.mag, ppd), sel = E.sel && E.sel.kind === "quake" && E.sel.o === q;
      for (const [x, y] of screenPts(view, q.ll, r + 2)) {
        ctx.beginPath(); ctx.arc(x, y, r, 0, 2 * Math.PI);
        ctx.globalAlpha = sel ? 1 : 0.6; ctx.fillStyle = sel ? col.sel : col[depthBand(q.depth)]; ctx.fill();
        ctx.globalAlpha = 1; ctx.lineWidth = q.name ? 1.6 : 0.8; ctx.strokeStyle = q.name ? col.fg : col.panel; ctx.stroke();
        E.hits.quake.push({ o: q, x, y, r });
      }
    }
    ctx.globalAlpha = 1;
  }
  function drawLive(view, ctx, ppd) {
    const col = E.col, now = Date.now(), list = E.data.live.slice().sort((a, b) => a.mag - b.mag);
    for (const q of list) {
      const r = Math.max(2.5, 2.6 * Math.pow(1.9, q.mag - 7)) * Math.min(1.7, Math.max(1, Math.pow(ppd / 3, 0.3)));
      const sel = E.sel && E.sel.kind === "live" && E.sel.o === q, c = sel ? col.sel : col[depthBand(q.depth)];
      for (const [x, y] of screenPts(view, [q.lon, q.lat], r + 6)) {
        ctx.beginPath(); ctx.arc(x, y, r, 0, 2 * Math.PI); ctx.lineWidth = 1.8; ctx.strokeStyle = c; ctx.stroke();
        if (now - q.time < 864e5) { ctx.beginPath(); ctx.arc(x, y, r + 3.5, 0, 2 * Math.PI); ctx.lineWidth = 1; ctx.stroke(); } // (the last day: a second ring)
        ctx.beginPath(); ctx.arc(x, y, 1.4, 0, 2 * Math.PI); ctx.fillStyle = c; ctx.fill();
        E.hits.live.push({ o: q, x, y, r });
      }
    }
  }
  // impact craters: a ring at the crater's real size (at least 5 px), with a dot in the middle; airbursts: a starburst
  function drawCraters(view, ctx, ppd) {
    const col = E.col;
    for (const o of E.data.craters) {
      const sel = E.sel && E.sel.kind === "crater" && E.sel.o === o, c = sel ? col.sel : col.crater;
      const r = o.kind === "airburst" ? 7 : Math.max(5, (o.d || 0) / 2 / 111.2 * ppd);
      for (const [x, y] of screenPts(view, o.ll, r + 4)) {
        if (o.kind === "airburst") {
          ctx.beginPath();
          for (let i = 0; i < 16; i++) { const rr = i % 2 ? 2.6 : 7.5, a = i * Math.PI / 8; ctx[i ? "lineTo" : "moveTo"](x + rr * Math.cos(a), y + rr * Math.sin(a)); }
          ctx.closePath(); ctx.fillStyle = c; ctx.fill(); ctx.lineWidth = 1; ctx.strokeStyle = col.panel; ctx.stroke();
        } else {
          ctx.beginPath(); ctx.arc(x, y, r, 0, 2 * Math.PI);
          ctx.globalAlpha = 0.18; ctx.fillStyle = c; ctx.fill(); ctx.globalAlpha = 1;
          ctx.lineWidth = r > 12 ? 2.4 : 2; ctx.strokeStyle = col.panel; ctx.stroke();
          ctx.lineWidth = r > 12 ? 1.6 : 1.4; ctx.strokeStyle = c; ctx.stroke();
          ctx.beginPath(); ctx.arc(x, y, 1.6, 0, 2 * Math.PI); ctx.fillStyle = c; ctx.fill();
        }
        E.hits.crater.push({ o, x, y, r });
      }
    }
  }
  // the wonders (stars) and the extremes (a round badge: an arrow up for the highest, down for the lowest and deepest,
  // a sun-like dot for the weather records, a ring for the rest)
  function drawPlaces(view, ctx, list, kind) {
    const col = E.col;
    for (const o of list) {
      const sel = E.sel && E.sel.o === o, c = sel ? col.sel : kind === "wonder" ? col.wonder : col.x[o.group];
      for (const [x, y] of screenPts(view, o.ll, 12)) {
        ctx.lineWidth = 1.2; ctx.strokeStyle = col.panel; ctx.fillStyle = c;
        if (kind === "wonder") {
          ctx.beginPath();
          for (let i = 0; i < 10; i++) { const r = i % 2 ? 3 : 7.2, a = -Math.PI / 2 + i * Math.PI / 5; ctx[i ? "lineTo" : "moveTo"](x + r * Math.cos(a), y + r * Math.sin(a)); }
          ctx.closePath(); ctx.fill(); ctx.stroke();
        } else {
          ctx.beginPath(); ctx.arc(x, y, 6.2, 0, 2 * Math.PI); ctx.fill(); ctx.stroke();
          ctx.strokeStyle = ctx.fillStyle = col.panel; ctx.lineWidth = 1.6; ctx.lineCap = "round"; ctx.lineJoin = "round"; ctx.beginPath();
          if (o.group === "high") { ctx.moveTo(x - 3, y + 1.5); ctx.lineTo(x, y - 2); ctx.lineTo(x + 3, y + 1.5); ctx.stroke(); }
          else if (o.group === "low" || o.group === "deep") { ctx.moveTo(x - 3, y - 1.5); ctx.lineTo(x, y + 2); ctx.lineTo(x + 3, y - 1.5); ctx.stroke(); }
          else if (o.group === "climate") { ctx.arc(x, y, 2, 0, 2 * Math.PI); ctx.fill(); }
          else { ctx.arc(x, y, 2.4, 0, 2 * Math.PI); ctx.stroke(); }
        }
        E.hits.place.push({ o, x, y, kind });
      }
    }
  }
  // the straits: a narrows, two shores bowing in towards each other ")(", in the seas' colour
  function drawStraits(view, ctx) {
    const col = E.col;
    for (const o of E.data.straits) {
      const c = E.sel && E.sel.o === o ? col.sel : col.sea;
      for (const [x, y] of screenPts(view, o.ll, 12)) {
        ctx.beginPath(); ctx.arc(x, y, 7.5, 0, 2 * Math.PI); ctx.fillStyle = col.panel; ctx.globalAlpha = 0.85; ctx.fill(); ctx.globalAlpha = 1;
        ctx.lineWidth = 2; ctx.lineCap = "round"; ctx.strokeStyle = c; ctx.beginPath();
        ctx.arc(x - 9, y, 7, -0.75, 0.75); ctx.moveTo(x + 9 + 7 * Math.cos(Math.PI - 0.75), y + 7 * Math.sin(Math.PI - 0.75)); ctx.arc(x + 9, y, 7, Math.PI - 0.75, Math.PI + 0.75);
        ctx.stroke();
        E.hits.place.push({ o, x, y, kind: "strait" });
      }
    }
  }
  // famous fossil sites: an ammonite (a coiled shell)
  function drawFossilSites(view, ctx) {
    const col = E.col;
    for (const o of E.data.fossils.sites) {
      const sel = E.sel && E.sel.o === o, c = sel ? col.sel : col.fossil;
      for (const [x, y] of screenPts(view, o.ll, 12)) {
        ctx.beginPath(); ctx.arc(x, y, 6.5, 0, 2 * Math.PI); ctx.fillStyle = c; ctx.fill(); ctx.lineWidth = 1.2; ctx.strokeStyle = col.panel; ctx.stroke();
        ctx.beginPath(); // (the coil: a spiral from the middle out)
        for (let i = 0; i <= 24; i++) { const a = i * 0.55, r = 0.4 + i * 0.2; ctx[i ? "lineTo" : "moveTo"](x + r * Math.cos(a), y + r * Math.sin(a)); }
        ctx.lineWidth = 1.2; ctx.strokeStyle = col.panel; ctx.stroke();
        E.hits.place.push({ o, x, y, kind: "site" });
      }
    }
  }
  function drawRangeLabels(view, ctx, ppd, fits) {
    E.data.ranges.features.forEach(f => {
      const p = f.properties, px = Math.sqrt(p.area) / 111 * ppd;
      if (px < 45) return;
      screenPts(view, p.label, 0).forEach(([x, y]) => label(ctx, p.name, x, y, fits, { size: px > 160 ? 12 : 10.5, italic: true, colour: E.col.fg, alpha: 0.85 }));
    });
  }
  function drawVolcanoes(view, ctx, ppd) {
    // world zoom: one per screen cell (the famous, then the recent, first); zoomed in: all of them
    const cell = ppd < 2 ? 16 : ppd < 6 ? 11 : ppd < 16 ? 7 : 0, used = new Set(), col = E.col;
    ctx.lineWidth = 1; ctx.strokeStyle = col.panel; ctx.fillStyle = col.volc;
    for (const v of E.data.volcanoes) {
      for (const [x, y] of screenPts(view, v.ll, 10)) {
        if (cell) { const k = Math.floor(x / cell) + "," + Math.floor(y / cell); if (used.has(k)) continue; used.add(k); }
        const s = v.pri === 0 ? 6 : 4.6, sel = E.sel && E.sel.kind === "volcano" && E.sel.o === v;
        ctx.beginPath(); ctx.moveTo(x, y - s); ctx.lineTo(x + s * 0.95, y + s * 0.7); ctx.lineTo(x - s * 0.95, y + s * 0.7); ctx.closePath();
        ctx.fillStyle = sel ? col.sel : col.volc; ctx.fill(); ctx.stroke();
        E.hits.volc.push({ v, x, y });
      }
    }
  }
  function drawHotspots(view, ctx, ppd) {
    const col = E.col;
    E.data.hotspots.forEach(h => {
      if (h.chain && ppd > 4) h.chain.slice(1).forEach(c => screenPts(view, [c[0], c[1]]).forEach(([x, y]) => {
        ctx.beginPath(); ctx.arc(x, y, 2.2, 0, 2 * Math.PI); ctx.fillStyle = col.hot; ctx.globalAlpha = 0.8; ctx.fill(); ctx.globalAlpha = 1;
        if (ppd > 12) { ctx.font = "600 9px Barlow, system-ui, sans-serif"; ctx.fillStyle = col.hot; ctx.textAlign = "left"; ctx.textBaseline = "middle"; ctx.fillText(c[2] + " Ma", x + 4, y); }
      }));
      screenPts(view, h.ll, 12).forEach(([x, y]) => {
        const sel = E.sel && E.sel.kind === "hotspot" && E.sel.o === h;
        ctx.beginPath(); ctx.arc(x, y, 9, 0, 2 * Math.PI); ctx.strokeStyle = sel ? col.sel : col.hot; ctx.lineWidth = sel ? 3 : 1.6; ctx.globalAlpha = 0.7; ctx.stroke(); ctx.globalAlpha = 1;
        ctx.beginPath(); ctx.arc(x, y, 4.5, 0, 2 * Math.PI); ctx.fillStyle = sel ? col.sel : col.hot; ctx.fill();
        ctx.lineWidth = 1; ctx.strokeStyle = col.panel; ctx.stroke();
        E.hits.hot.push({ o: h, x, y });
      });
    });
  }
  // a label with a halo; skipped where it would overlap one already drawn
  function label(ctx, text, x, y, fits, o = {}) {
    const size = o.size || 11;
    ctx.font = `${o.italic ? "italic " : ""}${o.weight || 600} ${size}px Barlow, system-ui, sans-serif`;
    if ("letterSpacing" in ctx) ctx.letterSpacing = o.spacing || "0px";
    const w = ctx.measureText(text).width, x0 = o.align === "left" ? x : x - w / 2;
    if (!fits(x0 - 2, y - size * 0.6, x0 + w + 2, y + size * 0.6)) { if ("letterSpacing" in ctx) ctx.letterSpacing = "0px"; return false; }
    ctx.textAlign = o.align || "center"; ctx.textBaseline = "middle";
    ctx.lineWidth = 2.5; ctx.strokeStyle = E.col.halo; ctx.globalAlpha = o.alpha || 1; ctx.strokeText(text, x, y);
    ctx.fillStyle = o.colour || E.col.fg; ctx.fillText(text, x, y); ctx.globalAlpha = 1;
    if ("letterSpacing" in ctx) ctx.letterSpacing = "0px";
    return true;
  }
  function drawPlateLabels(view, ctx, ppd, fits) {
    E.data.plates.features.slice().sort((a, b) => b.properties.area - a.properties.area).forEach(f => {
      const p = f.properties, px = Math.sqrt(p.area) / 111 * ppd; // the plate's size on screen
      if (px < 80) return;
      screenPts(view, p.label, 0).forEach(([x, y]) => label(ctx, plateName(p.code).toUpperCase(), x, y, fits, { size: px > 300 ? 13 : 11, spacing: "1.5px", alpha: 0.75 }));
    });
  }
  function drawSeaLabels(view, ctx, ppd, fits, oceans) {
    const maxRank = ppd < 4 ? 2 : ppd < 8 ? 3 : ppd < 16 ? 5 : 10;
    E.data.seas.features.forEach(f => {
      const p = f.properties;
      if ((p.kind === "Ocean") !== oceans || p.rank > maxRank || (!oceans && p.kind !== "Sea" && ppd < 8)) return;
      screenPts(view, p.label, 0).forEach(([x, y]) => label(ctx, oceans ? p.name.toUpperCase() : p.name, x, y, fits,
        { italic: true, size: oceans ? 13 : 11, spacing: oceans ? "2px" : "0px", colour: E.col.sea }));
    });
  }
  // a name along its line: at the middle of its longest stretch on screen, turned to follow it (kept upright)
  function drawLineLabels(view, ctx, fits, feats, colourOf) {
    feats.forEach(f => {
      let best = null, bl = 0;
      screenLines(view, f).forEach(l => {
        const on = l.filter(p => p[0] > 0 && p[0] < view.w && p[1] > 0 && p[1] < view.h);
        if (on.length < 2) return;
        let L = 0; for (let i = 1; i < on.length; i++) L += Math.hypot(on[i][0] - on[i - 1][0], on[i][1] - on[i - 1][1]);
        if (L > bl) { bl = L; best = on; }
      });
      if (!best) return;
      const name = f.properties.name;
      ctx.font = "italic 600 10.5px Barlow, system-ui, sans-serif";
      const w = ctx.measureText(name).width;
      if (bl < w + 24) return;
      // the point half way along, and the direction over the text's length there
      let half = bl / 2, i = 1;
      for (; i < best.length; i++) { const d = Math.hypot(best[i][0] - best[i - 1][0], best[i][1] - best[i - 1][1]); if (half <= d) break; half -= d; }
      const a = best[Math.max(0, i - 1)], b = best[Math.min(best.length - 1, i)];
      const seg = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, u = half / seg;
      const x = a[0] + (b[0] - a[0]) * u, y = a[1] + (b[1] - a[1]) * u;
      const back = pointAt(best, bl / 2 - w / 2), fwd = pointAt(best, bl / 2 + w / 2);
      let ang = Math.atan2(fwd[1] - back[1], fwd[0] - back[0]);
      if (ang > Math.PI / 2) ang -= Math.PI; if (ang < -Math.PI / 2) ang += Math.PI;
      const r = Math.max(w / 2, 8) * Math.abs(Math.cos(ang)) + 6 * Math.abs(Math.sin(ang)), h = Math.max(w / 2, 8) * Math.abs(Math.sin(ang)) + 6;
      if (!fits(x - r, y - h, x + r, y + h)) return;
      ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.translate(0, -7);
      ctx.textAlign = "center"; ctx.textBaseline = "middle";
      ctx.lineWidth = 3; ctx.strokeStyle = E.col.halo; ctx.strokeText(name, 0, 0);
      ctx.fillStyle = colourOf ? colourOf(f) : E.col.fg; ctx.fillText(name, 0, 0);
      ctx.restore();
    });
  }
  function pointAt(l, d) {
    for (let i = 1; i < l.length; i++) {
      const s = Math.hypot(l[i][0] - l[i - 1][0], l[i][1] - l[i - 1][1]);
      if (d <= s) { const u = s ? d / s : 0; return [l[i - 1][0] + (l[i][0] - l[i - 1][0]) * u, l[i - 1][1] + (l[i][1] - l[i - 1][1]) * u]; }
      d -= s;
    }
    return l[l.length - 1];
  }

  // ----- taps: points first, then the named lines, the Ring of Fire, any boundary, then seas (over water) and plates
  function hitTest(view, x, y) {
    const D = E.data, on = id => E.on.has(id) && D[id];
    let best = null, bd = 14;
    if (on("hotspots")) E.hits.hot.forEach(h => { const d = Math.hypot(h.x - x, h.y - y); if (d < bd) { bd = d; best = { kind: "hotspot", o: h.o, id: h.o.id }; } });
    if (!best && on("craters")) { // (a small crater, or the airburst, under the tap; else inside a big ring)
      let cd = 13; E.hits.crater.forEach(h => { const d = Math.hypot(h.x - x, h.y - y); if (d < cd) { cd = d; best = { kind: "crater", o: h.o, id: h.o.name }; } });
      if (!best) { const inR = E.hits.crater.filter(h => Math.hypot(h.x - x, h.y - y) < h.r).sort((a, b) => a.r - b.r)[0]; if (inR) best = { kind: "crater", o: inR.o, id: inR.o.name }; }
    }
    if (!best && (on("places") || on("fossils") || on("straits"))) {
      let pd = 13; E.hits.place.forEach(h => { const d = Math.hypot(h.x - x, h.y - y); if (d < pd) { pd = d; best = { kind: h.kind, o: h.o, id: h.o.name }; } });
    }
    if (!best && (on("quakes") || on("live"))) { // (the nearest, or the one the tap is inside: the biggest circles reach furthest)
      let qd = Infinity;
      [["quake", E.hits.quake], ["live", E.hits.live]].forEach(([kind, hs]) => hs.forEach(h => {
        const d = Math.hypot(h.x - x, h.y - y);
        if (d < Math.max(11, h.r + 3) && d - h.r * 0.3 < qd) { qd = d - h.r * 0.3; best = { kind, o: h.o, id: kind === "live" ? h.o.id : h.o.date + h.o.mag }; }
      }));
    }
    if (!best && on("volcanoes")) { bd = 12; E.hits.volc.forEach(h => { const d = Math.hypot(h.x - x, h.y - y); if (d < bd) { bd = d; best = { kind: "volcano", o: h.v, id: h.v.num }; } }); }
    if (best) return best;
    if (on("features")) { const f = nearestLine(view, D.features.features, x, y, 10); if (f) return { kind: "feature", o: f, id: f.properties.id }; }
    if (on("currents") || on("winds")) { // (where they are now: the month gliding on)
      const F = flowsAt(E.monthF), near = (list, reach) => nearestLine(view, list.filter(o => o.p > 0.5).map(o => o.f), x, y, reach);
      const c = on("currents") && near(F.currents, 10); if (c) return { kind: "current", o: c, id: c.properties.id };
      const w = on("winds") && near(F.winds, 9); if (w) return { kind: "wind", o: w, id: w.properties.id };
    }
    if (on("rivers")) { // (only the rivers drawn at this zoom)
      const ppd = view.pxPerDeg(), R = D.rivers.byRank, vis = R[0].concat(ppd > 1.6 ? R[1] : [], ppd > 4 ? R[2] : []);
      const r = nearestLine(view, vis, x, y, 8); if (r) return { kind: "river", o: r, id: r.properties.name || D.rivers.features.indexOf(r) };
      const hy = ppd > RIVER_DETAIL && D.hydro ? D.hydro.features.concat(...(ppd > RIVER_FINE ? hydroTilesOnScreen(view).map(k => (E.data["hydro:" + k] || { features: [] }).features) : [])) : [];
      const rd = hy.length && nearestLine(view, hy, x, y, 7);
      if (rd) return { kind: "hydro", o: rd, id: "h" + rd.properties.f + "_" + rd.properties.a };
    }
    if (on("storms")) {
      const S = D.storms, vis = S.famous.flat().concat(S.byMonth[E.month].flat());
      const st = nearestLine(view, vis, x, y, 8); if (st) return { kind: "storm", o: st, id: st.properties.s.n + st.properties.s.y + st.properties.s.d };
    }
    if (on("ring") && nearestLine(view, [D.ring], x, y, ringWidth(view.pxPerDeg()) / 2 + 2)) return { kind: "ring", o: D.ring, id: "ring" };
    if (on("basins")) {
      const ll = view.lonLatAt(x, y);
      const b = ll && (D.basins.big.find(f => d3.geoContains(f, ll)) || D.basins.rest.find(f => d3.geoContains(f, ll)));
      if (b) return { kind: "basin", o: b, id: b.properties.name || b.properties.ocean + (b.properties.rest ? "-rest" : b.properties.area) };
    }
    if (on("boundaries")) { const b = nearestLine(view, D.boundaries.features, x, y, 8); if (b) return { kind: "boundary", o: b, id: D.boundaries.features.indexOf(b) }; }
    const ll = view.lonLatAt(x, y);
    if (!ll) return null;
    if (on("fossils")) {
      const fs = D.fossils.features.filter(f => d3.geoContains(f, ll));
      if (fs.length) { const f = (E.sel && E.sel.kind === "fossil" && fs.includes(E.sel.o) && fs.length > 1) ? fs[(fs.indexOf(E.sel.o) + 1) % fs.length] : fs[0];
        return { kind: "fossil", o: f, id: f.properties.id, also: fs.filter(x => x !== f) }; } // (tapping again shows the next fossil found there)
    }
    if (on("ranges")) { const r = D.ranges.small.find(f => d3.geoContains(f, ll)); if (r) return { kind: "range", o: r, id: r.properties.name }; }
    if (on("climate") && view.landAt(x, y)) {
      const c = rasterCode(D.climate, ll); if (c && CLIMATES[c]) return { kind: "climate", o: { code: c }, ll, id: ll.map(v => v.toFixed(1)).join(",") };
    }
    if (on("climate") && !view.landAt(x, y) && Math.abs(ll[1]) >= 60) return { kind: "polar", o: { north: ll[1] > 0 }, ll, id: ll[1] > 0 ? "arctic" : "antarctic" };
    if (on("seafloor") && !view.landAt(x, y)) { // (no age: a continental shelf, or a sea the grid doesn't date; says so)
      const a = ageAt(ll); return { kind: "seafloor", o: a || { age: null }, ll, id: ll.map(v => v.toFixed(1)).join(",") };
    }
    if (on("iceage")) {
      const s = D.iceage.features.find(f => d3.geoContains(f, ll)); if (s) return { kind: "icesheet", o: s, id: s.properties.id };
    }
    if (on("glaciers")) {
      const g = D.glaciers.features.find(f => d3.geoContains(f, ll)); if (g) return { kind: "glacier", o: g, id: g.properties.kind };
      const yr = iceYearNow(), d = yr && iceYearData(yr), H = ll[1] > 0 ? "N" : "S", f = d && d[H][E.month - 1];
      if (f && !view.landAt(x, y) && d3.geoContains(f, ll)) return { kind: "seaice", o: { H, y: yr, m: E.month }, ll, id: H + yr + E.month };
    }
    if (on("sealevel")) { // (anywhere: what this level means, and this place's height)
      const v = rasterCode(D.sealevel, ll); return { kind: "sealevel", o: { h: levelHeight(v) }, ll, id: "level" };
    }
    if (on("seas") && !view.landAt(x, y)) {
      const s = D.seas.features.filter(f => d3.geoContains(f, ll)).sort((a, b) => a.properties.area - b.properties.area)[0];
      if (s) return { kind: "sea", o: s, id: s.properties.name };
    }
    if (on("plates")) { const p = D.plates.features.find(f => d3.geoContains(f, ll)); if (p) return { kind: "plate", o: p, id: p.properties.code }; }
    return null;
  }
  function tap(view, x, y) {
    const h = hitTest(view, x, y);
    E.sel = h;
    if (h) showCard(h); else if (E.hooks.hideCard) E.hooks.hideCard();
    view.requestDraw();
    return h;
  }

  // ----- cards -----
  const num = n => Math.round(n).toLocaleString("en-GB");
  const km2 = a => (a >= 1e6 ? `about ${(a / 1e6).toFixed(a >= 1e7 ? 0 : 1)} million km²` : `about ${num(Math.round(a / 1000) * 1000)} km²`);
  const speed = mm => (mm >= 10 ? `about ${(mm / 10).toFixed(mm >= 100 ? 0 : 1)} cm a year` : `about ${mm.toFixed(0)} mm a year`);
  const depthTxt = m => (m < 0 ? `about ${num(-m)} m below sea level` : `about ${num(m)} m above sea level`);
  const TYPE_TXT = { divergent: "Divergent: the plates move apart", convergent: "Convergent: the plates move together", transform: "Transform: the plates slide past each other" };
  const TYPE_NOTE = {
    divergent: "New crust forms here as the plates pull apart and magma rises to fill the gap.",
    convergent: "One plate sinks under the other (subduction), or two continents crumple into mountains.",
    transform: "The plates grind sideways past each other, building up strain that is released in earthquakes.",
  };
  const dateTxt = s => { const [y, m, d] = s.split("-").map(Number); return `${d} ${MONTHS[m - 1]} ${y}`; };
  const energy = mag => { const e = Math.pow(31.6, mag - 7); return e >= 100 ? Math.round(e / 10) * 10 : Math.round(e); };
  const depthRow = d => `${num(d)} km (${depthBand(d)})`;
  const escAttr = s => String(s).replace(/&/g, "&amp;").replace(/"/g, "&quot;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  const CLS_TXT = { SUB: "subduction zone", OCB: "ocean plates colliding", CCB: "continental collision", CRB: "continental rift", OSR: "spreading ridge",
    OTF: "transform fault", CTF: "transform fault" };
  const whereRow = (b, plate) => (b ? `On the ${plateName(b[0])}–${plateName(b[1])} boundary (${CLS_TXT[b[2]] || "plate boundary"})`
    : plate ? `Inside the ${plateName(plate)} plate, far from a boundary` : "");
  const QUAKE_NOTE = {
    SUB: "A subduction quake: one plate sinking under another sticks, then slips suddenly. These make the biggest earthquakes, and most tsunamis.",
    OCB: "Where two ocean plates press together, one sinking under the other.",
    CCB: "Where continents collide: the crust breaks along faults as the mountains are pushed up.",
    CRB: "Where a continent is being stretched and pulled apart.",
    OSR: "On a spreading ridge, where new ocean floor forms: quakes here are usually small and shallow.",
    OTF: "Where plates slide past each other along a transform fault.",
    CTF: "Where plates grind sideways past each other on land, like the San Andreas Fault: strain builds up for years, then releases at once.",
    inside: "Far from a plate boundary: old faults inside a plate can still slip under the strain from its edges.",
  };
  const RANGE_TXT = { collision: "Formed by continents colliding", subduction: "Formed over a subduction zone", rift: "Formed by the crust splitting apart",
    volcanic: "Built by volcanoes and lava", ancient: "Ancient, worn-down mountains" };
  const periodOf = a => (a < 2.6 ? "the Quaternary (the ice ages)" : a < 23 ? "the Neogene" : a < 66 ? "the Paleogene, after the dinosaurs died out"
    : a < 145 ? "the Cretaceous, the last age of the dinosaurs" : a < 201 ? "the Jurassic" : a < 252 ? "the Triassic" : a < 299 ? "the Permian"
    : a < 359 ? "the Carboniferous" : a < 419 ? "the Devonian" : a < 444 ? "the Silurian" : a < 485 ? "the Ordovician" : a < 539 ? "the Cambrian"
    : a < 1000 ? "the Neoproterozoic, before animals with shells" : a < 1600 ? "the Mesoproterozoic" : a < 2500 ? "the Paleoproterozoic" : "the Archean, the Earth's early days");
  const ageTxt = y => (y >= 1e9 ? `about ${(y / 1e9).toFixed(y >= 1e10 ? 0 : 2).replace(/0$/, "")} billion years` : y >= 1e6 ? `about ${num(y / 1e6 >= 10 ? Math.round(y / 1e6) : Math.round(y / 1e5) / 10)} million years`
    : `about ${num(y)} years`);
  const yearTxt = y => (y == null ? "Unknown" : y < 0 ? `${num(-y)} BCE` : String(y));
  function showCard(h) {
    const card = E.hooks.card; if (!card) return;
    const p = h.o.properties || {};
    if (h.kind === "plate") {
      const lens = plateBoundaryLengths(p.code);
      card({ name: p.name, sub: p.kind + (p.alias ? ` · also called the ${p.alias}` : ""),
        rows: [["Area", km2(p.area)], ["Moves", p.motion], ["Neighbours", p.neighbours.slice(0, 7).map(plateName).join(", ") + (p.neighbours.length > 7 ? "…" : "")]],
        note: p.note,
        more: lens ? [["Spreading ridges", lens.divergent], ["Subduction and collision", lens.convergent], ["Transform faults", lens.transform]] : [],
        credit: "Plate model: Bird (2003), PB2002." });
    } else if (h.kind === "boundary") {
      card({ name: `${plateName(p.plates[0])}–${plateName(p.plates[1])} boundary`, sub: (E.data.boundaries.classes || {})[p.cls] || "Plate boundary",
        rows: [["Type", TYPE_TXT[p.type]], ["Speed", speed(p.rate)], ["This stretch", `about ${num(p.len)} km`], [p.depth < 0 ? "Depth" : "Height", depthTxt(p.depth) + " on average"],
          ["Ocean floor age", p.age ? `about ${p.age} million years` : ""]],
        note: TYPE_NOTE[p.type], credit: "Measured from PB2002 (Bird 2003)." });
    } else if (h.kind === "feature") {
      card({ name: p.name, sub: p.kind,
        rows: [["Plates", p.plates.slice(0, 4).map(plateName).join(", ")], ["Length", `about ${num(Math.round(p.len / 100) * 100)} km`], ["Speed", speed(p.rate)],
          ["Deepest", p.depthMax ? `about ${num(p.depthMax)} m` : ""], ...p.facts],
        note: p.note,
        more: [[p.depth < 0 ? "Average depth" : "Average height", depthTxt(p.depth)], ["Fastest", speed(p.rateMax)], ["Ocean floor age", p.age ? `about ${p.age} million years on average` : ""]],
        credit: "Lengths, speeds and depths measured from PB2002 (Bird 2003)." });
    } else if (h.kind === "ring") {
      card({ name: p.name, sub: p.kind, rows: [...p.facts, ["Subduction zones in it", `about ${num(Math.round(p.len / 100) * 100)} km (PB2002)`]], note: p.note });
    } else if (h.kind === "quake") {
      const q = h.o, b = q.boundary;
      card({ name: q.name || `Magnitude ${q.mag.toFixed(1)} earthquake`, sub: [dateTxt(q.date), q.name ? "" : q.place].filter(Boolean).join(" · "),
        rows: [["Magnitude", q.mag.toFixed(1)], ["Depth", depthRow(q.depth)], ["Where", whereRow(b, q.plate)],
          ["Near", q.name && !/earthquake/i.test(q.place) ? q.place : ""], ["Energy", q.mag >= 7.3 ? `about ${num(energy(q.mag))} times an M7.0 quake` : ""]],
        note: q.note || QUAKE_NOTE[b ? b[2] : "inside"], credit: "Earthquakes: US Geological Survey (ComCat catalogue)." });
    } else if (h.kind === "live") {
      const q = h.o, L = GG.QuakesLive, url = /^https:\/\//.test(q.url || "") ? q.url : "";
      const plate = E.data.plates && E.data.plates.features.find(f => d3.geoContains(f, [q.lon, q.lat]));
      card({ name: `Magnitude ${q.mag.toFixed(1)} earthquake`, sub: q.place,
        rows: [["When", `${L.ago(q.time)} (${new Date(q.time).toLocaleString("en-GB", { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" })})`],
          ["Depth", depthRow(q.depth)], ["Plate", plate ? plate.properties.name : ""], ["Felt by", q.felt ? `${num(q.felt)} people who reported it to USGS` : ""],
          ["Tsunami", q.tsunami ? "The tsunami flag is set (a warning centre may have issued an alert)" : ""]],
        note: "From the US Geological Survey's live feed, updated every few minutes." + (E.liveAt ? ` This list is from ${L.ago(E.liveAt)}.` : ""),
        diagram: url ? `<p class="hint2"><a href="${escAttr(url)}" target="_blank" rel="noopener">This earthquake on the USGS website</a></p>` : "",
        credit: "Live earthquakes: US Geological Survey real-time feed." });
    } else if (h.kind === "icesheet") {
      card({ name: p.name, sub: `Ice age, about 20,000 years ago · ${p.where}`, rows: [["Thickness", p.thick], ["Since", p.gone]], note: p.note,
        credit: p.id === "greenland" || p.id === "antarctica" || p.id === "iceland" ? "Today's outline grown out to the shelf edge: a rough picture." : "Drawn by hand from the standard maps of the last ice age: general shapes, not measured." });
    } else if (h.kind === "glacier") {
      const shelf = p.kind === "shelf";
      card({ name: shelf ? "Ice shelf" : "Glacier or ice sheet", sub: shelf ? "Floating ice, fed by Antarctica's glaciers" : "Ice on land, today",
        note: shelf ? "An ice shelf is the floating edge of an ice sheet, hundreds of metres thick, where glaciers flow out over the sea. When parts break off they become icebergs; the shelves hold back the ice behind them."
          : "About a tenth of the land is under ice today, most of it in Antarctica (about 90% of all the ice) and Greenland. It holds about two-thirds of the world's fresh water; if it all melted the sea would rise by about 70 m.",
        credit: "Glaciers and ice shelves: Natural Earth (public domain)." });
    } else if (h.kind === "seaice") {
      const { H, y, m } = h.o, a = iceArea(H, y, m), ix = E.seaice.index, a0 = iceArea(H, 1979, m), N = H === "N";
      const row = ix[H].map(r => r[m - 1]).filter(v => v != null), lo = Math.min(...row), hi = Math.max(...row);
      const yLo = ix.years[0] + ix[H].findIndex(r => r[m - 1] === lo), yHi = ix.years[0] + ix[H].findIndex(r => r[m - 1] === hi);
      card({ name: N ? "Arctic sea ice" : "Antarctic sea ice", sub: `${MONTHS[m - 1]} ${y} · frozen sea, a few metres thick at most`,
        rows: [["Covering", a == null ? "no data" : `about ${a.toFixed(1)} million km²`], ["In 1979", a0 == null ? "no data" : `about ${a0.toFixed(1)} million km² in ${MONTHS[m - 1]}`],
          ["Least", `${lo.toFixed(1)} million km² (${MONTHS[m - 1]} ${yLo})`], ["Most", `${hi.toFixed(1)} million km² (${MONTHS[m - 1]} ${yHi})`]],
        note: N ? "The Arctic Ocean freezes over every winter and partly melts every summer: the ice is at its most in March and its least in September. Since satellites began measuring in 1978 the September ice has shrunk by about 40%, one of the clearest signs of the warming climate. Unlike the ice on land, sea ice melting doesn't raise the sea level: it's already floating."
          : "The sea round Antarctica freezes every winter, growing to about 18 million km² by September, and melts back to about 3 million by February. Unlike the Arctic, it grew slightly from 1979 until about 2015, then fell sharply, with record lows since 2016. Melting sea ice doesn't raise the sea level: it's already floating.",
        credit: "Sea ice: NSIDC Sea Ice Index, version 4 (Fetterer et al., doi:10.7265/N5K072F8), where the ice covers at least 15% of the sea." });
    } else if (h.kind === "sealevel") {
      const L = E.level, [, title, text] = levelText(L), hh = h.o.h, sgn = n => (n > 0 ? "+" : n < 0 ? "−" : "") + num(Math.abs(n));
      const here = hh >= 0 ? (hh < L ? `about ${num(hh)} m above today's sea: flooded at this level, about ${num(L - hh)} m deep` : `about ${num(hh)} m above today's sea: still dry`)
        : (hh >= L ? `about ${num(-hh)} m under today's sea: dry land at this level` : `about ${num(-hh)} m under today's sea: at this level about ${num(L - hh)} m deep`);
      card({ name: `Sea level ${sgn(L)} m`, sub: title, rows: [["This spot", here]], note: text,
        credit: "Heights and depths: NOAA ETOPO 2022 (public domain), at about 10 km detail; coasts are rough at this scale." });
    } else if (h.kind === "depth") {
      const dm = h.o.depth, sea = E.data.seas && E.data.seas.features.filter(f => d3.geoContains(f, h.ll)).sort((a, b) => a.properties.area - b.properties.area)[0];
      card({ name: dm < 50 ? "Shallow sea floor" : `Sea floor about ${num(dm)} m down`, sub: sea ? sea.properties.name : "The drained ocean",
        rows: [["Depth", dm < 50 ? "under 50 m" : `about ${num(dm)} m`], ["That's", dm >= 8849 ? "deeper than Everest is high" : dm >= 3700 ? "deeper than the Titanic lies (3,800 m)" : dm >= 1000 ? "below where sunlight reaches" : dm >= 200 ? "beyond the continental shelf" : "on the continental shelf"]],
        note: "Drained of its water, the ocean floor shows its mountains, plains and trenches: long ridges where plates part, deep trenches where they sink, and flat abyssal plains of mud between. The deepest point, the Challenger Deep, is about 10,935 m down.",
        credit: "Ocean floor: NOAA ETOPO 2022 (public domain)." });
    } else if (h.kind === "storm") {
      const st = h.o.properties.s, S = E.data.storms, kind = S.kinds[st.b] || "Storm", cat = stormCat(st.w);
      card({ name: st.n || `An unnamed ${kind.toLowerCase()}`, sub: [kind, S.basins[st.b], st.y].filter(Boolean).join(" · "),
        rows: [["Strongest winds", st.w ? `about ${num(Math.round(st.w * 1.852 / 5) * 5)} km/h (${cat ? "category " + cat : "a tropical storm"})` : "not recorded"],
          ["Lowest pressure", st.p ? `${num(st.p)} hPa` : ""], ["First seen", st.d]].filter(r => r[1]),
        note: st.f || `One of the ${num(S.storms.length)} storms on this layer: every tropical storm since 1980 that reached category 3 (178 km/h), shown in the month of its peak. Colours: the Saffir-Simpson category along the track.`,
        credit: S.credit + (st.f ? " Facts rounded, from general reference sources." : "") });
    } else if (h.kind === "hydro") {
      const q = h.o.properties;
      card({ name: "A river", sub: "River · HydroSHEDS network",
        rows: [["Mean flow", `about ${num(q.f)} m³ a second`], ["Land it drains", `about ${num(q.a)} km²`]],
        note: "One of the rivers of HydroSHEDS' network, drawn as wide as its flow. The named rivers are Natural Earth's; this map's finer rivers have no names.",
        credit: HYDRO_CREDIT, terms: true });
    } else if (h.kind === "basin") {
      const b = h.o.properties;
      card({ name: b.rest ? `Land draining to ${BASIN_NAMES[b.ocean].replace(/^the /, "the ")}` : b.name || "A river basin",
        sub: b.rest ? "Drainage basins · the smaller ones" : `Drainage basin · ${b.ocean === "inland" ? "inland" : "drains to " + BASIN_NAMES[b.ocean]}`,
        rows: b.rest ? [] : [["Area", km2(b.area)], ["Its river", b.river], ["Its water reaches", BASIN_NAMES[b.ocean]]].filter(r => r[1]),
        note: b.rest ? "All the smaller basins whose rivers reach this ocean (or, inland, no sea at all), coloured together. The great basins are outlined."
          : b.ocean === "inland" ? "No river leaves this basin for the sea: its water ends in a lake or salt flat, or dries up (an endorheic basin)." : "All the rain that falls on this land and isn't lost to the air or the ground ends up in one river, and through it in the sea.",
        credit: HYDRO_CREDIT, terms: true });
    } else if (h.kind === "river") {
      const big = p.length != null;
      card({ name: p.name || "River", sub: big ? `River · flows into ${p.mouth}` : "River",
        rows: big ? [["Length", `about ${num(p.length)} km`], ["Flow at its mouth", `about ${num(p.flow)} m³ a second`], ["Drains", km2(p.basin)], ["Countries", p.countries]] : [],
        note: big ? (p.fact || "") : "One of the rivers on Natural Earth's world map; the great rivers have their facts.",
        credit: "Rivers: Natural Earth (public domain)." + (big ? " Figures rounded, from general reference sources." : "") });
    } else if (h.kind === "climate") {
      const [code, name, means, places, colour] = CLIMATES[h.o.code], grp = CLIMATE_GROUPS[code[0]];
      const fam = CLIMATES.filter(c => c && c[0][0] === code[0]);
      const sw = `<div class="climsw">${fam.map(c => `<span title="${c[0]}" style="background:${c[4]}"${c[0] === code ? ' class="on"' : ""}>${c[0]}</span>`).join("")}</div>`;
      card({ name, sub: `${grp[0]} climate · Köppen ${code}`, rows: [["Means", means], ["Typical places", places]],
        note: `${grp[0]}: ${grp[1]} The Köppen system sorts the world's climates by their temperatures and rainfall through the year; this map is for 1991-2020.`,
        diagram: sw, credit: "Climate zones: Beck et al. (2023), Köppen-Geiger maps, 1991-2020 (CC BY 4.0)." });
    } else if (h.kind === "polar") {
      const n = h.o.north;
      card({ name: n ? "The Arctic" : "The Antarctic", sub: "Polar climate · Köppen E",
        rows: n ? [["Where", "Around the North Pole: the Arctic Ocean, frozen over most of the year, and the lands round it north of the Arctic Circle (66.56° N)"],
          ["Coldest", "About −40 °C in winter over the ice; the North Pole is warmer than the South Pole, because it's sea, not high ice"],
          ["Sun", "North of the Arctic Circle the sun doesn't set on midsummer's day and doesn't rise on midwinter's day"]]
          : [["Where", "Around the South Pole: Antarctica, a continent under ice up to 4.8 km thick, and the Southern Ocean round it, south of the Antarctic Circle (66.56° S)"],
          ["Coldest", "The coldest place on Earth: −89.2 °C was measured at Vostok Station in 1983"],
          ["Sun", "South of the Antarctic Circle the sun doesn't set on midsummer's day (in December) and doesn't rise on midwinter's day"]],
        note: `The polar climates (Köppen E) are where even the warmest month averages under 10 °C: tundra where it's above 0 °C, ice cap where it's frozen all year. The climate zones here are drawn on land only; ${n ? "the Arctic Ocean is frozen sea ice for most of the year (turn on Glaciers & ice to see it)" : "the sea round Antarctica freezes into sea ice every winter (turn on Glaciers & ice to see it)"}.`,
        credit: "Climate zones: Beck et al. (2023), Köppen-Geiger maps, 1991-2020 (CC BY 4.0)." });
    } else if (h.kind === "seafloor") {
      const a = h.o.age, ocean = h.o.ocean, credit = "Seafloor age: Seton et al. (2020), EarthByte (CC BY 4.0). Continental crust: after Hasterok et al. (2022), global_tectonics (GPL-3.0).";
      if (a == null) {
        card({ name: "Continental shelf", sub: "Age not known here",
          note: "The edge of a continent under shallow sea, made of the continent's own crust, not ocean floor made at a ridge. The map of the continents' provinces doesn't date the crust here. (A few deep basins are this colour too: their floor hasn't been dated well enough.)", credit });
        return;
      }
      // the scale: ocean floor (0-180 million years) on the left two-thirds, the continents' older crust (to 3 billion) after it
      const X = v => (v <= AGE_MAX ? ageT(v) * 190 : 190 + ancientT(v) * 90) + 10, pos = X(Math.max(0, a));
      const stops = [0, 15, 60, 120, 180, 400, 1000, 3000].map(v => `<stop offset="${((X(v) - 10) / 280).toFixed(3)}" stop-color="${ageColour(v)}"/>`).join("");
      const bar = `<svg class="agebar" viewBox="0 0 300 36" role="img" aria-label="Age scale"><defs><linearGradient id="ageg">${stops}</linearGradient></defs>`
        + `<rect x="10" y="9" width="280" height="12" rx="3" fill="url(#ageg)"/><path d="M${pos.toFixed(1)} 8 l-5 -6 h10 z" fill="currentColor"/>`
        + `<line x1="${X(AGE_MAX)}" y1="7" x2="${X(AGE_MAX)}" y2="23" stroke="currentColor" stroke-width="1" opacity=".5"/>`
        + [[0, "0", "start"], [60, "60", "middle"], [180, "180", "middle"], [3000, "3,000", "end"]].map(([v, s, an]) => `<text x="${X(v).toFixed(0)}" y="33" font-size="10" fill="currentColor" text-anchor="${an}">${s}</text>`).join("")
        + `</svg><p class="hint2 agehint">Million years. Left of the line: ocean floor, red (new) to blue (old). Right: the continents' older crust, darker blues.</p>`;
      if (ocean) {
        card({ name: a < 1 ? "Brand-new ocean floor" : `Ocean floor about ${num(a)}${a >= 200 ? "+" : ""} million years old`, sub: "Seafloor age",
          rows: [["Age", a < 1 ? "under a million years" : `about ${num(a)}${a >= 200 ? " or more" : ""} million years`], ["Formed in", periodOf(a)]],
          note: "Ocean floor is made at the spreading ridges and moves away on both sides like a conveyor belt, so it gets older the further it is from a ridge, until it sinks back into the mantle at a trench. Almost none is older than about 180 million years: the continents are up to 4 billion years old.",
          diagram: bar, credit });
      } else {
        const o = h.o.orogen;
        card({ name: `Continental shelf: crust about ${a >= 1000 ? (a / 1000).toLocaleString("en-GB", { maximumFractionDigits: 2 }) + " billion" : num(a) + " million"} years old`, sub: "Continental crust under shallow sea",
          rows: [["Shaped by", o[2]], ["About", o[3]], ["Formed in", periodOf(a)]],
          note: "A continental shelf is the edge of a continent under shallow sea. This is the age of the continent's crust beneath it, when it was last folded and heated by mountain-building; the mud and sand on top are much younger.",
          diagram: bar, credit });
      }
    } else if (h.kind === "crater") {
      const o = h.o, air = o.kind === "airburst";
      card({ name: o.name, sub: (air ? "Airburst" : "Impact crater") + " · " + o.country,
        rows: air ? [["When", String(o.age)]] : [["Size", `about ${o.d >= 10 ? num(o.d) : o.d >= 1 ? o.d.toFixed(1) : num(o.d * 1000) + " m"}${o.d >= 1 ? " km" : ""} across`], ["Age", ageTxt(o.age)]],
        note: o.note, credit: "Written for Gaia Quest from general reference sources; positions from Wikidata." });
    } else if (h.kind === "fossil") {
      card({ name: p.name, sub: p.what, rows: [["Lived", p.age], ["Also here", (h.also || []).map(f => f.properties.name).join(", ")]],
        note: p.note + (h.also && h.also.length ? " Tap again for the next fossil found here." : ""),
        credit: "Areas drawn roughly from the classic map of the evidence (Snider-Pellegrini 1858, du Toit 1937)." });
    } else if (h.kind === "site") {
      const o = h.o;
      card({ name: o.name, sub: "Fossil site · " + o.country, rows: [["Age", o.age], ["Found here", o.found]],
        note: o.note, credit: "Written for Gaia Quest from general reference sources; positions from Wikidata." });
    } else if (h.kind === "strait") {
      const o = h.o;
      card({ name: o.name, sub: `${o.kind} · joins ${o.links}`, rows: [["Between", o.between], ["Narrowest", o.width]], note: o.fact,
        credit: "Straits: written for Gaia Quest from general reference sources." });
    } else if (h.kind === "wonder") {
      const o = h.o;
      card({ name: o.name, sub: [o.kind, o.country].filter(Boolean).join(" · "), rows: [["How old", o.age || ""], ["Record", ""]],
        note: o.how + (o.fact ? " " + o.fact : ""), credit: "Written for Gaia Quest from general reference sources; positions from Wikidata." });
    } else if (h.kind === "extreme") {
      const o = h.o;
      card({ name: o.name, sub: o.record, rows: [["Record", o.value], ["Where", o.country || ""]],
        note: o.note || "", credit: "Written for Gaia Quest from general reference sources; positions from Wikidata." });
    } else if (h.kind === "range") {
      card({ name: p.name, sub: RANGE_TXT[p.kind],
        rows: [["Highest peak", `${p.peak}, ${num(p.height)} m`], ["Formed", p.age], ["Area", km2(p.area)],
          ["Countries", p.countries.slice(0, 6).join(", ") + (p.countries.length > 6 ? "…" : "")]],
        note: p.how + (p.fact ? " " + p.fact : ""),
        credit: "Mountain ranges: GMBA Mountain Inventory v2 (Snethlage et al. 2022, CC BY 4.0)." });
    } else if (h.kind === "volcano") {
      const v = h.o;
      card({ name: v.name, sub: [v.type, v.country].filter(Boolean).join(" · "),
        rows: [["Height", v.elev == null ? "" : v.elev < 0 ? `${num(-v.elev)} m below sea level (under the sea)` : `${num(v.elev)} m`],
          ["Last eruption", yearTxt(v.last)], ["Known for", v.famous]],
        more: [["Setting", v.setting], ["Main rock", v.rock]],
        credit: "Global Volcanism Program, Smithsonian Institution: Volcanoes of the World." });
      volcanoNote(v).then(text => { if (text && E.sel && E.sel.o === v && E.hooks.cardMore) E.hooks.cardMore(text); });
    } else if (h.kind === "hotspot") {
      const o = h.o, oldest = o.chain ? o.chain[o.chain.length - 1][2] : null;
      card({ name: o.name, sub: "Hotspot (mantle plume)", rows: [...(o.facts || []), ["Oldest part of its trail", oldest ? `about ${oldest} million years` : ""]], note: o.note });
    } else if (h.kind === "current") {
      card({ name: p.name, sub: `${p.kind === "warm" ? "Warm" : "Cold"} current · ${p.ocean} Ocean`, rows: [["Speed", p.speed], ...p.facts], note: p.note,
        credit: "Currents drawn from the standard maps of the ocean's surface circulation (NOAA): the shapes are general." });
    } else if (h.kind === "wind") {
      const south = /-s$/.test(p.id);
      card({ name: p.name, sub: p.kind === "jet" ? "Jet stream" : p.kind === "monsoon" ? "Seasonal wind (monsoon)" : `Wind belt · the ${p.cell} cell`, rows: p.facts, note: p.note,
        diagram: p.kind === "monsoon" ? "" : cellsDiagram(p.kind === "jet" ? null : p.cell, p.kind === "jet" ? (/sub/.test(p.id) ? 30 : 60) : null, south),
        credit: "Winds drawn from the standard maps of the global circulation: the shapes are general." });
    } else if (h.kind === "sea") {
      card({ name: p.name, sub: p.lake ? "Lake (called a sea)" : p.kind + (p.ocean ? ` · part of the ${p.ocean}` : ""),
        rows: [["Area", km2(p.area)], ["Deepest point", p.deepest]], credit: "Seas: Natural Earth." });
    }
  }
  // The three circulation cells of one hemisphere, side on: the Equator on the left, the pole on the right; air rises,
  // flows aloft, sinks and comes back along the ground as the surface winds. `cell` is lit (Hadley, Ferrel or Polar);
  // `jet` (30 or 60) marks a jet stream where two cells meet. (Code-made markup: no data in it.)
  function cellsDiagram(cell, jet, south) {
    const X = [14, 106, 198, 290], top = 26, bot = 92, cells = [["Hadley", 0, 1, true], ["Ferrel", 1, 2, false], ["Polar", 2, 3, true]];
    const arrow = (x, y, dir) => `<path d="M${x - 5 * dir} ${y - 4} L${x} ${y} L${x - 5 * dir} ${y + 4}" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>`;
    let s = `<svg class="cells" viewBox="0 0 304 136" role="img" aria-label="The three circulation cells: Hadley, Ferrel and Polar">`;
    for (const [name, a, b, cw] of cells) {
      const x0 = X[a] + 6, x1 = X[b] - 6, mid = (x0 + x1) / 2, lit = name === cell;
      s += `<rect x="${x0}" y="${top}" width="${x1 - x0}" height="${bot - top}" rx="22" fill="${lit ? "var(--accent)" : "none"}" fill-opacity="${lit ? 0.18 : 0}" stroke="currentColor" stroke-opacity="${lit ? 0.9 : 0.45}" stroke-width="${lit ? 2 : 1.4}"/>`;
      // clockwise (Hadley, Polar): poleward aloft, back towards the Equator along the ground; Ferrel the other way
      s += arrow(mid, top, cw ? 1 : -1) + arrow(mid, bot, cw ? -1 : 1);
      s += `<text x="${mid}" y="${(top + bot) / 2 + 4}" text-anchor="middle" font-size="12" font-weight="700" fill="currentColor">${name}</text>`;
    }
    const winds = [["Trade winds", 0], ["Westerlies", 1], ["Polar easterlies", 2]];
    s += `<line x1="8" y1="${bot + 10}" x2="296" y2="${bot + 10}" stroke="currentColor" stroke-opacity=".5"/>`;
    for (const [w, i] of winds) s += `<text x="${(X[i] + X[i + 1]) / 2}" y="${bot + 24}" text-anchor="middle" font-size="10.5" fill="currentColor" fill-opacity=".8">${w}</text>`;
    ["0°", "30°", "60°", "90°"].forEach((l, i) => { s += `<text x="${i === 0 ? 4 : X[i]}" y="${top - 10}" text-anchor="${i === 0 ? "start" : "middle"}" font-size="10" fill="currentColor" fill-opacity=".7">${i === 0 ? "Equator" : l + (south ? "S" : "N")}</text>`; });
    if (jet) { const x = X[jet === 30 ? 1 : 2]; s += `<circle cx="${x}" cy="${top + 2}" r="7" fill="var(--accent)"/><text x="${x}" y="${top + 6}" text-anchor="middle" font-size="9" font-weight="700" fill="var(--panel)">J</text>`; }
    return s + `</svg>`;
  }
  function plateBoundaryLengths(code) {
    const B = E.data.boundaries; if (!B) return null;
    const L = { divergent: 0, convergent: 0, transform: 0 };
    B.features.forEach(f => { if (f.properties.plates.includes(code)) L[f.properties.type] += f.properties.len; });
    const fmt = v => (v ? `about ${num(Math.round(v / 100) * 100)} km` : "");
    return { divergent: fmt(L.divergent), convergent: fmt(L.convergent), transform: fmt(L.transform) };
  }
  const notes = {};
  function volcanoNote(v) {
    const k = Math.floor(v.num / 10000);
    if (!notes[k]) notes[k] = fetch(`data/earth/vnotes/${k}.json`).then(r => r.json()).catch(() => { delete notes[k]; return {}; });
    return notes[k].then(n => n[v.num] || "");
  }

  // ----- the Layers panel -----
  // The layers' checkboxes and ready-made groups, in two places that both show E.on: the map's Layers panel, and the
  // menu's Earth tab (the layers chosen before Start, with a line about each). (Country borders: the map's Borders chip.)
  function buildPanel() {
    const groups = GROUPS.map((g, i) => `<button class="chip" data-g="${i}" type="button">${g.label}</button>`).join("");
    const rows = withDesc => LAYERS.map(l => `<label class="lprow"><input type="checkbox" data-l="${l.id}"><span class="lpsw lpsw-${l.id}" aria-hidden="true"></span>`
      + (withDesc ? `<span class="lptext"><b>${l.label}</b><span class="lpdesc">${l.desc}</span></span>` : l.label) + `</label>`).join("");
    $("layerGroups").innerHTML = $("earthGroups").innerHTML = groups;
    $("layerList").innerHTML = rows(false);
    $("earthLayers").innerHTML = rows(true);
    for (const list of [$("layerList"), $("earthLayers")]) list.addEventListener("change", e => {
      const id = e.target.dataset.l; if (!id) return;
      if (e.target.checked) E.on.add(id); else E.on.delete(id);
      changed();
    });
    for (const box of [$("layerGroups"), $("earthGroups")]) box.addEventListener("click", e => {
      const b = e.target.closest("button[data-g]"); if (!b) return;
      const g = GROUPS[+b.dataset.g]; E.on = new Set(g.on);
      if (g.level != null) { E.level = g.level; syncLevelBar(); }
      changed();
    });
    $("layersBtn").onclick = () => setPanel($("layerPanel").hidden);
    $("layerClose").onclick = () => setPanel(false);
    sync();
  }
  // after the layers change (from either place): load what's needed (in Earth mode; else Start does), close a card
  // whose layer went, remember them, and show them in both places
  function changed() {
    if (E.sel && !layerOf(E.sel.kind)) { E.sel = null; if (E.hooks.hideCard) E.hooks.hideCard(); }
    if (E.view) { E.on.forEach(need); E.view.requestDraw(); }
    save(); sync(); syncMonthBar();
  }
  const KIND_LAYER = { plate: "plates", boundary: "boundaries", feature: "features", volcano: "volcanoes", hotspot: "hotspots", ring: "ring", sea: "seas",
    current: "currents", wind: "winds" };
  const layerOf = kind => E.on.has(KIND_LAYER[kind]);
  function sync() {
    document.querySelectorAll("#layerList input, #earthLayers input").forEach(i => { i.checked = E.on.has(i.dataset.l); });
    document.querySelectorAll("#layerGroups button, #earthGroups button").forEach(b => {
      const g = GROUPS[+b.dataset.g], same = g.on.length === E.on.size && g.on.every(id => E.on.has(id)) && (g.level == null || g.level === E.level);
      b.classList.toggle("on", same);
    });
  }
  function setPanel(open) {
    $("layerPanel").hidden = !open;
    $("layersBtn").classList.toggle("on", open); $("layersBtn").setAttribute("aria-expanded", open);
    if (open) sync();
  }
  // country borders over the layers (the Borders chip in Earth mode): Earth mode's own choice, off at first, remembered
  function setCountries(on) { E.countries = on; save(); if (E.hooks.setBorders) E.hooks.setBorders(on); }

  // ----- entering and leaving Earth mode -----
  function init(hooks) { E.hooks = hooks || {}; buildPanel(); }
  function enter(view) {
    E.view = view; view.earth = api; view.noMarkers = true;
    readColours();
    need("plates"); E.on.forEach(need);
    $("layersBtn").hidden = false;
    E.playing = !still.matches; // (the months play by themselves, unless the phone asks for less motion)
    syncMonthBar();
    if (E.hooks.setBorders) E.hooks.setBorders(E.countries);
    view.requestDraw();
  }
  function leave(view) {
    if (view.earth !== api) return;
    view.earth = null; view.noMarkers = false; E.sel = null; E.view = null; clearAnim(); toggleIcePlay(false); syncMonthBar(); syncLevelBar(); syncIceBar();
    $("layersBtn").hidden = true; setPanel(false);
    view.requestDraw();
  }
  function clearSel() { if (E.sel) { E.sel = null; if (E.view) E.view.requestDraw(); } }

  // ----- offline (the user, 2026-12-12: "earth mode layers aren't accessible offline"): every layer's own files are in the
  // offline cache (sw.js) except the big ones, which are kept as they're viewed: the sea ice of every year but this one
  // (5 MB) and the drained ocean's sharper tiles (6 MB). "Download for offline" (the Layers panel) saves them all into
  // the app's cache, where updates keep them (sw.js keepViewed). The live earthquakes keep their last copy themselves.
  async function offlineFiles() {
    const [ice, drain] = await Promise.all([fetch("data/earth/seaice/index.json").then(r => r.json()), fetch("data/earth/drain/1/index.json").then(r => r.json())]);
    const out = [];
    for (let y = ice.years[0]; y <= ice.years[1]; y++) out.push(`data/earth/seaice/${y}.json`);
    drain.tiles.forEach(k => out.push(`data/earth/drain/1/${k}.jpg`));
    return out;
  }
  async function appCache(name) { // (the newest version's cache, gaia-quest-v<n>; or a named one: the tests')
    if (!window.caches) return null;
    if (name) return caches.open(name);
    const ks = (await caches.keys()).filter(k => k.startsWith("gaia-quest-"));
    if (!ks.length) return null;
    const v = k => +(/-v(\d+)$/.exec(k) || [0, -1])[1];
    return caches.open(ks.sort((a, b) => v(b) - v(a))[0]);
  }
  async function offlineStatus(name, list) { // (list: other files than Earth mode's, e.g. the landmarks' photos)
    const cache = await appCache(name); if (!cache) return { have: 0, total: 0, cache: false };
    const files = list || await offlineFiles(), kept = new Set((await cache.keys()).map(r => r.url.split("?")[0]));
    const have = files.filter(f => kept.has(new URL(f, location.href).href)).length;
    return { have, total: files.length, cache: true };
  }
  async function saveOffline(progress, name, list) {
    const cache = await appCache(name); if (!cache) throw new Error("no offline cache");
    const files = list || await offlineFiles(); let done = 0, i = 0, failed = 0;
    const worker = async () => {
      while (i < files.length) {
        const f = files[i++];
        if (!(await cache.match(f))) { try { const r = await fetch(f, { cache: "reload" }); if (r.ok) await cache.put(f, r); else failed++; } catch (e) { failed++; } }
        done++; if (progress) progress(done, files.length);
      }
    };
    await Promise.all([1, 2, 3, 4].map(worker));
    return { total: files.length, failed };
  }
  const api = { init, enter, leave, draw, tap, hitTest, readColours, clearSel, closePanel: () => setPanel(false), need, setCountries, sync, setMonth, flowsFor, flowsAt,
    offlineFiles, offlineStatus, saveOffline,
    state: E, LAYERS, GROUPS };
  GG.Earth = api;
})();
