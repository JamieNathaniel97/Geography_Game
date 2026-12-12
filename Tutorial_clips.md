# Tutorial clips for every game (for review)

Asked for by the user on 2026-12-12: "make more tutorial videos for each game; don't add them to the game, just
create them for me to review". Made the same way as the Learning mode clip ([Learning_mode_clip.md](Learning_mode_clip.md)):
the real app plays a storyboard with a pretend fingertip and numbered captions, and `tools/record_clip.py` records it
frame by frame, so the clips always match the app.

- **The demos:** `js/tutorials.js` (the storyboards below), using the kit in `js/tutorial.js` (the fingertip, ripples,
  captions, eased moves). Each runs only with `?demo=<name>` in the address; nothing in the app links to them.
- **Recording all of them:** `python tools/record_tutorials.py` (needs Chrome and ffmpeg, as for the Learning clip). It
  starts its own local server, records every demo in the dark theme, and writes `review_clips/<name>.webm`, `.mp4` and
  `.jpg`, plus `review_clips/index.html`, a page that plays them all with their storyboards. `review_clips/` is
  git-ignored and not in the offline cache. One clip: `python tools/record_tutorials.py find`.
- **Tests:** `python tests/run.py demos` plays every demo to its end (no errors, 8 to 60 seconds).
- If you like one, it can go on its game's menu panel the way the Learning clip is on the Learning mode tab.

## Storyboards

Each starts with the splash skipped and the menu closed; the fingertip fades in at the start and out at the end.

| Demo | Game | What happens (captions in quotes) |
| --- | --- | --- |
| `find` | Find the country (world, globe) | 1 "A country comes up" (hold on the banner) · 2 "Tap it on the map": the globe turns to it, the finger taps it · 3 "Right: it turns green", the next one · 4 "Wrong: it turns red": a tap on its neighbour · 5 "Until they're all done", one more |
| `name` | Name the countries (Europe) | 1 "Tap any country": France · 2 "Type its name": typed letter by letter · 3 and 4 the same for Germany · 5 "It turns green when it's right" |
| `capitals` | Find by capital (Europe) | 1 "A capital city comes up" · 2 "Tap its country" · 3 right · 4 wrong · 5 one more |
| `flags` | Find by flag (world) | 1 "A flag comes up" · 2 "Tap its country" · 3 right · 4 wrong · 5 one more |
| `us` | US states | 1 "A state comes up" · 2 "Tap it on the map" · 3 right · 4 wrong · 5 one more |
| `uk` | UK counties | 1 "A county comes up" · 2 "Tap it on the map" · 3 right · 4 wrong · 5 one more |
| `people` | Historical figures (Where?) | Started from More games › History. 1 "A famous person comes up" · 2 "Tap where they were born, then died": two taps, then the answer (distances, points, card) · 3 and 4 the next one · 5 "Closer is more points" |
| `battles` | Famous battles (Where?) | 1 "A battle comes up" · 2 "Tap where it is", the answer · 3 and 4 the next · 5 "Closer is more points" |
| `wrecks` | Famous shipwrecks (Where?) | as battles |
| `landmarks` | Landmarks (Where is this? photo) | 1 "A photo comes up" · 2 "Tap where it is", the answer with the name and card · 3 and 4 the next · 5 "Closer is more points" |
| `airports` | Airport codes (Find, dots on) | Started from More games › Misc. 1 "An airport code comes up" · 2 "Tap its airport" · 3 right · 4 wrong · 5 one more |
| `lakes` | Lakes (the Great Lakes) | Started from More games › World features. 1 "A lake comes up" · 2 "Tap it on the map" · 3 right · 4 wrong · 5 one more |
| `hc` | Countries of 1914 | 1 "A country of 1914 comes up" · 2 "Tap it: colonies count as their ruler" · 3 right · 4 wrong · 5 one more |
| `timemachine` | Time machine | 1 "Slide through 5,000 years": 500 BC, 200 BC, AD 1, AD 117 · 2 "Tap a state for its story": Rome, the Roman Empire's card · 3 "‹ › jump to the next change": two taps · 4 "Or press Play": three seconds of play |
| `earth` | Earth mode | 1 "Choose the layers": the Layers panel, plates and volcanoes on · 2 "Spin the globe": to the Pacific · 3 "Tap anything for its card": Kīlauea |
| `pangea` | Rewind to Pangea | 1 "Rewind to Pangea": from Earth mode's Layers panel · 2 "Drag back through time": the slider from today to 230 million years ago · 3 "230 million years ago" |
| `learning` | Learning mode (already in the app) | the existing clip (Learning_mode_clip.md) |
