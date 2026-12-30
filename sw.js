// Keeps the app working offline. Bump CACHE when releasing a new version, or installed phones keep the old files,
// and run tools/make_manifest.py (the files' fingerprints, so an update downloads only what changed; tests/run.py
// checks they're up to date).
const CACHE = "gaia-quest-v137";
const RELIEF_SINCE = 91; // (see activate)
const SHELL = [
  "./", "index.html", "terms.html", "credits.html", "manifest.webmanifest", "css/app.css",
  "js/splash.js", "js/names.js", "js/stats.js", "js/geo.js", "js/glraster.js", "js/mapview.js", "js/quakes-live.js", "js/earth.js", "js/pangea.js", "js/timelines.js", "js/app.js", "js/photoview.js", "js/history.js", "js/timemachine.js", "js/whatshappening.js", "js/tmgames.js", "js/tutorial.js", "js/tutorials.js",
  "media/Learning_mode_clip.webm", "media/Learning_mode_clip.mp4", "media/Learning_mode_clip.jpg",
  "media/Learning_mode_clip_light.webm", "media/Learning_mode_clip_light.mp4", "media/Learning_mode_clip_light.jpg",
  "vendor/d3.min.js", "vendor/topojson-client.min.js", "vendor/d3-geo-projection.min.js",
  "data/world-50m.json", "data/world-110m.json", "data/countries.json", "data/relief.jpg",
  "data/us-states.json", "data/states.json", "data/lakes.json", "data/world-small.json", "data/world-mid.json", "data/tribal-us.json",
  // the timelines of the maps above (js/timelines.js); the stories and the other timelines are kept as they're viewed
  "data/timelines/index.json", "data/timelines/us.json", "data/timelines/au.json", "data/timelines/br.json", "data/timelines/ru.json",
  "data/ca-provinces.json", "data/provinces.json", "data/tribal-ca.json",
  "data/uk-historic.json", "data/uk-ceremonial.json", "data/uk-nations.json", "data/uk-nations-info.json", "data/in-states.json", "data/in-parts.json",
  "data/cn-provinces.json", "data/cn-parts.json", "data/ru-regions.json", "data/ru-parts.json", "data/au-states.json", "data/au-parts.json", "data/tribal-au.json", "data/mx-states.json", "data/mx-parts.json", "data/tribal-mx.json", "data/br-states.json", "data/br-parts.json", "data/tribal-br.json", "data/de-states.json", "data/de-parts.json", "data/jp-states.json", "data/jp-parts.json", "data/fr-states.json", "data/fr-parts.json", "data/it-states.json", "data/it-parts.json", "data/es-states.json", "data/es-parts.json", "data/esp-states.json", "data/esp-parts.json", "data/ng-states.json", "data/ng-parts.json", "data/ar-states.json", "data/ar-parts.json", "data/at-states.json", "data/at-parts.json", "data/cz-states.json", "data/cz-parts.json", "data/pl-states.json", "data/pl-parts.json", "data/nl-states.json", "data/nl-parts.json", "data/be-states.json", "data/be-parts.json", "data/ber-states.json", "data/ber-parts.json", "data/se-states.json", "data/se-parts.json", "data/za-states.json", "data/za-parts.json", "data/nz-states.json", "data/nz-parts.json", "data/pt-states.json", "data/pt-parts.json", "data/co-states.json", "data/co-parts.json", "data/ch-states.json", "data/ch-parts.json", "data/cl-states.json", "data/cl-parts.json", "data/my-states.json", "data/my-parts.json", "data/kr-states.json", "data/kr-parts.json", "data/pe-states.json", "data/pe-parts.json", "data/eg-states.json", "data/eg-parts.json", "data/ee-states.json", "data/ee-parts.json", "data/lt-states.json", "data/lt-parts.json", "data/lv-states.json", "data/lv-parts.json", "data/is-states.json", "data/is-parts.json", "data/dk-states.json", "data/dk-parts.json", "data/fi-states.json", "data/fi-parts.json", "data/no-states.json", "data/no-parts.json", "data/hu-states.json", "data/hu-parts.json", "data/ro-states.json", "data/ro-parts.json", "data/gr-states.json", "data/gr-parts.json", "data/ua-states.json", "data/ua-parts.json", "data/tr-states.json", "data/tr-parts.json", "data/pk-states.json", "data/pk-parts.json", "data/th-states.json", "data/th-parts.json", "data/vn-states.json", "data/vn-parts.json", "data/ph-states.json", "data/ph-parts.json", "data/id-states.json", "data/id-parts.json", "data/sa-states.json", "data/sa-parts.json", "data/ir-states.json", "data/ir-parts.json", "data/et-states.json", "data/et-parts.json", "data/ke-states.json", "data/ke-parts.json", "data/ma-states.json", "data/ma-parts.json", "data/sk-states.json", "data/sk-parts.json", "data/si-states.json", "data/si-parts.json", "data/bg-states.json", "data/bg-parts.json", "data/hr-states.json", "data/hr-parts.json", "data/rs-states.json", "data/rs-parts.json", "data/uy-states.json", "data/uy-parts.json", "data/bo-states.json", "data/bo-parts.json", "data/cu-states.json", "data/cu-parts.json", "data/ec-states.json", "data/ec-parts.json", "data/ve-states.json", "data/ve-parts.json", "data/lk-states.json", "data/lk-parts.json", "data/bd-states.json", "data/bd-parts.json", "data/np-states.json", "data/np-parts.json", "data/uz-states.json", "data/uz-parts.json", "data/kz-states.json", "data/kz-parts.json", "data/tn-states.json", "data/tn-parts.json", "data/gh-states.json", "data/gh-parts.json", "data/tz-states.json", "data/tz-parts.json", "data/cd-states.json", "data/cd-parts.json", "data/dz-states.json", "data/dz-parts.json", "data/by-states.json", "data/by-parts.json", "data/mk-states.json", "data/mk-parts.json", "data/al-states.json", "data/al-parts.json", "data/md-states.json", "data/md-parts.json", "data/ba-states.json", "data/ba-parts.json", "data/am-states.json", "data/am-parts.json", "data/jo-states.json", "data/jo-parts.json", "data/ge-states.json", "data/ge-parts.json", "data/az-states.json", "data/az-parts.json", "data/iq-states.json", "data/iq-parts.json", "data/ae-states.json", "data/ae-parts.json", "data/om-states.json", "data/om-parts.json", "data/cr-states.json", "data/cr-parts.json", "data/hn-states.json", "data/hn-parts.json", "data/gt-states.json", "data/gt-parts.json", "data/do-states.json", "data/do-parts.json", "data/pa-states.json", "data/pa-parts.json", "data/mz-states.json", "data/mz-parts.json", "data/mn-states.json", "data/mn-parts.json", "data/ci-states.json", "data/ci-parts.json", "data/mm-states.json", "data/mm-parts.json", "data/ug-states.json", "data/ug-parts.json", "data/zm-states.json", "data/zm-parts.json", "data/sn-states.json", "data/sn-parts.json", "data/cm-states.json", "data/cm-parts.json", "data/mg-states.json", "data/mg-parts.json", "data/ao-states.json", "data/ao-parts.json", "data/kg-states.json", "data/kg-parts.json", "data/kh-states.json", "data/kh-parts.json", "data/la-states.json", "data/la-parts.json", "data/af-states.json", "data/af-parts.json", "data/tw-states.json", "data/tw-parts.json", "data/sv-states.json", "data/sv-parts.json", "data/ht-states.json", "data/ht-parts.json", "data/py-states.json", "data/py-parts.json", "data/ni-states.json", "data/ni-parts.json", "data/pg-states.json", "data/pg-parts.json", "data/na-states.json", "data/na-parts.json", "data/zw-states.json", "data/zw-parts.json", "data/rw-states.json", "data/rw-parts.json", "data/sd-states.json", "data/sd-parts.json", "data/ml-states.json", "data/ml-parts.json", "data/mr-states.json", "data/mr-parts.json", "data/ne-states.json", "data/ne-parts.json", "data/ly-states.json", "data/ly-parts.json", "data/td-states.json", "data/td-parts.json", "data/bf-states.json", "data/bf-parts.json", "data/tg-states.json", "data/tg-parts.json", "data/bj-states.json", "data/bj-parts.json", "data/lr-states.json", "data/lr-parts.json", "data/gm-states.json", "data/gm-parts.json", "data/gw-states.json", "data/gw-parts.json", "data/gn-states.json", "data/gn-parts.json", "data/sl-states.json", "data/sl-parts.json", "data/ga-states.json", "data/ga-parts.json", "data/gq-states.json", "data/gq-parts.json", "data/cg-states.json", "data/cg-parts.json", "data/cf-states.json", "data/cf-parts.json", "data/bi-states.json", "data/bi-parts.json", "data/dj-states.json", "data/dj-parts.json", "data/er-states.json", "data/er-parts.json", "data/mw-states.json", "data/mw-parts.json", "data/ss-states.json", "data/ss-parts.json", "data/so-states.json", "data/so-parts.json", "data/sz-states.json", "data/sz-parts.json", "data/ls-states.json", "data/ls-parts.json", "data/bw-states.json", "data/bw-parts.json", "data/st-states.json", "data/st-parts.json", "data/km-states.json", "data/km-parts.json", "data/cv-states.json", "data/cv-parts.json", "data/mu-states.json", "data/mu-parts.json", "data/sc-states.json", "data/sc-parts.json", "data/kw-states.json", "data/kw-parts.json", "data/lb-states.json", "data/lb-parts.json", "data/sy-states.json", "data/sy-parts.json", "data/ye-states.json", "data/ye-parts.json", "data/il-states.json", "data/il-parts.json", "data/ps-states.json", "data/ps-parts.json", "data/bt-states.json", "data/bt-parts.json", "data/tl-states.json", "data/tl-parts.json", "data/tj-states.json", "data/tj-parts.json", "data/tm-states.json", "data/tm-parts.json", "data/kp-states.json", "data/kp-parts.json", "data/lu-states.json", "data/lu-parts.json", "data/mt-states.json", "data/mt-parts.json", "data/me-states.json", "data/me-parts.json", "data/xk-states.json", "data/xk-parts.json", "data/cy-states.json", "data/cy-parts.json", "data/li-states.json", "data/li-parts.json", "data/ad-states.json", "data/ad-parts.json", "data/sm-states.json", "data/sm-parts.json", "data/bh-states.json", "data/bh-parts.json", "data/qa-states.json", "data/qa-parts.json", "data/bn-states.json", "data/bn-parts.json", "data/sg-states.json", "data/sg-parts.json", "data/mv-states.json", "data/mv-parts.json", "data/mc-states.json", "data/mc-parts.json", "data/va-states.json", "data/va-parts.json", "data/sr-states.json", "data/sr-parts.json", "data/gy-states.json", "data/gy-parts.json", "data/bz-states.json", "data/bz-parts.json", "data/jm-states.json", "data/jm-parts.json", "data/tt-states.json", "data/tt-parts.json", "data/bs-states.json", "data/bs-parts.json", "data/bb-states.json", "data/bb-parts.json", "data/gd-states.json", "data/gd-parts.json", "data/dm-states.json", "data/dm-parts.json", "data/lc-states.json", "data/lc-parts.json", "data/vc-states.json", "data/vc-parts.json", "data/kn-states.json", "data/kn-parts.json", "data/ag-states.json", "data/ag-parts.json", "data/ws-states.json", "data/ws-parts.json", "data/to-states.json", "data/to-parts.json", "data/vu-states.json", "data/vu-parts.json", "data/sb-states.json", "data/sb-parts.json", "data/fj-states.json", "data/fj-parts.json", "data/nr-states.json", "data/nr-parts.json", "data/tv-states.json", "data/tv-parts.json", "data/pw-states.json", "data/pw-parts.json", "data/fm-states.json", "data/fm-parts.json", "data/mh-states.json", "data/mh-parts.json", "data/ki-states.json", "data/ki-parts.json", "data/disputes.json", "data/earth/plates.json", "data/earth/boundaries.json", "data/earth/features.json", "data/earth/ring.json", "data/earth/volcanoes.json", "data/earth/seas.json", "data/earth/straits.json", "data/earth/hotspots.json", "data/earth/currents.json", "data/earth/winds.json", "data/earth/quakes.json", "data/earth/ranges.json", "data/earth/places.json", "data/earth/craters.json", "data/earth/seafloor.png", "data/earth/climate.png", "data/earth/rivers.json", "data/earth/storms.json", "data/earth/drain/world.jpg", "data/earth/drain/1/index.json", "data/earth/depth.png", "data/earth/level.png", "data/earth/ice.json", "data/earth/seaice/index.json", "data/earth/seaice/2026.json", "data/earth/vnotes/21.json", "data/earth/vnotes/22.json", "data/earth/vnotes/23.json", "data/earth/vnotes/24.json", "data/earth/vnotes/25.json", "data/earth/vnotes/26.json", "data/earth/vnotes/27.json", "data/earth/vnotes/28.json", "data/earth/vnotes/29.json", "data/earth/vnotes/30.json", "data/earth/vnotes/31.json", "data/earth/vnotes/32.json", "data/earth/vnotes/33.json", "data/earth/vnotes/34.json", "data/earth/vnotes/35.json", "data/earth/vnotes/36.json", "data/earth/vnotes/37.json", "data/earth/vnotes/38.json", "data/earth/vnotes/39.json", "data/airport-sets.json", "data/people.json", "data/battles.json", "data/wrecks.json", "data/lakes-game.json", "data/seas-game.json", "data/islands-game.json", "data/islands-land.json", "data/regions-game.json", "data/straits-game.json", "data/rivers-game.json", "data/landmarks.json", "data/hist-countries.json",
  "fonts/barlow-400-latin.woff2", "fonts/barlow-400-latin-ext.woff2", "fonts/barlow-400-vietnamese.woff2", "fonts/barlow-500-latin.woff2", "fonts/barlow-500-latin-ext.woff2", "fonts/barlow-500-vietnamese.woff2", "fonts/barlow-600-latin.woff2", "fonts/barlow-600-latin-ext.woff2", "fonts/barlow-600-vietnamese.woff2",
  "fonts/barlow-semi-condensed-600-latin.woff2", "fonts/barlow-semi-condensed-600-latin-ext.woff2", "fonts/barlow-semi-condensed-600-vietnamese.woff2", "fonts/barlow-semi-condensed-700-latin.woff2", "fonts/barlow-semi-condensed-700-latin-ext.woff2", "fonts/barlow-semi-condensed-700-vietnamese.woff2",
  "fonts/gq-bengali.woff", "fonts/gq-chinese.woff", "fonts/gq-hangul.woff", "fonts/gq-arabic.woff", "fonts/gq-tifinagh.woff", "fonts/gq-ethiopic.woff", "fonts/gq-thai.woff", "fonts/gq-greek.woff", "fonts/gq-cyrillic.woff", "fonts/gq-japanese.woff", "fonts/gq-chinese-tc.woff", "fonts/gq-devanagari.woff", "fonts/gq-gujarati.woff", "fonts/gq-gurmukhi.woff", "fonts/gq-kannada.woff", "fonts/gq-malayalam.woff", "fonts/gq-oriya.woff", "fonts/gq-tamil.woff", "fonts/gq-sinhala.woff", "fonts/gq-armenian.woff", "fonts/gq-georgian.woff", "fonts/gq-myanmar.woff", "fonts/gq-khmer.woff", "fonts/gq-lao.woff", "fonts/gq-hebrew.woff", "fonts/gq-tibetan.woff", "fonts/gq-thaana.woff", "fonts/gq-telugu.woff", "data/counties-historic.json", "data/counties-ceremonial.json",
  "icons/icon-192.png", "icons/icon-512.png", "icons/icon-maskable-192.png", "icons/icon-maskable-512.png", "icons/apple-touch-icon.png",
];

