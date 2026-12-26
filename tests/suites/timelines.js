// The timelines (js/timelines.js, data/timelines/; Timelines.md): every file is sound (its stops in order and inside
// its years, each part on its map, each holder and marker known), and each timeline on a country's own map works: its
// bar shows, every stop draws (quickly) and says its year, parts not yet formed can't be tapped, ‹ › and Play move.
// Then each one's own checks (OWN): its wording word for word, and what a tap says in different years.
T.run(async () => {
  await T.ready();
  const { $ } = T, TL = GG.Timelines;
  const items = await TL.index();
  // tests/run.py shares the timelines among several pages (part=2/5), so that they run side by side; the files are checked on
  // the first. only=cl,pe: just those timelines (their maps, or their ids), everything. No query: all, in one page.
  const Q = new URLSearchParams(location.search), only = (Q.get("only") || "").split(",").filter(Boolean);
  const [part, parts] = (Q.get("part") || "1/1").split("/").map(Number), asked = it => only.includes(it.id) || only.includes(it.map);
  if (part === 1 && !only.length) {
    T.check("the index lists the timelines and stories", items.length >= 4, items.length);
    T.metric("timelines: how many", items.length);
  }
  const regs = Object.fromEntries(GG.debug.datasets());
  const MARKS = new Set(["battle", "capital", "city", "whiteflag", "radiation", "treaty", "crown", "ship", "label", "flag", "star", "wall"]);
  const world = new Set(GG.debug.geo.countries.map(c => c.iso));
  const empires = new Set((await fetch("data/empires.json").then(r => r.json())).map(e => e.id));
  let kb = 0;
  for (const it of only.length ? items.filter(asked) : part === 1 ? items : []) {
    let t;
    try { t = await TL.load(it.id); } catch (e) { T.check(`${it.id}: loads`, false, e.message); continue; }
    kb += it.kb;
    const ys = t.stops.map(s => s.y);
    const bad = [];
    if (!ys.every((y, i) => !i || y >= ys[i - 1])) bad.push("stops out of order");
    if (!ys.every(y => y >= t.min && y <= t.max)) bad.push("a stop outside its years");
    if (!t.stops.every(s => typeof s.t === "string" && s.t.length && s.t.length <= 200)) bad.push("a stop with no caption, or a caption over 200 letters");
    if (it.kind !== "story" && !regs[t.map]) bad.push(`no map ${t.map}`);
    if (t.kind === "parts") {
      const geo = await GG.debug.preload(t.map);
      const missing = Object.keys(t.parts).filter(id => !geo.byIso[id]);
      if (missing.length) bad.push("no parts " + missing.join(", "));
      Object.entries(t.parts).forEach(([id, ch]) => ch.forEach(([, u]) => {
        if (u && u !== "@" && u !== "#sea" && !(t.units || {})[u.replace(/^~/, "")]) bad.push(`${id}: no unit ${u}`);
      }));
    } else {
      const H = t.holders || {};
      (t.pieces ? t.pieces.features : []).forEach(f => f.properties.held.forEach(h => { if (h[2] !== undefined && !H[h[2]]) bad.push(`${f.id}: no holder ${h[2]}`); }));
      (t.pol || []).forEach(p => { if (!H[p[1]]) bad.push(`polity ${p[0]}: no holder ${p[1]}`); });
      t.stops.forEach(s => (s.m || []).forEach(m => { if (!MARKS.has(m[0])) bad.push(`${s.y}: marker ${m[0]}`); if (m[0] !== "label" && m[0] !== "flag" && (Math.abs(m[1]) > 180 || Math.abs(m[2]) > 90)) bad.push(`${s.y}: marker off the map`); }));
      // (a view: lon, lat, span, and the box it shows: west, south, east, north)
      t.stops.forEach(s => { if (s.v && (![3, 7].includes(s.v.length) || !(s.v[2] > 0) || (s.v.length === 7 && !(s.v[5] > s.v[3] && s.v[6] > s.v[4] && s.v[4] >= -90 && s.v[6] <= 90)))) bad.push(`${s.y}: a bad view`); });
    }
    const unknown = (t.subjects || []).filter(x => !world.has(x) && !empires.has(x) && !/^[a-z0-9-]+$/.test(x));
    if (unknown.length) bad.push("unknown subjects " + unknown.join(", "));
    T.check(`${it.id}: a sound file (${it.kind}, ${t.stops.length} stops, ${it.kb} KB)`, !bad.length, bad.slice(0, 5).join("; "));
  }
  if (kb && !only.length) T.info(`timelines and stories: ${items.length}, ${kb} KB in all`);

  // ---------- each timeline's own checks, by its map: its wording, legend, taps, flags ----------
  // open it at year y: the bar's text
  const label = async (d, y) => { await T.start("explore", regs[d], "flat", d); await T.until(() => TL.bar.on, 8000); TL.bar.setYear(y); return $("tlLabel").textContent; };
  // a tap at [lon, lat] in year y: the card's name with its "In 1880: part of ..." note, with the line under it, and its rows
  const noteAt = async (y, ll) => {
    TL.bar.setYear(y); await T.W(500);
    const s = T.screenOf(ll); T.tap(s[0], s[1]); await T.W(600);
    const n = document.querySelector("#learnCard .tlnote"), out = `${T.card()} | ${n ? n.textContent : "(no note)"}`;
    $("lcClose").click(); return out;
  };
  const cardAt = async (y, ll) => {
    TL.bar.setYear(y); await T.W(500);
    const s = T.screenOf(ll); T.tap(s[0], s[1]); await T.W(600);
    const out = `${T.card()} | ${$("lcSub").textContent}`; $("lcClose").click(); return out;
  };
  const rowsAt = async (y, ll) => {
    TL.bar.setYear(y); await T.W(500);
    const s = T.screenOf(ll); T.tap(s[0], s[1]); await T.W(600);
    const t = $("lcMain").textContent; $("lcClose").click(); return t;
  };
  // the piece of land there in year y (land it never held, or not yet, can't be tapped: "(none)")
  const pieceAt = (y, ll) => { TL.bar.setYear(y); const p = T.screenOf(ll), f = GG.debug.main.historyAt(p[0], p[1]); return f ? f.properties.n : "(none)"; };
  // how the land there is drawn in year y, over 24 px: "hatched" (stripes: land only claimed), or "solid" (one colour)
  const drawnAt = async (y, ll) => {
    TL.bar.setYear(y); await T.W(500);
    const m = GG.debug.main, q = T.screenOf(ll), v = [];
    const d = m.ctx.getImageData(Math.round((q[0] - 12) * m.dpr), Math.round(q[1] * m.dpr), Math.round(24 * m.dpr), 1).data;
    for (let i = 0; i < d.length; i += 4) v.push(d[i] + d[i + 1] + d[i + 2]);
    return Math.max(...v) - Math.min(...v) > 40 ? "hatched" : "solid";
  };
  // the pieces of parts that light up in year y (col: "sel"), or that aren't what the rest of their part is ("terr": not the
  // country's; "unformed"), where a timeline gives them shapes of their own
  const litAt = (y, col = "sel") => {
    TL.bar.setYear(y);
    const m = (GG.debug.main.marks || []).find(q => q.col === col), sh = TL.bar.data.subshapes;
    return m ? Object.keys(sh).filter(s => m.gs.includes(sh[s])).sort().join(" ") : "";
  };
  // whether there's a border in year y between two such pieces (or a piece and the country next door, "T-PRY")
  const borderAt = (y, a, b) => {
    TL.bar.setYear(y);
    const q = TL.bar.data.subpairs.find(r => (r[0] === a && r[1] === b) || (r[0] === b && r[1] === a)); if (!q) return "no pair";
    const g = q[2], first = JSON.stringify(g.type === "LineString" ? g.coordinates : g.coordinates[0]);
    return JSON.stringify(GG.debug.main.bordersOverride.coordinates).includes(first) ? "yes" : "no";
  };
  // the small parts with a ring round them in year y
  const ringsAt = async y => { TL.bar.setYear(y); await T.W(300); return GG.debug.main.hits.rings.map(r => r.c.id).sort().join(" "); };
  // the flags beside the caption
  const flagsAt = y => (TL.bar.setYear(y), [...$("tlLabel").querySelectorAll("img")].map(i => i.getAttribute("src").split("/").pop()).join(" "));
  // the bar shows two lines of caption and cuts the rest (a flag is as wide as its picture, once it has loaded)
  const fits = async name => {
    const cut = [];
    for (const s of TL.bar.data.stops) {
      TL.bar.setYear(s.y); const el = $("tlLabel");
      await Promise.all([...el.querySelectorAll("img")].map(i => i.decode().catch(() => {})));
      if (el.scrollHeight > el.clientHeight + 1) cut.push(s.y);
    }
    T.check(`every ${name} caption fits the bar`, !cut.length, `cut: ${cut.join(", ")}`);
  };
  const OWN = {
    // the US's: its states, its land that wasn't one yet and the land that wasn't its own (two kinds, named in the key), by the
    // treaties and purchases; land that another country claimed too, and the Confederate States, hatched
    us: async () => {
      T.eq("US 1803", await label("us", 1803), "1803 France sells Louisiana, doubling the US in size. Ohio is the 17th state"); await T.W(600);
      T.eq("the US's legend", $("tlLegend").textContent, "ClaimedNot yet a stateNot yet US land");
      const lit = litAt(1803).split(" ");
      T.eq("US 1803: Louisiana and Ohio light up, not the rest of Colorado or Texas", ["AR", "CO", "CO-T", "CO-W", "IN", "MN", "MN-W", "OH", "TX"].filter(s => lit.includes(s)).join(" "), "AR CO MN-W OH");
      T.eq("US 1848: the land from Mexico lights up, and Wisconsin", litAt(1848), "AZ CA CO-T CO-W KS-T NM NM-E NV OK-T UT WI WY-S WY-T");
      T.eq("US 1800: a tap on Maine", await noteAt(1800, [-69, 45]), "Maine | In 1800: part of Massachusetts");
      T.eq("US 1862: a tap on West Virginia", await noteAt(1862, [-80.5, 38.7]), "West Virginia | In 1862: part of Virginia");
      T.eq("US 1800: a tap on Missouri, Spain's then", await cardAt(1800, [-92.5, 38.5]), "Missouri | Not part of the US in 1800");
      T.eq("US 1849: a tap on Denver's land", await cardAt(1849, [-105, 39.8]), "Colorado | Not yet a state in 1849");
      T.eq("US 1830: a tap on Missouri's north-west corner", await cardAt(1830, [-94.8, 40]), "Missouri | Not yet part of Missouri in 1830");
      const co = await rowsAt(1849, [-105, 39.8]);
      T.check("US 1849: its card says how it was gained, and the year it became a state", /Gained\s*from France, in 1803/.test(co) && /A state from\s*1876/.test(co), co.slice(0, 200));
      T.eq("US 1820: a tap on Oregon", await cardAt(1820, [-120.5, 44]), "The Oregon Country | Claimed by Britain too in 1820");
      T.eq("US 1820: Oregon, shared, is hatched", await drawnAt(1820, [-120.5, 44]), "hatched");
      T.eq("US 1862: a tap on Georgia", await cardAt(1862, [-84, 33]), "The Confederate States | Claimed by the Confederacy in 1862");
      T.eq("US: a border between Virginia and West Virginia in 1862 and 1863", [1862, 1863].map(y => borderAt(y, "VA", "WV")).join(" "), "no yes");
      T.eq("the US's flags beside the captions", [1783, 1803, 1836, 1861, 1959].map(y => flagsAt(y) || "none").join(" "), "us-1777.webp none texas-1836.webp us-1861.webp us-1959.webp");
      await fits("US");
      TL.bar.setYear(2024); T.eq("US today", $("tlLabel").textContent, "Today Drag back through US history");
      // (zoomed in, the foot of the map can run from the mainland into the Alaska or Hawaii inset, and a scale bar across that edge
      // said 5,000 km)
      {
        const m = GG.debug.main, said = [], put = m.ctx.fillText;
        m.fitBox([[-114, 37], [-109, 42]]); await T.W(1200);
        m.ctx.fillText = function (s) { said.push(s); return put.apply(this, arguments); };
        m.draw(); delete m.ctx.fillText;
        const km = said.filter(s => / km$/.test(s)).map(s => +s.replace(/[^\d.]/g, ""));
        T.check("US, zoomed in on Utah: no scale bar measured across an inset's edge", km.every(v => v <= 1000), said.join(", "));
        m.fitBox([[-86, 31], [-81, 35]]); await T.W(1200); // (zoomed in, so that no state's border is within the strip looked at)
        T.eq("US 1862 and 1866: Georgia is hatched, then not", `${await drawnAt(1862, [-83.4, 32.7])} ${await drawnAt(1866, [-83.4, 32.7])}`, "hatched solid");
      }
    },
    // Brazil's: the captaincies of 1534, by Spain's line; its states cut along them, lit and greyed piece by piece; land that
    // two countries claimed, and a rebel republic, hatched; Uruguay and French Guiana, held for a while
    br: async () => {
      T.eq("Brazil 1534", await label("br", 1534), "1534 On paper, Portugal grants 12 nobles strips of land, up to Spain's line"); await T.W(600);
      T.eq("Brazil's legend in 1534 and 1850", [1534, 1850].map(y => (TL.bar.setYear(y), $("tlLegend").textContent)).join(" / "),
        "Portuguese Brazil thenClaimedLost earlierNot yet a stateToday / Brazil thenClaimedLost earlierNot yet a stateToday");
      const AMAZON = [-60, -3.1], PALMAS = [-52.5, -26.5], PAMPA = [-54, -30], AMAPA = [-51.5, 2], URUGUAY = [-56, -33];
      T.eq("Brazil 1700: a tap on Amazonas", await cardAt(1700, AMAZON), "Amazonas | Not part of Portuguese Brazil in 1700");
      const am = await rowsAt(1700, AMAZON);
      T.check("Brazil 1700: its card says whose it was on paper, and how it was gained", /In 1700\s*land left to Spain by the Treaty of Tordesillas/.test(am) && /Gained\s*Portuguese settlers/.test(am), am.slice(0, 220));
      T.eq("Brazil 1950: a tap on Roraima", await cardAt(1950, [-61, 2]), "Roraima | Not yet a state in 1950");
      T.eq("Brazil 1550: a tap on Ceará", await noteAt(1550, [-38.5, -5]),
        "Ceará | In 1550: the far west (Viçosa do Ceará) was in Fernando Álvares de Andrade's captaincy; the east (Aracati) in Rio Grande do Norte; the south (Crato) in Itamaracá");
      T.eq("Brazil 1900: a tap on Tocantins", await noteAt(1900, [-48, -10]), "Tocantins | In 1900: part of Goiás");
      T.check("Brazil 1534: the west of a state that the line cuts is grey", litAt(1534, "terr").split(" ").length > 3, litAt(1534, "terr"));
      TL.bar.setYear(1943);
      T.eq("Brazil 1943: Amapá, Roraima and Rondônia aren't states any more", ["BR-AP", "BR-RR", "BR-RO", "BR-AM"].filter(id => TL.bar.hides(GG.debug.geo.byIso[id])).join(" "), "BR-AP BR-RR BR-RO");
      T.eq("Brazil 1890: a tap on Palmas", await cardAt(1890, PALMAS), "Palmas and Chapecó | Claimed by Argentina too in 1890");
      T.eq("Brazil 1840: a tap on Rio Grande do Sul", await cardAt(1840, PAMPA), "Rio Grande do Sul | Claimed by rebels in 1840");
      T.eq("Brazil 1840 and 1850: the rebels' republic is hatched, then not", `${await drawnAt(1840, PAMPA)} ${await drawnAt(1850, PAMPA)}`, "hatched solid");
      T.eq("Brazil 1841: a tap on northern Amapá", await cardAt(1841, AMAPA), "Between the Oyapock and Araguari rivers | Claimed by Brazil in 1841");
      T.eq("Brazil 1825: a tap on Uruguay", await cardAt(1825, URUGUAY), "Uruguay (the Cisplatina province) | Part of Brazil in 1825");
      T.eq("Brazil 1850: a tap on Uruguay", await cardAt(1850, URUGUAY), "Uruguay (the Cisplatina province) | No longer Brazil's in 1850");
      T.eq("Brazil 1812: a tap on French Guiana", await cardAt(1812, [-52.5, 4]), "French Guiana | Occupied in 1812");
      T.eq("Brazil's flags beside the captions", [1534, 1630, 1815, 1822, 1836, 1889].map(flagsAt).join(" "), "pt-1521.webp wic.webp pt-1815.webp br-1822.webp riograndense.webp br-1889.webp");
      await fits("Brazil"); TL.bar.setYear(2024);
    },
    // Australia's: New South Wales and the colonies cut out of it, the territories, and New Guinea, run until 1975
    au: async () => {
      T.eq("Australia 1863", await label("au", 1863), "1863 The far north goes to South Australia, as its Northern Territory"); await T.W(600);
      T.eq("Australia's legend: no border of today's to compare with", $("tlLegend").textContent, "Australia thenLost earlierNot yet claimed by Britain");
      T.eq("Australia 1788: New South Wales, up to 135° east", litAt(1788), "ACT JBT NSW NT-E NT-SE QLD QLD-N QLD-W SA TAS VIC");
      T.eq("Australia 1825: 129° to 135° east, and Tasmania", litAt(1825), "NT NT-S SA-M SA-W TAS");
      T.eq("Australia 1846, 1861, 1862 and 1863", [1846, 1861, 1862, 1863].map(y => litAt(y)).join(" / "), "NT NT-E NT-S NT-SE QLD-N QLD-W / SA-W / QLD-W / NT NT-E NT-S NT-SE");
      T.eq("Australia: a border along 20° south in 1926, 1928 and 1932", [1926, 1928, 1932].map(y => borderAt(y, "NT", "NT-S")).join(" "), "no yes no");
      T.eq("Australia: a border along 26° south in 1862, 1900 and 1911", [1862, 1900, 1911].map(y => borderAt(y, "NT-SE", "SA")).join(" "), "yes no yes");
      const DARWIN = [133, -14], CANBERRA = [149.13, -35.3], PAPUA = [144, -7.3], GUINEA = [143, -4.5];
      T.eq("Australia 1800: a tap on Western Australia", await cardAt(1800, [121, -25]), "Western Australia | Not yet claimed by Britain in 1800");
      T.eq("Australia 1846: a tap on the Northern Territory", await noteAt(1846, DARWIN), "Northern Territory | In 1846: part of North Australia, a colony planned for convicts and soon cancelled");
      T.eq("Australia 1870: a tap on the Northern Territory", await noteAt(1870, DARWIN), "Northern Territory | In 1870: part of the Province of South Australia");
      T.eq("Australia 1950: a tap on the Northern Territory", await noteAt(1950, DARWIN), "Northern Territory | In 1950: the Northern Territory, run by the federal government");
      T.eq("Australia 1990: a tap on the Northern Territory", await noteAt(1990, DARWIN), "Northern Territory | (no note)");
      T.eq("Australia 1850: a tap on South Australia", await noteAt(1850, [130.5, -29]),
        "South Australia | In 1850: the east (Adelaide) and the middle (Coober Pedy) were in the Province of South Australia; the far west in the Colony of New South Wales");
      T.eq("Australia 1880: a tap on Victoria", await noteAt(1880, [145, -37]), "Victoria | In 1880: the Colony of Victoria");
      T.eq("Australia: the small territories' rings in 1900, 1911, 1915 and today", [await ringsAt(1900), await ringsAt(1911), await ringsAt(1915), await ringsAt(2024)].join(" / "), " / AU-ACT / AU-ACT AU-JBT / AU-ACT AU-JBT");
      T.eq("Australia 1920: a tap on Canberra", await noteAt(1920, CANBERRA), "Australian Capital Territory | In 1920: the Federal Capital Territory (the Australian Capital Territory from 1938)");
      T.eq("Australia 1950: a tap on Papua", await cardAt(1950, PAPUA), "The Territory of Papua | Run by Australia in 1950");
      T.eq("Australia 1980: a tap on Papua", await cardAt(1980, PAPUA), "The Territory of Papua | No longer run by Australia in 1980");
      T.eq("Australia: northern New Guinea in 1913 and 1914", [1913, 1914].map(y => pieceAt(y, GUINEA)).join(" / "), "(none) / The Territory of New Guinea");
      {
        // (the Torres Strait Islands, too small to see on a phone: ringed in the years they join Queensland)
        const m = GG.debug.main, want = d3.color(m.col.sel).rgb();
        const ring = async y => {
          TL.bar.setYear(y); await T.W(400);
          const k = m.marks && m.marks.find(q => q.specks); if (!k) return "none";
          const [[w, s], [e, n]] = d3.geoBounds(k.gs[0]), a = T.screenOf([w, n]), b = T.screenOf([e, s]), x = (a[0] + b[0]) / 2, z = (a[1] + b[1]) / 2;
          if (Math.max(Math.abs(b[0] - a[0]), Math.abs(b[1] - a[1])) >= 12) return "big enough to see"; // (on a wide screen)
          const on = [...Array(16).keys()].filter(i => { const t = i * Math.PI / 8, d = m.ctx.getImageData(Math.round((x + 11 * Math.cos(t)) * m.dpr), Math.round((z + 11 * Math.sin(t)) * m.dpr), 1, 1).data; return Math.abs(d[0] - want.r) + Math.abs(d[1] - want.g) + Math.abs(d[2] - want.b) < 60; });
          return on.length >= 12 ? "ringed" : `${on.length} of 16`;
        };
        const got = [await ring(1862), await ring(1872), await ring(1879), await ring(1880)];
        T.check("Australia: the Torres Strait Islands are ringed in 1872 and 1879", got[0] !== "ringed" && got[3] === "none" && [got[1], got[2]].every(r => r === "ringed" || r === "big enough to see"), got.join(", "));
      }
      T.eq("Australia's flags beside the captions", [1788, 1825, 1901, 1911].map(flagsAt).join(" "), "gb-1707.webp uk.webp au-1901.webp au.webp");
      await fits("Australia"); TL.bar.setYear(2024);
    },
    // New Zealand's: the provinces of 1853–1876, whose borders cut across today's regions
    nz: async () => {
      T.eq("New Zealand 1858", await label("nz", 1858), "1858 Hawke's Bay splits from Wellington"); await T.W(400);
      T.eq("New Zealand 1858: only the old province lights up, not whole regions", litAt(1858), "HKB HKB-S MWT-HB");
      T.eq("New Zealand 1861: the first Southland", litAt(1861), "STL");
      T.eq("New Zealand: Canterbury and the West Coast in 1860 and 1868", [1860, 1868].map(y => borderAt(y, "CAN", "WTC")).join(" "), "no yes");
      T.eq("New Zealand 1840: a tap on Auckland", await noteAt(1840, [174.8, -36.9]), "Auckland | In 1840: part of New South Wales, as all of New Zealand was at first");
      T.eq("New Zealand 1858: a tap on Hawke's Bay", await noteAt(1858, [176.8, -39.6]),
        "Hawke's Bay | In 1858: the middle (Napier) and the south were in Hawke's Bay Province; the north (Wairoa) in Auckland Province; the north-west hills in Wellington Province");
      T.eq("New Zealand 1870: a tap on the West Coast", await noteAt(1870, [171.1, -42.8]),
        "West Coast | In 1870: the south (Hokitika) was in the County of Westland; the north (Westport) in Nelson Province; the far south-west corner in Otago Province");
      T.eq("New Zealand 1990: a tap on Marlborough", await noteAt(1990, [173.8, -41.6]), "Marlborough | In 1990: part of the Nelson-Marlborough Region");
      {
        const chat = GG.debug.geo.byIso["NZ-CIT"], open = y => { TL.bar.setYear(y); return [TL.bar.hides(chat) ? "not yet" : "in", TL.bar.isNew(chat) ? "lit" : ""].join(" ").trim(); };
        T.eq("New Zealand: the Chatham Islands in 1841, 1842 and 1843", [1841, 1842, 1843].map(open).join(" / "), "not yet / in lit / in");
      }
      T.eq("New Zealand 1870: a tap on the Chathams", await noteAt(1870, [-176.5, -44]), "Chatham Islands | In 1870: no province");
      await fits("New Zealand"); TL.bar.setYear(1992);
    },
    // Venezuela's: 11 provinces, 20 states, eight large ones, and the 20 again
    ve: async () => {
      T.eq("Venezuela 1881", await label("ve", 1881), "1881 The 20 states are merged into nine large ones, soon eight"); await T.W(400);
      T.eq("Venezuela 1840: a tap on Amazonas", await noteAt(1840, [-66, 4]), "Amazonas | In 1840: part of Guayana Province");
      T.eq("Venezuela 1863: a tap on Barinas", await noteAt(1863, [-70.2, 8.3]), "Barinas | In 1863: part of Zamora Province");
      T.eq("Venezuela 1885: a tap on Mérida", await noteAt(1885, [-71.1, 8.5]), "Mérida | In 1885: part of Los Andes State");
      T.eq("Venezuela 1895: a tap on the Orinoco delta", await noteAt(1895, [-61.5, 8.8]), "Delta Amacuro | In 1895: part of Bolívar State");
      T.eq("Venezuela 1950: a tap on the coast by Caracas", await noteAt(1950, [-66.9, 10.58]), "La Guaira | In 1950: part of the Federal District");
      T.eq("Venezuela 1998: a tap there", await noteAt(1998, [-66.9, 10.58]), "La Guaira | (no note)");
      await fits("Venezuela"); TL.bar.setYear(1998);
    },
    ru: async () => {
      T.eq("Russia today", await label("ru", 2023), "Today Drag back through Russia's history");
      TL.bar.setYear(1795);
      T.eq("Russia 1795", $("tlLabel").textContent, "1795 Third partition of Poland: Lithuania");
      T.check("Russia's legend shows", !$("tlLegend").hidden && $("tlLegend").textContent === "Russia thenLost earlierToday", $("tlLegend").textContent);
      await T.W(500);
      const p = T.screenOf([24.0, 55.3]); T.tap(p[0], p[1]); await T.W(600);
      T.eq("Russia 1795: a tap on Lithuania", `${T.card()} | ${$("lcSub").textContent}`, "Lithuania | Part of Russia in 1795");
      $("lcClose").click();
    },
    // Mexico's: a land timeline with its states forming as well
    mx: async () => {
      T.eq("Mexico 1836", await label("mx", 1836), "1836 Texas wins its independence");
      T.check("Mexico's legend shows", !$("tlLegend").hidden && $("tlLegend").textContent === "Mexico thenLost earlierNot yet a stateToday", $("tlLegend").textContent);
      TL.bar.setYear(1840); await T.W(500);
      let q = T.screenOf([-99.0, 31.0]); T.tap(q[0], q[1]); await T.W(600);
      T.eq("Mexico 1840: a tap on Texas", `${T.card()} | ${$("lcSub").textContent}`, "Texas | No longer Mexico's in 1840");
      $("lcClose").click();
      TL.bar.setYear(1826); await T.W(500);
      q = T.screenOf([-110.5, 29.5]); T.tap(q[0], q[1]); await T.W(600);
      const note = document.querySelector("#learnCard .tlnote");
      T.eq("Mexico 1826: a tap on Sonora", `${T.card()} | ${note ? note.textContent : "(no note)"}`, "Sonora | In 1826: part of Sonora and Sinaloa (the State of the West)");
      $("lcClose").click();
      TL.bar.setYear(1845); await T.W(300);
      T.check("Mexico 1845: Yucatán (a republic then) can't be tapped", !GG.debug.main.opts.isOpen(GG.debug.geo.byIso["MX-YUC"]));
      TL.bar.setYear(2024);
    },
    ca: async () => {
      T.eq("Canada 1870", await label("ca", 1870), "1870 Britain's Hudson's Bay lands join as the North-West Territories; Manitoba is a small square");
      T.eq("Canada 1880: a tap on Alberta", await noteAt(1880, [-114.0, 54.5]), "Alberta | In 1880: part of the North-West Territories");
      T.check("Canada 1880: Newfoundland (a British colony then) can't be tapped", !GG.debug.main.opts.isOpen(GG.debug.geo.byIso.NL));
      TL.bar.setYear(1999);
    },
    in: async () => {
      T.eq("India 1956", await label("in", 1956), "1956 States redrawn by language: Kerala, Mysore, Andhra Pradesh and others");
      T.eq("India 1950: a tap on Kerala", await noteAt(1950, [76.4, 10.2]), "Kerala | In 1950: part of Travancore and Cochin (Travancore–Cochin from 1949; Malabar was part of Madras)");
      TL.bar.setYear(2020);
    },
    ng: async () => {
      T.eq("Nigeria 1967", await label("ng", 1967), "1967 12 states replace the regions; the east breaks away as Biafra, and civil war follows");
      T.eq("Nigeria 1967: a tap on Enugu", await noteAt(1967, [7.45, 6.55]), "Enugu | In 1967: part of East-Central State");
      TL.bar.setYear(1996);
    },
    // Argentina's (shelved in 2026-11 and built anyway): intendancies, Artigas's league, the breakaway State of Buenos Aires
    ar: async () => {
      T.eq("Argentina 1852", await label("ar", 1852), "1852 Rosas, who ruled the Confederation from 1835, falls; Buenos Aires breaks away");
      T.check("Argentina 1855: Buenos Aires (broken away then) can't be tapped", (TL.bar.setYear(1855), !GG.debug.main.opts.isOpen(GG.debug.geo.byIso["AR-B"])));
      T.eq("Argentina 1815: a tap on Mendoza", await noteAt(1815, [-68.47, -34.75]), "Mendoza | In 1815: part of Cuyo (Mendoza, San Juan and San Luis)");
      T.eq("Argentina 1900: a tap on Chubut", await noteAt(1900, [-68.5, -44.0]), "Chubut | In 1900: part of the national territory of Chubut");
      TL.bar.setYear(1996);
    },
    // China's (its provinces since 1949): provinces merged and split, Hong Kong British until 1997, the Tibet Area
    cn: async () => {
      T.eq("China 1958", await label("cn", 1958), "1958 Guangxi and Ningxia become autonomous regions; Tianjin joins Hebei");
      T.eq("China 1956: a tap on Ningxia", await noteAt(1956, [106.2, 37.3]), "Ningxia | In 1956: part of Gansu, with Ningxia");
      T.eq("China 1950: a tap on Jiangsu", await noteAt(1950, [119.4, 33.2]), "Jiangsu | In 1950: part of Jiangsu, split into two regions along the Yangtze (Subei and Sunan)");
      T.eq("China 1955: a tap on Tibet", await noteAt(1955, [88.0, 31.5]), "Tibet | In 1955: part of the Tibet Area, governed by the Dalai Lama's government until 1959");
      T.check("China 1990: Hong Kong (British then) can't be tapped", (TL.bar.setYear(1990), !GG.debug.main.opts.isOpen(GG.debug.geo.byIso["CN-HK"])));
      TL.bar.setYear(1999);
    },
    // South Africa's (its provinces): colonies and Boer republics, the Union's four provinces, Lesotho in the Cape 1871–1884
    za: async () => {
      T.eq("South Africa 1910", await label("za", 1910), "1910 The four British colonies unite as the Union of South Africa, as its four provinces");
      T.eq("South Africa 1860: a tap on the Free State", await noteAt(1860, [26.0, -28.8]), "Free State | In 1860: part of the Orange Free State, a Boer republic");
      T.eq("South Africa 1880: a tap on Gauteng", await noteAt(1880, [28.3, -26.2]), "Gauteng | In 1880: part of the Transvaal, annexed by Britain");
      T.eq("South Africa 1875: a tap on Lesotho", await noteAt(1875, [28.2, -29.5]), "Lesotho | In 1875: part of the Cape Colony (British from 1795; Dutch again in 1803–1806)");
      T.check("South Africa 1950: Lesotho (Basutoland then) can't be tapped", (TL.bar.setYear(1950), !GG.debug.main.opts.isOpen(GG.debug.geo.byIso["ZA-LS"])));
      T.check("South Africa 1700: the Western Cape (outside the colony then) can't be tapped", (TL.bar.setYear(1700), !GG.debug.main.opts.isOpen(GG.debug.geo.byIso["ZA-WC"])));
      TL.bar.setYear(1994);
    },
    // Greece's: a land timeline reaching past today's borders (Eastern Thrace, the Smyrna zone), with a zone it only ran
    gr: async () => {
      T.eq("Greece 1920", await label("gr", 1920), "1920 Greece gains Western and Eastern Thrace, and runs the Smyrna zone");
      T.check("Greece's legend shows", !$("tlLegend").hidden && $("tlLegend").textContent === "Greece thenLost earlierToday", $("tlLegend").textContent);
      T.eq("Greece 1921: a tap on Smyrna", await cardAt(1921, [27.3, 38.45]), "Smyrna (İzmir) and its zone | Run by Greece in 1921");
      T.eq("Greece 1930: a tap on Smyrna", await cardAt(1930, [27.3, 38.45]), "Smyrna (İzmir) and its zone | No longer run by Greece in 1930");
      T.eq("Greece 1930: a tap on Thessaloniki", await cardAt(1930, [22.95, 40.65]), "Macedonia | Part of Greece in 1930");
      TL.bar.setYear(2024);
    },
    // Saudi Arabia's: the regions as they came under Saudi rule, and the Yemeni coast held for a few weeks in 1934
    sa: async () => {
      T.eq("Saudi Arabia 1921", await label("sa", 1921), "1921 Ha'il falls; Ibn Saud, now Sultan of Nejd, ends the Rashidi emirate");
      T.eq("Saudi Arabia 1930: a tap on Medina", await cardAt(1930, [39.6, 24.5]), "Medina | Part of the Saudi state in 1930");
      T.eq("Saudi Arabia 1934: a tap on Yemen's coast", await cardAt(1934, [43.0, 15.3]), "The Tihamah coast of Yemen, to Hodeida | Occupied by the Saudi state in 1934");
      { const ti = await rowsAt(1934, [43.0, 15.3]); T.check("Saudi Arabia 1934: its card says 1934, the one year it was held", /Occupied by the Saudi state\s*1934(?!–)/.test(ti), ti.slice(0, 120)); }
    },
    // Chile's: Arica held from 1880 and Chile's from 1929 (a piece's "as" until "as_to"), Tacna held 1880–1929, and
    // Tarata, beside it, 1880–1925
    cl: async () => {
      T.eq("Chile 1879", await label("cl", 1879), "1879 The War of the Pacific: Chile takes Bolivia's coast and Peru's Tarapacá");
      T.eq("Chile 1900: a tap on Arica", await cardAt(1900, [-69.74, -18.34]), "Arica and Parinacota | Held by Chile in 1900");
      TL.bar.setYear(1950); await T.W(500);
      { const s = T.screenOf([-69.74, -18.34]); T.tap(s[0], s[1]); await T.W(600); }
      T.eq("Chile 1950: a tap on Arica", `${T.card()} | ${$("lcSub").textContent}`, "Arica and Parinacota | Part of Chile in 1950");
      T.check("Chile 1950: Arica's card has both spans", /Held by Chile\s*1880–1929/.test($("lcMain").textContent) && /Part of Chile\s*1929 to today/.test($("lcMain").textContent), $("lcMain").textContent.slice(0, 120));
      $("lcClose").click();
      T.eq("Chile 1930: a tap on Tacna", await cardAt(1930, [-70.25, -17.95]), "Tacna | No longer held by Chile in 1930");
      T.eq("Chile 1927: a tap on Tacna", await cardAt(1927, [-70.25, -17.95]), "Tacna | Held by Chile in 1927");
      T.eq("Chile 1900: a tap on Tarata", await cardAt(1900, [-70.04, -17.53]), "Tarata | Held by Chile in 1900");
      T.eq("Chile 1927: a tap on Tarata, given back before Tacna", await cardAt(1927, [-70.04, -17.53]), "Tarata | No longer held by Chile in 1927");
      T.eq("Chile's legend, with nothing it only claimed", $("tlLegend").textContent, "Chile thenLost earlierToday");
      TL.bar.setYear(2024);
    },
    // Bolivia's: the land it lost lies off its own map, so the map may zoom out to it (its "box": a crop with no fade),
    // and does once you leave today; the Chaco was claimed, not held
    bo: async () => {
      await T.start("explore", regs.bo, "flat", "bo"); await T.until(() => TL.bar.on, 8000);
      const bm = GG.debug.main, k0 = bm.t.k;
      T.check("Bolivia: the map may zoom out to the land it lost", !!bm.crop && bm.crop.mask === false && bm.zoom.scaleExtent()[0] < k0, `crop ${!!bm.crop}, min zoom ${bm.zoom.scaleExtent()[0]}, zoom ${k0}`);
      TL.bar.setYear(1879); await T.W(900);
      T.eq("Bolivia 1879", $("tlLabel").textContent, "1879 Chile occupies Bolivia's coast: the War of the Pacific");
      T.check("Bolivia 1879: leaving today zooms out to it", bm.t.k < k0 - 0.01, `${k0} -> ${bm.t.k}`);
      T.eq("Bolivia 1870: a tap on the coast", await cardAt(1870, [-69.6, -22.6]), "The Litoral (Bolivia's coast, around Antofagasta) | Part of Bolivia in 1870");
      T.eq("Bolivia 1880: a tap on the Puna", await cardAt(1880, [-67.6, -25.0]), "The Puna de Atacama | No longer Bolivia's in 1880");
      T.eq("Bolivia 1900: a tap on the Chaco", await cardAt(1900, [-60.5, -22.0]), "The Chaco Boreal | Claimed by Bolivia in 1900");
      T.eq("Bolivia 1900: the Chaco, only claimed, is hatched", await drawnAt(1900, [-60.5, -22.0]), "hatched");
      T.eq("Bolivia 1936: the Chaco, lost, isn't", await drawnAt(1936, [-60.5, -22.0]), "solid");
      T.eq("Bolivia 1870: the coast, held, isn't", await drawnAt(1870, [-69.6, -22.6]), "solid");
      T.eq("Bolivia's legend shows claimed land", $("tlLegend").textContent, "Bolivia thenClaimedLost earlierToday");
      T.eq("Bolivia 1910: a tap on Acre", await cardAt(1910, [-70.0, -9.6]), "Acre | No longer Bolivia's in 1910");
      TL.bar.setYear(2024);
    },
    // the Netherlands': Belgium and the Dutch king's Luxembourg off its own map (a box), Holland one province until 1840,
    // and the land won from the water ("sea" pieces: drawn and tapped as water only in the years they were water)
    nl: async () => {
      T.eq("Netherlands 1839", await label("nl", 1839), "1839 The Dutch recognise Belgium; Limburg and Luxembourg are split between them");
      T.check("the Netherlands' legend shows", !$("tlLegend").hidden && $("tlLegend").textContent === "The Netherlands thenLost earlierWater thenToday", $("tlLegend").textContent);
      T.eq("Netherlands 1820: a tap on Brussels", await cardAt(1820, [4.35, 50.85]), "The southern provinces (today's Belgium) | Part of the Netherlands in 1820");
      T.eq("Netherlands 1850: a tap on Luxembourg", await cardAt(1850, [6.13, 49.75]), "Luxembourg | Ruled by the Dutch king in 1850");
      T.eq("Netherlands 1835: a tap on Luxembourg", await cardAt(1835, [6.13, 49.75]), "Luxembourg | No longer ruled by the Dutch king in 1835");
      T.eq("Netherlands 1955: a tap on the Selfkant", await cardAt(1955, [5.89, 51.016]), "The Selfkant (Tudderen) | Run by the Netherlands in 1955");
      T.eq("Netherlands 1840: a tap on the Haarlemmermeer", await cardAt(1840, [4.68, 52.29]), "The Haarlemmermeer | Water in 1840");
      T.eq("Netherlands 1950: a tap on Lelystad", await cardAt(1950, [5.47, 52.5]), "East Flevoland | Water in 1950");
      T.eq("Netherlands 1930: a tap on the Noordoostpolder", await cardAt(1930, [5.75, 52.71]), "The Noordoostpolder | Water in 1930");
      T.eq("Netherlands 1820: a tap on Haarlem", await noteAt(1820, [4.64, 52.38]), "North Holland | In 1820: part of Holland, one province until 1840");
      T.eq("Netherlands 1960: a tap on Lelystad", await noteAt(1960, [5.47, 52.5]), "Flevoland | In 1960: part of the new IJsselmeer polders, run by the state (the Noordoostpolder was part of Overijssel 1962–1986)");
      T.eq("Netherlands 1900: a tap on the Haarlemmermeer", await noteAt(1900, [4.68, 52.29]), "North Holland | (no note)");
      T.check("Netherlands 1835: Limburg (Belgium's then) can't be tapped", (TL.bar.setYear(1835), !GG.debug.main.opts.isOpen(GG.debug.geo.byIso["NL-LI"])));
      T.check("Netherlands 1930: Flevoland (under water then) can't be tapped", (TL.bar.setYear(1930), !GG.debug.main.opts.isOpen(GG.debug.geo.byIso["NL-FL"])));
      await fits("Netherlands");
      TL.bar.setYear(2024);
    },
    // Switzerland's: the cantons joining; the Helvetic Republic one state (1798–1803); France's Geneva, Jura and Valais;
    // Bern with the Jura 1815–1979; and a parts timeline's flags (beside its caption, in the stop's own year)
    ch: async () => {
      T.eq("Switzerland 1353", await label("ch", 1353), "1353 Bern joins: the eight cantons");
      T.eq("Switzerland 1800: a tap on Zurich", await noteAt(1800, [8.6, 47.4]), "Zurich | In 1800: part of the Helvetic Republic, one state in place of the cantons");
      T.eq("Switzerland 1700: a tap on Basel-Landschaft", await noteAt(1700, [7.75, 47.46]), "Basel-Landschaft | In 1700: part of Basel, one canton until 1833");
      T.eq("Switzerland 1900: a tap on the Jura", await noteAt(1900, [7.3, 47.36]), "Jura | In 1900: part of Bern, which held the Jura from 1815 to 1979");
      T.check("Switzerland 1805: Geneva (France's then) can't be tapped", (TL.bar.setYear(1805), !GG.debug.main.opts.isOpen(GG.debug.geo.byIso["CH-GE"])));
      T.check("Switzerland 1700: Vaud (not yet a canton) can't be tapped", (TL.bar.setYear(1700), !GG.debug.main.opts.isOpen(GG.debug.geo.byIso["CH-VD"])));
      TL.bar.setYear(1798);
      T.check("Switzerland 1798: the Helvetic Republic's flag shows", !!$("tlLabel").querySelector('img[src$="hist/helvetic.webp"]'), $("tlLabel").innerHTML.slice(0, 160));
      TL.bar.setYear(1799);
      T.check("Switzerland 1799: no flag a year on", !$("tlLabel").querySelector("img"), $("tlLabel").innerHTML.slice(0, 160));
      await fits("Switzerland");
      TL.bar.setYear(1979);
    },
    // Malaysia's: a land timeline with its states forming (East Malaysia drawn in its own frame, nearer the peninsula: the
    // taps there are the map's own points), Singapore a piece (1963–1965), and federal territories carved out later
    my: async () => {
      T.eq("Malaysia 1963", await label("my", 1963), "1963 Malaya joins Singapore, Sabah and Sarawak as Malaysia; Brunei stays out");
      T.check("Malaysia's legend shows", !$("tlLegend").hidden && $("tlLegend").textContent === "Malaysia thenLost earlierToday", $("tlLegend").textContent);
      T.check("Malaysia 1963: Malaysia's flag shows", !!$("tlLabel").querySelector('img[src$="hist/my.webp"]'), $("tlLabel").innerHTML.slice(0, 160));
      T.eq("Malaysia 1964: a tap on Singapore", await cardAt(1964, [103.822, 1.36]), "Singapore | Part of Malaysia in 1964");
      T.eq("Malaysia 1970: a tap on Singapore", await cardAt(1970, [103.822, 1.36]), "Singapore | No longer part of Malaysia in 1970");
      T.eq("Malaysia 1950: a tap on Kuala Lumpur", await noteAt(1950, [101.691, 3.155]), "Kuala Lumpur | In 1950: part of Selangor");
      T.eq("Malaysia 1990: a tap on Putrajaya", await noteAt(1990, [101.703, 2.937]), "Putrajaya | In 1990: part of Selangor");
      T.eq("Malaysia 1970: a tap on Labuan", await noteAt(1970, [104.92, -1.678]), "Labuan | In 1970: part of Sabah");
      T.eq("Malaysia 1970: a tap on Sabah", await noteAt(1970, [106.471, -1.721]), "Sabah | (no note)");
      T.eq("Malaysia 1990: a tap on Labuan", await noteAt(1990, [104.92, -1.678]), "Labuan | (no note)");
      T.check("Malaysia 1950: Sarawak (a British colony then) can't be tapped", (TL.bar.setYear(1950), !GG.debug.main.opts.isOpen(GG.debug.geo.byIso["MY-13"])));
      T.check("Malaysia 1950: Sabah (North Borneo then) can't be tapped", (TL.bar.setYear(1950), !GG.debug.main.opts.isOpen(GG.debug.geo.byIso["MY-12"])));
      TL.bar.setYear(1957);
      T.check("Malaysia 1957: Malaya's flag shows", !!$("tlLabel").querySelector('img[src$="hist/malaya.webp"]'), $("tlLabel").innerHTML.slice(0, 160));
      TL.bar.setYear(1965);
      T.check("Malaysia 1965: Singapore's flag shows", !!$("tlLabel").querySelector('img[src$="hist/sg.webp"]'), $("tlLabel").innerHTML.slice(0, 160));
      await fits("Malaysia");
      TL.bar.setYear(2024);
    },
    // Indonesia's: a land timeline with its provinces forming (eight in 1945, 38 in 2022), West New Guinea Dutch, then
    // the UN's, then Indonesia's; and East Timor annexed without recognition, 1976–1999 (an annexation with an end)
    id: async () => {
      T.eq("Indonesia 1969", await label("id", 1969), "1969 In the \"Act of Free Choice\", 1,025 Papuans chosen by the army vote for Indonesian rule");
      T.check("Indonesia's legend shows", !$("tlLegend").hidden && $("tlLegend").textContent === "Indonesia thenLost earlierToday", $("tlLegend").textContent);
      {
        const tl = TL.bar.data.pieces.features.find(f => f.id === "tl");
        T.eq("Indonesia: East Timor annexed 1976–1999 only", [1975, 1976, 1998, 1999, 2010].map(y => GG.heldIn(tl, y) || "-").join(" "), "- annexed annexed lost lost");
      }
      T.eq("Indonesia 1980: a tap on East Timor", await cardAt(1980, [125.476, -8.893]), "East Timor | Annexed by Indonesia; most countries don't recognise it");
      T.eq("Indonesia 2005: a tap on East Timor", await cardAt(2005, [125.476, -8.893]), "East Timor | No longer held by Indonesia in 2005");
      T.eq("Indonesia 1946: a tap on Riau", await noteAt(1946, [101.803, 0.132]), "Riau | In 1946: part of Sumatra, one province until 1948");
      T.eq("Indonesia 1950: a tap on Riau", await noteAt(1950, [101.803, 0.132]), "Riau | In 1950: part of Central Sumatra (1948–1957)");
      T.eq("Indonesia 1957: a tap on Central Kalimantan", await noteAt(1957, [113.702, -1.781]), "Central Kalimantan | In 1957: part of South Kalimantan");
      T.eq("Indonesia 1950: a tap on Bali", await noteAt(1950, [115.209, -8.358]), "Bali | In 1950: part of the Lesser Sunda Islands (Nusa Tenggara from 1954), one province until 1958");
      T.eq("Indonesia 1965: a tap on Papua", await noteAt(1965, [137.928, -2.358]), "Papua | In 1965: part of West Irian, run by Indonesia until the Act of Free Choice (1969)");
      T.eq("Indonesia 2010: a tap on Highland Papua", await noteAt(2010, [139.618, -4.285]), "Highland Papua | In 2010: part of Papua (named West Irian until 1973, then Irian Jaya until 2002)");
      T.check("Indonesia 1950: Papua (Dutch then) can't be tapped", (TL.bar.setYear(1950), !GG.debug.main.opts.isOpen(GG.debug.geo.byIso["ID-PA"])));
      T.check("Indonesia 1962: Papua (the UN's then) can't be tapped", (TL.bar.setYear(1962), !GG.debug.main.opts.isOpen(GG.debug.geo.byIso["ID-PA"])));
      TL.bar.setYear(1945);
      T.check("Indonesia 1945: Indonesia's flag shows", !!$("tlLabel").querySelector('img[src$="hist/id.webp"]'), $("tlLabel").innerHTML.slice(0, 160));
      await fits("Indonesia");
      TL.bar.setYear(2024);
    },
    // Ethiopia's: a parts timeline, 1992–2023: the SNNPR one region until it split (Sidama 2020, South West 2021, South
    // and Central Ethiopia 2023), and Dire Dawa within Oromia until 1993
    et: async () => {
      const SNNPR = "part of the Southern Nations, Nationalities, and Peoples' Region (SNNPR), 1992–2023";
      T.eq("Ethiopia 2020", await label("et", 2020), "2020 Sidama becomes a region, after a referendum in November 2019");
      T.eq("Ethiopia 1992: a tap on Adama", await noteAt(1992, [39.27, 8.54]), "Oromia | In 1992: part of Oromia, which included Dire Dawa until 1993");
      T.eq("Ethiopia 1995: a tap on Adama", await noteAt(1995, [39.27, 8.54]), "Oromia | (no note)");
      T.eq("Ethiopia 1995: a tap on Hosaena", await noteAt(1995, [37.854, 7.55]), `Central Ethiopia | In 1995: ${SNNPR}`);
      T.eq("Ethiopia 2019: a tap on Yirgalem", await noteAt(2019, [38.41, 6.75]), `Sidama | In 2019: ${SNNPR}`);
      T.eq("Ethiopia 2020: a tap on Yirgalem", await noteAt(2020, [38.41, 6.75]), "Sidama | (no note)");
      T.eq("Ethiopia 2020: a tap on Bonga", await noteAt(2020, [36.233, 7.267]), `South West Ethiopia Peoples' | In 2020: ${SNNPR}`);
      T.eq("Ethiopia 2021: a tap on Bonga", await noteAt(2021, [36.233, 7.267]), "South West Ethiopia Peoples' | (no note)");
      T.eq("Ethiopia 2022: a tap on Wolaita Sodo", await noteAt(2022, [37.756, 6.856]), `South Ethiopia | In 2022: ${SNNPR}`);
      T.eq("Ethiopia 2023: a tap on Wolaita Sodo", await noteAt(2023, [37.756, 6.856]), "South Ethiopia | (no note)");
      await fits("Ethiopia");
      TL.bar.setYear(2023);
    },
    // the UAE's: a parts timeline, 1853–1972: the Trucial States, the UAE's forerunner (in the map's colour, each sheikhdom
    // a unit), Ras Al Khaimah apart from Sharjah 1869–1900 and from 1921, Fujairah apart from 1901, six emirates in 1971
    // (Ras Al Khaimah outside: grey, not tappable) and the seventh in 1972
    ae: async () => {
      T.eq("UAE 1971", await label("ae", 1971), "1971 British protection ends; on 2 December six emirates form the UAE");
      {
        const by = GG.debug.geo.byIso, open = id => GG.debug.main.opts.isOpen(by[id]);
        const SIX = ["AE-AZ", "AE-DU", "AE-SH", "AE-AJ", "AE-UQ", "AE-FU"];
        TL.bar.setYear(1960);
        T.check("UAE 1960: every sheikhdom can be tapped", SIX.concat("AE-RK").every(open));
        TL.bar.setYear(1971);
        T.check("UAE 1971: Ras Al Khaimah (not yet joined) can't be tapped", !open("AE-RK"));
        T.check("UAE 1971: the six founding emirates can", SIX.every(open), SIX.filter(id => !open(id)).join(", "));
        // a border between two emirates is drawn in a year when they're ruled apart
        const drawn = (y, a, b) => {
          TL.bar.setYear(y);
          const p = TL.bar.data.pairs.find(q => (q[0] === a && q[1] === b) || (q[0] === b && q[1] === a)), g = p[2];
          const first = JSON.stringify(g.type === "LineString" ? g.coordinates : g.coordinates[0]);
          return JSON.stringify(GG.debug.main.bordersOverride.coordinates).includes(first);
        };
        T.eq("UAE: the Ras Al Khaimah–Sharjah border in 1860, 1890, 1910 and 1930",
          [1860, 1890, 1910, 1930].map(y => (drawn(y, "AE-RK", "AE-SH") ? "yes" : "no")).join(" "), "no yes no yes");
        T.eq("UAE: the Fujairah–Sharjah border in 1890, 1901 and 1960",
          [1890, 1901, 1960].map(y => (drawn(y, "AE-FU", "AE-SH") ? "yes" : "no")).join(" "), "no yes yes");
        T.check("UAE 1971: Dubai and Sharjah keep their border as emirates of the UAE", drawn(1971, "AE-DU", "AE-SH"));
      }
      const TS = "one of the Trucial States";
      T.eq("UAE 1860: a tap on Ras Al Khaimah", await noteAt(1860, [55.98, 25.7]), `Ras Al Khaimah | In 1860: part of the sheikhdom of Sharjah, ${TS}`);
      T.eq("UAE 1890: a tap on Ras Al Khaimah", await noteAt(1890, [55.98, 25.7]), `Ras Al Khaimah | In 1890: part of the sheikhdom of Ras Al Khaimah, ${TS}`);
      T.eq("UAE 1910: a tap on Ras Al Khaimah", await noteAt(1910, [55.98, 25.7]), `Ras Al Khaimah | In 1910: part of the sheikhdom of Sharjah, ${TS}`);
      T.eq("UAE 1890: a tap on Fujairah", await noteAt(1890, [56.3, 25.4]), `Fujairah | In 1890: part of the sheikhdom of Sharjah, ${TS}`);
      T.eq("UAE 1950: a tap on Fujairah", await noteAt(1950, [56.3, 25.4]), "Fujairah | In 1950: part of the sheikhdom of Fujairah, free of Sharjah from 1901 (a Trucial State only from 1952)");
      T.eq("UAE 1900: a tap on Dubai", await noteAt(1900, [55.3, 25.1]), `Dubai | In 1900: part of the sheikhdom of Dubai, ${TS}`);
      T.eq("UAE 1971: a tap on Dubai", await noteAt(1971, [55.3, 25.1]), "Dubai | (no note)");
      T.eq("UAE 1972: a tap on Ras Al Khaimah", await noteAt(1972, [55.98, 25.7]), "Ras Al Khaimah | (no note)");
      for (const [y, f] of [[1892, "uk"], [1900, ""], [1968, "trucial"], [1971, "ae"]]) {
        TL.bar.setYear(y);
        const img = $("tlLabel").querySelector("img");
        T.check(`UAE ${y}: ${f ? `the flag ${f}` : "no flag"} beside the caption`, f ? !!img && img.getAttribute("src").endsWith(`hist/${f}.webp`) : !img, $("tlLabel").innerHTML.slice(0, 160));
      }
      await fits("UAE");
      TL.bar.setYear(1972);
    },
    // the Philippines': a parts timeline whose provinces (sub-parts) move between regions, 1972–2025: a border wherever
    // two neighbouring provinces were in different regions, and a region's card saying where its provinces were
    ph: async () => {
      T.eq("Philippines 1987", await label("ph", 1987), "1987 The Cordillera Administrative Region is formed from Ilocos and Cagayan Valley");
      {
        const t = TL.bar.data;
        T.eq("Philippines: 84 provinces in 18 regions", `${Object.keys(t.subs).length} in ${new Set(Object.values(t.subs).map(s => s.p)).size}`, "84 in 18");
        const drawn = (y, a, b) => {
          TL.bar.setYear(y);
          const p = t.subpairs.find(q => (q[0] === a && q[1] === b) || (q[0] === b && q[1] === a)); if (!p) return "no pair";
          const g = p[2], first = JSON.stringify(g.type === "LineString" ? g.coordinates : g.coordinates[0]);
          return JSON.stringify(GG.debug.main.bordersOverride.coordinates).includes(first) ? "yes" : "no";
        };
        T.eq("Philippines: Abra–Ilocos Sur in 1980 and 1990", [1980, 1990].map(y => drawn(y, "Abra", "Ilocos Sur")).join(" "), "no yes");
        T.eq("Philippines: Abra–Kalinga in 1980 and 1990", [1980, 1990].map(y => drawn(y, "Abra", "Kalinga")).join(" "), "yes no");
        T.eq("Philippines: Pangasinan–Tarlac in 1972 and 1973", [1972, 1973].map(y => drawn(y, "Pangasinan", "Tarlac")).join(" "), "no yes");
        T.eq("Philippines: Aurora–Quezon in 2001 and 2002", [2001, 2002].map(y => drawn(y, "Aurora", "Quezon")).join(" "), "no yes");
        T.eq("Philippines: Lanao del Norte–Lanao del Sur in 1972, 1980, 1990 and 2010",
          [1972, 1980, 1990, 2010].map(y => drawn(y, "Lanao del Norte", "Lanao del Sur")).join(" "), "no no yes yes");
        T.eq("Philippines: Sultan Kudarat–Cotabato in 1990, 1996 and 1999",
          [1990, 1996, 1999].map(y => drawn(y, "Sultan Kudarat", "Cotabato")).join(" "), "no yes no");
        T.eq("Philippines: Cotabato City–Maguindanao in 1980, 2010 and 2019",
          [1980, 2010, 2019].map(y => drawn(y, "Cotabato City", "Maguindanao")).join(" "), "no yes no");
        T.eq("Philippines: Negros Occidental–Negros Oriental in 2014, 2015, 2017 and 2024",
          [2014, 2015, 2017, 2024].map(y => drawn(y, "Negros Occidental", "Negros Oriental")).join(" "), "yes no yes no");
        TL.bar.setYear(1990);
        // (1990: Misamis Occidental and Lanao del Norte to Region IX, South Cotabato and Sarangani to XII, Surigao del Sur to
        // XI; drawn in today's Northern Mindanao, Soccsksargen and Caraga, so those light up; the Zamboanga Peninsula doesn't)
        const lit = ["PH-09", "PH-10", "PH-12", "PH-13", "PH-14", "PH-01"].filter(id => TL.bar.isNew(GG.debug.geo.byIso[id]));
        T.eq("Philippines 1990: the regions whose provinces moved light up", lit.join(" "), "PH-10 PH-12 PH-13");
      }
      T.eq("Philippines 1980: a tap on the Cordillera", await noteAt(1980, [120.8, 17.5]),
        "Cordillera | In 1980: Abra, Benguet and Mountain Province were in Region I (Ilocos); Apayao, Ifugao and Kalinga in Region II (Cagayan Valley)");
      T.eq("Philippines 1972: a tap on the Ilocos Region", await noteAt(1972, [120.4, 15.9]), "Ilocos Region | In 1972: Pangasinan was in Region III (Central Luzon)");
      T.eq("Philippines 1990: a tap on Central Luzon", await noteAt(1990, [121.6, 15.8]), "Central Luzon | In 1990: Aurora was in Region IV (Southern Tagalog)");
      T.eq("Philippines 1980: a tap on Calabarzon", await noteAt(1980, [121.6, 14.0]), "Calabarzon | In 1980: part of Region IV (Southern Tagalog)");
      T.eq("Philippines 1980: a tap on Northern Mindanao", await noteAt(1980, [123.9, 8.0]), "Northern Mindanao | In 1980: Lanao del Norte was in Region XII (Central Mindanao, Soccsksargen from 2001)");
      T.eq("Philippines 1996: a tap on Soccsksargen", await noteAt(1996, [124.85, 6.4]), "Soccsksargen | In 1996: Sultan Kudarat was in Region XI (Southern Mindanao, the Davao Region from 2001)");
      T.eq("Philippines 2010: a tap on Soccsksargen", await noteAt(2010, [124.85, 6.4]), "Soccsksargen | (no note)");
      T.eq("Philippines 2024: a tap on the Zamboanga Peninsula", await noteAt(2024, [121.0, 6.0]),
        "Zamboanga Peninsula | In 2024: Sulu was in no region (out of Bangsamoro by a Supreme Court ruling in September 2024, until July 2025)");
      await fits("Philippines");
      TL.bar.setYear(2025);
    },
    // Thailand's: the land Siam gave up, off its own map (a box); the country's name by the year (Siam until 1939: "was");
    // its vassal states, inside today's border and beyond it, with each span on a card under what the land was then (a
    // piece's "as" until its "as_to"); and the land Thailand held in the Second World War
    th: async () => {
      await T.start("explore", regs.th, "flat", "th"); await T.until(() => TL.bar.on, 8000);
      const thm = GG.debug.main, thk0 = thm.t.k;
      T.check("Thailand: the map may zoom out to the land Siam gave up", !!thm.crop && thm.crop.mask === false && thm.zoom.scaleExtent()[0] < thk0, `crop ${!!thm.crop}, min zoom ${thm.zoom.scaleExtent()[0]}, zoom ${thk0}`);
      TL.bar.setYear(1893); await T.W(900);
      T.eq("Thailand 1893", $("tlLabel").textContent, "1893 French gunboats force their way to Bangkok: Siam gives up Laos east of the Mekong");
      T.check("Thailand 1893: leaving today zooms out to it", thm.t.k < thk0 - 0.01, `${thk0} -> ${thm.t.k}`);
      T.check("Thailand 1893: the legend says Siam", !$("tlLegend").hidden && $("tlLegend").textContent === "Siam thenClaimedLost earlierToday", $("tlLegend").textContent);
      TL.bar.setYear(1950);
      T.check("Thailand 1950: the legend says Thailand", $("tlLegend").textContent === "Thailand thenClaimedLost earlierToday", $("tlLegend").textContent);
      const KORAT = [102.1, 15.0], CHIANGMAI = [98.98, 18.79], PATTANI = [101.436, 6.732], SATUN = [99.932, 6.918], TRAT = [102.555, 12.398];
      const SAINYABULI = [101.4, 19.2], BATTAMBANG = [103.2, 13.1], KEDAH = [100.6, 5.9], KENGTUNG = [99.6, 21.3];
      const INNER = "Battambang, Siem Reap and Sisophon (Inner Cambodia)", SHAN = "Kengtung and eastern Mongpan (the Shan States east of the Salween)";
      T.eq("Thailand 1880: a tap on Korat", await cardAt(1880, KORAT), "Nakhon Ratchasima | Part of Siam in 1880");
      T.eq("Thailand 1950: a tap on Korat", await cardAt(1950, KORAT), "Nakhon Ratchasima | Part of Thailand in 1950");
      T.eq("Thailand 1880: a tap on Chiang Mai", await cardAt(1880, CHIANGMAI), "Chiang Mai | A vassal state of Siam in 1880");
      T.eq("Thailand 1900: a tap on Chiang Mai", await cardAt(1900, CHIANGMAI), "Chiang Mai | Part of Siam in 1900");
      T.eq("Thailand 1900: a tap on Pattani", await cardAt(1900, PATTANI), "Pattani | A vassal state of Siam in 1900");
      T.eq("Thailand 1905: a tap on Pattani", await cardAt(1905, PATTANI), "Pattani | Part of Siam in 1905");
      T.eq("Thailand 1900: a tap on Satun", await cardAt(1900, SATUN), "Satun | Part of Kedah, a vassal state of Siam in 1900");
      T.eq("Thailand 1905: a tap on Trat", await cardAt(1905, TRAT), "Trat | No longer Siam's in 1905");
      T.eq("Thailand 1910: a tap on Trat", await cardAt(1910, TRAT), "Trat | Part of Siam in 1910");
      T.eq("Thailand 1880: a tap on the Sip Song Chau Tai", await cardAt(1880, [103.5, 21.6]), "The Sip Song Chau Tai (the Twelve Tai Lands) | Claimed by Siam in 1880");
      T.eq("Thailand 1880: the Sip Song Chau Tai, only claimed, is hatched", await drawnAt(1880, [103.5, 21.6]), "hatched");
      T.eq("Thailand 1880: Luang Prabang, a vassal state, isn't", await drawnAt(1880, [102.4, 20.2]), "solid");
      T.eq("Thailand 1880: a tap on Luang Prabang", await cardAt(1880, [102.4, 20.2]), "Luang Prabang and the north-east, east of the Mekong | A vassal state of Siam in 1880");
      T.eq("Thailand 1900: a tap on Vientiane", await cardAt(1900, [102.75, 18.45]), "Vientiane and the middle Mekong, east of the river | No longer Siam's in 1900");
      T.eq("Thailand 1900: a tap on Champasak west of the Mekong", await cardAt(1900, [105.75, 14.5]), "Champasak west of the Mekong, with Bassac | A vassal state of Siam in 1900");
      T.eq("Thailand 1900: a tap on Champasak east of it", await cardAt(1900, [106.3, 14.9]), "Champasak east of the Mekong | No longer a vassal state of Siam in 1900");
      T.eq("Thailand 1905: a tap on Battambang", await cardAt(1905, BATTAMBANG), `${INNER} | Part of Siam in 1905`);
      T.eq("Thailand 1920: a tap on Battambang", await cardAt(1920, BATTAMBANG), `${INNER} | No longer Siam's in 1920`);
      T.eq("Thailand 1942: a tap on Battambang", await cardAt(1942, BATTAMBANG), `${INNER} | Part of Thailand in 1942`);
      T.eq("Thailand 1950: a tap on Battambang", await cardAt(1950, BATTAMBANG), `${INNER} | No longer Thailand's in 1950`);
      T.eq("Thailand 1920: a tap on Sainyabuli", await cardAt(1920, SAINYABULI), "Sainyabuli, west of the Mekong | No longer a vassal state of Siam in 1920");
      T.eq("Thailand 1942: a tap on Sainyabuli", await cardAt(1942, SAINYABULI), "Sainyabuli, west of the Mekong | Part of Thailand in 1942");
      T.eq("Thailand 1900: a tap on Kedah", await cardAt(1900, KEDAH), "Kedah and Perlis | A vassal state of Siam in 1900");
      T.eq("Thailand 1930: a tap on Kedah", await cardAt(1930, KEDAH), "Kedah and Perlis | No longer a vassal state of Siam in 1930");
      T.eq("Thailand 1944: a tap on Kelantan", await cardAt(1944, [102.1, 5.3]), "Kelantan | Part of Thailand in 1944");
      T.eq("Thailand 1942: a tap on Kengtung", await cardAt(1942, KENGTUNG), `${SHAN} | Occupied by Thailand in 1942`);
      T.eq("Thailand 1944: a tap on Kengtung", await cardAt(1944, KENGTUNG), `${SHAN} | Part of Thailand in 1944`);
      T.eq("Thailand 1950: a tap on Kengtung", await cardAt(1950, KENGTUNG), `${SHAN} | No longer Thailand's in 1950`);
      {
        T.eq("Thailand 1900: Kengtung, never Siam's, can't be tapped", pieceAt(1900, KENGTUNG), "(none)");
        const sy = await rowsAt(1942, SAINYABULI);
        T.check("Thailand 1942: Sainyabuli's card: a vassal state 1867–1904, part of Thailand 1941–1946", /A vassal state of Siam\s*1867–1904/.test(sy) && /Part of Thailand\s*1941–1946/.test(sy), sy.slice(0, 160));
        const cm = await rowsAt(1950, CHIANGMAI);
        T.check("Thailand 1950: Chiang Mai's card: a vassal state to 1899, part of Siam to 1939, part of Thailand since", /A vassal state of Siam\s*1867–1899/.test(cm) && /Part of Siam\s*1899–1939/.test(cm) && /Part of Thailand\s*1939 to today/.test(cm), cm.slice(0, 160));
        const tr = await rowsAt(1950, TRAT);
        T.check("Thailand 1950: Trat's card: part of Siam 1867–1904 and 1907–1939", /Part of Siam\s*1867–1904, and 1907–1939/.test(tr), tr.slice(0, 160));
        // the flags beside the captions, of each stop's changes
        T.eq("Thailand 1867: Siam's and France's flags beside the caption", flagsAt(1867), "siam-1855.webp fr.webp");
        T.eq("Thailand 1909: Britain's flag", flagsAt(1909), "uk.webp");
        T.eq("Thailand 1941: Thailand's flag", flagsAt(1941), "th.webp");
        T.eq("Thailand 1893: no flag", flagsAt(1893), "");
        await fits("Thailand");
      }
      TL.bar.setYear(2024);
    },
    // Iran's: Persia's land beyond today's border (a box), its provinces forming from 1938 (a land timeline with parts,
    // as Mexico's), the country's name by the year (Persia until 1935), and land others held inside today's Iran
    ir: async () => {
      await T.start("explore", regs.ir, "flat", "ir"); await T.until(() => TL.bar.on, 8000);
      const irm = GG.debug.main, irk0 = irm.t.k;
      T.check("Iran: the map may zoom out to the land Persia held", !!irm.crop && irm.crop.mask === false && irm.zoom.scaleExtent()[0] < irk0, `crop ${!!irm.crop}, min zoom ${irm.zoom.scaleExtent()[0]}, zoom ${irk0}`);
      TL.bar.setYear(1828); await T.W(900);
      T.eq("Iran 1828", $("tlLabel").textContent, "1828 Persia cedes Erivan, Nakhchivan and Talysh to Russia (Treaty of Turkmenchay)");
      T.check("Iran 1828: leaving today zooms out to it", irm.t.k < irk0 - 0.01, `${irk0} -> ${irm.t.k}`);
      T.check("Iran 1828: the legend says Persia", !$("tlLegend").hidden && $("tlLegend").textContent === "Persia thenLost earlierNot yet a provinceToday", $("tlLegend").textContent);
      TL.bar.setYear(1950);
      T.check("Iran 1950: the legend says Iran", $("tlLegend").textContent === "Iran thenLost earlierNot yet a provinceToday", $("tlLegend").textContent);
      const BAGHDAD = [44.4, 33.3], TBILISI = [44.8, 41.7], GANJA = [46.36, 40.68], YEREVAN = [44.51, 40.18], LANKARAN = [48.75, 38.75];
      const HERAT = [62.2, 34.35], BAHRAIN = [50.55, 26.05], TABRIZ = [46.6, 38.0], ZANJAN = [48.5, 36.6];
      const GEO = "Kartli and Kakheti (eastern Georgia)";
      T.eq("Iran 1520: a tap on Baghdad", await cardAt(1520, BAGHDAD), "Baghdad and central Iraq | Part of Persia in 1520");
      T.eq("Iran 1600: a tap on Baghdad", await cardAt(1600, BAGHDAD), "Baghdad and central Iraq | No longer Persia's in 1600");
      T.eq("Iran 1630: a tap on Baghdad", await cardAt(1630, BAGHDAD), "Baghdad and central Iraq | Part of Persia in 1630");
      T.eq("Iran 1700: a tap on Tbilisi", await cardAt(1700, TBILISI), `${GEO} | A vassal of Persia in 1700`);
      T.eq("Iran 1760: a tap on Tbilisi", await cardAt(1760, TBILISI), `${GEO} | No longer a vassal of Persia in 1760`);
      T.eq("Iran 1800: a tap on Ganja", await cardAt(1800, GANJA), "Shirvan, Karabakh and Derbent | Part of Persia in 1800");
      T.eq("Iran 1820: a tap on Ganja", await cardAt(1820, GANJA), "Shirvan, Karabakh and Derbent | No longer Persia's in 1820");
      T.eq("Iran 1725: a tap on Yerevan", await cardAt(1725, YEREVAN), "Erivan and Nakhchivan | No longer Persia's in 1725");
      T.eq("Iran 1820: a tap on Yerevan", await cardAt(1820, YEREVAN), "Erivan and Nakhchivan | Part of Persia in 1820");
      T.eq("Iran 1830: a tap on Yerevan", await cardAt(1830, YEREVAN), "Erivan and Nakhchivan | No longer Persia's in 1830");
      T.eq("Iran 1820: a tap on Lankaran", await cardAt(1820, LANKARAN), "Talysh (Lankaran) | Part of Persia in 1820");
      T.eq("Iran 1856: a tap on Herat", await cardAt(1856, HERAT), "Herat | Part of Persia in 1856");
      T.eq("Iran 1950: a tap on Herat", await cardAt(1950, HERAT), "Herat | No longer Iran's in 1950");
      {
        T.eq("Iran 1650: Bahrain is Persia's", pieceAt(1650, BAHRAIN), "Bahrain");
        T.eq("Iran 1550: Bahrain, not Persia's yet, can't be tapped", pieceAt(1550, BAHRAIN), "(none)");
        T.eq("Iran 1505: Herat, not Persia's yet, can't be tapped", pieceAt(1505, HERAT), "(none)");
        const he = await rowsAt(1950, HERAT);
        T.check("Iran 1950: Herat's card: part of Persia four times, 1510 to 1857", /Part of Persia\s*1510–1588, and 1598–1717, and 1732–1747, and 1856–1857/.test(he), he.slice(0, 160));
        const ge = await rowsAt(1760, TBILISI);
        T.check("Iran 1760: Kartli and Kakheti's card: a vassal three times, 1510 to 1747", /A vassal of Persia\s*1510–1590, and 1606–1724, and 1735–1747/.test(ge), ge.slice(0, 160));
        // the provinces inside today's border: what each was part of then
        // (a province others held then, or a governorate, can't be tapped, as Mexico's Yucatán can't be in 1845)
        const shut = (y, id) => (TL.bar.setYear(y), !GG.debug.main.opts.isOpen(GG.debug.geo.byIso[id]));
        T.check("Iran 1725: Isfahan (the Hotaki Afghans' then) can't be tapped", shut(1725, "IR-04"));
        T.check("Iran 1725: Gilan (Russia's then) can't be tapped", shut(1725, "IR-19"));
        T.check("Iran 1595: Kermanshah (the Ottomans' then) can't be tapped", shut(1595, "IR-17"));
        T.check("Iran 1550: Hormozgan (the Kingdom of Hormuz then) can't be tapped", shut(1550, "IR-23"));
        T.check("Iran 1970: Zanjan (a governorate then) can't be tapped", shut(1970, "IR-11"));
        T.check("Iran 1950: Zanjan (in the First Province then) can be tapped", !shut(1950, "IR-11"));
        T.eq("Iran 1725: a tap on Yazd, still Persia's", await noteAt(1725, [55.0, 32.3]), "Yazd | In 1725: part of Persia");
        T.eq("Iran 1800: a tap on East Azerbaijan", await noteAt(1800, TABRIZ), "East Azerbaijan | In 1800: part of Persia");
        T.eq("Iran 1950: a tap on East Azerbaijan", await noteAt(1950, TABRIZ), "East Azerbaijan | In 1950: part of Azerbaijan, one province in 1946–1958");
        T.eq("Iran 1950: a tap on Zanjan", await noteAt(1950, ZANJAN), "Zanjan | In 1950: part of the First Province (Gilan from 1960)");
        T.eq("Iran 1990: a tap on Qom", await noteAt(1990, [50.9, 34.6]), "Qom | In 1990: part of Tehran province");
        T.eq("Iran 2015: a tap on Tehran", await noteAt(2015, [51.5, 35.6]), "Tehran | (no note)");
        // the flags beside the captions
        T.eq("Iran 1501: the Safavids' first flag", flagsAt(1501), "safavid-1501.webp");
        T.eq("Iran 1736: Nader Shah's flag", flagsAt(1736), "afsharid.webp");
        T.eq("Iran 1935: Iran's flag of 1933", flagsAt(1935), "ir-1933.webp");
        T.eq("Iran 1938: no flag", flagsAt(1938), "");
        await fits("Iran");
      }
      TL.bar.setYear(2024);
    },
    // Peru's: the land it lost or only claimed lies off its own map (a box); what it only claimed is hatched, on the map
    // and in the legend; Tacna comes back in two parts; and some land was held for a few months of one year (1829)
    pe: async () => {
      await T.start("explore", regs.pe, "flat", "pe"); await T.until(() => TL.bar.on, 8000);
      const pem = GG.debug.main, pek0 = pem.t.k;
      T.check("Peru: the map may zoom out to the land it lost", !!pem.crop && pem.crop.mask === false && pem.zoom.scaleExtent()[0] < pek0, `crop ${!!pem.crop}, min zoom ${pem.zoom.scaleExtent()[0]}, zoom ${pek0}`);
      TL.bar.setYear(1879); await T.W(900);
      T.eq("Peru 1879", $("tlLabel").textContent, "1879 The War of the Pacific: Chile takes Tarapacá, Peru's nitrate desert");
      T.check("Peru 1879: leaving today zooms out to it", pem.t.k < pek0 - 0.01, `${pek0} -> ${pem.t.k}`);
      T.check("Peru's legend shows claimed land", !$("tlLegend").hidden && $("tlLegend").textContent === "Peru thenClaimedLost earlierToday", $("tlLegend").textContent);
      const CUSCO = [-72.0, -13.2], MADRE = [-70.2, -12.0], ACRE = [-70.5, -9.0], CAQUETA = [-72.0, -1.6], LETICIA = [-69.9, -3.4];
      const TACNA = [-70.25, -17.95], TARATA = [-70.0, -17.55], ARICA = [-69.6, -18.6], IQUIQUE = [-69.6, -20.2], MACHALA = [-79.8, -3.5], LOJA = [-79.6, -4.0];
      const PUTUMAYO = "Between the Caquetá and the Putumayo", CORRIDOR = "Leticia and its corridor to the Amazon";
      T.eq("Peru 1821: Cusco, still Spain's, can't be tapped", pieceAt(1821, CUSCO), "(none)");
      T.eq("Peru 1824: a tap on Cusco", await cardAt(1824, CUSCO), "Cusco | Part of Peru in 1824");
      T.eq("Peru 1829: a tap on Loja", await cardAt(1829, LOJA), "Guayaquil and Loja | Held by Peru's forces in 1829");
      T.eq("Peru 1830: a tap on Loja", await cardAt(1830, LOJA), "Guayaquil and Loja | No longer held by Peru's forces in 1830");
      T.eq("Peru 1870: a tap on Acre", await cardAt(1870, ACRE), "Acre | Claimed by Peru in 1870");
      T.eq("Peru 1910: a tap on Acre", await cardAt(1910, ACRE), "Acre | No longer claimed by Peru in 1910");
      T.eq("Peru 1870: a tap north of the Putumayo", await cardAt(1870, CAQUETA), `${PUTUMAYO} | Claimed by Peru in 1870`);
      T.eq("Peru 1870: a tap on Madre de Dios", await cardAt(1870, MADRE), "Madre de Dios | Claimed by Peru in 1870");
      T.eq("Peru 1950: a tap on Madre de Dios", await cardAt(1950, MADRE), "Madre de Dios | Part of Peru in 1950");
      T.eq("Peru 1870: a tap on Arica", await cardAt(1870, ARICA), "Arica | Part of Peru in 1870");
      T.eq("Peru 1900: a tap on Tarapacá", await cardAt(1900, IQUIQUE), "Tarapacá (Iquique) | No longer Peru's in 1900");
      T.eq("Peru 1900: a tap on Tarata", await cardAt(1900, TARATA), "Tarata | No longer Peru's in 1900");
      T.eq("Peru 1927: a tap on Tarata, given back in 1925", await cardAt(1927, TARATA), "Tarata | Part of Peru in 1927");
      T.eq("Peru 1927: a tap on Tacna", await cardAt(1927, TACNA), "Tacna | No longer Peru's in 1927");
      T.eq("Peru 1950: a tap on Tacna, given back in 1929", await cardAt(1950, TACNA), "Tacna | Part of Peru in 1950");
      T.eq("Peru 1931: a tap on Leticia", await cardAt(1931, LETICIA), `${CORRIDOR} | No longer held by Peru in 1931`);
      T.eq("Peru 1932: a tap on Leticia", await cardAt(1932, LETICIA), `${CORRIDOR} | Held by Peru in 1932`);
      T.eq("Peru 1941: a tap on El Oro", await cardAt(1941, MACHALA), "El Oro (Machala) | Held by Peru's forces in 1941");
      T.eq("Peru 1870: Acre, only claimed, is hatched", await drawnAt(1870, ACRE), "hatched");
      T.eq("Peru 1910: Acre, given up, isn't", await drawnAt(1910, ACRE), "solid");
      T.eq("Peru 1870: Madre de Dios, only claimed, is hatched", await drawnAt(1870, MADRE), "hatched");
      T.eq("Peru 1950: Madre de Dios, Peru's since 1909, isn't", await drawnAt(1950, MADRE), "solid");
      {
        const callao = TL.bar.data.pieces.features.find(f => f.id === "pecal");
        T.eq("Peru: Callao's fortress was Spain's again in 1824–1825", [1821, 1823, 1824, 1825, 1826, 2024].map(y => GG.heldIn(callao, y)).join(" "), "held held lost lost held held");
        const el = await rowsAt(1941, MACHALA);
        T.check("Peru 1941: El Oro's card: held in 1829, and in 1941–1942", /Held by Peru's forces\s*1829, and 1941–1942/.test(el), el.slice(0, 160));
        const le = await rowsAt(1932, LETICIA);
        T.check("Peru 1932: Leticia's card: held to 1930, and in 1932–1933", /Held by Peru\s*1822–1930, and 1932–1933/.test(le), le.slice(0, 160));
        const ma = await rowsAt(1950, MADRE);
        T.check("Peru 1950: Madre de Dios's card: claimed to 1909, Peru's since", /Claimed by Peru\s*1824–1909/.test(ma) && /Part of Peru\s*1909 to today/.test(ma) && /Gained from/.test(ma), ma.slice(0, 160));
        const ac = await rowsAt(1870, ACRE);
        T.check("Peru 1870: Acre's card explains the claim, not what it was gained from", /The claim/.test(ac) && !/Gained from/.test(ac), ac.slice(0, 160));
        // the flags beside the captions
        T.eq("Peru's flags beside the captions", [1821, 1826, 1929].map(flagsAt).join(" "), "pe-1820.webp pe-1825.webp pe-1884.webp");
        T.eq("its neighbours'", [1829, 1836, 1879, 1930, 1941].map(flagsAt).join(" "), "co-1821.webp pe-bol.webp cl.webp co.webp ec-1900.webp");
        T.eq("Peru 1909: no flag", flagsAt(1909), "");
        await fits("Peru");
      }
      TL.bar.setYear(2024);
    },
    // Denmark's: the lands that had the same king in a second colour (Norway, Iceland, the duchies), as far off as Iceland
    dk: async () => {
      await T.start("explore", regs.dk, "flat", "dk"); await T.until(() => TL.bar.on, 8000);
      const dkm = GG.debug.main, k0 = dkm.t.k, NORWAY = [9.0, 61.0], ICELAND = [-18.5, 64.9], TONDER = [9.2, 55.0], BORNHOLM = [11.57, 57.0], GREENLAND = [-22.6, 70.8];
      TL.bar.setYear(1700); await T.W(900);
      T.check("Denmark 1700: leaving today zooms out to Norway and Iceland", dkm.t.k < k0 / 3, `${k0} -> ${dkm.t.k}`);
      const px = ll => { const p = T.screenOf(ll); return [...dkm.ctx.getImageData(Math.round(p[0] * dkm.dpr), Math.round(p[1] * dkm.dpr), 1, 1).data].slice(0, 3).join(); };
      T.eq("Denmark 1700: the sea is one colour, near Denmark and off Iceland", px([-10.0, 66.0]), px([4.5, 56.5]));
      T.eq("Denmark's legend shows both colours", $("tlLegend").textContent, "Denmark thenAlso ruled by its kingLost earlierToday");
      T.check("Denmark 1700: Norway is in the second colour, Denmark isn't", px(NORWAY) !== px([9.0, 56.2]), px(NORWAY));
      T.eq("Denmark 1700: a tap on Norway", await cardAt(1700, NORWAY), "Norway | In union with Denmark in 1700");
      T.eq("Denmark 1850: a tap on Norway", await cardAt(1850, NORWAY), "Norway | No longer in union with Denmark in 1850");
      T.eq("Denmark 1659: a tap on Bornholm", await cardAt(1659, BORNHOLM), "Bornholm | No longer Denmark's in 1659");
      T.eq("Denmark 1700: a tap on Bornholm", await cardAt(1700, BORNHOLM), "Bornholm | Part of Denmark in 1700");
      T.eq("Denmark 1700: a tap on Skåne", await cardAt(1700, [13.5, 55.8]), "Skåne and Blekinge | No longer Denmark's in 1700");
      T.eq("Denmark 1700: a tap on North Schleswig", await cardAt(1700, TONDER), "North Schleswig (Sønderjylland) | A duchy under Denmark's king in 1700");
      T.eq("Denmark 1900: a tap on North Schleswig", await cardAt(1900, TONDER), "North Schleswig (Sønderjylland) | No longer a duchy under Denmark's king in 1900");
      T.eq("Denmark 1930: a tap on North Schleswig", await cardAt(1930, TONDER), "North Schleswig (Sønderjylland) | Part of Denmark in 1930");
      T.eq("Denmark 1950: a tap on Iceland", await cardAt(1950, ICELAND), "Iceland | No longer ruled by Denmark's king in 1950");
      const gr = await rowsAt(1960, GREENLAND);
      T.check("Denmark 1960: Greenland's card: a colony to 1953, part of Denmark since", /A Danish colony\s*1721–1953/.test(gr) && /Part of Denmark\s*1953 to today/.test(gr), gr.slice(0, 160));
      T.eq("Denmark 1700: Greenland, not yet a colony, can't be tapped", pieceAt(1700, GREENLAND), "(none)");
      T.eq("Denmark's flags beside the captions", [1640, 1918, 1940, 1944].map(flagsAt).join(" "), "dk.webp is.webp de-1935.webp is.webp");
      await fits("Denmark"); TL.bar.setYear(2024);
    },
    // Sweden's: its Baltic empire, and Norway in union with it (a second colour)
    se: async () => {
      T.eq("Sweden 1658", await label("se", 1658), "1658 Sweden at its largest, after Denmark–Norway cedes Skåne, Bohuslän and more"); await T.W(600);
      const TROND = [11.5, 63.8], JAMTLAND = [14.5, 63.2], STETTIN = [14.5, 53.6], LIVONIA = "Livonia, with Riga", TNR = "Trøndelag, Nordmøre and Romsdal";
      T.eq("Sweden's legend shows both colours", $("tlLegend").textContent, "Sweden thenIn union with SwedenLost earlierToday");
      T.eq("Sweden 1700: a tap on Riga's land", await cardAt(1700, [25.5, 57.3]), `${LIVONIA} | Part of Sweden in 1700`);
      T.eq("Sweden 1730: a tap on Riga's land", await cardAt(1730, [25.5, 57.3]), `${LIVONIA} | No longer Sweden's in 1730`);
      T.eq("Sweden 1650: a tap on Finland", await cardAt(1650, [25.5, 62.5]), "Finland and Åland | Part of Sweden in 1650");
      T.eq("Sweden 1659: a tap on Trøndelag", await cardAt(1659, TROND), `${TNR} | Part of Sweden in 1659`);
      T.eq("Sweden 1700: a tap on Trøndelag", await cardAt(1700, TROND), `${TNR} | No longer Sweden's in 1700`);
      T.eq("Sweden 1850: a tap on Trøndelag", await cardAt(1850, TROND), `${TNR} | In union with Sweden in 1850`);
      T.eq("Sweden 1920: a tap on Norway", await cardAt(1920, [9.0, 61.0]), "Norway | No longer in union with Sweden in 1920");
      T.eq("Sweden 1750: a tap on Stettin", await cardAt(1750, STETTIN), "Stettin (Szczecin), Usedom and Wolin | No longer Sweden's in 1750");
      T.eq("Sweden 1630: Jämtland, Norway's then, isn't Sweden's land", pieceAt(1630, JAMTLAND), "(none)");
      T.eq("Sweden 1650: Jämtland is", pieceAt(1650, JAMTLAND), "Jämtland and Härjedalen");
      T.eq("Sweden's flags beside the captions", [1814, 1844, 1905].map(flagsAt).join(" "), "no-1814.webp se-1844.webp no-1844.webp se.webp no.webp");
      await fits("Sweden"); TL.bar.setYear(2024);
    },
    no: async () => {
      T.eq("Norway 1658", await label("no", 1658), "1658 Sweden takes Bohuslän and Trøndelag too, and cuts Norway in two"); await T.W(600);
      const TROND = [11.5, 63.8], TNR = "Trøndelag, Nordmøre and Romsdal", KAUTOKEINO = [23.3, 69.0], KIRKENES = [29.7, 69.6], JANMAYEN = [-8.5, 71.0];
      T.eq("Norway's legend", $("tlLegend").textContent, "Norway thenLost earlierToday");
      T.eq("Norway 1659: a tap on Trøndelag", await cardAt(1659, TROND), `${TNR} | No longer Norway's in 1659`);
      T.eq("Norway 1700: a tap on Trøndelag", await cardAt(1700, TROND), `${TNR} | Part of Norway in 1700`);
      T.eq("Norway 1650: a tap on Bohuslän", await cardAt(1650, [11.7, 58.4]), "Bohuslän | Part of Norway in 1650");
      T.eq("Norway 1700: a tap on Jämtland", await cardAt(1700, [14.5, 63.2]), "Jämtland and Härjedalen | No longer Norway's in 1700");
      T.eq("Norway 1950: a tap near Oslo", await cardAt(1950, [10.7, 60.3]), "The old Kingdom of Norway | Part of Norway in 1950");
      T.eq("Norway: inner Finnmark from 1751", [1750, 1751].map(y => pieceAt(y, KAUTOKEINO)).join(" / "), "(none) / Inner Finnmark: Kautokeino and Karasjok");
      T.eq("Norway: Sør-Varanger from 1826", [1825, 1826].map(y => pieceAt(y, KIRKENES)).join(" / "), "(none) / Sør-Varanger");
      T.eq("Norway: Jan Mayen from 1930", [1929, 1930].map(y => pieceAt(y, JANMAYEN)).join(" / "), "(none) / Jan Mayen");
      T.eq("Norway's flags beside the captions", [1814, 1844, 1905, 1940].map(flagsAt).join(" "), "no-1814.webp no-1844.webp no.webp de-1935.webp");
      await fits("Norway"); TL.bar.setYear(2024);
    },
    // Finland's: Karelia lost, retaken and lost again; land its army held in war in a second colour
    fi: async () => {
      T.eq("Finland 1941", await label("fi", 1941), "1941 Beside Germany, Finland retakes Karelia and occupies land beyond it"); await T.W(600);
      const VYBORG = [28.9, 60.75], REPOLA = [31.0, 63.3], EAST = [33.5, 62.5], PORKKALA = [24.4, 60.1], KARELIA = "Finnish Karelia, with Vyborg (Viipuri)";
      T.eq("Finland's legend shows both colours", $("tlLegend").textContent, "Finland thenHeld in war, not annexedLost earlierToday");
      T.eq("Finland 1900: a tap on Vyborg", await cardAt(1900, VYBORG), `${KARELIA} | Part of Finland in 1900`);
      T.eq("Finland 1940: a tap on Vyborg", await cardAt(1940, VYBORG), `${KARELIA} | No longer Finland's in 1940`);
      T.eq("Finland 1942: a tap on Vyborg", await cardAt(1942, VYBORG), `${KARELIA} | Part of Finland in 1942`);
      T.eq("Finland 1950: a tap on Vyborg", await cardAt(1950, VYBORG), `${KARELIA} | No longer Finland's in 1950`);
      T.eq("Finland 1810: Vyborg, still Russia's own, can't be tapped", pieceAt(1810, VYBORG), "(none)");
      T.eq("Finland 1919: a tap on Repola", await cardAt(1919, REPOLA), "Repola and Porajärvi | Held by Finland in 1919");
      T.eq("Finland 1942: a tap on East Karelia", await cardAt(1942, EAST), "East Karelia | Occupied by Finland in 1942");
      T.eq("Finland 1950: a tap on East Karelia", await cardAt(1950, EAST), "East Karelia | No longer occupied by Finland in 1950");
      T.eq("Finland 1950: a tap on Porkkala, a Soviet base", await cardAt(1950, PORKKALA), "Porkkala | No longer Finland's in 1950");
      T.eq("Finland 1960: a tap on Porkkala", await cardAt(1960, PORKKALA), "Porkkala | Part of Finland in 1960");
      T.eq("Finland 1930: a tap on Petsamo", await cardAt(1930, [30.5, 69.2]), "Petsamo (Pechenga) | Part of Finland in 1930");
      T.eq("Finland's flags beside the captions", [1918, 1939].map(flagsAt).join(" "), "fi.webp fi.webp su-1936.webp");
      await fits("Finland"); TL.bar.setYear(2024);
    },
    // Romania's: gained in 1918, lost to three neighbours in 1940; Transnistria, held in war, in a second colour
    ro: async () => {
      T.eq("Romania 1940", await label("ro", 1940), "1940 In one summer Romania loses a third of its land, to three neighbours"); await T.W(600);
      const CLUJ = [23.6, 46.8], IZMAIL = [28.9, 45.6], TRANS = [29.9, 47.5], NT = "Northern Transylvania", SB = "Southern Bessarabia";
      T.eq("Romania's legend shows both colours", $("tlLegend").textContent, "Romania thenHeld in war, not annexedLost earlierToday");
      T.eq("Romania 1930: a tap on Cluj", await cardAt(1930, CLUJ), `${NT} | Part of Romania in 1930`);
      T.eq("Romania 1942: a tap on Cluj", await cardAt(1942, CLUJ), `${NT} | No longer Romania's in 1942`);
      T.eq("Romania 1950: a tap on Cluj", await cardAt(1950, CLUJ), `${NT} | Part of Romania in 1950`);
      T.eq("Romania 1900: Cluj, Hungary's then, isn't Romania's land", pieceAt(1900, CLUJ), "(none)");
      T.eq("Romania 1870: a tap on southern Bessarabia", await cardAt(1870, IZMAIL), `${SB} | Part of Romania in 1870`);
      T.eq("Romania 1900: a tap on southern Bessarabia", await cardAt(1900, IZMAIL), `${SB} | No longer Romania's in 1900`);
      T.eq("Romania 1942: a tap on Chișinău's land", await cardAt(1942, [28.6, 47.2]), "Bessarabia | Part of Romania in 1942");
      T.eq("Romania 1942: a tap on Transnistria", await cardAt(1942, TRANS), "Transnistria | Occupied by Romania in 1942");
      T.eq("Romania 1950: a tap on Southern Dobruja", await cardAt(1950, [27.7, 43.7]), "Southern Dobruja | No longer Romania's in 1950");
      T.eq("Romania: Northern Dobruja from 1878", [1877, 1878].map(y => pieceAt(y, [28.3, 44.4])).join(" / "), "(none) / Northern Dobruja");
      T.eq("Romania's flags beside the captions", [1881, 1989, 2007].map(flagsAt).join(" "), "ro.webp ro-1965.webp ro.webp");
      await fits("Romania"); TL.bar.setYear(2024);
    },
    // Bulgaria's: San Stefano's promise (hatched, for 1878 only), Eastern Rumelia, the lands won and lost, and those only held in war
    bg: async () => {
      T.eq("Bulgaria 1885", await label("bg", 1885), "1885 Eastern Rumelia joins; Serbia attacks, and is beaten"); await T.W(600);
      const PLOVDIV = [24.7, 42.15], DOBRUJA = [27.3, 43.7], SKOPJE = [21.4, 41.6], SD = "Southern Dobruja", VM = "Vardar Macedonia: Skopje, Bitola and Ohrid";
      T.eq("Bulgaria's legend", $("tlLegend").textContent, "Bulgaria thenPromised in March 1878Held in warLost earlierToday");
      T.eq("Bulgaria 1878: a tap on Plovdiv", await cardAt(1878, PLOVDIV), "The Bulgaria promised at San Stefano | Promised to Bulgaria in 1878");
      T.eq("Bulgaria 1878: San Stefano's land is hatched", await drawnAt(1878, PLOVDIV), "hatched");
      T.eq("Bulgaria 1880: Plovdiv isn't Bulgaria's land", pieceAt(1880, PLOVDIV), "(none)");
      T.eq("Bulgaria 1890: a tap on Plovdiv", await cardAt(1890, PLOVDIV), "Eastern Rumelia | Part of Bulgaria in 1890");
      T.eq("Bulgaria 1900: a tap on Southern Dobruja", await cardAt(1900, DOBRUJA), `${SD} | Part of Bulgaria in 1900`);
      T.eq("Bulgaria 1914: a tap on Southern Dobruja", await cardAt(1914, DOBRUJA), `${SD} | No longer Bulgaria's in 1914`);
      T.eq("Bulgaria 1917: a tap on Southern Dobruja", await cardAt(1917, DOBRUJA), `${SD} | Held in war in 1917`);
      T.eq("Bulgaria 1950: a tap on Southern Dobruja", await cardAt(1950, DOBRUJA), `${SD} | Part of Bulgaria in 1950`);
      T.eq("Bulgaria 1942: a tap on Skopje", await cardAt(1942, SKOPJE), `${VM} | Held in war in 1942`);
      T.eq("Bulgaria 1950: a tap on Skopje", await cardAt(1950, SKOPJE), `${VM} | No longer held in war in 1950`);
      T.eq("Bulgaria 1925: a tap on Western Thrace", await cardAt(1925, [25.4, 41.1]), "Western Thrace | No longer Bulgaria's in 1925");
      T.eq("Bulgaria 1912: a tap on Pirin Macedonia", await cardAt(1912, [23.1, 41.9]), "Pirin Macedonia (Blagoevgrad) | Part of Bulgaria in 1912");
      T.eq("Bulgaria's flags beside the captions", [1879, 2007].map(flagsAt).join(" "), "bg-1879.webp bg-1879.webp");
      await fits("Bulgaria"); TL.bar.setYear(2024);
    },
    // Serbia's: the uprisings, the years in Yugoslavia (a second colour), and Kosovo, claimed (hatched) from 2008
    rs: async () => {
      T.eq("Serbia 1815", await label("rs", 1815), "1815 A second uprising, under Miloš Obrenović, wins self-rule under the sultan"); await T.W(600);
      const BELGRADE = [20.9, 44.1], PRIZREN = [21.2, 42.6], PEJA = [20.3, 42.65], BACKA = [20.0, 45.5], PB = "The Pashalik of Belgrade";
      T.eq("Serbia's legend", $("tlLegend").textContent, "Serbia thenIn YugoslaviaClaimedLost earlierToday");
      T.eq("Serbia 1805: a tap on Belgrade's land", await cardAt(1805, BELGRADE), `${PB} | Part of Serbia in 1805`);
      T.eq("Serbia 1814: a tap on Belgrade's land", await cardAt(1814, BELGRADE), `${PB} | No longer Serbia's in 1814`);
      T.eq("Serbia 1950: a tap on Belgrade's land", await cardAt(1950, BELGRADE), `${PB} | In Yugoslavia in 1950`);
      T.eq("Serbia 2010: a tap on Belgrade's land", await cardAt(2010, BELGRADE), `${PB} | Part of Serbia in 2010`);
      T.eq("Serbia 1890: a tap on Niš", await cardAt(1890, [21.9, 43.3]), "Niš, Pirot, Leskovac and Vranje | Part of Serbia in 1890");
      T.eq("Serbia 1870: Niš, still Ottoman, isn't Serbia's land", pieceAt(1870, [21.9, 43.3]), "(none)");
      T.eq("Serbia 1914: a tap on eastern Kosovo", await cardAt(1914, PRIZREN), "Eastern Kosovo, with Prizren | Part of Serbia in 1914");
      T.eq("Serbia 2000: a tap on eastern Kosovo", await cardAt(2000, PRIZREN), "Eastern Kosovo, with Prizren | In Yugoslavia in 2000");
      T.eq("Serbia 2010: a tap on Kosovo", await cardAt(2010, PRIZREN), "Kosovo | Claimed by Serbia in 2010");
      T.eq("Serbia 2010: Kosovo is hatched", await drawnAt(2010, PRIZREN), "hatched");
      T.eq("Serbia 1914: Peja was Montenegro's", pieceAt(1914, PEJA), "(none)");
      T.eq("Serbia 1950: Skopje is no longer Serbia's", await cardAt(1950, [21.5, 41.6]), "Vardar Macedonia: Skopje, Bitola and Ohrid | No longer Serbia's in 1950");
      T.eq("Serbia: Vojvodina from 1918", [1914, 1925].map(y => pieceAt(y, BACKA)).join(" / "), "(none) / Vojvodina: Bačka, the Banat and Syrmia");
      T.eq("Serbia's flags beside the captions", [1882, 1918, 1945, 2006].map(flagsAt).join(" "), "rs-civil.webp yu-1918.webp yu-1946.webp rs.webp");
      await fits("Serbia"); TL.bar.setYear(2024);
    },
    // France's: Napoleon's gains, Alsace lost twice, the occupation of 1940-1944 and the Saar in colours of their own
    fr: async () => {
      T.eq("France 1812", await label("fr", 1812), "1812 The empire at its widest: 130 departments, and Catalonia on paper"); await T.W(600);
      const STRAS = [7.55, 48.5], AVIGNON = [5.1, 43.95], BARCA = [2.0, 41.7], SAVOY = [6.0, 45.55], TENDE = [7.59, 44.09], SAAR = [6.95, 49.35], GRENOBLE = [5.8, 45.1], LYON = [4.7, 45.7], LILLE = [3.1, 50.5];
      const AM = "Alsace and Moselle", BLL = "Belgium, Liège and Luxembourg", TB = "Tende, La Brigue and the upper valleys", DP = "Dauphiné and Provence";
      T.eq("France's legend shows its colours, and claimed land", $("tlLegend").textContent, "France thenOccupied, 1940–1944Run by FranceClaimedLost earlierToday");
      T.eq("France 1800: a tap on Brussels's land", await cardAt(1800, [4.4, 50.8]), `${BLL} | Part of France in 1800`);
      T.eq("France 1820: a tap on Brussels's land", await cardAt(1820, [4.4, 50.8]), `${BLL} | No longer France's in 1820`);
      T.eq("France 1812: a tap on Hamburg's land", await cardAt(1812, [9.8, 53.4]), "The North Sea coast | Part of France in 1812");
      T.eq("France 1812: a tap on Catalonia", await cardAt(1812, BARCA), "Catalonia | Claimed by France in 1812");
      T.eq("France 1812: Catalonia is hatched", await drawnAt(1812, BARCA), "hatched");
      T.eq("France 1795: a tap on Corsica, under Britain's king", await cardAt(1795, [9.0, 42.1]), "Corsica | No longer France's in 1795");
      T.eq("France 1880: a tap on Alsace", await cardAt(1880, STRAS), `${AM} | No longer France's in 1880`);
      T.eq("France 1920: a tap on Alsace", await cardAt(1920, STRAS), `${AM} | Part of France in 1920`);
      T.eq("France 1942: a tap on Alsace", await cardAt(1942, STRAS), `${AM} | No longer France's in 1942`);
      T.eq("France 1950: a tap on Alsace", await cardAt(1950, STRAS), `${AM} | Part of France in 1950`);
      T.eq("France 1941: a tap on the north", await cardAt(1941, LILLE), "Northern and western France | Occupied by Germany in 1941");
      T.eq("France 1941: a tap on Lyon's land, run from Vichy", await cardAt(1941, LYON), "Central and southern France | Part of France in 1941");
      T.eq("France 1942: a tap on Grenoble's land", await cardAt(1942, GRENOBLE), `${DP} | Occupied by Italy, then Germany in 1942`);
      T.eq("France 1950: a tap on Grenoble's land", await cardAt(1950, GRENOBLE), `${DP} | Part of France in 1950`);
      T.eq("France 1830: a tap on Savoy", await cardAt(1830, SAVOY), "Western Savoy | No longer France's in 1830");
      T.eq("France 1870: a tap on Savoy", await cardAt(1870, SAVOY), "Western Savoy | Part of France in 1870");
      T.eq("France 1946: a tap on Tende, still Italy's", await cardAt(1946, TENDE), `${TB} | No longer France's in 1946`);
      T.eq("France 1947: a tap on Tende", await cardAt(1947, TENDE), `${TB} | Part of France in 1947`);
      T.eq("France 1950: a tap on the Saar", await cardAt(1950, SAAR), "Saarbrücken | Under French protection in 1950");
      T.eq("France 1960: a tap on the Saar", await cardAt(1960, SAAR), "Saarbrücken | No longer under French protection in 1960");
      T.eq("France: Avignon from 1791", [1790, 1791].map(y => pieceAt(y, AVIGNON)).join(" / "), "(none) / Avignon and the Comtat Venaissin");
      T.eq("France's flags beside the captions", [1789, 1791, 1794, 1814, 1830].map(flagsAt).join(" "), "fr-1789.webp fr-1790.webp fr.webp fr-1814.webp fr.webp");
      await fits("France"); TL.bar.setYear(2024);
    },
    // Kenya's seven regions of 1963, which became provinces, and the 47 counties of 2013
    ke: async () => {
      T.eq("Kenya 1964", await label("ke", 1964), "1964 A republic. The regions soon lose their powers, and become provinces");
      T.eq("Kenya: Garissa in 1963", await noteAt(1963, [39.65, -0.45]), "Garissa | In 1963: part of North Eastern Province (one of the seven regions of 1963)");
      T.eq("Kenya: Eldoret's county in 2008", await noteAt(2008, [35.27, 0.52]), "Uasin Gishu | In 2008: part of Rift Valley Province (one of the seven regions of 1963)");
      T.eq("Kenya: Garissa in 2013", await noteAt(2013, [39.65, -0.45]), "Garissa | (no note)");
      T.eq("Kenya: Nairobi in 1963", await noteAt(1963, [36.82, -1.29]), "Nairobi | (no note)");
      await fits("Kenya"); TL.bar.setYear(2013);
    },
    // Paraguay's: the war of 1864-1870 and the Chaco, land it only claimed (hatched) and land its army held for a while
    py: async () => {
      await T.start("explore", regs.py, "flat", "py"); await T.until(() => TL.bar.on, 8000);
      const pym = GG.debug.main, pyk0 = pym.t.k;
      T.check("Paraguay: the map may zoom out to the land it claimed", !!pym.crop && pym.crop.mask === false && pym.zoom.scaleExtent()[0] < pyk0, `crop ${!!pym.crop}, min zoom ${pym.zoom.scaleExtent()[0]}, zoom ${pyk0}`);
      TL.bar.setYear(1864); await T.W(900);
      T.eq("Paraguay 1864", $("tlLabel").textContent, "1864 After Brazil invades Uruguay, Paraguay seizes a Brazilian ship, and invades Mato Grosso");
      T.check("Paraguay 1864: leaving today zooms out to it", pym.t.k < pyk0 - 0.01, `${pyk0} -> ${pym.t.k}`);
      T.check("Paraguay's legend shows claimed land", !$("tlLegend").hidden && $("tlLegend").textContent === "Paraguay thenClaimedLost earlierToday", $("tlLegend").textContent);
      const CONCEPCION = [-57.2, -23.1], HAYES = [-58.6, -23.6], BOQUERON = [-61.0, -21.8], APA = [-55.2, -22.9], FORMOSA = [-60.0, -24.8];
      const CANDELARIA = [-55.65, -27.42], MISIONES = [-54.4, -26.8], CORUMBA = [-57.4, -19.8], MIRANDA = [-56.3, -20.3], CORRIENTES = [-58.6, -28.1], PARAPETI = [-62.7, -20.8];
      const BANK = "Candelaria, on the Paraná's left bank", RIVERS = "Between the Apa, Blanco and Ivinhema rivers";
      T.eq("Paraguay 1811: a tap on Concepción", await cardAt(1811, CONCEPCION), "Concepción | Part of Paraguay in 1811");
      T.eq("Paraguay 1820: a tap on Candelaria, lost in 1815", await cardAt(1820, CANDELARIA), `${BANK} | No longer held by Paraguay in 1820`);
      T.eq("Paraguay 1825: a tap on Candelaria, taken back in 1821", await cardAt(1825, CANDELARIA), `${BANK} | Held by Paraguay in 1825`);
      T.eq("Paraguay 1850: a tap on Presidente Hayes", await cardAt(1850, HAYES), "Presidente Hayes | Claimed by Paraguay in 1850");
      T.eq("Paraguay 1900: a tap on Presidente Hayes", await cardAt(1900, HAYES), "Presidente Hayes | Part of Paraguay in 1900");
      T.eq("Paraguay 1900: a tap on Boquerón", await cardAt(1900, BOQUERON), "Boquerón | Claimed by Paraguay in 1900");
      T.eq("Paraguay 1936: a tap on Boquerón", await cardAt(1936, BOQUERON), "Boquerón | Part of Paraguay in 1936");
      T.eq("Paraguay 1850: a tap north of the Apa", await cardAt(1850, APA), `${RIVERS} | Claimed by Paraguay in 1850`);
      T.eq("Paraguay 1880: a tap north of the Apa", await cardAt(1880, APA), `${RIVERS} | No longer claimed by Paraguay in 1880`);
      T.eq("Paraguay 1865: a tap on Miranda", await cardAt(1865, MIRANDA), "Miranda, Nioaque and Coxim | Held by Paraguay's army in 1865");
      T.eq("Paraguay 1866: a tap on Corrientes", await cardAt(1866, CORRIENTES), "Corrientes, along the Paraná | No longer held by Paraguay's army in 1866");
      T.eq("Paraguay 1936: a tap on Bolivia's Chaco", await cardAt(1936, PARAPETI), "Bolivia's Chaco, up to the Parapetí river | Held by Paraguay's army in 1936");
      T.eq("Paraguay 1830: inland Misiones, not yet claimed, can't be tapped", pieceAt(1830, MISIONES), "(none)");
      T.eq("Paraguay 1864: Mato Grosso away from the river, not yet invaded, can't be tapped", pieceAt(1864, MIRANDA), "(none)");
      T.eq("Paraguay 1900: Boquerón, only claimed, is hatched", await drawnAt(1900, BOQUERON), "hatched");
      T.eq("Paraguay 1936: Boquerón, won in the war, isn't", await drawnAt(1936, BOQUERON), "solid");
      T.eq("Paraguay 1870: Formosa, only claimed, is hatched", await drawnAt(1870, FORMOSA), "hatched");
      T.eq("Paraguay 1880: Formosa, given up, isn't", await drawnAt(1880, FORMOSA), "solid");
      {
        const held = (id, ys) => { const f = TL.bar.data.pieces.features.find(p => p.id === id); return ys.map(y => GG.heldIn(f, y) || "no").join(" "); };
        T.eq("Paraguay: Candelaria, held three times", held("candelaria", [1811, 1815, 1821, 1832, 1834, 1864, 1865]), "held lost held lost held held lost");
        T.eq("Paraguay: Corumbá, held in the war", held("corumba", [1863, 1864, 1867, 1868]), "no held held lost");
        T.eq("Paraguay: Corrientes, held in 1865 only", held("corrientes", [1864, 1865, 1866]), "no held lost");
        T.eq("Paraguay: Bolivia's Chaco, given back in 1938", held("parapeti", [1934, 1935, 1937, 1938]), "no held held lost");
        T.eq("Paraguay 1866: Corumbá is still its army's", pieceAt(1866, CORUMBA), "Corumbá and the upper Paraguay river");
        const ca = await rowsAt(1825, CANDELARIA);
        T.check("Paraguay 1825: Candelaria's card: its three spans", /Held by Paraguay\s*1811–1815, and 1821–1832, and 1834–1865/.test(ca), ca.slice(0, 160));
        const ha = await rowsAt(1900, HAYES);
        T.check("Paraguay 1900: Presidente Hayes's card: claimed to 1879, Paraguay's since", /Claimed by Paraguay\s*1811–1879/.test(ha) && /Part of Paraguay\s*1879 to today/.test(ha) && /Gained from/.test(ha), ha.slice(0, 160));
        const fo = await rowsAt(1850, FORMOSA);
        T.check("Paraguay 1850: Formosa's card explains the claim, not what it was gained from", /The claim/.test(fo) && !/Gained from/.test(fo), fo.slice(0, 160));
        // the flags beside the captions
        T.eq("Paraguay's flags beside the captions", [1811, 1813, 1842].map(flagsAt).join(" "), "py-1811.webp py-1813.webp py-1842.webp");
        T.eq("its neighbours'", [1864, 1865, 1932].map(flagsAt).join(" "), "br-1853.webp ar-1861.webp uy.webp bo.webp");
        T.eq("Paraguay 1870: no flag", flagsAt(1870), "");
        await fits("Paraguay");
      }
      TL.bar.setYear(2024);
    },
  };

  // this page's: the longest first, each to the page with the least so far (seconds, about: a tap is just over one)
  const secs = it => 9 + 1.2 * (String(OWN[it.map] || "").match(/await (noteAt|cardAt|rowsAt|label)\(/g) || []).length;
  const load = Array(parts).fill(0), mine = [];
  items.filter(i => i.kind !== "story").sort((a, b) => secs(b) - secs(a) || (a.id < b.id ? -1 : 1)).forEach(it => {
    const k = load.indexOf(Math.min(...load)); load[k] += secs(it);
    if (only.length ? asked(it) : k === part - 1) mine.push(it);
  });
  if (only.length) T.eq("the timelines asked for are there", mine.length, only.length);
  T.info(`part ${part} of ${parts}: ${mine.map(i => i.id).join(", ")}`);

  // ---------- each of this page's timelines on its map ----------
  for (const it of mine) {
    const t = await TL.load(it.id);
    await T.start("explore", regs[it.map], "flat", it.map);
    await T.until(() => !$("timeline").hidden && TL.bar.on, 8000);
    if (!T.check(`${it.id}: its bar shows on its map`, !$("timeline").hidden && TL.bar.data && TL.bar.data.id === it.id)) continue;
    const years = TL.bar.stepYears();
    let said = 0, worst = 0, worstY = years[0];
    for (const y of years) {
      TL.bar.setYear(y);
      const a = performance.now(); GG.debug.main.draw(); const ms = performance.now() - a;
      if (ms > worst) { worst = ms; worstY = y; }
      if ($("tlLabel").textContent.includes(t.kind === "land" && y >= t.max ? "Today" : String(y))) said++;
    }
    // the slowest stop timed again, best of 3 (one slow frame can be the machine, not the map: the quick set runs three
    // pages at a time, and Russia's slowest stop took 38 ms alone but up to 119 ms beside two other pages)
    TL.bar.setYear(worstY);
    for (let k = 0; k < 3; k++) { const a = performance.now(); GG.debug.main.draw(); worst = Math.min(worst, performance.now() - a); }
    T.check(`${it.id}: each of its ${years.length} stops draws and says its year`, said === years.length, `${said} of ${years.length}`);
    T.check(`${it.id}: no stop takes 50 ms to draw`, worst < 50, `${worst.toFixed(1)} ms at ${worstY}, best of 3`);
    if (t.parts) { // (a parts timeline, or a land timeline with its parts forming too: Mexico's)
      const geo = GG.debug.geo;
      TL.bar.setYear(t.min);
      const notYet = geo.countries.filter(c => TL.bar.hides(c));
      // (as many as its data has not formed, or in another country, at the start: none in Nigeria's, all of whose
      // states began in its north or south)
      const unitAt = (ch, y) => { let u = null; for (const [a, v] of ch) { if (a <= y) u = v; else break; } return u; };
      const not = ch => { const u = unitAt(ch, t.min); return u === null || u === "#sea" || u[0] === "~"; }, subs = Object.values(t.subs || {});
      const cut = [...new Set(subs.map(s => s.p))]; // (parts in pieces: not formed while none of their pieces is)
      const expect = Object.values(t.parts).filter(not).length + cut.filter(p => subs.every(s => s.p !== p || not(s.ch))).length;
      T.check(`${it.id}: at ${t.min} the parts not formed yet can't be tapped`, notYet.length === expect && notYet.every(c => !GG.debug.main.opts.isOpen(c)), `${notYet.length} hidden, ${expect} expected`);
      TL.bar.setYear(t.max);
      T.check(`${it.id}: at ${t.max} every part is open again`, geo.countries.every(c => !TL.bar.hides(c)));
    }
    // ‹ › and Play
    TL.bar.setYear(t.min);
    $("tlNext").click(); await T.W(150);
    const y1 = +$("tlRange").value;
    $("tlPrev").click(); await T.W(150);
    T.check(`${it.id}: › and ‹ step to the next and back`, y1 > t.min && +$("tlRange").value === t.min, `${y1}, ${$("tlRange").value}`);
    $("tlPlay").click(); await T.until(() => +$("tlRange").value > y1, 12000);
    const played = +$("tlRange").value;
    $("tlPlay").click(); await T.W(150);
    T.check(`${it.id}: Play moves on and pauses`, played > y1 && $("tlPlay").textContent === "▶", `${played}`);
    TL.bar.setYear(t.max);
    if (OWN[it.map]) await OWN[it.map]();
  }

  // leaving Learning mode closes the bar
  await T.start("find", "world", "flat", "world");
  T.check("a game has no timeline bar", $("timeline").hidden && !TL.bar.on);
  T.check("…nor a timeline's crop (Bolivia's, Iran's)", !GG.debug.main.crop);
});
