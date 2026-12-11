# Evidence R1 (after M28-M33) — max2 run
Artifact: web/ after moves M28-M33 (plus phone reclaim fixes logged in DESIGN-LOG). Screenshots:
- runs/dada-gh-pages-max2/r1-home-1280.png, r1-home-375.png, r1-range-1280.png, r1-range-375.png, r1-what-1280.png, r1-install-1280.png (all runs/dada-gh-pages-max2/)

## Datum and first screen (800 fold desktop, 812 phone; probe-home.js/probe-stack.js)
- Caption bottom before -> after: 726 -> 759 @1280 (slack 41px), 748 -> 763 @1001 (37px), 721 -> 755 @1100 (45px); phone @375x812: 789 -> 757 (55px above fold, identical under --force-prefers-reduced-motion), @390: 764, @360: 751. Sculpture image height at phone unchanged (161px @375); the reclaim came from lifting the .hero-top>span max-width:155px cap at <=650px (label 3 lines -> 1), hiding the build-chip at <=650px, and 12px of margins — not from shrinking the picture (an earlier picture-width variant was reverted on measurement: image 240px -> 148px wide).
- .hero-summary: 0 links -> 3 links (what/#outputs, what/#seats, what/#graph), same visible text; summary bottoms at 1280/1001 = caption bottoms (759/763) as before.
- Hero CTA is now a filled ink pill (.hero-cta), 44px high at phone (probe-stack: 44px).

## Range page (M29)
- .range-uses count 0; .specimen count 5 (identity chips, poster image reusing assets/make-break-remake-v2-720.webp, editorial column, interface bar, motion word-cycle with reduced-motion static fallback).
- docH: 1016 -> 1977px @1280, 2044 -> 2065px @375 (375 figure is after full-width move; h1 bottom 306px @375, in fold); overflow 0 both widths.

## Typography and deletion (M28, M32)
- grep -ri bodoni web/ = 0; var(--serif) in style.css/install.css = 0/0. Computed .hero h1 em first face still Georgia at 1280/375/1001/1100 (73.728px @1280) — rendering unchanged, load deleted.
- Label rule .font-size:12px!important -> 13px!important; computed eyebrow/hero-top fs = 13px at 375 (probe-stack). Eyebrow numerals removed on all 4 pages; web_lint decorative-numbering WARN gone, font-families 4 -> 3, text-under-13px raw sites 12 -> 10 (all overridden to a computed 13px by the !important rule — lint reads raw CSS, computed probe is the evidence).

## What page (M31)
- ids outputs/graph/seats present; jump-links row (44px targets) under the heading; docH 4083 -> 4300px @1280 (jump row + taller wall links); h1 bottom 456px @1280.
- Excerpt figure reprinted at final measure: 55px / caption bottom 757 (812-757), verified under reduced-motion at 375.
- Compliance rows now verbatim skill texts; counting rules printed at graph legend and seat label.
- Install: CTA internal (#install-command), noscript copy path under the command, sample brief ends "or say plainly that it has not."

## Mechanical state (preset all, 1280/375, fold 800; runs/dada-gh-pages-max2/preset-all-after.txt)
- overflow ovf 0 both; contrast n=0 both; cross total 0 both widths (12 visBad fields all 0); targets under24 [] both.
- Mobile preset home: under44 n=0 @375 (n=1 @1280 is the 438x24 caption link, desktop pointer row, pre-existing).
- check_floor.py PASS 12/12 at 360/390/430 on all four pages (home, what, range, install) — what/ initially failed under44.n=6 after the inline-link padding made mark-links counted targets (widths 33-43px); fixed with min-width:44px, re-run PASS.
- web_lint exit 0 (WARNs only, above); check_links OK 4 pages.
- perf: requests 5 both widths; kbTransferred 85 @1280 / 78 @375 (host-local timings; @375 fcp flagged over the local budget on a loaded host, lcp unmeasured and listed, not a pass). Bodoni files were never downloaded in either state (0 computed elements), so no byte claim is made for M28 beyond the shorter CSS2 URL and the deleted declarations.

## Grain (M33)
- Flat left-edge strip of home-1280 screenshot (cols 30-45, rows 330-430, grayscale): before mean 240.02 stdev 0.614; after mean 238.53 stdev 0.826 (+35% variance, -1.5 mean) — texture present, no computed colour pair changed, contrast n=0 stands.
