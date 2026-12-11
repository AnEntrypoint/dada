Anchor used: How Charts Lie (traceable figures).
Observed: style.css:403 matches the Candidate E rule in evidence-r27; live index.html and style.css send max-age=600 (curl -sI).
Findings:
F1 [defect] PASS: void 26 px at 651 to 1000 px (evidence-r27 final table: caption 630, links 656 at 651).
F2 [claim] PASS: summary links bottom 709, 699, 682, 714 px at 651, 800, 900, 1000 px, inside the fold.
F3 [claim] OBJECT: "363 to 392 px wide at 651 px" is untraceable; the final table gives 259 to 651 (392 px).
F4 [claim] OBJECT: "at once" for returning visitors is overstated; cached HTML keeps the ?v=28 link up to 600 s.
F5 [premise] OBJECT: "only one that meets both conditions" needs an unwritten fold test; Candidate C meets both written conditions and fails only because its detail box reaches 828 px.
F6 [premise] PASS: measured under reduced motion; style.css:8 moves only the image, lines 106 and 157 change opacity only.
Verdict: OBJECT (F3 to F5 are record and wording faults; the layout passes F1, F2, F6).
Requested change: F3 correct or cite the figure; F4 reword to "after the cached HTML expires (max-age=600)"; F5 add the detail-in-fold condition to the record.
