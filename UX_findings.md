# Gaia Quest: user-experience research findings

Stage 1 of [UX_research_plan.md](UX_research_plan.md), researched 2026-12-12. Your answers shaped it: the players are
both the general adult public and children, with a possible **kids mode**; the colours and globe are liked (they stay
unless a change is clearly better); about 3 people have tested so far.

**About the sources:** web searches of app store reviews, design write-ups and usability research, plus Nielsen Norman
Group's (NN/g) children's research read directly. Review evidence on menus specifically was thin: most complaints
about similar apps are about bugs, ads and paywalls, which Gaia Quest doesn't have. So the strongest evidence below
comes from usability research. Where a finding comes from a blog or a small study, it says so.

---

## A. What people say about apps like this

1. **Seterra** (the closest app to Gaia Quest) is the most praised for ease of use: "elegant and easy to use", no ads.
   Its complaints: **small countries and islands are hard to tap**, too much zooming and swiping, and the app has fewer
   quiz types than the website. One fix it offers is a "Tap + confirmation button" setting.
   ([Google Play](https://play.google.com/store/apps/details?id=com.seterra), [App Store reviews](https://appshunter.io/ios/app/1093460065/reviews/13),
   [Justuseapp summary](https://justuseapp.com/en/app/1093460065/seterra-geography-full/reviews))
   *Gaia Quest already has circles for small places and a magnifier, but players have to know about them.*
2. **Sporcle:** "un-navigable" lists of quizzes, and things that are "almost impossible to find" (an older version).
   Another review found Quick Play and a random game made finding a quiz easy.
   ([App Store](https://apps.apple.com/app/sporcle/id1572007006), [Common Sense Media](https://www.commonsensemedia.org/app-reviews/sporcle))
3. **GeoGuessr:** few menu complaints; some mention cluttered UI and buttons placed where they cause accidental taps.
   ([App Store](https://apps.apple.com/app/geoguessr/id1049876497), [AppMatch summary](https://appmatch.jp/?p=1277))
4. **Stack the Countries** (a children's geography app, ages 8+): kids like choosing **one continent or the whole world**
   ("a slow start for kids"), and a game mechanic that makes them forget they're learning. Its drawbacks are that
   younger children can't read the questions, and there's no audio to hear names said.
   ([Common Sense Media](https://www.commonsensemedia.org/app-reviews/stack-the-countries), [teacher review](https://www.commonsense.org/education/reviews/3887622/teacher-reviews))
5. **Worldle** is praised as "easy and fun to play at any skill level": one simple daily game.
   ([App Store](https://apps.apple.com/us/app/id1610830002))

## B. Finding your way around

6. **Hidden menus get used far less.** In NN/g's study, people used visible navigation much more than navigation hidden
   behind a menu button; NN/g advises visible or combined navigation instead of hiding it. A tab bar is the app version
   of visible navigation. ([NN/g: hidden navigation](https://www.nngroup.com/articles/find-navigation-mobile-even-hamburger/),
   [NN/g: hamburger menus](https://www.nngroup.com/articles/hamburger-menus/), [NN/g: mobile navigation patterns](https://www.nngroup.com/articles/mobile-navigation-patterns/))
   *Gaia Quest hides almost everything behind the ☰ menu button and then "More games".*
7. **Several ways to navigate confuse children far more than adults** ("very confusing" for children, "slightly
   confusing" for adults), and children explore by tapping everything. ([NN/g children's usability](https://www.nngroup.com/articles/childrens-websites-usability-issues/))
8. **Labels beat icons.** In one study of 190 icons, people predicted what a labelled icon does 88% of the time, an
   unlabelled one 60%, and an unlabelled icon unique to the app only 34%. NN/g: icons need a visible text label.
   ([NN/g icon usability](https://www.nngroup.com/articles/icon-usability/), [UserTesting](https://www.usertesting.com/blog/user-friendly-ui-icons/))
9. **Thumbs do most of the work:** 49% of people hold the phone in one hand, and thumbs make about 75% of touches
   (Steven Hoober's observation study). ([UXmatters](https://uxmatters.com/mt/archives/2013/02/how-do-users-really-hold-mobile-devices.php))

## C. Back and getting lost

10. **People expect Back to return to what they saw before**, and to close an overlay rather than leave the page
    beneath it. 59% of the shopping sites Baymard tested got at least one Back expectation wrong. A prominent Close button
    reduces the reliance on Back. ([Baymard](https://baymard.com/research-articles/back-button-expectations))
11. **In web apps, an in-app back that differs from the phone's back is "really confusing" for non-technical users**,
    and on iPhones an installed web app has no system back at all, so a missing in-app back can trap people.
    ([WICG discussion](https://discourse.wicg.io/t/set-back-button-url-in-pwas/4112), [W3C thread](https://lists.w3.org/Archives/Public/public-webapps-github/2018Jul/0097.html))
12. **Children use an in-app Back button when it's prominent**, but young children don't use the browser's. When stuck,
    they close it or go Home and pick something else. ([NN/g children's usability](https://www.nngroup.com/articles/childrens-websites-usability-issues/))

## D. Starting a game: choices and settings

13. **Too many options at once paralyses newcomers** (a rule of thumb of about 7, weakly supported); experienced players
    mind less. Fixes: fewer choices up front, a recommended default, a short description of each mode, and advanced
    options behind "more". ([Game Developer: choice overload](https://www.gamedeveloper.com/design/spoiled-for-choice-the-psychology-of-choice-overload-in-games-and-how-to-avoid-it),
    [UX psychology: progressive disclosure](https://uxpsychology.substack.com/p/lost-in-navigation-overcoming-the))
14. **Most people keep the default**, so the defaults should be the best first experience.
    ([iMark](https://www.imarkinfotech.com/too-many-choices-is-why-nobody-picks-anything/))
15. **Each mode should have a name and a one-line description**, never a silent default hiding the easier modes.
    ([Game Developer: difficulty modes](https://gamedeveloper.com/design/rebranding-difficulty-modes))

## E. Knowing what to do: onboarding

16. **Play first, settings later.** Duolingo lets people do a lesson before any sign-up or setup, and moving sign-up
    later raised daily users. ("Play first, profile second".)
    ([Taplytics](https://taplytics.com/blog/duolingo-ab-test-onboarding), [UX case study](https://medium.com/usabilitygeek/ux-case-study-duolingo-ade986ec7450))
17. **Teach by doing, one thing at a time, in context**, with a fast path from launch into play; avoid long walkthroughs
    up front. ([Apple: onboarding for games](https://developer.apple.com/app-store/onboarding-for-games/),
    [Apple WWDC 2017](https://developer.apple.com/videos/play/wwdc2017/811), [Unity FTUE tips](https://unity.com/how-to/10-first-time-user-experience-tips-games))
18. **Coach marks (pop-up tips over the screen) are mostly skipped** when they appear out of context, but work when tied
    to the moment they're needed. ([Livefront case study](https://medium.com/livefront/put-me-in-coach-marks-8146c61ca875))
19. **State the goal of a game clearly and specifically**; children didn't understand games that never said what to do.
    Instructions must be understood, not just shown. ([NN/g kids' cognition](https://www.nngroup.com/articles/kids-cognition/))
20. **Kids skip long instructions.** ([NN/g children's usability](https://www.nngroup.com/articles/childrens-websites-usability-issues/))

## F. Feedback and the end of a game

21. **Effort-focused praise and feedback that explains mistakes work better than generic stars**; many children's
    games give praise but omit useful feedback on wrong answers. ([Brain Points study](https://grail.cs.washington.edu/wp-content/uploads/2015/08/orourke2014bpa.pdf),
    [UCL](https://discovery.ucl.ac.uk/10041423/1/A%20Critical%20Examination%20of%20Feedback%20in%20Early%20Reading%20Games%20camera%20ready.pdf),
    [Harvard review](https://reacheveryreader.gse.harvard.edu/review-of-feedback-in-edutainment-games-for-preschoolers-in-the-usa))
22. **The end screen: one clear "Play again", plus a celebration** of a new best, not "a boring list of stats".
    (Practitioner advice, no controlled studies.) ([Game Developer: post-game screens](https://gamedeveloper.com/design/how-post-game-screens-keep-us-playing-or-don-t-))
23. **Children need exaggerated, obvious feedback**; subtle cues didn't work for under-6s. ([NN/g kids' cognition](https://www.nngroup.com/articles/kids-cognition/))

## G. Children specifically (for a kids mode)

24. **Design for an age band, not "children".** NN/g splits them into 3–5, 6–8 and 9–12; children react badly to anything
    that feels a year too young or too old for them. ([NN/g children's usability](https://www.nngroup.com/articles/childrens-websites-usability-issues/))
25. **Reading:** 3–5 don't read; 6–8 read tentatively with a small vocabulary; 9–12 scan. Text about 14 pt for young
    children. ([NN/g](https://www.nngroup.com/articles/childrens-websites-usability-issues/))
26. **Touch targets about 2 × 2 cm for young children** (about 4 times the adult size); tapping, swiping and dragging,
    not precise drags or two-handed controls. The adult minimums are 44 pt (Apple) and 48 dp (Android).
    ([NN/g physical development](https://www.nngroup.com/articles/children-ux-physical-development/),
    [Google](https://support.google.com/accessibility/android/answer/7101858), [NN/g touch targets](https://www.nngroup.com/articles/touch-target-size/))
27. **Icons for non-readers, but never icons alone**: use common icons, and don't rely on one way of explaining.
    ([Google: building for kids](https://developers.google.com/building-for-kids/designing-engaging-apps))
28. **Under-9s take instructions literally** ("click the bucket with the mouse" made a child switch device and quit). Say
    "Tap Brazil", not how to tap. ([NN/g kids' cognition](https://www.nngroup.com/articles/kids-cognition/))
29. **Children like sound and animation** (adults usually don't), and can't tell ads from content.
    ([NN/g](https://www.nngroup.com/articles/childrens-websites-usability-issues/))
30. **A parent area behind a parental gate** (a task easy for adults, hard for children) for settings and anything
    leaving the app; keep parent interventions few. Some apps make it too hard to leave kids mode.
    ([Apple: parental gates](https://developer.apple.com/app-store/parental-gates/), [Google: safer apps](https://developers.google.com/building-for-kids/building-safer-apps),
    [TechCrunch on YouTube Kids](https://techcrunch.com/?p=1143025))
31. **The UK Children's Code** applies to any app children are likely to use: high-privacy defaults, location off,
    no profiling or behavioural ads, minimum data, no nudges. Gaia Quest collects nothing and has no ads, so it already
    fits; a kids mode should keep it that way (no accounts, no sharing). Check the current ICO guidance before launch: the
    Data (Use and Access) Act 2025 changed the framework.
    ([ICO: code standards](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/childrens-information/childrens-code-guidance-and-resources/age-appropriate-design-a-code-of-practice-for-online-services/code-standards/))

---

## The 15 rules for Gaia Quest

1. **One tap from opening to playing.** A big "Play" on the first screen starts a sensible default game (Find the
   country, the world). Settings come after, for those who want them. (16, 17, 14)
2. **Show the main places, don't hide them.** The main kinds of play (Play, Learn, Explore, Me) are visible all the
   time, not behind ☰ and "More games". (6, 7)
3. **Every button has words.** Icons only as well as words, never instead. (8, 27)
4. **Back is always top left, always looks the same, and always goes to the screen before**, matching the phone's back
   gesture. Overlays close with a clear ✕ and with back. (10, 11, 12)
5. **One way to get to each thing.** No second menu doing the same job. (7)
6. **At most about 5–7 choices on a screen, with one recommended.** Advanced settings behind "More options". (13, 14)
7. **Every game and mode says what it is in one line**, in plain words ("Find the country: a name comes up, tap it on
   the map"). (15, 19)
8. **Every game screen says what to do now**, as a sentence: "Tap Brazil on the map." (19, 28)
9. **Teach in the moment, once:** a one-line tip and a finger animation the first time each game starts; never a
   tutorial wall up front. (17, 18, 20)
10. **Big, easy targets.** At least 48 px; small countries get their circles (already done) and the magnifier is
    offered when a tap misses. (1, 26)
11. **Feedback says what happened and why:** right in green, wrong in red with the right answer shown. Praise effort
    ("3 in a row!"), not only scores. (21, 23)
12. **The end of a game has three clear next steps:** Play again (biggest), See your answers, Choose another game; and
    it celebrates a new best. (22)
13. **The main buttons sit where thumbs reach**, at the bottom of the screen. (9)
14. **Keep the look people like** (the globe, the colours): change structure first, style only where it helps. (your
    answer)
15. **Kids mode is a separate, simpler world**, not a setting: bigger targets, fewer words, read-aloud, cheerful
    feedback, no ways out of the app, and settings behind a parent gate. (24–31)

## What this suggests for the prototypes

- **B (home screen of game cards)** and **C (bottom tab bar)** follow rules 1, 2, 5 and 13 most closely; **A (tidied
  current)** keeps the hidden menu, which the research warns against; **D (guided start)** fits first-timers and kids.
  The best result may be **C with B's cards inside the Play tab, and D as the first-run path**.
- **A kids-mode prototype (E)** is worth adding: a "Kids" choice on the first screen leading to big picture cards
  (Continents, Countries, Flags, Famous places), read-aloud names, and a parent gate on the way out.
- **Test tasks:** the 10 in the plan, plus for kids: start a game, find 3 countries, and get back to the start.
