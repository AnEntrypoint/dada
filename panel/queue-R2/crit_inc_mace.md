Verdict: OBJECT

Anchor used: the hero detail link (web/index.html line 44; web/style.css lines 156, 397), judged on the Tab, forced-colours and reduced-motion captures.

Observed: stop-06 focus ring is visible at 390 and 1280. Link box 343 x 47 at 390, 213 x 74 at 651. Forced-651 keeps the underline. The rendered state passes the focus, target and forced-colours duties.

Findings:
F1 [defect] Evidence gives the 1280 union as 384 x 45, but its rects (422 x 20 and 85 x 20) cannot union to 384 wide. The union is 422 wide; the screenshot agrees.
F2 [claim] The Q5 resolution records link heights and a 2 px row gap, but no WCAG 2.5.8 spacing check. Implied centre-to-centre distance is 26 px: passes, unrecorded.
F3 [premise] All captures run with reduced motion on, so the opacity entrance (style.css lines 157-158) is never seen. focus-within (line 394) covers Tab.

Requested change:
F1: correct the 1280 union to 422 x 45.
F2: record the 26 px spacing at 1001-1099.
F3: add a caveat. No artifact change.
