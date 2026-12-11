Verdict: OBJECT

Anchor used: Universal Design principles 1 (equitable use), 4 (perceptible information), 5 (tolerance for error).
Observed: hero captures at 390, 651, 900, 1280; web/style.css lines 2, 30, 244, 316; web/index.html line 56.

Hero A, B, C: C is right. B removes the only route to what/#finish; A repeats a claim.

Findings:
F1 [defect] "finished" is the whole link text, so a links-list user hears only "finished". Requested change: link "how it decides when it is finished".
F2 [premise] No capture shows a real Tab press on that link, or a forced-colours render of the new line. The outline rule exists (style.css lines 2, 316) but is unseen. Requested change: capture Tab focus at 390 and 1280, and forced colours at 651.
F3 [claim] Q2: the three-line headline at 651 to 1000 clips nothing. Keep.
F4 [claim] Q3: the empty block hides no content and moves no control. Keep.
F5 [claim] Q5: summary links are 24 px tall with 16 px gaps, meeting WCAG 2.5.8. Keep.
F6 [claim] Q8: the masthead caption is hidden 1001 to 1099; index.html line 56 keeps the expansion. Keep.

Requested change: F1 and F2 only.