// The Learning clip in just the format this browser plays, when the page knows (sw.js?clip=webm or mp4: index.html);
// the other is never asked for. Both themes, as the theme can change offline. With no clip given, both formats.
const CLIP = new URLSearchParams(location.search).get("clip");
const PRECACHE = SHELL.filter(f => !(CLIP && /^media\/Learning_mode_clip.*\.(webm|mp4)$/.test(f) && !f.endsWith("." + CLIP)));

// checked with the server: the browser's own copy of a file can be up to 10 minutes old after a release, so it's used only
// if the server says it's still the latest (a file the page itself has just loaded, as on the first visit, isn't
// downloaded a second time; "reload" did that, about 1.5 MB)
const fresh = url => new Request(url, { cache: "no-cache" });

// a file's fingerprint: the start of its SHA-256, as tools/make_manifest.py writes them into sw-manifest.json
async function fingerprint(res) {
  const h = new Uint8Array(await crypto.subtle.digest("SHA-256", await res.clone().arrayBuffer()));
  return Array.from(h.slice(0, 8), b => b.toString(16).padStart(2, "0")).join("");
}
// Puts these files into the new cache. On an update, a file whose copy already on the phone (in the old version's
// cache) has the new version's fingerprint is copied across; only the rest are downloaded (all of them on the first
// install, or if the manifest doesn't load). The copy's own bytes are checked, so a stale copy is never kept.
async function addAll(cache, urls, manifest) {
  const get = [];
  let i = 0;
  const worker = async () => {
    while (i < urls.length) {
      const u = urls[i++], want = manifest && manifest[u], old = want && await caches.match(u);
      if (old && old.ok && await fingerprint(old) === want) await cache.put(u, old);
      else get.push(u);
    }
  };
  await Promise.all([1, 2, 3, 4, 5, 6].map(worker));
  await cache.addAll(get.map(fresh));
}
// The files the phone kept as they were viewed, beyond the install (detail tiles, other flags, portraits, Earth mode's
// notes): an update copies across each one that hasn't changed (its fingerprint is the new version's), so they still
// work offline; a changed one is dropped, and downloaded when it's next viewed. (Not the terrain tiles: activate, below,
// keeps them. Nor the install's own files: it has fetched or copied them already, or left them out on purpose, like the
// other clip format.)
async function keepViewed(cache, manifest) {
  const base = new URL("./", location).pathname, listed = new Set(SHELL);
  const have = new Set((await cache.keys()).map(r => r.url.split("?")[0]));
  for (const k of await caches.keys()) {
    if (k === CACHE) continue;
    const old = await caches.open(k);
    for (const req of await old.keys()) {
      const url = new URL(req.url), key = url.origin + url.pathname;
      const rel = url.origin === location.origin && url.pathname.startsWith(base) ? url.pathname.slice(base.length) : null;
      const want = rel && !listed.has(rel) && manifest[rel];
      if (!want || have.has(key)) continue;
      const res = await old.match(req);
      if (res && res.ok && await fingerprint(res) === want) { await cache.put(req, res); have.add(key); }
    }
  }
}

