// The offline cache (sw.js): the real service worker installs one version (A), then a new one (B: the same files, served
// by tests/run.py under another CACHE name). B must copy every file whose copy in A's cache is right (checked by a mark
// put on A's copies) and download a file whose copy is wrong; A's cache then goes. B is told the browser plays the clip
// as webm (sw.js?clip=webm, as index.html does): it keeps only the webm clips. Files viewed while A ran (not part of the
// install) B keeps when unchanged, and drops when out of date or not in the manifest; the web fonts it keeps as they are.
T.run(async () => {
  const { W } = T;
  if (!T.check("service workers are available", "serviceWorker" in navigator && !!window.caches)) return;
  const wait = async (fn, ms = 60000) => { const t0 = Date.now(); while (Date.now() - t0 < ms) { try { if (await fn()) return true; } catch (e) { /* not yet */ } await W(100); } return false; };
  const names = async () => caches.keys();
  const install = async (v, more = "") => {
    const reg = await navigator.serviceWorker.register("sw.js?test=" + v + more);
    const ok = await wait(async () => reg.active && reg.active.scriptURL.endsWith("test=" + v + more) && !reg.installing && !reg.waiting && (await names()).includes("gaia-quest-test-" + v));
    return { reg, ok };
  };
  const fp = async res => { const h = new Uint8Array(await crypto.subtle.digest("SHA-256", await res.arrayBuffer())); return Array.from(h.slice(0, 8), b => b.toString(16).padStart(2, "0")).join(""); };
  const manifest = (await (await fetch("sw-manifest.json", { cache: "no-store" })).json()).files;
  // the install's list (sw.js's SHELL): the manifest also has every file the app fetches as it needs them
  const swText = await (await fetch("sw.js", { cache: "no-store" })).text();
  const shell = [...swText.match(/const SHELL = \[([\s\S]*?)\];/)[1].matchAll(/"([^"]+)"/g)].map(m => m[1]);
  // version A: a first install downloads everything
  const a = await install("a");
  if (!T.check("version A installs", a.ok)) return;
  const A = await caches.open("gaia-quest-test-a");
  const keys = (await A.keys()).map(r => new URL(r.url).pathname.replace(/^\//, "") || "./");
  const absent = shell.filter(f => !keys.includes(f));
  T.check(`A's cache has all ${shell.length} files in the app's list`, !absent.length, absent.slice(0, 5).join(", "));
  T.check("and the flags", keys.filter(k => k.startsWith("data/flags/")).length > 300, keys.filter(k => k.startsWith("data/flags/")).length + " flags");
  // the service worker's fingerprint agrees with tools/make_manifest.py's
  T.eq("a file's fingerprint matches the manifest's", await fp(await A.match("js/names.js")), manifest["js/names.js"]);
  // mark some of A's copies (the same bytes, an extra header), and spoil one (files the page doesn't fetch again)
  const KEEP = ["js/tutorial.js", "data/battles.json", "data/flags/us/TX.webp", "./"], WRONG = "data/wrecks.json";
  for (const f of KEEP) {
    const res = await A.match(f), body = await res.arrayBuffer(), h = new Headers(res.headers); h.set("x-gq-mark", "kept");
    await A.put(f, new Response(body, { status: 200, headers: h }));
  }
  await A.put(WRONG, new Response("[]", { status: 200, headers: { "x-gq-mark": "wrong", "content-type": "application/json" } }));
  // files viewed while A ran (A's cache keeps them as they're fetched): marked as above; one out of date, one the
  // manifest doesn't know, and a web font
  const VIEWED = ["data/be-detail/0_16.json", "data/people/Q1001.webp", "data/flags/mx/MX-AGU.webp", "data/earth/vnotes/21.json"];
  const STALE = "data/people/Q1035.webp", UNKNOWN = "prototype/template.html", FONT = "https://fonts.gstatic.com/s/barlow/v12/gq-test.woff2";
  T.check("the viewed files are in the manifest, not the install", VIEWED.concat(STALE).every(f => manifest[f] && !shell.includes(f)) && !manifest[UNKNOWN]);
  for (const f of VIEWED.concat(STALE)) await (await fetch(f)).arrayBuffer(); // (read: an unread body keeps A busy)
  T.check("A kept the viewed files", await wait(async () => (await Promise.all(VIEWED.concat(STALE).map(f => A.match(f)))).every(Boolean), 10000));
  for (const f of VIEWED) {
    const res = await A.match(f), body = await res.arrayBuffer(), h = new Headers(res.headers); h.set("x-gq-mark", "kept");
    await A.put(f, new Response(body, { status: 200, headers: h }));
  }
  await A.put(STALE, new Response("an older picture", { status: 200, headers: { "x-gq-mark": "stale" } }));
  await A.put(UNKNOWN, new Response("<p>", { status: 200, headers: { "x-gq-mark": "unknown" } }));
  await A.put(FONT, new Response("a font", { status: 200, headers: { "x-gq-mark": "font" } }));
  // version B
  const b = await install("b", "&clip=webm");
  if (!T.check("version B installs", b.ok)) return;
  const B = await caches.open("gaia-quest-test-b");
  for (const f of KEEP) T.eq(`B copied ${f} from the phone's cache (not downloaded)`, (await B.match(f)).headers.get("x-gq-mark"), "kept");
  const w = await B.match(WRONG);
  T.check("B downloaded the file whose copy was wrong", !!w && !w.headers.get("x-gq-mark") && (await fp(w)) === manifest[WRONG]);
  const mark = async f => { const r = await B.match(f); return r ? r.headers.get("x-gq-mark") || "(no mark)" : "(not kept)"; };
  for (const f of VIEWED) T.eq(`B kept ${f}, viewed while A ran and unchanged`, await mark(f), "kept");
  T.eq("B dropped a viewed file whose copy was out of date", await mark(STALE), "(not kept)");
  T.eq("B dropped a viewed file the manifest doesn't know", await mark(UNKNOWN), "(not kept)");
  T.eq("B kept the web font as it was", await mark(FONT), "font");
  // (A's cache also holds what the page fetched while A ran; an install only fetches the app's list and the flags)
  const bkeys = (await B.keys()).map(r => new URL(r.url).pathname.replace(/^\//, "") || "./");
  const lost = keys.filter(k => (shell.includes(k) || k.startsWith("data/flags/")) && !bkeys.includes(k) && !/^media\/.*\.mp4$/.test(k));
  T.check("B's cache has every file A's install put in", !lost.length, lost.slice(0, 5).join(", "));
  const clips = bkeys.filter(k => k.startsWith("media/")).sort().join(", ");
  T.eq("B keeps the clips in webm only (and both posters)", clips, "media/Learning_mode_clip.jpg, media/Learning_mode_clip.webm, media/Learning_mode_clip_light.jpg, media/Learning_mode_clip_light.webm");
  T.check("A's cache is gone", await wait(async () => !(await names()).includes("gaia-quest-test-a"), 10000));
  await b.reg.unregister();
});
