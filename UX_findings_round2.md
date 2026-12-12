# Gaia Quest: user-experience research, round 2 (deeper)

Done 2026-12-12, after round 1 ([UX_findings.md](UX_findings.md), [UX_audit.md](UX_audit.md)). This round **reads the
primary sources directly** (Nielsen Norman Group studies, W3C accessibility rules, Apple and Google guidance, the
original research papers) instead of search summaries; looks harder at **what happened to other apps** (Duolingo's
redesign, real reviews of geography apps); **measures the real app** automatically (sizes, contrast, labels, how
small the countries are); and **simulates the round-2 examples** with a realistically imprecise finger. It ends with
revised rules and what the examples test.

**How strong is each finding?** ●●● strong (a controlled study, a standard or several sources agreeing), ●● good
(one solid source or expert consensus), ● weak (a blog, an opinion, or a small sample). Quotes are short and
linked.

---

## Part 1. The evidence

### A. How people find their way around

1. ●●● **Hidden menus cost real usage.** NN/g's study (179 people, 6 sites, 2016): on phones, a hidden menu (☰) was used
   in **57%** of cases against **86%** for a partly visible one; hiding the navigation cut **discoverability by over
   20%**, made tasks **15% slower** on mobile, and was rated harder. Their advice for phones: with 4 or fewer top-level
   places, show them; otherwise show some and hide the rest. ([NN/g: hamburger menus](https://www.nngroup.com/articles/hamburger-menus/),
   [NN/g: beyond the hamburger](https://www.nngroup.com/articles/find-navigation-mobile-even-hamburger/))
2. ●●● **Make a menu button look like a button, with a word.** The worst performer in the same study (Bloomberg, 44%
   usage) had "a tiny, low-contrast menu icon" next to the logo; the best (89%) had a large, labelled control.
   *Gaia Quest's ☰ and stats icons have no words (measured below).*
3. ●● **Two good structures for a small app: a tab bar or a "hub".** A tab bar (always at the bottom) suits apps with
   few top-level places, and more than about 5 don't fit with good touch targets. A **navigation hub** (a home screen
   listing the options, returning to it between tasks) suits task-based apps where people rarely switch between
   branches in one visit. Material Design: a navigation bar holds **3 to 5** destinations. ([NN/g: mobile navigation patterns](https://www.nngroup.com/articles/mobile-navigation-patterns/),
   [Material 3 navigation bar](https://www.sap.com/design-system/fiori-design-android/v25-8/components/m3-standard-components/navigation-bar/usage))
   *A geography quiz session is mostly one task at a time ("play Europe"), so a hub may fit as well as a tab bar.
   Round 2 tests both.*
4. ●●● **Don't put the menu in a pop-up over a running game.** NN/g: modal dialogs "interrupt users and demand an
   action", make people forget what they were doing, add work and hide the context; they're for warnings and
   information the task can't continue without. ([NN/g: modal and nonmodal dialogs](https://www.nngroup.com/articles/modal-nonmodal-dialog/))
   *Gaia Quest opens with a game running and its clock ticking behind the "New game" pop-up.*
5. ●● **Thumbs do the work.** 49% of people hold the phone one-handed and thumbs make about 75% of touches.
   ([Hoober, UXmatters](https://uxmatters.com/mt/archives/2013/02/how-do-users-really-hold-mobile-devices.php))

### B. The risk of a big redesign

6. ●●● **Duolingo's 2022 redesign: a warning.** Duolingo replaced its menu of lessons with one fixed path. The aims
   were reasonable ("decreasing confusion and increasing learning outcomes"), but existing users revolted: one-star
   reviews, a petition, threats to quit. The biggest complaints were about **losing choice** (users could no longer pick which
   lesson to do next: the app "forces you down a learning path", one user wrote) and fears of **losing progress**. Duolingo refused to bring back the old version.
   ([NBC News](https://www.nbcnews.com/tech/tech-news/duolingos-update-redesign-luis-von-ahn-interview-rcna44655),
   [PiunikaWeb](https://piunikaweb.com/2022/10/13/duolingo-app-update-with-path-ui-faces-backlash-from-users/),
   [Duolingo blog](https://blog.duolingo.com/new-duolingo-home-screen-design/))
   **Lessons:** keep every way of getting to a game (don't remove choice); keep scores and stats safely through any
   change; try the new design with new players first; explain the change. *That's why round 2 includes a "small
   changes" example alongside the redesigns.*

### C. Starting a game, and choosing

7. ●●● **No menus between opening and playing.** Apple, onboarding for games: "avoid showing splash screens, menus,
   agreements, or disclaimers when a new player opens your app", and "let them start self-directed gameplay as soon
   as possible." ([Apple: onboarding for games](https://developer.apple.com/app-store/onboarding-for-games/))
8. ●● **Fewer choices, a recommended default, a line saying what each one does**, and advanced options behind "more".
   Choice overload hits newcomers hardest. ([Game Developer](https://www.gamedeveloper.com/design/spoiled-for-choice-the-psychology-of-choice-overload-in-games-and-how-to-avoid-it))
9. ●●● **People keep defaults**, so the default game should be the best first game (Find the country, the world or
   their continent).

### D. Teaching people what to do

10. ●●● **Avoid tutorials; make the screens teach.** NN/g (2020): "avoid creating app onboarding whenever possible and
    instead spend your resources making the UI more usable." In their research, swipe-through tutorial cards "didn't
    improve task performance." What works: tips **in context**, one at a time, at the moment they apply, and
    **interactive walkthroughs** that let people "learn by doing (ideally in a low-stakes environment)."
    ([NN/g: mobile app onboarding](https://www.nngroup.com/articles/mobile-app-onboarding/))
11. ●● **Pop-up tips over the screen are mostly ignored** when they come in chains or out of context. If used: one at a
    time, ultra-short, visually different from real buttons so people don't try to tap them.
    ([NN/g: instructional overlays](https://www.nngroup.com/articles/mobile-instructional-overlay/))
12. ●●● **Teach one step at a time, by doing, and let people skip.** Apple: "teach one step at a time using short and
    clear instructions"; "allow players to demonstrate competency before moving on"; offer a way to skip and a
    reference section to look back at. ([Apple](https://developer.apple.com/app-store/onboarding-for-games/))
    *For Gaia Quest: the first question of a first game teaches itself (a big country, a one-line tip, a nudge if
    nothing happens). That is the whole tutorial.*

### E. The map: tapping small countries

13. ●●● **Measured: most countries are smaller than a fingertip at the starting view.** On a 390 px-wide phone, in the
    world game **113 of 196 countries are under 24 px across, and only 6 have a circle**. In the Europe game 18 of 47
    are under 24 px (13 without a circle: Belgium, the Netherlands, Switzerland, Albania...); in the Africa game 16 of
    54 (none with a circle: Rwanda, Burundi, Gambia, Eswatini, Lesotho...). So players **must zoom** for many answers,
    and nothing teaches zooming. (Part 2.)
14. ●●● **The accessibility minimum is 24 × 24 px (WCAG 2.5.8, AA)**, or enough space around it; 44 × 44 is the
    enhanced level; Apple and Google recommend 44 pt and 48 dp. Map positions count as "essential", which exempts
    them, but W3C "strongly encourage[s]" an alternative way. Zooming doesn't count: "The requirement is independent of
    the zoom factor." ([W3C: target size](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html))
15. ●●● **Research has fixes for tiny targets under a fingertip.** *Shift* (Vogel & Baudisch, CHI 2007) shows a
    magnified copy of the area under the finger, only over small targets, and cut error rates. *TapTap* (Roudaut et al.,
    2008): the first tap opens a zoomed view of the area, the second picks the target.
    ([Shift paper](https://projects.csail.mit.edu/hci-reading/papers/chi2007-vogel.pdf), [TapTap](https://hal.archives-ouvertes.fr/inria-00550694v1))
    Seterra offers a "Tap + confirmation" setting for the same reason.
16. ●● **Real reviews say the same.** Seterra: "smaller countries are really hard to select"; Stack the Countries:
    countries "smashed into each other", "Even if I tap the correct country, it will likely say I'm wrong".
    ([App Store: Stack the Countries](https://apps.apple.com/us/app/stack-the-countries/id407838198?see-all=reviews), round 1 sources)
    *Round 2 tests a "magnify when crowded" picker (Shift/TapTap-like) against today's circles.*

### F. Right, wrong, and learning

17. ●●● **Never show right and wrong by colour alone** (WCAG 1.4.1, Level A): "Use information in addition to color,
    such as shape or text." Red-green colour blindness is the most common kind (about 1 in 12 men).
    ([W3C: use of color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html),
    [Game Accessibility Guidelines](https://gameaccessibilityguidelines.com/ensure-no-essential-information-is-conveyed-by-a-fixed-colour-alone/))
    *Gaia Quest colours countries green or red only. Add ✓ and ✗ marks; consider a colour-blind palette (blue and
    orange).*
18. ●●● **Testing yourself is how geography sticks.** Being quizzed on a map beat re-studying it for remembering it
    in a study of learning a city map (the "testing effect"), and spacing practice out works better than cramming. **Practising the ones you got wrong**,
    a few days later, is the natural next step. ([ERIC: map learning study](https://eric.ed.gov/?id=EJ1237372),
    [UMN: spaced and interleaved practice](https://cei.umn.edu/teaching-resources/leveraging-learning-sciences/spaced-and-interleaved-practice-improves-recall))
    *Gaia Quest's "Knowledge gaps" option already does this, hidden in Options. Round 2 puts "Practise the ones you
    missed" on the end screen.*
19. ●● **Show what went wrong, not just that it did**, and praise effort over ability; many children's games give
    praise but no useful feedback on mistakes. (Round 1 sources: Brain Points, UCL, Harvard.)

### G. Clocks and time pressure

20. ●● **Make the clock optional, and off for children.** Accessibility guidance: don't make timing essential and offer
    a way to play without it; games commonly offer a no-timer mode. The evidence that timers harm children is
    **contested** (Boaler argues timed tests cause maths anxiety; a 2024 report found timed practice didn't worsen it),
    so the safe course is choice, not a ban. ([Game Accessibility Guidelines](https://gameaccessibilityguidelines.com/do-not-make-precise-timing-essential-to-gameplay-offer-alternatives-actions-that-can-be-carried-out-while-paused-or-a-skip-mechanism/),
    [Xbox XAG 116](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/116),
    [Stanford: Boaler](https://ed.stanford.edu/news/boaler-timed-tests-and-development-math-anxiety),
    [Education Week 2024](https://www.edweek.org/teaching-learning/do-timed-tasks-really-worsen-math-anxiety/2024/08))
    Toca Boca, the most successful children's app maker, has "no boss-level battles or clocks to race".
    ([Apple editorial](https://apps.apple.com/us/story/id1441345045))

### H. Back

21. ●●● **Back goes to what you saw before**, and closes a pop-up rather than leaving the page under it.
    ([Baymard](https://baymard.com/research-articles/back-button-expectations))
22. ●● **On iPhones, an installed web app has no back button**, and Safari skips history entries made without a tap
    (WebKit bug 248303), so the in-app back button must always exist and must match the phone's swipe.
    ([WebKit bug](https://bugs.webkit.org/show_bug.cgi?id=248303), [Discourse](https://meta.discourse.org/t/back-button-in-ios-pwa/93909))

### I. Children and a kids mode

23. ●●● **Design for one age band.** NN/g: "distinguish between young (3–5), mid-range (6–8), and older (9–12)
    children"; Apple's Kids category uses "5 and under, 6–8, or 9–11." Children react badly to anything a year too
    young. ([NN/g](https://www.nngroup.com/articles/childrens-websites-usability-issues/), [Apple: kids](https://developer.apple.com/app-store/parental-gates/))
24. ●●● **Reading:** 3–5 don't read, 6–8 read tentatively, 9–12 scan; long instructions are skipped. **Narration helps
    pre-readers** when they use apps alone (a 2021 systematic review); Apple suggests a voiceover prompt so
    pre-literate children know to fetch a parent. ([Oxford digest of Booton et al.](https://www.education.ox.ac.uk/rees-centre/digest/which-mobile-application-features-support-childrens-language-and-literacy-learning/))
25. ●●● **Targets about 2 × 2 cm for young children**; tap, swipe and drag rather than precise moves; no two-handed
    controls under 5. ([NN/g physical development](https://www.nngroup.com/articles/children-ux-physical-development/))
26. ●●● **State the goal plainly; say "tap", not how to tap**: under-9s take instructions literally.
    ([NN/g kids' cognition](https://www.nngroup.com/articles/kids-cognition/))
27. ●● **A kids profile pattern**: Netflix-style "who's playing?" with a clear marker on the kids side, a simpler
    look, no settings, and a grown-up gate (Apple: an "adult-level task") to change settings or leave.
    ([Netflix help](https://help.netflix.com/en-gb/node/114275), [Apple: parental gates](https://developer.apple.com/app-store/parental-gates/))
28. ●●● **No pressure tricks.** Streaks work through fear of losing them ("negative reinforcement"); all 20 popular free
    children's apps in one study had several deceptive patterns (median 5.5). Children are more susceptible. A kids
    mode should have no streaks, no "come back or lose it", no ads. ([UOW](https://www.uow.edu.au/media/2024/the-design-tricks-keeping-your-kids-hooked-on-games-and-apps.php),
    [Playful but Persuasive](https://arxiv.org/html/2512.17819), [Frontiers](https://www.frontiersin.org/journals/digital-health/articles/10.3389/fdgth.2022.822933/pdf))
29. ●●● **The UK Children's Code** applies to any app children are likely to use: high privacy by default, no
    profiling, no nudges. Gaia Quest collects nothing, so it already fits; keep it that way.

### J. How to test with few people

30. ●●● **Small, repeated tests beat one big one.** Nielsen: 5 users find most problems; then fix and test again.
    **With 3 testers, run several small rounds.** ([NN/g](https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/))
31. ●●● **The first tap predicts success.** When the first click was right, people finished the task 87% of the time;
    when it was wrong, 46%. ([Bailey et al., Springer](https://link.springer.com/content/pdf/10.1007/978-3-642-02806-9_1.pdf))
    *The round-2 examples record each task's first tap.*
32. ●●● **A standard score to compare versions: the System Usability Scale (SUS)**, ten questions, 0–100; websites
    average **68**, and about **80** or more is excellent. Use "awkward" instead of "cumbersome" (in Finstad's study,
    9 of 18 non-native English speakers asked what "cumbersome" meant; none of 18 native speakers did). ([Bentley](https://www.bentley.edu/centers/user-experience-center/what-every-client-should-know-about-sus-scores),
    [Finstad 2006](https://uxpajournal.org/wp-content/uploads/sites/7/pdf/JUS_Finstad_Aug2006.pdf))
33. ●● **For children: the Fun Toolkit.** The Smileyometer (five faces: Awful, Not very good, Good, Really good,
    Brilliant, as published by Read and MacFarlane, 2006), shown **before and after** playing, and the "Again-Again" question (would you do it again? Yes, Maybe,
    No); for ages about 5–10. ([Aalto](https://experience.aalto.fi/fun-toolkit/), [Read & Horton](https://clok.uclan.ac.uk/54967))
34. ●●● **Testing with children** (NN/g): parent's permission first; a parent may sit in, behind the child and quiet;
    pairs work best at **6–8**; sessions under an hour with breaks; read instructions aloud to pre-readers; **don't use
    the app's own words in the tasks** ("Tasks that include terms used in the interface bias users"); say there are no
    wrong answers. ([NN/g: testing with minors](https://www.nngroup.com/articles/usability-testing-minors/))
    *Round 1's tasks used labels like "Historical figures" and "time machine". Round 2's tasks are reworded as
    situations.*

### K. How precise is a finger? (added while building the examples)

35. ●●● **A fingertip lands about 1.5 mm from where it's aimed, at best.** Bi, Li and Zhai (CHI 2013, "FFitts law")
    measured careful taps on a phone: the finger's own imprecision alone is σ = 1.5 mm in two dimensions, and in their
    2D tapping task people missed **65%** of 2.4 mm circles, **25%** of 4.8 mm ones and **7%** of 7.2 mm ones.
    ([Bi, Li & Zhai 2013](https://research.google.com/pubs/archive/41645.pdf)) *On a phone 1 mm is about 6.4 px, so a
    country 24 px across is under 4 mm: misses are normal, not clumsiness.*
36. ●●● **Children miss more, and close by.** Anthony et al. (2013; about 70 people aged 7 and up): children aged 7–10
    missed about **30%** of 6.35 mm targets, and "the younger the child, the larger the targets are actually necessary
    to be". Their misses "tend to be close to the intended target", so the paper recommends: "Increase active area for
    interface widgets to allow slightly out-of-bounds touches to register and activate the intended widget." It also
    describes "holdovers", touches landing where the previous target was, and recommends ignoring them by their timing.
    ([Anthony et al., Personal and Ubiquitous Computing](https://lisa-anthony.com/wp-content/uploads/2013/04/anthony-et-al-jpuc2013.pdf))
    *Kids mode counts a tap just off a country as that country, and every example ignores taps during the pause after
    an answer.*
37. ●● **Crowded markers: one marker with a number.** Map apps merge markers that are too close together into a
    cluster; "the number on a cluster indicates how many markers it contains" (Google Maps documentation).
    ([Google: marker clustering](https://developers.google.com/maps/documentation/javascript/marker-clustering))
    *The examples group small countries' circles the same way: tap a group to zoom in until its countries separate.*

---

## Part 2. Measurements of the real app (2026-12-12, 390 × 844 phone screen)

Measured automatically in headless Chrome: every visible button and link, its size, whether it has words, and the
contrast of every visible piece of text against its background (WCAG formula).

| Screen | Controls | Under 24 px | 24–44 px | Icon-only | Low-contrast text |
| --- | --- | --- | --- | --- | --- |
| Menu, step 1 (region) | 19 | 0 | 16 | ?, ⚙ | "Beta" 4.1:1; grey "Start" 3.8:1 |
| Menu, step 2 (game) | 17 | 0 | 14 | ?, ⚙ | as above |
| Learning mode tab | 9 | 0 | 6 | ?, ⚙ | "Beta" |
| More games | 12 | 0 | 7 | ?, ⚙ | 7 "New"/"Beta" badges at 4.1:1 |
| Historical figures options | 25 | 0 | 14 | ?, ⚙, "10/20/50" | "Beta" |
| Earth tab | 29 | 9 (20 × 20 checkboxes, in bigger rows) | 17 | ?, ⚙ | "Beta" |
| Options | 12 | 0 | 12 | ?, ⚙ | grey "Start" |
| **In a game** | 17 | 0 | **17 (all)** | **☰, stats, ‹, ›** | none |
| Learning card | 16 | 0 | 16 | ☰, stats, ✕ | none |
| Results | 3 | 0 | 3 | none | none |
| Time machine | 21 | 1 | 20 | ☰, stats, ▶, ‹, ›, 1× | none |

What this shows:
- **Almost nothing fails the 24 px minimum** (the Earth checkboxes, whose rows are bigger, and one control on the
  time machine's year bar), but **almost every control
  is below Apple's 44 pt and Google's 48 dp**: the header buttons are 34 × 34, "Give up" is 45 × 26, the map chips are
  30 tall, the region buttons 37–39.
- **The game screen's four header buttons are all icon-only.** They have hidden labels for screen readers ("New game",
  "Your stats", "Previous country", "Next country"), but sighted players see ☰, a bar chart, ‹ and ›.
- **Contrast is good** in both themes, except the small "New"/"Beta" badges (4.1:1, 10 px) and the greyed-out Start
  button (3.8:1). The grey Start isn't really disabled: it shows a warning when tapped.
- **Country sizes** at the starting view (Part 1, finding 13): world 113/196 under 24 px (6 with circles), Europe 18/47
  (13 without circles), Africa 16/54 (none with circles).
- **Words on screen:** most screens are short (20–60 words); the Earth tab has 288 and the History options 98.

### The examples, simulated: does a finger hit the country it aims at?

Before anyone tests them, a scripted player ran the round-2 examples in headless Chrome on a 390 × 844 screen. It knows
every answer, so it measures only how well the map turns a finger's aim into the right country. It plays the way a
person would:
- it taps a numbered circle to open it;
- when a country is too small to aim at, it pinches in and drags the country to the middle;
- it aims at the middle of the country's biggest clear patch, and if the magnifier opens it aims inside that.

Its finger lands off target by a random amount each time:
- **Adults: 10 px (1.6 mm)** in each direction, which gives the 7% misses on 7.2 mm circles in finding 35.
- **A 7–10-year-old: 15 px (2.3 mm)**, which gives the 30% misses on 6.35 mm targets in finding 36.

The *careful* player zooms until the country has a clear patch 24 px across; the *hasty* one stops at 8 px.

| Player | Example | Right | Taps per answer | Pinches per answer |
| --- | --- | --- | --- | --- |
| Careful adult | R (Circles + magnifier) | 53 of 55 (96%) | 1.4 | 1.0 |
| Careful adult | M (Circles, like today) | 53 of 59 (90%) | 1.0 | 1.0 |
| Hasty adult | R (Circles + magnifier) | 66 of 67 (99%) | 1.6 | 0.2 |
| Hasty adult | M (Circles, like today) | 28 of 34 (82%) | 1.2 | 0.2 |
| Child, 7–10 | K (kids mode) | 37 of 40 (93%) | 1.0 | 0.2 |

(Careful: Europe, Africa, the world and Asia. Hasty: Europe and Africa, twice for R. K: Big countries, The world, Flags,
Europe. About 15 questions each. R was run again after its last refinement (the "big neighbour" part of rule 8); M's rules
hadn't changed.)

What it showed:
- **Without the magnifier, the misses are the classic ones:** a small country next to a bigger neighbour (Luxembourg →
  Belgium, Kosovo → Albania, Djibouti → Ethiopia, Equatorial Guinea → Gabon, Vatican City → Italy, Qatar → Iran).
  The magnifier catches these, for about half a tap more per answer; its own few misses were the very hardest
  (Gambia inside Senegal, Eswatini inside South Africa, Luxembourg). Across every batch, including earlier ones while
  tuning, the magnifier got 94–100% right and "Circles" 55–90%.
- **It found six problems in the first version of the examples, all now fixed:**
  1. "A tap on a big country is that country" counted a finger that landed on Nigeria while aiming at Benin as
     Nigeria: about 1 answer in 3 was wrong at continent scale. Now the magnifier opens whenever the fingertip also
     touches a country small enough to have been the target.
  2. Magnifying 4× wasn't enough for Luxembourg. Now it magnifies up to 7× and circles the small choices.
  3. At the world map's old zoom limit (16×), Rwanda was still only 35 px across. The world map now zooms to 37×.
  4. On the whole-world map, children were aiming at countries 2–3 mm across and got about half wrong (8 of 15 in the
     first run). Each question now shows its own continent, and the same simulated child got 37 of 40 right.
  5. A tip appearing above the map pushed the map down while the finger was aiming. Tips now float over the map.
  6. The numbered circles' 6 px of slack caught taps meant for a small country beside them. The slack now only
     applies over the sea.
- **Its limits:** it's a simulation, not people. It knows every answer, never hesitates, and has an average finger.
  Each line is a few games of about 15 questions, so differences under about 10 points could be chance. It can't
  tell you whether people understand numbered circles, or how they feel about the close-up popping up. That's what
  the phone tests are for (Part 4).

---

## Part 3. The rules, revised (v2)

The round-1 rules stand; these refine them with the stronger evidence. **●●●** rules come from strong evidence.

1. ●●● **Open onto something to do, never a pop-up over a running game.** (4, 7)
2. ●●● **Show the main places** as a tab bar (Play, Learn, Explore, Me) or a home hub, no more than 5; **never only
   behind ☰**. (1, 3)
3. ●●● **Every button has a word.** Icons only next to words. (2, measurements)
4. ●●● **Back is top left, labelled, the same everywhere, and goes to the screen before**, matching the phone's back
   and swipe. Pop-ups close with ✕ and with back. (21, 22)
5. ●●● **One tap to play**: a "Play" that starts a good default game; a "Play again" for next time. (7, 9)
6. ●● **At most 5–7 choices per screen, one recommended, a line under each saying what happens.** (8)
7. ●●● **Each game screen says what to do in a sentence** ("Tap Brazil on the map") and the **first question teaches
   itself**: a big country, a tip, a nudge if nothing happens. No tutorial screens. Tips float over the top of the map
   and a tap puts them away; nothing moves the map under a finger that's about to tap. (10–12)
8. ●●● **Small countries must be easy to hit** (13–16, 35, 37; tested in Part 2):
   - a **circle** for each tiny country (under 25,000 km²: micro-states, small islands, Luxembourg, Cyprus...) while
     it's under 24 px across;
   - circles that would overlap become **one circle with a number**; tapping it zooms in until they separate;
   - if the **fingertip touches two or more countries** (anything within 10 px, about 1.5 mm, of the tap), a
     **close-up** pops up to choose from: 4–7× bigger, enough that the smallest choice is about finger-sized, with the
     small choices circled. A big neighbour (over 60 px) doesn't count, because a finger aimed at it aims at its middle,
     far away. A tap in the middle of a circle, or well inside one country, never needs the close-up, and nor does the
     very first question, which teaches the game;
   - enough zoom on the world map for its smallest countries (up to 40 px per degree, 37× on a phone);
   - the first question's tip says how circles and numbered circles work.
9. ●●● **Right and wrong shown by mark and colour**, ✓ and ✗, never colour alone; a colour-blind palette option. (17)
10. ●●● **The end of a game: score, praise, the list of answers, and three next steps**: Play again, **Practise the
    ones you missed**, Choose another game. (18, 19)
11. ●● **The clock is optional; off in kids mode.** (20)
12. ●●● **Buttons at least 44 px**, main actions within thumb reach at the bottom. (5, 14, measurements)
13. ●●● **Keep choice and progress through any redesign**; try changes with new players first; keep the look people
    like (the globe, the colours). (6)
14. ●●● **Kids mode is a separate profile** chosen at "Who's playing?", for one age band at a time (6–8 or 9–12),
    with big targets, read-aloud, short goals, no clock, no streaks, no ads, and a grown-up gate. On the map: only the
    game's countries are bright, a tap just off one counts, no magnifier or numbered circles to learn, and world games
    show each question on its own continent's map (countries 2–4× bigger). (23–29, 36)
15. ●●● **Test in small rounds**, record the first tap, score each version with SUS (adults) or the Fun Toolkit
    (children), and word tasks as situations, not button names. (30–34)

---

## Part 4. What the round-2 examples test

Four examples in `prototype/ux2/`, all with **a real world map** (the app's own country shapes and colours: you
really have to find Rwanda), the same game screen, the same end screen, and the same small-country methods to switch
between in Settings:

| Example | The idea | Tests |
| --- | --- | --- |
| **R. Recommended** | A tab bar (Play, Learn, Explore, Me), "Play now" on top, cards below; "Who's playing?" the first time | Is a tab bar clear? Does one-tap play work? |
| **H. Home hub** | No tab bar: a home screen of cards; every screen has "‹ Home" | Hub against tab bar (NN/g finding 3) |
| **M. Small changes** | Today's layout with the audit's fixes: no game behind the menu, words on the header buttons, game type first with a default, no region bar, "Skip" instead of ‹ › | Would small fixes be enough? (Duolingo lesson) |
| **K. Kids** | "Who's playing?" → a child's profile by age band: 6–8 (continents, big countries, read-aloud on) or 9–12 (Europe, the world, flags); each world question on its continent's map, only the game's countries bright | A kids mode, with the Fun Toolkit |

Built into every example:
- **The game screen (rules 7–9):** a sentence saying what to do, progress dots, labelled Hint and Skip, ✓/✗ marks, the
  first question picked to teach (a big country) with a tip floating over the map, and a nudge after 7 seconds without
  a tap. A tap on a greyed-out country says it isn't in this game, instead of doing nothing.
- **Small countries (rule 8):** circles, numbered groups and enough zoom everywhere. R and H start with **"Circles +
  magnifier"** (the close-up when the fingertip touches two countries); M starts with **"Circles"** only, like today
  (whatever is under the finger counts). Settings › "Small countries" switches between them. K has neither (rule 14).
- **The end screen (rule 10):** score, praise, every answer (tap one to see it on the map), Play again, Practise the
  ones you missed, Choose another game.
- **Testing (rule 15):** the Tasks tab times each task, counts taps and **records the first tap**; at the end, the
  **SUS questionnaire** (adults) or the **Smileyometer before and after plus Again-Again** (children); everything
  gathered on the results page, with a Copy button to send it.

What to watch for when people try them (the things the simulation can't answer):
- Do people tap a **numbered circle** without being told, and understand what happened when the map zooms?
- When the **close-up** pops up, do they get it at once, or are they surprised? Compare wrong answers on small
  countries in R or H (close-up) against M (circles only).
- Do children notice that **only the bright countries** count, and that each question shows a different continent?
- Where is the **first tap** for each task, and which example gets the better SUS score or smileys?
