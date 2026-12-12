# Making Gaia Quest easy to use: research and test plan

Started 2026-12-12. Why: some people have been confused using the app. The back buttons were unclear, and so were the
game mode settings, what to do on each screen, and how to get to things. The aim is to make it as clear and easy as
possible. That may mean small changes or a complete redesign; the research and your phone tests decide which.

The plan has four stages, and only stage 4 changes the app:

1. **Research:** what real users of apps like this praise and complain about, and what the usability experts advise.
2. **Audit:** go through Gaia Quest screen by screen against that research, and list every place someone could get
   stuck.
3. **Prototypes you can try on your phone:** skeleton menus (clickable mock-ups, no real maps) in a few different
   layouts, published on GitHub Pages, each with a short list of tasks to try, and to hand to the people who got
   confused.
4. **Build:** the layout that wins, in the real app, with tests.

---

## 1. Research (a web search pass, run as a job)

### What to search

| Source | What to look for |
| --- | --- |
| **App store reviews** (Google Play, App Store) of map quiz and learning apps: Seterra, GeoGuessr, Sporcle, World Geography quiz apps, Duolingo, Quizlet, Kahoot, Google Earth | One- to three-star reviews that mention confusion: "can't find", "how do I", "back button", "settings", "lost my progress", "too many menus", "didn't know what to do". And five-star reviews that praise ease of use. |
| **Reddit** (r/geography, r/geoguessr, r/sporcle, r/duolingo, r/androidapps, r/web_design, r/userexperience) | Threads about these apps' menus, onboarding and navigation; what people wish was different. |
| **Usability research** (Nielsen Norman Group, Baymard Institute, Material Design and Apple's Human Interface Guidelines, Smashing Magazine, Laws of UX) | Mobile navigation (bottom tabs or hamburger menus), back buttons and the phone's back gesture, onboarding and first-run tutorials, game settings screens, choosing from many options, progressive disclosure, empty states, icon labels, touch target sizes. |
| **Game UX** (Game Developer, GDC talks, "Game UX" by Celia Hodent, educational-game studies) | How casual and learning games teach play without text walls; the "first 60 seconds"; difficulty and mode selection. |
| **PWA and mobile web specifics** | Installed web apps with no browser back button, the iOS swipe-back and Android back gesture, the address bar, the keyboard covering things. |

### How

- Two web searches per source and topic, then reading the best pages (the web-fetch agent) for direct quotes.
- Note each finding as: **the problem**, **who said it** (a review, a thread, a study), **how often it comes up**,
  and **what fixed it** where someone says so.
- About 60 findings to aim for; the source of every one is linked.
- **Copyright and fairness:** short quotes only, no copying of other apps' designs or artwork. Patterns that are common
  across many apps (a bottom tab bar, a "Play" button) are fine to use.

### Output

`UX_findings.md`: the findings grouped by theme (finding your way around, starting a game, knowing what to do,
settings, back and exit, feedback, onboarding), most common first, each with its sources. Then the **top 15 rules**
for Gaia Quest drawn from them, in plain words ("every screen says what to do in one line", "back is always top left
and always does the same thing"...).

---

## 2. Audit of Gaia Quest (after the research)

- Every screen and menu, on a phone-sized screen (390 × 844) in light and dark: screenshots (now allowed: a local
  server) of the start, the menu and each tab, More games and each panel, a game in progress, the end of a game,
  review, Learning mode, a country map, Earth mode, Pangea, the time machine.
- A **map of the app**: every screen, every way in and every way out, as a diagram. Dead ends, two different "backs"
  and screens reached only one way show up there.
- Each screen scored against the top 15 rules, with the problems listed, worst first. **Already known:**
  - Back buttons: unclear before the N4 change; check the new top-left button covers every case.
  - Game mode settings: Find, Name, by capital, by flag, Learning mode, Earth mode, region, view, timer...: many
    choices on one screen, with names that don't all say what happens.
  - Where things are: History, World features and Misc games sit behind "More games"; Earth mode is a tab; the time
    machine is in History. Hard to guess.
  - What to do: the banner says "Find" and a name, but a first-time player may not know to tap the map.
- **Count the taps** to start each kind of game from opening the app.

---

## 3. Prototypes to try on your phone

Skeleton versions of the menus, no maps or data: plain clickable pages that look and behave like the menu would, so
the structure can be judged quickly and cheaply. In `prototype/ux/` (not in the app's offline cache), published on
GitHub Pages so they open in your phone's browser:
`https://jamienathaniel97.github.io/Geography_Game/prototype/ux/`. An index page links each version and its tasks.

### The versions (to be shaped by the research; a starting set)

| Version | The idea |
| --- | --- |
| **A. Tidied current** | Today's layout, with clearer labels, one sentence under each choice saying what happens, and the same back button everywhere. The "small changes" option. |
| **B. Home screen of game cards** | A home screen with big picture cards: Countries, Capitals, Flags, US states, History, Lakes, Landmarks, Earth, Time machine. Tap a card, pick a region, press Play. Settings in one place. |
| **C. Bottom tab bar** | Four tabs always at the bottom: Play, Learn, Explore (Earth, time machine, Pangea), Me (stats, settings). The way most phone apps work. |
| **D. "What do you want to do?"** | A short guided start: Learn or Play? Then what (countries, flags...)? Then where? Then go. Each step one question, with a back arrow. Good for first-timers; maybe as a first-run path in front of B or C. |

Each prototype also tries:
- a **first-play hint** (one line and an animated finger the first time a game starts: "Tap Brazil on the map");
- an **end-of-game screen** with three clear next steps (Play again, Review your answers, Choose another game);
- **pause and quit** in a game (what happens on back, mid-game);
- big touch targets (at least 44 px) and plain words instead of icons alone.

### The tests (the same tasks on each version)

Tasks to try yourself, then to hand to the people who got confused, with no help. Note how long each takes, every
wrong tap, and anything they say out loud.

1. Start a game: find the countries of Africa.
2. Change it to finding capitals instead.
3. Play the flags of Europe.
4. Find the Historical figures game and start it.
5. Look up facts about Japan (Learning mode).
6. Get back to the main menu from a game, then from Japan's map.
7. Turn the timer off.
8. Open the time machine and go to the year 1500.
9. Find your stats or best scores.
10. After a game, see which answers you got wrong.

A short form at the end of each version: what was easy, what was confusing, and which version they'd keep. The
prototype keeps a **tap log** on the phone (taps, times, wrong turns) that can be copied out to compare versions.

### How to choose

The version with the fewest wrong taps and the quickest tasks for the people who were confused, and that you like
best. Ideas from the losing versions can still be borrowed.

---

## 4. Build (only after you've chosen)

- The winning design in the real app, screen by screen, keeping every game working.
- The test suites updated: each of the 10 tasks above becomes an automatic test (the taps it takes, nothing hidden).
- The tutorial clips recorded after the redesign (saved for later, 2026-12-12).

---

## Your answers (2026-12-12)

- **Players:** both the general adult public and children, with a view to a possible **kids mode**.
- **Keep:** the colours and the globe are liked; change them only if it's clearly better.
- **Testers:** about 3 so far.
- **When:** the research ran straight away, in the session: see [UX_findings.md](UX_findings.md) (31 findings, the 15
  rules, and what they suggest for the prototypes, including a kids-mode version E).

## Progress

- **Stage 1, research:** done 2026-12-12: [UX_findings.md](UX_findings.md).
- **Stage 2, audit:** done 2026-12-12: [UX_audit.md](UX_audit.md) (the app map, taps per task, 13 problems worst first;
  screenshots in `prototype/ux/audit/`).
- **Stage 3, prototypes:** built 2026-12-12 in `prototype/ux/`: [index](prototype/ux/index.html), versions
  [A](prototype/ux/a.html), [B](prototype/ux/b.html), [C](prototype/ux/c.html), [D](prototype/ux/d.html) and
  [E, kids](prototype/ux/e.html), sharing `ux.js` (screens, the phone's back, the pretend game, the tasks panel and tap
  log) and `ux.css` (the app's colours and fonts). On the phone once pushed:
  `https://jamienathaniel97.github.io/Geography_Game/prototype/ux/`. Checked in headless Chrome: a whole game in each,
  back, the tab bar hiding in games, the grown-up gate, the task timer.
- **Round 2 (deeper), 2026-12-12:** [UX_findings_round2.md](UX_findings_round2.md) (37 findings read from the primary
  sources; automatic measurements of the real app; a simulated test of tapping small countries; the rules revised to
  v2) and four new examples in `prototype/ux2/` with the app's **real map**: [index and results](prototype/ux2/index.html),
  [R, tab bar](prototype/ux2/r.html), [H, home hub](prototype/ux2/h.html), [M, small changes](prototype/ux2/m.html),
  [K, kids](prototype/ux2/k.html). On the phone once pushed:
  `https://jamienathaniel97.github.io/Geography_Game/prototype/ux2/`. Next: try them with testers (the Tasks tab
  records times, taps and first taps; SUS or smileys at the end), then choose what to build (stage 4).
