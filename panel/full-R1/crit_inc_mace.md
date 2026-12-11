Anchor used: Universal Design principles 2 (flexible use) and 4 (perceptible information), on the hero CTA and moved verdict link.

Findings:
F1 [claim] Q1 PASS: one CTA pill at 390, 651, 1280 (cta-R1-390.png, cta-R1-651.png, cta-R1-1280.png). #f2efe6 on #b83220 recomputes to 5.20:1. Forced-colours border visible (cta-R1-forced-651.png).
F2 [premise] Q2 OBJECT: cta-R1-651.png shows a stray "·" before the verdict link. index.html line 46 has no such separator. The PNG (13:48) predates index.html and style.css (13:49:16). Re-shoot 651.
F3 [claim] Q3 OBJECT: focus duty unmet. Evidence records Tab order only, no rendered focus ring on the CTA or verdict link. style.css line 2 outline recomputes to 5.20:1 on paper. Capture real Tab focus at 390, 651, 1280.
F4 [claim] OBJECT: evidence says summary copy is hidden at 650 px and below. style.css line 395 hides only .verdict-band. Correct the wording.
F5 [defect] OBJECT, minor: .text-action (style.css line 3) sets border-bottom, not reset by .hero .hero-cta (line 153). Unrendered.
F6 [claim] PASS: reduced motion (style.css line 26); 2.5.8 spacing holds (CTA 48 px; summary links 24 px, 2 px row gap, lines 96, 244).

Verdict: OBJECT. Q1 PASS; Q2 and Q3 OBJECT until re-shoot and focus capture.