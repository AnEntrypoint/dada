# Evidence R2 (after M34, final state candidate) — max2 run
Screenshots: runs/dada-gh-pages-max2/r2-home-1280.png, r2-home-375.png, r2-range-1280.png, r2-range-375.png, r2-what-1280.png, r2-install-1280.png

## Re-measured at final state (Step 2g; probes in this folder)
- Home datum, caption bottom: 760 @1280x800 (40px slack), 764 @1001, 781 @375x812 (31px above fold; identical under --force-prefers-reduced-motion), 788 @390. Summary bottoms match caption bottoms at desktop widths (same grid line). Phone summary links now 44px high, 8px row-gap (summary h=97 @375); sculpture image height unchanged 161px @375.
- Printed excerpt on what/ reprinted at this measure: 31px / caption bottom 781 (812-781), verified reduced-motion.
- Computed text <13px (probe-small, own-text leaf elements, 375px): 0 on all four pages (was home 6, what 64, range 6, install 13 at R1). Long P/LI/DD body copy <15px (probe-body, measure.py rule text>60 chars): 0 on all four pages after raising footer p and specimens-label to 15px and restoring hero-detail to 15px at phone.
- Mobile Floor PASS 12/12 at 360/390/430 on all four pages (check_floor.py --page each).
- CORRECTED (R3 note): the 2369px range@375 figure below was measured before the specimens-label 13px->15px raise; post-raise pair is 2385px, post-M35 pair 2390px (evidence-r3.md).
- Range: 5 specimens, .range-uses 0; phone specimen offsets 0/13/25/38/51px @375 (staircase present at phone); docH @375 = 2369px twice repeated (same run, two launches); motion plane computed animationDuration 2.8s, field 180px, travel 148px (CSS keyframes planeFall) — caption prints exactly those values; reduced-motion sets animation:none.
- Install: invitation CTA top 600px @1280 (was 1085), height 44px; eyebrow now INSTALL DADA; noscript paths present for command and brief.
- What/: jump ids outputs/graph/seats; four compliance rows now whole skill texts incl. freeze/dependencies/procedure clauses; graph legend prints the eligibility rule; seat label prints the counting unit; intro labels the five rows as descriptions before the tiles.
- Hero summary visible text now "Five outputs · 52 seat definitions · Anchor graph" (3 links).
- Contrast preset n=0 at 1280/375; cross preset total 0 at 1280/375; overflow ovf 0 at 1280/375 (frame widths now report full 1280/375 after scrollbar difference in this launch env — ovf is the count, 0).
- web_lint exit 0: WARN text-under-13px 4 raw sites (all overridden to computed >=13px; probe-small n=0 is the computed evidence), font-families 3, eyebrow-kickers 1 (home eyebrow retained as section label — recorded decision).
- check_links OK 4 pages.
- Grain: hero tier raised to opacity .10 (deliverable/footer stay .06); deliverable-section gains radial vignette layer. Contrast/cross unchanged (above).
