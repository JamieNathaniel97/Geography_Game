// Progress tracking, kept on the phone (localStorage). PLAN.md, "Progress and learning".
//
//  countries: { [skill]: { [iso]: { a: times asked, c: times right, t: last seen (ms) } } }
//     skill "country" = Find countries + Name countries; skill "capital" = Find by capital + Name capitals
//  bests:     { "<mode>|<region>": { pct, secs, date, score, total } }   best score, then fastest time at that score
//             (a game with hints can't set one; bests from before v114 have no score or total)
//  games:     [ { mode, region, score, total, secs, date, gaveUp, weak, hints } ]   the last 100 games, newest first
(function () {
  const GG = (window.GG = window.GG || {});
  const KEY = "gg.stats.v1";
  const empty = () => ({ countries: { country: {}, capital: {}, flag: {} }, bests: {}, games: [] });
  let data = empty();
  try { const s = JSON.parse(localStorage.getItem(KEY)); if (s && s.countries) data = Object.assign(empty(), s); } catch (e) { /* fresh start */ }
  data.countries.flag = data.countries.flag || {}; // added with the flag games
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(data)); } catch (e) { /* storage full or blocked */ } };

  const skillOf = mode => (mode === "findcap" || mode === "namecap" ? "capital" : mode === "findflag" || mode === "nameflag" ? "flag" : "country");

  GG.Stats = {
    skillOf,
    // one answer: right = right first time (Find) or named (Name)
    answer(mode, iso, right) {
      const s = data.countries[skillOf(mode)], e = s[iso] || (s[iso] = { a: 0, c: 0, t: 0 });
      e.a++; if (right) e.c++; e.t = Date.now();
      save();
    },
    // a finished game. Returns { newBest, blocked, best }:
    //   newBest  a new personal best for this game and region ("new" only when there was one to beat)
    //   blocked  it would have been a personal best, but hints were used, so it doesn't count
    //   best     the personal best before this game, or null
    game(mode, region, score, total, secs, gaveUp, weak, hints = 0) {
      const pct = Math.round(100 * score / Math.max(1, total)), key = mode + "|" + region, best = data.bests[key] || null;
      // knowledge gaps games are a different set of questions, so they don't count for personal bests
      const beats = !weak && (!best || pct > best.pct || (pct === best.pct && secs < best.secs));
      const isBest = beats && !hints;
      if (isBest) data.bests[key] = { pct, secs, date: Date.now(), score, total };
      data.games.unshift({ mode, region, score, total, secs, date: Date.now(), gaveUp: !!gaveUp, weak: !!weak, hints: hints || 0 });
      data.games.length = Math.min(data.games.length, 100);
      save();
      return { newBest: isBest && !!best, blocked: beats && hints > 0, best };
    },
    entry(skill, iso) { return data.countries[skill][iso] || null; },
    bests() { return data.bests; },
    games() { return data.games; },
    reset() { data = empty(); save(); },
  };
})();
