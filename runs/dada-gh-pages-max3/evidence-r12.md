# Evidence R12 (web/ after the R11 objections; uncommitted on top of HEAD 8c1486c) — dada-gh-pages-max3

## Run type
Full (the request is to create a new page and converge; no round cap applies, the stop conditions govern). Mode Autonomous-to-Adaptive as the R0 record states.

## Changes since R11 (answering R11 findings)
1. index.html lede restored to the pre-R11 wording: the category sentence now lives only in the eyebrow (Trout F2, F4; Shklovsky F2). The lede reads "For designers who run agents from a terminal. DADA makes the work, ...".
2. what/index.html H1 first line: "What the outputs look like." (was "The record of a run."; the paragraph under it says the rows "do not exhibit a run", so the headline must not claim one). Answers Shklovsky F1, Debord F1, Krug F1, Trout F3.
3. range/index.html poster alt text: "MAKE and BREAK as layered paper letterforms interrupted by a red plane; the crop cuts REMAKE off." Answers Cairo F1.
4. what/index.html callout: "drawn at 1107 × 440 CSS px at 1280 and 1245 × 440 CSS px at 1440 (DPR 1, measured in round R12)". The R20c and R21 references are removed; the figures are re-measured now. Answers Cairo F3, Debord F2, Krug F2.
5. what/index.html aria-labels: 26 "(graph line N)" fragments removed. Decorative ☐ glyphs are aria-hidden. Answers Holmes F1, F5.
6. range/index.html: no change to the caption text beyond R11's "a crop of the home hero plate at poster size" (kept).

## Settled measurements (animations finished before reading)
- Poster box (range/index.html .poster-frame): 1107 × 440 at 1280; 1245 × 440 at 1440; DPR 1.
- Heading second line (h1 em) by page: home inline, red rgb(233,65,39); what block, cream rgb(242,239,230), margin-left 25.8px, rotated -1.2°; range block, ink rgb(25,25,21), margin-left 22.9px, rotated -1.2°; install block, peach rgb(255,153,126), rotated -1.2°. So the second line is red on home only; the indent and tilt recur on the inner pages.
- Hero geometry unchanged from R11: 1280 image 262-715 (fold 800), caption bottom 735; 375 image 548-702, left 23 (text axis 23), caption bottom 778 (fold 812).

## Presets and floor (after R12 edits)
- 1280 and 375: overflow ovf 0; targets under24 [] and tinyText []; contrast fails [] n 0; structure dupIds [], one H1, lang en.
- check_floor --web web: 360, 390, 430 each 12/12 hold; PASS (last measured with the R12 edits applied).
- Cross (from R11, unchanged by R12 edits, since R12 touched only copy, aria and the callout): 1280 total 0; 375 total 0; the 375 detail box holds 4116 px at opacity 0 before the sink ends (visBad 0).

## Screenshots
- runs/dada-gh-pages-max3/r11-*.png (R11, pre-R12 copy) — superseded for copy-bearing pages.
- runs/dada-gh-pages-max3/r12-forced-what-1280.png, r12-forced-range-1280.png, r12-forced-install-1280.png (forced colours, 1280).
- R12 renders at 1280 and 375 of the changed pages: runs/dada-gh-pages-max3/r12-home-1280.png, r12-home-375.png, r12-what-1280.png, r12-what-375.png, r12-range-1280.png, r12-range-375.png, r12-install-1280.png, r12-install-375.png (rendered after the edits; open each before judging).
- Forced colours on home at 1280: runs/dada-gh-pages-max3/r11-forced-home-1280.png (R11 copy; the home change since then is the lede revert only).

## Not changed (disclosed; each has its reason in the DESIGN-LOG R12 records)
- Arnheim F2 (spike apex) and F3 (tonal edge at x 400): deferred, needs a repainted asset (trigger in the log).
- Mace F1 (per-stop focus-ring screenshots): not captured; the tab_probe output lists 13 stops in DOM order inside the fold; visibility rests on the CSS rule. Deferred with trigger.
- Holmes F3 (unglossed "walk certificate", "anchor graph", "freeze" on /what/): deferred to the next /what/ copy revision (trigger in the log).
- LCP not measured (headless).
