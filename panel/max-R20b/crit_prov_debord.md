# Critic: Provocateur (Debord), round max-R20b

Anchor used: The Society of the Spectacle (Guy Debord). A page's claim about itself must answer to what the thing measures, not to an image of a measurement.

Observed:
- index.html:46 "five stop conditions ... and walk certificate" and what/index.html:44 match SKILL.md:269 (walk certificate) and :271-275 (S1 to S5). The link #step-4-stop-test-and-close matches the heading "### Step 4. Stop test and close" (SKILL.md:265). Counts check out: 52 crit_*.md seat files, 50 distinct authority names, 12 canon tags with 1 by Black designers (anchor-graph.md:108-119), 20 Compliance rows (SKILL.md:281-300) against "4 of 20" on what/.

F1 [defect] what/index.html:159 states the caption "sits 216px above the fold at 375x812 (caption bottom 596 ... re-measured at the final state)". Measured on the candidate (measure.py, reduced motion, --widths 375 --fold 812): figcaption bottom 805.3, void 6.7 px. The 216 is typed into a static span, data-caption-margin; no script writes it (grep of web/ finds only that span). The page's own figure is an image of a measurement that was not taken.

F2 [defect] r20b-375.png, and my re-shot, draw a 15 px vertical track at the right edge and a horizontal track at the bottom. The probe at 375 reports sbH 0 and clientWidth 375. The cited phone fold is not the measured render.

F3 [premise] The 1 px picture box at 1280 with a classic scrollbar: PICTURE right 1265.67 against clientWidth 1265 (0.67 px). Document scrollWidth 1265 equals clientWidth, and the picture is the only element past the edge; .hero has overflow-x: clip (style.css, the .hero rule). The horizontal-scroll premise is refuted. r20b-1280.png still draws a bottom track that the probe does not report (sbH 15, vertical only).

F4 [claim] The hero promise holds at both folds. 375: image bottom 728.5, caption bottom 805.3, both under 812, scrollWidth 375. 1280: image bottom 715.2, caption bottom 735.2, both under 800. PASS.

Verdict: OBJECT

Requested change:
- F1: replace the 216 span with the measured 7 px (or generate it from the probe), and re-measure before the page may finish.
- F2: re-shoot the 375 fold with the instrument state the figures use, or label the scrollbar chrome in the evidence.
- F3: none on the page; note in the evidence that the bottom track in r20b-1280.png is not document overflow.
