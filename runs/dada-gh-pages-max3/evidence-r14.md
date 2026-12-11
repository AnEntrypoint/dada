# Evidence R14 (web/ after the R13 resolutions; uncommitted on top of HEAD 8c1486c) — dada-gh-pages-max3

Run type: Full. Procedure for every settled figure: finish every finite animation (getAnimations, iterations not Infinity), then getBoundingClientRect; viewport and fold as stated.

## Corrections to earlier evidence (stated, not hidden)
- The phone hero was given as 548-702 (caption 778) in R10 to R12. Those values are stale: the R13 lede revert shortened the lede by two lines and moved the hero up. Settled values now: 375 x 812 image 524-678, left 23, caption bottom 755 (57 px clear of the fold); 1280 x 800 image 262-715, caption bottom 735 (unchanged).
- The callout's "1100 x 733 variant" was wrong. The file on disk is web/assets/make-break-remake-v2-1536.webp at 1536 x 1024 (PIL). The browser's currentSrc at 1280 is that file. A naturalWidth reading of 1100 x 733 was not reproduced and is withdrawn. The callout now reads: "where the browser loads the 1536 × 1024 file, drawn 1107 px wide and cropped to 440 px high".
- The install command at 375 overhung the text margin by 19 px (box left 4 against text left 23) because a phone-width translateX(-18px) sat on the tilted block. Fixed: at max-width 650 the block keeps its tilt and drops the translate. Settled: box left 22, text left 23.

## Changes since R13
1. style.css: @media(max-width:650px){.install-steps pre{transform:rotate(-1.2deg)}} (answers Holmes F5, Krug F7, Holmes and Krug on the phone command box).
2. what/index.html: the Cairo callout file statement corrected as above (answers Cairo F1, F4).
3. Earlier R13 changes (poster caption, interface caption, Debord sentence, stop-condition list) are in evidence-r13.md and unchanged here.

## Presets and floor (current)
- 1280 and 375: overflow 0; targets under24 []; contrast fails [] n 0; structure one H1, dupIds [].
- check_floor --web web: 360, 390, 430 each 12/12 hold, PASS (to be re-run after this round's edits; see DESIGN-LOG R14 record).
- check_links.py --web web: OK, 4 pages checked.

## Screenshots (opened by the seats; repo-relative)
- runs/dada-gh-pages-max3/r14-home-1280.png, r14-home-375.png
- runs/dada-gh-pages-max3/r14-what-1280.png, r14-what-375.png
- runs/dada-gh-pages-max3/r14-range-1280.png, r14-range-375.png
- runs/dada-gh-pages-max3/r14-install-1280.png, r14-install-375.png
- runs/dada-gh-pages-max3/r14-range-poster-1280-full.png (fold 1800; poster in full)

## Known open items (disclosed; see DESIGN-LOG R13/R14 records)
- Tab-press focus captures per stop and adjacent-target spacing (Mace F1, F2, R13 F5): not captured; deferred with trigger.
- Forced colours for what, range and install: captured at 1280 (R12) and not re-captured after R13 edits.
- Sculpture asset: tonal edge and spike apex (Arnheim F1, F2): asset-bound, deferred.
- LCP not measured (headless).
