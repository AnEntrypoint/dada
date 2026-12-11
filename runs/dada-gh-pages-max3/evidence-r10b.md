# Evidence R10-HEAD (shipped state, web/ identical at HEAD 8c1486c and at 0235333, 12% desktop hero margin) — dada-gh-pages-max3

Basis: tools/measure.py at --delay 2500 on web/ (no edits to web/ for this evidence). Verified: git diff 0235333..8c1486c -- web is empty. Supersedes the M54-state evidence-r10 for the purpose of this round: M54 was withdrawn by M55 and web/style.css equals HEAD.

## Screenshots (all opened at capture; paths relative to the repo root)
- runs/dada-gh-pages-max3/r10b-home-1280.png (fold 800), r10b-home-375.png (fold 812)
- runs/dada-gh-pages-max3/r10b-what-1280.png, r10b-what-375.png
- runs/dada-gh-pages-max3/r10b-range-1280.png, r10b-range-375.png
- runs/dada-gh-pages-max3/r10b-install-1280.png, r10b-install-375.png
Print PDFs and rasters from R9/R10 are not re-made for this round; the print claims are not re-judged here.

## Settled geometry (animations finished with getAnimations().finish(), then getBoundingClientRect)
A first reading without finishing the animation put the image 260 px high (translateY -260.4, the sink's start frame). That reading is withdrawn: it is the animation's start, not the rest state.
- 1280 x 800: hero image box top 262, bottom 715, left 506, right 1186 (fold 800: 85 px clear). Figcaption bottom 735 (65 px clear). H1 right edge 489, so the image box begins 17 px right of the H1 box and no glyph reaches it (glyph ends near x 346 in the screenshot).
- 375 x 812: hero image box top 548, bottom 702, left 72, right 303 (fold 812: 110 px clear). Figcaption bottom 778 (34 px clear).
- Scroll width: 1280 and 375, equal to the viewport (no sideways scroll).

## Presets (tools/measure.py --preset all, 1280 fold 800; 375 fold 812)
- overflow: ovf 0 at 1280 and 375.
- targets: under24 [] and tinyText [] at both widths.
- contrast: fails [] and n 0 at both widths (settled).
- structure: lang en, one H1, dupIds [], imgsNoAlt 0, focusRules 3 at both widths.
- bands: NAV, ambition, FOOTER present; no band exceeds the viewport at either width.
- state: "no [data-copy] buttons" on the home page (the state preset targets the install page; its install-page result is in the install capture, not this line).
- perf: requests 5, kbTransferred 82 (1280) and 75 (375); overBudget []; LCP unmeasured in this headless environment (lcp null). Largest request: the hero image (AVIF 720 variant).

## Cross preset (while the sculpture descends; 41 instants)
- 1280: total 0. Words: description and detail first visible at fraction 0.175; chip 0.5 with crossed 140 px and worst 11.95:1 at U 0.025; no visible violation.
- 375: total 0. Words: description first visible 0.425, detail first visible 0.425 with crossed 4116 px of artwork ink beneath it and worst 1.28:1 at U 0 (the instant of first visibility). visBad 0 and visWorst 99 for detail: no visible instant at this word fails. This is a measured fact the panel must judge: the word enters over ink for an instant at phone width, with no visible failure recorded.

## Floor (tools/check_floor.py --web web)
- 360 px: 12/12 hold. 390 px: 12/12 hold. 430 px: 12/12 hold. Result PASS.
- Mobile preset at 1280 and 375: under44 0, under24 0, tiny 0, body 0, inputZoom 0, hoverUngated 0, vh100 0, h1InFold true.
- Sticky bars: 12% of the fold at 1280 (header.masthead) and 8% at 375.

## Known caveats (disclosed)
- The cross preset's total is measured at 41 instants with stride 2; a 375 instant of first visibility over ink is recorded above, not hidden.
- LCP is not measured here (headless, lcp null). The bytes and request count are measured.
- The M54 disclosure (cross total 2 on a warm run) belongs to the withdrawn state and is not part of this evidence.
