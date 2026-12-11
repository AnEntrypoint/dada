Anchor used: How Charts Lie, every figure traceable and reproducible.
Observed: web/style.css:402-403 (R26 rules), measured with tools/measure.py.

F1 [premise] PASS: CTA is opacity 0 for the whole 680 ms window. style.css:107 `.hero .text-action{animation:beat-settled var(--fall) step-end both}`; style.css:105 `from{opacity:0}`; style.css:22 `--fall:.68s`.
F2 [defect] PASS: No defect in the focus rule. style.css:402 (0,3,0) overrides style.css:107 (0,2,0); reduced motion stays on style.css:26 `animation:none!important`.
F3 [claim] PASS: Layout figures reproduce. Re-ran measure.py (reduced motion, fold 800) at 651, 700, 800, 850, 900, 1000: at 651 links 744-788, CTA 351-409, picture 174-436, caption bottom 512, as the table. The caveat's "top 735" is the summary box, not the links; relabel it.
F4 [claim] OBJECT: The keyboard-user claim has no Tab-key witness; focus was programmatic (evidence, Changes 1). Requested change: one Tab-press read at 651 with the animation running.
F5 [claim] PASS: Inert candidate explained. index.html:40 wraps the summary (index.html:46) in .hero-type, so a .hero-content child selector matches nothing. DOM order holds (index.html:43 before 46).

Verdict: OBJECT, narrow: F4 only. The CSS is correct; the keyboard claim is unwitnessed. The 223 px column-2 gap is composition, outside this seat.
