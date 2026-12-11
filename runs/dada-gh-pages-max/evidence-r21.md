# Polish run R21 evidence (round 1 of the new run)

Run: Polish, Adaptive, lean. Cap: 3 WHOLE rounds (R21 round 1, R21b, R21c). Seats: Cairo (Evidence), Krug (Usability), Debord (Provocateur), Mace (Inclusion), one agent each, each verdict filed as a file under panel/polish-R21/.
State: the local candidate in /config/dada/web/ on top of origin/main 2f38c66. Nothing new is pushed yet; the panel judges this state before the push (Bounded runs rule).

## Changes in this state (what the seats judge)
1. Eyebrow triad removed (pushed as 2f38c66, measured on the live page after the push). Krug R20c F1.
2. Tablet band order (651 to 1000 px): the order declarations for .hero-art, .hero-detail and .hero-summary are removed, so the picture sits below the summary at those widths and the visual order matches the DOM order (focus order). Mace R20b F1/F2; owner item O1, applied by measurement (not pushed).
3. what/index.html printed figure corrected to the measured final state: "34px" and "caption bottom 778, 812-778" (was 7px and 805, stale after change 1). Found by grep of the page; re-measured.
4. Tape over the K of BREAK: NOT changed. Measured and refused (see below).
5. Debord R20c F1 (the what/ block) and Cairo R20c (17 dead declarations removed) were applied in 2f38c66's parent; they are judged in this round.

## Measured folds (reduced motion, final state, true widths)
| Width x fold | Image width | Caption bottom | Void (fold minus caption) | Document scroll = client |
|---|---|---|---|---|
| 360 x 740 | 222 | 772 | -32 | 360 = 360 |
| 375 x 812 | 231 | 778 | +34 | 375 = 375 |
| 390 x 844 | 240 | 761 | +83 | 390 = 390 |
| 430 x 932 | 265 | 778 | +154 | 430 = 430 |
| 900 x 800 | 819 | 1083 | -283 | 900 = 900 |
| 1001 x 800 | 532 | 636 | +164 | 1001 = 1001 |
| 1280 x 800 | 680 | 735 | +65 | 1280 = 1280 |
| 1440 x 900 | 765 | 792 | +108 | 1440 = 1440 |

Before the eyebrow removal (f274559 to 2f38c66's parent): 375 caption 805, void +7; 390 caption 788, void +56; 1280 caption 735, void +65.
The eyebrow removal is the figure that moves the 375 void (+7 to +34). The 231 px picture is unchanged, so the 33 px void judged in R20c is reached without the 191 px picture.

## Tablet band (change 2), measured at fold 800, reduced motion
| Width | Before: CTA / detail / summary / picture top / picture bottom | After: CTA / detail / summary / picture top / picture bottom |
|---|---|---|
| 700 | 420 / 958 / 1033 / 480 / 938 | 420 / 484 / 560 / 609 / 1066 |
| 800 | 430 / 1028 / 1103 / 490 / 1008 | 430 / 494 / 569 / 618 / 1136 |
| 900 | 444 / 1103 / 1178 / 504 / 1083 | 444 / 508 / 584 / 633 / 1211 |
| 1001 | 418 / 466 / 525 / 262 / 636 | unchanged |
Before: the picture is above the text it follows in the DOM (focus order differs from visual order). After: the detail and summary sit at the top of the band, and the picture follows them. The picture's bottom moves 128 px lower at 700 to 900; at 800 the text is in the fold, the picture is not. Judge whether the trade is right: it fixes the order, and it moves the picture below the fold at these widths.

## Tape over the K (change 4): measured, refused
- Source: web/assets/make-break-remake-v2.png (1536 x 1024). The earlier master v1 (commit 0503de9) carries the same tape; v2 at commit 7f0cea8 and at 6acccc5~1 is byte-identical. No tape-free artwork exists in the repository.
- Light-pixel fraction inside the letter band (rows 395 to 672), by letter: B 0.048, R 0.017, E 0.044, A 0.285, K 0.587. These are fractions of light pixels, so they include torn-paper gaps as well as the tape; they are not tape-only figures.
- An OpenCV inpaint of the masked strip (Telea, radius 9) on a scratch copy replaced the K's top arm with a smear and lit the glow to the right of the art. Refused: it invents letter pixels.
- Owner or dispatcher action needed: a tape-free master from the generation source, to be placed in web/assets/ and processed by runs/dada-gh-pages-max/process_asset.py. The tape stays over the K until then.

## Figures printed on the page (re-measured at the final state)
- what/index.html: "34px inside the fold at 375x812; caption bottom 778, 812-778" (was 7px and 805, stale). Measured.
- what/index.html: "a 1536px source, drawn at 1107 CSS px at 1280 and 1245 at 1440 (measured on range/ in round R20c)". Re-measured on range/index.html now: drawn width 1107 at 1280, 1245 at 1440; currentSrc make-break-remake-v2-1536.webp (the file is 1536 x 1024). The probe also reports naturalWidth 1100, which I have not reconciled with the 1536 file. The 1536 source claim rests on currentSrc and the file's size.

## Gates (state of this candidate)
- validate_skills.py: exit 0.
- cross_gate.py at 375, 390, 900, 1001: PASS, total 0.
- check_floor.py --web web: PASS.
- overflow preset at 360, 375, 390, 430, 700, 800, 900, 1001, 1280, 1440: 0 at every width.
- contrast preset at 375 and 1280: fails [] at both.
- check_links.py --web web: OK, 4 pages.

## Screenshots (layout width, no scrollbar, reduced motion)
- runs/dada-gh-pages-max/r21-375.png (home, 375 x 812)
- runs/dada-gh-pages-max/r21-800.png (home, 800 x 800: tablet band after change 2)
- runs/dada-gh-pages-max/r21-900.png (home, 900 x 800)
- runs/dada-gh-pages-max/r21-1280.png (home, 1280 x 800)
- runs/dada-gh-pages-max/r21-what-375.png (what/, 375 x 812)

## Open for the seats
- Mace: focus order at 651 to 1000 after change 2 (a real Tab press is not run here; the DOM and visual order now match by measurement).
- Krug: first-screen legibility after the eyebrow removal; one triad remains (the picture's MAKE, BREAK, REMAKE).
- Debord: the what/ block and the 34px figure; the 1536 source claim and the naturalWidth caveat.
- Cairo: the figures in this file, and the naturalWidth 1100 reading.
