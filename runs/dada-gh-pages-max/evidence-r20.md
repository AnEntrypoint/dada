# Evidence, Polish run R20 (live page, base 0bd605c)

> Correction (R20b): the figures in this file were measured with a probe frame that drew a 15px classic scrollbar when the page was taller than the fold. The phone rows were taken at 360 px for a requested 375, and the desktop rows at 1265 for 1280. The true-width figures are in runs/dada-gh-pages-max/evidence-r20b.md (and r20c). Both files are kept as the record of what was judged.

Run type: Polish. Mode: Adaptive. Cost: full (four seats, one agent each). Round cap: three WHOLE rounds; this run's panel round is the first of its own and counts toward it.
Commit measured: the change is applied on top of 0bd605c; figures below are measured on web/ after the change (the copy of the page used to measure it is web/ itself).

## (a) The 375 void: which layout keeps the caption above the fold and the summary whole
Measured at 375 x 812 (reduced motion), picture width is the percentage of the figure's content width.
| Option | Picture w | Caption bottom | Summary top / bottom | Result |
|---|---|---|---|---|
| Current (0bd605c), summary 3 lines | 241 | 638 | 715 / 848 | Third link cut by the fold (848 > 812) |
| Picture 72% | 228 | 630 | 706 / 839 | cut |
| Picture 68% | 215 | 621 | 698 / 831 | cut |
| Picture 64% | 203 | 613 | 689 / 822 | cut |
| Picture 60% | 190 | 604 | 681 / 814 | cut by 2 px |
| Picture 56% (be705fb width) | 177 | 596 | 673 / 806 | whole summary in fold, picture shrinks 26% |
| Summary above picture (reorder, measured in R19) | 241 | 887 | n/a | caption below fold |
| Summary 2 lines (copy: "52 critics", "How they connect"), picture 241 | 241 | 638 | 715 / 804 | whole summary in fold, picture kept |

Decision: the last row. It keeps the judged picture width (241 px, 66.9%), keeps the caption (638) and the whole summary (804) above the 812 fold, and removes the blank band: the content below the caption is detail 654-701 and summary 715-804, so the ground left unused below the last line is 8 px. The 174 px figure is the caption-to-fold distance and stays as a metric; it no longer measures empty space. The short copy also answers Krug's jargon finding ("52 seats arguing from books").
390 x 844: picture 251, caption 645, void 199 by the same caption metric; detail and summary are in the fold (measured with the same script; see the log).

## Desktop, after the copy change (measured on web/ at 03a8301-to-now)
| Width x fold | Picture w | Picture bottom | Caption bottom | Void (caption metric) |
|---|---|---|---|---|
| 375 x 812 | 241 | 561 | 638 | 174 |
| 390 x 844 | 251 | 568 | 645 | 199 |
| 1001 x 800 | 524 | 611 | 631 | 169 |
| 1280 x 800 | 672 | 710 | 730 | 70 |
| 1440 x 900 | 757 | 767 | 787 | 113 |
| 900 x 800 | 805 | 1106 | 1139 | (picture below the fold; not named by the rule) |

## (b) The declined low-contrast finding: the rendered pair itself
The hook flagged "#000000 on #0d1322" and "#111111 on #0d1322". The rule that holds #0d1322 is inside `@media (prefers-color-scheme: dark)` (style.css:177, and the rule at :180). Measured:
- Light scheme (default in the headless browser): masthead background is rgb(247,244,238); no text element renders over #0d1322. Contrast preset: 0 fails at 375, 390, 1280, 1440.
- Dark scheme, simulated by making the dark block apply (every `(prefers-color-scheme: dark)` spelling rewritten, both the spaced and unspaced forms): masthead background rgb(13,19,34); text over it is rgb(242,239,230) or the muted rgb(185,180,164); no near-black text renders over #0d1322 ("blackOnDark": []). Minimum rendered text ratio across 28 to 34 text elements: 6.39:1 at 375 and 1280 (the orange CTA on the dark ground). Contrast preset: 0 fails at 375, 390, 1280, 1440.
Decision: DECLINED with measurement. The hook's pair does not render in either scheme. The flagged value is in a dark-only rule and the text it would colour is light. The hook's ignore-value refuses this rule (no extractable value), so it stays flagged in the hook; this file is the record.
Correction on the way: an earlier dark simulation that matched only the spaced media spelling reported a 3.03:1 CTA failure. That was the simulation missing the unspaced `@media(prefers-color-scheme:dark)` rules at lines 320, 329, 356. Re-run with both spellings, the CTA is 6.39:1. No CTA change was made.

## Process findings in this run (for the skill)
- The Landing table cites "the summary rule" (SKILL.md:60) but the skill never defines it. The landing rule that matches is "The landing graphic summarizes the whole site" (SKILL.md, Landing section).
- walk_certificate.py derives zero visited anchors from a log with no Anchor Ledger and no Anchors line (output: "0 visited anchors of 334"). The R0 log had neither.
- A dark-scheme simulation must rewrite every spelling of the media condition; the first attempt gave a false failure.

## Stop conditions for this run
Pending the panel round (see panel/max-R20). Walk certificate: see the Compliance Check in DESIGN-LOG.md.
