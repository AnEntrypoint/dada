# Critic Inclusion (Holmes) — R7 WHOLE, max3

Basis: evidence-r7.md; prior verdict panel/max3-R6/crit_holmes.md PASS; viewed fresh r6-{home,what,range,install}-{1280,375}.png and r6-print-{what,install}-index-p1-1.png in runs/dada-gh-pages-max3/; re-ran myself this round at delay 2500: contrast preset (tools/measure.py, selector now includes b) and targets preset on all 4 pages at 1280/375, check_floor (skills/dada/scripts/check_floor.py --web web), a <b> computed-style probe on what/, and a recomputed sRGB ratio for the fragment relation words. State check: git diff/status on web/ is empty — no site file changed since R6; the only tree change is the one-line tools/measure.py selector fix (adds b).

## Measured (my runs, this seat)

- Contrast preset, with b now in the selector (tools/measure.py:258): n=0, fails=[] on index/what/range/install at both 1280 and 375 (8/8). The R4-R6 tooling gap is closed: the n=0 claim now covers <b> instead of exempting it. Diff is exactly one selector token.
- Fragment <b> probe on what/ (1280): "→ informs →" and "→ basis of →" compute to color rgb(184,50,32) on rgb(242,239,230), 13px / weight 700. Recomputed relative-luminance ratio from those sRGB values: 5.20:1 — passes AA for normal text (4.5:1), matching the claimed value to the hundredth. At 375 the same words are legible in r6-what-375 (red on paper fragment box).
- Targets preset: under24=[], tinyText=[] on all 4 pages at both widths (8/8).
- check_floor: PASS — 12/12 hold at 360, 390 and 430.
- Rasters viewed fresh, whole site:
  - home-1280: nav reads "Range, where it applies" with comma attached; standfirst, red link line and poster caption all legible; nothing clipped.
  - home-375: masthead collapses to What / Range / Install, slogan, standfirst, poster, caption ("Illustration, not a run record.") and run-record link all visible above the fold; content then closes on blank paper (carried note F2 below). Nothing clipped or unreachable.
  - what-1280/375: white display and body text on navy legible at both widths; fragment box relation words (informs / basis of) readable in red on paper in both; Cairo box mono text legible.
  - range-1280/375: headline, two-column standfirst (right column visibly greyer but readable body text) and specimen captions legible; "Specimens, not run records" provenance label present.
  - install-1280/375: light body text and salmon display on near-black legible; command lines in mono inside their boxes in-frame at 375 (both lines of the npx command visible); Copy buttons outlined and labelled.
- Prints: r6-print-what p1 (relation words, Cairo box, first row legible, dark on white) and r6-print-install p1 (command dark on white, body readable) — no print inclusion defect above note level.

## Findings

### F1 — note — desktop nav links still compute display:block by flex-item blockification (carried from R6, unchanged)
Evidence: state unchanged since R6 (web/ diff empty); evidence-r7 states the mechanism honestly ("specified inline, computes block as a flex item, gap inert"); the r6 desktop rasters at 1280 show the comma attached on home/what/range/install, as measured in R6 (0.02px layout gap).
Severity: note. No exclusion: pixels, rectangles (R6) and assistive text (innerText "Range, where it applies") all read correctly; only the computed value differs from the specified one, which no user perceives.
Demanded change: none for inclusion. Keep the honest wording; do not re-claim a computed inline value in later rounds.

### F2 — note — home @375 first screen still closes on blank paper (carried from R5/R6, unchanged)
Evidence: r6-home-375 viewed fresh — stamp and caption end well above the 812 fold (evidence-r7: hero-detail top 838.03@375, 26.0px below fold), so the phone first screen ends on empty paper after finished content. Nothing clipped; targets and floor pass on my re-runs (8/8, 12/12).
Severity: note (unchanged). It wastes the phone first screen but excludes no one and breaks no promise — every element of the first screen is present and reachable.
Demanded change: none this round; if the void survives to final, fill or reframe the phone first screen.

### Closed — tooling gap on <b> (R4-R6 demand, fixed)
Evidence: one-line selector change in tools/measure.py (b added); my contrast re-runs give n=0 on 8/8 page-widths with b covered, and the fragment words measure 5.20:1 computed and recomputed. The last named coverage hole in the contrast claim is closed.

## Judgment

Fresh whole-site inclusion check on the unchanged R6 state, with this round's own measurements: contrast n=0 (8/8, now including <b>), fragment <b> 5.20:1, targets clean (8/8), floor 12/12, all eight r6 rasters and both viewed print p1s legible with no clipped, unreachable or unreadable content at 1280 or 375. The two carried notes (blockification wording, phone first-screen void) remain notes — neither excludes anyone — and the <b> tooling hole that shadowed the contrast claim since R4 is now closed by measurement, not by assertion. No blocking exclusion remains.

PASS