self.addEventListener("install", event => {
  // only what the app needs, so the update is ready quickly (the terrain tiles follow after it's switched on)
  event.waitUntil(caches.open(CACHE).then(async cache => {
    const manifest = await fetch(fresh("sw-manifest.json")).then(r => (r.ok ? r.json() : null)).then(m => m && m.files).catch(() => null);
    await addAll(cache, PRECACHE, manifest);
    // the flags (Learning mode), one per country in the country list (the lists are in the cache by now)
    try {
      const list = async u => (await cache.match(u)).json();
      const cs = await list("data/countries.json");
      await addAll(cache, cs.map(c => `data/flags/${c.iso}.webp`), manifest);
      const st = await list("data/states.json");
      await addAll(cache, st.map(s => `data/flags/us/${s.iso}.webp`), manifest);
      const pv = await list("data/provinces.json");
      await addAll(cache, pv.map(s => `data/flags/ca/${s.iso}.webp`), manifest);
      const uk = [...await list("data/counties-historic.json"), ...await list("data/counties-ceremonial.json")];
      const ukn = await list("data/uk-nations-info.json");
      await addAll(cache, [...new Set([...uk, ...ukn].filter(c => c.flagKey).map(c => `data/flags/${c.flagKey}.webp`))], manifest);
    } catch (e) { /* they'll be cached as they're viewed */ }
    try { await keepViewed(cache, manifest || {}); } catch (e) { /* they'll be cached again as they're viewed */ }
  }));
  self.skipWaiting();
});

