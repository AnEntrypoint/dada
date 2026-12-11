# Full run R0: CTA hierarchy and Tab order (inherited state, origin/main 0235333)

Run type: Full. Mode: Adaptive. Cost: lean (four seats, one agent each, launched one after another; each verdict is a file in panel/full-R0/ before the next launch). Cap: three WHOLE rounds (R0 premortem, R1 after the moves, R2 quiet check). S3 for Full is two consecutive quiet WHOLE rounds, so R1 and R2 must both be quiet after the last move.

## State judged

origin/main 0235333. web/ unchanged since 08f458b (Pages run 08f458b succeeded 13:17:55 UTC). The served files match origin/main byte for byte (22 of 22 files).

## Question 1: is the hero CTA the page's strongest action?

First-screen controls, rendered (tools/measure.py, reduced motion, fold 800). The CTA is "See what your agent gets →" (.hero .hero-cta). The masthead's "Install the skill →" is the masthead pill (.masthead .pill).

| width | CTA kind and box | CTA type | masthead pill kind and box | pill type |
|---|---|---|---|---|
| 1280 | text only, 58,495 177x44 | 13px 600, red | outline 1078,23 144x47 | 13px 400, ink, 1px border |
| 651 | outline 29,351 182x58 | 14px 600, red, 1px border | outline 478,23 144x47 | 13px 400, ink, 1px border |
| 390 | text only, 23,301 343x44 | 13px 600, red | outline 292,8 75x44 | 13px 600, ink, 1px border |

Screenshots: runs/dada-gh-pages-max/cta-R0-1280.png, cta-R0-651.png, cta-R0-390.png. At 1280 and 390 the masthead pill is the boldest control on screen; at 651 the CTA is a red outline, weaker than the ink outline of the pill by the measure below.

Visible-weight measure used for the decision (defined before the figures): ink = fill area when the control has a fill; outline perimeter x border width when it has a border; zero for text-only (no box, no fill, no border). Contrast = the control's fill, border or text colour against the page paper (#f7f4ee). Weight = ink x contrast. A text-only control has no ink and is not counted as a control. (A first pass gave text-only controls an ink of 25 percent of their box; that overstated bare text links and was discarded.)

| candidate (injected override, measured) | 390 | 651 | 900 | 1280 | beats masthead pill at all four widths |
|---|---|---|---|---|---|
| C0 current | 0 (text only) | 2612 (outline 480 ink, con 5.44) vs pill 6135 | 2960 vs 6135 | 0 (text only) | no |
| C1 solid red-deep pill, paper text, 15px 600, 48 to 50 px tall | 93331 | 69332 | 80814 | 70202 | yes |
| C2 solid ink pill, paper text | 275412 | 204591 | 238476 | 207161 | yes |
| C3 2px red-deep outline | 8511 | 5442 vs 6135 | 7510 | 6618 | no (fails at 651) |

Pill weight is 6135 at 651, 900 and 1280 and 3822 at 390. The paper-on-red-deep contrast is 5.44:1, which meets 4.5:1 for 15px 600 text. Candidate C1 keeps the brand red already used for the CTA text and the headline accent.

Positions with C1 (fold 800): summary bottoms 721 (651), 524 (390), 688 (900), 639 (1280); hero bottoms 753, 842, 704, 855. CTA boxes 29,351 to 211,421 at 651 (70 px tall) and 23,301 to 366,351 at 390. The CTA stays in the fold at every width.

## Question 2: is the Tab order out of reading order?

Real Tab presses are not used here: tools/tab_probe.py gained a --sequence mode (this run), which presses Tab in order and records each focus stop with its box. One pass in DOM order (first wrap excluded):

- 390 px: Skip, DADA, What, Range, Install, CTA (301), checks (385), Five outputs (422), 52 seats (422), How they connect (474), Read a real critic verdict (711), DADA footer (867), Source (867). No stop moves up the page.
- 651 px: Skip, DADA, What, Range, Install, CTA (352), checks (680), Five outputs (668), 52 seats (668), How they connect (668), READ A REAL CRITIC VERDICT (589), footer DADA (795), Source (795). OUT OF ORDER: the caption link (y 589, right column, above) is reached after the summary links (y 668, right column, below).
- 900 px: the same inversion: How they connect (639), READ A REAL CRITIC VERDICT (560).
- 1280 px: Skip, DADA, What, Range, Install, CTA (496), checks (546), Five outputs (613), 52 seats (613), How they connect (613), READ A REAL CRITIC VERDICT (712, right column, below), DADA (908), Source (908). Column-major reading order holds (left column, then right column).

Cause: the markup puts the summary before the figure (hero-summary, then hero-art). At 651 to 1000 px the figure's caption sits above the summary in column 2 (M42), so the inversion appears only in that band. The desktop layout (1001 px and up) needs the markup order it has (summary in column 1 is read first).

## Candidate fixes for the Tab inversion (measured, band 651 to 1000 px, fold 800)

| candidate | what it does | result |
|---|---|---|
| T0 (current) | none | inversion at 651 and 900 |
| T2 | caption below the summary (figure split with display:contents) | caption at 773 to 817 at 651: below the fold |
| T2e | caption below the summary with margins -20 px (651 to 850) and -8 px (851 to 1000) | all gaps positive (32, 32, 17, 29, 8, 8), caption bottoms 785 to 731, text rows unchanged; the picture moves down 77 px at 651 (369 to 630 instead of 292 to 554), leaving about 230 px of blank above it in column 2 |
| T8 | summary above the picture in column 2 | caption below the fold at 900 and 1000 px (763 to 807, 826 to 870) |
| T9a | summary in column 1 under the detail, picture top-aligned | summary 760 to 804 at 651 (below the fold); about 280 px of blank bottom right |
| T9b | summary in column 1, picture bottom-aligned | caption at 806 to 850 at 651: below the fold |
| T10 | move the verdict link from the caption into the summary list (after "How they connect"), caption keeps its text | every element in the fold; order correct at every width; void stays 26 px; summary bottoms 755 (651), 745 (800), 728 (900), 737 (1000); at 1280 the caption is one line and the summary bottom is 647 (was 636); at 390 the summary block grows by about 104 px (summary bottom 570 instead of 466) |

T10 moves one link's place, not its wording. It is the only candidate that puts every stop in reading order at every width while every element stays in the fold. Its cost is one more line in the band summary and about 100 px on phones.

## Premise check

The request says the band's order declarations were removed for the focus order. Checked: no band order declaration has been removed since f5c790c. The phone stacking (style.css line 397: hero-detail 3, hero-summary 4, hero-art 5 at 650 px and below) and the desktop specimen order (lines 337, 346, 366) are in place. The one removed line in the diff since f5c790c that matches "order:" is a band rule rewrite; no order declaration was removed.

## Live state at R0

Live URL at origin/main 0235333 = the state judged here (see the hashes in DESIGN-LOG.md, closing stop test).

## Proposed moves (for the WHOLE rounds to judge)

- M44 (CTA): C1, a solid red-deep pill for .hero .hero-cta at all widths.
- M45 (Tab order): T10, the verdict link moves from the caption into the summary list at every width; the caption keeps "ILLUSTRATION, NOT A RUN RECORD".

Nothing is pushed for this run until its WHOLE round has filed.
