# Evidence R0 — DADA GitHub Pages (web/), pre-move state

Artifact: `web/index.html` + `web/style.css` + `web/install.css` + `web/script.js`, screenshots
`runs/dada-gh-pages-r0/fold-1280.png` (1280x800) and `fold-375.png` (375x812), measured with
`tools/measure.py` on a staged copy (never editing web/ to measure).

## First screen (bounding boxes, bottom edge included)
- 1280x800: hero-art img x430 y390 w818 h545, right 1247, **bottom 935 > fold 800** (bottomInFold false).
  Caption right 1285 > 1280. Hero bottom 836 > 800.
- 375x812: img x0 y702 w467 h311, **right 467 > 375** (rightInFold false), bottom 1013 > 812.
  Figure box x22 w317; img overflows it. Caption right 380 > 375. Sculpture starts at y702: only the
  top of MAKE visible in the first screen.

## Presets at 1440 / 390 (fold 800)
- overflow: ovf 0 both; past: figcaption@1445 (1440), img@486 + figcaption@395 (390).
- mobile floor (`check_floor.py`): **FAIL tiny.n = 63** at 360/390/430 (11/12 hold; no text under 12px fails).
- contrast: n=0 fails both widths. targets: under24 [] both. structure: lang en, no dup ids, imgsNoAlt 0.
- perf: 5 requests; 167 KB at 1440, 67 KB at 390; FCP ~0.9s; LCP unmeasured by the browser.
- cross (motion): total 0 violations both widths.
- state: copy buttons labelled; grammarBugs [].

## Printed figures and addresses (for Step 2g later)
- Page prints: 5 outputs; 7 sources, 2 outside western canon; 12 canon works, 1 by Black designers,
  none by one Black author alone; 52 critics, 2 argue for those the canon leaves out; 4 pairs / 16 of 52 shown.
- Node-id audit: all 16 printed `line N` links resolve to a graph line naming that authority (verified by script).
- Seat files on disk: 52 — matches the printed 52.

## Deploy surface
- Root `vercel.json` framework null, outputDirectory web, cleanUrls, fluid true. `web/vercel.json` outputDirectory ".".
- `fluid.json` project dada, static_dir web, routes [{"pattern":"/","target":"static"}]. Root `index.html` redirects to web/.
- `.nojekyll` present in web/. `.vercelignore` entries root-anchored (/skills/ etc.).
- Head has **no og:/twitter: meta at all** (no og:image, no og:url, no canonical).

## Claims on the page to audit
- Meta description: "Five outputs, fifty-two critics, no fixed number of rounds."
- Install: `npx skills add AnEntrypoint/dada -s dada`; starter prompt token `$dada`.
- Hero copy claims ambitious design checked by independent critics; "NO FIXED ROUNDS. STOPS WHEN IT HOLDS."
