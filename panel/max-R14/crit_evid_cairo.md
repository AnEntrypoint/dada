Anchor used: How Charts Lie (Alberto Cairo) — every figure traceable and reproducible by the reader; scope and omissions stated, never implied away.

Observed: evidence-r14 quotes the Chromium refusal and lists four M22 deltas. Checked against web/index.html / web/style.css: ratio and underline deltas verify by source; caption-width and cross claims do not fully.

Findings:
- F1 [defect] Caption arithmetic (evidence-r14:16-17) is wrong and unreproducible: extracted label is 85 chars, not 86 (web/index.html:23); figcaption letter-spacing:.035em (web/style.css:3) is omitted, so nominal width is about 85x7.62=~648px, not ~619px. 'Measured' 851/730px widths appear in neither evidence-r13 nor the artifact, with no tool/state given.
- F2 [premise] hero-detail inherits the description's beats (web/style.css:305-306) but stays unscored (evidence-r13:28-30): borrowed timing is not a measurement that this differently placed word is never crossed. The scoped five-word total:0 is true as scoped.
- F3 [claim] True: WCAG correction recomputes ((0.8632+.05)/(0.4958+.05)=1.67:1, from evidence-r13 luminances); underline rules at web/style.css:322-323 sit at EOF over base a{text-decoration:none}, no later override.

Verdict: OBJECT

Requested change: F1 — correct count/width including letter-spacing; give 851/730px a reproducible source or re-measure the rendered caption/datum at 1100/1280 in a browser. F2 — score hero-detail in the cross preset, or keep its unscored scope attached to every 'clean' claim. F3 — none.
