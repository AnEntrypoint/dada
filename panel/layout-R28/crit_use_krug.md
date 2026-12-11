# Verdict: crit_use_krug, round R28

Anchor used: five-second test and first-action visibility, 651 to 1000 px (evidence-r27.md, Final figures table). Read: evidence-r27.md, web/style.css, web/index.html. R27 verdicts not opened (seat rule).

Findings:
F1 [claim] PASS: the first action is on screen at every band width. CTA box 29,351 to 211,409 at 651 px; 365 to 423 at 800 px (Final figures table, CTA column).
F2 [premise] PASS: summary links end at 709 px at 651 px, inside the 800 px fold and 1 px inside a 710 px fold (Corrections, Debord F5). Holds for the stated fold only.
F3 [defect] PASS: no focused hero link stays invisible. style.css:402 forces the CTA to opacity 1; style.css:404 covers summary and detail; the CTA's beat-settled animation (style.css:107) starts at opacity 0.
F4 [defect] PASS: no dead declaration. The diff removes grid-row 1 / span 5, grid-row 5 and margin-top -6 px; only the band rule at style.css:403 remains.
F5 [defect] PASS: version bump complete. All four pages link style.css?v=29; grep of web/ finds no style.css?v=28.
F6 [premise] PASS: copy unchanged this round (Final figures, O6 kept as shipped). The description's needless-words question is outside this state.

Verdict: PASS. Requested change: none this round.
