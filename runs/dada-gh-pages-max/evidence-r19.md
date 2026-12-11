# Evidence max-R19 (WHOLE round on the live page, commit be705fb)

> Correction (R20b): the figures in this file were measured with a probe frame that drew a 15px classic scrollbar when the page was taller than the fold. The phone rows were taken at 360 px for a requested 375, and the desktop rows at 1265 for 1280. The true-width figures are in runs/dada-gh-pages-max/evidence-r20b.md (and r20c). Both files are kept as the record of what was judged.

Commits bound (F5): be705fb is the before state; 03a8301 is the first after state (round b, live); 7fb286d (round c, live); 0bd605c (final live, measured after the push). Numbers in this file apply to the commit named beside them.

Commit measured: be705fb (web/ identical to the live site: 22 of 22 served files). Live before the round: f97d18f CTA fix, cross total 0 at 375, 390, 900, 1001.
Procedure: `CHROME_ARGS=--force-prefers-reduced-motion python3 tools/measure.py --web <dir> --file runs/dada-gh-pages-max/fold.js --widths W --fold H`. Judged state: commit 6acccc5 (the state R13 to R16 judged), measured the same way. Cross: `tools/cross_gate.py --widths 375,390,900` and `--preset cross` (no reduced motion).

## Hero image, current (be705fb) and judged (6acccc5), each width at its own fold
| Width x fold | Image w (% of client) | Image bottom | Caption bottom | Hero bottom | Void below caption |
|---|---|---|---|---|---|
| 375x812 | 177 (49.2%) | 519 | 596 | 1146 | 216 |
| 390x844 | 185 (49.3%) | 524 | 601 | 1151 | 243 |
| 900x800 | 805 (91%) | 1131 | 1163 | 1308 | -363 |
| 1001x800 | 488 (49.5%) | 618 | 638 | 758 | 162 |
| 1280x800 | 626 (49.5%) | 573 | 593 | 713 | 207 |

Judged (6acccc5):
| Width x fold | Image w (% of client) | Image bottom | Caption bottom | Hero bottom | Void below caption |
|---|---|---|---|---|---|
| 375x812 | 241 (66.9%) | 723 | 779 | 854 | 33 |
| 390x844 | 251 (66.9%) | 711 | 767 | 842 | 77 |
| 900x800 | 805 (91%) | 1312 | 1343 | 1359 | -543 |
| 1001x800 | 524 (53.1%) | 730 | 749 | 869 | 51 |
| 1280x800 | 672 (53.1%) | 710 | 729 | 849 | 71 |

First screen rule (named sizes 1280 x 800 and 375 x 812): image bottom above the fold at both, on both trees.
900 x 800: the image sits below the fold on both trees (current bottom 1131, judged 1312). The rule does not name 900.

## Motion cross, be705fb
375 total 0, 390 total 0, 900 total 0, 1001 total 0. Cta first visible at u=1.0 (beat-settled).

## Mobile Floor and presets, be705fb
check_floor 12/12 at 360, 390, 430. Overflow 0 at 1280, 1440, 375, 390. Contrast n=0 at 1440 and 390 for index.html, what/index.html and install/index.html.

## Stacked overrides (gm grep, hero-art img)
style.css holds about 25 rules for .hero-art img and picture across breakpoints (lines 8, 33, 35, 96, 110, 120, 121, 148, 345 to 351, 366, 380, 388). This is why the width moved between commits.

## Open for the round
- The hero size: the judged state fills the phone and desktop first screen better (see the void column). A decision on restore is pending the round's verdicts.
- The hook findings: cramped padding (web/index.html) and flat type hierarchy (web/what/index.html) have no measured selector yet.

## Void formula (Cairo F1)
Void below caption = fold height - caption bottom. 375: 812 - 638 = 174 (be705fb: 812 - 596 = 216). 1280: 800 - 614 = 186 (be705fb: 800 - 593 = 207). The hero-bottom column is not the void.

## Decision and after-state (applied after the round)
Judges: Arnheim, Cairo and Krug OBJECT for restoring the judged size; Debord OBJECT for keeping it at 1280 and 375 and shrinking the picture at 900.
Measured lever: the picture's width. The stacked .hero-art img rules gave 177/185/488/626 px; the restore rule (web/style.css, last two rules) gives 241/251/524/672 px, the judged figures exactly. The judged 1280 void and 375 void were not reached: 186 and 174 remain, from the phone order (.hero-art order:3 at style.css:324) and the phone .hero-detail margins (124, 212, 236 px at lines 365, 368, 384). Reordering the picture below the summary was tried and measured (image bottom 810, caption 887, caption below the fold); not applied, because no judge asked for it and it moves the caption out of the first screen.
900 x 800: not restored. The picture must have its bottom inside 800 px at 900, which needs a height of at most 206 px (width about 309 px, 34% of client), below the 49% the other named folds use. The rule names 1280 and 375 only. Declined with this arithmetic.
Overlap during the sink (visible steps only): 0 px at 375, 390 and 1280 after the change.
Cross (no reduced motion): total 0 at 375, 390, 900, 1001. Floor: PASS at 360, 390, 430.

## Hook findings
web/index.html [cramped-padding]: a.pill (Install) at 375 had padding 6px 10px 6px 10px inside an outlined box, set by the masthead nav floor rule (style.css line 331, padding-block 6px). Fixed: .masthead nav .pill padding-block 12px at phone widths; measured 12 px top and bottom, box 44 px. Re-measured floor PASS.
web/index.html p.hero-summary: 8px top padding on a rule. At the threshold (8 px). Declined.
web/what/index.html [flat-type-hierarchy]: measured role sizes at 1280 and 375: h1 32 px, h2 24 px, body p and span 16 px. Dominant heading h2 over body = 1.50; h1 over body = 2.00. Both are at least 1.25. Declined as a false positive; no element measures below 1.25.


