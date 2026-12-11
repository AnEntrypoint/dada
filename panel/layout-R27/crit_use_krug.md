Critic: Usability (Krug), R27. Verdict: OBJECT on F5 only.

F1 [claim] PASS. The call to action is inside the first screen at 651 px: box 29,351 to 211,409, fold 800 (evidence-r27.md, final table, row 651).
F2 [claim] PASS. Void is 26 px at 651, 800, 900 and 1000 px (evidence-r27.md, final table; 656-630, 646-620, 629-603, 661-635).
F3 [defect] PASS. Summary links end at 709 px at 651 px, inside the 800 px fold (evidence-r27.md, final table). Rule present at web/style.css line 403.
F4 [defect] PASS, pre-existing. Tab order runs CTA, summary, then the caption link at 630 px, which sits above the summary (web/index.html: hero-summary precedes figure). Not introduced here; log it, do not block on it.
F5 [premise] OBJECT. Only the figure bottom is measured. The picture now starts at 292 px at 651 px, 118 px lower than HEAD, and the top of column 2 and the h1 position are absent from evidence-r27.md. Request: add those two figures at 651 px.
F6 [claim] PASS. style.css?v=29 on web/index.html:23 and the what, range and install pages (grep).