self.addEventListener("activate", event => {
  event.waitUntil((async () => {
    const cache = await caches.open(CACHE);
    // the sharper terrain tiles rarely change between versions: keep the ones already on the phone (unless they're older than
    // RELIEF_SINCE, the version that last remade them: v91, all from ETOPO)
    for (const k of await caches.keys()) {
      if (k === CACHE) continue;
      const old = await caches.open(k), v = +(/-v(\d+)$/.exec(k) || [0, 0])[1];
      if (v >= RELIEF_SINCE) for (const req of await old.keys()) {
        if (new URL(req.url).pathname.includes("/data/relief/")) { const res = await old.match(req); if (res) await cache.put(req, res); }
      }
      await caches.delete(k);
    }
    await self.clients.claim();
  })());
  // then fetch any tiles still missing, in the background (terrain works offline when zoomed in)
  (async () => {
    try {
      const cache = await caches.open(CACHE);
      const ix = await (await fetch("data/relief/index.json")).json();
      await cache.add("data/relief/index.json");
      // (not the sharpest level, with its own tile size: tens of MB, cached only as it's viewed)
      const urls = ix.levels.filter(l => !l.tile).flatMap(l => l.tiles.map(n => `data/relief/${l.w}/${n}.jpg`));
      for (const u of urls) if (!(await cache.match(u))) await cache.add(u);
    } catch (e) { /* tiles are optional; they'll be cached as they're viewed */ }
  })();
});

// Serve from the phone's cache straight away (so it opens instantly with no signal),
// and refresh the cache in the background when online, so updates arrive next time.
self.addEventListener("fetch", event => {
  const req = event.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (url.origin !== location.origin) return;

  event.respondWith(caches.open(CACHE).then(async cache => {
    const cached = await cache.match(req, { ignoreSearch: true });
    const network = fetch(req).then(res => {
      // (written into the cache only if it changed: the copy there isn't written over at every visit when the server
      // still has the same version, with the same ETag)
      const tag = res && res.headers.get("etag");
      if (res && res.ok && !(cached && tag && tag === cached.headers.get("etag"))) cache.put(req, res.clone());
      return res;
    }).catch(() => null);
    if (cached) { event.waitUntil(network); return cached; }
    const res = await network;
    if (res) return res;
    if (req.mode === "navigate") return cache.match("index.html");
    return new Response("", { status: 504, statusText: "Offline" });
  }));
});
