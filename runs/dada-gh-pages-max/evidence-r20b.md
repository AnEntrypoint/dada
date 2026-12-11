# Polish run R20b evidence (round 2 on the candidate)

Basis: origin/main at f274559 plus the uncommitted candidate in web/ (not yet pushed). The panel judges this candidate before any push: the round files first, the push after.
Instrument: tools/measure.py, fixed in this run. The probe frame now has scrolling off by default (phone widths are exact), and --scrollbar gives a classic 15px desktop scrollbar (use it with --fold). Figures below are at true widths. Folds, overflow, contrast and the sink check run with reduced motion (CHROME_ARGS=--force-prefers-reduced-motion). The cross preset runs without it: under the flag it errors and cross_gate.py exits 1.
Witness of the instrument fix: before the fix clientWidth read 360 at a requested 375 and 1265 at 1280; after it reads 375 and 1280.

## Fold figures (candidate, true widths)
| Width x fold | Image width | Image bottom | Caption bottom | Void (fold minus caption) | Document scroll width |
|---|---|---|---|---|---|
| 360 x 740 | 222 | 722 | 799 | -59 | 360 = 360 |
| 375 x 812 | 231 | 728 | 805 | +7 | 375 = 375 |
| 390 x 844 | 240 | 659 | 736 | +108 | 390 = 390 |
| 430 x 932 | 265 | 676 | 753 | +179 | 430 = 430 |
| 900 x 800 | 819 | 1115 | 1148 | -348 | 900 = 900 |
| 1001 x 800 | 532 | 616 | 636 | +164 | 1001 = 1001 |
| 1280 x 800 | 680 | 715 | 735 | +65 | 1280 = 1280 |
| 1440 x 900 | 765 | 772 | 792 | +108 | 1440 = 1440 |

The R19 judgement put the 375 void at 33 px with a 241 px picture; that figure was taken at a 360 px client width. At the true 375 width, the layout that keeps the caption above the fold has an image of 231 px (70% of its 330 px box). The 33 px void is not reachable under the Mobile Floor (M5 in the log).

## Changes since f274559 (each with its measurement)
1. Phone order: detail, summary, picture (Krug F1). The summary sits directly after the CTA. Sink overlap of the summary with the picture: 0 px at 360, 375 and 390 (the summary has the beat-settled animation).
2. Phone summary as a wrapping flex row with the decorative separators hidden (Cairo F2, Debord F1). The separator no longer ends a line. At 390 and 430 the summary is one row.
3. Phone image width 70% of its picture box (Frontier a): 231 px at 375 instead of 251; the caption ends at 805 inside the 812 fold.
4. Detail sentence shortened so it wraps to two lines on a phone (not three) and names the walk certificate: "It revises until its five stop conditions ↗ and walk certificate hold, or says it is incomplete." (Debord F2). Measured: with the longer sentence the caption ends at 829 at 375 (void -17, the regression this change fixes); with 66% and the longer sentence, 820 (void -8).
5. The "five checks before it may finish" line on what/ now reads "five stop conditions and the walk certificate before it may finish" (Debord F2).
6. Caption: "Read a real critic verdict ↗" (Krug F4) on phones and "READ A REAL CRITIC VERDICT ↗" on desktop, with the ↗ mark on the detail link (Krug F3).
7. Stacked .hero-art img rules collapsed from 24 to 7 (Arnheim). Witness below.

## Witness of the collapse (computed image box, filter, transform; reduced motion)
Width list 360, 375, 390, 430, 651, 900, 1001, 1280, 1440, 1700. Computed width, margin-left and margin-right, filter, height, transform and the box edges were identical before and after the collapse at all ten widths (allSame: true).
Finding recorded in the process: without reduced motion the sink animation was still running at the measurement moment, and the same image read top 262 in one run and top 24 in another (transform matrix(1,0,0,1,0,-238.08)). An animated box must be measured at its settled state, reduced motion or after the animation ends.

## Other gates
- Motion cross (tools/cross_gate.py --widths 375,390,900,1001): total 0 at each width.
- Mobile Floor (check_floor.py): PASS, 360/390/430 each 12 of 12 hold.
- Overflow (preset overflow): 0 at 360, 375, 390, 430, 1001, 1280, 1440.
- Classic scrollbar window (--scrollbar --fold 800): 1280 client 1265, document scroll 1265 (no document overflow); 1440 client 1425, scroll 1425.
- Hero picture box at 1280 with a classic scrollbar: box right 1266 against client 1265. It sits inside .hero (overflow-x clip), so no sideways scroll. Debord F3: the premise (a horizontal scrollbar) is refuted by the document measurement. The 1 px box is clipped; not changed.
- Summary and separator wrap at 375 and 390: no separator ends a line (measured after the flex change).
- Contrast preset (reads each text element's backgroundColor only; text over a gradient is not sampled, so the zero counts cover flat backgrounds; the .hero radial gradient is outside the probe): fails [] at 375 and 1280 in light; in the dark scheme (media condition rewritten to all, 7 conditions) fails [] at 375 and 1280. Fixture: with an injected low-contrast colour the preset reports fails (result in the log), so the zero counts are meaningful. The field n in the probe is the number of failing elements.
- Validator (validate_skills.py): exit 0.
- Screenshots: runs/dada-gh-pages-max/r20b-375.png (375 x 812), r20b-1280.png (1280 x 800).

## Round 1 status (Cairo, Krug, Debord from round max-R20; Mace not filed, stopped)
- Cairo F1 scrollbar figures: resolved (instrument fixed, figures re-measured).
- Cairo F2 dangling separator: ADAPT (change 2).
- Cairo F3 legibility probe: open, re-judged in this round (K covered by tape).
- Cairo F4 cross 0: kept.
- Krug F1 summary order: ADAPT (change 1 and 3).
- Krug F2 detail link tap box 137x20: OVERRULE, the Mobile Floor M3 exempts inline links in a sentence.
- Krug F3 ↗ on the detail link: ADAPT (change 6).
- Krug F4 caption wording: ADAPT (change 6).
- Debord F1 separator: ADAPT (change 2).
- Debord F2 counts: ADAPT (changes 4 and 5).
- Debord F3 1 px picture box: OVERRULE, the premise (horizontal scrollbar) refuted; the box is clipped.
- Debord F4 instrument: ADAPT (fixed).
- Debord F5 K under tape: open, re-judged.
- Arnheim collapse: ADAPT (change 7).
- 900 band: DECLINED (the rule names 1280 and 375 only); repeated, declined again with the figure: picture bottom 1115 at 900. Trigger: the next Full run on this landing.
- Frontier (b) low-contrast pair (M8): re-checked rendered, light and simulated dark, fails 0 at 375 and 1280; the pair #000 on #0d1322 does not occur in either scheme's rendered text. Declined again with this measurement.

## Round 2 verdicts and resolutions (Cairo, max-R20b)
- Cairo F1 (two lines, not one): ADAPT, wording corrected above (change 4).
- Cairo F2 (cross under the flag): ADAPT, the basis paragraph now states the cross runs without the flag.
- Cairo F3 (picture 70% wording): ADAPT, wording corrected (change 3).
- Cairo F4 (24 rules, not 25): ADAPT, corrected (change 7).
- Cairo F5 (contrast probe samples backgroundColor only): ADAPT, the limit is stated in the gates section and recorded in the skill's measurement checklist.