## Round b (re-judging live 03a8301) and changes after it
Seats: Arnheim, Cairo, Krug and Debord each OBJECT (panel/max-R19b/*.md).
Changes made after round b, all measured on the rendered page and gated (validator 0, cross total 0 at 375, 390, 900, 1001, floor PASS):
- index.html:44 description: the two negations rewritten as one positive sentence (Krug F4).
- index.html:46 detail: "five checks before finishing" removed; S1 to S5 are the stop conditions (Cairo F3).
- index.html:48 summary: "Anchor graph" -> "How the critics connect" (Krug F2).
- index.html:51 caption: "PANEL R16 VERDICT" -> "A REAL VERDICT FROM ROUND 16" (Krug F2).
- style.css: phone .hero-detail margin-top 10px (was 236px); .hero-detail top at 375 now 654, bottom 701, inside the 812 fold (was 880); summary top 715 (below fold, not required by the rule).
- style.css .artifact-set h2 18px -> 22px. Measured on the styled page what/index.html (--page what/index.html): h2 22 px over body 15 px = 1.47 (was 18/15 = 1.20). Titles stay on one line; no overflow at 375 or 1280.
Side effect measured, not hidden: the shorter description moves the centred picture up at 1001 (bottom 618 -> 569, void 162 -> 211) and at 900 (bottom 1131 -> 1106). The 1001 void is larger after the copy change; not judged by any seat.

## Declined or overruled after round b
- Debord (revert 1280 and 375 to be705fb sizes): OVERRULED. The First screen rule says the graphic must be "large enough to read as the page's subject"; the be705fb picture is the 177 px thumbnail Arnheim called a thumbnail. The width restore is kept.
- Debord and Cairo (900: picture bottom inside the fold, or cap at 524 px): DEFERRED. At 900 the text column sits above the picture, so the picture top is at 594; the fold holds 206 px of it at any width at or above 309 px. The rule names 1280 and 375 only. Resume trigger: a Full or Polish run that re-lays out the 651 to 1000 band.
- Arnheim (collapse the stacked .hero-art img rules, 24 declarations): DEFERRED. Resume trigger: the next edit to the hero rules; witness is the computed width at 375, 390, 651, 900, 1001, 1280, 1440 and 1700 before and after the collapse.
- Arnheim, Cairo (judged void 71 at 1280 and 33 at 375): NOT REPRODUCED. The judged vertical position came from the phone order (summary above the picture). Reordering was measured (caption at 887, below the fold at 375) and not applied; no judge asked for it.

## Hook findings, final
- web/index.html [cramped-padding]: fixed (a.pill, 6 to 12 px, 44 px box).
- web/what/index.html [flat-type-hierarchy]: fixed (h2 18 to 22 px). The first measurement that said 1.50 was of the unstyled page (measure.py --web web/what served the page without ../style.css); the correct figure is 1.20 before and 1.47 after.
- web/index.html and web/what/index.html [low-contrast, #000 on #0d1322]: the source values come from .masthead (style.css:180) and .deliverable-section (line 182). On the styled pages the contrast preset is 0 fails and no near-black text renders over a dark ground (index n=0; what n=0 at 1280 and 390). Declined as not rendered; the hook's own ignore-value refuses this rule.


## Round c (third WHOLE round, live 7fb286d): all four OBJECT; round cap reached
Verdicts: panel/max-R19c/*.md. Measured-and-applied after round c (not re-judged, cap reached):
- index.html:51 phone caption: "Panel R16 verdict" -> "A real verdict from round 16" (Krug F2). Matches the desktop caption.
- style.css phone .hero-summary display:block: the separators stop floating on their own lines at 375 (Krug F3). Summary now 715 to 848 at 375.
- style.css desktop .hero-art margin-top:116px (min-width 1001px): Arnheim F1. Measured on the copy and on the page: 1280 picture bottom 594 -> 710, caption 614 -> 730, void 186 -> 70 (judged 710 and 729 reproduced). 1001 void 211 -> 169. 1440 caption 787, void 113. Sink overlap with visible text 0 px at 390, 1001 and 1280. Floor PASS. Overflow 0 at 1440.
Correction (Cairo F1): the 900 entry above used the 7fb286d-stale figures. At 7fb286d the picture top is 569 (not 594), so 231 of its 537 px show in the fold; the threshold for the picture bottom to sit inside 800 is about 346 px wide (h = 0.667 w). A 524 px cap leaves the bottom at 918, 118 px outside the fold. The decline stands.

## Still open at the end of this cycle (named, not chased)
- Arnheim: the stacked .hero-art img collapse. Its deferral trigger (an edit to the hero rules) has fired, since 7fb286d and the later commit both touched them. Not done in this cycle. Witness to run: computed width at 375, 390, 651, 900, 1001, 1280, 1440 and 1700 before and after.
- Debord F4: the legibility probe (SKILL.md:43) at 375 with the 241 px and 177 px widths is not recorded. Not run; the decline of the 177 px state rests on the rule wording only.
- Krug F4 (copy: "52 seats arguing from books") and Arnheim F3 (375 two axes): not changed; not required by the rule.
- Cairo and Debord (900): picture bottom not inside 800; declined with the figures above.

## Stop test at the end of this cycle (R19 run)
- S2: NOT MET. Round a, b and c each had four OBJECTs; round c is the cap.
- S3: NOT MET (no two consecutive quiet WHOLE rounds).
- S1 and S5: walk_certificate.py was not run for this run's DESIGN-LOG; not claimed.
- S4 (hero push): the push is the width restore, measured (177 to 241 px at 375, 524 to 672 px at 1001 and 1280, judged widths reproduced).
