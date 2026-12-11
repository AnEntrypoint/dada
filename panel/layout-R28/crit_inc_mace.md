Anchor used: Universal Design principles 4 and 7; WCAG 2.5.8 and 2.4.3.

F1 [claim] PASS: void 26 px at 651, 800, 900, 1000 px. Evidence: evidence-r27.md final table; style.css:403 is the only band rule placing the summary.
F2 [defect] PASS: superseded `grid-row:5` and `span 5` removed. Evidence: git diff web/style.css.
F3 [defect] PASS: summary link at 651 and 800 px takes focus-visible, opacity 1, parent opacity 1. Evidence: evidence-r27.md corrections (Mace F3); style.css:404. Not run at 900 or 1000 px.
F4 [defect] OBJECT: Tab reaches the summary links before the figure caption link, yet the caption (bottom 630 px) sits above the summary (top 656 px) at 651 px. Evidence: index.html offsets 2933 (summary) before 3215 (figure). Predates this round. Requested change: put the figure before the summary in the DOM, or record why not.
F5 [claim] PASS: summary links, CTA and caption links min-height 44 px (style.css:44).
F6 [premise] OBJECT: evidence-r27.md has no forced-colours figure for final bytes. Artifact rules (style.css:321) hold. Requested change: run tools/measure.py --forced-colors at 651 and 800 px.
F7 [claim] PASS: style.css?v=29 on all four pages. Evidence: web/*.html line 23.

Verdict: OBJECT (F4, F6).
