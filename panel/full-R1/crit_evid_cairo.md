Seat: Evidence (Cairo). Verdict: OBJECT.

F1 [claim] OBJECT: cta-R1-390, cta-R1-651 and cta-R1-forced-651 are timed 13:48, before index.html and style.css were written at 13:49:16. cta-R1-651 shows a "·" before the verdict link that index.html:46 no longer has, so it is not the disk artifact. Re-shoot before any verdict.
F2 [defect] OBJECT: the dark hover fill #101623 (style.css:154) equals the dark hero (style.css:181, #141b2c to #101623). Contrast 1.00 to 1.05:1, so the pill disappears on hover. Computed, not rendered.
F3 [claim] OBJECT: "hover text #ff6a4d on #101623" holds only in the dark scheme; line 186 sits inside the dark block (177-189). Light hover text is #f2efe6, 15.73:1.
F4 [claim] OBJECT: the evidence says the line 186 colour was deleted; the file still has .hero .text-action:hover{color:#ff6a4d} at line 186.
F5 [claim] OBJECT: below 650 px only .verdict-band is hidden (style.css:395), not the summary copy; cta-R1-390 shows the summary links.
F6 [claim] PASS: CTA text 5.20:1 recomputed (style.css:153); one pill per width.
F7 [claim] PASS: one visible verdict link per width (style.css:127, 395; index.html:46, 49).

Q1 M44: OBJECT (F2, F3).
Q2 M45: OBJECT until re-shot (F1, F5); placement PASS (F7).
Q3 Objections: F2, F4.
