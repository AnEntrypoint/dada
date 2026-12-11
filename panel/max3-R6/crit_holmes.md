# Critic Inclusion (Holmes) — R6 WHOLE, max3

Basis: evidence-r6.md; viewed r6-{home,what,range,install}-{1280,375}.png and r6-print-{index,what-index,range-index,install-index}-p1-1.png; re-ran myself at delay 2500: contrast + targets presets on all 4 pages at 1280/375, check_floor --web web, plus a custom DOM probe (nav computed display/gap/innerText, Range→comma layout gap via Range rectangles, fragment <b> computed colour/bg, hero-detail top and install pre bottom at --fold 812).

## Measured (my runs, this seat)

- R5 Andon retest, desktop commas: on home, what, range (current span) and install @1280 the layout gap between the end of "Range" and the comma of the .nav-long span is 0.02px on every page (Range rectangles; commaX minus rangeEndX). The .25em (3.25px) gap mechanism is inert because the links now compute to display:block as flex items (specified inline at style.css:379, blockified inside nav{display:flex}) — gap applies only to flex/grid containers. innerText unchanged: "Range, where it applies", "What you get", "Install the skill" on all pages. The r6 rasters agree with the rectangles: on r6-home-1280, r6-what-1280 and r6-install-1280 the non-current Range link now reads "Range, where it applies" with the comma attached, matching the tight current-page span on r6-range-1280. The R5 word-space before the comma is gone from the shipped pixels, not just from the claim.
- Contrast preset: n=0, fails=[] on index/what/range/install at both 1280 and 375 (8/8).
- Targets preset: under24=[], tinyText=[] on all 4 pages at both widths (8/8). Desktop nav items keep h=44 (pill 47) under the new rule; @375 nav items are 44x44 flex with short labels What / Range / Install and the .nav-long spans display:none, so no clipped long labels surface on the phone.
- check_floor: PASS 12/12 at 360, 390 and 430.
- Fragment <b> (preset omits <b>, so n=0 does not cover it — computed here): both relation words on what/ at 1280 and 375 compute to color rgb(184,50,32) (--red-deep) on rgb(242,239,230) (--paper), 13px / weight 700. Recomputed ratio from those sRGB values: 5.20:1 — passes AA for normal text (4.5:1). Matches the claimed value exactly.
- Separations unchanged under --fold 812 (the basis R5 used): home .hero-detail top @375 = 838.03, i.e. 26.0px below the 812 fold, nothing clipped; install pre bottom @375 = 789.27, i.e. 22.7px clear of the fold. Identical to R5 to the hundredth — M51 touched nav display only and moved nothing else. The r6-install-375 raster agrees: both command lines and the bottom border sit inside the frame.
- Prints: r6-print-what and r6-print-install p1 legible (relation words and command dark on white); no print inclusion defect above note level.

## Findings

### F1 — note — R5 Andon substance fixed; computed display still reads block (by blockification)
Evidence: my probe above. The R5 demand ("links actually compute to display:inline") is not literally met and cannot be while nav is a flex row — flex items blockify, so computed display is block @1280 on every nav child. But the exclusion the Andon named was the visible word-space before the comma, driven by the link being a flex container with gap:.25em. That mechanism is now dead (block container, gap inert), the layout gap measures 0.02px, and all four r6 desktop rasters show the comma attached on both links and current-page spans. Assistive text was always clean (innerText) and remains so.
Severity: note. No one is excluded by the computed value; the pixels and the rectangles both pass.
Demanded change: none for inclusion. Keep the evidence wording honest — "specified inline, computes block as a flex item, gap inert" (evidence-r6.md already states this) — and do not re-claim a computed inline value in later rounds.

### F2 — note — home @375 first screen still ends in blank paper (carried from R5 F2)
Evidence: r6-home-375 — stamp and caption end well above the 812 fold; detail begins at 838.03 (measured), so the phone's first screen closes on empty paper. Nothing clipped or unreachable; targets/floor pass.
Severity: note (unchanged).
Demanded change: none this round; if the void remains at final, fill or reframe the phone first screen.

## Judgment

The R5 Andon is resolved on measured evidence, in the DOM rectangles (0.02px comma gap, was a 3.25px gap mechanism) and in the r6 rasters themselves (comma attached on home/what/install, matching range-current). Inclusion proper re-verified by my own runs: fragment <b> 5.20:1 computed and recomputed, preset contrast n=0 (8/8), targets clean (8/8), floor 12/12, hero-detail and install-pre separations byte-identical to R5 under the same fold basis (26.0px and 22.7px clear), prints legible. Two notes stand (blockification wording, phone first-screen void); neither excludes anyone.

PASS
