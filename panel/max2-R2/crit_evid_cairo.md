Anchor used: Cairo, How Charts Lie — every figure must be recountable from its cited source; omission misleads.

Observed: Own measure.py runs: home caption bottom 781@375x812, reduced-motion and normal; range motion computed duration 2.8s, field 180px, animation planeFall, end transform 148px, reduced animation none; range docH 2385@375 repeated.

Findings:
F1 [claim] True: what:157 excerpt 31px reproduces — 812-781=31, caption bottom 781 in both my runs.
F2 [claim] True: what:84-86 prints 4 of 19 rows, whole verbatim SKILL.md:273,276,282,286; SKILL.md:272-290 is 19 rows.
F3 [premise] what:126 prints an eligibility rule, but anchor-graph:115,297-298 list authors/titles only, with no Black/non-western tag; "authors the graph lists" defines the counting unit, not eligibility, so "1 by Black designers" and "2 outside western canon" remain not recountable from the linked graph alone.
F4 [claim] True: range:54 "148px over 2.8s ... field 180px" matches style.css:441-443; my computed/WAAPI check: 2.8s, 180px, translateY 148px at end, infinite alternate, reduced-motion animation none.
F5 [claim] False, evidence-only: evidence-r2/range@375 docH 2369 does not reproduce; my repeated measure.py --page range/index.html --widths 375 --fold 812 gives 2385 (also at folds 667-844 and delay 2500). 2369 is not printed in the artifact.

Verdict: OBJECT
Requested change: F3 tag or cite eligibility for the counted authors in the linked graph; F5 correct the evidence datum or state the scope/instrument that yields 2369. None for F1, F2, F4.
