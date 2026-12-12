// The tutorial demos (Tutorial_clips.md; js/tutorial.js and js/tutorials.js): each page loads with ?demo=<name>, as
// tools/record_tutorials.py records them; the demo must play to its end with no error, start its clip, and take a
// sensible time (8 to 60 seconds).
T.run(async () => {
  const demo = (location.search.match(/[?&]demo=([\w-]+)/) || [])[1];
  if (!T.check("the page has a demo to play", !!demo)) return;
  const t0 = Date.now();
  await T.until(() => window.__demoDone || window.__demoError, 120000);
  T.check(`the ${demo} demo plays to its end`, !!window.__demoDone && !window.__demoError, window.__demoError || `${Math.round((Date.now() - t0) / 1000)} s`);
  T.check(`the ${demo} demo marks where its clip starts`, !!window.__demoStart);
  const s = (window.__demoLength || 0) / 1000;
  T.check(`the ${demo} demo is 8 to 60 seconds long (${s.toFixed(1)} s)`, s >= 8 && s <= 60);
});
