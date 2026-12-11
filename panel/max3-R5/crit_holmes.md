# Critic Inclusion (Holmes) — R5 WHOLE, max3

Basis: evidence-r5.md; viewed r5-{home,what,range,install}-{1280,375}.png and r5-print-{index,what-index,range-index,install-index}-p1-1.png; re-ran myself at delay 2500: contrast + targets presets on all 4 pages at 1280/375, check_floor --web web, plus a custom DOM probe (nav computed display/gap/innerText, fragment <b> computed colour/bg ratio, hero-detail top @375 fold 812, install pre bottom @375 fold 812).

## Measured (my runs, this seat)

- Contrast preset: n=0, fails=[] on index/what/range/install at both 1280 and 375 (8/8).
- Targets preset: under24=[], tinyText=[] on all 4 pages at both widths (8/8).
- check_floor: PASS 12/12 at 360, 390 and 430.
- Fragment <b> (preset omits <b>, so n=0 does not cover it — computed here): both relation words on what/ at 1280 and 375 compute to color rgb(184,50,32) (--red-deep) on rgb(242,239,230) (--paper), 13px / weight 700, ratio 5.20:1. Passes AA for normal text (4.5:1). Was 3.48:1 in red. M50(3) verified.
- Home detail @375, fold 812: .hero-detail top = 838.03, margin-top 236px — 26.0px below the fold, nothing clipped. M50(4) verified; r5-home-375 raster agrees (detail absent from frame).
- Install pre @375, fold 812: bottom = 789.27, i.e. 22.7px clear of the fold; font 12px, line-height 15px (1.25). In r5-install-375 the full command box, both lines and its bottom border, sits inside the frame above the scrollbar. M50(5) verified in DOM and raster.
- Prints: what print relation words black on white, legible; install print command dark on white, legible; home/range prints legible. No print inclusion defect above note level.
- Phone nav @375: short labels What / Range / Install, targets pass (under24=[]); the long desktop labels do not surface as clipped text at 375.

## Findings

### F1 — Andon — M50 nav fix does not compute as claimed; "Range , where it applies" still reads on desktop home/what/install
Evidence: my probe @1280 (delay 2500) on index.html and install/index.html: every .masthead nav a and nav>span computes to display:block (not the claimed inline), gap 3.25px (.25em at 13px). innerText is correct on all pages tested ("Range, where it applies", "What you get", "Install the skill"), so assistive tech gets clean text — this is not an AT failure. But the r5 rasters themselves show the break: on r5-home-1280, r5-what-1280 and r5-install-1280 the non-current Range link reads "Range , where it applies" with a visible space before the comma, while on r5-range-1280 the current-page span reads "Range, where it applies" tight. Debord's raster ink measurement (R5 F1) puts 4 blank columns before that comma on home/what versus 1 on range current — a word-space before punctuation in the primary navigation, first line of reading, on three of four desktop pages. The evidence claim "display:inline appended" is false against the computed style.
Severity: Andon. The claimed lever does not produce the claimed computed value, and the visible defect survives in the shipped raster.
Demanded change: make the >=651px nav links and current-page spans actually compute to display:inline (beat whatever rule currently forces block; remove the .25em gap mechanism at desktop), then re-prove: computed display:inline @1280 on home/what/install, innerText unchanged, and in the raster the comma gap on the Range link equals the range-current gap (1 blank ink column, underline continuous through "Range, where").

### F2 — note — home @375 first screen ends in blank paper
Evidence: r5-home-375 — poster stamp and caption end well above the 812 fold; the closing gesture of the phone screen is empty paper (detail now begins at 838.0, below the fold). Nothing is clipped or unreachable (scroll reveals it; targets/floor pass), so this does not exclude anyone. Recorded as a note.
Demanded change: none this round; if the void remains at final, fill or reframe the phone first screen rather than leaving the stamp over a void.

## Judgment

Inclusion proper passes everywhere I measured it myself: contrast 5.20:1 on the previously failing fragment words (computed, not preset), preset contrast n=0 (8/8), targets clean (8/8), floor 12/12, detail and install command both clear of the 812 fold by measured margins (26.0px and 22.7px), prints legible. The single blocker is F1: a claimed fix that does not compute, leaving visibly mis-spaced punctuation in desktop primary nav on 3 of 4 pages. Fix the computed display and re-prove in the raster; on that evidence this seat passes.

OBJECT
