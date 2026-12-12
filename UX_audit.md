# Gaia Quest: user-experience audit

Stage 2 of [UX_research_plan.md](UX_research_plan.md), done 2026-12-12 on a phone-sized screen (390 × 844, light
theme), measured against the 15 rules in [UX_findings.md](UX_findings.md). The screenshots are in
[prototype/ux/audit/](prototype/ux/audit/).

## The big picture

**The confusion isn't about depth.** Most games start in 2–3 taps from opening the app. People get stuck because the
screens don't *say* things clearly:
- a game is already running when the app opens, with its clock ticking behind the menu;
- the header's buttons are icons and arrows with no words, and the ‹ › arrows look like back and forward;
- choosing the game is hidden in a second step that appears only after a region is chosen;
- there are two ways to choose a region (the menu, and the bar along the bottom of every screen).

So the fixes can be quite targeted. A redesign is worth testing too (the research favours visible navigation), but
the audit shows that a lot of the confusion could go with small changes.

## The map of the app

```mermaid
flowchart TD
  Open([Open the app]) --> Splash[Splash: the globe]
  Splash --> Behind["A Find the country game starts on its own<br/>(world, clock running)"]
  Behind --> Menu["New game menu (on top)<br/>tabs: Game | Learning mode | Earth"]
  Menu -->|Game › World| Region[Step 1: choose region] -->|after a pause| GameStep["Step 2: choose game<br/>Find: countries, capital, flag<br/>Name: countries, capitals, flags"] --> Start[Start] --> Game[A game]
  Menu -->|Game › Countries| CList[List of countries by continent] --> CPage[A country's page: its games] --> Game
  Menu -->|Learning mode| Discover[Discover] --> Learn[Learning map: tap a country] --> Card[Country card] -->|Focus on| CMap[Country's own map] -->|‹ World map| Learn
  Menu -->|Earth| Layers[Choose layers] --> Earth[Earth mode] -->|Layers ›| Pangea[Rewind to Pangea]
  Menu -->|More games ›| More["More games: History, World features, Misc"]
  More --> TM[Time machine]
  More --> HC[Countries of 1914 to 1960] --> Game
  More --> Hist["Historical figures, battles, shipwrecks, landmarks: options"] --> HGame[A History game]
  More --> Lakes[Lakes: options] --> Game
  More --> Air[Airport codes: options] --> Game
  Game -->|Give up or finish| Results["Results: Review | Play again | Games list"]
  Results -->|Review| Review[Tap countries to see answers] -->|‹ Back to menu| Menu
  Game -->|☰| Menu
  Menu -->|?| Help[How to play]
  Menu -->|⚙| Options[Options]
  Game -->|bar chart icon| Stats[Your stats]
```

Every screen keeps the **region bar** along the bottom (World, Europe, Asia...), even in Learning mode, the time
machine and Earth mode, where it does something different or nothing useful.

## Taps to do the 10 test tasks (from opening the app)

| Task | Taps | What gets in the way |
| --- | --- | --- |
| 1. Find the countries of Africa | 3 (Africa, Countries, Start) | The menu shows regions first; "Countries" is under a small "Find" label; Start stays grey with no reason until both are chosen. |
| 2. Change it to capitals | 4 (☰, Africa, By capital, Start) | ☰ has no label. |
| 3. Play the flags of Europe | 3 | As task 1. |
| 4. Start Historical figures | 3 (More games, Historical figures, Start) | "More games" is a small button at the bottom; History isn't mentioned on the first screen. |
| 5. Facts about Japan | 3 + spinning the globe | The tab says "Learning mode", which doesn't say "facts"; "Discover" doesn't say what happens. |
| 6a. Back to the menu from a game | 1 (☰) | ☰ isn't labelled; ‹ beside it looks like back but skips to the previous country. |
| 6b. Back from Japan's map | 1 (‹ World map) | Fine since the new top-left button. |
| 7. Turn the timer off | 2–3 (⚙ ...) | ⚙ isn't labelled; it's in the menu's corner. |
| 8. Time machine to 1500 | 3 + the slider or typing a year | Hidden under More games › History. |
| 9. Your stats | 1 (the bar chart icon) | No label; few people will guess it. |
| 10. See your wrong answers | 1 (Review) + tapping each country | Review means "tap countries one by one"; only the airport games have a list. |

## Problems, worst first

| # | Screen | Problem | Rule |
| --- | --- | --- | --- |
| 1 | Opening | **A game starts by itself behind the menu, with the clock running** (0:14 had already passed when the menu was closed). It isn't clear whether you're in a game, and the time is unfair. | 1, 8 |
| 2 | Game header | **The ‹ › arrows look like back and forward** but skip to the previous or next country. Next to the unlabelled ☰ they are the likeliest "unclear back button". | 3, 4 |
| 3 | Game header | **☰ (the menu, called "New game") and the bar chart (stats) have no words.** | 3 |
| 4 | Menu | **The game type is hidden in step 2**, which appears only after choosing a region. **Start stays grey without saying why.** | 6, 7 |
| 5 | Every screen | **Two ways to choose a region**: the menu, and the region bar along the bottom, which also appears where it doesn't apply (Learning mode, the time machine, Earth). | 5 |
| 6 | Menu | **Everything is in one pop-up with tabs inside tabs** (Game / Learning / Earth, then World / Countries), with "More games" as a small button below. Half of the app (History, Lakes, Landmarks, Airports, the time machine) is two levels down. | 2, 6 |
| 7 | Game | **The banner says "FIND · Monaco" but not "Tap Monaco on the map"**, and the circles for small countries aren't explained. | 8, 9, 10 |
| 8 | Menu | **⚙ and ? have no labels**; the timer and other settings are hard to find. | 3 |
| 9 | Results | **Good:** Play again is the main button. But "Review" doesn't say what it does, "Games list" means the menu, and there's no celebration or list of answers (except airports). | 12 |
| 10 | History and Earth panels | **Long option lists** (game, difficulty, rounds, category, era, region; 22 layer checkboxes): fine for experts, a lot for a first visit. Good: Start is pinned at the bottom. | 6 |
| 11 | Everywhere | **"Beta" and "New" badges** on many items add noise, and a child may not know what "Beta" means. | 6 |
| 12 | Learning mode | **Good:** "Tap any country to learn about it" is exactly the kind of one-line instruction every screen should have. | 8 |
| 13 | Time machine | **Good:** the new "‹ Back" is clear. The region bar shows here for no purpose. | 5 |

## What the prototypes should test

- **Opening into a home screen** instead of a running game (problem 1).
- **Labelled header buttons**, with the country-skipping arrows replaced or labelled "Skip" (2, 3).
- **Game type first, region second**, with a sensible default so Start is never grey (4).
- **One place to choose the region**, with no bar on screens where it doesn't apply (5).
- **Visible top-level places** (a tab bar or home cards) instead of a pop-up with nested tabs (6).
- **A sentence telling you what to do** in every game, and a first-time tip (7).
- **An end screen with a list of your answers** for every game (9).
