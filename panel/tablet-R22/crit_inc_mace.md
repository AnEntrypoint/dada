# Critic: Inclusion (Mace), R22 tablet band, WHOLE round 1 of 3

- Anchor used: Mace et al., The Principles of Universal Design, Principle 4 (Perceptible Information: essential text legible) and Principle 7 (Size and Space for Approach and Use).
- Observed: r22-final-1000.png and r22-final-1001.png show the masthead caption "DIRECTED AMBITION" printed over the "What you get" link. style.css line 30 hides the caption only at 900 px and below. At 651 and 900 px no overlap. CSS has a 3px focus outline, a Highlight forced-colours rule (lines 321, 333) and a reduced-motion rule (line 26).
- Findings:
F1 [defect] At 1000 px the caption collides with a nav link; the evidence file's overflow and cross checks cannot detect it.
F2 [claim] No Tab-press capture shows a visible ring in the band; "focus jumps 0" is order, not visibility.
F3 [claim] No forced-colours capture and no 2.5.8 spacing measure for the band nav links (inline, line 379); I read CSS only.
F4 [premise] All measures are under reduced motion; the unreduced case rests on the cross gate alone.
- Verdict: OBJECT
- Requested change: F1 hide or move the caption through 1000 px. F2 add Tab screenshots at 651, 900 and 1000. F3 add a forced-colours capture and a measured nav spacing. F4 none.
